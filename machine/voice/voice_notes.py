"""A WhatsApp voice note written down: through OpenClaw's own transcription, straight to OpenAI where that is the same, or on
Included AI through the control plane (`way`). Without OpenClaw: by a speech model of the owner's own, on Included AI, or by the
one on this computer. What is kept of it is machine/sources/whatsapp_voice.py, and the audio never is."""
from __future__ import annotations

import array
import functools
import json
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from machine import feature_flags, file_text, openclaw_cli, openclaw_off
from machine.ai.reach import NO_REDIRECTS
from machine.sources import reading as sources
import models
from machine.owner_error import OwnerError
from machine.voice import cloud_voice, left_out, own_voice, voice_input

TEXT_LIMIT = 8000
TIMEOUT = 180
LONGEST = 600                  # seconds of a note, as whatsapp_voice.MAX_SECONDS
FLAG = 'whatsapp_voice_included'  # config.json: voice notes on Included AI (included); on by default
PIECE = 25                     # seconds, about, of a note for the speech model here at once: whoever dictates meanwhile waits for one of them
PACK = 60                      # seconds, at most, a note waits for the download of the language it is in
HOLD = 3600                    # seconds, at most, before a control plane that said not now is asked again


class NotNow(openclaw_cli.SlotBusy):
    """The control plane takes no clip now (the month's or the minute's limit, or it is off there): nothing was written
    down and it is nobody's clip's fault. wait: seconds until it is worth asking again."""
    def __init__(self, wait):
        super().__init__('included', 0)
        self.wait = wait


def way(config, run=openclaw_cli.try_run, voice=None):
    """What writes voice notes down here: 'included' on Included AI, else 'openclaw' when it has an audio provider, or
    None. Raises openclaw_cli.SlotBusy as ready does. OpenClaw isn't asked on Included AI: it lists OpenAI as configured
    there with no key or sign-in at all, then writes nothing down (OpenClaw 2026.11.33, on a real Machine). Without OpenClaw a speech model the owner
    listed comes first, then 'azure' (cloud_voice.py), and last 'local': the one on this computer (voice, voice_input.Voice), once it is ready."""
    if openclaw_off.on(config) and (own := voice_input.direct(config, picked=False)) and own.kind() != 'openai':
        return 'openclaw'  # what `transcribe` does: here it goes straight there
    if own_voice.ready(config):
        return 'azure'
    if feature_flags.on(config, FLAG) and models.included(config) and _included_url(config):
        return 'included'
    if ready(config, run):
        return 'openclaw'
    if cloud_voice.ready(config):  # with any AI, once the owner agreed
        return 'azure'
    return kept_here(config, voice) if openclaw_off.on(config) or own_voice.on(config) else None


def kept_here(config, voice):
    """'local' when the model on this computer can do it, else None."""
    return 'local' if voice and _model(voice) and opens(config) else None


def _model(voice):
    """The most accurate one that is ready."""
    return next((model for model in ('small', 'base') if voice.ready(model)), None)


def opens(config):
    """Whether the engine here can open a voice note: one from before it could, can't."""
    from machine.engine import host
    return _opens(str(host.program(config)))


@functools.lru_cache(maxsize=4)
def _opens(program):
    from machine.engine import hearing
    return bool(_pcm(program, hearing.CLIP))


def pcm(config, path):
    from machine.engine import host
    return _pcm(str(host.program(config)), path)


