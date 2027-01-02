"""Talk in the service (refactor PR 21; machine/talk_live.py and the voice side do the rest): Talk's view and readiness, its
actions and tools, the drafts it makes and sends, what it recalls and records, and the lookups it shows. Moved out of
assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
import datetime as dt
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import threading
import time
import uuid
from types import SimpleNamespace

from machine import ai_access
from machine.search import languages
from machine.sending import doc_writes
from machine.sources import enrichment
from machine.graph import core as graph, labels
from machine.knowledge import core as knowledge
from machine import locale_prefs
from machine.learning import memory_use, private_matters
from machine.actions import TALK_ACTIONS
from machine.app import ai_spending, answer_parts, ask_connect, ask_owner, main_chat, main_chat_voice, show_there
from machine.app.recall import recall
from machine.app import talk_codex
from machine.app.talk_lookup import TalkLookup
from machine.app.talk_steps import TalkSteps
from machine.cards import source_kind_shown, todo_state
from machine.chat import chat_name, chat_person
from machine.config import LOG, ROOT
from machine.credentials import openclaw_side, own_chatgpt
from models import openclaw_model
from machine import feature_flags, gpt_live, openclaw_off, openclaw_use, ours_first, owner_tools
from machine.delivery.push import talk_about, TALK_KINDS
from machine.model_usage import node_bin, node_env
from machine.store.cards import source_text
from machine.store.decisions import handoff_wait
from machine.store.facts import ai_fact_by
from machine.store.promises import promise_state
from machine.store import decision_rows, proposals
from machine.text import _address, clamp
import next_actions
from machine import readback
from machine import security_levels
from machine import talk_live, turn_steps, voice_prefs
from timeutil import local_tz, now
from machine.voice import codex_voice, voice_input
from machine import todo_states
from machine.owner_error import OwnerError
import timeutil


def known_addresses(db, addresses):
    """{address: "Name <address>"} for the addresses the owner knows by that exact address, not by the person it joined
    in the Graph (a name seen on one message joins identities, so an outsider can land on a contact's person):
    - mail the owner sent that started a thread, with the address in its To: its In-Reply-To kept and empty, and nothing
      earlier in its thread, deleted or not (a reply or reply-all only answers whoever wrote, so an outsider who put
      themselves in Cc isn't known by it; a source that doesn't keep In-Reply-To never counts)
    - the owner added the address in Edit, or added it as a person (manual_nodes)
    - the owner merged it into a person (graph_merges, source owner)
    The name is the owner's own name for the address when they gave one, else the Graph's. Everyone else picked their
    own name, so readback wants their address with its domain."""
    from machine.routines import mail_cleanup  # here, not at the top: it reads the store's review_wait
    from machine import mail_senders
    out = {}
    for address in sorted({str(x).strip().lower() for x in addresses if x}):
        identifier = 'email:' + address
        try:
            added = db.execute('SELECT name FROM manual_nodes WHERE identifier=?', (identifier,)).fetchone()
            known = added or db.execute(
                "SELECT 1 FROM graph_nodes n, json_each(n.info,'$.emails') j WHERE n.kind='person' AND json_extract(j.value,'$.by')='owner' "
                "AND lower(json_extract(j.value,'$.value'))=? LIMIT 1", (address,)).fetchone() or db.execute(
                "SELECT 1 FROM graph_merges WHERE same=1 AND source='owner' AND ?1 IN (a,b) LIMIT 1", (identifier,)).fetchone()
            if not known:
                # only the mail the Graph has for this address: looking through all stored mail took seconds for each guest
                for row in db.execute(
                        "SELECT e.account_id,e.occurred_at,e.metadata,json_extract(e.metadata,'$.thread_id') AS thread FROM graph_identifiers i "
                        "JOIN graph_events g ON g.node_id=i.node_id JOIN events e ON e.id=g.event_id "
                        f"WHERE i.identifier=? AND e.deleted=0 AND e.kind IN ({','.join('?' * len(mail_cleanup.MAIL_KINDS))}) AND {mail_cleanup._BY_OWNER.format('e')} "
                        "AND instr(lower(json_extract(e.metadata,'$.to')),?)>0", (identifier, *mail_cleanup.MAIL_KINDS, address)):
                    m = row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'] or '{}')
                    # a starter answers nothing: In-Reply-To kept and empty (a source that doesn't keep it never counts)
                    if 'in-reply-to' not in m or str(m['in-reply-to'] or '').strip() or not row['thread'] \
                            or address not in {x for _, x in mail_senders.addresses(m.get('to'))}:
                        continue
                    if not db.execute("SELECT 1 FROM events WHERE +account_id=? AND json_extract(metadata,'$.thread_id')=? AND +occurred_at<? LIMIT 1",
                                      (row['account_id'], row['thread'], row['occurred_at'])).fetchone():   # deleted ones too
                        known = True
                        break
            if not known:
                continue
            name = added or db.execute("SELECT name FROM graph_names WHERE node_id=? AND name!=''", (identifier,)).fetchone() or db.execute(
                'SELECT n.name FROM graph_identifiers i JOIN graph_nodes n ON n.id=i.node_id WHERE i.identifier=? LIMIT 1', (identifier,)).fetchone()
        except sqlite3.OperationalError:  # a table this database doesn't have yet
            continue
        name = str((name or [''])[0] or '').strip()
        if name and '@' not in name and '<' not in name:
            out[address] = '%s <%s>' % (chat_person(name), address)
    return out


AUDIO_KEY = re.compile(r'[wpj]_[a-z0-9_]{1,30}')


def talk_audio_summary(raw):
    """The numbers of a watch Talk's audio summary, for one log line: short known-shaped names, finite numbers, at
    most 120 (the watch, the phone and the page send about 100); anything else (text, nesting) is dropped, so nothing said or named reaches the log."""
    out = {}
    for key, value in list(raw.items())[:200]:
        if len(out) >= 120:
            break
        if isinstance(key, str) and AUDIO_KEY.fullmatch(key) and isinstance(value, (int, float)) and not isinstance(value, bool):
            if value == value and abs(value) < 1e9:
                out[key] = round(value, 1) if isinstance(value, float) else value
    return out


class TalkApp(TalkSteps, TalkLookup, talk_codex.TalkCodex):
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {**dict.fromkeys(TALK_ACTIONS, 'talk_actions_action')}

    @property
    def talk(self):
        """Talk live's open conversations (machine/talk_live.py)."""
        if getattr(self, '_talk', None) is None:
            with self.store.connect() as db:
                could = not openclaw_off.on(self.config) and voice_prefs.known(db, 'talk_ready') == 'yes'
            self._talk = talk_live.Talk({**self.config, '_node': node_bin(self.config)}, could=could, keep=self.talk_known,
                                        sleep=self.stop.wait if getattr(self, 'stop', None) else time.sleep)
        return self._talk

    @property
    def talk_kept(self):
        if getattr(self, '_talk_kept', None) is None:
            self._talk_kept = gpt_live.Kept(self.config, self.store.connect)
        return self._talk_kept

    def talk_settle(self, waits=(0, 30, 120, 600)):
        """At the start of a hosted app: a Talk it restarted under ends, and counts for as long as it was (gpt_live.Kept)."""
        for wait in waits:
            if wait and self.stop.wait(wait) or not gpt_live.hosted(self.config) or self.talk_kept.settle():
                return

    def talk_known(self, ready):
        """Whether Talk can start, for after an app restart: it stays in the menu then while OpenClaw is asked again."""
        try:
            with self.store.connect() as db:
                voice_prefs.keep(db, 'talk_ready', 'yes' if ready else 'no')
        except sqlite3.Error as error:  # asked again after the next restart, as before
            LOG.warning('talk ready not kept type=%s', type(error).__name__)

    def talk_has_openai(self):
        """Whether there is a ChatGPT sign-in or an OpenAI key here, so a Talk that can't start isn't for want of one."""
        return (any(provider == 'openai' for provider, _, _ in openclaw_side.profile_routes(self.config))
                or own_chatgpt.status(self.config).get('signed_in') is True
                or self.voice_openai() is True and not voice_input.direct(self.config))

    def talk_env(self):
        return {**node_env(self.config), 'OPENCLAW_CONFIG_PATH': str(Path(self.config.get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json').expanduser())}

    def talk_view(self, check=False):
        """Whether Talk live can start here. Whether OpenAI charges per use (an API key, which the Gateway uses first) or
        not (a ChatGPT sign-in) shows once a conversation starts (talk_start's `per_use`)."""
        live = {}
        if self.talk_codex_first():
            live = self.talk_codex_view(check)
            return {'ready': True, 'limit': talk_live.LIMIT_SECONDS, 'warn': talk_live.WARN_SECONDS, **live, **({} if gpt_live.ready(self.config) or (self.talk.status(self.talk_env(), check) or {}).get('ready') else {'in_chat': True})}
        if gpt_live.settings(self.config):   # GPT-Live's own voices, for Settings
            language = locale_prefs.language()
            with self.store.connect() as db:
                live = {'voices': list(voice_input.live_voices(language)), 'voice': voice_input.live_voice(db, language)}
        if live and gpt_live.ready(self.config):
            return {'ready': True, 'limit': talk_live.LIMIT_SECONDS, 'warn': talk_live.WARN_SECONDS, **live, **self.talk_left(check)}
        found = self.talk.status(self.talk_env(), check)
        if found is None:
            return {'ready': None}
        return {'ready': found['ready'], 'limit': talk_live.LIMIT_SECONDS, 'warn': talk_live.WARN_SECONDS,
                **({} if found['ready'] else {'openai': self.talk_has_openai()})}

    def talk_left(self, check=False):
        """For Settings, where the control plane pays: {'left': seconds of Talk left this month}, None until it answered, {} when it
        doesn't. Asked in the background, once per look at Settings (`check`), kept half a minute."""
        if not gpt_live.hosted(self.config):
            return {}
        kept = getattr(self, '_talk_left', None)
        if check and (not kept or kept[0] < time.monotonic()):
            self._talk_left = (time.monotonic() + 30, kept[1] if kept else None)

            def ask():
                left = gpt_live.cloud(self.config, {'do': 'state'}).get('left')
                self._talk_left = (time.monotonic() + 30, left if type(left) is int else False)
            threading.Thread(target=ask, daemon=True).start()
        left = self._talk_left[1] if getattr(self, '_talk_left', None) else None
        if left is False or left is not None and left < 60 and gpt_live.own(self.config):   # it goes on with their own key
            return {}
        return {'left': left}

    def talk_ready(self):
        """Whether Talk (the sidebar's) can show: Talk live's readiness as known (kept 10 minutes, refreshed in the
        background), None until known."""
        self.talk_writes()  # known by the time they press
        try:
            if self.talk_codex_first() or gpt_live.ready(self.config):
                return True
            found = self.talk.status(self.talk_env(), check=True)
        except Exception:  # never in the way of the page's status
            return None
        return found['ready'] if found else None

    def talk_action(self, name, args):
        """A live conversation in a to-do's chat (machine/talk_live.py). Only what it reads and what both sides said pass here;
        the audio goes directly between the browser and OpenAI."""
        env = self.talk_env()
        if name == 'talk_status':
            view = self.talk_view(check=True)
            if args.get('open'):
                # Where the main conversation (or this to-do's) is open now: 'wear', 'page' or '' (none), for the
                # watch's "End it and start here"
                sid = str(args.get('suggestion_id') or '')
                where = self.talk.where(sid if re.fullmatch(r'[a-f0-9]{16}', sid) else '')
                view['open'] = '' if where is None else where or 'page'
            return view
        if name == 'talk_start':
            # A to-do's own conversation, or the main one (Talk in the sidebar: main=True, no to-do)
            main = args.get('main') is True
            sid = str(args.get('suggestion_id') or '')
            with self.store.connect() as db:
                card = db.execute('SELECT title FROM suggestions WHERE id=?', (sid,)).fetchone() if re.fullmatch(r'[a-f0-9]{16}', sid) else None
            if not card and not main:
                raise ValueError('Unknown suggestion')
            with self.store.connect() as db:
                voice_prefs = voice_input.prefs(db)
            voice = voice_prefs['talk_voice']
            # The owner's own clock and time zone (setup and Settings), never the server's: a hosted Machine runs in UTC
            (now, zone), language = talk_live.owner_clock(), locale_prefs.language() or 'en'
            # What the owner speaks: the chat's language first, then the UI's, Voice input's, the locale's, the browser's first, those they write in, the browser's others.
            # The first is where the voice begins; none of the newer voices is kept to the list
            browser = [str(x)[:20] for x in args.get('languages') or [] if isinstance(x, str)][:8] if isinstance(args.get('languages'), list) else []
            heard, now_in = main_chat_voice.just_said(self) if main else ('', [])
            spoken = talk_live.spoken(now_in, language, voice_prefs['language'], locale_prefs.view().get('locale'), browser[:1], self.talk_writes(), browser)
            language, surface = (now_in or [language])[0], str(args.get('surface') or '')
            if self.talk_codex_first() and main and feature_flags.on(self.config, 'main_chat'):   # Chat's own voice: never another way by itself, a to-do's own Talk stays as it was
                return self.talk_start_codex(env, language, spoken, now, zone, args, surface, heard)
            if args.get('old') is not True and (surface != 'wear' or self.talk_watch_live()) and gpt_live.ready(self.config) and self.talk_agreed(args):
                return self.talk_start_live(None if main else sid, card, env, language, spoken, now, zone, args.get('replace') is True, args.get('client'), args.get('agreed') is True, surface, args.get('after'), heard, *now_in)
            started = self.talk.start(None if main else sid, env, voice, spoken, surface=surface, replace=args.get('replace') is True, client=args.get('client'))
            LOG.info('talk live start via=%s main=%s surface=%s', started.get('via'), main, surface or 'page')
            if main:
                main_chat_voice.begins(self, started['id'])
            view = self.talk_view()
            return {**started, 'steps': turn_steps.talk(), 'voice': voice, 'speed': talk_live.SPEED, 'turn': talk_live.TURN, 'per_use': started.get('via') == 'key',
                    'noise': talk_live.NOISE, 'transcription': talk_live.transcription(spoken), 'transcription_next': talk_live.transcription_next(spoken), 'languages': spoken,
                    'limit': talk_live.MAIN_LIMIT_SECONDS if main else talk_live.LIMIT_SECONDS,
                    'warn': talk_live.MAIN_WARN_SECONDS if main else talk_live.WARN_SECONDS,
                    'tools': self.talk_main_tools() if main else talk_live.TOOLS, 'ask_note': talk_live.ASK_NOTE,
                    'notes': {'queued': talk_live.QUEUED_NOTE, 'done': talk_live.DONE_NOTE, 'stopped': talk_live.STOPPED_NOTE, 'new': talk_live.NEW_NOTE,
                              'ready': talk_live.READY_NOTE, 'again': talk_live.AGAIN_NOTE,
                              'unheard': talk_live.UNHEARD_NOTE, 'sent': talk_live.SENT_NOTE, 'did': talk_live.SENT_NOTE.replace('sent', 'done'), 'not_sent': talk_live.NOT_SENT_NOTE},
                    'instructions': talk_live.main_instructions(language, now, spoken, zone, main_chat_voice.before(self)) if main else talk_live.instructions(card['title'], language, now, spoken, zone),
                    'time_zone': zone,
                    'main': main, 'ready': view.get('ready')}
        if name == 'talk_focus':
            sid = str(args.get('suggestion_id') or '')
            with self.store.connect() as db:
                if not (re.fullmatch(r'[a-f0-9]{16}', sid) and db.execute('SELECT 1 FROM suggestions WHERE id=?', (sid,)).fetchone()):
                    raise ValueError('Unknown suggestion')
            done = self.talk.focus(args.get('id'), sid)
            with self.store.connect() as db:
                main_chat_voice.card(db, self.talk.get(args.get('id')), args.get('id'), sid)
            return done
        if name == 'talk_offer':
            return self.talk.offer(args.get('id'), args.get('sdp'), env)
        if name == 'talk_alive':
            if sent := gpt_live.sent_log(args.get('sent')):
                LOG.info('talk live to the voice: %s', sent)
            return {**self.talk.alive(args.get('id'), talk_audio_summary(args['audio']) if isinstance(args.get('audio'), dict) else None), **self.talk_shows(args.get('id'))}
        if name == 'talk_end':
            # audio: the watch Talk's summary from the phone (sample rates, packet timing, buffer fill, underruns): numbers
            # under short names only, one line, so a crackle report can be read from the log
            if args.get('asked') is True:
                main_chat_voice.hand_on(self, args.get('id'))
            return self.talk.end(args.get('id'), env, closed=args.get('closed') is True,
                                 sound=talk_audio_summary(args['audio']) if isinstance(args.get('audio'), dict) else None, cut=gpt_live.cut_log(args.get('cut'), args.get('why')))
        if name == 'talk_line':
            with self.store.connect() as db:
                kept = self.talk.line(db, args.get('id'), args.get('role'), args.get('text'), int(time.time() * 1000), args.get('from'), args.get('to'), args.get('turn'), args.get('sound') is True, args.get('heard'))
                main_chat_voice.heard(db, self.talk.get(args.get('id')), args.get('id'), args.get('role'), ' '.join(str(args.get('text') or '').split())[:talk_live.LINE_CHARS], args.get('turn'), args.get('key'), args.get('at'))
            return kept
        if name == 'talk_ask_send':
            asked, found = self.talk_ask_send(args), self.talk.get(args.get('id'))
            if asked.get('question'):
                with self.store.connect() as db:
                    main_chat_voice.card(db, found, args.get('id'), talk_live.subject(found), again=True)
            return self.talk_said(args.get('id'), asked)
        if name == 'talk_send':
            out = self.talk_send(args)
            if out['status'] not in ('no', 'no_answer', 'not_asked', 'ask_again', 'ask_rest', 'change', 'some', 'picks_no', 'picks_ask_again'):
                with self.store.connect() as db:
                    main_chat_voice.settled(db, self.talk.get(args.get('id')), args.get('id'))
            return gpt_live.answered(out) if 'spans' in self.talk.get(args.get('id')) else out
        if name in ('talk_codex', 'talk_say', 'talk_turn'):
            return {'talk_codex': self.talk_codex, 'talk_say': self.talk_say, 'talk_turn': self.talk_turn}[name](args)
        if name == 'talk_undo':
            return self.store.undo_voice_send(args.get('suggestion_id'), args.get('approval_id') or args.get('id'))
        if name == 'draft_seen':
            return self.draft_seen(args)
        found = self.talk.get(args.get('id'))
        tool = str(args.get('name') or '')
        if tool in ('todo_details', 'pick_items') and not talk_live.subject(found):
            return {'output': {'error': 'No to-do is open. Call open_todo first.'}}
        given = args.get('args') if isinstance(args.get('args'), dict) else {}
        if tool == 'pick_items':
            return {'output': self.talk_said(args.get('id'), self.talk_pick_items(args.get('id'), talk_live.subject(found), given))}
        self.talk.drop_picks_confirm(args.get('id'))   # another tool after the readback: its yes no longer answers it
        out = self.talk_tool(talk_live.subject(found), tool, given, ids=bool(found.get('main')), talk_id=args.get('id'))
        if tool == 'todo_details' and out.get('items'):  # the picks said so far in this conversation
            picks = self.talk.picks(args.get('id'), talk_live.subject(found))
            if picks is not None:
                out['items'] = talk_live.pick_view(self.talk_cleanup(talk_live.subject(found)), picks)
        if out.get('card'):
            main_chat_voice.record(self, args.get('id'), out['card'])
        return {'output': out}

    def talk_writes(self):
        """The languages the owner's newest own messages are in ('nl'), most used first: someone whose phone and app are in English may
        speak Dutch. Told on the Machine once a day, in the background, and only the languages are kept, in memory; [] until then."""
        day, found = self.__dict__.get('_talk_writes') or ('', [])
        if day != now()[:10]:
            self._talk_writes = (now()[:10], found)  # one look at a time

            def look():
                try:
                    codes = {name: code for code, name in locale_prefs.SPOKEN_NAMES.items()}
                    names = languages.spoken(self.store.own_recent_texts())
                    self._talk_writes = (now()[:10], [codes[name] for name in names if name in codes])
                except Exception as error:  # noqa: BLE001 - Talk goes on with the languages it knows, and it looks again tomorrow
                    LOG.info('talk languages not told error=%s', type(error).__name__)
            threading.Thread(target=look, name='talk-languages', daemon=True).start()
        return found

    def talk_watch_live(self):
        """Whether the watch takes GPT-Live: where OpenClaw isn't used there is no other way. Before that only with `talk_live_watch`."""
        return openclaw_off.on(self.config) or feature_flags.on(self.config, 'talk_live_watch')

    def talk_agreed(self, args):
        """Whether GPT-Live may start: on a hosted Machine only once its owner agreed (gpt_live.CONSENT, which the page shows with
        a button; the control plane keeps the day). False: it isn't offered or reached now, so Talk goes the other way."""
        if not gpt_live.hosted(self.config) or args.get('agreed') is True or getattr(self, '_talk_agreed', False):
            return True
        found = gpt_live.cloud(self.config, {'do': 'state'})
        if found.get('agreed') is False:
            raise OwnerError(gpt_live.CONSENT, field='talk_consent')
        self._talk_agreed = found.get('agreed') is True
        return self._talk_agreed

    def talk_after(self):
        """What the page says when the month runs out in this one, if an own key can take over."""
        return {'used_up': gpt_live.ON_KEY} if gpt_live.hosted(self.config) and gpt_live.own(self.config) else {}

    def talk_held(self, session, limit, args):
        """The way this session goes: the control plane, which counts the month's minutes, or straight to the provider."""
        return gpt_live.Cloud(self.config, session, limit, args.get('agreed') is True, self.talk_kept) if gpt_live.hosted(self.config) else gpt_live.Direct(self.config, session)

    def talk_start_live(self, sid, card, env, language, spoken, now, zone, replace, client, agreed=False, surface='', after=None, heard='', now_in=''):
        """A conversation on GPT-Live (gpt_live.py): what the page needs of it. The voice's instructions and tools stay here,
        in the session this service makes when the page's offer comes (talk_offer)."""
        main = sid is None
        with self.store.connect() as db:
            voice = voice_input.live_voice(db, language)
            if gpt_live.offered(self.config):   # it begins in the chat's, else what the owner set for voice input, else the app's
                language = now_in or talk_live.spoken(voice_input.prefs(db)['language'], language)[0]
        limit = talk_live.MAIN_LIMIT_SECONDS if main else talk_live.LIMIT_SECONDS
        session = gpt_live.session(self.config, language, voice, None if main else card['title'], now, zone, spoken, self.talk_main_tools() if main else talk_live.TOOLS, *((main_chat_voice.before(self), heard) if main and not after else ()))
        started = self.talk.start(sid, env, voice, spoken, surface=surface, replace=replace, client=client,
                                  held=self.talk_held(session, limit, {'agreed': agreed}))
        if main:
            main_chat_voice.begins(self, started['id'])
        if after:
            with self.store.connect() as db:
                self.talk.carry(db, after, started['id'])
        LOG.info('talk live start via=live main=%s surface=%s languages=%s%s', main, surface or 'page', ','.join(spoken), ' after=cut' if after else '')
        return {**started, 'gpt': True, 'steps': turn_steps.talk(), 'voice': voice, 'per_use': gpt_live.per_use(self.config), 'languages': spoken, 'ask_note': gpt_live.ASK_NOTE, 'notes': gpt_live.NOTES,
                **self.talk_after(),
                'limit': limit, 'warn': talk_live.MAIN_WARN_SECONDS if main else talk_live.WARN_SECONDS,
                'time_zone': zone, 'main': main, 'ready': True}

    def talk_start_codex(self, env, language, spoken, now, zone, args, surface, heard=''):
        """Chat's voice on the person's own ChatGPT plan (machine/voice/codex_voice.py), for the page like one on GPT-Live."""
        told = gpt_live.instructions(None, language, now, zone, spoken, heard=heard, delivery=feature_flags.on(self.config, gpt_live.DELIVERY))
        held = self.talk_codex_held({'instructions': told})
        try:
            started = self.talk.start(None, env, languages=spoken, surface=surface, replace=args.get('replace') is True, client=args.get('client'), held=held)
        except OwnerError:
            held.close()
            raise
        main_chat_voice.begins(self, started['id'])
        LOG.info('talk live start via=codex surface=%s languages=%s', surface or 'page', ','.join(spoken))
        return {**started, 'gpt': True, 'codex': True, 'steps': turn_steps.talk(), 'per_use': False, 'languages': spoken, 'notes': {**gpt_live.NOTES, 'say': talk_codex.SAY, 'nothing': talk_codex.NOTHING}, 'limit': talk_live.MAIN_LIMIT_SECONDS,
                'warn': talk_live.MAIN_WARN_SECONDS, 'time_zone': zone, 'main': True, 'ready': True}

    def talk_said(self, talk_id, out):
        """A tool's answer with a draft or a question to say aloud, in the way this conversation's voice takes it."""
        return gpt_live.handed(out) if 'spans' in self.talk.get(talk_id) else out

    def talk_cleanup(self, sid):
        """A cleanup to-do's items as the to-do shows them (mail_cleanup.view), or None (closed, or another kind)."""
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone()
            return self.store.suggestion_result(dict(row), db).get('cleanup') if row and row['status'] not in todo_states.CLOSED else None

    def talk_pick_items(self, talk_id, sid, args):
        """pick_items: the owner's picks on a cleanup to-do, by voice, the same picks its buttons make. Nothing changes:
        the picks are read back in one question, and only a clear yes saves them (talk_send, routine_cleanup)."""
        cleanup = self.talk_cleanup(sid)
        if not cleanup or not any(i['state'] == 'open' for i in cleanup['items']):
            return {'error': 'This to-do has no items to pick.'}
        rows = {i['n']: i for i in cleanup['items'] if i['state'] == 'open'}
        picks = self.talk.picks(talk_id, sid)
        picks = {n: i.get('pick') or '' for n, i in rows.items()} if picks is None else picks   # as the screen starts them
        given = [p for p in args.get('picks') or () if isinstance(p, dict)]
        wrong = [p.get('item') for p in given if p.get('item') not in rows or p.get('pick') not in ('go', 'keep', 'none')]
        if wrong:
            return {'error': 'No open item %s. Use the numbers todo_details gives.' % wrong[0]}
        for p in given:
            picks[p['item']] = '' if p['pick'] == 'none' else p['pick']
        if not any(picks.values()):
            self.talk.drop_picks_confirm(talk_id, {sid: picks})
            return {'error': 'Nothing is picked yet. Ask what to do with them.'}
        asked = talk_live.pick_question(cleanup, picks)
        self.talk.ask_picks(talk_id, sid, picks, talk_live.pick_digest(cleanup), asked, int(time.time() * 1000))
        return {'question': asked, 'items': talk_live.pick_view(cleanup, picks), 'say': talk_live.SAY['picks_ask'] + asked}

    def talk_picks_answer(self, status, asked):
        """The owner's answer to a picks question: a clear yes saves them the way Save picks does (routine_cleanup)."""
        if status == 'yes':
            cleanup = self.talk_cleanup(asked['sid'])
            if not cleanup or talk_live.pick_digest(cleanup) != asked['digest']:
                status = 'changed'
            else:
                picks = {str(n): p for n, p in asked['picks'].items() if p}
                self.action('inbox_clean' if cleanup.get('kind') == 'inbox' else 'routine_cleanup', {'suggestion_id': asked['sid'], 'picks': picks}, owner_dashboard=True)
                LOG.info('talk live picks saved items=%d', len(picks))
                return {'status': 'saved', 'say': talk_live.SAY['picks_yes']}
        return {'status': status, 'say': talk_live.SAY.get('picks_' + status) or talk_live.SAY[status]}

    def draft_seen(self, args):
        """The dashboard showed this draft in full (its to-do, its chat or Talk's card), long enough to read: kept for
        this exact text, so a send by voice needn't read it out again. What the page showed must be the draft as it is."""
        sid, revision = str(args.get('suggestion_id') or ''), str(args.get('revision') or '')
        action = self.talk_draft(sid, revision) if re.fullmatch(r'[a-f0-9]{16}', sid) and revision else None
        if action and action['kind'] == 'calendar':   # its own lines, with what, when and every guest
            shown = str(args.get('step') or '')
            if all(str(x) in shown for x in (action['title'], action.get('when') or '', *(action.get('guests') or ()), *(action.get('removed') or ()))):
                self.record_draft_seen(sid, action)
                return {'ok': True}
            return {'ok': False}
        rows = lambda source, key: [str(x) for x in source.get(key) or []] if isinstance(source.get(key) or [], list) else []  # noqa: E731
        shown = {**{k: rows(args, k) for k in ('to', 'cc', 'bcc', 'files')}, 'subject': str(args.get('subject') or ''), 'body': str(args.get('body') or '')}
        if not action or shown != {**{k: rows(action, k) for k in ('to', 'cc', 'bcc')},
                                   'files': [str(f.get('name') or '') for f in action.get('attachments') or () if isinstance(f, dict)], 'subject': str(action.get('subject') or ''),
                                   'body': str(action.get('body') or action.get('message') or '')}:
            return {'ok': False}
        self.record_draft_seen(sid, action)
        return {'ok': True}

    def record_draft_seen(self, sid, action, signal='draft_on_screen'):
        revision = action['revision']
        with self.store.connect() as db:
            # under which revision of the to-do it was presented, apart from when that was made (the proposal log)
            talk_live.saw(db, sid, revision, talk_live.digest(action), int(time.time() * 1000), proposals.presented(db, sid, revision), signal)

    def talk_seen(self, talk_id, sid, revision, action):
        """Whether the owner has seen this exact draft on screen or heard it read out in this conversation."""
        with self.store.connect() as db:
            if talk_live.seen(db, sid, revision, talk_live.digest(action)):
                return True
            heard = self.talk.heard(db, talk_id, sid, revision, talk_live.digest(action))
            shown = proposals.presented(db, sid, revision) if heard else 0
            if shown:  # read out in full: that revision was presented, by another signal than the screen's
                talk_live.saw(db, sid, revision, talk_live.digest(action), int(time.time() * 1000), shown, 'draft_read_aloud')
            return heard

    def talk_who(self, action):
        """Who a draft goes to, as the voice says it: their names, or the addresses."""
        to = [str(x) for x in action.get('to') or []]
        names = {}
        if len(to) == 1 and str(action.get('to_name') or '').strip():
            names[_address(to[0])] = chat_person(str(action['to_name']).strip())
        everyone = [chat_name(x, names, str(action.get('to_name') or '') if len(to) == 1 else '') for x in to]
        person = chat_person(str(action.get('to_name') or '')).split()
        if not to and person:   # a chat message names its person, not an address
            everyone = person[:1]
        name = everyone[0] if everyone else ''
        return everyone, (name if len(to) <= 1 else name + ' and %d more' % (len(to) - 1))

    def talk_spoken(self, action, everyone):
        """A draft as the voice reads it out: all of what goes out (every To, Cc and Bcc, the subject, the files it
        attaches, the whole text), never cut short; a doc change also with its before and after texts (parts).
        readback.missing checks what matters was said."""
        known = self.talk_contacts([*(action.get('cc') or ()), *(action.get('bcc') or ())])
        copies = {k: [known.get(_address(str(x)) or '') or chat_name(str(x), {}) for x in action[k]] for k in ('cc', 'bcc') if action.get(k)}
        files = [str(f.get('name') or '') for f in action.get('attachments') or () if isinstance(f, dict)]
        return {'to': everyone, **copies, 'how': talk_live.CHANNELS.get(action['kind'], ''), **({'subject': action['subject']} if action.get('subject') else {}),
                **({'files': files} if files else {}),
                **({'parts': doc_writes.spoken_parts(action)} if action['kind'] == 'doc_write' else {}),
                'text': doc_writes.spoken(action) if action['kind'] == 'doc_write' else str(action.get('body') or action.get('message') or '')}

    def talk_contacts(self, addresses):
        """{address: "Name <address>"} for the Cc and Bcc addresses the owner knows by that very address
        (known_addresses): the voice may name those by name (readback); any other address it says with its domain."""
        wanted = {_address(str(x)) for x in addresses if _address(str(x))}
        if not wanted:
            return {}
        with self.store.connect() as db:
            return known_addresses(db, wanted)

    def talk_turned(self, action):
        """Why a draft is never sent by voice, seen or not: text that turns around on screen (bidi controls), so what
        is heard and what is shown can differ. Else ''."""
        return 'is written in a way that can’t be read aloud' if readback.BIDI.search(json.dumps(action, ensure_ascii=False)) else ''

    def talk_too_long(self, action, spoken=None):
        """Why a draft can't be read aloud in full (then the owner reviews it on the screen), else ''."""
        spoken = spoken or self.talk_spoken(action, self.talk_who(action)[0])
        if (turned := self.talk_turned(action)):
            return turned
        if len(spoken.get('text') or '') > talk_live.READ_CHARS:
            return 'is too long to read aloud'
        if sum(len(spoken.get(k) or ()) for k in ('to', 'cc', 'bcc')) > talk_live.READ_PEOPLE:
            return 'goes to too many people to read aloud'
        return ''

    def talk_ask_send(self, args):
        """The voice asks to send this to-do's draft: the one the screen shows when it shows one (revision), else its
        only draft, or the one named by its number. The Machine pins that revision. A draft the owner hasn't seen on
        screen or heard in this conversation comes whole, to read out first (read: the owner asked to hear it); one they
        have comes without its text, so it is never read twice. With ids: several to-dos' drafts under one question."""
        if isinstance(args.get('ids'), list):
            return self.talk_ask_send_all(args)
        found = self.talk.get(args.get('id'))
        sid = talk_live.subject(found)
        if args.get('sent') is True:
            return self.talk_read_sent(sid)
        steps = self.talk_waiting(sid, args.get('id'))
        if args.get('wanted') is True:   # after a chat turn: whether it was asked to send this draft, which only the owner's own yes does
            revision = self.talk.wanted(args.get('id'))
            if not any(s['action']['revision'] == revision for s in steps):
                return {}
            args = {'id': args.get('id'), 'revision': revision}
        if not steps:
            return self.talk_nothing(sid)
        revision = '' if args.get('draft') or args.get('all') is True else str(args.get('revision') or '')
        if revision:
            steps = [s for s in steps if s['action']['revision'] == revision]
            if not steps:
                return {'error': 'That draft changed or went out meanwhile.', 'note': 'Call todo_details, and say what is true now.'}
        elif args.get('draft'):
            number = args['draft'] if type(args['draft']) is int else 0
            if not 1 <= number <= len(steps):
                return {'error': 'No draft with that number: there are %d.' % len(steps), 'steps': self.talk_step_view(sid, args.get('id'))}
            steps = [steps[number - 1]]
        elif len(steps) > 1 and args.get('all') is not True:
            return {'error': 'This to-do has more than one draft or step. Ask which one, or whether they want all of them, then call this again with draft or all.',
                    'drafts': [{'draft': s['step'], 'label': clamp(next_actions.label(s['action']), 80)} for s in steps[:12]]}
        if len(steps) > 1:
            return self.talk_ask_steps(args.get('id'), sid, steps)
        action, why = steps[0]['action'], steps[0]['why']
        if args.get('other') is True:
            other = (action.get('response_options') or {}).get('alternative') or {}
            if why or not other.get('revision'):
                return {'error': 'This draft has no other version.', 'note': 'For another text, ask_chat with what to change.'}
            self.store.revise_draft(sid, action['revision'], 'dashboard', alternative=other['revision'])
            return self.talk_ask_send({k: v for k, v in args.items() if k not in ('other', 'revision')})
        if why:
            if args.get('read') is True and not self.talk_turned(action):
                return self.talk_only_read(action, 'This can’t be sent by voice now: %s.' % why)
            return {'error': 'This can’t be done by voice: %s.' % why, 'what': self.talk_phrase(action), 'on_screen': True,
                    'note': 'Say that in a sentence.'}
        to = None
        if action.get('to_options'):
            to = self.talk_pick_to(action, args.get('to') if isinstance(args.get('to'), list) else [])
            if not to:
                names = [self.talk_name(x) for x in action['to_options']]
                if args.get('read') is True:
                    return self.talk_only_read({**action, 'to': []}, 'Who should get it: %s?' % ' or '.join(names))
                return {'error': 'They still have to choose who gets it.', 'choose_who': names, 'note': 'Ask who, then call ask_to_send with to.'}
        revision = action['revision']
        action = self.talk_draft(sid, revision, to)
        everyone, name = self.talk_who(action)
        at, d = int(time.time() * 1000), talk_live.digest(action)
        draft = self.talk_reads(action, everyone)
        told = self.talk_told(action)   # its question says all of it: nothing to read out first
        read = not told and (args.get('read') is True or not self.talk_seen(args.get('id'), sid, revision, action))
        long = self.talk_turned(action) or read and self.talk_too_long(action, draft)
        if long:
            if args.get('read') is True:
                return self.talk_only_read(action, 'It %s, so it is sent on the screen.' % long)
            return {'error': 'This %s %s. The owner reviews it on the screen.' % ('doc change' if action['kind'] == 'doc_write' else 'draft', long), 'on_screen': True,
                    'note': 'Say why in a sentence. read_draft gives you what it says.'}
        if read and (why := self.talk.on_screen(args.get('id'), sid, revision)):
            return {'error': 'This draft %s. The owner reviews it on the screen.' % why, 'on_screen': True}
        if read:
            self.talk.reading(args.get('id'), sid, revision, d, draft, at)
        message = action['kind'] in talk_live.SEND_KINDS
        question = None if message else self.talk_step_question(self.talk_language(args.get('id')), sid, [action], self.talk.told(args.get('id')), self.talk_looked(found, sid, [action]))
        if self.talk.for_screen(args.get('id'), [{'sid': sid, 'revision': revision, 'digest': d}]):
            return talk_live.FOR_SCREEN
        look = self.talk_look(found, sid, question, [action])
        if look.get('error'):
            return look
        asked = self.talk.ask(args.get('id'), [{'sid': sid, 'revision': revision, 'digest': d, 'read': read, 'who': draft.get('to'), **({'to': to} if to else {})}],
                              self.talk_question([action], [name]) if message else question['text'], name if message else '', at, sid, own=question,
                              drafts=[draft] if message else None, args={'revision': revision, **({'to': to} if to else {})})
        does = {} if message and action['kind'] != 'doc_write' else {'does': True}
        if not read:
            return {'question': asked, 'revision': revision, **does, **look, **({} if told else {'seen': True, 'draft': {k: v for k, v in draft.items() if k not in ('text', 'parts')}}),
                    'say': ('' if told else talk_live.SAY['seen']) + talk_live.SAY['ask'] + asked}
        return {'question': asked, 'revision': revision, **does, 'draft': draft, 'say': talk_live.SAY['read'] + talk_live.SAY['ask'] + asked}

    def talk_ask_steps(self, talk_id, sid, steps):
        """All of one to-do's steps under one question that names them; texts the owner hasn't seen or heard come first."""
        blocked = [{'what': self.talk_phrase(s['action']), 'why': s['why'] or 'they still have to choose who gets it'} for s in steps if s['why'] or s['action'].get('to_options')]
        mine = [s['action'] for s in steps if not s['why'] and not s['action'].get('to_options')]
        told = [a for a in mine if a['kind'] not in talk_live.SEND_KINDS]
        if told and len(told) < len(mine):   # events and messages each have a question of their own: the steps first
            blocked += [{'what': self.talk_phrase(a), 'why': 'the messages have a question of their own: ask_to_send again, once this is through'} for a in mine if a not in told]
            mine = told
        if told and self.talk_too_many(told):
            return {'error': 'These are too many to name in one question.', 'skipped': blocked, 'on_screen': True,
                    'note': 'Say so in a sentence, and that they are on the screen. Or offer to go through them one by one: ask_to_send with draft.'}
        at, items, drafts, names, kept = int(time.time() * 1000), [], [], [], []
        for action in mine:
            everyone, name = self.talk_who(action)
            draft = self.talk_reads(action, everyone)
            read = not self.talk_told(action) and not self.talk_seen(talk_id, sid, action['revision'], action)
            if (long := self.talk_turned(action) or read and (self.talk_too_long(action, draft) or self.talk.on_screen(talk_id, sid, action['revision']))):
                blocked.append({'what': self.talk_phrase(action), 'why': long})
                continue
            d = talk_live.digest(action)
            if read:
                self.talk.reading(talk_id, sid, action['revision'], d, draft, at, len(items))
            items.append({'sid': sid, 'revision': action['revision'], 'digest': d, 'read': read, 'who': draft.get('to')})
            kept.append(action)
            names.append(name)
            if not self.talk_told(action):
                drafts.append(draft if read else {k: v for k, v in draft.items() if k not in ('text', 'parts')})
        if not items:
            return {'error': 'None of these can be done by voice.', 'skipped': blocked, 'on_screen': True}
        if self.talk.for_screen(talk_id, items):
            return talk_live.FOR_SCREEN
        question = self.talk_step_question(self.talk_language(talk_id), sid, kept, self.talk.told(talk_id), self.talk_looked(self.talk.get(talk_id), sid, kept)) if told else None
        look = self.talk_look(self.talk.get(talk_id), sid, question, kept)
        if look.get('error'):
            return look
        asked = self.talk.ask(talk_id, items, question['text'] if question else self.talk_question(kept, names), '', at, sid, own=question, drafts=None if question else drafts, args={'all': True} if len(kept) > 1 else {'revision': kept[0]['revision']})
        return {'question': asked, **look, **({'does': True} if told else {}), **({'drafts': drafts} if drafts else {}), **({'skipped': blocked} if blocked else {}),
                'say': (talk_live.SAY['read_some'] if any(d.get('text') for d in drafts) else '') + talk_live.SAY['ask'] + asked}

    def talk_ask_send_all(self, args):
        """Several ready drafts under one question (the main conversation): each to-do's only draft, pinned; the ones the
        owner hasn't seen or heard come whole, to read out first."""
        found = self.talk.get(args.get('id'))
        if not found.get('main'):
            return {'error': 'Only Talk sends several at once.'}
        ids = list(dict.fromkeys(str(x) for x in args.get('ids') or [] if re.fullmatch(r'[a-f0-9]{16}', str(x))))
        if not ids or len(ids) > 5:
            return {'error': 'Give the to-dos’ ids, at most 5 at once.'}
        at, items, drafts, skipped, names = int(time.time() * 1000), [], [], [], []
        with self.store.connect() as db:
            titles = {r['id']: r['title'] for r in db.execute('SELECT id,title FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
        for sid in ids:
            mine = self.talk_drafts(sid)
            read = len(mine) == 1 and not self.talk_seen(args.get('id'), sid, mine[0]['revision'], mine[0])
            long = len(mine) == 1 and (self.talk_turned(mine[0]) or read and (self.talk_too_long(mine[0]) or self.talk.on_screen(args.get('id'), sid, mine[0]['revision'])))
            if len(mine) != 1 or long:
                skipped.append({'id': sid, 'title': clamp(titles.get(sid) or '', 120),
                                'why': 'more than one draft' if len(mine) > 1 else long or 'no draft ready to send by voice'})
                continue
            action = mine[0]
            everyone, name = self.talk_who(action)
            d, draft = talk_live.digest(action), self.talk_spoken(action, everyone)
            if read:
                self.talk.reading(args.get('id'), sid, action['revision'], d, draft, at, len(items))
            items.append({'sid': sid, 'revision': action['revision'], 'digest': d, 'read': read, 'who': draft.get('to')})
            names.append(name)
            drafts.append({'id': sid, 'title': clamp(titles.get(sid) or '', 120), **(draft if read else {k: v for k, v in draft.items() if k not in ('text', 'parts')})})
        if not items:
            return {'error': 'None of these has one draft ready to send by voice.', 'skipped': skipped}
        if len(items) == 1:
            asked = talk_live.question(self.talk_draft(items[0]['sid'], items[0]['revision']), names[0])
        else:
            asked = 'Send all %d, to %s?' % (len(items), ', '.join(names[:-1]) + ' and ' + names[-1])
        self.talk.ask(args.get('id'), items, asked, names[0], at, drafts=drafts, args={'ids': ids})
        unseen = any(i['read'] for i in items)
        return {'question': asked, 'drafts': drafts, **({'skipped': skipped} if skipped else {}),
                'say': (talk_live.SAY['read_some'] if unseen else talk_live.SAY['seen']) + talk_live.SAY['ask'] + asked}

    def talk_send(self, args):
        """The owner answered the confirm question: the Machine judges their own last words (talk_live.clear_answer), and
        a clear yes for the unchanged drafts goes the normal way (confirm_action, source 'voice', each held for Undo)."""
        talk_id = args.get('id')
        found = self.talk.get(talk_id)
        if not found.get('confirm') and not talk_live.subject(found):
            return {'status': 'not_asked', 'say': talk_live.SAY['not_asked']}
        picking = 'picks' in (found.get('confirm') or {})
        meant = []
        for _ in range(3):   # the small model is asked outside the database, and then all is judged again as it is by then
            with self.store.connect() as db:
                status, asked = self.talk.answer(db, talk_id, int(time.time() * 1000), lambda item: self.talk_draft(item['sid'], item['revision'], item.get('to')), args.get('clock'), meant)
            if status != 'meaning':
                break
            meant.append((asked, self.talk_means(**asked)))
        if status == 'meaning':   # the voice went on talking every time: nothing was approved
            status, asked = 'no_answer', None
        LOG.info('talk live answer %s', status)
        if picking:
            return self.talk_picks_answer(status, asked)
        if status == 'approve_on_screen':
            return {'status': status, 'on_screen': True, 'open': asked['items'][0]['sid'], 'button': '' if found.get('surface') == 'wear' else self.talk_button(asked['items'][0]), 'say': talk_live.SAY[status]}
        if status == 'ask_rest':   # only what is left to know, at once
            again = self.talk_ask_send({'id': talk_id, **asked['args']})
            return {**again, 'status': status if again.get('question') else 'ask_again', 'say': again.get('say') or talk_live.SAY['ask_again']}
        if status != 'yes':
            return {'status': status, **({'missing': asked['missing']} if (asked or {}).get('missing') else {}),
                    'say': talk_live.SAY[status].replace('{name}', (asked or {}).get('name') or 'them').replace('{missing}', '; '.join((asked or {}).get('missing') or ()))}
        sent, failed = [], []
        for item in asked['items']:
            approval = 'voice:' + uuid.uuid4().hex
            action = self.talk_draft(item['sid'], item['revision'], item.get('to')) or {}
            with self.store.connect() as db:
                said = proposals.read_out(db, item['sid'], item['revision'])
                looked = talk_live.seen(db, item['sid'], item['revision'], talk_live.digest(action))
            if action.get('part') and not looked and (self.talk_told(action) or self.talk_seen(talk_id, item['sid'], item['revision'], action)):
                self.record_draft_seen(item['sid'], action, 'draft_read_aloud')  # the yes is for what was read out, or said whole in the question
            try:
                with decision_rows.tapped({'suggestion_id': item['sid'], 'rev': said}, surface='talk'):
                    done = self.store.confirm_action(item['sid'], item['revision'], approval, 'voice', recipients=item.get('to'), hold=talk_live.UNDO_SECONDS)
            except ValueError as error:
                failed.append({'what': self.talk_phrase(action) if action else 'the step', 'why': clamp(str(error), 200)})
                continue
            with self.store.connect() as db:   # kept under this yes, or an earlier one already has it
                mine = db.execute('SELECT 1 FROM action_jobs WHERE approval_id=?', (approval,)).fetchone()
            if not mine:
                failed.append({'what': self.talk_phrase(action), 'why': 'It went out already.' if done['status'] in ('sent', 'done') else 'An earlier try is still being checked.'})
                continue
            sent.append({'suggestion_id': item['sid'], 'approval_id': approval, 'to': self.talk_who(action)[1] if action.get('kind') in talk_live.SEND_KINDS else '',
                         'kind': str(action.get('kind') or '')})   # Talk's Undo bar says who it goes to
        left_out = {'failed': failed, 'not_sent': len(failed)} if failed else {}
        why = ' '.join('%s: %s' % (f['what'], f['why']) for f in failed)
        if not sent:
            return {'status': 'failed', **left_out, 'say': talk_live.SAY['failed'].replace('{why}', why)}
        many_ = len(asked['items']) > 1
        also = ' ' + talk_live.SAY['failed'].replace('{why}', why) if failed else ''
        # One count for the voice and the Undo bar: what the outbox still holds (its retry_at), not a number of our own
        with self.store.connect() as db:
            held = [r['retry_at'] for r in db.execute("SELECT retry_at FROM action_jobs WHERE source='voice' AND approval_id IN "
                                                      "(SELECT value FROM json_each(?))", (json.dumps([x['approval_id'] for x in sent]),)) if r['retry_at']]
        left = max(0, min((dt.datetime.fromisoformat(x) - dt.datetime.fromisoformat(now())).total_seconds() for x in held)) if held else talk_live.UNDO_SECONDS
        say = 'queued_all' if many_ else 'queued'
        if any(x['kind'] not in talk_live.SEND_KINDS or x['kind'] == 'doc_write' for x in sent):
            say = 'queued_do'
        return {'status': 'queued', 'approval_id': sent[0]['approval_id'], 'sent': sent, 'undo_ms': int(left * 1000), 'undo_seconds': int(left), **left_out,
                **({'does': True} if say == 'queued_do' else {}), 'say': talk_live.SAY[say].replace('{n}', str(int(left))) + also}

    def talk_button(self, item):
        """The words on a step's button, for who has to press it; '' when it is gone."""
        action = self.talk_draft(item['sid'], item['revision'], item.get('to'))
        return clamp(' '.join(str(next_actions.label(action) or '').split()), 60) if action else ''

    def talk_send_status(self, suggestion_id, approval_id=''):
        """Whether a to-do's send went out, from its outbox row (action_jobs): the one approval_id names, else the latest.
        For the voice (send_status) and the dashboard, which follows a send by voice until it settles. Never a guess."""
        with self.store.connect() as db:
            row = db.execute('SELECT status,retry_at,updated_at,error,payload FROM action_jobs WHERE suggestion_id=? AND (?=\'\' OR approval_id=?) '
                             'ORDER BY created_at DESC LIMIT 1', (suggestion_id, approval_id, approval_id)).fetchone()
        if not row:
            return {'state': 'none', 'say': talk_live.STATUS_SAY['none']}
        try:
            action = json.loads(row['payload'])
        except ValueError:
            action = {}
        to = self.talk_who(action)[1] if isinstance(action, dict) else ''
        status, out = row['status'], {}
        if status == 'queued' and row['retry_at'] and row['retry_at'] > now():
            left = int((dt.datetime.fromisoformat(row['retry_at']) - dt.datetime.fromisoformat(now())).total_seconds())
            out = {'state': 'waiting', 'seconds_left': left, 'undo_ms': left * 1000}
        elif status in ('sent', 'done'):
            moment = dt.datetime.fromisoformat(row['updated_at']).astimezone(local_tz())
            out = {'state': 'sent', 'at': row['updated_at'], 'time': moment.strftime('%H:%M')}
        elif status in ('failed', 'blocked', 'cancelled'):
            out = {'state': {'cancelled': 'canceled'}.get(status, status), 'why': clamp(str(row['error'] or ''), 300)}
        elif status in ('uncertain', 'finish_uncertain'):
            out = {'state': 'unsure'}
        else:   # queued for the outbox, sending, a final step being prepared
            out = {'state': 'sending'}
        did = out['state'] == 'sent' and isinstance(action, dict) and action.get('kind') not in talk_live.SEND_KINDS
        say = talk_live.STATUS_SAY['did' if did else out['state']].replace('{to}', to or 'them').replace('{n}', str(out.get('seconds_left', ''))) \
            .replace('{at}', out.get('time', '')).replace('{why}', out.get('why') or 'no reason was given.')
        return {**out, 'to': to, 'kind': str(action.get('kind') or '') if isinstance(action, dict) else '', 'say': say}

    def talk_tool(self, suggestion_id, name, args, ids=False, talk_id=None):
        """Talk live's tools that read (talk_live.TOOLS): this to-do, or finding others. Never anything that sends or
        changes; `ask_chat` is the dashboard's own (the chat's normal decide path)."""
        if name == 'todo_details':
            chat = self.card_chat(suggestion_id)
            with self.store.connect() as db:
                card = db.execute('SELECT s.id,s.title,s.status,p.status preparation_status,s.handled_hint,s.outcome,s.body,s.next_action FROM suggestions s '
                                  'LEFT JOIN preparations p ON p.suggestion_id=s.id WHERE s.id=?', (suggestion_id,)).fetchone()
                # Handed off and back on the list while the teammate still has it ("Still with Pat · check in?")
                still = handoff_wait(db, dict(card), awake=True) if card else None
                state = todo_state(dict(card), db) if card else ''
                full = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
                view = self.store.suggestion_result(dict(full), db) if full and full['status'] not in todo_states.CLOSED else {}
            said = []
            for i in chat.get('items') or []:
                who = {'source': i.get('from') or 'Message', 'you': 'Owner', 'reply': 'The Machine', 'agent': i.get('name') or 'Agent'}.get(i.get('kind'))
                if who and str(i.get('text') or '').strip():
                    said.append({'from': clamp(str(who), 80), 'text': clamp(str(i['text']), 800)})
            # What the to-do asks of the owner beyond a draft: a cleanup's items to pick by voice (pick_items), or a step
            # that needs the screen, so the voice says so and goes on instead of getting stuck
            cleanup = view.get('cleanup')
            items = talk_live.pick_view(cleanup, {i['n']: i.get('pick') or '' for i in cleanup['items']}) if cleanup else []
            ready, went = (self.talk_waiting(suggestion_id, talk_id), self.talk_went_said(suggestion_id)) if full else ([], [])
            drafts = [s['action'] for s in ready if s['action'].get('kind') in talk_live.SEND_KINDS]
            steps = self.talk_step_view(suggestion_id, talk_id) if ready and (len(ready) > 1 or not drafts or ready[0]['why'] or drafts[0].get('to_options') or drafts[0].get('response_options')) else []
            by_voice = any(not s['why'] for s in ready)
            screen = '' if items or not full else talk_live.screen_step(view, full['status'], full['body'], by_voice, next_actions.label)
            # The draft's text isn't here: read_draft reads it out (and keeps that it was), so it is never told twice
            return {'title': card['title'] if card else '', 'state': state, **({'about': clamp(' '.join(card['body'].split()), 500)} if card and card['body'] else {}), 'messages': said[-25:],
                    **({'kind': cleanup['kind'], 'items': items, 'items_note': talk_live.ITEMS_NOTE} if items else {}),
                    **({'screen': screen, 'screen_why': talk_live.screen_why(screen), 'screen_note': talk_live.SCREEN_NOTE.replace('{what}', screen).replace('{why}', talk_live.screen_why(screen))} if screen else {}),
                    'drafts': [{k: d.get(k) for k in ('kind', 'to', 'subject')} for d in drafts[:3]],
                    **({'draft_note': 'To hear a draft, call read_draft.'} if drafts else {}),
                    **({'steps': steps, 'steps_note': talk_live.STEPS_NOTE} if steps else {}),
                    **({'sent': went, 'sent_note': talk_live.WENT_NOTE} if went else {}),
                    **({'with': still['name'], 'with_note': 'Handed off to ' + still['name'] + ', who has not answered yet.'} if still else {})}
        if name == 'find_todos':
            words = [w for w in re.findall(r'\w+', str(args.get('words') or '').lower()) if len(w) > 1][:6]
            want = str(args.get('state') or '').strip().lower()
            known = talk_live.STATES + (talk_live.LOOKS_DONE,) + talk_live.CLOSED   # the dashboard's order
            want = talk_live.STATE_ALIASES.get(want, want)
            want = want if want in known else ''
            if not words and not want:
                return {'todos': []}
            named = next((talk_live.STATE_ALIASES.get(st, st) for st in known + tuple(talk_live.STATE_ALIASES)
                          if set(st.split()) <= set(words)), '') if not want else ''
            match = lambda rows: rows if not words else [r for r in rows if all(w in (r['title'] or '').lower() for w in words)] or \
                [r for r in rows if any(w in (r['title'] or '').lower() for w in words)]
            found = []
            if want not in talk_live.CLOSED:
                with self.store.connect() as db:
                    rows = [dict(r) for r in db.execute(
                        "SELECT s.id,s.title,s.status,p.status preparation_status,s.handled_hint,s.outcome,s.body,s.next_action FROM suggestions s "
                        f"LEFT JOIN preparations p ON p.suggestion_id=s.id WHERE s.status NOT IN {todo_states.sql(todo_states.CLOSED)} "
                        "ORDER BY s.created_at DESC LIMIT 500")]
                    for r in rows:
                        r['state'] = todo_state(r, db)
                every, rows = rows, [r for r in rows if r['state'] == want] if want else rows
                found = match(rows) or (match(every) if words and want else [])   # a state guessed wrong never hides the to-do
                if not found and named and named not in talk_live.CLOSED:  # "anything preparing?": no title has the word, so the state it names
                    found = [r for r in rows if r['state'] == named]
                found.sort(key=lambda r: known.index(r['state']))  # the dashboard's order: what needs the owner first
            if not found and (want in talk_live.CLOSED or named in talk_live.CLOSED or (words and not want)):
                # Done / dismissed, latest closed first (the dashboard's list): asked for, or no open one matches
                with self.store.connect() as db:
                    closed = self.store.done_rows(db, titles=True)[:500]
                    status = {r['id']: r['status'] for r in db.execute(
                        'SELECT id,status FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([r['id'] for r in closed]),))}
                rows = [{**r, 'state': todo_state({'status': status.get(r['id'], 'completed')})} for r in closed]
                kind = want if want in talk_live.CLOSED else named if named in talk_live.CLOSED else ''
                if kind:
                    rows = [r for r in rows if r['state'] == kind]
                found = (match(rows) if words else rows) or (rows if kind else [])   # "anything dismissed?": that list
            # the main conversation opens one by its id (open_todo)
            return {'todos': [{**({'id': r['id']} if ids else {}), 'title': clamp(r['title'], 200), 'state': r['state']}
                              for r in found[:20]], 'count': len(found)}
        if name == 'undo_last_action':  # nothing from this call: what Chat changed just before it
            return main_chat_voice.undo_last(self) if ids else {'error': main_chat_voice.NOTHING_LEFT}
        if name == 'send_status':  # the main conversation may ask about any to-do by its id; a to-do's own Talk, that one
            sid = str(args.get('id') or '') if ids and re.fullmatch(r'[a-f0-9]{16}', str(args.get('id') or '')) else suggestion_id
            if not sid:
                return {'error': 'No to-do is open. Call open_todo first.'}
            return self.talk_send_status(sid, str(args.get('approval_id') or ''))
        if name == 'routines' and ids:  # the owner's own voice asks (machine/app/routine_chat.py)
            try:
                return self.routine_ask(self.routine_do(args), args)
            except ValueError as error:
                return {'error': str(error)}
        if ids and name in answer_parts.LIVE and answer_parts.on(self.config):
            return answer_parts.in_talk(self, name, args, talk_id)
        if ids and name == ask_connect.OFFER['name'] and ask_connect.on(self.config):
            return ask_connect.in_talk(self, args, main_chat_voice.ident(talk_id, ''), main_chat_voice.ident(talk_id, uuid.uuid4().hex))
        if ids and name == show_there.LIVE['name'] and show_there.on(self.config):
            return show_there.in_talk(self, args, main_chat_voice.ident(talk_id, uuid.uuid4().hex))
        if name in talk_live.MACHINE_TOOLS and ids:  # the main conversation's own: the rest of the Machine, read only
            return answer_parts.heard(self, talk_id, name, self.talk_machine_tool(name, args, talk_id))
        raise ValueError('Unknown tool')

    def talk_when(self, value):
        """A moment as the voice says it: 'Thu 29 Oct 14:30', in the owner's time zone (English: the model says it in theirs)."""
        try:
            moment = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00')).astimezone(local_tz())
        except (TypeError, ValueError):
            return ''
        return locale_prefs.day_text(moment, lang='en') + moment.strftime(' %H:%M')

    def talk_machine_tool(self, name, args, talk_id=None):
        """Talk's read tools for the rest of the Machine (talk_live.MACHINE_TOOLS), through the stores and views the
        dashboard reads: the Graph's search and pages, Events, the Calendar, Promises. Short, speakable rows with ids for
        open_record; nothing here changes anything."""
        accounts = [a['id'] for a in self.config.get('accounts', [])]
        if name == 'calendar':
            try:
                day = dt.date.fromisoformat(str(args.get('day') or '')) if args.get('day') else timeutil.clock(local_tz()).date()
            except ValueError:
                return {'error': 'day is YYYY-MM-DD'}
            days = max(1, min(int(args.get('days') or 1), 14))
            start = dt.datetime.combine(day, dt.time(), local_tz())
            end = dt.datetime.combine(day + dt.timedelta(days=days), dt.time(), local_tz())
            ahead = self.calendar_ahead(start, end)
            rows = self.store.calendar(accounts, start.isoformat(), end.isoformat(), self.owner_emails(), ahead=ahead) if accounts else []
            return {'meetings': [{'id': 'event:%d' % m['id'], 'title': clamp(m['title'], 160), 'when': 'all day' if m['all_day'] else self.talk_when(m['start']),
                                  **({'until': self.talk_when(m['end'])[-5:]} if not m['all_day'] else {}),
                                  **({'where': clamp(m['location'], 100)} if m['location'] else {}), 'with': m['people'][:6]} for m in rows[:25]],
                    'from': day.isoformat(), 'days': days, 'count': len(rows), **self.calendar_past_end(day, days, found=ahead, named=True)}
        if name == 'search':
            words, kind = ' '.join(str(args.get('words') or '').split())[:200], str(args.get('kind') or 'anything')
            person = ' '.join(str(args.get('person') or '').split())[:200]
            if not words and not person:
                return {'error': 'Say what to look for.'}
            if kind == 'message' and (person or self.talk_named(words)):  # words that name someone: their messages
                # Messages with someone: their latest, the same ones their Graph page shows, from every address and
                # number merged into them; never a search by meaning that happens to mention their name
                return self.talk_messages_with(person or words, accounts)
            if not words:
                return {'error': 'Say what to look for.'}
            if kind in ('message', 'meeting'):
                rows = self.action('events', {'account_ids': accounts, 'query': words, 'full': True, 'limit': 20,
                                              **({'kinds': ['calendar.event']} if kind == 'meeting' else {'semantic': True})}) if accounts else []
                rows = [r for r in rows if (r['kind'] == 'calendar.event') == (kind == 'meeting')][:8]
                found = [{'id': 'event:%d' % r['id'], 'kind': kind, 'title': clamp(' '.join(str(r['title'] or '').split()), 160),
                          'what': source_text(r)} for r in rows]
                if kind == 'message':  # a few pages and searches the owner's browser saw, by their words (search_ask_browsing)
                    found += [{'id': 'event:%d' % r['id'], 'kind': 'web search' if r['kind'] == 'browser.search' else 'web page',
                               'title': clamp(' '.join(str(r['title'] or '').split()), 160), 'what': 'Browser history'}
                              for r in self.search_ask_browsing(words, accounts)]
                return {'found': found} if found else {'found': [], 'searched': '%ss matching "%s", in every connected account' % (kind, words),
                                                       'note': talk_live.NOTHING_NOTE}
            if kind == 'promise':
                with self.store.connect() as db:   # promises with someone: what is open with them, as on their page
                    hit = knowledge.named(db, words, also=self.talk_marks(db))
                    mine = knowledge.open_with(self.store, self.config, hit['id']) if hit else None
                ids = {p['id'] for k in ('you_promised', 'they_promised') for p in mine[k]} if mine else set()
                found = [x for x in self.store.promises() if x['state'] in ('open', 'card') and (x['id'] in ids if mine else
                         all(w in (str(x['who']) + ' ' + str(x['what'])).lower() for w in words.lower().split()))][:8]
                return {'found': [{'id': 'promise:%d' % x['id'], 'kind': 'promise', 'who': clamp(str(x['who']), 80), 'what': clamp(str(x['what']), 200),
                                   'direction': 'the owner promised' if x['direction'] == 'mine' else 'promised to the owner',
                                   **({'due': x['due']} if x.get('due') else {})} for x in found]}
            want = {'person': 'person', 'organization': 'org', 'project': 'project'}.get(kind)
            with self.store.connect() as db:   # by name, address, handle or phone number, however it is written
                hits = [graph.node_view(r) for r in knowledge.find(db, words, kinds=(want,) if want else knowledge.KINDS, limit=8,
                                                                    also=self.talk_marks(db))]
                said = labels.hint(db, words, knowledge.find(db, words, limit=8)) or {}
            if not hits:
                return {'found': [], 'searched': 'the Graph for "%s"' % words, 'note': talk_live.NOTHING_NOTE, **said}
            return {**said, 'found': [{'id': h['id'], 'kind': TALK_KINDS[h['kind']], 'name': clamp(h['name'], 120),
                               **({'about': clamp(x, 160)} if (x := talk_about(h)) else {}),
                               **({'last': self.talk_when(h['last_at'])} if h.get('last_at') else {})} for h in hits]}
        if name == 'open_record':
            out = self.talk_record(str(args.get('id') or ''), accounts)
            todo = self.look_todo_of(out['id']) if out.get('kind') == 'message' else None
            return {**out, **({'open': todo} if todo else {})}   # the page opens it: what they hear is about that to-do
        if name == 'look_up':
            return self.talk_look_up(args)
        if name == 'recall':
            return self.talk_recall(' '.join(str(args.get('words') or '').split())[:200], args.get('about_owner') is True, private_matters.matters(args.get('private')), talk_id)
        if name in ('read_around', 'filter_messages'):
            return self.talk_message_reads(name, args, accounts)
        if name == 'ask' and feature_flags.on(self.config, feature_flags.ALL_DATA):
            question = ' '.join(str(args.get('question') or '').split())
            found = self.ask_tool(question, via=True) if question else {'error': 'Say what to look for.'}
            return {k: found[k] for k in ('answer', 'error', 'which', 'missing') if found.get(k)}  # what it speaks: no list of sources
        if name == talk_live.PAID and self.admin_on():
            return owner_tools.call(self, 'voice', name, args, {name})
        raise ValueError('Unknown tool')

    def talk_message_reads(self, name, args, accounts):
        """read_around and filter_messages for the voice: the same actions and gates as the chat's (MessageReadsApp),
        fewer rows, each with its event: id for open_record."""
        event = lambda v: int(str(v)[6:]) if str(v or '').startswith('event:') and str(v)[6:].isdigit() else str(v or '')
        if name == 'read_around':
            side = lambda k: 3 if not isinstance(args.get(k), int) else max(0, min(args[k], 5))
            call = {'event_id': event(args.get('id')), 'before': side('before'), 'after': side('after')}
        else:
            call = {k: args[k] for k in ('person', 'sent_by', 'after', 'before', 'channel', 'words', 'order') if args.get(k)}
            if args.get('same_conversation_as'):
                call['same_conversation_as'] = event(args['same_conversation_as'])
            call['limit'] = 10
        try:
            found = self.action(name, {'account_ids': accounts, **call})['messages'] if accounts else []
        except ValueError as error:
            return {'error': str(error)}
        rows = [{'id': 'event:%d' % m['id'], 'from': m['from'], 'when': self.talk_when(m['at']), **({'subject': m['subject']} if m.get('subject') else {}),
                 'text': m['text'], **({'owner_sent': True} if m.get('from_owner') else {}), **({'asked': True} if m.get('asked') else {})}
                for m in found]
        return {'found': rows} if rows else {'found': [], 'searched': 'messages ' + ', '.join(f'{k} {v}' for k, v in call.items() if k != 'limit'),
                                             'note': talk_live.NOTHING_NOTE}

    def talk_main_tools(self):
        with self.store.connect() as db:
            return talk_live.main_tools(private_matters.has(db), feature_flags.on(self.config, feature_flags.ALL_DATA),
                                        [*([ai_spending.for_talk()] if self.admin_on() else ()), *([*(answer_parts.live_tools() if answer_parts.on(self.config) else ()), *([ask_connect.OFFER] if ask_connect.on(self.config) else ()), *([show_there.LIVE] if show_there.on(self.config) else ())] if main_chat.on(self.config) else ())])

    def talk_private(self, wanted, words, talk_id):
        """What they said of a private matter they ask about in this talk, which then is kept out of every other run's memory search."""
        if not wanted or not talk_id:
            return []
        with self.store.connect() as db:
            found = private_matters.asked(db, wanted, words)
            if found:
                private_matters.given(db, f'talk:{talk_id}')
        return found

    def talk_recall(self, words, own=False, wanted=(), talk_id=None):
        """recall: what the owner said or decided in earlier conversations and the notes (knowledge.recall, OpenClaw's
        memory search), and first what the Machine learned that the words are about (the `talk` recall: a fact the owner
        stated in a chat is saved here, not in OpenClaw's memory files). Each excerpt marked <untrusted>, since it can
        quote anyone; with RECALL_NOTE. own: it is about the owner themselves, so their own facts come first. Off, failing or slow: nothing found, said plainly, never an error."""
        if not words:
            return {'error': 'Say what to look for.'}
        memory = recall(self, 'talk', {'question': words})
        try:
            learned = self.talk_private(wanted, words, talk_id) + memory.read('facts', words, own)
            with self.store.connect() as db:
                sources = ask_owner.came_from(db, learned)
        except (sqlite3.Error, ValueError, KeyError, TypeError) as error:  # the rest still answers
            LOG.warning('talk recall facts error=%s', type(error).__name__)
            learned, sources = [], {}
        memory_use.record(self.store, 'talk', memory.rows())  # the tool's answer is its prompt: read once it is given
        found = knowledge.recall(self.memory_search, words)
        if not found and not learned:
            return {'found': [], 'searched': 'earlier conversations and notes for "%s"' % words, 'note': talk_live.NOTHING_NOTE}
        mark = lambda r: ai_access.untrusted(clamp(' '.join(r['text'].split()), 600), 'conversation' if r['source'] == 'sessions' else 'notes')
        kept = [{'from': 'what The Machine learned', 'when': self.talk_when(f.get('confirmed_at') or f['created_at']), **({'learned_from': sources[f['id']]} if f['id'] in sources else {}),
                 'text': ai_access.untrusted(clamp(f['text'], 300) + (f" (about {f['who']})" if f.get('who') else ''), 'notes')} for f in learned]
        return {'found': kept + [{'from': r['from'], **({'when': self.talk_when(r['at'])} if r['at'] else {}), 'text': mark(r)} for r in found],
                'note': talk_live.RECALL_NOTE + (talk_live.IMPORT_NOTE if any(ai_fact_by(f) for f in learned) else '')}

    def memory_search(self, request):
        """OpenClaw's memory search, for knowledge.recall (memory-recall-run.mjs): one Gateway call with a short
        timeout. None when Node or the Gateway is away or slow. With OpenClaw off, or our own engine doing the runs: our own search, over the same notes and
        conversations; OpenClaw's then only when that finds nothing, for what was said in its own chats alone."""
        if openclaw_off.on(self.config) or ours_first.runs(self.config, openclaw_model(self.config), 'preparation'):
            from machine.engine.tools import memory  # only here: an app with OpenClaw loads none of it
            run = SimpleNamespace(config=self.config, connect=self.store.connect)
            found = memory.found(run, memory.workspace_of(self.config), {'query': request['query'], 'maxResults': request['max_results']}, own=True)
            ours = {'results': [{'source': r['source'], 'text': r['snippet'], 'at': dt.datetime.fromisoformat(r['at']).timestamp() * 1000 if r.get('at') else None,
                                 'origin': {'the owner': 'owner', 'The Machine': 'agent'}.get(r.get('said_by'))} for r in found['results']]}
            if ours['results'] or openclaw_off.on(self.config):
                return ours
        openclaw_use.note()
        try:
            result = subprocess.run([node_bin(self.config), str(ROOT / 'helpers' / 'memory-recall-run.mjs')], env=node_env(self.config),
                                    input=json.dumps(request), capture_output=True, text=True, timeout=knowledge.RECALL_SECONDS)
            return json.loads(result.stdout or 'null')
        except (OSError, ValueError, subprocess.TimeoutExpired):
            return None

    def talk_named(self, words):
        """The person or organization in the Graph these words (or this phone number) name; None."""
        with self.store.connect() as db:
            return knowledge.named(db, words, also=self.talk_marks(db))

    def talk_marks(self, db):
        """Fleet members' names to match in the Graph (graph_find's also)."""
        return {k: m['name'] for k, m in self.graph_fleet_marks(db).items() if m['name']}

    def talk_message_rows(self, node, accounts, limit=8):
        """A record's latest messages for the voice, newest first: the ones its Graph page's timeline shows."""
        rows = knowledge.latest_messages(self.store, self.config, node, limit=limit) if accounts else []
        return [{'id': 'event:%d' % r['id'], 'title': clamp(' '.join(str(r['title'] or '').split()), 160), 'what': source_text(r)} for r in rows]

    def talk_messages_with(self, who, accounts):
        """search kind message for a person or organization (a name, a number or an id from search): their latest messages."""
        with self.store.connect() as db:
            hit = knowledge.record(db, who, also=self.talk_marks(db))
            said = {} if hit else labels.hint(db, who, ()) or {}
        if not hit:
            return {'found': [], 'searched': 'the Graph for someone named "%s"' % who, 'note': talk_live.NOTHING_NOTE, **said}
        found = [{**m, 'kind': 'message'} for m in self.talk_message_rows(hit['id'], accounts)]
        record = {'id': hit['id'], 'kind': TALK_KINDS.get(hit['kind'], hit['kind']), 'name': clamp(hit['name'], 120)}
        if not found:
            return {'with': record, 'found': [], 'searched': 'the messages on the Graph page of %s' % record['name'], 'note': talk_live.NOTHING_NOTE}
        return {'with': record, 'found': found}

    def talk_record(self, rid, accounts):
        """One record for the voice, from what its own page shows: a person, organization or project (the Graph's page),
        a meeting (the Calendar's details), a message (its original) or a promise. card is what Talk's transcript shows."""
        if rid.startswith('event:') and rid[6:].isdigit() and accounts:
            meeting = self.store.meeting(accounts, int(rid[6:]), self.owner_emails())
            if meeting:
                when = 'all day ' + self.talk_when(meeting['start'])[:-6] if meeting['all_day'] else self.talk_when(meeting['start'])
                return {'id': rid, 'kind': 'meeting', 'title': clamp(meeting['title'], 200), 'when': when,
                        **({'where': clamp(meeting['location'], 160)} if meeting.get('location') else {}), 'with': meeting['people'][:12],
                        'card': {'kind': 'meeting', 'title': clamp(meeting['title'], 200), 'line': when, 'event': int(rid[6:])}}
            # a doc's kept text (docs.page) is read by a model through note-find only, in its to-do's area (obsidian.marked)
            rows = [r for r in self.store.events(accounts, event_ids=[int(rid[6:])]) if r['kind'] != 'docs.page']
            if rows:
                r = rows[0]
                return {'id': rid, 'kind': 'message', 'title': clamp(' '.join(str(r['title'] or '').split()), 200), 'what': source_text(r),
                        'text': clamp(str(r['body'] or ''), 1500),
                        'card': {'kind': 'message', 'title': clamp(' '.join(str(r['title'] or '').split()), 200), 'line': source_kind_shown(source_text(r)), 'event': r['id']}}
            return {'error': 'That message or meeting is not there anymore.'}
        if rid.startswith('promise:') and rid[8:].isdigit():
            try:
                x = self.store.promise_page(int(rid[8:]))
            except ValueError:
                return {'error': 'No such promise.'}
            return {'id': rid, 'kind': 'promise', 'who': clamp(str(x['who']), 80), 'what': clamp(str(x['what']), 300),
                    'direction': 'the owner promised' if x['direction'] == 'mine' else 'promised to the owner', 'state': promise_state(x),
                    **({'due': x['due']} if x.get('due') else {}), 'made': self.talk_when(x['made_at']),
                    'card': {'kind': 'promise', 'title': clamp(str(x['what']), 200), 'line': clamp(str(x['who']), 80), 'promise': int(rid[8:])}}
        if not rid or rid.startswith(('team:', 'event:', 'promise:')):
            return {'error': 'No record with that id. Use search first.'}
        try:
            n = self.graph_action({'node_id': rid, 'limit': 6, 'events': 8})
        except ValueError:
            return {'error': 'No record with that id. Use search first.'}
        if n.get('kind') not in TALK_KINDS:
            return {'error': 'No record with that id. Use search first.'}
        about = talk_about(n)
        out = {'id': n['id'], 'kind': TALK_KINDS[n['kind']], 'name': clamp(n['name'], 120), **({'about': clamp(about, 200)} if about else {})}
        for key, size in (('headline', 200), ('bio', 400), ('notes', 600), ('from_gbrain', 600), ('closeness', 40), ('state', 60)):
            if n.get(key):
                out[key] = clamp(' '.join(str(n[key]).split()), size)
        with self.store.connect() as db:   # the moment of the latest contact, never a meeting ahead (last_at is a day)
            n = {**n, 'last_at': knowledge.last_contact(db, n['id']) or n.get('last_at')}
        for key in ('last_at', 'next_meeting'):
            moment = n[key].get('at') if isinstance(n.get(key), dict) else n.get(key)
            if moment and (said := self.talk_when(moment)):
                out[{'last_at': 'last', 'next_meeting': 'next_meeting'}[key]] = said + (
                    ' · ' + clamp(n[key]['title'], 120) if isinstance(n.get(key), dict) and n[key].get('title') else '')
        # What is open with them, as their page has it: to-dos and promises both ways (an organization's people's too)
        open_ = knowledge.open_with(self.store, self.config, n['id'], limit=5)
        todos = [c for c in (n.get('todos') or open_['todos']) if isinstance(c, dict)]
        if todos:
            out['open_todos'] = [{'id': c.get('id'), 'title': clamp(str(c.get('title') or ''), 160)} for c in todos[:5]]
        promises = [{'id': 'promise:%d' % p['id'], 'who': clamp(str(p['who']), 80), 'what': clamp(str(p['what']), 200),
                     'direction': 'the owner promised' if k == 'you_promised' else 'promised to the owner', **({'due': p['due']} if p.get('due') else {})}
                    for k in ('you_promised', 'they_promised') for p in open_[k]]
        if promises:
            out['promises'] = promises
        out['recent'] = [clamp(line.split(' ', 2)[-1], 200) for line in (n.get('recent') or [])[:8]]
        # Their latest messages, from every address and number merged into them (the page's timeline), each with an id
        # to read it: meetings ahead never crowd these out
        out['messages'] = self.talk_message_rows(n['id'], accounts, 6)
        around = [x for x in (n.get('around') or []) if isinstance(x, dict) and x.get('name')]
        if around:
            out['around'] = [clamp(x['name'], 80) for x in around[:6]]
        return {**out, 'card': {'kind': out['kind'], 'title': out['name'], 'line': out.get('about') or out.get('headline') or '', 'node': n['id']}}

    def lookups_view(self):
        """Settings, Look up work contacts: whether this Machine can look people up, and whether the owner has it on."""
        available = enrichment.people_available(self.config)
        try:
            with self.store.connect() as db:
                on = enrichment.people_on(db)
        except sqlite3.Error:
            on = True
        try:
            with self.store.connect() as db:
                required = bool(security_levels.careful_fleets(db))
        except sqlite3.Error:
            required = False
        return {'people_available': available, 'people': on, **({'required_off': True} if required else {})}

    def talk_actions_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner talks live, on the dashboard')
        return self.talk_action(name, args)
