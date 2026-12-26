"""Task apps, the owner's side: tasks that matter now become to-dos. Microsoft To Do and Google Tasks import all open
tasks once (task_sync.IMPORTS).

An open task of theirs that surfaces (task_sync.surfaces: due today or lately overdue, or newly added) becomes a to-do
of theirs, as if they had typed it (Store.owner_card). A task app holds Work and Personal alike, so New to-do rules
pick each one's area by what it says; one the owner put in The Machine's own Work or Personal list stays on that side
(its event's side). Its title is theirs and stays (title_kept), its due date is the to-do's, the task is
evidence, and the next review fills it in like any to-do they add. Only the title is
their words here: a task's description can hold text pasted from others, so it stays sealed in the task's event, where
the review reads it as evidence. A task becomes one to-do, ever (task_sync.link; its tie stays also once ended), and
one The Machine made there is never brought in. From then on Store.follow_tasks keeps the to-do in step with the task.

At most task_sync.ADOPT_MAX per pass, oldest first: a first sync with many due tasks fills in over a few passes.
A mixin of assistant.App (APP_MIXINS)."""
import datetime as dt
import hmac
import json
import sqlite3

from machine import i18n
from machine import todo_states
from machine.cards import ask_question, snooze_choices, snooze_due, todo_state
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.app.new_cards import owner_card_area
from machine.store import decision_rows, proposals
from machine.store.core import checkpoint
import next_actions
from machine import talk_live
from machine.todos import task_sync
from machine.timeutil import WORK_HOURS, local_tz, now
from machine import todo_areas

TASK_SURFACE = 'tasks_extension'
TASK_SEEN = 'draft_on_tasks'

TASK_LABELS = {
    'done': 'Done', 'dismissed': 'Not needed', 'looks done': 'Looks done', 'snoozed': 'Snoozed',
    'waiting on others': 'Waiting on them', 'needs you': 'Needs you', 'prepared': 'Prepared', 'preparing': 'Working on it',
}
INLINE_SENDS = tuple(k for k in next_actions.SEND_KINDS if k not in ('email_demo',))


def task_label(row, steps):
    state = todo_state(row)
    if state == 'prepared' and any(a['kind'] in next_actions.SEND_KINDS for a in steps):
        return i18n.t('Draft ready')
    if state == 'needs you' and ask_question(row, steps):
        return i18n.t('Needs your answer')
    return i18n.t(TASK_LABELS[state])


def inline_step(row, steps):
    """Only steps this small surface can show in full. The dashboard handles recipient choices, files and rich reviews."""
    if row['status'] != todo_states.PREPARED or ask_question(row, steps) or row.get('handled_hint'):
        return None
    choices = [a for a in steps if a['kind'] != 'open']
    if len(choices) != 1:
        return None
    a = choices[0]
    if a['kind'] == 'drive' and a.get('attachments'):
        return None  # its files are opened in the dashboard's review
    if a['kind'] == 'prepare' or a['kind'] in ('calendar', 'linear', 'drive'):
        return a
    if a['kind'] not in INLINE_SENDS or any(a.get(k) for k in ('attachments', 'quote', 'delegate', 'still_owed')):
        return None
    if a['kind'] == 'email':
        if (a.get('to') and not a.get('to_options') and len(a.get('from_options') or ()) <= 1
                and not a.get('intercom_fallback') and not a.get('reply_elsewhere')):
            return a
    elif a.get('body') and (a.get('to_name') or a.get('to_screen_name')):
        return a  # next_actions.preview names the channel/thread, addressee and body as sent
    return None


def task_strings():
    return {
        'hand': i18n.t('Hand to The Machine'), 'handing': i18n.t('Handing over…'), 'loading': i18n.t('Loading…'),
        'edit': i18n.t('Edit'), 'send': i18n.t('Send'), 'do': i18n.t('Do it'), 'snooze': i18n.t('Snooze'),
        'dismiss': i18n.t('Not needed'), 'undo': i18n.t('Undo'), 'close': i18n.t('Close'),
        'date': i18n.t('Choose date'), 'save': i18n.t('Save time'), 'to': i18n.t('To'), 'from': i18n.t('From'),
        'cc': i18n.t('Cc'), 'bcc': i18n.t('Bcc'), 'subject': i18n.t('Subject'),
        'sending': i18n.t('Sending…'), 'sent': i18n.t('Sent'), 'retry': i18n.t('Try again'),
        'failed': i18n.t('Not sent · Retry'), 'checking': i18n.t('Checking it went out…'),
        'signature': i18n.t('+ your signature'),
        'busy': i18n.t('Working on it'), 'error': i18n.t('Your Machine couldn’t be reached. Try again in a moment.'),
    }


