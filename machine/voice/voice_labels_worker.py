"""Voice labels' worker (machine/voice/voice_labels.py starts it): who spoke when in one Listen all day chunk, on this Machine only.

It runs under Voice input's own virtualenv (voice/env, pins/voice-requirements.txt), never the service's Python, and
uses only what is already there: numpy, onnxruntime and faster-whisper's Silero voice activity model. The speaker model
is one ONNX file machine/voice/voice_labels.py downloads at a pinned revision and checks against its SHA-256.

Requests on stdin, answers on stdout, one at a time:

    request:  one JSON line, then `bytes` bytes of 16 kHz mono 16-bit PCM
              {"op": "embed", "bytes": n}
                  -> {"embedding": [...], "seconds": s}   the voice in a clip of the owner's own (their profile's input)
              {"op": "label", "bytes": n, "owner": [...] or null, "others": [[...], ...]}
                  -> {"turns": [[start, end, who], ...], "others": [[...], ...]}
                     who: "you" (close to the owner's profile), else 0, 1, ... the index into `others`: the voices
                     already heard earlier in this piece, then the new ones this chunk added
    answer on failure: {"error": "..."}

The audio is only ever in memory here. It exits when stdin closes."""
from __future__ import annotations

import json
import sys
import types

RATE = 16000
WINDOW = 1.5        # seconds of speech one embedding looks at
HOP = 0.75          # between window starts
MIN_TURN = 0.8      # a shorter turn joins its neighbor: too short to tell a voice by
OWNER_MATCH = 0.4   # cosine similarity to the owner's profile that counts as theirs (both tuned on the dev speakers
SAME_VOICE = 0.3    # of evals/voice-labels); at which a window and another voice in the piece are one person


def no_decoder():
    """faster-whisper imports av for media files; nothing here decodes media (voice_worker.no_decoder)."""
    sys.modules.setdefault('av', types.ModuleType('av'))


