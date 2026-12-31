"""The small speech model on this Machine: Telegram's TinyASR (https://huggingface.co/TelegramMessenger/TinyASR, Apache 2.0), in our own
program (engine/src/hear.rs), so with no Python packages. A language pack is about 35 MB and comes down when somebody first speaks that
language, at a fixed revision and checked against its SHA-256. The sound is only ever in memory and never leaves this Machine.

Behind `voice_tiny` in config.json. It does what faster-whisper did here, and what that kept on disk goes once this one has worked
WORKED times. Where the engine's program is from before it could, faster-whisper goes on."""
from __future__ import annotations

import contextlib
import functools
import gzip
import hashlib
import io
import json
import logging
import os
import subprocess
import threading
import time
import urllib.request
from pathlib import Path

from machine import feature_flags
from machine.voice import own_voice, pauses, voice_input

LOG = logging.getLogger('personal-assistant')
FLAG = 'voice_tiny'
REPO, REVISION = 'TelegramMessenger/TinyASR', '0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239'
# {file: (its size and SHA-256 as it comes down, gzip)}
FILES = {
    'tinylid.bin': (3877996, '40237963d6012b31ac8a62a3efe887f0a1a1a07ed6dd99bf0b3e48b739029876'),      # which language it is
    'silero_vad.onnx': (1936861, '4f4fd094f7d05a852d037c5c190c91fd2c0b87047f4f788da63ad7322e7fbc13'),  # where somebody speaks
    'en-es-it-pt.tzf': (32201841, '7f2dcfcf16abd076769291aff538afa48ae08697c1ec69b90c7b9896f28b2e20'),
    'fr-de.tzf': (32274593, 'bad824503ae2250abab9004e36e863746e540209e01200a2294314e185a6b226'),
    'nl-sv-no-da-is-af.tzf': (38278216, 'f3953e13b986071c11fc333ae6d9ca973fc0a67e9364fb5203e4ac7082e8d234'),
    'en-ru-uk.tzf': (33400935, '5215d4e6c90b9c119f1267862d83833ba5b6ea9c28c5df4ebefe4265e26f2f53'),
    'zh.tzf': (37248428, '533cd1ccf30fc6f4e0308dfa81f80f0323bacc51a927c1850a24e7a8e176bb59'),
    'ja.tzf': (38764152, 'a45ae9ceefd835f445129186d305162ee40a2c7603b2c8bd762e4a51cbb303d7'),
    'ko.tzf': (37771646, '90628502ceb88b0d06f7d47a0d01f2a2c5be7ff5df940050c8a58837396a24f0'),
}
ALWAYS = ('tinylid.bin', 'silero_vad.onnx')
PACKS = {'en': 'en-es-it-pt.tzf', 'es': 'en-es-it-pt.tzf', 'it': 'en-es-it-pt.tzf', 'pt': 'en-es-it-pt.tzf', 'fr': 'fr-de.tzf', 'de': 'fr-de.tzf',
         'nl': 'nl-sv-no-da-is-af.tzf', 'ru': 'en-ru-uk.tzf', 'zh': 'zh.tzf', 'ja': 'ja.tzf', 'ko': 'ko.tzf'}
UNPACKED = 80_000_000   # bytes, at most, of one file
ROOM = 300_000_000      # bytes free before a download starts
BROKEN = 3              # times in a row it didn't start or answer: then faster-whisper does the work until the service starts again
WORKED = 10             # clips with words in them before faster-whisper's files go
_downloads = threading.Lock()


def program(config):
    from machine.engine import host
    return str(host.program(config))


def on(config):
    return (feature_flags.on(config, FLAG) or own_voice.on(config) and FLAG not in config) and able(program(config))


@functools.lru_cache(maxsize=4)
def able(program):
    """Whether this program has the model in it: one from before exits with 2 at a word it doesn't know, before it reads a thing."""
    try:
        return subprocess.run([program, 'hear', '--can'], stdin=subprocess.DEVNULL, capture_output=True, env={}, timeout=10).stdout.strip() == b'yes'
    except (OSError, subprocess.SubprocessError):
        return False