# The same row state the dashboard uses, including a preparation that stopped to ask a question.
TASK_ROW = ('SELECT s.*,p.status AS preparation_status,p.reason AS preparation_reason,p.questions AS preparation_questions '
            'FROM suggestions s LEFT JOIN preparations p ON p.suggestion_id=s.id ')


def task_job_label(job, draft):
    status = job['status'] if job else ''
    if status in ('queued', 'sending'):
        return i18n.t('Sending…') if draft else i18n.t('Working on it')
    if status == 'local_preparation':
        return i18n.t('Working on it')
    if status in ('sent', 'done'):
        return i18n.t('Sent') if draft else i18n.t('Done')
    if status == 'uncertain':
        return i18n.t('Checking it went out…')
    if status in ('blocked', 'failed', 'cancelled'):
        return i18n.t('Not sent · Retry') if draft else i18n.t('Try again')
    return ''


class TaskSyncApp:
    ACTIONS = {}
    task_strings = staticmethod(task_strings)

    def task_sync_step(self):
        """Bring in the owner's tasks that surface, then follow every tied task (Store.follow_tasks). Returns how many
        to-dos it made."""
        made = 0
        accounts = [a for a in self.config.get('accounts', []) if a.get('service') in task_sync.SERVICES]
        if accounts:
            made = self.adopt_tasks(accounts)
        for service in sorted({a['service'] for a in accounts}):
            self.store.follow_tasks(service, accounts={a['id'] for a in accounts if a['service'] == service})
        return made

    def adopt_tasks(self, accounts):
        today = dt.datetime.fromisoformat(now()).astimezone(local_tz()).date()
        ids = [a['id'] for a in accounts]
        service_of = {a['id']: a['service'] for a in accounts}
        all_accounts = self.config.get('accounts') or accounts
        with self.store.connect() as db:
            migrating = {a['id'] for a in accounts if a['service'] in task_sync.IMPORTS and (checkpoint(db, a['id']) or {}).get('migrate_until')}
            rows = db.execute("SELECT e.id,e.account_id,e.source_id,e.kind,e.title,e.metadata FROM events e WHERE e.deleted=0 AND e.account_id IN (SELECT value FROM json_each(?)) "
                              "AND e.kind IN (" + ','.join('?' * len(task_sync.SERVICES)) + ") AND e.source_id LIKE ? "
                              "AND NOT EXISTS (SELECT 1 FROM task_links l WHERE l.account_id=e.account_id AND l.external_id=substr(e.source_id,?) AND e.kind=l.service||'.task') "
                              'ORDER BY e.id', (json.dumps(list(ids)), *map(task_sync.kind_of, task_sync.SERVICES), task_sync.SOURCE + '%', len(task_sync.SOURCE) + 1)).fetchall()
        made = 0
        adopted = 0
        for row in rows:
            if adopted >= task_sync.ADOPT_MAX:
                break
            meta = json.loads(row['metadata'] or '{}')
            account_id = row['account_id']
            # Microsoft To Do's and Google Tasks' import (migrate_until): every open task, not only those that surface
            if not ' '.join(str(row['title'] or '').split()) or not meta.get('from_me') or meta.get('machine') or meta.get('done') or meta.get('legacy_unverified') or (
                    account_id not in migrating and not task_sync.surfaces(meta, today)):
                continue
            try:
                made += self.adopt_task(row, service_of[account_id], all_accounts) == 'made'
                adopted += 1
            except (OwnerError, ValueError, sqlite3.Error) as error:
                LOG.info('task not brought in event=%s error=%s', row['id'], type(error).__name__)
        if made:
            LOG.info('tasks brought in count=%s', made)
        return made

    def adopt_task(self, row, service, all_accounts):
        """One open task of the owner's (its event row) as their to-do, tied to it: 'made', or 'attached' when it joined
        the to-do of the flagged mail it came from. Raises OwnerError when the task already has a to-do."""
        meta = json.loads(row['metadata'] or '{}')
        title = ' '.join(str(row['title'] or '').split())
        account_id, external = row['account_id'], row['source_id'][len(task_sync.SOURCE):]
        day, at = task_sync.due_moment(meta)
        version = task_sync.version_of(row['title'], meta)

        def tie(db, sid):
            if not task_sync.link(db, service, account_id, external, sid, 'owner', list_id=meta.get('project_id') or None, remote_version=version):
                raise OwnerError('That task already has a to-do')  # another pass took it first: this one is undone

        apps = {a['id'] for a in all_accounts if a.get('service') in task_sync.SERVICES}
        attach = [row['id']]
        # A task app holds Work and Personal alike: New to-do's area rules place each task by what it says, among the
        # owner's other connections. One in The Machine's own Work or Personal list (side) stays on that side.
        side = meta.get('side')  # 'work', 'personal', or None: in none of The Machine's own lists
        fits = lambda a: not side or (todo_areas.area_of_account(a) == todo_areas.PERSONAL) == (side == 'personal')
        # the one pool it may go to: the owner's other connections in an area, on its list's side (several companies
        # for a Work one: placement picks among them only)
        pool = [a for a in all_accounts if a['id'] not in apps and todo_areas.area_of_account(a) and fits(a)]
        mail = (meta.get('mail_thread') or {}).get('account')  # a Google Tasks task made from a Gmail message
        area = None
        if mail and any(a['id'] == mail for a in pool):
            if self.store.attach_flagged_task(row, tie, side=side):
                return 'attached'
            account, area_open = mail, []
            with self.store.connect() as db:
                original = db.execute("SELECT id FROM events WHERE account_id=? AND source_id=? AND kind='gmail.message' AND deleted=0",
                                      (mail, meta['mail_thread']['message'])).fetchone()
            if original:
                attach.insert(0, original['id'])
        elif pool:
            with self.store.connect() as db:
                account, area_open = owner_card_area(db, pool, text=title)
        else:
            # Nothing on its side (or no connection but task apps): pinned to its list's side on the task app's own
            # account, never moved to the other side; the review places one in no list
            account, area_open, area = account_id, [], {'personal': todo_areas.PERSONAL, 'work': todo_areas.WORK}.get(side)
        area = area or (None if area_open else next((todo_areas.area_of_account(a) for a in pool if a['id'] == account), None))
        # placed, as a move is: the task app's own account (its evidence) never pulls it to that account's setting; one
        # still to be placed keeps only the account it was made on, so the review places it by what it links to
        ids = ([i for i in todo_areas.placed(area, all_accounts) if i not in apps] if area else []) or [account]
        self.store.owner_card(title, account, work=side == 'work' or bool(area) and area != todo_areas.PERSONAL, due=day, due_at=at, attach=attach,
                              area_open=area_open, title_kept=True, then=tie, placed=(ids, area))
        return 'made'

    def task_page(self, service, ids, hand=False):
        """The Tasks browser extension on a task app's page (machine/web/handler.py task_companion): {id: {'card': to-do
        id} | {'hand': True}} for the ids it shows (task_sync.on_page). hand: the owner's Hand to The Machine on one task:
        it becomes their to-do as a task that surfaces does (adopt_task), whether it is due or not, and the next review
        prepares it like any to-do they add. Nothing is sent or done by itself."""
        all_accounts = self.config.get('accounts') or []
        accounts = [a['id'] for a in all_accounts if a.get('service') == service]
        with self.store.connect() as db:
            found = task_sync.on_page(db, service, accounts, ids[:1] if hand else ids)
        if not hand:
            return {i: {'card': f['card']} if 'card' in f else {'hand': True} for i, f in found.items()}
        page_id, got = next(iter(found.items()), (None, None))
        if not got:
            raise OwnerError('Your Machine doesn’t have this task yet. Try again in a few minutes.')
        if 'hand' in got:
            try:
                self.adopt_task(got['hand'], service, all_accounts)
                LOG.info('task handed over service=%s', service)
            except OwnerError:
                pass  # a sync pass took it in at the same moment: its to-do is the one
            with self.store.connect() as db:
                got = task_sync.on_page(db, service, accounts, [page_id]).get(page_id) or {}
        if 'card' not in got:
            raise OwnerError('Your Machine couldn’t take this task. Try again in a few minutes.')
        return {page_id: {'card': got['card']}}

    def task_badges(self, tasks):
        """Bulk lookups return only the pill label, never a title or draft."""
        with self.store.connect() as db:
            rows = db.execute(TASK_ROW + 'WHERE s.id IN (SELECT value FROM json_each(?))',
                              (json.dumps([t['card'] for t in tasks.values() if 'card' in t]),))
            labels = {r['id']: task_label(dict(r), next_actions.visible_actions(r['next_action'])) for r in rows}
        return {key: {**item, 'label': labels[item['card']]} if 'card' in item else item
                for key, item in tasks.items() if 'card' not in item or item['card'] in labels}

    def task_popover(self, service, provider_id, request):
        """Read and act on only the to-do tied to this provider task on the paired Machine."""
        op = request['op']
        sid = self.task_page(service, [provider_id]).get(provider_id, {}).get('card')
        if not sid or sid != request.get('card'):
            raise OwnerError('This result changed or is no longer ready. Use its current buttons.')
        with self.store.connect() as db:
            found = db.execute(TASK_ROW + 'WHERE s.id=?', (sid,)).fetchone()
            if not found:
                raise OwnerError('Unknown suggestion')
            row = dict(found)
            steps = next_actions.visible_actions(row['next_action'])
            step = inline_step(row, steps)
            draft = next((a for a in steps if a['kind'] in next_actions.SEND_KINDS), None)
            current = step or draft
            job = db.execute('SELECT * FROM action_jobs WHERE suggestion_id=? AND revision=?',
                             (sid, current['revision'])).fetchone() if current else None
            if not job and (row['status'] in todo_states.CLOSED or todo_state(row) == 'waiting on others'):
                job = db.execute("SELECT * FROM action_jobs WHERE suggestion_id=? AND status='sent' ORDER BY updated_at DESC LIMIT 1",
                                 (sid,)).fetchone()
                if job:
                    draft = json.loads(job['payload'])
            rev = proposals.newest(db, [sid]).get(sid)
            digest = talk_live.digest(step) if step else ''
            checked = bool(step and talk_live.seen(db, sid, step['revision'], digest, TASK_SEEN))

        if op in ('shown', 'confirm'):
            if not step or request.get('revision') != step['revision'] or not hmac.compare_digest(
                    str(request.get('shown') or '').encode(), digest.encode()):
                raise OwnerError('This result changed or is no longer ready. Use its current buttons.')
            if op == 'shown':
                self.record_draft_seen(sid, step, TASK_SEEN)
                return {'ok': True, 'revision': step['revision']}
            if not checked:
                raise OwnerError('Review the draft before sending it.')
            args = {'suggestion_id': sid, 'rev': rev, 'revision': step['revision'], 'approval_id': request['nonce']}
            with decision_rows.tapped(args, surface=TASK_SURFACE):
                self.action('confirm_action', args, owner_dashboard=True)
            return {'ok': True}

        if op == 'decide':
            choice = request['choice']
            args = {'suggestion_id': sid, 'rev': rev, 'choice': choice, 'decision_id': request['nonce']}
            if choice == 'accept' and (row['status'] != todo_states.PENDING or row.get('owner_step') or request.get('rev') != rev):
                raise OwnerError('This result changed or is no longer ready. Use its current buttons.')
            if choice == 'snooze':
                args['snoozed_until' if 'T' in request['option'] else 'snooze_option'] = request['option']
            with decision_rows.tapped(args, surface=TASK_SURFACE):
                return self.action('decide', args, owner_dashboard=True)

        label = task_label(row, steps)
        question = ask_question(row, steps)
        closed = row['status'] in todo_states.CLOSED
        body = question or row['body']
        out = {'card': sid, 'rev': rev, 'title': row['title'], 'body': body, 'label': label,
               'dismiss': not closed, 'undo': (row['undo_until'] or '') > now() and row['status'] == todo_states.REJECTED,
               'run': row['status'] == todo_states.PENDING and not row.get('owner_step'),
               'notice': task_job_label(job, draft)}
        if not closed:
            work = self.is_work(row['account_ids'])
            due = snooze_due(row['due'], row['due_at'], work) if row['due'] else None
            out['snooze'] = snooze_choices(work) + ([due] if due else [])
            out['morning'] = WORK_HOURS['morning']
        if draft and not question and draft['kind'] == 'email':
            out['draft'] = {k: ', '.join(draft[k]) if isinstance(draft.get(k), list) else str(draft.get(k) or '')
                            for k in ('from', 'to', 'cc', 'bcc', 'subject', 'body')}
            if not out['draft']['to']:
                out['draft']['to'] = draft.get('to_name') or ', '.join(draft.get('to_options') or [])
            out['draft']['signature'] = bool(draft.get('signature'))
        elif draft and not question:
            out['body'] = next_actions.preview(draft)
        if step:
            if not draft:
                out['body'] = next_actions.preview(step)
            status = job['status'] if job else ''
            if not status or status in ('blocked', 'failed', 'cancelled'):
                out.update(revision=step['revision'], shown=digest, primary='send' if draft else 'do', retry=bool(status))
        out['processing'] = todo_state(row) == 'preparing' or bool(
            job and job['status'] in ('queued', 'sending', 'local_preparation', 'uncertain'))
        return out