def fbank(np, samples):
    """Kaldi-style 80-bin log mel filterbank (25 ms frames, 10 ms shift, Povey window), mean-normalized over time,
    as the speaker model was trained on. samples: float32 in the int16 range."""
    length, shift, n_fft, bins = 400, 160, 512, 80
    if len(samples) < length:
        return np.zeros((0, bins), dtype=np.float32)
    count = 1 + (len(samples) - length) // shift
    index = np.arange(length)[None, :] + shift * np.arange(count)[:, None]
    frames = samples[index].astype(np.float64)
    frames -= frames.mean(axis=1, keepdims=True)
    frames = np.concatenate([frames[:, :1] * (1 - 0.97), frames[:, 1:] - 0.97 * frames[:, :-1]], axis=1)
    frames *= (0.5 - 0.5 * np.cos(2 * np.pi * np.arange(length) / (length - 1))) ** 0.85
    power = np.abs(np.fft.rfft(frames, n_fft)) ** 2
    mel = lambda f: 1127.0 * np.log(1.0 + f / 700.0)
    edges = np.linspace(mel(20.0), mel(RATE / 2), bins + 2)
    centers = mel(np.arange(n_fft // 2) * RATE / n_fft)
    left, middle, right = edges[:-2, None], edges[1:-1, None], edges[2:, None]
    weights = np.maximum(0.0, np.minimum((centers - left) / (middle - left), (right - centers) / (right - middle)))
    feats = np.log(np.maximum(power[:, :n_fft // 2] @ weights.T, np.finfo(np.float32).eps))
    return (feats - feats.mean(axis=0)).astype(np.float32)


class Labeler:
    def __init__(self, model_path, threads):
        import numpy as np
        import onnxruntime as ort
        no_decoder()
        from faster_whisper.vad import VadOptions, get_speech_timestamps
        self.np, self.speech, self.vad = np, get_speech_timestamps, VadOptions(min_silence_duration_ms=300, speech_pad_ms=100)
        options = ort.SessionOptions()
        options.intra_op_num_threads, options.inter_op_num_threads = threads, 1
        self.session = ort.InferenceSession(model_path, options, providers=['CPUExecutionProvider'])
        self.input = self.session.get_inputs()[0].name

    def embed(self, samples):
        """One unit-length voice embedding for a stretch of speech (float32 in [-1, 1])."""
        np = self.np
        feats = fbank(np, samples * 32768.0)
        if not len(feats):
            return None
        out = self.session.run(None, {self.input: feats[None]})[0][0]
        norm = float(np.linalg.norm(out))
        return out / norm if norm else None

    def regions(self, audio):
        return [(r['start'] / RATE, r['end'] / RATE) for r in self.speech(audio, self.vad)]

    def windows(self, audio, regions):
        """(start, end, embedding) for each WINDOW of speech, HOP apart, within the speech regions."""
        found = []
        for start, end in regions:
            if end - start < 0.4:
                continue
            at = start
            while True:
                stop = min(end, at + WINDOW)
                if stop - at >= 0.4:
                    vector = self.embed(audio[int(at * RATE):int(stop * RATE)])
                    if vector is not None:
                        found.append((at, stop, vector))
                if stop >= end:
                    break
                at += HOP
                if end - at < WINDOW / 2:  # the last short bit: one window ending at the region's end
                    at = max(start, end - WINDOW)
        return found

    def owner_profile(self, audio):
        """The owner's voice in one of their own clips: the mean of its windows' embeddings, unit length."""
        np = self.np
        found = self.windows(audio, self.regions(audio))
        if not found:
            return None
        mean = np.mean([v for _, _, v in found], axis=0)
        return mean / np.linalg.norm(mean)

    def label(self, audio, owner, others):
        """Turns in this chunk: who spoke from when to when. Each window is the owner's when it is close to their
        profile; the rest are grouped by voice (earlier voices of this piece first, then new ones), smoothed, and cut
        into turns at the changes, shorter ones folded into their neighbor."""
        np = self.np
        regions = self.regions(audio)
        found = self.windows(audio, regions)
        if not found:
            return [], others
        vectors = np.array([v for _, _, v in found])
        owner_vec = np.asarray(owner, dtype=np.float32) if owner else None
        known = [np.asarray(o, dtype=np.float32) for o in others]
        counts = [1.0] * len(known)
        who = []
        for vector in vectors:
            if owner_vec is not None and float(vector @ owner_vec) >= OWNER_MATCH:
                who.append('you')
                continue
            scores = [float(vector @ (k / np.linalg.norm(k))) for k in known]
            best = int(np.argmax(scores)) if scores else -1
            if best >= 0 and scores[best] >= SAME_VOICE:
                known[best] = known[best] + vector * (1.0 / (counts[best] + 1))  # a running mean of that voice
                counts[best] += 1
                who.append(best)
            else:
                known.append(vector.copy())
                counts.append(1.0)
                who.append(len(known) - 1)
        who = self.smooth(who)
        # each speech region in 0.25 s steps, labeled by the windows covering it (the nearest one where none does)
        turns = []
        step = 0.25
        for start, end in regions:
            at = start
            while at < end:
                stop = min(end, at + step)
                middle = (at + stop) / 2
                near = min(range(len(found)), key=lambda i: (0 if found[i][0] <= middle <= found[i][1] else 1,
                                                              abs((found[i][0] + found[i][1]) / 2 - middle)))
                if turns and turns[-1][2] == who[near] and at - turns[-1][1] < 1.0:
                    turns[-1][1] = stop
                else:
                    turns.append([at, stop, who[near]])
                at = stop
        turns = self.fold(turns)
        used = sorted({t[2] for t in turns if t[2] != 'you'})
        keep = list(range(len(others))) + [i for i in used if i >= len(others)]
        renumber = {old: new for new, old in enumerate(keep)}
        kept = [(known[i] / np.linalg.norm(known[i])).tolist() for i in keep]
        return [[round(s, 2), round(e, 2), w if w == 'you' else renumber[w]] for s, e, w in turns], kept

    @staticmethod
    def smooth(who):
        """A lone window between two of the same voice takes theirs."""
        out = list(who)
        for i in range(1, len(out) - 1):
            if out[i - 1] == out[i + 1] != out[i]:
                out[i] = out[i - 1]
        return out

    @staticmethod
    def fold(turns):
        """Turns under MIN_TURN join the longer neighbor; neighbors of one voice become one turn."""
        turns = [list(t) for t in turns]
        changed = True
        while changed and len(turns) > 1:
            changed = False
            for i, (start, end, _) in enumerate(turns):
                if end - start >= MIN_TURN:
                    continue
                before = turns[i - 1] if i else None
                after = turns[i + 1] if i + 1 < len(turns) else None
                into = before if after is None or (before and before[1] - before[0] >= after[1] - after[0]) else after
                into[0], into[1] = min(into[0], start), max(into[1], end)
                del turns[i]
                changed = True
                break
            merged = []
            for turn in turns:
                if merged and merged[-1][2] == turn[2]:
                    merged[-1][1] = max(merged[-1][1], turn[1])
                else:
                    merged.append(turn)
            turns = merged
        return turns


def main(model_path, threads):
    import numpy as np
    labeler = Labeler(model_path, threads)
    out = sys.stdout
    out.write(json.dumps({'ready': True}) + '\n')
    out.flush()
    source = sys.stdin.buffer
    while True:
        line = source.readline()
        if not line:
            return
        try:
            head = json.loads(line)
            size = int(head['bytes'])
            raw = source.read(size)
            if len(raw) != size:
                return
            audio = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
            if head.get('op') == 'embed':
                profile = labeler.owner_profile(audio)
                answer = {'embedding': profile.tolist() if profile is not None else None, 'seconds': round(len(audio) / RATE, 2)}
            else:
                turns, others = labeler.label(audio, head.get('owner'), head.get('others') or [])
                answer = {'turns': turns, 'others': others}
        except Exception as error:  # one bad request never ends the worker; the service says what went wrong
            answer = {'error': type(error).__name__}
        out.write(json.dumps(answer) + '\n')
        out.flush()


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2)
