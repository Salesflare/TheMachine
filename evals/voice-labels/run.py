"""Voice labels eval (machine/voice/voice_labels_worker.py): synthetic conversations from mini LibriSpeech dev-clean-2 (public read
speech, CC BY 4.0) with known turns, labeled 30 s at a time as Listen all day sends them, scored by turn.

Each conversation has an "owner" with three short clips of their own as the profile (as Voice input clips would give
it), and one to three other people, 2 to 3 minutes of turns from 1 to 14 s with short pauses, the others 4 dB quieter
than the owner (further from the watch) and noise at 20 dB below the speech. Speakers are split in two halves: the
thresholds are tuned on one (`grid`, the dev conversations) and reported on the other (`test`). Run it under Voice
input's own virtualenv (it needs numpy, onnxruntime and faster-whisper), in a memory-capped scope:

    systemd-run --user --scope -p MemoryMax=4G nice -n 19 <data>/voice/env/bin/python evals/voice-labels/run.py \
        --model <speaker model .onnx> --data <folder> [grid | test]

Downloads the 126 MB corpus once into --data and needs the `flac` command to decode it. Scores: turn accuracy (each
reference turn's label is the one covering most of it, other people mapped to the labels that fit best), owner turn
accuracy ("You" or not), You precision and recall, and the CPU and memory it took per hour of audio."""
import argparse
import itertools
import json
import random
import resource
import subprocess
import sys
import tarfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))
import numpy as np  # noqa: E402
from machine.voice import voice_labels_worker as worker  # noqa: E402

CORPUS = 'https://www.openslr.org/resources/31/dev-clean-2.tar.gz'
RATE, CHUNK = 16000, 30.0


def corpus(data):
    """{speaker: [flac paths]} of mini LibriSpeech dev-clean-2, downloaded once."""
    folder = data / 'LibriSpeech' / 'dev-clean-2'
    if not folder.exists():
        data.mkdir(parents=True, exist_ok=True)
        archive = data / 'dev-clean-2.tar.gz'
        urllib.request.urlretrieve(CORPUS, archive)
        with tarfile.open(archive) as tar:
            tar.extractall(data, filter='data')
    return {p.name: sorted(p.glob('*/*.flac')) for p in sorted(folder.iterdir())}


