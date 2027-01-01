"""Voice input in the service (machine/voice/voice_input.py and machine/voice/voice_worker.py do the work): dictation, the OpenAI voice key, the
view Settings shows and the voice actions. Moved out of assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
import base64
import logging
from pathlib import Path
import sqlite3
import threading
import time

import i18n
from machine import apart, gpt_live, openclaw_cli
from machine.actions import VOICE_ACTIONS
from machine.config import ROOT
from machine.model_usage import node_bin
from machine.voice import cloud_voice, own_voice
from machine.voice import voice_input
from machine.voice import voice_labels
from machine.owner_error import OwnerError

LOG = logging.getLogger('personal-assistant')


VOICE_WARM_QUIET = 3   # 5-minute checks in a row that a live Machine is quiet before voice gets ready in the background


class VoiceApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {**dict.fromkeys(VOICE_ACTIONS, 'voice_actions_action')}

    @property
    def dictation(self):
        """Voice input's local engine (machine/voice/voice_input.py), next to the database."""
        if getattr(self, '_voice', None) is None:
            self._voice = voice_input.Voice(Path(self.config['database']).expanduser().parent / 'voice', self.config)
        return self._voice

    @property
    def voice_labels(self):
        """Voice labels (machine/voice/voice_labels.py, an owner-only experiment): the owner's voice profile and Listen all day's turns."""
        if getattr(self, '_voice_labels', None) is None:
            self._voice_labels = voice_labels.VoiceLabels(self.dictation)
        return self._voice_labels

    def _voice_learn(self, frames):
        """With voice labels on, the owner's own Voice input clip adds to their voice profile, in the background and one
        at a time (a clip that comes while one is learned is skipped). Never holds up the text."""
        if not voice_labels.on(self.config):
            return
        lock = self.__dict__.setdefault('_voice_learn_lock', threading.Lock())
        if not lock.acquire(blocking=False):
            return

        def learn():
            try:
                self.voice_labels.learn(frames)
            except Exception as error:  # noqa: BLE001 - the clip's text is already back
                LOG.warning('voice profile not updated error=%s', type(error).__name__)
            finally:
                lock.release()
        threading.Thread(target=learn, daemon=True, name='voice-learn').start()

    def voice_openai(self, check=False, wait=False, owner=False):
        """Whether OpenClaw has OpenAI access that can transcribe (an API key, or a ChatGPT sign-in where the account allows
        it), kept 10 minutes; None until known. Asking OpenClaw takes it 10 to 20 seconds on a busy Machine, so with check
        a stale answer is refreshed in the background and what is known now comes back at once (Settings never waits on
        it); only wait=True (the background worker, a clip when nothing is known yet) waits for the answer. Only the
        owner's own asks (owner=True) wait for another `openclaw` command to finish; the rest skip while one runs
        (openclaw_cli.try_run) and keep what was known."""
        kept = getattr(self, '_voice_openai', None)
        run = openclaw_cli.run if owner else openclaw_cli.try_run

        def read():
            try:
                self._voice_openai = (time.monotonic() + 600, voice_input.openai_ready(self.config, run))
            except openclaw_cli.SlotBusy:  # not known yet: asked again next time, nothing kept
                LOG.info('voice openai check busy')
            return getattr(self, '_voice_openai', None)
        if check and (not kept or kept[0] < time.monotonic()):
            if wait:
                kept = read()
            else:
                lock = self.__dict__.setdefault('_voice_openai_lock', threading.Lock())
                if lock.acquire(blocking=False):
                    def refresh():
                        try:
                            read()
                        finally:
                            lock.release()
                    threading.Thread(target=refresh, daemon=True, name='voice-openai').start()
        return kept[1] if kept else None

    def voice_view(self, prefs, check=False):
        openai, local = self.voice_openai(check), self.dictation.status(prefs['model'])
        engine = voice_input.in_use(self.config, prefs, openai)
        # What a tap does now: the engine in use; on Automatic without OpenAI while this Machine's own isn't ready yet,
        # 'browser' (the dashboard uses the browser's own speech recognition where it has one, else waits); with On this
        # Machine picked, 'wait': the recording waits for it, never going anywhere else.
        use = engine if engine in ('openai', 'azure') or local['state'] == 'ready' else 'browser' if prefs['engine'] == 'auto' else 'wait'
        way = voice_input.direct(self.config) if engine == 'openai' and check else None
        return {**prefs, 'local': local, 'openai': openai, 'in_use': engine, 'use': use, 'own_model': bool(way and way.kind() != 'openai'),
                **({'azure': found} if (found := cloud_voice.state(self.config)) else {}),
                **({'ask': i18n.t(cloud_voice.CONSENT)} if voice_input.asks(self.config, prefs, openai) else {}),
                'max_seconds': voice_input.MAX_SECONDS, 'languages': list(voice_input.LANGUAGES),
                'models': [] if self.dictation.tiny else list(voice_input.MODELS),  # the small model (tiny.py) is one: nothing to pick
                **({'your_voice': self.voice_labels.view()} if voice_labels.on(self.config) else {})}

    def voice_action(self, name, args):
        """Settings, Voice input, and the mic in the dashboard's message boxes. A clip is only ever in memory here, and the
        log has only its length (machine/voice/voice_input.py)."""
        if 'talk_voice' in args and (gpt_live.settings(self.config) or self.talk_codex_first()):   # Settings shows GPT-Live's voices then (talk_view): kept apart
            args = {**{k: v for k, v in args.items() if k != 'talk_voice'}, 'talk_voice_live': args['talk_voice']}
        with self.store.connect() as db:
            prefs = (voice_input.set_prefs(db, args, (self.voice_openai() or self.voice_openai(True, wait=True, owner=True)) if args.get('engine') == 'openai' else False)
                     if name == 'voice_prefs' else voice_input.prefs(db))
        if name == 'voice_agree':   # the owner's answer to cloud_voice.CONSENT: a no is On this Machine, which Settings shows and changes
            prefs = self.voice_agree(args.get('yes') is True, prefs)
            return self.voice_view(prefs)
        if name == 'voice_prefs' and args.get('engine') == 'local':
            own_voice.forget(self.config)
        if name == 'voice_prefs' and args.get('engine') == 'local' and (cloud_voice.state(self.config) or {}).get('agreed'):
            self.voice_agree(False, prefs)
        if name in ('voice_status', 'voice_prefs'):
            view = self.voice_view(prefs, check=bool(args.get('settings')) or name == 'voice_prefs')
            if args.get('warm'):   # the mic was tapped: the engine in use loads while the owner talks
                if view['use'] == 'openai' and not voice_input.direct(self.config) and not own_voice.on(self.config):
                    self.dictation_openai.warm()
                elif view['use'] == 'local' or view['use'] == 'azure' and self.dictation.tiny:  # it checks what Azure writes (left_out.py)
                    self.dictation.warm(prefs['model'])
            # Settings (its own status, and a change saved there) shows Talk live's rows from this too
            if not args.get('settings') and name != 'voice_prefs':
                return view
            talk = self.talk_view(check=bool(args.get('settings')))
            return {**view, 'talk': talk, 'talk_voice': talk.get('voice') or view['talk_voice']}
        if name == 'voice_forget':
            self.voice_labels.forget()
            return self.voice_view(prefs)
        if name == 'voice_prepare':
            if voice_input.in_use(self.config, prefs, self.voice_openai()) == 'local':
                self.dictation.prepare(prefs['model'])
            return self.voice_view(prefs)
        try:
            data = base64.b64decode(str(args.get('data') or ''), validate=True)
        except (ValueError, TypeError) as error:
            raise OwnerError('That recording couldn’t be read. Try again.') from error
        began = time.monotonic()
        frames, seconds = voice_input.pcm(data)
        if not prefs['language'] and args.get('language') in voice_input.LANGUAGES:   # a later part: the language heard first
            prefs = {**prefs, 'language': args['language']}
        heard, engine = self.voice_transcribe(frames, seconds, prefs)
        if heard is None:
            return {'pending': True, 'voice': self.voice_view(prefs)}
        LOG.info('voice clip seconds=%.0f engine=%s part=%s took=%.1f', seconds, engine, bool(args.get('part')), time.monotonic() - began)
        self._voice_learn(frames)
        return {'text': voice_input.clean(heard['text']), 'language': heard.get('language')}

    def voice_agree(self, yes, prefs):
        try:
            cloud_voice.agree(self.config, yes)
        except cloud_voice.Failed as error:
            if yes:
                raise OwnerError('That didn’t go through. Try again.') from error
            LOG.warning('voice agreement not taken back code=%s', error)  # On this Machine keeps every clip here all the same
        if yes:
            return prefs
        with self.store.connect() as db:
            return voice_input.set_prefs(db, {'engine': 'local'}, False)

    def voice_away(self):
        """Whether what is said may leave this Machine now: not once On this Machine is picked. When that can't be read, it may not."""
        try:
            with self.store.connect() as db:
                return voice_input.prefs(db)['engine'] != 'local'
        except sqlite3.Error:
            return False

    def voice_transcribe(self, frames, seconds, prefs, away=True):
        """(heard, engine) for one clip with the engine Voice input picks (OpenAI, else this Machine's own), or (None,
        None) while this Machine's own isn't ready yet (it starts getting ready). Also the watch's meeting clips (wear.py),
        with away=False: other people are in those, so they never go to Azure."""
        openai = self.voice_openai(True, wait=self.voice_openai() is None, owner=True) if prefs['engine'] == 'auto' else self.voice_openai()
        engine = voice_input.in_use(self.config, prefs, openai)
        engine = 'local' if engine == 'azure' and not away else engine
        local_ready = self.dictation.ready(prefs['model'])
        if engine == 'openai':
            try:
                if own_voice.on(self.config) or voice_input.direct(self.config):  # nothing to load first, and no second way: it may have been heard
                    return voice_input.openai_transcribe(self.config, self.dictation.root / 'clips', frames, prefs['language'], hear=self.dictation.check(), allowed=self.voice_away), 'openai'
                try:
                    return self.dictation_openai.transcribe(frames, prefs['language'], timeout=30 + seconds), 'openai'
                except ValueError:   # it couldn't start or answer: the CLI, which also says why
                    return voice_input.openai_transcribe(self.config, self.dictation.root / 'clips', frames, prefs['language']), 'openai'
            except own_voice.Stopped:
                pass  # this Machine does it whole
            except ValueError:
                if prefs['engine'] == 'auto':   # OpenAI refused (a sign-in without audio access): Automatic leaves it for an hour
                    self._voice_openai = (time.monotonic() + 3600, False)
                if away and prefs['engine'] == 'auto' and cloud_voice.ready(self.config):
                    engine = 'azure'
                elif not local_ready:
                    raise
        if engine == 'azure':
            try:
                return {'text': cloud_voice.written(self.config, frames, prefs['language'], self.dictation.check(), self.voice_away), 'language': prefs['language'] or None}, 'azure'
            except cloud_voice.Failed:
                pass  # this Machine does it
        try:
            return self.dictation.transcribe(frames, prefs['model'], prefs['language'], voice_input.timeout_for(seconds)), 'local'
        except voice_input.NotReady:
            self.dictation.prepare(prefs['model'])
            return None, None

    def voice_actions_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner uses voice input, on the dashboard')
        return self.voice_action(name, args)

    def voice_warm_worker(self):
        """Gets this Machine's own voice engine ready in the background, so a tap on the mic never waits on a download.
        Never during setup: only once this Machine is live (its first full review is done) and has been quiet for a while
        (VOICE_WARM_QUIET checks in a row: no review or preparation running, load under half the cores). Only when it
        will use it (no OpenAI here, or On this Machine picked) and there's room on disk. The same after an update that
        changes its packages. The install runs at a lower priority (voice_input.lowered). Until then a tap uses OpenAI or
        the browser's own speech recognition (voice_view's `use`)."""
        tried, quiet = 0.0, 0
        try:
            self.dictation.drop_av()
        except Exception as error:
            LOG.error('voice packages error=%s', type(error).__name__)
        try:
            self.voice_openai(True, wait=True)   # known before the first tap: whether Automatic means OpenAI here
        except Exception as error:
            LOG.error('voice openai check error=%s', type(error).__name__)
        while not self.stop.wait(300):
            try:
                with self.store.connect() as db:
                    prefs = voice_input.prefs(db)
                    live = db.execute("SELECT 1 FROM review_runs WHERE status='ok' AND NOT COALESCE(window_hours,0) LIMIT 1").fetchone()
                    busy = apart.running(db, self.config)
                openai = self.voice_openai(True, wait=True)   # kept 10 minutes: OpenAI connected later switches Automatic to it
                quiet = quiet + 1 if live and not busy and voice_input.idle() else 0
                status = self.dictation.status(prefs['model'])
                if quiet < VOICE_WARM_QUIET or (status['state'] == 'failed' and time.monotonic() - tried < 6 * 3600):
                    continue
                if voice_input.warm_due(voice_input.in_use(self.config, prefs, openai), status, self.dictation.room()):
                    tried = time.monotonic()
                    LOG.info('voice warm start model=%s', prefs['model'])
                    self.dictation.prepare(prefs['model'])
            except Exception as error:
                LOG.error('voice warm error=%s', type(error).__name__)

    @property
    def dictation_openai(self):
        """Voice input's openai engine with OpenClaw kept loaded (voice-openai-run.mjs), so a clip takes a second or two."""
        if getattr(self, '_voice_oa', None) is None:
            self._voice_oa = voice_input.OpenAIVoice(self.dictation.root / 'clips',
                                                     lambda: ([node_bin(self.config), str(ROOT / 'helpers' / 'voice-openai-run.mjs')], self.talk_env()))
        return self._voice_oa
