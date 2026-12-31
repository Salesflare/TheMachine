"""Admin's second look in the App (machine/admin/second.py): one call at a time in quiet time, after the first reading. A mixin of App
(APP_MIXINS), beside machine/app/admin.py, whose step starts it."""
import threading
import time

import i18n
from machine import locale_prefs, notify
from machine.admin import papers, second
from machine.config import LOG
import portable
from timeutil import now

IDLE = 600       # seconds since someone was at a dashboard
ANSWERS = {'ask': 1500, 'read': 4000}  # tokens kept free for an answer


class AdminSecondApp:
    ACTIONS = {}

    def admin_second(self):
        """Starts one call of it, when nobody is here and nothing else runs. True when it did."""
        if self.config.get(second.CONFIG) is False or notify.active() or time.time() - notify.last_seen() < IDLE:
            return False
        with self.store.connect() as db:
            if not second.open_(db):
                return False
        if self.admin_gives_way(None) is not None or self.admin_waits() or not self.background_spaced():
            return False
        self.background_started()
        self._admin_thread = threading.Thread(target=self.admin_second_round, name='admin-second', daemon=True)
        self._admin_thread.start()
        return True

    def admin_second_round(self):
        """What waits to be read, else what waits for its question, else the next stretch of mail. How many papers it added, or None."""
        from machine.help import chat as help_chat
        with self.store.connect() as db:
            mails, ids = second.waiting(db)
            lines = [] if mails else second.asking(db)
            found = None if mails or lines or ids else second.look(db)
        if not mails and (ids or found):
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for i in ids:  # gone, or it has a paper by now
                    papers.forget(db, f'second-read:{i}')
                if found and found[0] == 'done' and not found[1] and not found[2]:
                    second.finish(db)
                    LOG.info('admin second look done tokens=%s', papers.state(db, 'second-used') or 0)
                elif found:
                    second.note(db, found)
                    lines = second.asking(db)
        if not mails and not lines:
            return None
        what, owner = 'read' if mails else 'ask', self.config.get('owner_name') or portable.owner_name()
        text = papers.prompt(mails, owner, i18n.language_name(locale_prefs.language_of(self.config)), self.admin_firms()) if mails else second.question(lines)
        tokens, used, reply = papers.tokens_of(text) + ANSWERS[what], [], None
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not second.reserve(db, tokens, what):
                return None
        try:
            reply = self.admin_ask(text, used, small=what == 'ask')
        except help_chat.Unavailable:
            LOG.info('admin second %s: no model now', what)
        except (OSError, ValueError, TypeError) as error:
            LOG.warning('admin second error=%s', type(error).__name__)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            second.spent(db, tokens, used)
            if not self.admin_on():
                return None
            kept = second.read(db, mails, papers.parse(reply, mails, owner) if reply else None, now()) if mails else second.answered(db, lines, reply, now())
        LOG.info('admin second %s=%d kept=%s', what, len(mails or lines), kept)
        if mails and kept:
            self.admin_settle(now()[:10])
        return kept if mails else None
