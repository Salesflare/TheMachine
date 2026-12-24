"""Follow-ups in the service (follow_ups.py has the follow-ups themselves): the step that finds the owner's threads
waiting for an answer, bounces, the lines a to-do shows, a change from chat and the send. Moved out of assistant.App as
is. A mixin of assistant.App (APP_MIXINS)."""
import datetime as dt
import itertools
import json
import logging
from pathlib import Path
import re
import sqlite3
import time
import uuid

import bounces
import follow_ups
from machine.graph import core as graph
import i18n
from machine.config import WORKSPACE
from machine.store import action_outcomes, ahead_budget
from machine.sources.calendar import company_domains
from machine.sources.gmail import Gmail, MAIL_KINDS
from machine.store import cards as waiting_cards, decision_rows, thread_rows
from machine.store.evidence_moments import Moments, conversation_of
from machine.store.review import own_message
from machine.text import _address
from machine.learning import memory_use
import model_budget
import models
import next_actions
from machine import own_addresses
from machine.skills import core as skills
from sources import MICROSOFT_SERVICES, SourceError
from timeutil import WORK_HOURS, days_since, in_hours, local_tz, now
from machine import todo_areas
from machine import todo_states
from machine.kinds import TO_PERSON
from machine.owner_error import OwnerError

LOG = logging.getLogger('personal-assistant')


# A to-do's projects and boards, for the skills that fit its preparation: its event ids bound as one JSON list
PREP_PROJECTS_SQL = ('SELECT DISTINCT p.name,b.name AS board FROM event_projects e JOIN projects p ON p.id=e.project_id '
                     'LEFT JOIN boards b ON b.id=p.board_id WHERE e.event_id IN (SELECT value FROM json_each(?))')
OWNER_WHO = 'the owner'  # activity_who: a message the owner wrote
WINDOW_ROWS = 400  # rows read per conversation when they are filtered (keep) before the limit: a window's narrowed rows, at most
NEWER_KINDS = ('gmail.message', 'slack.message', 'teams.message', 'whatsapp.message', 'telegram.message', 'signal.message', 'imessage.message', 'linkedin.message', 'x.dm')


def newer_activity(db, event_ids, owner_slack_ids=(), teammates=(), domains=(), limit=5, after='', moments=None, until='9999', keep=None, only=None):
    """Messages already synced into a to-do's own conversations (its email thread, Slack thread or DM, chat) after its
    newest evidence in each (evidence_moments.py): someone may have answered or handled it since. Only who and when, from
    what is stored; no model call and no message text. Newest last, at most `limit`, shared between
    the conversations (a busy one doesn't hide the answer in another), each {'id', 'at', 'channel', 'who'}.
    after: nothing up to this moment in any of them (a follow-up's: it is about the whole exchange). until: nothing
    after it. keep(event, who): only what it keeps counts, before the limit (done_elsewhere.py: the owner's own, and it
    keeps what it ruled out, so the next read goes past it). only: applied
    with the window (action_outcomes.unjudged; done_elsewhere.py: the accounts it may read, and what it judged already)."""
    ids = [i for i in event_ids or [] if isinstance(i, int)]
    if not ids:
        return []
    moments = moments or Moments(db, ids)
    extra, values = action_outcomes.unjudged(only)
    found, seen = [], set(ids)
    teammates = {str(e).lower(): name for e, name in dict(teammates).items()} if teammates else {}
    for row, m in moments.rows:
        if row['kind'] not in NEWER_KINDS:
            continue
        key = conversation_of(row['kind'], m)
        if not key or row['kind'] == 'slack.message' and not m.get('thread_ts') and not key.startswith('D'):
            continue  # a channel message outside a thread: the channel holds many other matters
        field = 'thread_id' if row['kind'] == 'gmail.message' else 'channel_id' if row['kind'] == 'slack.message' else 'chat_id' if m.get('chat_id') else 'conversation_id'
        latest, found_here = max(moments.of(row['account_id'], row['kind'], m), after), []
        plus = thread_rows.plus(db, field, key)
        for e in db.execute(f"SELECT e.id,e.account_id,e.kind,e.occurred_at,e.metadata,e.version FROM events e WHERE {plus}e.account_id=? AND {plus}e.kind=? AND e.deleted=0 "
                            f"AND e.occurred_at>? AND e.occurred_at<=? AND json_extract(e.metadata,'$.{field}')=? {extra} ORDER BY e.occurred_at DESC LIMIT ?",
                            (row['account_id'], row['kind'], latest, until, key, *values, 50 if keep is None else WINDOW_ROWS)):
            if e['id'] in seen:
                continue
            em = json.loads(e['metadata'] or '{}')
            # A Slack channel holds many matters: only the same thread counts there (a DM is one conversation).
            if row['kind'] == 'slack.message' and m.get('thread_ts') and em.get('thread_ts') != m['thread_ts'] and em.get('ts') != m['thread_ts']:
                continue
            seen.add(e['id'])
            if row['kind'] == 'gmail.message' and bounces.system_sender(em.get('from')):
                continue  # a delivery report answers nothing (bounces.py tells what bounced)
            who = activity_who(e, em, owner_slack_ids, teammates, domains)
            if keep is None or keep(e, who):
                found_here.append({'id': e['id'], 'at': e['occurred_at'], 'channel': e['kind'].split('.')[0], 'who': who})
        found.append(found_here)  # newest first
    shared = [x for turn in itertools.zip_longest(*found) for x in turn if x]
    return sorted(shared[:limit], key=lambda x: x['at'])


