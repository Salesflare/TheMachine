"""Voice labels: who said what in Listen all day's notes, told apart by voice on this Machine (an owner-only experiment,
listen_voice_labels in config.json, on top of Listen all day; machine/app/wear.py uses it, docs/voice.md says how).

- The owner's voice profile is learned only from their own Voice input clips (the mic in the dashboard's message boxes,
  machine/app/voice.py): one short list of numbers (the mean of each clip's voice embedding), kept in voice/labels/
  you.json next to the database, never sent anywhere. Settings, General, Voice input shows it with a Delete button
  (`forget`). Without one (or under PROFILE_SECONDS of speech in it) nothing is labeled.
- Each Listen all day chunk is split into turns on this Machine (machine/voice/voice_labels_worker.py, in Voice input's own virtualenv
  with its numpy and onnxruntime): a turn close to the profile is "You"; the other voices are "Speaker 2", "Speaker 3"
  and on. Those voices are kept only in the piece's memory while it is being received (wear.py's session), so the same
  person keeps their number through the piece, and go with it: no voiceprint of anyone else is ever written down.
- The speaker model is one ONNX file (MODEL) from Hugging Face at a pinned revision, checked against its SHA-256, in
  voice/labels/. It gets ready in the background the first time it's needed (after Voice input's packages, `prepare`);
  until then chunks go unlabeled.
- The worker runs one chunk at a time, at a lower priority (voice_input.lowered), with THREADS threads and, on Linux,
  at most MEMORY of address space, and stops after voice_input.IDLE_SECONDS without work."""
from __future__ import annotations

import contextlib
import hashlib
import json
import os
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

import timeutil
from machine.voice import voice_input

KEY = 'listen_voice_labels'
ROOT = Path(__file__).resolve().parents[2]
# WeSpeaker's ResNet34 (VoxCeleb, CC BY 4.0) as ONNX, from sherpa-onnx's collection: ahead of
# WeSpeaker's CAM++ on held-out speakers (evals/voice-labels/README.md)
MODEL = {'repo': 'csukuangfj/speaker-embedding-models', 'revision': '7829dca2f727a909e19d85983779c16db91a8f98',
         'name': 'wespeaker_en_voxceleb_resnet34_LM.onnx', 'size': 26530589,
         'sha256': 'ce2c5db3fb2c438f1d58de35577c951bc27ea0d41ef74968de4a480a1a59e39b'}
THREADS = 2
MEMORY = 2 * 1024 ** 3      # address space the worker may use (it needs about 1 GB of it, and 150 MB of memory)
PROFILE_SECONDS = 20        # speech in the owner's profile before it labels anything
LEARN_SECONDS = 3           # shorter clips say too little about a voice
PROFILE_CAP = 600           # seconds the profile weighs at most, so newer clips keep counting
YOU = 'You'


def on(config):
    """Whether voice labels are on: the owner's own config.json, on top of Listen all day; never offered."""
    return config.get('wear_listen_all_day') is True and config.get(KEY) is True


def speaker(who):
    """A turn's label: "You", else "Speaker 2" and on (the owner is the first)."""
    return YOU if who == 'you' else f'Speaker {int(who) + 2}'


def _capped():
    """Before the worker starts (Linux): a ceiling on its address space, so a runaway can never push the Machine into
    swap or the out-of-memory killer; it fails alone instead."""
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY, MEMORY))


