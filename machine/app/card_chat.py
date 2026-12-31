"""A to-do's chat in the service (refactor PR 26; chat.py and the chat prompt do the rest): a turn of the chat, the
models it can run on and the fast setting, stopping a turn or its browser run, what it learned, and the gateway and
agent work it hands off to. Moved out of assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import threading
import time

from machine.agents import jobs as agent_jobs
from machine import ai_access
from machine.setup import browser_login
from machine import chat_files
import chat_model
from machine.people import contact_facts, fact_links
from machine.routines import asked as routine_asks
from machine.learning import corrections
from machine.fleet import reviews as fleet_reviews
from machine import grant_history
import i18n
from machine.briefings import prep as meeting_prep
from machine.runs import preparation_state
from machine.runs.preparation_state import provider_wait_note
from machine import action_basis, names as display_names, openclaw_off, openclaw_use
from machine.app import draft_first, main_chat, owner_turn
from machine.browser import PREPARING_DOC, PREPARING_DRAFT, PREPARING_NEEDS, preparation_steps, run_tab, same_browser, slack_step
from machine.cards import CHAT_HANDLE, blocker_questions
from machine.delivery.push import NOTICE_DECISION
from machine.chat import (
    AGENT_DO_IT_NOTE,
    AGENT_WORK_NOTE,
    asked_item,
    chat_unglued,
    card_chat_handoffs,
    chat_agent_text,
    chat_conversation,
    chat_draft,
    chat_excerpt,
    CHAT_FILES_ONLY,
    CHAT_HISTORY_LIMIT,
    chat_items,
    chat_ms,
    chat_name,
    CHAT_ON,
    CHAT_OWNER_WORDS,
    CHAT_PART,
    chat_person,
    chat_reply,
    chat_result_files,
    chat_run_steps,
    chat_final_step,
    CHAT_STEP_FAILED,
    CHAT_STEP_HOW,
    CHAT_STEP_LINES,
    chat_text,
    CHAT_UNDONE,
)
from machine.config import LOG, ROOT
from machine.model_usage import node_bin, node_env
from machine.store.cards import WROTE_AGAIN_PREFIX, use_line
from machine.store.events import MAIL_KINDS
from machine.store.machine_cards import parked_redo
from machine.text import _address, clamp, encoded, mail_people, quoted_history, shown_body
from models import INCLUDED, background_swap, claude_plan_route, job_model
from machine.store import browsing_refs, decision_rows, done_checks, message_view, open_drafts, outcomes, promises, result_checks, runtime_items, send_later, steering, todo_context
from machine.sending.outlook_snooze import snooze_send_status
from machine.todos import recurring
from machine.runs import run_record
from machine import talk_live
from machine.todos import task_sync
from timeutil import local_tz, now
from machine import todo_areas, todo_states
from machine.owner_error import OwnerError


def save_hours(path, values, by='owner'):
    """Write these settings into config.json as it is on disk now (other keys untouched), keeping a .bak. by: who
    changed them, for grant_history (the app itself: 'system')."""
    path = Path(path)
    text = path.read_text()
    config = json.loads(text)
    config.update(values)
    backup = path.with_name(path.name + '.bak')
    for target, content in ((backup, text), (path, json.dumps(config, indent=2) + '\n')):
        temp = target.with_name(target.name + '.tmp')
        fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, 'w') as handle:
            handle.write(content)
        os.replace(temp, target)
    grant_history.config_saved(text, config, by, 'save_hours')  # a record only (machine/grant_history.py)


OWN_RUN = 'own:'  # a chat's cursor while a run is read from our own record: this and the run


class CardChatApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'card_chat': 'card_chat_action', 'chat_stop': 'chat_stop_action',
               'chat_model_default': 'chat_model_action', 'chat_model_set': 'chat_model_action',
               'chat_fast_set': 'chat_model_action'}

    def card_chat(self, suggestion_id, cursor=None):
        """The chat view of one card (chat_items): read-only. While its run is going the dashboard asks about once a
        second with the last `cursor`; `unchanged` then means only the live reply (if any) moved."""
        if not re.fullmatch(r'[a-f0-9]{16}', str(suggestion_id or '')):
            raise ValueError('Unknown suggestion')
        if cursor is not None and (not isinstance(cursor, str) or len(cursor) > 4000):
            raise ValueError('Invalid cursor')
        with self.store.connect() as db:
            card = db.execute('SELECT title,title_suggested FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not card:
                raise ValueError('Unknown suggestion')
        if cursor is None:
            self.ready_soon([suggestion_id])  # opened: what a Do it or a first note on it needs (prep_context.py)
        with self.store.connect() as db:
            job = db.execute('SELECT job_id,session_job_id,status,error,provider_wait,decision_id FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()
            owner, results = self.card_chat_service(db, suggestion_id)
            own = chat_model.card_choice(db, suggestion_id)  # this chat's own model and thinking level (chat_model.py)
            kinds = {r[0] for r in db.execute('SELECT status FROM preparation_runs WHERE session_job_id=?', (job['session_job_id'] or job['job_id'],))} if job else set()
            fix_only = kinds == {'machine_fix'}
            steers = steering.hears(db, self.config, job['job_id']) if job else steering.on(self.config)
        # The cursor also carries a digest of what the service itself adds (sends, taps, results): when that moved
        # ("Sending to Sam…" became "Sent to Sam"), the whole chat comes back even if the conversation didn't.
        digest = hashlib.sha256(json.dumps([owner, results], sort_keys=True, default=str).encode()).hexdigest()[:16]
        gateway_cursor, _, seen = (cursor or '').rpartition('|') if cursor and '|' in cursor else (cursor, '', None)
        own_steps = bool(seen) and seen.endswith('+')  # this run's own steps are in the chat already (said in the cursor)
        if seen is not None and seen.rstrip('+') != digest:
            gateway_cursor = None
        active = bool(job) and job['status'] in ('queued', 'starting', 'running')
        # The to-do's title as it is now, on every read (also an unchanged one): a rename the run saved shows in the
        # heading and the sidebar with the reply that says so, not only once the list is read again
        result = {'session': bool(job), 'active': active, 'status': job['status'] if job else None, 'model': own,
                  'title': card['title'], 'title_suggested': card['title_suggested'], **({'steering': True} if steers else {})}
        if job:
            result['status_note'] = provider_wait_note(job['status'], job['error'], job['provider_wait'])
        draft, writes = self.live_draft(job['job_id']) if active and job['status'] != 'queued' else ('', False)
        if draft:  # its draft while it is written, on every read (shown in place, never one of the items)
            result['draft'] = draft
        if not job or fix_only:  # fix_only: Do it ran a computer-log fix (Store.machine_fix), no AI session to read
            return {**result, 'items': chat_items([], owner, results), 'cursor': None}
        if active and open_drafts.mine(job['decision_id']) and job['session_job_id'] in (None, '', job['job_id']):
            # Written as they opened it (draft_on_open.py), with no session to read: said at once, before any Gateway answer
            return {**result, 'items': chat_items([], owner, results), 'cursor': None, 'live': None, 'opened': True, 'step': {'title': PREPARING_DRAFT, 'at': None}}
        own_record = None
        if not active and run_record.reads(self.config):  # own_transcript_reads: ended runs from The Machine's own record
            with self.store.connect() as db:
                own_record = {**result, 'items': chat_items(run_record.chat_messages(db, suggestion_id), owner, results), 'cursor': None, 'own_record': True}
                if run_record.covered(db, suggestion_id):
                    return own_record
            # a run from before has no steps kept: the session shows them while the Gateway answers, else this record
        # The run's latest journaled step, for a run whose own steps don't reach the chat (Claude Code). Read before the
        # conversation: a run whose steps do reach it has written the step there by then, so it never shows as well.
        step, waits = None, False
        if job['status'] in ('starting', 'running'):
            with self.store.connect() as db:
                waits = job['job_id'] in preparation_state.waiting_for_slack(db)
                step = slack_step() if waits else (preparation_steps(db, job['job_id'], 1) or [None])[-1]
            if not waits and job['job_id'] in self.one_turn_shown:  # a plain reply in one turn (one_turn.py) has no steps of its own
                step = {'title': PREPARING_DRAFT if self.one_turn_draft(job['job_id']) or job['job_id'] in self.change_turns else PREPARING_NEEDS, 'at': None}
            elif writes and not waits:
                step = {'title': PREPARING_DRAFT, 'at': None}
        elif active:
            with self.store.connect() as db:
                step = {'title': PREPARING_DOC, 'at': None} if preparation_state.waits_on(db, suggestion_id) else None
        own_run = self.chat_own_run(suggestion_id, job, gateway_cursor, digest) if active and run_record.reads(self.config) else {}
        if 'cursor' in own_run:
            items = {'items': chat_items(own_run['messages'], owner, results), 'more': own_run['more']} if 'messages' in own_run else {'unchanged': True}
            return {**result, 'live': None, 'step': step, 'cursor': own_run['cursor'], **items}
        if (gateway_cursor or '').startswith(OWN_RUN):
            gateway_cursor = None  # a mark of ours means nothing to the Gateway
        found = own_run.get('failed') or self.card_chat_gateway({'session_key': 'agent:main:assistant-review-preparation-' + (job['session_job_id'] or job['job_id']),
                                        'cursor': gateway_cursor, 'limit': CHAT_HISTORY_LIMIT})
        if not isinstance(found, dict) or found.get('error') or not isinstance(found.get('messages', []), list):
            if own_record:
                return own_record
            # Logged (once a minute at most: the dashboard asks every second during a run) with the helper's fixed word
            # for why, so a chat that shows "couldn't load" can be traced to a slow or signed-out Gateway.
            reason = found.get('reason') if isinstance(found, dict) and found.get('reason') in ('timeout', 'auth', 'offline', 'setup', 'other') else 'other'
            if time.monotonic() - getattr(self, '_chat_unavailable_logged', -1e9) >= 60:
                self._chat_unavailable_logged = time.monotonic()
                LOG.warning('card chat history unavailable suggestion=%s active=%s reason=%s', suggestion_id, active, reason)
            return {**result, 'items': chat_items([], owner, results), 'cursor': None, 'unavailable': True}
        flight = found.get('inFlightRun') if isinstance(found.get('inFlightRun'), dict) else None
        # The reply streams as it is written where the stream holds only the answer (OpenAI's final channel: the Gateway
        # leaves commentary out). Claude Code's stream also carries its notes before a tool call and doesn't say which
        # text is the answer until the run ends, so its chat shows Working… instead.
        result['live'] = ({'text': chat_text(flight.get('text'), chars=8000)}
                          if flight and active and not self.chat_run_notes(own, found.get('messages')) else None)
        unchanged = found.get('kind') == 'delta' and bool(gateway_cursor)
        own_steps = own_steps if unchanged else active and chat_run_steps(found.get('messages'), job['job_id'])
        result['step'] = None if own_steps and not (writes or waits) else step
        result['cursor'] = found['deltaCursor'] + '|' + digest + '+' * own_steps if isinstance(found.get('deltaCursor'), str) else None
        if unchanged:
            return {**result, 'unchanged': True}
        with self.store.connect() as db:  # the replies of ended runs, kept by The Machine itself the first time they are read
            run_record.heard(db, self.config, suggestion_id, found.get('messages'), not found.get('hasMore'), now())
            messages = run_record.with_ours(db, suggestion_id, found.get('messages')) if run_record.reads(self.config) else found.get('messages')
        return {**result, 'items': chat_items(messages, owner, results), 'more': bool(found.get('hasMore'))}

    def chat_own_run(self, suggestion_id, job, cursor, digest):
        """A running chat from The Machine's own record: {'cursor', 'messages', 'more'}, without messages when none came since that cursor.
        For a run of our own engine, whether OpenClaw is there or not, and for any run where it is off; {} for one OpenClaw does. What only
        OpenClaw has, runs from before our record, is asked of it once per run (they don't change while ours works); {'failed'}: its error."""
        mark, off = OWN_RUN + job['job_id'], openclaw_off.on(self.config)
        with self.store.connect() as db:
            if not off and not runtime_items.known(db, job['job_id']):
                return {}
            if cursor == mark:
                return {'cursor': mark + '|' + digest}
            whole = off or run_record.covered(db, suggestion_id, job['job_id'])
        kept = self.__dict__.setdefault('_chat_older', {})
        older = ([], False) if whole else kept.get(job['job_id'])
        if older is None:
            found = self.card_chat_gateway({'session_key': 'agent:main:assistant-review-preparation-' + (job['session_job_id'] or job['job_id']),
                                            'cursor': None, 'limit': CHAT_HISTORY_LIMIT})
            if not isinstance(found, dict) or found.get('error') or not isinstance(found.get('messages', []), list):
                return {'failed': found if isinstance(found, dict) and found.get('error') else {'error': 'unavailable'}}
            older = found.get('messages') or [], bool(found.get('hasMore'))
            for old in list(kept)[:-7]:
                kept.pop(old, None)
            kept[job['job_id']] = older
        with self.store.connect() as db:
            return {'cursor': mark + '|' + digest, 'messages': run_record.with_ours(db, suggestion_id, older[0]), 'more': older[1]}

    def chat_models(self, read=True, owner=False):
        """The models a chat can pick (chat_model.Catalog), read again when old; read=False: the last reading only.
        None when there is none. owner=True: the owner waits on it, so a reading waits its turn (chat_model.Catalog)."""
        catalog = getattr(self, 'chat_catalog', None)
        if catalog is None:
            catalog = self.chat_catalog = chat_model.Catalog()
        return catalog.refresh(self.config, owner=owner) if read else catalog.models

    def turn_levels(self, ref):
        """The thinking levels the last reading of the model list gives this model ref; [] when it doesn't say (no
        reading yet, or the model isn't listed). The Gateway refuses a level not among them."""
        return next((m.get('levels') or [] for m in self.chat_models(read=False) or [] if m.get('ref') == ref), [])

    def chat_model_view(self):
        """Settings, Model and the chat pill: the models the sign-in offers, with their thinking levels, and the default
        for chats (chat_model.view). The list is the last reading; none yet reads `known: False`."""
        found = chat_model.view(self.config, self.chat_models(read=False))
        swap = background_swap(self.config, found['main']['model'])
        main = found['main']['model']
        found['background'] = '/'.join(swap) if swap else main or ''
        drafts = job_model(self.config, 'drafts')  # drafts on a model of their own: a second row there
        found['drafts'] = '/'.join(drafts) if drafts else None
        if swap and not chat_model.chosen(self.config):  # Help runs on the lighter model unless a model was picked
            found['help'] = chat_model.resolve(self.config, self.chat_models(read=False), {'model': '/'.join(swap)})
        return found

    def chat_model_default(self, args):
        """The default model and thinking level for chats (Settings, Model): checked against what the sign-in offers and
        saved in config.json, only what differs from OpenClaw's own, so the rest keeps following OpenClaw. In use from
        the next turn; OpenClaw's config and its Gateway are left as they are."""
        if not getattr(self, 'config_path', None):
            raise OwnerError('This can’t be changed on this Machine.')
        models = self.chat_models(owner=True)
        picked = chat_model.check(args, models, {**self.config, 'chat_model': None})
        value = chat_model.minimal({**self.config, 'chat_model': None}, models, picked) or None
        save_hours(self.config_path, {'chat_model': value})
        self.config['chat_model'] = value
        return self.chat_model_view()

    def chat_model_set(self, args):
        """One to-do chat's own model and thinking level (the pill under its message box), for its next turns. What is
        the same as the default for chats is not kept, so it keeps following that default."""
        suggestion_id = str(args.get('suggestion_id') or '')
        if not re.fullmatch(r'[a-f0-9]{16}', suggestion_id):
            raise ValueError('Unknown suggestion')
        models = self.chat_models(owner=True)
        picked = chat_model.check(args, models, self.config)
        keep = chat_model.minimal(self.config, models, picked)
        with self.store.connect() as db:
            if not db.execute('SELECT 1 FROM suggestions WHERE id=?', (suggestion_id,)).fetchone():
                raise ValueError('Unknown suggestion')
            chat_model.set_card(db, suggestion_id, keep, now())
        return {'model': keep, 'resolved': chat_model.resolve(self.config, models, keep)}

    def chat_fast_set(self, args):
        """The person's Fast choice for to-do chats (the model menu under a chat's message box), kept in config.json
        (`chat_fast`, chat_model.fast_on) for every to-do chat, from the next message. Off removes it."""
        if not getattr(self, 'config_path', None):
            raise OwnerError('This can’t be changed on this Machine.')
        if not isinstance(args.get('fast'), bool):
            raise OwnerError('Say on or off')
        value = True if args['fast'] else None
        save_hours(self.config_path, {'chat_fast': value})
        self.config['chat_fast'] = value
        return self.chat_model_view()

    def chat_turn_fast(self, job, changing='', do_it_source=None):
        """Whether this to-do's turn runs fast (chat_model.fast_turn): only a turn the person waits on in its chat (a
        message, or a Do it they started there), with Fast on and a model that has a fast option. Background work
        (prepared ahead, reviews, a follow-up review's Change) never is. Logged with what the provider last served."""
        interactive = chat_model.interactive_turn(job.get('decision_id'), job.get('ahead'), bool(changing), do_it_source)
        if not interactive or not chat_model.fast_on(self.config):
            return False
        try:
            with self.store.connect() as db:
                own = chat_model.card_choice(db, job['suggestion_id'])
            fast, entry = chat_model.fast_turn(self.config, self.chat_models(), own, interactive)
        except (sqlite3.Error, OSError, ValueError) as error:
            LOG.error('chat fast error=%s', type(error).__name__)
            return False
        LOG.info('chat turn fast=%s model=%s%s', fast, (entry or {}).get('ref') or 'unknown',
                 ' last_served=' + entry['served'] if entry and entry.get('served') else '')
        return fast

    def chat_turn_args(self, suggestion_id):
        """provider, model and thinking for an owner's turn in this to-do's chat (chat_model.turn_args); {} when
        nothing was picked, so the turn runs as it always did."""
        try:
            with self.store.connect() as db:
                own = chat_model.card_choice(db, suggestion_id)
            if not chat_model.chosen(self.config, own):
                return {}
            return self.over_args(chat_model.turn_args(self.config, self.chat_models(), own))
        except (sqlite3.Error, OSError, ValueError) as error:
            LOG.error('chat model error=%s', type(error).__name__)
            return {}

    def over_args(self, args):
        """A chat whose picked model is Included AI's goes on with the main model while the month is used up and the owner's
        own AI does the work (model_pacing.included_over). The pick itself stays, for when Included AI is back."""
        main_model = chat_model.main(self.config)[0]
        if args.get('provider') != INCLUDED or not main_model or not self.included_over():
            return args
        provider, _, name = main_model.partition('/')
        return {'provider': provider, 'model': name}  # no thinking level: the main model's own

    def chat_run_notes(self, own, messages=None):
        """Whether this chat's run streams its working notes with its answer: Claude Code (the Claude CLI route: the
        chat's model, or the session's own turns so far), whose live text holds every note it wrote before a tool call."""
        for message in reversed(messages if isinstance(messages, list) else []):
            if isinstance(message, dict) and message.get('role') == 'assistant' and message.get('provider'):
                if message['provider'] == 'claude-cli':
                    return True
                break
        try:
            model = chat_model.resolve(self.config, None, own or {})['model'] or ''
            return model.startswith('claude-cli/') or (model.startswith('anthropic/') and claude_plan_route(self.config))
        except (OSError, ValueError, TypeError, AttributeError):
            return True

    def chat_stop(self, suggestion_id, via=None):
        """The chat's Stop button: ends the card's running reply now and keeps what it said so far (its live text,
        read from the Gateway first). {'stopped': False} when it had already finished. The Browser view's Stop
        (via='browser', for the task on the tab it shows, browser_now) is the same stop, said in the chat as such, and
        it doesn't wait for the worker's next round: the page load in the run's own tab stops and the run is aborted in
        its session right away (stop_browser_run)."""
        if not re.fullmatch(r'[a-f0-9]{16}', str(suggestion_id or '')):
            raise ValueError('Unknown suggestion')
        with self.store.connect() as db:
            job = db.execute('SELECT job_id,session_job_id,status FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()
        if not job or job['status'] not in ('queued', 'starting', 'running'):
            return {'stopped': False}
        text = ''
        if job['status'] != 'queued' and job['job_id'] not in self.one_turn_shown:  # one turn (one_turn.py) has no session to read, and may be done before an answer comes
            found = self.card_chat_gateway({'session_key': 'agent:main:assistant-review-preparation-' + (job['session_job_id'] or job['job_id']),
                                            'cursor': None, 'limit': 1})
            flight = found.get('inFlightRun') if isinstance(found, dict) and isinstance(found.get('inFlightRun'), dict) else None
            with self.store.connect() as db:
                own = chat_model.card_choice(db, suggestion_id)
            # What it said so far stays, unless that can hold its working notes (Claude Code, chat_run_notes): then the
            # reply only says it stopped
            notes = self.chat_run_notes(own, found.get('messages') if isinstance(found, dict) else None)
            text = chat_reply(chat_text(flight.get('text'), chars=8000))[0] if flight and not notes else ''
        stopped = self.store.stop_chat(suggestion_id, job['job_id'], text, via)
        if stopped:
            if own_loop := self.__dict__.get('_own_loop'):
                own_loop.halt(job['job_id'])  # before anything that takes time: a run in the middle of several clicks makes no next one
            with self.store.connect() as db:
                run_record.stopped(db, self.config, job['job_id'], suggestion_id, text, via, now())
        if stopped and via == 'browser':
            self.stop_browser_run(job['job_id'])
        return {'stopped': stopped}

    def stop_browser_run(self, job_id):
        """Right after the Browser view's Stop: the run's own tab stops loading (a navigation or form post on its way
        stops there), then its Gateway run is aborted now, in the background, instead of on the worker's next round.
        Its next tool call is refused already (tool_intent), so nothing more is clicked, typed or sent."""
        try:
            with self.store.connect() as db:
                tab = run_tab(db, job_id)
            base = (browser_login.endpoints(self.config) or [None])[0]
            if tab and same_browser(base, tab[1]):
                with browser_login.browser_cdp.Session(base, tab[0], timeout=3) as session:
                    session.call('Page.stopLoading')
        except (browser_login.browser_cdp.CdpError, OSError, KeyError, TypeError, AttributeError, ValueError, sqlite3.Error):
            pass  # the tab is gone or the browser is busy: the abort below still ends the run
        threading.Thread(target=self.stop_stale_runs, args=(self.preparation_gateway,), daemon=True, name='browser-stop').start()

    def card_chat_service(self, db, suggestion_id):
        """What the service itself knows of a card's chat: the source messages, the owner's notes and taps, what
        went out, and each preparation's saved results (by job ID)."""
        row = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        try:
            ids = [int(i) for i in json.loads(row['event_ids'])[:20]]
        except (ValueError, TypeError):
            ids = []
        ids = browsing_refs.kept(db, ids)  # the owner's browsing is never a card's source
        names, owner, kinds, metas = {}, [], {}, {}
        card = db.execute('SELECT title,owner_step,origin,done_when,status,outcome FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        waits_line = outcomes.chat_line(card)
        own_files = chat_files.of_cards(db, [suggestion_id])
        # planned: only the owner can do its step; one of The Machine's own (origin machine) has Do it, never Plan it
        title, planned = (card['title'] or '', bool(card['owner_step']) and card['origin'] != 'machine') if card else ('', False)
        redo = bool(card and card['origin'] == 'machine' and parked_redo(db, suggestion_id))  # Redo it on a fix an update set aside
        for r in db.execute('SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(ids)),)) if ids else []:
            m = json.loads(r['metadata'])
            kinds[r['id']], metas[r['id']] = r['kind'], m
            name = chat_person(str(m.get('sender_display') or '').strip() or str(m.get('from') or '').split('<')[0])
            if _address(m.get('from')) and name and '@' not in name and not m.get('from_me'):
                names[_address(m.get('from'))] = name
        for v in self.store.event_views(ids) if ids else []:
            v['body'] = shown_body(v['body'])[0]  # the model's quoted-history marker never shows in the chat
            kind = kinds.get(v.get('event_id'), '')
            via = v['kind'] if v['kind'] != 'signal' else kind.split('.')[0]
            who, at, text = chat_person(v['from'].split('<')[0]) or v['from'], chat_ms(v['occurred_at']), None
            meta = metas.get(v.get('event_id')) or {}
            v['body'] = message_view.intercom_body(kind, meta, v['body'])
            customer = lambda name, m=meta: 'contact_email' in m and message_view.intercom_role(name, m) == 'customer'
            parts = [p for p in CHAT_PART.finditer(v['body'] or '') if p[4].strip()]
            if parts:  # a conversation (Intercom, a thread): what was asked, then the note of whom the card names
                found = chat_conversation(v['body'], parts, title, self.config.get('owner_name'), meta, customer, opener=who)
                for n, (who, at, text, note) in enumerate(found):
                    owner.append({'kind': 'source', 'from': clamp(who, 120), 'via': via, 'title': clamp(v['title'], 200), 'text': text,
                                  'mine': False, 'at': at, **({'note': True} if note else {})})
                text = '' if found else None
                if found:
                    continue
            # The new part leads; a reply's quoted history folds under it
            people = mail_people(meta) if kind in MAIL_KINDS else ''
            quoted = chat_text(quoted_history(v['body'] or '', v['title'], people), chars=3000) if text is None else ''
            text = chat_excerpt(v['body'], v['title'], people) if text is None else text
            if not text and kind == 'owner.card':  # the viewer drops words that repeat the title; the chat opens with them
                text = chat_text(v['title'], chars=3000)
            if text or v['title']:
                # The owner's own words (New to-do) carry the files they made it with
                made = own_files.pop(suggestion_id, None) if kind == 'owner.card' else None
                owner.append({'kind': 'source', 'from': clamp(who, 120), 'via': via, 'title': clamp(v['title'], 200),
                              'text': text, 'mine': v['from'] == 'You', 'at': at, **({'files': made} if made else {}),
                              **({'attachments': v['attachments'], 'url': v['url']} if kind == 'linkedin.message' and v.get('attachments') else {}),
                              **({'quoted': quoted} if quoted and text else {})})
        # A chat source has only its channel and handle ("#DM U…"): name it after the person the card's sends go to
        for r in db.execute('SELECT payload FROM action_jobs WHERE suggestion_id=? ORDER BY created_at', (suggestion_id,)):
            try:
                person = (chat_draft(json.loads(r['payload'])) or {}).get('to', [])
            except ValueError:
                continue
            if person:
                break
        else:
            person = []
        for i in owner:
            if i['kind'] == 'source' and CHAT_HANDLE.fullmatch(str(i['from']).strip()):
                i['from'] = person[0] if len(person) == 1 else ''
        runs = [r['started_at'] for r in db.execute('SELECT started_at FROM preparation_runs WHERE suggestion_id=?', (suggestion_id,))]
        about = max(((i['at'], i['from']) for i in owner if i['kind'] == 'source' and not i['mine'] and i['from']), default=(0, ''))[1]  # the latest who wrote
        waiting = False  # with a teammate: Later means back to check in, not a snooze of the owner's
        sent_files = chat_files.listed(db, [r['id'] for r in db.execute("SELECT id FROM decisions WHERE suggestion_id=? AND choice='other' AND source='dashboard'", (suggestion_id,))])
        # A note that answered the to-do's question (decision_asks): the question shows as its own line, the note alone
        answered = {r['decision_id']: json.loads(r['questions']) for r in db.execute('SELECT decision_id,questions FROM decision_asks WHERE suggestion_id=?', (suggestion_id,))}
        private_notes = todo_context.active(db, suggestion_id)
        files = chat_files.listed(db, [n['id'] for n in private_notes])
        for note in private_notes:
            name = ai_access.connection_name(db, note['connection_id'])
            owner.append({'kind': 'you', 'text': note['text'], 'via': 'context', 'at': chat_ms(note['created_at']),
                          'files': files.get(note['id'], []),
                          'private_context': (i18n.t('Private note via {}', name) if name else
                                              i18n.t('Private note via a connected AI') if note['connection_id'] else i18n.t('Private file'))})
        owner += [{'kind': 'event', 'text': words, 'at': chat_ms(at)} for at, words in main_chat.in_todo(db, suggestion_id)]
        steer = steering.states(db, self.config, suggestion_id)
        loose = []  # notes saved before that: one a quick pick glued to its question comes apart below (chat_unglued)
        for r in db.execute("SELECT id,choice,feedback,source,created_at FROM decisions WHERE suggestion_id=? AND (source IN ('dashboard','telegram','fleet','expiry','placed','intercom','intercom_replies','notion','linear','todoist','ticktick','ms_todo','google_tasks','handled','plan','correction') OR source LIKE 'ai:%' OR id LIKE 'outcome-wait:%' OR id LIKE 'done-check:%' OR id LIKE 'slack-check:%' OR id LIKE 'result-check:%' OR id LIKE 'still-owed:%' OR id LIKE 'wrote-again:%' OR id LIKE 'skill-created:%') "
                            'ORDER BY rowid', (suggestion_id,)):
            at, via = chat_ms(r['created_at']), (' in Telegram' if r['source'] == 'telegram' else '')
            if r['source'] == 'expiry':  # its moment passed (Store.expire_passed); Undo takes this back like a tap
                owner.append({'kind': 'event', 'text': 'Closed by itself: no longer needed', 'choice': 'complete', 'at': at})
                continue
            if r['source'].startswith('ai:') and r['choice'] in ('move', 'move_undo'):  # its Move (ai_tool_move_todo): "Moved to Work in Claude"
                who = ai_access.connection_name(db, r['source'][3:])
                via = ' in ' + who if who else ' from a connected AI'
            elif r['source'].startswith('ai:'):  # a connected AI's Mark done, Snooze, Not needed or Rename (machine.app.ai_access.ai_decide); Undo in its Activity
                who = ai_access.connection_name(db, r['source'][3:])
                note = clamp(r['feedback'] or '', 300)
                if r['choice'] == 'other' and r['id'] in answered:
                    owner.append(asked_item(answered[r['id']], at))
                    owner.append({'kind': 'you', 'text': r['feedback'], 'at': at, 'via': r['source'],
                                  'private_context': i18n.t('Answer via {}', who) if who else i18n.t('Answer via a connected AI')})
                    continue
                if r['choice'] == 'complete':
                    text = (i18n.t('Marked done from {}: {}', who, note) if who and note else i18n.t('Marked done from {}', who) if who
                            else i18n.t('Marked done from a connected AI: {}', note) if note else i18n.t('Marked done from a connected AI'))
                elif r['choice'] == 'reject':
                    text = (i18n.t('Marked not needed from {}: {}', who, note) if who and note else i18n.t('Marked not needed from {}', who) if who
                            else i18n.t('Marked not needed from a connected AI: {}', note) if note else i18n.t('Marked not needed from a connected AI'))
                elif r['choice'] == 'snooze':
                    text = i18n.t('Snoozed from {}', who) if who else i18n.t('Snoozed from a connected AI')
                elif r['choice'] in ('rename', 'rename_reset'):  # back to its suggested title is a rename too (rename_in)
                    text = i18n.t('Renamed in {}', who) if who else i18n.t('Renamed by a connected AI')  # "Renamed from Claude" reads as its old title
                else:
                    continue
                owner.append({'kind': 'event', 'text': text, 'choice': r['choice'], 'at': at})
                continue
            if r['source'] == 'handled':  # newer messages show it done already (Store.close_handled); Undo takes it back
                owner.append({'kind': 'event', 'text': i18n.t('Closed by itself: {}', clamp(r['feedback'], 200)), 'choice': 'complete', 'at': at})
                continue
            if r['id'].startswith(outcomes.SKILL_DONE_PREFIX):  # approving its skill closed it (skill_task_done), not a Mark done
                owner.append({'kind': 'event', 'text': i18n.t('Done, now that the skill is saved'), 'choice': 'complete', 'at': at})
                continue
            if r['id'].startswith('outcome-wait:'):  # its part went out, the result it is for hasn't come yet (outcomes.wait_for_result)
                if waits_line:
                    owner.append({'kind': 'event', 'text': waits_line, 'at': at})
                continue
            if r['id'].startswith(owner_turn.DECISIONS['chat']) and r['choice'] == 'other':  # asked in Chat: what changed says main_chat.in_todo, never the conversation
                if answered.get(r['id']):
                    owner += [asked_item(answered[r['id']], at), {'kind': 'event', 'text': i18n.t('Answered in Chat'), 'mine': True, 'at': at}]
                continue
            if result_checks.chat_line(r):  # what came was checked against what was agreed; the verdict is its text (result_checks.py)
                owner.append({'kind': 'event', 'text': clamp(r['feedback'], 200), 'at': at})
                continue
            if came := draft_first.chat_line(r):  # what came in while the draft was in the owner's hands (draft_first.py)
                owner.append({'kind': 'event', 'text': clamp(came, 300), 'at': at})
                continue
            if done_checks.chat_line(r):  # its page was read before it came back: not there yet, or couldn't open it
                owner.append({'kind': 'event', 'text': clamp(r['feedback'], 200), 'at': at})
                continue
            if r['id'].startswith(promises.OWED_PREFIX):  # the reply only promised the work: it stays open (promises.keep_owed)
                owner.append({'kind': 'event', 'text': promises.owed_line(r['feedback']), 'at': at + 1})  # under its send, also in the same millisecond
                continue
            if r['id'].startswith(WROTE_AGAIN_PREFIX):  # they replied on their promise; it stays open (Store.settle_awaiting)
                owner.append({'kind': 'event', 'text': i18n.t('They wrote again'), 'at': at})
                continue
            if r['id'].startswith('handoff-checkin:'):  # Check in now (machine/fleet/core.py handoff_checkin): a tap, not the owner's words
                owner.append({'kind': 'event', 'text': 'Asked for a check-in', 'choice': 'checkin', 'mine': True, 'at': at})
                continue
            if r['source'] == 'plan':  # a newer message overturned its plan (Store.plan_changed); Undo takes this back like a tap
                owner.append({'kind': 'event', 'text': i18n.t('Updated: {}', clamp(r['feedback'], 200)), 'choice': 'complete', 'at': at})
                continue
            if r['source'] == corrections.REDO_SOURCE:  # a fix on another to-do redoes this draft (corrections.pending_work)
                owner.append({'kind': 'event', 'text': corrections.redo_chat_line(db, r['id'], r['feedback']), 'at': at})
                continue
            if r['source'] == 'intercom_replies':  # drafted again as a reply in Intercom (Store.redraft_intercom_emails)
                owner.append({'kind': 'event', 'text': i18n.t('Intercom replies are on: writing the reply there'), 'at': at})
                continue
            if r['source'] == 'intercom' and r['id'].startswith(('intercom-closed:', 'intercom-answered:')):
                # the team closed or answered it in Intercom (Store.close_handled_intercom); Undo takes this back like a tap
                who = clamp(r['feedback'] or '', 100)
                if r['id'].startswith('intercom-closed:'):
                    text = i18n.t('Closed in Intercom by {}', who) if who else i18n.t('Closed in Intercom')
                else:
                    text = i18n.t('Answered in Intercom by {}', who) if who else i18n.t('Answered in Intercom')
                owner.append({'kind': 'event', 'text': text, 'choice': 'complete', 'at': at})
                continue
            if r['source'] == 'notion':  # the task was done in Notion (Store.close_done_notion); Undo takes this back like a tap
                owner.append({'kind': 'event', 'text': i18n.t('Done in Notion'), 'choice': 'complete', 'at': at})
                continue
            if r['source'] == 'linear':  # every issue of it was done in Linear (Store.close_done_linear)
                owner.append({'kind': 'event', 'text': i18n.t('Done in Linear'), 'choice': 'complete', 'at': at})
                continue
            if r['source'] in task_sync.SERVICES:  # its task was done, reopened, moved or (a copy) deleted there (Store.follow_tasks); a rename shows as the title
                name = task_sync.DISPLAY_NAMES[r['source']]
                if r['choice'] == 'snooze' or r['id'].startswith('task-back:'):  # moved to a later day there, or to today
                    owner.append({'kind': 'event', 'text': i18n.t('Snoozed in {}', name) if r['choice'] == 'snooze' else i18n.t('Brought back in {}', name),
                                  'choice': 'snooze' if r['choice'] == 'snooze' else 'unsnooze', 'at': at,
                                  **({'task_snooze': True} if r['choice'] == 'snooze' else {})})
                elif r['choice'] in ('complete', 'reopen'):
                    said = (i18n.t('Reopened in {}', name) if r['choice'] == 'reopen' else i18n.t('Deleted in {}', name) if r['id'].startswith('task-deleted:')
                            else i18n.t('Done in {}', name))
                    owner.append({'kind': 'event', 'text': said,
                                  'choice': r['choice'], 'at': at})
                continue
            if r['source'] == 'intercom':  # a teammate was assigned the conversation (Store.close_taken_intercom)
                owner.append({'kind': 'event', 'text': i18n.t('Closed by itself: {} took it in Intercom', r['feedback']) if r['feedback']
                              else i18n.t('Closed by itself: a teammate took it in Intercom'), 'choice': 'complete', 'at': at})
                continue
            if r['source'] == 'fleet' or r['choice'] != 'snooze':
                was, waiting = waiting, r['source'] == 'fleet' and r['id'].startswith('fleet-handoff-wait-')
                if r['source'] == 'fleet':
                    if r['id'].startswith('fleet-handoff-result-'):  # they took it on; the result isn't there yet (outcomes.py)
                        if waits_line:
                            owner.append({'kind': 'event', 'text': waits_line, 'at': at})
                    elif r['choice'] == 'complete' and ' is on it · ' in (r['feedback'] or ''):  # a teammate took it on (silent acceptance)
                        owner.append({'kind': 'event', 'text': clamp(r['feedback'], 200), 'choice': 'complete', 'at': at})
                    elif r['choice'] == 'reject' and r['id'].startswith('fleet-withdrawn-'):  # the teammate who handed it took it back
                        owner.append({'kind': 'event', 'text': clamp(r['feedback'], 200), 'choice': 'reject', 'handoff': True, 'at': at})
                    continue
                if was and r['choice'] == 'accept':
                    owner.append({'kind': 'event', 'text': 'Brought it back for a check-in' + via, 'choice': 'checkin', 'mine': True, 'at': at})
                    continue
            elif waiting:
                owner.append({'kind': 'event', 'text': 'Moved the check-in' + via, 'choice': 'snooze', 'mine': True, 'at': at})
                continue
            if r['choice'] == 'other' and r['id'].startswith(talk_live.RELAY_PREFIX):
                continue   # Talk live handed this to the chat: the owner's own words are the talk lines
            if r['choice'] == 'other':
                attached = sent_files.get(r['id'], [])
                said = '' if attached and r['feedback'] in CHAT_FILES_ONLY else clamp(r['feedback'], decision_rows.SAID_MAX)
                if answered.get(r['id']):
                    # Several answers at once come as one line per question, the question then its answer: the
                    # questions it answered show as the asked line, the owner's message as the answers alone
                    said, pairs = chat_unglued(said, answered[r['id']])
                    owner.append(asked_item(pairs or answered[r['id']], at))
                owner.append({'kind': 'you', 'text': said, 'via': r['source'], 'at': at, **({'files': attached} if attached else {}), **steer.get(r['id'], {})})
                if r['id'] not in answered and said:
                    loose.append(owner[-1])
            elif r['choice'] == 'use_sources':  # "Use this email for this to-do" (use_sources): "Added the email to this to-do"
                used = db.execute('SELECT event_ids,mail FROM card_uses WHERE decision_id=?', (r['id'],)).fetchone()
                if used:
                    owner.append({'kind': 'event', 'text': i18n.t(use_line(len(json.loads(used['event_ids'])), bool(used['mail']))) + via,
                                  'choice': 'use_sources', 'mine': True, 'at': at})
            elif r['choice'] == 'routine_change':  # Also change the routine, confirmed (routine_changes.save): its name
                owner.append({'kind': 'event', 'text': i18n.t('Changed the routine {}', r['feedback']), 'choice': 'routine_change', 'mine': True, 'at': at})
            elif r['choice'] in ('move', 'move_undo'):  # More, Move to (move_card): "Moved to Work"; its Undo takes the line back
                last = next((i for i in reversed(owner) if i.get('choice') == 'move'), None) if r['choice'] == 'move_undo' else None
                if last:
                    owner.remove(last)
                    continue
                moved = db.execute('SELECT area FROM card_moves WHERE decision_id=?', (r['id'],)).fetchone()
                if moved:
                    areas = todo_areas.areas(self.config.get('accounts', []))
                    line = todo_areas.moved_line(moved['area'], sum(a['id'] != todo_areas.PERSONAL for a in areas), self.config.get('accounts', []))
                    owner.append({'kind': 'event', 'text': (i18n.t(*line) if isinstance(line, tuple) else i18n.t(line)) + via,
                                  'choice': 'move', 'mine': r['source'] != 'placed', 'at': at})  # placed: it moved itself
            elif r['choice'] == 'cancel_send':
                owner.append({'kind': 'event', 'text': i18n.t('Canceled'), 'mine': True, 'at': at})
            elif r['choice'] in CHAT_OWNER_WORDS:  # a send shows as what went out, below
                why = ': ' + clamp(r['feedback'], 300) if r['choice'] == 'reject' and r['feedback'] else ''
                taps = [i for i in owner if i.get('choice')]
                ran = any(0 <= chat_ms(t) - at < 120000 for t in runs)  # Do it on a snoozed card brings it back and starts it
                choice = 'unsnooze' if r['choice'] == 'accept' and taps and taps[-1]['choice'] == 'snooze' and not ran else r['choice']
                if taps and (choice == 'undo' or (taps[-1]['choice'], choice) in CHAT_UNDONE and at - taps[-1]['at'] < 60000):
                    owner.remove(taps[-1])
                    continue
                said = ('Unsnoozed' if choice == 'unsnooze' else 'Plan it' if choice == 'accept' and planned
                        else 'Started redoing the fix' if choice == 'accept' and redo else CHAT_OWNER_WORDS[choice])
                owner.append({'kind': 'event', 'text': said + via + why,
                              'choice': choice, 'mine': True, 'at': at})
        owner.extend(card_chat_handoffs(db, suggestion_id))
        owner.extend({**x, 'at': chat_ms(x['at'])} for x in fleet_reviews.chat_lines(db, suggestion_id))
        owner.extend(self.card_chat_learned(db, suggestion_id))
        owner.extend({**x, 'at': chat_ms(x['at'])} for x in send_later.chat_items(db, suggestion_id))  # a scheduled message that never went
        recipe = recurring.method_item(db, suggestion_id)  # a repeating to-do's way of doing it, saved from here: Edit and Undo
        if recipe:
            owner.append({**recipe, 'at': chat_ms(recipe['at'])})
        owner.extend({**x, 'at': chat_ms(x['at'])} for x in self.routine_chat_items(db, suggestion_id))  # "repeat this every week": what was saved
        owner.extend({**x, 'at': chat_ms(x['at'])} for x in corrections.chat_items(db, suggestion_id))  # fixed where it came from
        for r in db.execute('SELECT j.id,payload,j.status,source,j.created_at,j.updated_at,approval_id,j.retry_at,basis,'
                            't.status snooze_status,t.account_id snooze_account FROM action_jobs j '
                            'LEFT JOIN thread_snoozes t ON t.job_id=j.id WHERE suggestion_id=? ORDER BY j.created_at', (suggestion_id,)):
            if send_later.owner_cancelled(db, r):
                continue  # the explicit owner decision above survives even when the same draft is approved again
            try:
                payload = json.loads(r['payload'])
            except ValueError:
                continue
            basis = action_basis.read(r['basis']) or {}
            if basis.get('kind') == 'ai_approval':
                wait = action_basis.can_undo_send(r, now())
                owner.append({'kind': 'event', 'text': i18n.t('Email queued by {}', basis['name']), 'mine': False,
                              'at': chat_ms(r['created_at']) - 1,
                              **({'undo_voice': r['approval_id']} if wait else {})})
            if r['source'] in ('voice', 'ai_card'):
                wait = action_basis.can_undo_send(r, now())
                via = (action_basis.read(r['basis']) or {}).get('via')
                said = 'Sent from the card in ChatGPT' if r['source'] == 'ai_card' else \
                    {action_basis.SIRI: 'Approved with Siri', action_basis.ANDROID: 'Approved with the Android assistant', 'watch': 'Approved on the watch'}.get(via, 'Approved by voice')
                owner.append({'kind': 'event', 'text': said, 'mine': True, 'at': chat_ms(r['created_at']) - 1,
                              **({'undo_voice': r['approval_id'], 'undo_until': chat_ms(r['retry_at'])} if wait else {})})
            # The live draft shows the Outlook check or warning. Don't also record it as a sent message.
            if r['status'] == 'sent' and snooze_send_status(r['snooze_status'], r['snooze_account'],
                                                          self.config.get('accounts', [])) in ('confirming', 'send_unconfirmed'):
                continue
            draft = chat_draft(payload)
            if draft:
                if len(draft['to']) == 1 and _address(draft['to'][0]) and str(payload.get('to_name') or '').strip():
                    names.setdefault(_address(draft['to'][0]), chat_person(str(payload['to_name']).strip()))  # "Sent to Sam", not the address
                to = ', '.join(chat_name(t, names, about) for t in draft['to'][:3]) or (about.split() or ['them'])[0]
                to += CHAT_ON.get(draft['kind'], '')
                text = {'sent': f'Sent to {to}', 'cancelled': 'Send canceled', 'failed': f'Didn’t go out to {to}'}.get(r['status'], f'Sending to {to}…')
                if draft['kind'] == 'intercom':  # who it went as: the owner's own Intercom admin
                    who = clamp(' '.join(str(payload.get('as_name') or 'your Intercom admin').split()), 100)
                    text = {'sent': f'Sent as {who} in Intercom', 'cancelled': 'Send canceled', 'failed': 'Didn’t go out in Intercom'}.get(r['status'], f'Sending as {who} in Intercom…')
                owner.append({'kind': 'event', 'text': text, 'sent': draft['body'] if r['status'] == 'sent' else None,
                              'mine': r['source'] != 'auto' and r['status'] != 'failed',
                              'at': chat_ms(r['updated_at'] if r['status'] == 'sent' else r['created_at'])})  # when it went, not when it was approved
            elif isinstance(payload.get('label'), str) and payload['label'].strip():
                # A step without a draft (a calendar change, a merge, a finish): its label, and how it went unless it went
                label, how = clamp(payload['label'], 120), CHAT_STEP_HOW.get(r['status'], '')
                owner.append({'kind': 'event', 'text': label + how, 'mine': r['status'] not in CHAT_STEP_FAILED, 'at': chat_ms(r['created_at'])})
        # How you write, learned from a note or an edit on this card: one line per channel it changed, with Edit to fix it
        for r in db.execute("SELECT at,text FROM rule_changes WHERE kind='voice' AND ref IN ("
                            "SELECT 'decision:'||id FROM decisions WHERE suggestion_id=? UNION SELECT 'edit:'||id FROM draft_edits WHERE suggestion_id=?) "
                            'ORDER BY id', (suggestion_id, suggestion_id)):
            channel = str(r['text']).split(' voice: ', 1)[0] if ' voice: ' in str(r['text']) else ''
            if channel:
                owner.append({'kind': 'event', 'text': i18n.t('Saved to How you write: {}', i18n.t('Everywhere') if channel == 'All' else channel),
                              'voice': channel, 'at': chat_ms(r['at'])})
        # Each preparation's own saved results: what it said and the drafts it left, in the order it saved them.
        results, asks = {}, []  # asks: (at, question) for each question a run stopped on
        for r in db.execute("SELECT c.job_id,c.params,c.started_at,c.error FROM preparation_calls c JOIN preparation_runs p ON p.job_id=c.job_id "
                            "WHERE p.suggestion_id=? AND c.tool='assistant_signals' ORDER BY c.started_at", (suggestion_id,)):
            try:
                params = json.loads(r['params'])
            except (ValueError, TypeError):
                continue
            args = params.get('args') if isinstance(params, dict) and isinstance(params.get('args'), dict) else {}
            if not r['error'] and params.get('action') == 'preparation_blocked' and args.get('suggestion_id') == suggestion_id:
                asks.extend((chat_ms(r['started_at']), q['question']) for q in blocker_questions(args.get('questions')))
            if r['error'] or params.get('action') != 'prepare' or args.get('suggestion_id') != suggestion_id:
                continue
            actions = args.get('next_actions') if isinstance(args.get('next_actions'), list) else [args.get('next_action')]
            body, files = chat_result_files(args.get('reply') if str(args.get('reply') or '').strip() else args.get('body'))
            text = chat_reply(re.sub(r'\[([^\]\n]{1,200})\]\((?!https?:)[^)\s]{1,500}\)', r'\1', chat_text(body)))[0]
            # its drafts, and a final step's (Book, Submit) what goes out, so the owner sees it before the tap
            drafts = [d for d in (chat_draft(x) or chat_final_step(x) for x in actions) if d][:3]
            for d in drafts:
                d['to'] = [chat_name(t, names, about) for t in d['to']]
            results.setdefault(r['job_id'], []).append({'kind': 'reply', 'text': text, 'drafts': drafts, 'files': files,
                                                       'at': chat_ms(r['started_at'])})
        # A reply that told of a schedule that isn't there (routine_claim_check): the truth on top of the one that said it
        for job, at in routine_asks.untrue(db, suggestion_id):
            said = [r for r in results.get(job, []) if r['at'] <= chat_ms(at)]
            if said and not said[-1].get('untrue'):
                said[-1].update(text=self.routine_untrue(said[-1]['text']), untrue=True)
        # Do it on a to-do from the computer's logs (Store.machine_fix): how each run of its fix went, as its reply
        try:
            ran = {x.get('job_id'): x.get('text') for x in json.loads(db.execute('SELECT outcome FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()[0] or '{}').get('fix_results', [])}
        except (ValueError, TypeError, AttributeError):
            ran = {}
        for r in db.execute("SELECT job_id,finished_at FROM preparation_runs WHERE suggestion_id=? AND status='machine_fix'", (suggestion_id,)) if ran else []:
            if ran.get(r['job_id']):
                results[r['job_id']] = [{'kind': 'reply', 'text': str(ran[r['job_id']]), 'drafts': [], 'files': [], 'at': chat_ms(r['finished_at'])}]
        # The chat's Stop: what the run had said so far stays (unless it had saved a result), cut off with "…" and
        # marked Stopped on the reply itself (the dashboard's small note under it), also when it had said nothing yet
        # Stop in the Browser view says so as an event line; the reply shows only when the run had said something.
        for r in db.execute('SELECT job_id,text,at,via FROM chat_stops WHERE suggestion_id=? ORDER BY at', (suggestion_id,)):
            if r['via'] == 'browser':
                owner.append({'kind': 'event', 'text': 'Stopped from the browser', 'mine': True, 'at': chat_ms(r['at'])})
                if not (r['text'] or '').strip():
                    results.setdefault(r['job_id'], [])
                    continue
            if r['job_id'] not in results:
                text = (r['text'] or '').rstrip()
                results[r['job_id']] = [{'kind': 'reply', 'text': text + '…' if text and not text.endswith(('…', '...')) else text,
                                         'drafts': [], 'files': [], 'stopped': True, 'at': chat_ms(r['at'])}]
        # Work handed to a coding agent (Hand to Claude Code / Codex): when it went, each change asked of it, and what came back
        jobs = db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='agent_jobs'").fetchone()  # only once agents are set up
        for r in db.execute('SELECT * FROM agent_jobs WHERE suggestion_id=? ORDER BY created_at', (suggestion_id,)) if jobs else []:
            name, r = display_names.agent_name(r['tool']), dict(r)
            def listed(key):
                try:
                    found = json.loads(r.get(key) or '[]')
                except ValueError:
                    return []
                return [x for x in found if isinstance(x, dict)] if isinstance(found, list) else []
            # changes asked of the agent: a name of their own, so the run's questions (`asks`, above) stay what they are
            changes = [x for x in listed('asks') if str(x.get('text') or '').strip()]
            # The handoff is the first turn (its brief); each change asked of it after is the next one. Every turn's
            # answer follows the message it answers, also for jobs from before each answer was kept (read back from
            # the turn's own transcript in the job folder).
            owner.append({'kind': 'event', 'text': 'Handed to ' + name, 'mine': True, 'at': chat_ms(r['created_at'])})
            for ask in changes:
                owner.append({'kind': 'you', 'text': clamp(str(ask['text']), 5000), 'via': 'agent', 'to': name, 'at': chat_ms(ask.get('at'))})
            for answer in agent_jobs.turn_answers(r, self.agent_folder(r['id'])):
                files = answer['files'][:10]
                text, quiet, full = chat_agent_text(answer['summary'], files, full=True)
                owner.append({'kind': 'agent', 'id': r['id'], 'name': name, 'text': text, 'files': files, 'nothing_sent': quiet,
                              'at': answer['at'], **({'full': full} if full else {})})
            if r['status'] in ('failed', 'cancelled'):
                owner.append({'kind': 'event', 'text': f"{name} {'stopped' if r['status'] == 'failed' else 'cancelled'}", 'at': chat_ms(r['finished_at'] or r['updated_at'])})
        owner.extend(talk_live.lines(db, suggestion_id))  # what was said in a live conversation (Talk live)
        looked = meeting_prep.searched(db, suggestion_id)  # a briefing's web searches: it has no session with steps
        if looked:
            owner.append({'kind': 'steps', 'count': looked[0], 'steps': [{'line': [CHAT_STEP_LINES['web_search']], 'n': looked[0]}], 'at': chat_ms(looked[1])})
        for i in loose if asks else []:
            i['text'], asked = chat_unglued(i['text'], [q for at, q in asks if at <= i['at']])
            if asked:
                owner.append(asked_item(asked, i['at']))
        for i in owner:
            i.pop('choice', None)
        return owner, results

    @staticmethod
    def card_chat_learned(db, suggestion_id):
        """What this card's notes taught, from the database itself (never from what a reply says): each fact or rule
        saved from a note here (a channel voice shows as its own 'Saved to How you write' line). The chat shows them as
        quiet lines that open the learning on What I've learned. A fact says where it stands now: saved, removed
        (Undo), or condensed into another (`into`, that fact's id, or 0 when it went into a voice or a skill). One about a
        person, organization or project says which (`about`: id and name): it lives on that record's page. A contact
        detail moved onto someone's record (machine/people/contact_facts.py) says whose (`record`, `name`), with that move's Undo."""
        out, about = [], {}
        # CROSS: from the few notes about someone to whom they are about, never through every person in the Graph
        tied = db.execute('SELECT a.fact_id,a.node_id FROM fact_about a CROSS JOIN facts f ON f.id=a.fact_id CROSS JOIN decisions d ON d.id=f.decision_id '
                          'WHERE d.suggestion_id=? AND a.removed_at IS NULL ORDER BY a.created_at,a.node_id', (suggestion_id,)).fetchall()
        who = fact_links.records(db, {r['node_id'] for r in tied})
        for r in tied:
            if r['node_id'] in who:
                about.setdefault(r['fact_id'], {'id': r['node_id'], 'name': clamp(who[r['node_id']]['name'], 80)})
        for r in db.execute("SELECT f.id,f.kind,f.text,f.created_at,f.removed_at,f.merged_into FROM decisions d CROSS JOIN facts f ON d.id=f.decision_id "
                            "WHERE d.suggestion_id=? AND NOT EXISTS (SELECT 1 FROM facts o WHERE o.merged_into='fact:'||f.id) "
                            "ORDER BY f.created_at,f.id", (suggestion_id,)):
            into = str(r['merged_into'] or '')
            moved = contact_facts.moved_to(db, r['id']) if into.startswith(contact_facts.MOVED) else None
            if moved:
                out.append({'kind': 'learned', 'what': 'fact', 'id': r['id'], 'text': clamp(r['text'], 300), 'state': 'record', **moved, 'at': chat_ms(r['created_at'])})
                continue
            state = 'merged' if into else 'removed' if r['removed_at'] else 'saved'
            out.append({'kind': 'learned', 'what': 'draft' if r['kind'] == 'draft' else 'fact', 'id': r['id'], 'text': clamp(r['text'], 300),
                        'state': state, **({'into': int(into[5:]) if into.startswith('fact:') and into[5:].isdigit() else 0} if into else {}),
                        **({'about': about[r['id']]} if r['id'] in about and state == 'saved' else {}),
                        'at': chat_ms(r['created_at'])})
        return out

    def agent_work(self, suggestion_id, job=None):
        """Work handed to Claude Code or Codex on this card (agent_jobs.card_work), as a block for its chat turn or
        preparation: part of the card's state and the latest truth of what was done. Empty without any. `job`: the
        preparation it goes in; when that is the owner's own Do it after a finished job, the step that job left for them
        (a push, publish or deploy) is theirs to have run now (AGENT_DO_IT_NOTE)."""
        with self.store.connect() as db:
            if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='agent_jobs'").fetchone():
                return ''
            rows = db.execute('SELECT * FROM agent_jobs WHERE suggestion_id=? ORDER BY created_at', (str(suggestion_id),)).fetchall()
            do_it = bool(rows) and self.owner_do_it(db, job, rows[-1])
        def when(value):
            try:
                found = dt.datetime.fromisoformat(str(value))
            except ValueError:
                return ''
            return (found if found.tzinfo else found.replace(tzinfo=dt.timezone.utc)).astimezone(local_tz()).strftime('%a %Y-%m-%d %H:%M')
        lines = agent_jobs.card_work(rows[-3:], self.agent_folder, when)
        if lines and do_it:
            lines.append(AGENT_DO_IT_NOTE)
        return ('\n\n' + AGENT_WORK_NOTE + '\n' + '\n'.join(lines)) if lines else ''

    @staticmethod
    def owner_do_it(db, job, latest):
        """Whether this preparation is the owner's own Do it tap (dashboard or Telegram), made after the card's latest
        Claude Code or Codex job finished with a result they haven't closed or set aside. Not a run prepared ahead (nobody
        tapped), not a confirmed final step (that runs its own step) and not a chat message (that says what it wants).
        Without `job`, the card's preparation starting or running now."""
        if job is None:
            row = db.execute("SELECT p.suggestion_id,p.decision_id,p.action_id,s.early FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id "
                             "WHERE p.suggestion_id=? AND p.status IN ('starting','running')", (latest['suggestion_id'],)).fetchone()
            job = row and {'suggestion_id': row['suggestion_id'], 'decision_id': row['decision_id'], 'ahead': bool(row['early']), 'finish': row['action_id']}
        if not isinstance(job, dict) or job.get('ahead') or job.get('finish') or not job.get('decision_id'):
            return False
        if str(job['decision_id']).startswith(NOTICE_DECISION):
            return False  # a notification's button: the owner hasn't seen the job's result (push.notice_decision_refused)
        if latest['status'] != 'result' or latest['outcome'] in ('done', 'set_aside'):
            return False
        tap = db.execute("SELECT created_at FROM decisions WHERE id=? AND suggestion_id=? AND choice='accept' AND source IN ('dashboard','telegram')",
                         (str(job['decision_id']), str(job.get('suggestion_id') or latest['suggestion_id']))).fetchone()
        return bool(tap) and str(tap['created_at']) >= str(latest['finished_at'] or latest['updated_at'] or '')

    def card_chat_gateway(self, request):
        """chat-history-run.mjs: the Gateway's chat.history for one preparation session; {'error'} when unavailable."""
        if openclaw_off.on(self.config):
            return {'error': 'unavailable'}
        openclaw_use.note()
        env = {**node_env(self.config), 'ASSISTANT_STATE_DIR': str(Path(self.config['database']).expanduser().resolve().parent),
               'OPENCLAW_CONFIG_PATH': os.path.abspath(Path(self.config.get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json').expanduser())}
        try:
            result = subprocess.run([node_bin(self.config), str(ROOT / 'helpers' / 'chat-history-run.mjs')], env=env,
                                    input=encoded(request), capture_output=True, text=True, timeout=40)
            if result.returncode == 0:
                return json.loads(result.stdout)
            if 'ERR_MODULE_NOT_FOUND' in (result.stderr or ''):  # its pinned Node packages aren't there: put them in
                self.chat_packages_install()
                return {'error': 'unavailable', 'reason': 'setup'}
            return {'error': 'unavailable'}
        except subprocess.TimeoutExpired:
            return {'error': 'unavailable', 'reason': 'timeout'}
        except (ValueError, OSError):
            return {'error': 'unavailable'}

    def chat_packages_install(self):
        """The chat helper's pinned Node packages (package-lock.json) are missing, say because npm ci failed during the
        install: put them in the way the installer does (npm ci, no install scripts), in the background and at most every
        10 minutes, so the chat's next read ("Trying again…") gets the replies instead of failing for good."""
        if time.monotonic() - getattr(self, '_chat_packages_tried', -1e9) < 600:
            return
        self._chat_packages_tried = time.monotonic()

        def install():
            import installer  # setup code, loaded only for this repair
            LOG.warning('card chat node packages missing; installed=%s', installer.install_node_packages(node_bin(self.config), ROOT))
        threading.Thread(target=install, name='chat-packages', daemon=True).start()

    def card_chat_action(self, name, args, owner_dashboard=False):
        if owner_dashboard and not args.get('cursor'):
            self.store.note_activity('opened', args.get('suggestion_id'))  # a to-do opened (its chat's first read)
        return self.card_chat(args.get('suggestion_id'), args.get('cursor'))

    def chat_stop_action(self, name, args, owner_dashboard=False):
        return self.chat_stop(args.get('suggestion_id'), via='browser' if args.get('via') == 'browser' else None)

    def chat_model_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner picks the model, on the dashboard')
        if name == 'chat_fast_set':
            return self.chat_fast_set(args)
        return self.chat_model_default(args) if name == 'chat_model_default' else self.chat_model_set(args)
