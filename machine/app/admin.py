"""Admin, the App's part (flag `admin`, off): what the owner bought and pays for, read from their mail a little at a time.
machine/admin/papers.py chooses the mail and checks what a small model call reads in it; machine/admin/rows.py works out the
purchases and contracts; Ask reads them (admin_block), and so does the Admin page (machine/admin/page.py). A mixin of App
(APP_MIXINS). It sends nothing and shares nothing; its one to-do is a parcel that is late (machine/admin/late.py)."""
import datetime as dt
import sqlite3
import threading
import time

from connectors import shop as shop_connector
import i18n
from machine import feature_flags, kinds, locale_prefs, openclaw_cli
from machine.admin import find, late, lines, manuals, page, papers, rows, shop, sieve, subs
from machine.config import LOG
from machine.learning import memory_use
from machine.owner_error import OwnerError
from machine.store import outcomes
from models import background_model, small_model
import portable
from timeutil import now

FLAG = 'admin'
EVERY = 600              # seconds between two looks for mail to read
TURN_SECONDS = 180
SPACED_WAIT_SECONDS = 1800  # after this long waiting for room between other background turns, it goes anyway (within the budget)
SETTLE_SECONDS = 5       # rows worked out in one step at most, after an import
ROOM = 1100              # characters of an Ask prompt at most


