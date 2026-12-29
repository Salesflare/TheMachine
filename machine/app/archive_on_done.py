"""Archive when marking done, the app's side: the answer to the question, the setting, and the worker that moves the mail
(docs/help/inbox.md). A mixin of assistant.App. The rules and the rows: machine/store/archive_on_done.py; the mailboxes:
machine/sending/mail_archive.py."""
import json
import time

import next_actions
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.sending import mail_archive
from machine.sources.gmail import gog_read
from machine.sources.reading import credential
from machine.store import archive_on_done as kept
import timeutil

LOOK_EVERY = 3600  # seconds between looks at what the mail accounts' sign-ins allow


class ArchiveOnDoneApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'archive_answer': 'archive_action', 'archive_setting': 'archive_action', 'archive_told': 'archive_action'}

    def archive_action(self, name, args, owner_dashboard=False):
        """archive_answer: yes, no or ignored, for one Mark done by its decision_id. archive_setting: Ask, Always or Never.
        archive_told: the dashboard is about to say that one stayed in the inbox."""
        if not owner_dashboard:
            raise OwnerError('Only the owner decides this, on the dashboard')
        if not kept.on(self.config):
            raise OwnerError('This isn’t available on this Machine.')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if name == 'archive_setting':
                kept.choose(db, args.get('when'))
                return {'archive_on_done': args['when']}
            if name == 'archive_told':
                return {'say': kept.told(db, str(args.get('id') or ''))}
            said = args.get('said')
            if said not in ('yes', 'no', 'ignored'):
                raise ValueError('Unknown answer')
            return kept.answer(self.store, db, str(args.get('decision_id') or ''), said, timeutil.now())

    def archive_when(self):
        """What Settings shows: ask, always or never; None where no connected mailbox can be archived in."""
        if not kept.on(self.config):
            return None
        with self.store.connect() as db:
            prefs = kept.prefs(db)
        ids = {a['id'] for a in self.config['accounts']}
        return kept.when(prefs) if ids & set(kept.accounts(prefs)) else None

    def archive_stays(self):
        """A conversation that stayed in the inbox after all, for the dashboard to say once."""
        if not kept.on(self.config):
            return None
        with self.store.connect() as db:
            return kept.stays(db, timeutil.now())

    def archive_accounts(self, mover):
        """Once an hour, and after an account is added or removed: which mailboxes may be archived in. Kept, so Mark done never waits for it."""
        mail = [a for a in self.config['accounts'] if mail_archive.can_move(a)]
        ids, last = {a['id'] for a in mail}, self.__dict__.get('_archive_looked')
        if last and last[0] == ids and time.monotonic() - last[1] < LOOK_EVERY:
            return
        self._archive_looked = (ids, time.monotonic())
        can = set()
        for account in mail:
            try:
                if mail_archive.box(mover, account['id']).allowed():
                    can.add(account['id'])
            except Exception as error:  # noqa: BLE001 - no answer: not offered there until the next look
                LOG.info('archive scope unread error=%s', type(error).__name__)
        with self.store.connect() as db:
            kept.set_accounts(db, can)
            kept.lapse(db, timeutil.now())

    def archive_step(self, mover=None):
        """One conversation out of its inbox, or back. The mailbox is always read first: a try with an unknown result is
        looked at before anything moves again."""
        on = kept.on(self.config)
        with self.store.connect() as db:
            row = kept.due(db, timeutil.now(), moves=on)
        if not on and not row:
            return
        mover = mover or next_actions.ThreadSnooze(self.config, credential, gog_read)
        if on:
            self.archive_accounts(mover)
        if not row:
            return
        if not any(a['id'] == row['account_id'] and mail_archive.can_move(a) for a in self.config['accounts']):
            with self.store.connect() as db:
                kept.settle(db, row, 'failed' if row['status'] == 'restore' else 'kept', timeutil.now())
            return
        try:
            mailbox = mail_archive.box(mover, row['account_id'])
            if row['status'] == 'restore':
                status = mail_archive.restore(mailbox, row['thread_id'], set(kept.moved(row) or ()))
            else:
                status = self.archive_move(mailbox, row)
        except Exception as error:  # noqa: BLE001 - some of it may have moved: read again later, never repeated blindly
            LOG.warning('mail archive status=%s error=%s', row['status'], type(error).__name__)
            with self.store.connect() as db:
                kept.later(db, row, type(error).__name__, timeutil.now())
            return
        if status:
            with self.store.connect() as db:
                kept.settle(db, row, status, timeutil.now())

    def archive_move(self, mailbox, row):
        """The state it ends in, or None when begin or stay already wrote it."""
        seen = []

        def may(messages):
            seen[:] = messages
            if mailbox.allowed():
                return None
            return 'no_permission'

        def keep(marks):
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                return kept.begin(self.store, db, row, marks, seen, timeutil.now())

        said = mail_archive.archive(mailbox, row['thread_id'], may, keep, kept.moved(row))
        if said == mail_archive.ARCHIVED or said == mail_archive.NOT_IN_INBOX and row['moved']:  # the earlier try did move it
            return 'archived'
        if said != mail_archive.STOPPED:
            with self.store.connect() as db:
                kept.stay(db, row['id'], said, timeutil.now())
        return None