def _pcm(program, path):
    """A voice note as 16 kHz mono PCM, or b''. The engine's program opens it, in a process of its own (engine/src/sound.rs): others send these."""
    try:
        with open(path, 'rb') as note:
            made = subprocess.run([program, 'pcm', str(LONGEST)], stdin=note, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env={}, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return b''
    return made.stdout if made.returncode == 0 else b''


def _pieces(frames):
    """PIECE seconds each, about: cut where the last 10 seconds of one are quietest, so never in a word."""
    step, sound = voice_input.RATE // 5, array.array('h', frames)  # 0.2 s
    while len(sound) > (PIECE + 5) * voice_input.RATE:
        at = min(range((PIECE - 10) * voice_input.RATE, PIECE * voice_input.RATE, step), key=lambda at: sum(map(abs, sound[at:at + step]))) + step // 2
        yield sound[:at].tobytes()
        sound = sound[at:]
    yield sound.tobytes()


def here(config, voice, path, seen=None):
    """What was said in one clip, by the speech model on this computer: nothing leaves it. The text, or None when it didn't work."""
    model, frames, said, language = _model(voice), pcm(config, path), [], None
    if not model or not frames:
        return None
    try:
        for piece in _pieces(frames):
            try:
                heard = voice.transcribe(piece, model, language, voice_input.timeout_for(len(piece) / 2 / voice_input.RATE))
            except voice_input.NotReady:  # the first time somebody speaks this language: its pack is a matter of seconds
                until = time.monotonic() + PACK
                while voice.status(model)['state'] == 'preparing' and time.monotonic() < until:
                    time.sleep(1)
                heard = voice.transcribe(piece, model, language, voice_input.timeout_for(len(piece) / 2 / voice_input.RATE))
            said.append(heard['text'])
            language = language or heard.get('language')  # the first piece says it for the rest
    except voice_input.NotReady:
        raise NotNow(60) from None  # that language's part comes down first
    except OwnerError:
        return None
    if isinstance(seen, dict):
        seen.update(provider='local', model='tinyasr' if voice.tiny else model)
    return file_text.tidy(voice_input.clean(' '.join(said)), TEXT_LIMIT)


def _included_url(config):
    parts = urllib.parse.urlsplit(str((config.get('google_broker') or {}).get('url') or ''))
    return f'https://{parts.netloc}/ai/v1/audio/transcriptions' if parts.scheme == 'https' and parts.netloc else None


def included(config, path, seen=None, call=NO_REDIRECTS.open, voice=None):
    """What was said in one clip, through this Machine's control plane with its own credential, as the rest of Included
    AI: the text ('' for silence), or None when it didn't answer or can't take this clip. Raises NotNow."""
    answer = {}

    def ask(clip, kind='wav'):
        request = urllib.request.Request(_included_url(config), data=voice_input.wav_bytes(clip) if kind == 'wav' else clip, headers={
            'Authorization': 'Bearer ' + sources.credential(config, 'google-broker'), 'Content-Type': 'audio/' + kind})
        with call(request, timeout=TIMEOUT) as response:
            answer.update(json.loads(response.read(1_000_000)))
            return answer['text']
    try:
        frames = pcm(config, path)
        text = left_out.written(frames, ask, voice and voice.check()) if frames else ask(Path(path).read_bytes(), 'ogg')
    except urllib.error.HTTPError as error:
        if error.code not in (401, 403, 404, 429):
            return None
        wait = str(error.headers.get('Retry-After') or '')
        raise NotNow(min(HOLD, int(wait)) if wait.isdigit() else HOLD) from None
    except (OSError, ValueError, LookupError, TypeError):
        return None
    if isinstance(seen, dict):
        seen.update(provider=models.INCLUDED, **({'model': answer['model']} if isinstance(answer.get('model'), str) else {}))
    return file_text.tidy(voice_input.clean(str(text or '')), TEXT_LIMIT)


def azure(config, path, seen=None, voice=None, allowed=lambda: True):
    """The same on Azure with any AI (cloud_voice.py). When that takes no more or didn't answer, the model on this Machine does
    it; without one None, or NotNow once it takes no more."""
    frames = pcm(config, path)
    if not frames:
        return None
    try:
        text = cloud_voice.written(config, frames, hear=voice and voice.check(), allowed=allowed)
    except cloud_voice.Failed as error:
        if voice and _model(voice) and opens(config):
            return here(config, voice, path, seen)
        if str(error) in ('voice_used_up', 'voice_consent', 'off', 'rate_limited'):
            raise NotNow(60) from None  # the next step asks `way` again
        return None
    if isinstance(seen, dict):
        seen.update(provider='azure', model='gpt-4o-transcribe')
    return file_text.tidy(voice_input.clean(text), TEXT_LIMIT)


def ready(config, run=openclaw_cli.try_run):
    """Whether OpenClaw has an audio provider that can write a clip down (its audio providers list). Raises
    openclaw_cli.SlotBusy when another `openclaw` command runs: not known yet, asked again on a later step."""
    if voice_input.direct(config, picked=False):
        return True
    return not openclaw_off.on(config) and not own_voice.on(config) and any(p.get('configured') is True for p in voice_input.providers(config, run))


def transcribe(config, path, run=openclaw_cli.try_run, seen=None, voice=None, allowed=lambda: True):
    """What was said in one clip, through OpenClaw's own transcription at a lower priority: the text ('' for silence),
    or None when it didn't answer. OpenClaw's CLI gives no error code or HTTP status when it fails (only a message on
    stderr), so why is never guessed from words: the worker tells a provider that is down from one bad clip by
    whether different clips fail in a row (machine.app.whatsapp_images.whatsapp_voice_take). seen: a dict that gets the
    provider and model OpenClaw says answered. Raises openclaw_cli.SlotBusy when another `openclaw` command runs: never
    asked, so no miss counted (the worker tries again on a later step). Straight to OpenAI where that is the same
    (voice_input.direct): sent once, and None when it fails, never through OpenClaw as well. With `voice_own`
    the model here (voice) does it once the owner keeps voice on this Machine (allowed)."""
    if own_voice.on(config) and not allowed():
        if voice and _model(voice) and opens(config):
            return here(config, voice, path, seen)
        raise NotNow(60)
    way = voice_input.direct(config, picked=False)
    if way:
        from machine.engine import hearing
        try:
            text = hearing.written(way, Path(path).read_bytes(), 'ogg', timeout=TIMEOUT)
        except (hearing.Failed, OSError):
            return None
        if isinstance(seen, dict):
            seen.update(provider=way.provider, model=way.model)
        return file_text.tidy(voice_input.clean(text), TEXT_LIMIT)
    if own_voice.on(config):
        raise NotNow(60)  # switched on since `way` said OpenClaw: asked again
    command, low = voice_input.lowered([str(config.get('openclaw') or 'openclaw'), 'infer', 'audio', 'transcribe',
                                        '--file', str(path), '--json'])
    try:
        result = run(command, capture_output=True, text=True, timeout=TIMEOUT, **low)
        answer = json.loads(result.stdout)
    except openclaw_cli.SlotBusy:
        raise
    except (OSError, TypeError, ValueError, subprocess.TimeoutExpired):
        return None
    outputs = answer.get('outputs') if isinstance(answer, dict) and answer.get('ok') else None
    if not isinstance(outputs, list):
        return None
    if isinstance(seen, dict):
        seen.update({key: answer.get(key) for key in ('provider', 'model') if isinstance(answer.get(key), str)})
    text = ' '.join(str(o.get('text') or '').strip() for o in outputs if isinstance(o, dict))
    return file_text.tidy(voice_input.clean(text), TEXT_LIMIT)