def activity_who(event, m, owner_slack_ids=(), teammates=(), domains=()):
    """Who wrote a newer message, in a few words: the owner, a teammate, someone at the same company, or their address."""
    address = _address(m.get('from'))
    if own_message(dict(event), owner_slack_ids):
        return OWNER_WHO
    if address and address in teammates:
        return f"{teammates[address] or address} (a teammate)"
    if address and own_addresses.email_domain(address) in domains:
        return f"{address} (same company)"
    return address or str(m.get('sender_name') or m.get('user_name') or m.get('from') or 'someone else')[:80]


class FollowUpsApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'promise': 'promise_action', 'follow_up_change': 'follow_up_change_action',
               'follow_up_bring_back': 'follow_up_bring_back_action', 'follow_up_end': 'follow_up_end_action',
               'follow_up_stop': 'follow_up_stop_action', 'follow_up_pause': 'follow_up_pause_action',
               'follow_up_settings': 'follow_up_settings_action', 'follow_up_save': 'follow_up_settings_action'}

    # Automated follow-ups (follow_ups.py): drafted in a low-priority background pass, sent only through the outbox.
    def follow_up_board_views(self, db):
        """The board view's follow-up state, asked after the board (api/graph/follow-ups): per board whether they're on
        and the next date ({'boards': {id: …}}), per project its next follow-up or the note ({'projects': {node: …}})."""
        try:
            follow_ups.ensure(db)
            found = follow_ups.views(db, now(), self.follow_up_sendable(), self.follow_up_mine(), self.follow_up_own(db),
                                   self.follow_up_work())
        except sqlite3.Error:
            return {'boards': {}, 'projects': {}}
        return {'boards': {str(k): v for k, v in found['boards'].items()},
                'projects': {f'project:{pid}': {k: view[k] for k in ('state', 'next_at', 'n', 'max', 'own', 'end', 'reason', 'pause')}
                             for pid, view in found['projects'].items() if view['on'] or view.get('end') or view.get('reason') == 'bounced'}}

    def follow_up_annotate(self, db, boards):
        """The board view's follow-up state on these boards (graph.boards), as the board view had it before it came apart."""
        found = self.follow_up_board_views(db)
        for b in boards:
            b['follow_ups'] = found['boards'].get(str(b['id'])) or {'on': False, 'next_at': None}
            for p in b['projects']:
                if p['id'] in found['projects']:
                    p['follow_up'] = found['projects'][p['id']]

    def follow_up_project(self, db, node_id):
        """A project page's follow-ups: the setting that applies (its own or its board's), the next one, the note when a
        round ended, and what went out."""
        follow_ups.ensure(db)
        pid = int(str(node_id).split(':', 1)[1])
        p = db.execute('SELECT * FROM projects WHERE id=?', (pid,)).fetchone()
        if not p:
            return None
        settings, source = follow_ups.effective(db, p)
        view = follow_ups.views(db, now(), self.follow_up_sendable(), self.follow_up_mine(), self.follow_up_own(db),
                                   self.follow_up_work(), only=pid)['projects'].get(pid) or {}  # only this one: not every project's
        ends = [dict(r) for r in db.execute('SELECT n,moved,judged,at FROM follow_up_ends WHERE project_id=? ORDER BY at DESC LIMIT 4', (pid,))]
        return {'on': bool(settings and settings.get('on')), 'source': source, 'next_at': view.get('next_at'), 'state': view.get('state'),
                'reason': view.get('reason'), 'n': view.get('n'), 'max': (settings or {}).get('max'), 'ends': ends,
                'pause': follow_ups.paused(db, p, now()) if settings and settings.get('on') else None,
                'activity': follow_ups.activity(db, pid)}

    def follow_up_sendable(self):
        return follow_ups.sendable(self.config.get('accounts') or [])

    def follow_up_work(self):
        """The owner's work week for Only on work days (follow_ups.work_week): the work days and start of their Work hours
        in their time zone, and the side of each account (a project on no board is Personal by its accounts)."""
        return follow_ups.work_week(WORK_HOURS.get('days'), WORK_HOURS.get('start'), local_tz(),
                                    {a.get('id'): graph.account_side(a) for a in self.config.get('accounts', []) if a.get('id')})

    def follow_up_own(self, db):
        """The owner's addresses and full name, to tell their quoted earlier emails from someone else's."""
        emails = {str(e).lower() for a in self.config.get('accounts', []) for e in a.get('owner_emails', [a.get('email')]) if e}
        try:
            emails |= own_addresses.yours(db, self.config)
        except sqlite3.Error:
            pass
        return {'emails': emails, 'names': [self.config.get('owner_name') or '']}

    def follow_up_threads(self, mine, sendable, own, limit=follow_ups.BATCH * 2):
        """Read the real thread of due follow-ups once per waiting point (Gmail's thread, Outlook's conversation: who
        sent each message and when, nothing else), so the owner's earlier sends from another app count
        (follow_ups.thread_sends). Outside the drafting transaction; a thread that can't be read falls back to the
        quoted history."""
        with self.store.connect() as db:
            follow_ups.ensure(db)
            wanted = []
            # In the order they're drafted (follow_up_step), so the first ones drafted are the ones read first
            for item in sorted((x for x in follow_ups.plan(db, now(), sendable, mine, own, self.follow_up_work()) if x['state'] == 'due'),
                               key=lambda x: (not x['late'], x['next_at'])):
                msgs = follow_ups.messages(db, item['project']['id'], mine)
                theirs = max((i for i, m in enumerate(msgs) if not m['mine']), default=-1)
                _, row = follow_ups.latest_email(db, msgs[theirs + 1:])
                if row is None or db.execute('SELECT 1 FROM follow_up_threads WHERE event_id=?', (row['id'],)).fetchone():
                    continue
                meta = json.loads(row['metadata'] or '{}') if not isinstance(row['metadata'], dict) else row['metadata']
                wanted.append((row['id'], row['source_id'], row['account_id'], meta.get('thread_id') or meta.get('threadId')))
        accounts = {a.get('id'): a for a in self.config.get('accounts') or [] if isinstance(a, dict)}
        primary = own_addresses.mail_primaries(accounts.values())
        for event_id, message_id, account_id, thread_id in wanted[:limit]:
            account, sends = accounts.get(account_id), None
            if account and thread_id and account.get('service', 'gmail') in ('gmail', *MICROSOFT_SERVICES):
                try:
                    sends = follow_ups.thread_sends(self.follow_up_thread(account, thread_id), message_id, primary)
                except (SourceError, OSError, ValueError, KeyError) as error:
                    LOG.info('follow-up thread not read event=%s why=%s', event_id, str(error)[:80])
            with self.store.connect() as db:
                follow_ups.remember_thread(db, event_id, sends, now())

    def follow_up_chat(self, action):
        """A WhatsApp chat's newest messages, read now (read-only)."""
        return next_actions.WhatsAppTransport(self.config).read(action, ['messages', 'list', '--chat', action['chat_id'], '--limit', '20']).get('messages') or []

    def follow_up_pause(self, late=False):
        """None when an automated follow-up may be drafted now (model_budget.follow_up_pause): a usage limit holds it,
        and it waits before any other background work while usage runs high, unless it reached its longest wait."""
        limited = self.background_pause(owner=True)
        if limited:
            return limited
        return model_budget.follow_up_pause(self.paced_usage(), time.time(), late)

    def follow_up_included_room(self, db):
        """Follow-ups that may start drafting today on Included AI: its month's room for drafts (App.included_per_day,
        whether or not drafts ahead are on), less the drafts ahead and follow-ups started in 24 hours (they run on the
        same drafts model). PER_DAY elsewhere. db: the step's open transaction, so its own new ones count."""
        if not models.included(self.config):
            return follow_ups.PER_DAY
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=1)).isoformat()
        return self.included_per_day() - ahead_budget.drafts_since(db, since)

    def bounce_step(self):
        """Every five minutes, before follow-ups: reads newly collected mail for delivery reports (the first time, the
        ones collected before too: bounces.scan), clears addresses that work again, marks a follow-up that bounced and
        queues a fresh look-up of a bounced person (people enrichment, when it's on)."""
        with self.store.connect() as db:
            own = self.follow_up_own(db)['emails']
            scan = bounces.scan_due(db)
            flagged = []
            if scan:
                db.execute('BEGIN IMMEDIATE')
                flagged = bounces.scan(db, own, plan=scan)
                for event_id, address, _ in flagged:
                    bounces.requeue_lookup(db, address)
                    follow_ups.bounced(db, event_id, address, now())
                db.commit()
            # A newly flagged address is eligible to clear in this pass as before.
            stamp = now()
            clearing = bounces.clear_due(db, stamp, own, self.__dict__.setdefault('_bounce_mail', {}))
            replies = action_outcomes.replies_due(db, own)
            cleared, replied = [], 0
            if clearing or replies:
                db.execute('BEGIN IMMEDIATE')
                if clearing:
                    cleared = bounces.clear(db, stamp, own, plan=clearing)
                if replies:
                    replied = action_outcomes.replies(db, own, plan=replies)
        if replied:
            LOG.info('outcomes replies=%s', replied)
        if flagged or cleared:
            LOG.info('bounces flagged=%s cleared=%s', len(flagged), len(cleared))
        return {'flagged': len(flagged), 'cleared': len(cleared)}

    def follow_up_lines(self, suggestion_id):
        """What a follow-up's preparation needs beyond a normal to-do: which follow-up it is, on which channel, what the
        earlier ones said (never the same again), and whether it judges if another one is worth it (past the minimum)."""
        with self.store.connect() as db:
            f = db.execute("SELECT * FROM follow_up_cards WHERE suggestion_id=? AND state='open'", (suggestion_id,)).fetchone()
            if not f:
                return ''
            p = db.execute('SELECT * FROM projects WHERE id=?', (f['project_id'],)).fetchone()
            settings = (follow_ups.effective(db, p)[0] if p else None) or follow_ups.defaults()
            earlier = follow_ups.earlier_texts(db, f['project_id'])
            route = bounces.follow_up_route(db, suggestion_id)
        channel = {'email': 'email', 'linkedin': 'LinkedIn', 'whatsapp': 'WhatsApp', 'slack': 'Slack', 'telegram': 'Telegram', 'signal': 'Signal', 'intercom': 'Intercom'}[f['channel']]
        lines = [f"\n\nAutomated follow-up {f['n']} (at most {f['of_max']}) on the project {p['name'] if p else ''}: the owner wrote last and nobody answered. "
                 f"Draft one short follow-up as a {channel} draft (kind {f['channel']}), in the same conversation as the last messages listed, "
                 'in the owner\'s voice: refer to the last exchange in a few words, add something useful or one easy question, no guilt and no "just '
                 'checking in". Never repeat what an earlier follow-up said. Leave send_now out: the service decides how it goes.',
                 "Only when a newer message in this same conversation shows they answered or someone already followed up, save "
                 "outcome:'already_done' instead. Other projects, threads and follow-ups never count. When the next step is the "
                 "owner's own (something they said they would do first), save no draft, with outcome:'needs_you' and needs:<that step>.",
                 "Otherwise always save the draft, also when rules or a wait seem to say otherwise. Only when it can't be written (no "
                 "address or chat for them, unclear who it goes to), save no draft, with outcome:'needs_you' and needs:<what the owner "
                 "has to give first>."]
        if route:
            lines.append(f"Delivery reports resolved the recipient. Write to {route['to']} in the thread of "
                         f"{route['in_reply_to']} and use that message's subject. Do not ask which address to use.")
        if f['n'] > int(settings.get('min') or 0):
            lines.append(f"The minimum of {settings.get('min')} follow-ups went out. Judge from the thread and the project whether another one is still "
                         "worth it (by what was said, not by keywords). Either way, write the draft: you never end follow-ups yourself. When you would "
                         "stop, also save follow_up:'stop' with follow_up_why:<why, a few plain words, e.g. 9 unanswered emails since August>; the owner "
                         'sees it next to the draft and decides.')
        lines.append("The owner's word beats any judgment: when they ask for one anyway (keep trying, write one), write the draft, without "
                     "follow_up:'stop'. Never answer that nothing was sent or that follow-ups stopped.")
        if earlier:
            lines.append('Earlier follow-ups said (newest first; say something else):\n' + '\n'.join('- ' + ' '.join(t.split())[:300] for t in earlier))
        return '\n'.join(lines)

    def follow_up_change(self, args):
        """Change in the follow-up review: the owner's instruction rewrites the drafts of these follow-up to-dos (all
        checked, or one), each through its chat's path (a Change note, decide 'other', the preparation's next turn),
        at most follow_ups.DRAFTING at once (preparation_step). Nothing is sent; only the text changes (change_problem).
        {'changing': [{'id', 'revision'}], 'skipped': [ids no longer ready]}."""
        text = str(args.get('text') or '').strip()
        if not text:
            raise OwnerError('Say what should change')
        if len(text) > follow_ups.CHANGE_MAX:
            raise OwnerError(f'Keep it under {follow_ups.CHANGE_MAX} characters')
        ids = args.get('ids')
        if not isinstance(ids, list) or not ids or len(ids) > 100 or not all(isinstance(i, str) and re.fullmatch(r'[a-f0-9]{16}', i) for i in ids):
            raise OwnerError('Say which follow-ups')
        changing, skipped = [], []
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            follow_ups.ensure(db)
            for sid in dict.fromkeys(ids):
                row = db.execute("SELECT s.status,s.next_action,p.status job FROM suggestions s JOIN follow_up_cards f ON f.suggestion_id=s.id "
                                 "LEFT JOIN preparations p ON p.suggestion_id=s.id WHERE s.id=? AND f.state='open'", (sid,)).fetchone()
                # Ready, or a rewrite that got stuck (its draft still the one before): Try again
                ready = row and (row['status'] == 'prepared' or row['status'] in todo_states.PREPARING and row['job'] == 'blocked')
                draft = next((x for x in next_actions.actions(row['next_action'] or 'null') if x['kind'] in ('email',) + next_actions.TEXT_KINDS),
                             None) if ready else None
                # One with no draft (its run said what it needs first) is written now, on the owner's word: nothing to keep in place
                blank = row and row['status'] == 'prepared' and not row['next_action']
                if not (draft or blank) or db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('queued','sending','local_preparation')", (sid,)).fetchone():
                    skipped.append(sid)
                    continue
                decision = 'chat-' + uuid.uuid4().hex
                self.store._decide(db, sid, 'other', text, decision, 'dashboard')
                if draft:
                    follow_ups.changing(db, sid, decision, draft['revision'], draft, now())
                changing.append({'id': sid, 'revision': draft['revision'] if draft else None})
        return {'changing': changing, 'skipped': skipped}

    def follow_up_send(self):
        """Send without asking: an open follow-up that's prepared goes through the outbox when its board or project said
        so, Careful is off, it's within the owner's hours and nothing about it is unusual (follow_ups.may_send_alone).
        Anything else stays a to-do that asks."""
        if not in_hours(dt.datetime.fromisoformat(now()).astimezone(local_tz())):
            return []
        sent, work = [], self.follow_up_work()
        with self.store.connect() as db:
            is_careful = follow_ups.careful(db)
            rows = db.execute("SELECT f.*,s.next_action,s.status FROM follow_up_cards f JOIN suggestions s ON s.id=f.suggestion_id "
                              "WHERE f.state='open' AND s.status='prepared' AND f.auto=0").fetchall()
            todo = []
            for f in rows:
                p = db.execute('SELECT * FROM projects WHERE id=?', (f['project_id'],)).fetchone()
                if p and follow_ups.paused(db, p, now()):
                    continue  # paused: it waits for the owner's Send, or the resume
                settings = follow_ups.effective(db, p)[0] if p else None
                if p and follow_ups.off_day(db, p, settings, now(), work):
                    continue  # Only on work days and today is a day off: it waits for the next work day, or the owner's Send
                drafts = [a for a in next_actions.actions(f['next_action']) if a.get('kind') in follow_ups.CHANNELS] if f['next_action'] else []
                draft = drafts[0] if len(drafts) == 1 else None
                attempt = db.execute('SELECT 1 FROM action_jobs WHERE suggestion_id=?', (f['suggestion_id'],)).fetchone()
                repeated = bool(draft) and follow_ups.repeats(draft.get('body'), follow_ups.earlier_texts(db, f['project_id']))
                known = follow_ups.participants(db, f['project_id']) if draft and f['channel'] == 'email' else None
                if follow_ups.may_send_alone(settings, is_careful, draft, f['channel'], attempt, repeated, known):
                    todo.append((f['suggestion_id'], draft['revision']))
        for sid, revision in todo:
            try:
                result = self.store.confirm_action(sid, revision, f'auto-follow-up:{sid}:{revision}', 'auto_follow_up')
            except ValueError as error:
                LOG.info('follow-up kept for the owner why=%s', str(error)[:80])
                continue
            with self.store.connect() as db:
                follow_ups.sent_alone(db, sid)
            sent.append((sid, result.get('status')))
        return sent

    def follow_up_mine(self):
        ids = self.store.owner_user_ids
        primary = own_addresses.mail_primaries(self.config.get('accounts', []))
        return lambda e: own_message(e, ids, primary) or (e['kind'] not in MAIL_KINDS and follow_ups.mine_default(e))

    def follow_up_thread(self, account, thread_id):
        """An email thread read now from its source, never from a cache: Gmail's thread or Outlook's conversation, who sent
        each message and when, nothing else."""
        return Gmail(self.config, account).get('threads/' + str(thread_id), {'format': 'metadata', 'metadataHeaders': ['From']})

    def follow_up_recheck(self, job, action):
        """Right before a follow-up goes out: is the thread still as it was when the draft was written (follow_ups.basis)?
        Any other reply the owner approved: ('changed', news) when someone else wrote in its conversation since its draft
        (follow_ups.reply_since), else None. A follow-up: (why, news): why None (nothing new: it goes), 'bounced' (its To
        bounced since: news is the addresses; hold_bounced), 'changed' (a message
        was added since, by anyone: collected here, or in Gmail's thread or Outlook's conversation read fresh, or in the
        WhatsApp chat) or 'unchecked' (the fresh read failed: it doesn't go). LinkedIn and other channels: the collected
        messages. Outside any transaction."""
        with self.store.connect() as db:
            card, found = follow_ups.basis_of(db, job['suggestion_id'])
            if card is None:
                # Any other reply the owner approved: someone else wrote in its conversation since the draft (collected
                # messages only). Nothing new keeps an earlier hold as its basis, so a later retry isn't held again for it.
                if str(job.get('source') or '').startswith('auto') or action.get('kind') not in TO_PERSON:
                    return None
                news = follow_ups.reply_since(db, job, action, self.follow_up_mine())
                return ('changed', news) if news else None
            # Its To bounced since the draft (bounces.py): held, and moved to a working address when there is one
            bad = bounces.flags(db, action.get('to') or []) if action.get('kind') == 'email' else {}
            if bad:
                return 'bounced', sorted(bad)
            news = follow_ups.collected_since(db, card['project_id'], found, self.follow_up_mine())
            route = bounces.follow_up_route(db, job['suggestion_id']) if action.get('kind') == 'email' else None
        channels = found.get('channels') or {}
        here = channels.get(action.get('kind')) or {'at': found.get('at')}
        try:
            if action.get('kind') == 'email':
                account_id, thread_id = (action.get('account_id'), action['thread_id']) if action.get('thread_id') else (here.get('account_id'), here.get('thread_id'))
                account = next((x for x in self.config.get('accounts') or () if isinstance(x, dict) and x.get('id') == account_id), None)
                if thread_id and (account_id, thread_id) != (here.get('account_id'), here.get('thread_id')):
                    # A different thread needs its own waiting point, not the latest send in the bounced thread.
                    if route and (account_id, thread_id) == (route['account_id'], route['thread_id']) and route['at'] <= (here.get('at') or ''):
                        here = route
                    elif route:
                        here = {}  # a changed route has no checked basis: every message must be accounted for
                if account and thread_id and account.get('service', 'gmail') in ('gmail', *MICROSOFT_SERVICES):
                    news = news + follow_ups.thread_since(self.follow_up_thread(account, thread_id), here,
                                                          own_addresses.mail_primaries(self.config.get('accounts', [])))
            elif action.get('kind') == 'whatsapp':
                news = news + follow_ups.chat_since(self.follow_up_chat(action), here)
        except Exception as error:  # noqa: BLE001 - offline, signed out, an odd answer: fail closed
            LOG.info('follow-up thread not checked job=%s why=%s', job['id'], type(error).__name__)
            return 'unchecked', None
        if news:  # this to-do's own earlier send (sent, then reopened and drafted again) is no new message for it
            with self.store.connect() as db:
                news = follow_ups.without_own_sends(db, job['suggestion_id'], news)
        return ('changed', news) if news else (None, [])

    def follow_up_step(self, limit=follow_ups.BATCH):
        """Every five minutes: close follow-up to-dos that aren't needed any more, send the ones the owner said to send
        without asking, end rounds that got no reply, then draft the next due ones while nothing else waits."""
        mine, sendable = self.follow_up_mine(), self.follow_up_sendable()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            follow_ups.ensure(db)
            if not follow_ups.any_on(db) and not db.execute("SELECT 1 FROM follow_up_cards WHERE state='open'").fetchone():
                return {'drafted': 0}
            follow_ups.settle(db, now(), mine)
            for sid in follow_ups.rewrite_judged(db, now(), mine):  # closed on judgment by an earlier version: drafted after all
                decision_id = 'ahead:' + sid + ':' + uuid.uuid4().hex[:8]
                decision_rows.write(db, decision_id, sid, 'prepare_ahead', '', 'assistant', now(), who=decision_rows.BY_RULE)
                self.store.queue_preparation(db, sid, decision_id)
        self.follow_up_send()
        if not (self.config.get('review_worker') or {}).get('enabled'):
            return {'drafted': 0}
        drafted = 0
        with self.store.connect() as db:
            own = self.follow_up_own(db)
        self.follow_up_threads(mine, sendable, own)
        work = self.follow_up_work()  # Only on work days: nothing due on a day off
        with self.store.connect() as db:  # every project's messages are read without the write lock
            busy = [x['project']['id'] for x in follow_ups.plan(db, now(), sendable, mine, own, work) if x['state'] in ('due', 'end') or x.get('waits')]
        if not busy:
            return {'drafted': 0}
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            # only what has something to do, looked at again as it is now
            items = [item for pid in busy for item in follow_ups.plan(db, now(), sendable, mine, own, work, only=pid)]
            for item in items:
                if item['state'] == 'end':
                    follow_ups.end(db, item, now())
                elif item.get('waits'):  # its follow-up is the waiting to-do's own nudge: that one comes back, no second to-do
                    waiting_cards.follow_up_due(db, item['waits'], now())
            # Only once the round could be counted (its thread read or tried, or the quoted history read): never on a guess
            due = sorted((x for x in items if x['state'] == 'due' and x.get('counted', True)), key=lambda x: (not x['late'], x['next_at']))
            due = follow_ups.spaced(db, due, now())  # just resumed from a pause: what was due comes one by one
            if not due:
                return {'drafted': 0}
            # Normal work first: no follow-up while another preparation waits, and only a few drafted at once
            others = db.execute("SELECT count(*) FROM preparations p WHERE p.status IN ('queued','starting','running') "
                                'AND p.suggestion_id NOT IN (SELECT suggestion_id FROM follow_up_cards)').fetchone()[0]
            drafting = db.execute("SELECT count(*) FROM preparations p JOIN follow_up_cards f ON f.suggestion_id=p.suggestion_id "
                                  "WHERE p.status IN ('queued','starting','running')").fetchone()[0]
            room = min(limit, follow_ups.DRAFTING - drafting, follow_ups.PER_DAY - follow_ups.drafted_today(db, now()),
                       self.follow_up_included_room(db))
            if others or room <= 0 or self.follow_up_pause(late=due[0]['late']):
                return {'drafted': 0, 'waiting': len(due)}
            for item in due[:room]:
                if item['late'] is False and drafted and self.follow_up_pause():
                    break
                if self.follow_up_card(db, item):
                    drafted += 1
        return {'drafted': drafted}

    def follow_up_card(self, db, item):
        """A follow-up to-do for one due project, prepared ahead (the owner's voice, the last exchange). A board's go
        into its grouped to-do: the first of a batch is delivered, the others go under it. None of them notifies
        (deliver_one: no buzz, push or email); they wait in the list and the morning digest."""
        p, board, settings = item['project'], item['board'], item['settings']
        msgs = follow_ups.messages(db, p['id'], self.follow_up_mine())
        theirs = [m for m in msgs if not m['mine']]
        tail = [m for m in msgs if not theirs or m['at'] > theirs[-1]['at']]
        evidence = [m['id'] for m in reversed(tail[-3:])] + ([theirs[-1]['id']] if theirs else [])
        on_channel = [m['id'] for m in msgs if m['channel'] == item['channel']]
        if on_channel and on_channel[-1] not in evidence:
            evidence.append(on_channel[-1])  # switching channel: the conversation there, so the draft can go on it
        newer = newer_activity(db, evidence, self.store.owner_user_ids, {x['email']: x['name'] for x in self.teammate_addresses()},
                               company_domains(self.config), after=msgs[-1]['at'])
        if any(x['id'] not in evidence for x in newer):
            return None  # something newer is still on its way into the project: next pass
        grouped = item['source'] == 'board'
        name = p['name']
        title = i18n.t('Follow up with {}', follow_ups.short_name(name, board['name'] if board else ''))[:90]  # the board names the rest
        # Since the round's first unanswered message (earlier sends from another app count too)
        days = days_since(item.get('round_at') or item['after_at'], now())
        body = i18n.t('No reply for {} days. Follow-up {} of at most {}.', days, item['n'], settings['max'])[:700]
        try:
            saved = self.store.suggest(f"follow-up:{p['id']}:{item['after']}", title, body, evidence, 'now', self.config.get('digest_at', '08:30'),
                                       work=self.is_work(sorted({r[0] for r in db.execute(
                                           'SELECT account_id FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(evidence),))})),
                                       ahead=True, project=name, _db=db, owner_step=False)
        except ValueError as error:
            LOG.info('follow-up skipped project=%s why=%s', p['id'], str(error)[:80])
            return None
        if saved.get('duplicate') or saved.get('preview'):
            return None
        batch = grouped and db.execute("SELECT 1 FROM follow_up_cards WHERE board_id=? AND grouped=1 AND state='open'", (p['board_id'],)).fetchone()
        follow_ups.add_card(db, saved['id'], p, grouped, item, settings['max'], now())
        follow_ups.remember(db, saved['id'], follow_ups.basis(db, p['id']), now())  # what the draft is written against: checked again before it goes
        if batch:
            db.execute("UPDATE deliveries SET status='grouped',updated_at=? WHERE suggestion_id=? AND status='queued'", (now(), saved['id']))
        return saved['id']

    def follow_up_skill_lines(self, suggestion_id, rules='', room=None):
        """The owner's skills that are on and fit this open follow-up (follow_ups.fitting_skills: by the board's or the
        project's name, or named in the draft rules shown for it), with their instructions, ranked above the follow-up
        defaults (follow_ups.skill_note). '' when none fits or it isn't an open follow-up."""
        with self.store.connect() as db:
            f = db.execute("SELECT project_id,board_id FROM follow_up_cards WHERE suggestion_id=? AND state='open'", (suggestion_id,)).fetchone()
            if not f or not db.execute("SELECT 1 FROM sqlite_master WHERE name='skills'").fetchone():
                return ''
            p = db.execute('SELECT name FROM projects WHERE id=?', (f['project_id'],)).fetchone()
            b = db.execute('SELECT name FROM boards WHERE id=?', (f['board_id'],)).fetchone() if f['board_id'] else None
            on = [dict(r) for r in db.execute("SELECT name,slug,description,body FROM skills WHERE status='on' ORDER BY name")]
        fitting = follow_ups.fitting_skills(on, [b['name'] if b else '', p['name'] if p else ''], rules)
        root = Path(getattr(getattr(self, 'skills', None), 'workspace', None) or self.config.get('openclaw_workspace') or WORKSPACE) / 'skills' / skills.FOLDER
        return follow_ups.skill_note([{**k, 'path': str(root / k['slug'] / 'SKILL.md')} for k in fitting], room)

    def prep_skill_lines(self, suggestion_id, rules='', room=None):
        """The owner's skills for any preparation: an open follow-up's as before (follow_up_skill_lines); for any
        other to-do the skills that fit by its board, project or title or that its draft rules name, in full, and the
        other skills that are on as a short index to judge by meaning (follow_ups.prep_skill_note). '' for none."""
        lines = self.follow_up_skill_lines(suggestion_id, rules, room)
        with self.store.connect() as db:
            if lines or db.execute("SELECT 1 FROM follow_up_cards WHERE suggestion_id=? AND state='open'", (suggestion_id,)).fetchone():
                return lines
        found = self.prep_skills(suggestion_id, rules)
        if not found:
            return ''
        fitting, others = found
        text = follow_ups.prep_skill_note(fitting, others, room)
        if text and memory_use.collecting():  # which skills it holds, for the use log (machine/learning/memory_use.py)
            for k in fitting:  # in full, or as a line that says to read it first
                memory_use.note('skill', k['slug'], str(k.get('body') or '').strip() if '\n<<<\n' in text else k['path'], 'match', source='owner')
            for k in others:  # the others that are on, as a short index
                if f"\n- {k['name']}: " in text:
                    memory_use.note('skill', k['slug'], ' '.join(str(k.get('description') or '').split())[:160], 'always', source='owner')
        return text

    def prep_skills(self, suggestion_id, rules=''):
        """(the owner's skills that fit this to-do, the others that are on), each with the path of its SKILL.md; None without skills."""
        with self.store.connect() as db:
            if not db.execute("SELECT 1 FROM sqlite_master WHERE name='skills'").fetchone():
                return None
            row = db.execute('SELECT title,project,event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row:
                return None
            names = [row['project'] or '']
            ids = [i for i in json.loads(row['event_ids'] or '[]') if isinstance(i, int)][:200]
            if ids and db.execute("SELECT 1 FROM sqlite_master WHERE name='event_projects'").fetchone():
                for p in db.execute(PREP_PROJECTS_SQL, (json.dumps(ids),)):  # fixed SQL; the ids go in as one bound JSON list
                    names += [p['name'] or '', p['board'] or '']
            on = [dict(r) for r in db.execute("SELECT name,slug,description,body FROM skills WHERE status='on' ORDER BY name")]
        root = Path(getattr(getattr(self, 'skills', None), 'workspace', None) or self.config.get('openclaw_workspace') or WORKSPACE) / 'skills' / skills.FOLDER
        on = [{**k, 'path': str(root / k['slug'] / 'SKILL.md')} for k in on]
        fitting = follow_ups.fitting_skills(on, names, rules, row['title'])
        picked = {k['slug'] for k in fitting}
        return fitting, [k for k in on if k['slug'] not in picked]

    def follow_up_change_note(self, job):
        """What a rewrite from the follow-up review's Change adds to its turn (follow_ups.change_note), else '': the
        rewrite rules and the skills that are on now, read from the database at the start of the turn, so a skill the
        owner added after the draft (or after the session began) is there with its file to read."""
        try:
            with self.store.connect() as db:
                if not follow_ups.change_of(db, job['suggestion_id'], job['job_id']):
                    return ''
                on = [dict(r) for r in db.execute("SELECT name,slug,description FROM skills WHERE status='on' ORDER BY name")] \
                    if db.execute("SELECT 1 FROM sqlite_master WHERE name='skills'").fetchone() else []
        except sqlite3.Error:
            return ''
        root = Path(getattr(getattr(self, 'skills', None), 'workspace', None) or self.config.get('openclaw_workspace') or WORKSPACE) / 'skills' / skills.FOLDER
        return '\n\n' + follow_ups.change_note([{**k, 'path': str(root / k['slug'] / 'SKILL.md')} for k in on])

    def promise_action(self, name, args, owner_dashboard=False):
        args, company_note = todo_areas.company_meant(args, self.config.get('accounts') or [])
        saved = self.store.promise(args, self.config.get('digest_at', '08:30'))
        return {**saved, 'company': company_note} if company_note and isinstance(saved, dict) else saved

    def follow_up_change_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner changes follow-ups, on the dashboard')
        return self.follow_up_change(args)

    def follow_up_bring_back_action(self, name, args, owner_dashboard=False):
        # A follow-up skipped in the review, back to review (the project's follow-ups, or its to-do in Done)
        if not owner_dashboard:
            raise OwnerError('Only the owner brings a follow-up back, on the dashboard')
        sid = str(args.get('id') or '')
        if not re.fullmatch(r'[a-f0-9]{16}', sid):
            raise OwnerError('Say which follow-up')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            follow_ups.ensure(db)
            return follow_ups.bring_back(db, sid, 'fu-back-' + uuid.uuid4().hex, now())

    def follow_up_end_action(self, name, args, owner_dashboard=False):
        # Stop follow-ups here, in the review: this round ends like one with no reply, nothing sent (follow_ups.stop_here)
        if not owner_dashboard:
            raise OwnerError('Only the owner stops follow-ups, on the dashboard')
        sid = str(args.get('id') or '')
        if not re.fullmatch(r'[a-f0-9]{16}', sid):
            raise OwnerError('Say which follow-up')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            follow_ups.ensure(db)
            return follow_ups.stop_here(db, sid, 'fu-end-' + uuid.uuid4().hex, now())

    def follow_up_stop_action(self, name, args, owner_dashboard=False):
        # Stop sending on a batch's progress: the ones not gone yet go back to the review as drafts (follow_ups.stop)
        if not owner_dashboard:
            raise OwnerError('Only the owner stops follow-ups, on the dashboard')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            follow_ups.ensure(db)
            return follow_ups.stop(db, args.get('batch'), now())

    def follow_up_pause_action(self, name, args, owner_dashboard=False):
        # Pause or Resume a board's or a project's follow-ups (follow_ups.pause): nothing drafted, sent or ended while
        # paused, open ones stay open. The owner's own decision, on the dashboard (the CLI refuses OWNER_ACTIONS).
        if not owner_dashboard:
            raise OwnerError('Only the owner pauses follow-ups, on the dashboard')
        scope, ref = args.get('scope'), args.get('id')
        if scope == 'project' and str(ref or '').startswith('project:'):
            ref = str(ref).split(':', 1)[1]
        if not str(ref or '').isdigit():
            raise OwnerError('Say which board or project')
        if not isinstance(args.get('paused'), bool):
            raise OwnerError('Say pause or resume')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            follow_ups.ensure(db)
            if args['paused']:
                follow_ups.pause(db, scope, ref, args.get('until'), now())
            else:
                follow_ups.resume(db, scope, ref, now())
            return follow_ups.panel(db, scope, ref, self.follow_up_sendable(), now(), self.follow_up_work()['sides'])

    def follow_up_settings_action(self, name, args, owner_dashboard=False):
        # Automated follow-ups on a board or one project (follow_ups.py): the owner's own setting, on the dashboard
        if not owner_dashboard:
            raise OwnerError('Only the owner sets follow-ups, on the dashboard')
        scope, ref = args.get('scope'), args.get('id')
        if scope == 'project' and str(ref or '').startswith('project:'):
            ref = str(ref).split(':', 1)[1]
        if not str(ref or '').isdigit():
            raise OwnerError('Say which board or project')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            follow_ups.ensure(db)
            if name == 'follow_up_save':
                follow_ups.save(db, scope, ref, args.get('settings'), now())
                follow_ups.settle(db, now(), self.follow_up_mine())  # turned off, a stage off: open ones close now
            return follow_ups.panel(db, scope, ref, self.follow_up_sendable(), now(), self.follow_up_work()['sides'])
