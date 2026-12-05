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
import json
import sqlite3

from machine.config import LOG
from machine.owner_error import OwnerError
from machine.app.new_cards import owner_card_area
from machine.store.core import checkpoint
import task_sync
from timeutil import local_tz, now
import todo_areas


class TaskSyncApp:
    ACTIONS = {}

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
            rows = db.execute(f"SELECT e.id,e.account_id,e.source_id,e.kind,e.title,e.metadata FROM events e WHERE e.deleted=0 AND e.account_id IN ({','.join('?' * len(ids))}) "
                              "AND e.kind IN (" + ','.join('?' * len(task_sync.SERVICES)) + ") AND e.source_id LIKE ? "
                              "AND NOT EXISTS (SELECT 1 FROM task_links l WHERE l.account_id=e.account_id AND l.external_id=substr(e.source_id,?) AND e.kind=l.service||'.task') "
                              'ORDER BY e.id', (*ids, *map(task_sync.kind_of, task_sync.SERVICES), task_sync.SOURCE + '%', len(task_sync.SOURCE) + 1)).fetchall()
        made = 0
        adopted = 0
        for row in rows:
            if adopted >= task_sync.ADOPT_MAX:
                break
            meta = json.loads(row['metadata'] or '{}')
            account_id = row['account_id']
            # Microsoft To Do's and Google Tasks' import (migrate_until): every open task, not only those that surface
            if not ' '.join(str(row['title'] or '').split()) or not meta.get('from_me') or meta.get('machine') or meta.get('done') or (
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
            # Nothing on its side (or no connection but task apps): Personal when its list says so; else it stays on the
            # task app's own account, never moved to the other side, and the review places one in no list
            account, area_open, area = account_id, [], todo_areas.PERSONAL if side == 'personal' else None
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