class VoiceLabels:
    """The speaker model's preparation, its worker, the owner's profile and the turns of a chunk."""

    def __init__(self, voice, opener=urllib.request.urlopen, popen=subprocess.Popen):
        self.voice, self.open, self.popen = voice, opener, popen
        self.lock, self.work = threading.Lock(), threading.Lock()
        self.preparing = False
        self.worker = None
        self.used = 0.0
        self.timer = None

    @property
    def root(self):
        return self.voice.root / 'labels'

    @property
    def model_path(self):
        return self.root / MODEL['name']

    @property
    def profile_path(self):
        return self.root / 'you.json'

    def packages(self):
        """Voice input's virtualenv is there with today's packages (numpy, onnxruntime and faster-whisper's VAD)."""
        try:
            done = json.loads(self.voice.ready_file().read_text())
        except (OSError, ValueError):
            return False
        return done.get('packages') == voice_input.requirements_key() and voice_input.python_in(self.voice.env).exists()

    def ready(self):
        return self.packages() and self.model_path.exists() and self.model_path.stat().st_size == MODEL['size']

    def prepare(self):
        """Download the speaker model in the background (once at a time). Voice input's packages come first: where they
        aren't there yet (a Machine that transcribes with OpenAI), Voice input prepares them, with its smaller model."""
        if not self.packages():
            self.voice.prepare('base', whisper=True)
            return
        with self.lock:
            if self.preparing or self.ready():
                return
            self.preparing = True
        threading.Thread(target=self._prepare, name='voice-labels-prepare', daemon=True).start()

    def _prepare(self):
        try:
            self.root.mkdir(parents=True, exist_ok=True, mode=0o700)
            part, sha = self.model_path.with_name(MODEL['name'] + '.part'), hashlib.sha256()
            url = voice_input.HF.format(repo=MODEL['repo'], revision=MODEL['revision'], name=MODEL['name'])
            with self.open(urllib.request.Request(url, headers={'User-Agent': 'TheMachine'}), timeout=60) as response, \
                    open(part, 'wb') as out:
                while chunk := response.read(1 << 20):
                    sha.update(chunk)
                    out.write(chunk)
            if sha.hexdigest() != MODEL['sha256']:
                part.unlink(missing_ok=True)
                return
            part.replace(self.model_path)
        except OSError:
            pass   # tried again the next time a chunk or clip comes
        finally:
            with self.lock:
                self.preparing = False

    # ------------------------------------------------------------------ the owner's profile
    def profile(self):
        """{'vector', 'seconds', 'clips', 'updated_at'} or None."""
        try:
            kept = json.loads(self.profile_path.read_text())
        except (OSError, ValueError):
            return None
        return kept if isinstance(kept, dict) and isinstance(kept.get('vector'), list) else None

    def view(self):
        """What Settings shows: how much of the owner's voice the profile holds, and whether it labels yet."""
        kept = self.profile() or {}
        seconds = float(kept.get('seconds') or 0)
        return {'clips': int(kept.get('clips') or 0), 'seconds': round(seconds), 'labels': seconds >= PROFILE_SECONDS}

    def forget(self):
        """Settings' Delete: the profile is gone; the next Voice input clip starts a new one."""
        with self.lock:
            self.profile_path.unlink(missing_ok=True)

    def learn(self, frames):
        """One of the owner's own Voice input clips (16 kHz mono 16-bit PCM) adds to their profile. Never raises."""
        seconds = len(frames) / (voice_input.RATE * 2)
        if seconds < LEARN_SECONDS:
            return False
        if not self.ready():
            self.prepare()
            return False
        try:
            answer = self._ask({'op': 'embed'}, frames, 30 + seconds)
        except (OSError, ValueError, TimeoutError, EOFError):
            return False
        vector = answer.get('embedding')
        if not vector:
            return False
        with self.lock:
            kept = self.profile() or {}
            weight = min(float(kept.get('seconds') or 0), PROFILE_CAP)
            old = kept.get('vector') if len(kept.get('vector') or []) == len(vector) else None
            mixed = [((o * weight) if old else 0) + v * seconds for o, v in zip(old or vector, vector)]
            norm = sum(x * x for x in mixed) ** 0.5 or 1.0
            saved = {'vector': [round(x / norm, 6) for x in mixed], 'seconds': round(float(kept.get('seconds') or 0) + seconds, 1),
                     'clips': int(kept.get('clips') or 0) + 1, 'updated_at': timeutil.stamp(),
                     'model': MODEL['name']}
            self.root.mkdir(parents=True, exist_ok=True, mode=0o700)
            part = self.profile_path.with_suffix('.part')
            part.write_text(json.dumps(saved))
            os.chmod(part, 0o600)
            part.replace(self.profile_path)
        return True

    # ------------------------------------------------------------------ a chunk's turns
    def turns(self, frames, others):
        """([[start, end, who], ...], others) for one Listen all day chunk: who "you" or the index into others (the voices
        heard earlier in this piece, then new ones). None when it can't tell yet: no model, or no profile with enough
        of the owner's voice in it (then the chunk goes unlabeled, as without the experiment)."""
        kept = self.profile()
        if not kept or float(kept.get('seconds') or 0) < PROFILE_SECONDS or kept.get('model') != MODEL['name']:
            return None
        if not self.ready():
            self.prepare()
            return None
        try:
            answer = self._ask({'op': 'label', 'owner': kept['vector'], 'others': others or []}, frames,
                               30 + len(frames) / (voice_input.RATE * 2))
        except (OSError, ValueError, TimeoutError, EOFError):
            return None
        if answer.get('error') or not isinstance(answer.get('turns'), list):
            return None
        return answer['turns'], answer.get('others') or []

    # ------------------------------------------------------------------ the worker
    def _ask(self, head, frames, timeout):
        with self.work:
            try:
                process = self._worker()
                process.stdin.write(json.dumps({**head, 'bytes': len(frames)}).encode() + b'\n')
                process.stdin.write(frames)
                process.stdin.flush()
                return voice_input.Voice._line(process, timeout)
            except (OSError, ValueError, TimeoutError, EOFError):
                self.stop()
                raise
            finally:
                self.used = time.monotonic()
                self._idle()

    def _worker(self):
        if self.worker and self.worker.poll() is None:
            return self.worker
        self.stop()
        command, low = voice_input.lowered([str(voice_input.python_in(self.voice.env)), str(ROOT / 'machine/voice/voice_labels_worker.py'),
                                            str(self.model_path), str(THREADS)])
        if sys.platform.startswith('linux'):
            low['preexec_fn'] = _capped
        self.worker = self.popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                 cwd=str(self.root), **low)
        if not voice_input.Voice._line(self.worker, 120).get('ready'):
            raise EOFError()
        return self.worker

    def _idle(self):
        if self.timer:
            self.timer.cancel()
        self.timer = threading.Timer(voice_input.IDLE_SECONDS, self._maybe_stop)
        self.timer.daemon = True
        self.timer.start()

    def _maybe_stop(self):
        if time.monotonic() - self.used >= voice_input.IDLE_SECONDS - 1 and self.work.acquire(blocking=False):
            try:
                self.stop()
            finally:
                self.work.release()

    def stop(self):
        process, self.worker = self.worker, None
        if process:
            with contextlib.suppress(OSError, ValueError):
                process.stdin.close()
            try:
                process.wait(5)
            except subprocess.TimeoutExpired:
                process.kill()
