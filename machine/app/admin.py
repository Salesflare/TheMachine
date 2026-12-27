"""Admin, the App's part (flag `admin`, off): what the owner bought and pays for, read from their mail a little at a time.
machine/admin/papers.py chooses the mail and checks what a small model call reads in it; machine/admin/rows.py works out the
purchases and contracts; Ask reads them (admin_block). A mixin of App (APP_MIXINS). It sends nothing, makes no to-do and
shares nothing."""
import datetime as dt
import sqlite3
import threading
import time

import i18n
from machine import feature_flags, kinds, locale_prefs
from machine.admin import find, papers, rows
from machine.config import LOG
from machine.learning import memory_use
from models import background_model
import portable
from timeutil import now

FLAG = 'admin'
EVERY = 600              # seconds between two looks for mail to read
TURN_SECONDS = 180
SPACED_WAIT_SECONDS = 1800  # after this long waiting for room between other background turns, it goes anyway (within the budget)
SETTLE_SECONDS = 5       # rows worked out in one step at most, after an import
ROOM = 1100              # characters of an Ask prompt at most


class AdminApp:
    ACTIONS = {}

    def admin_on(self):
        return feature_flags.on(self.config, FLAG)

    def admin_step(self, every=EVERY):
        """About every ten minutes: new mail that may hold a paper is noted (when there is none, a stretch of held mail),
        rows a change touched are worked out again, and one model call reads the newest few that wait, in a thread of its
        own, within the usage budget and CALLS_DAY. True when a call started."""
        if not self.admin_on() or time.monotonic() - self.__dict__.get('admin_at', -every) < every:
            return False
        self.admin_at = time.monotonic()
        thread = getattr(self, '_admin_thread', None)
        if thread and thread.is_alive():
            return False
        stamp = now()
        today = stamp[:10]
        since = (dt.date.fromisoformat(today) - dt.timedelta(days=papers.LOOK_DAYS)).isoformat()
        try:
            with self.store.connect() as db:
                looked = papers.look(db, since)  # up to 2,000 messages: before the write lock
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                papers.collect(db, looked, stamp)
                self.admin_day(db, today)
            until = time.monotonic() + SETTLE_SECONDS
            while rows.settle(self.store, self.config.get('accounts') or [], today) and time.monotonic() < until:
                pass  # one round, or a few after an import
            with self.store.connect() as db:
                if not papers.waiting(db) or not papers.room(db, stamp):
                    return False
        except (sqlite3.Error, ValueError, KeyError, TypeError) as error:  # the next round goes on from the same place
            LOG.warning('admin step error=%s', type(error).__name__)
            return False
        if self.background_pause(job='admin-read'):
            return False
        waiting = self.__dict__.setdefault('admin_waiting', time.monotonic())
        if not self.background_spaced() and time.monotonic() - waiting < SPACED_WAIT_SECONDS:
            return False
        self.__dict__.pop('admin_waiting', None)
        self.background_started()
        self._admin_thread = threading.Thread(target=self.admin_read, name='admin-read', daemon=True)
        self._admin_thread.start()
        return True

    def admin_day(self, db, today):
        """Once a day: a contract whose next payment day passed is worked out again."""
        if papers.state(db, 'day') == today:
            return
        papers.state(db, 'day', today)
        papers.new_day(db, today)
        rows.passed(db, today)

    def admin_ask(self, text, usage=None):
        stand_in = getattr(self, 'admin_model', None)  # tests and the sandbox: (prompt) -> reply
        if stand_in:
            return stand_in(text)
        import model_service
        swap = background_model(self.config)
        return model_service.run(self.config, text, '/'.join(swap) if swap else None, timeout=TURN_SECONDS, usage=usage, purpose='admin_papers')

    def admin_read(self):
        """One call over the newest mails that wait; what holds up against them is kept and its rows worked out. Returns
        how many papers it kept."""
        from machine.help import chat as help_chat
        stamp, accounts = now(), self.config.get('accounts') or []
        owner = self.config.get('owner_name') or portable.owner_name()
        with self.store.connect() as db:
            mails, copies = papers.pending(db, stamp, papers.areas(accounts))
        if not mails and not copies or not self.admin_on():
            return 0
        text = papers.prompt(mails, owner, i18n.language_name(locale_prefs.language_of(self.config)))
        tokens, used = len(text) // 3 + papers.ANSWER, []
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not papers.reserve(db, stamp, mails, copies, tokens):
                return 0
        found = None
        try:
            if not self.admin_on():
                return 0
            found = papers.parse(self.admin_ask(text, used), mails, owner)
        except help_chat.Unavailable:  # it may have gone out all the same: the try and its tokens stay counted
            LOG.info('admin read: no model now')
            with self.store.connect() as db:
                papers.spent(db, tokens, used)
                papers.state(db, 'rest', papers.later(stamp, papers.REST_HOURS))
            return 0
        except (OSError, ValueError, TypeError) as error:
            LOG.warning('admin read error=%s', type(error).__name__)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            papers.spent(db, tokens, used)
            if not self.admin_on():  # turned off while the model answered: nothing of it is kept
                return 0
            kept = papers.answered(db, mails, found, stamp)
        written = rows.settle(self.store, accounts, stamp[:10])
        LOG.info('admin read mails=%d papers=%d rows=%d answered=%s', len(mails), kept, written, found is not None)
        return kept


def block(app, about, room):
    """Ask's block of purchases and contracts: (lines, entries), only when its first turn said the question is about them
    (about['bought']). Under Ask's own rules for each message a row rests on (area, exclusions, private threads)."""
    bought = about.get('bought')
    if not bought or not about['accounts'] or not app.admin_on():
        return [], []
    metas = {}

    def allowed(events):
        held = about['keep'](app.store.events(about['accounts'], event_ids=events, kinds=[*papers.MAIL_KINDS, *papers.NOTICE_KINDS]))
        metas.update({r['id']: r for r in held})
        return set(metas)
    with app.store.connect() as db:
        found, total = find.search(db, bought, allowed, about.get('bought_days'))
    if not found:
        return [], []
    room = min(room, ROOM)
    head = 'B: what the owner bought or pays for, as The Machine read it from their messages.'
    summed = find.sum_line(found, total)
    more = len(found) - find.ROWS
    if summed:
        head += f' Of all {len(found)}: {summed}. Use these sums as they are, never add amounts up yourself.'
    if more > 0:
        head += f' The first {find.ROWS} are shown; say that there are {len(found)}.'
    lines, entries, used = [head], [], len(head) + 1
    for n, r in enumerate(found[:find.ROWS], 1):
        event = find.cites(r, bought)
        text = f"[B{n}] <<<{' '.join(find.line(r).replace('<<<', '').replace('>>>', '').split())}>>>"
        if used + len(text) + 1 > room and entries:
            break
        used += len(text) + 1
        message = metas[event]
        memory_use.note('signal', event, text, 'match', source='signal', at=message['occurred_at'])
        lines.append(text)
        entries.append({'tag': f'B{n}', 'type': 'document', 'id': event, 'title': ' '.join(str(message['title'] or '').split())[:160],
                        'from': kinds.KINDS[message['kind']]['name'] or 'email', 'at': str(message['occurred_at'] or '')[:32], 'kind': message['kind']})
    return lines, entries