def decode(path):
    raw = subprocess.run(['flac', '-d', '-c', '-s', '--force-raw-format', '--endian=little', '--sign=signed', str(path)],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


def conversations(data):
    """The set, made the same way each time (fixed seeds): (dev, test) lists of {audio, enroll, turns, seconds}."""
    utts = corpus(data)
    rng = random.Random(20261221)
    speakers = list(utts)
    rng.shuffle(speakers)
    cache = {}

    def audio(path):
        if path not in cache:
            cache[path] = decode(path)
        return cache[path]

    out = {'dev': [], 'test': []}
    for split, pool, count in (('dev', speakers[:13], 24), ('test', speakers[13:], 36)):
        for n in range(count):
            owner = pool[n % len(pool)]
            k = 1 + n % 3
            others = rng.sample([s for s in pool if s != owner], k)
            files = list(utts[owner])
            rng.shuffle(files)
            enroll = [audio(f)[:int(RATE * rng.uniform(6, 14))] for f in files[:3]]
            pools = {owner: files[3:], **{o: list(utts[o]) for o in others}}
            parts, turns, at, last, total = [], [], 0.0, None, rng.uniform(120, 180)
            while at < total:
                choices = [owner, *others]
                weights = [0.45 if s == owner else 0.55 / k for s in choices]
                spk = last
                while spk == last:
                    spk = rng.choices(choices, weights)[0]
                clip = audio(rng.choice(pools[spk]))
                length = min(len(clip) / RATE, rng.choice([rng.uniform(1.0, 3.0), rng.uniform(3, 8), rng.uniform(6, 14)]))
                begin = rng.uniform(0, max(0.0, len(clip) / RATE - length))
                piece = clip[int(begin * RATE):int((begin + length) * RATE)].copy() * (1.0 if spk == owner else 10 ** (-4 / 20))
                gap = rng.uniform(0.15, 0.7)
                parts.append(np.zeros(int(gap * RATE), dtype=np.float32))
                at += gap
                parts.append(piece)
                turns.append([at, at + len(piece) / RATE, 'you' if spk == owner else spk])
                at += len(piece) / RATE
                last = spk
            mix = np.concatenate(parts)
            rms = float(np.sqrt(np.mean(np.concatenate([c for c in parts if np.any(c)]) ** 2)))
            mix = mix + np.random.default_rng(n + (0 if split == 'dev' else 1000)).normal(0, rms / 10, len(mix)).astype(np.float32)
            out[split].append({'audio': np.clip(mix, -1, 1).astype(np.float32), 'enroll': enroll, 'turns': turns,
                               'seconds': len(mix) / RATE})
    return out['dev'], out['test']


class Cached(worker.Labeler):
    """The worker's labeler, with each chunk's speech regions and embeddings kept, so a threshold grid embeds once."""
    key, memo = None, {}

    def regions(self, audio):
        if ('r', self.key) not in self.memo:
            self.memo[('r', self.key)] = super().regions(audio)
        return self.memo[('r', self.key)]

    def windows(self, audio, regions):
        if self.key not in self.memo:
            self.memo[self.key] = super().windows(audio, regions)
        return self.memo[self.key]


def label(lab, n, conv):
    """[(start, end, who)] for one conversation, 30 s at a time, with the profile from its owner's clips weighted by
    length (as voice_labels.learn keeps it)."""
    total = 0
    for i, clip in enumerate(conv['enroll']):
        lab.key = (n, 'enroll', i)
        found = lab.windows(clip, lab.regions(clip))
        if found:
            total = total + np.mean([v for _, _, v in found], axis=0) * len(clip)
    owner = (total / np.linalg.norm(total)).tolist()
    audio, others, hyp = conv['audio'], [], []
    for c in range(int(np.ceil(len(audio) / RATE / CHUNK))):
        lab.key = (n, c)
        turns, others = lab.label(audio[int(c * CHUNK * RATE):int((c + 1) * CHUNK * RATE)], owner, others)
        hyp += [(s + c * CHUNK, e + c * CHUNK, w) for s, e, w in turns]
    return hyp


def score(convs, hyps):
    ok = owner_ok = count = tp = fp = fn = 0
    for conv, hyp in zip(convs, hyps):
        refs = conv['turns']
        votes = []
        for s, e, _ in refs:
            tally = {}
            for hs, he, hw in hyp:
                if min(e, he) > max(s, hs):
                    tally[hw] = tally.get(hw, 0) + min(e, he) - max(s, hs)
            votes.append(tally)
        ref_others = sorted({r[2] for r in refs if r[2] != 'you'})
        hyp_others = sorted({h[2] for h in hyp if h[2] != 'you'})
        best = max((dict(zip(ref_others, p)) for p in itertools.permutations(hyp_others + [None] * len(ref_others), len(ref_others))),
                   key=lambda mp: sum(v.get('you' if r[2] == 'you' else mp[r[2]], 0) for r, v in zip(refs, votes)))
        for r, v in zip(refs, votes):
            want = 'you' if r[2] == 'you' else best[r[2]]
            got = max(v, key=v.get) if v else None
            count += 1
            ok += got == want
            owner_ok += (r[2] == 'you') == (got == 'you')
            tp += r[2] == 'you' and got == 'you'
            fp += r[2] != 'you' and got == 'you'
            fn += r[2] == 'you' and got != 'you'
    return {'turn_accuracy': round(ok / count, 3), 'owner_turn_accuracy': round(owner_ok / count, 3),
            'you_precision': round(tp / max(1, tp + fp), 3), 'you_recall': round(tp / max(1, tp + fn), 3), 'turns': count}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', required=True)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('mode', nargs='?', default='test', choices=('grid', 'test'))
    args = parser.parse_args()
    dev, test = conversations(args.data)
    lab = Cached(args.model, 2)
    if args.mode == 'grid':
        found = []
        for owner_t, same_t in itertools.product((0.3, 0.35, 0.4, 0.45, 0.5, 0.55), (0.1, 0.15, 0.2, 0.25, 0.3, 0.35)):
            worker.OWNER_MATCH, worker.SAME_VOICE = owner_t, same_t
            result = score(dev, [label(lab, n, c) for n, c in enumerate(dev)])
            found.append((result['turn_accuracy'], owner_t, same_t))
            print(json.dumps({'owner_match': owner_t, 'same_voice': same_t, **result}), flush=True)
        print('best', sorted(found, reverse=True)[:3])
        return
    cpu, wall = time.process_time(), time.time()
    hyps = [label(lab, 1000 + n, c) for n, c in enumerate(test)]
    cpu, wall = time.process_time() - cpu, time.time() - wall
    hours = sum(c['seconds'] for c in test) / 3600
    print(json.dumps({'model': Path(args.model).name, 'owner_match': worker.OWNER_MATCH, 'same_voice': worker.SAME_VOICE,
                      'audio_hours': round(hours, 2), **score(test, hyps), 'cpu_seconds_per_audio_hour': round(cpu / hours),
                      'wall_seconds_per_audio_hour': round(wall / hours),
                      'peak_memory_mb': round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)}))


if __name__ == '__main__':
    main()
