"""Task apps, the owner's side: their tasks in Todoist (task_sync.py) that matter now become their to-dos.

An open task of theirs that surfaces (task_sync.surfaces: due today or lately overdue, or newly added) becomes a to-do
of theirs, as if they had typed it (Store.owner_card), in the area of the connection it came in on (Work or Personal,
as they set it): its title is theirs and stays (title_kept), its due date is the to-do's, the task is its first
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
import task_sync
from timeutil import local_tz, now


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
        with self.store.connect() as db:
            rows = db.execute(f"SELECT e.id,e.account_id,e.source_id,e.title,e.metadata FROM events e WHERE e.deleted=0 AND e.account_id IN ({','.join('?' * len(ids))}) "
                              "AND e.kind IN (" + ','.join('?' * len(task_sync.SERVICES)) + ") AND e.source_id LIKE ? "
                              "AND NOT EXISTS (SELECT 1 FROM task_links l WHERE l.account_id=e.account_id AND l.external_id=substr(e.source_id,?)) "
                              'ORDER BY e.id', (*ids, *map(task_sync.kind_of, task_sync.SERVICES), task_sync.SOURCE + '%', len(task_sync.SOURCE) + 1)).fetchall()
        made = 0
        for row in rows:
            if made >= task_sync.ADOPT_MAX:
                break
            meta = json.loads(row['metadata'] or '{}')
            title = ' '.join(str(row['title'] or '').split())
            if not title or not meta.get('from_me') or meta.get('machine') or not task_sync.surfaces(meta, today):
                continue
            service, external = service_of[row['account_id']], row['source_id'][len(task_sync.SOURCE):]
            day, at = task_sync.due_moment(meta)
            # in the task app connection's own area (Work or Personal, as the owner set it); a move is theirs to make
            account = row['account_id']
            work = any(a['id'] == account and str(a.get('boundary') or '').startswith('work:') for a in accounts)
            version = task_sync.version_of(row['title'], meta)

            def tie(db, sid, service=service, account_id=row['account_id'], external=external, version=version, meta=meta):
                if not task_sync.link(db, service, account_id, external, sid, 'owner', list_id=meta.get('project_id') or None, remote_version=version):
                    raise OwnerError('That task already has a to-do')  # another pass took it first: this one is undone

            try:
                self.store.owner_card(title, account, work=work, due=day, due_at=at, attach=[row['id']], title_kept=True, then=tie)
                made += 1
            except (OwnerError, ValueError, sqlite3.Error) as error:
                LOG.info('task not brought in event=%s error=%s', row['id'], type(error).__name__)
        if made:
            LOG.info('tasks brought in count=%s', made)
        return made
