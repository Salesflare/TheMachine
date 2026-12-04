"""Task apps, the owner's side: tasks that matter now become to-dos. Microsoft To Do imports all open tasks once.

An open task of theirs that surfaces (task_sync.surfaces: due today or lately overdue, or newly added) becomes a to-do
of theirs, as if they had typed it (Store.owner_card). For Microsoft To Do, New to-do rules pick its area, with the
connection's area as a fallback. Its title is theirs and stays (title_kept), its due date is the to-do's, the task is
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
from machine.store.core import checkpoint, count_ms_todo_import, finish_ms_todo_import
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
            self.store.follow_tasks(service)
        return made

    def adopt_tasks(self, accounts):
        today = dt.datetime.fromisoformat(now()).astimezone(local_tz()).date()
        ids = [a['id'] for a in accounts]
        service_of = {a['id']: a['service'] for a in accounts}
        all_accounts = self.config.get('accounts') or accounts
        with self.store.connect() as db:
            migrating = {a['id'] for a in accounts if a['service'] == 'ms_todo' and (checkpoint(db, a['id']) or {}).get('migrate_until')}
            rows = db.execute(f"SELECT e.id,e.account_id,e.source_id,e.kind,e.title,e.metadata FROM events e WHERE e.deleted=0 AND e.account_id IN ({','.join('?' * len(ids))}) "
                              "AND e.kind IN (" + ','.join('?' * len(task_sync.SERVICES)) + ") AND e.source_id LIKE ? "
                              "AND NOT EXISTS (SELECT 1 FROM task_links l WHERE l.account_id=e.account_id AND l.external_id=substr(e.source_id,?) AND e.kind=l.service||'.task') "
                              'ORDER BY e.id', (*ids, *map(task_sync.kind_of, task_sync.SERVICES), task_sync.SOURCE + '%', len(task_sync.SOURCE) + 1)).fetchall()
        made = 0
        adopted = 0
        pending = set()
        for row in rows:
            meta = json.loads(row['metadata'] or '{}')
            title = ' '.join(str(row['title'] or '').split())
            account_id = row['account_id']
            migration = account_id in migrating
            if not title or not meta.get('from_me') or meta.get('machine') or meta.get('done') or (
                    not migration and not task_sync.surfaces(meta, today)):
                continue
            if adopted >= task_sync.ADOPT_MAX:
                if migration:
                    pending.add(account_id)
                continue
            service, external = service_of[account_id], row['source_id'][len(task_sync.SOURCE):]
            day, at = task_sync.due_moment(meta)
            version = task_sync.version_of(row['title'], meta)

            def tie(db, sid):
                if not task_sync.link(db, service, account_id, external, sid, 'owner', list_id=meta.get('project_id') or None, remote_version=version):
                    raise OwnerError('That task already has a to-do')  # another pass took it first: this one is undone

            def tie_new(db, sid):
                tie(db, sid)
                if migration:
                    count_ms_todo_import(db, account_id)

            try:
                account, area_open, attach = account_id, [], [row['id']]
                if service == 'ms_todo':
                    mail = (meta.get('mail_thread') or {}).get('account')
                    if mail and any(a['id'] == mail for a in all_accounts):
                        if self.store.attach_flagged_task(row, tie):
                            adopted += 1
                            continue
                        account = mail
                        with self.store.connect() as db:
                            original = db.execute("SELECT id FROM events WHERE account_id=? AND source_id=? AND kind='gmail.message' AND deleted=0",
                                                  (mail, meta['mail_thread']['message'])).fetchone()
                        if original:
                            attach.insert(0, original['id'])
                    else:
                        # A list name says nothing about where a task belongs. Use the same area rules as New to-do.
                        with self.store.connect() as db:
                            picked, area_open = owner_card_area(db, all_accounts, text=title)
                        account = account_id if area_open else picked
                work = any(a['id'] == account and (todo_areas.area_of_account(a) or '').startswith('work') for a in all_accounts)
                self.store.owner_card(title, account, work=work, due=day, due_at=at, attach=attach, area_open=area_open,
                                      title_kept=True, then=tie_new)
                made += 1
                adopted += 1
            except (OwnerError, ValueError, sqlite3.Error) as error:
                pending.add(account_id)
                LOG.info('task not brought in event=%s error=%s', row['id'], type(error).__name__)
        for account_id in sorted(migrating - pending):
            with self.store.connect() as db:
                # Only a fully read first round can finish. Do not finish over a page committed after this pass's read.
                finish_ms_todo_import(db, account_id, now())
        if made:
            LOG.info('tasks brought in count=%s', made)
        return made