class AdminApp:
    ACTIONS = {'admin_page': 'admin_action'}

    def admin_on(self):
        return feature_flags.on(self.config, FLAG)

    def admin_action(self, name, args, owner_dashboard=False):
        """The Admin page's own: reading it, and the owner's corrections."""
        if not owner_dashboard or not self.admin_on():
            raise OwnerError('Admin is off on this Machine.')
        return page.act(self, args, now())

    def admin_manual(self, row_id, n, stamp, wait=False):
        """The page's Find the manual for the nth thing of a purchase: {'looking'} while its search runs in a thread of its own
        (wait: the page asks again), then {'done'} with the purchase as it is now, or {'missing': why}: no search can run."""
        looks = self.__dict__.setdefault('admin_looks', {})
        with self.store.connect() as db:
            item = manuals.item_of(db, row_id, n)
        if not item:
            raise ValueError(row_id)
        key = (row_id, item['name'])
        if looks.get(key) == 'looking':
            return {'looking': True}
        if key in looks:
            said = looks.pop(key)
            return {'missing': said} if said else {'done': True, 'manual': item.get('manual')}
        if wait or not manuals.asks(item, stamp):
            return {'done': True, 'manual': item.get('manual')}
        if self.template('discover').discover_missing():  # no web search on this Machine, or Look up work contacts is off
            return {'missing': 'search'}
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not manuals.reserve(db, stamp):
                return {'missing': 'today'}
        looks[key] = 'looking'
        threading.Thread(target=self.admin_manual_look, args=(row_id, item, stamp, key), name='admin-manual', daemon=True).start()
        return {'looking': True}

    def admin_manual_look(self, row_id, item, stamp, key):
        said = 'search'
        try:
            got = self.template('discover').discover_search(manuals.query(item))
            if got is not None:  # None: the search itself failed, so nothing is known
                peek = getattr(self, 'admin_page_there', None)  # tests: (url) -> where it ends
                found = next((m for m in manuals.best(item, got)[:manuals.TRIED] if manuals.there(item, m['url'], *([peek] if peek else ()))), None)
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    refs = manuals.keep(db, row_id, item, found, stamp)
                if refs:
                    page.again(self, refs, stamp[:10])
                said = ''
        except openclaw_cli.SlotBusy:
            said = 'busy'
        except (sqlite3.Error, OSError, ValueError, KeyError, TypeError) as error:
            LOG.warning('admin manual error=%s', type(error).__name__)
        finally:
            self.admin_looks[key] = said

    def admin_late(self, today):
        """The to-do for a parcel that is late, quiet, and closing it by itself."""
        with self.store.connect() as db:
            over, found = late.over(db, today), late.due(db, today)
        if over:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for row, why in over:
                    if db.execute('SELECT status FROM suggestions WHERE id=?', (row['id'],)).fetchone()[0] == row['status']:
                        outcomes.close_replaced(db, row, 'admin-late:' + row['id'], why, now())
        if found:
            title, body = late.text(found)
            work = found['row']['side'] == 'work'
            self.store.suggest(f"{late.KEY}{found['event']}", title, body, [found['event']], 'now', work=work, personal=not work, quiet=True)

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
        since, near = ((dt.date.fromisoformat(today) - dt.timedelta(days=days)).isoformat() for days in (papers.LOOK_DAYS, papers.NEAR_DAYS))
        try:
            with self.store.connect() as db:
                looked = sieve.look(db, since, near=near, accounts=[a['id'] for a in self.config.get('accounts') or []])  # up to 2,000 messages: before the write lock
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                sieve.collect(db, looked, stamp)
                self.admin_day(db, today)
                while lines.fill(db):  # once, after the update that brought the page
                    pass
            until = time.monotonic() + SETTLE_SECONDS
            while rows.settle(self.store, self.config.get('accounts') or [], today) and time.monotonic() < until:
                pass  # one round, or a few after an import
            self.admin_late(today)
            if self.admin_shop_due(today):
                return False
            with self.store.connect() as db:
                if not papers.waiting(db) or not (papers.room(db, stamp) or papers.room(db, stamp, 0, 'asks', sieve.ASKS_DAY)):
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

    def admin_shop_due(self, today):
        """Once a day, only while a Personal purchase may still have to come: Shop is asked for the orders since that one, in
        a thread of its own. The day is written down first, so a failed call waits for tomorrow. True when it started."""
        account = shop_connector.personal_account(self.config)
        if not account:
            return False
        with self.store.connect() as db:
            if papers.state(db, 'shop') == today or not (since := shop.on_its_way(db, today)):
                return False
            papers.state(db, 'shop', today)
        self._admin_thread = threading.Thread(target=self.admin_shop, args=(account, since, today), name='admin-shop', daemon=True)
        self._admin_thread.start()
        return True

    def admin_shop(self, account, since, today):
        self.template('reorder').shop_orders(account, dt.date.fromisoformat(today), dt.date.fromisoformat(since))
        while rows.settle(self.store, self.config.get('accounts') or [], today):
            pass

    def admin_day(self, db, today):
        """Once a day: a contract whose next payment day passed is worked out again."""
        if papers.state(db, 'day') == today:
            return
        papers.state(db, 'day', today)
        papers.new_day(db, today)
        subs.seed(db)
        rows.passed(db, today)

    def admin_ask(self, text, usage=None, small=False):
        """The background model's answer; small: the small model's of the same sign-in (models.small_model), when it has one."""
        stand_in = getattr(self, 'admin_small' if small else 'admin_model', None)  # tests and the sandbox: (prompt) -> reply
        if stand_in:
            return stand_in(text)
        import model_service
        model, thinking = small and small_model(self.config) or ('/'.join(background_model(self.config) or ()) or None, None)
        return model_service.run(self.config, text, model, thinking, timeout=TURN_SECONDS, usage=usage, purpose='admin_papers')

    def admin_call(self, stamp, text, answer, mails, copies=(), small=False):
        """One call within the budget: written down before it goes, answer(its reply or None) before its papers or its sort are
        kept. False when it couldn't go or nobody answered."""
        from machine.help import chat as help_chat
        tokens, used, reply = len(text) // 3 + (papers.ANSWER // 5 if small else papers.ANSWER), [], None
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not papers.reserve(db, stamp, mails, copies, tokens, *(('asks', sieve.ASKS_DAY) if small else ())):
                return False
        try:
            if not self.admin_on():
                return False
            reply = answer(self.admin_ask(text, used, small) if small else self.admin_ask(text, used))
        except help_chat.Unavailable:  # it may have gone out all the same: the try and its tokens stay counted
            LOG.info('admin %s: no model now', 'question' if small else 'read')
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                papers.spent(db, tokens, used)
                sieve.give_up(db)
                papers.state(db, 'rest', papers.later(stamp, papers.REST_HOURS))
            return False
        except (OSError, ValueError, TypeError) as error:
            LOG.warning('admin read error=%s', type(error).__name__)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            papers.spent(db, tokens, used)
            if not self.admin_on():  # turned off while the model answered: nothing of it is kept
                return False
            kept = sieve.answered(db, mails, reply, stamp) if small else papers.answered(db, mails, reply, stamp)
        self.admin_kept = kept, reply is not None
        return True

    def admin_question(self):
        """The first question about the mails plain code can't judge (sieve.py), a full call's worth, or fewer when nothing
        else waits to be read. True when it was answered."""
        stamp = now()
        with self.store.connect() as db:
            mails = sieve.unsure(db)
            if not mails or len(mails) < sieve.ASK_MAILS and papers.pending(db, stamp, papers.areas(self.config.get('accounts') or []))[0]:
                return False
        if not self.admin_call(stamp, sieve.question(mails), str, mails, small=True):
            return False
        LOG.info('admin question mails=%d yes=%s', len(mails), self.admin_kept[0])
        return True

    def admin_read(self):
        """The first question when mail waits for it, then one call over the newest mails to read; what holds up against them is
        kept and its rows worked out. Returns how many papers it kept."""
        self.admin_question()
        stamp, accounts = now(), self.config.get('accounts') or []
        owner = self.config.get('owner_name') or portable.owner_name()
        with self.store.connect() as db:
            mails, copies = papers.pending(db, stamp, papers.areas(accounts))
        if not mails and not copies or not self.admin_on():
            return 0
        text = papers.prompt(mails, owner, i18n.language_name(locale_prefs.language_of(self.config)))
        if not self.admin_call(stamp, text, lambda reply: papers.parse(reply, mails, owner), mails, copies):
            return 0
        kept, read = self.admin_kept
        written = rows.settle(self.store, accounts, stamp[:10])
        LOG.info('admin read mails=%d papers=%d rows=%d answered=%s', len(mails), kept, written, read)
        return kept


def block(app, about, room):
    """Ask's block of purchases and contracts: (lines, entries), only when its first turn said the question is about them
    (about['bought']). Under Ask's own rules for each message a row rests on (area, exclusions, private threads)."""
    bought = about.get('bought')
    if not bought or not about['accounts'] or not app.admin_on():
        return [], []
    metas = {}

    def allowed(events):
        held = about['keep'](app.store.events(about['accounts'], event_ids=events, kinds=[*papers.MAIL_KINDS, *papers.NOTICE_KINDS, papers.SHOP_KIND]))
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