class Tiny:
    """The packs on disk, the program while it runs, and the clips it turns into text."""

    def __init__(self, root, config=None, opener=urllib.request.urlopen, popen=subprocess.Popen):
        self.root, self.config, self.open, self.popen = Path(root) / 'tiny', config or {}, opener, popen
        self.work = threading.Lock()  # one clip at a time
        self.worker, self.used, self.timer, self.misses = None, 0.0, None, 0

    @property
    def broken(self):
        return self.misses >= BROKEN

    def has(self, name):
        return (self.root / name).exists()  # it gets its name only once its checksum was right (_get)

    def packs(self):
        return {language: name for language, name in PACKS.items() if self.has(name)}

    def ready(self, language=''):
        """Whether it can do this language; without one, any at all: which one it is, only the sound says."""
        return all(map(self.has, ALWAYS)) and (self.has(PACKS[language]) if language in PACKS else bool(self.packs()))

    def get(self, languages, progress=lambda done, total: None):
        """Downloads what these languages need and isn't here. Raises RuntimeError with words for the owner."""
        with _downloads:
            names = [name for name in dict.fromkeys([*ALWAYS, *(PACKS[code] for code in languages if code in PACKS)]) if not self.has(name)]
            total, done = sum(FILES[name][0] for name in names), 0
            self.root.mkdir(parents=True, exist_ok=True, mode=0o700)
            for name in names:
                self._get(name, lambda count, before=done: progress(before + count, total))
                done += FILES[name][0]

    def _get(self, name, progress):
        size, digest = FILES[name]
        call = urllib.request.Request(f'https://huggingface.co/{REPO}/resolve/{REVISION}/models/{name}.gz', headers={'User-Agent': 'TheMachine'})
        packed = bytearray()  # nothing opens it before its size and checksum are right
        try:
            with self.open(call, timeout=60) as response:
                while len(packed) <= size and (chunk := response.read(1 << 20)):
                    packed += chunk
                    progress(len(packed))
        except OSError as error:
            raise RuntimeError('The voice model couldn’t be downloaded. Check the internet connection, then try again.') from error
        if len(packed) != size or hashlib.sha256(packed).hexdigest() != digest:
            raise RuntimeError('The voice model didn’t download correctly. Try again.')
        part = self.root / (name + '.part')
        with gzip.open(io.BytesIO(packed)) as source, open(part, 'wb') as out:
            written = 0
            while chunk := source.read(1 << 20):
                written += len(chunk)
                if written > UNPACKED:
                    raise RuntimeError('The voice model didn’t download correctly. Try again.')
                out.write(chunk)
        part.replace(self.root / name)

    def warm(self):
        def start():
            with contextlib.suppress(OSError, ValueError, TimeoutError, EOFError), self.work:
                self._running()
                self._idle()
        if self.ready() and not (self.worker and self.worker.poll() is None):
            threading.Thread(target=start, daemon=True, name='voice-warm-worker').start()

    def heard(self, frames, language='', timeout=60):
        """`hear` for a clip cut at its pauses, each piece in the language it is in: it writes one language at a time, so in one go a sentence
        in another one is lost or garbled (docs/voice.md). 'missing' is a set then, also next to a text: its pack is for the next time."""
        pieces, answers, missing, at = pauses.cut(frames), [], set(), 0
        for piece in pieces:
            if (said := self.hear(piece, language, timeout)) is None:
                return None
            missing |= {said['missing']} if said.get('missing') else set()
            answers.append((at, piece, said))
            at += len(piece) / 2 / pauses.RATE
        spoken = {}
        for _, _, said in answers:
            if said.get('text'):
                spoken[said['language']] = spoken.get(said['language'], 0) + len(said['text'])
        if missing and not spoken:
            return {'missing': missing}
        main, texts, words = max(spoken, key=spoken.get, default=None), [], []
        for start, piece, said in answers:
            if said.get('missing'):  # a few words in a language nobody spoke here before, or a wrong guess at one
                said = self.hear(piece, main, timeout) or {}
            texts.append(str(said.get('text') or '').strip())
            words += [[word, begin + start, end + start, joined] for word, begin, end, joined in said.get('words') or []]
        return {'text': ' '.join(filter(None, texts)), 'language': main, 'words': words, **({'missing': missing} if missing else {})}

    def hear(self, frames, language='', timeout=60):
        """{'text', 'language', 'words': [[word, from, to, joined to the one before], …]}, {'missing': language} when its pack isn't here, or
        None when it didn't work."""
        head = {'bytes': len(frames), 'language': language or None, 'languages': list(PACKS), 'packs': self.packs()}
        with self.work:
            try:
                process = self._running()
                process.stdin.write(json.dumps(head).encode() + b'\n')
                process.stdin.write(frames)
                process.stdin.flush()
                answer = voice_input.Voice._line(process, timeout)
            except (OSError, ValueError, TimeoutError, EOFError) as error:
                LOG.warning('voice: the model here stopped error=%s', type(error).__name__)
                self.stop()
                self.misses += 1
                return None
            finally:
                self._idle()
        if 'text' not in answer and 'missing' not in answer:
            LOG.warning('voice: the model here failed code=%s', str(answer.get('error'))[:40])
            self.misses += 1
            return None
        self.misses = 0
        if answer.get('text'):
            self._worked()
        return answer

    def _running(self):
        if not (self.worker and self.worker.poll() is None):
            command = [program(self.config), 'hear', str(self.root), str(max(1, min(4, os.cpu_count() or 2)))]
            self.worker = self.popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env={}, cwd=str(self.root))
            if not voice_input.Voice._line(self.worker, 30).get('ready'):
                raise EOFError
        return self.worker

    def _worked(self):
        """Counts, and once it has worked often enough here faster-whisper's models go (a download brings them back)."""
        kept = self.root / 'worked'
        try:
            count = int(kept.read_text()) if kept.exists() else 0
            if count >= WORKED:
                return
            kept.write_text(str(count + 1))
        except (OSError, ValueError):
            return
        if count + 1 == WORKED:
            voice_input.forget_whisper(self.root.parent, self.config)

    def _idle(self):
        self.used = time.monotonic()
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
                process.wait(2)
            except subprocess.TimeoutExpired:
                process.kill()
