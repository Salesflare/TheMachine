"""Admin, the App's part (flag `admin`, off): what the owner bought and pays for, read from their mail a little at a time.
machine/admin/papers.py chooses the mail and checks what a small model call reads in it; machine/admin/rows.py works out the
purchases and contracts; Ask reads them (admin_block), and so does the Admin page (machine/admin/page.py). A mixin of App
(APP_MIXINS). It sends nothing and shares nothing; its one to-do is a parcel that is late (machine/admin/late.py)."""
import datetime as dt
import json
import sqlite3
import threading
import time

from connectors import shop as shop_connector
import i18n
from machine import chat_files, feature_flags, hosted_load, kinds, locale_prefs, openclaw_cli, todo_areas
from machine.admin import by_hand, cost, currencies, find, late, late_files, lines, manuals, names, own, pace, page, papers, rates, rows, same, second, shop, sieve, subs, whose, why
from machine.app import sent_files
from machine.app.admin_reading import told
from machine.config import LOG
from machine.engine import trial_price
from machine.learning import memory_use
from machine.owner_error import OwnerError
from machine.sources.reading import MAIL_SERVICES
from machine.store import outcomes
import portable
from timeutil import local_day_text, local_tz, now

FLAG = 'admin'
EVERY = 600              # seconds between two looks for mail to read
RESUME = 60              # and until the reading on the owner's own plan is started again, after it had to stop
TURN_SECONDS = 180
SPACED_WAIT_SECONDS = 1800  # after this long waiting for room between other background turns, it goes anyway (within the budget)
SETTLE_SECONDS = 5       # rows worked out in one step at most, after an import
ROOM = 1100              # characters of an Ask prompt at most


class AdminApp:
    ACTIONS = {'admin_page': 'admin_action', 'admin_why': 'admin_why', 'admin_again_counts': 'admin_again_counts'}

    def admin_on(self):
        return feature_flags.on(self.config, FLAG)

    def admin_shows(self):
        """Whether the menu has Admin: there is mail to read, or something was found or added by hand."""
        if not self.admin_on():
            return False
        if any(a.get('service') in MAIL_SERVICES for a in self.config.get('accounts') or ()):
            return True
        with self.store.connect() as db:
            return bool(db.execute('SELECT EXISTS(SELECT 1 FROM admin_papers)').fetchone()[0])

    def admin_firms(self):
        return todo_areas.owner_companies(self.config.get('accounts') or [])

    def admin_action(self, name, args, owner_dashboard=False):
        """The Admin page's own: reading it, and the owner's corrections."""
        if not owner_dashboard or not self.admin_on():
            raise OwnerError('Admin is off on this Machine.')
        return page.act(self, args, now())

    def admin_why(self, name, args, owner_dashboard=False):
        """What keeps a line under Subscriptions, without a name or an amount in it (machine/admin/why.py)."""
        line = args.get('line')
        if not self.admin_on():
            raise OwnerError('Admin is off on this Machine.')
        if not isinstance(line, str) or not line.strip():
            raise ValueError('line')
        with self.store.connect() as db:
            return why.why(db, line, papers.areas(self.config.get('accounts') or []), local_day_text(now()))

    def admin_again_counts(self, name, args, owner_dashboard=False):
        """How many emails without an amount are read once more, and their tokens: numbers only (late_files.again_counts)."""
        if not self.admin_on():
            raise OwnerError('Admin is off on this Machine.')
        with self.store.connect() as db:
            return late_files.again_counts(db)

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
            if said := looks.pop(key):
                return {'missing': said}
            with self.store.connect() as db:  # again: it may have been kept just after the look above
                item = manuals.item_of(db, row_id, n) or item
            return {'done': True, 'manual': item.get('manual')}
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
                    page.again(self, refs, local_day_text(stamp))
                said = ''
        except openclaw_cli.SlotBusy:
            said = 'busy'
        except (sqlite3.Error, OSError, ValueError, KeyError, TypeError) as error:
            LOG.warning('admin manual error=%s', type(error).__name__)
        finally:
            self.admin_looks[key] = said

    def admin_receipt(self, draft, file, stamp, wait=False):
        """A photo or file of a receipt, uploaded for the page's Add a purchase, read in a thread of its own: {'looking'}, then {'form': what it is
        filled with} or {'missing': why}. Only its own words count (papers.checked); it is kept only when the owner saves."""
        looks = self.__dict__.setdefault('admin_receipts', {})
        if draft not in looks:
            if wait:
                return {'missing': 'read'}
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                (_, name, data), = chat_files.waiting(db, self.config, f'new:{draft}', [file])
                if not by_hand.reserve(db, stamp):
                    return {'missing': 'today'}
            while len(looks) >= 20:
                looks.pop(next(iter(looks)))
            looks[draft] = None
            threading.Thread(target=self.admin_receipt_look, args=(draft, name, data, stamp), name='admin-receipt', daemon=True).start()
        found = looks[draft]
        return {'looking': True} if found is None else {'missing': 'read'} if not found else {'form': by_hand.form(found)}

    def admin_receipt_look(self, draft, name, data, stamp):
        from machine.help import chat as help_chat
        found = {}
        try:
            words = getattr(self, 'admin_words', None) or (lambda name, data: sent_files.words(self, name, data, ''))  # tests
            mail, owner = by_hand.mail(words(name, data), stamp), self.config.get('owner_name') or portable.owner_name()
            reply = self.admin_ask(papers.prompt([mail], owner, i18n.language_name(locale_prefs.language_of(self.config)), self.admin_firms()), asked=True)
            found = by_hand.best((papers.parse(reply, [mail], owner) or {}).get(mail['id'], ()))
        except (help_chat.Unavailable, OwnerError, OSError, ValueError, TypeError, KeyError) as error:
            LOG.info('admin receipt not read error=%s', type(error).__name__)
        self.admin_receipts[draft] = found

    def admin_receipt_read(self, draft):
        """What was read of the receipt this form was filled from, once."""
        return self.__dict__.get('admin_receipts', {}).pop(draft, None) or {}

    def admin_late(self, today):
        """The to-do for a parcel that is late, quiet, and closing it by itself."""
        self.admin_late_over(today)
        with self.store.connect() as db:
            found = late.due(db, today)
        if found:
            title, body = late.text(found)
            work = found['row']['side'] == 'work'
            self.store.suggest(f"{late.KEY}{found['event']}", title, body, [found['event']], 'now', work=work, personal=not work, quiet=True)

    def admin_late_over(self, today):
        with self.store.connect() as db:
            over = late.over(db, today)
        if over:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for row, why in over:
                    if db.execute('SELECT status FROM suggestions WHERE id=?', (row['id'],)).fetchone()[0] == row['status']:
                        outcomes.close_replaced(db, row, 'admin-late:' + row['id'], why, now())

    def admin_look(self, stamp, limit, held=True):
        """New mail that may hold a paper is noted, and when there is none a stretch of the mail from before; whether there is more."""
        near = (dt.date.fromisoformat(stamp[:10]) - dt.timedelta(days=papers.NEAR_DAYS)).isoformat()
        with self.store.connect() as db:
            looked = sieve.look(db, self.admin_since(stamp), limit, near, [a['id'] for a in self.config.get('accounts') or []], held)  # before the write lock
            unnamed = sieve.unnamed(db, near, limit)
            before = {k: papers.state(db, k) for k in looked[0]}
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            sieve.name(db, unnamed, stamp)  # first: what was answered before says something of the new ones
            sieve.collect(db, looked, stamp)
            sieve.sort_out(db, stamp)
        return bool(unnamed) or any(str(v) != before[k] for k, v in looked[0].items())

    def admin_step(self, every=EVERY):
        """About every ten minutes: new mail that may hold a paper is noted (when there is none, a stretch of held mail),
        rows a change touched are worked out again (every minute while an update has them all sorted again), and one model call reads the newest few that wait, in a thread of its
        own, within the usage budget and CALLS_DAY. On the owner's own plan the mail from before is read call after call instead
        (admin_rounds), looked after here every minute. True when a call started."""
        if not self.admin_on() or time.monotonic() - self.__dict__.get('admin_at', -every) < (min(every, RESUME) if self.__dict__.get('admin_reads_on') else every):
            return self.admin_sort_on()
        self.admin_at = time.monotonic()
        thread, stamp = getattr(self, '_admin_thread', None), now()
        if thread and thread.is_alive() or hosted_load.night(self.config, stamp):
            return False
        today = local_day_text(stamp)  # the owner's own day; the budget counts by the day of the stamps
        try:
            with self.store.connect() as db:
                if (at := pace.begins(db, self.config, stamp, self.first_look_over(db))) and at > stamp:
                    return False
            fast = self.admin_fast()
            waits = fast and self.admin_waits()
            with self.store.connect() as db:
                second.begin(db, stamp)
                same.begin(db)
                names.begin(db)
            self.admin_look(stamp, sieve.BATCH, held=not fast)  # on their own plan admin_rounds looks at the older mail, once the last two months are read
            with self.store.connect() as db:
                left, listed = pace.look(db, self.admin_since(stamp)), subs.before(db)  # before the write lock
                moved = papers.aside(db) if papers.state(db, 'day') != today else ()
                files = late_files.ready(db)
                coins = currencies.look(db, currencies.lives(self.config, getattr(local_tz(), 'key', '')))
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                late_files.begin(db)
                late_files.once(db, stamp)
                if feature_flags.on(self.config, papers.attachment_passages.AGAIN):
                    late_files.pdfs(db)
                late_files.put_back(db, files, stamp)
                if coins:
                    currencies.keep(db, *coins)
                sieve.stop(db, stamp)
                same.left(db)
                for ids, off in zip(moved, ('mail', None)):
                    if ids:
                        papers.note(db, ids, {'off': off})
                self.admin_day(db, today, listed)
                while lines.fill(db):  # once, after the update that brought the page
                    pass
                held = papers._held_left(db)
                pace.note(db, stamp, held and left, fast, paused=told(waits))
            self.admin_whose_at = None
            self.admin_settle(today, SETTLE_SECONDS)
            self.admin_late(today)
            self.admin_rates(today)
            if self.admin_shop_due(today):
                return False
            if not self.admin_reads_alone():
                self.admin_reads_on = False
                return False
            self.admin_reads_on = fast and held
            if waits and held:  # by the plan's word nothing goes; by our own, new mail still does, within its calls a day
                with self.store.connect() as db:
                    if 'limited' in waits or papers._calls(db, stamp[:10]) >= papers.CALLS_DAY:
                        return False
                self.admin_reads_on = False
            if self.admin_reads_on:
                self._admin_thread = threading.Thread(target=self.admin_rounds, name='admin-reading', daemon=True)
                self._admin_thread.start()
                return True
            with self.store.connect() as db:
                reads = same.waits(db) or names.waits(db, stamp) or papers.waiting(db) and (papers.room(db, stamp) or papers.room(db, stamp, 0, 'asks', sieve.ASKS_DAY))
            if not reads:
                return self.admin_second()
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

    def admin_same(self):
        """A round over rows just worked out: the ones of different senders that are one order, as far as plain code can tell (same.py).
        True when there were any to look at."""
        with self.store.connect() as db:
            marks, found, then = same.look(db, papers.areas(self.config.get('accounts') or []))
        if marks:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                same.note(db, marks, found, then)
        return bool(marks)

    def admin_same_ask(self):
        """The question about the pairs plain code can't tell, one call. True when it was answered."""
        from machine.help import chat as help_chat
        with self.store.connect() as db:
            pairs = same.asking(db, papers.areas(self.config.get('accounts') or []))
        if not pairs:
            return False
        text, used, reply = same.question(pairs), [], None
        tokens = papers.tokens_of(text) + same.ANSWER
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not same.reserve(db, now(), pairs, tokens):
                return False
        try:
            reply = self.admin_ask(text, used)
        except help_chat.Unavailable:
            LOG.info('admin same: no model now')
        except (OSError, ValueError, TypeError) as error:
            LOG.warning('admin same error=%s', type(error).__name__)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            n = same.answered(db, pairs, reply, tokens, used)
        LOG.info('admin same pairs=%d one=%d', len(pairs), n)
        self.admin_settle(now()[:10])
        return bool(reply)

    def admin_names_ask(self):
        """The question about what lines are called and whether they belong there (names.py), one call. True when it was answered."""
        from machine.help import chat as help_chat
        with self.store.connect() as db:
            lines, given, gone = names.asking(db) if names.waits(db, now()) else ([], [], [])
        if not lines and not gone:
            return False
        text, used, reply = names.question(lines, given), [], None
        tokens = papers.tokens_of(text) + names.ANSWER
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not names.reserve(db, now(), lines, gone, tokens):
                return False
        try:
            reply = self.admin_ask(text, used)
        except help_chat.Unavailable:
            LOG.info('admin names: no model now')
        except (OSError, ValueError, TypeError) as error:
            LOG.warning('admin names error=%s', type(error).__name__)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            n = names.answered(db, lines, given, reply, tokens, used)
        LOG.info('admin names lines=%d answered=%d', len(lines), n)
        self.admin_settle(local_day_text(now()))
        return bool(reply)

    def admin_rates(self, today):
        """The day's exchange rates, in a thread of its own, when a total needs them (rates.py)."""
        with self.store.connect() as db:
            need = papers.state(db, 'rates-day') != today and subs.currencies(db, today)
        if need and len(need) > 1:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                go = rates.due(db, today, need)
            if go:
                threading.Thread(target=self.admin_rates_get, name='admin-rates', daemon=True).start()

    def admin_rates_get(self):
        try:
            found = rates.parse(getattr(self, 'admin_rates_text', rates.fetch)())  # tests: their own list
        except OSError as error:
            return LOG.info('admin rates error=%s', type(error).__name__)
        if found:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                rates.keep(db, found)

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

    def admin_day(self, db, today, listed=None):
        """Once a day: a contract whose next payment day passed is worked out again."""
        if papers.state(db, 'day') == today:
            return
        papers.state(db, 'day', today)
        papers.new_day(db, now()[:10])
        subs.seed(db, listed)
        rows.passed(db, today)
        own.sweep(db, self.config)
        same.sweep(db)

    def admin_reader(self, asked=False):
        """(model, thinking) it reads with, or None while that would cost the owner's key too much without their word (cost.py)."""
        with self.store.connect() as db:
            agreed, dear = papers.state(db, cost.AGREED), papers.state(db, cost.DEAR)
        return cost.reader(self.config, getattr(self, 'model_usage', None), agreed, dear, asked)

    def admin_reads_alone(self):
        return bool(getattr(self, 'admin_model', None) or self.admin_reader())

    def admin_offer(self):
        """What the page says while Admin waits for the owner's yes: {'first', 'month'} in dollars, or None."""
        if self.admin_reads_alone():
            return None
        with self.store.connect() as db:
            over = papers.spent_all(db) or papers.state(db, 'top') and not papers._held_left(db)
            return cost.offer(self.config, 0 if over else papers.TOKENS_ALL - int((papers.state(db, 'all') or '0 0').split()[1]), trial_price.PRICES)

    def admin_agree(self, stamp):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            cost.agree(db, self.config, stamp)
        self.__dict__.pop('admin_at', None)

    def admin_ask(self, text, usage=None, small=False, asked=False):
        """The answer of the model Admin reads with (admin_reader). small: the first question's, for tests; asked: the owner wants this one call."""
        stand_in = getattr(self, 'admin_small' if small else 'admin_model', None)  # tests and the sandbox: (prompt) -> reply
        if stand_in:
            return stand_in(text)
        import model_service
        from machine.help import chat as help_chat
        way = self.admin_reader(asked)
        if not way:
            raise help_chat.Unavailable(help_chat.t('Help can’t reach your model right now.'))  # it waits for the owner's yes; admin_step doesn't come here then
        used = [] if usage is None else usage
        reply = model_service.run(self.config, text, *way, timeout=TURN_SECONDS, usage=used, purpose='admin_papers')
        if way[0] and cost.other(used, way[0]) and not cost.free(self.config, getattr(self, 'model_usage', None), way[0]):
            LOG.warning('admin small model: another one answered')
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                papers.state(db, cost.DEAR, way[0])
        return reply

    def admin_call(self, stamp, text, answer, mails, copies=(), small=False, fast=False):
        """One call within the budget: written down before it goes, answer(its reply or None) before its papers or its sort are
        kept. (what was kept, whether it could be read); None when it couldn't go or nobody answered."""
        from machine.help import chat as help_chat
        asked, used, reply, of = papers.tokens_of(text), [], None, None
        tokens, least = (asked + most // (5 if small else 1) for most in (papers.ANSWER, papers.ANSWERED))
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not (of := papers.reserve(db, stamp, mails, copies, tokens, *(('asks', sieve.ASKS_DAY) if small else ('calls', None)), fast)):
                return None
        try:
            if not self.admin_on():
                return None
            reply = answer(self.admin_ask(text, used, small) if small else self.admin_ask(text, used))
        except help_chat.Unavailable:  # it may have gone out all the same: the try and its tokens stay counted
            LOG.info('admin %s: no model now', 'question' if small else 'read')
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                papers.spent(db, tokens, used, of, least)
                sieve.give_up(db)
                papers.state(db, 'rest', papers.later(stamp, papers.PLAN_REST_HOURS if fast else papers.REST_HOURS))
            return None
        except (OSError, ValueError, TypeError) as error:
            LOG.warning('admin read error=%s', type(error).__name__)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            papers.spent(db, tokens, used, of, least)
            if not self.admin_on():  # turned off while the model answered: nothing of it is kept
                return None
            return (sieve.answered if small else papers.answered)(db, mails, reply, stamp), reply is not None

    def admin_ask_lines(self, lines, fast=False):
        """The first question about these lines (sieve.py). True when it was answered."""
        found = self.admin_call(now(), sieve.question(lines, self.admin_firms()), str, lines, small=True, fast=fast)
        if found:
            LOG.info('admin question lines=%d yes=%s', len(lines), found[0])
        return True if found else None

    def admin_question(self):
        """The first question about the senders of the mail plain code can't judge, a full call's worth, or fewer when nothing of the
        last two months waits to be read. True when it was answered."""
        with self.store.connect() as db:
            lines = sieve.unsure(db)
            if not lines or len(lines) < sieve.ASK_LINES and sieve.near_waits(db):
                return False
        return bool(self.admin_ask_lines(lines))

    def admin_read_mails(self, mails, copies=(), fast=False):
        """One call over these mails; what holds up against them is kept. How many papers, or None when it couldn't go."""
        if not self.admin_on():
            return None
        owner = self.config.get('owner_name') or portable.owner_name()
        found = self.admin_call(now(), papers.prompt(mails, owner, i18n.language_name(locale_prefs.language_of(self.config)), self.admin_firms()),
                                lambda reply: papers.parse(reply, mails, owner), mails, copies, fast=fast)
        if not found:
            return None if mails else 0  # copies alone take no call
        LOG.info('admin read mails=%d papers=%d answered=%s', len(mails), *found)
        return found[0]

    def admin_whose(self):
        """The papers that aren't the owner's are set aside, before their lines are worked out (whose.py)."""
        self.admin_whose_at = time.monotonic()
        with self.store.connect() as db:
            found = whose.look(db, self.config.get('accounts') or [], self.config.get('owner_name') or portable.owner_name())
            if found:
                db.execute('BEGIN IMMEDIATE')
                if whose.keep(db, *found):
                    LOG.info('admin others aside=%d back=%d', len(found[1]), len(found[2]))

    def admin_read(self):
        """The slow pace: the first question when mail waits for it, then one call over the newest mails to read, and their rows
        worked out. Returns how many papers it kept."""
        self.admin_same_ask()
        self.admin_names_ask()
        self.admin_question()
        stamp = now()
        with self.store.connect() as db:
            mails, copies = papers.pending(db, stamp, papers.areas(self.config.get('accounts') or []))
        kept = self.admin_read_mails(mails, copies) if mails or copies else 0
        if kept:
            self.admin_settle(local_day_text(stamp), TURN_SECONDS)
        return kept or 0


def block(app, about, room, seen=None):
    """Ask's block of purchases and contracts: (lines, entries), only when its first turn said the question is about them
    (about['bought']). Under Ask's own rules for each message a row rests on (area, exclusions, private threads).
    seen: for a connected AI, db -> which items it may have (ai_purchases.Seen), in place of those rules; a source is then the item, not its email."""
    bought = about.get('bought')
    if not bought or not about['accounts'] or not app.admin_on():
        return [], []
    metas = {}

    def allowed(events):
        with app.store.connect() as db:  # added by hand: no message, but on one of these accounts (by_hand.py)
            mine = {r[0] for r in db.execute('SELECT event_id FROM admin_papers WHERE event_id<0 AND event_id IN (SELECT value FROM json_each(?)) AND account_id IN (SELECT value FROM json_each(?))',
                                             (json.dumps(events), json.dumps(list(about['accounts']))))}
        held = about['keep'](app.store.events(about['accounts'], event_ids=[e for e in events if e > 0], kinds=[*papers.MAIL_KINDS, *papers.NOTICE_KINDS, papers.SHOP_KIND]))
        metas.update({r['id']: r for r in held})
        return set(metas) | mine
    with app.store.connect() as db:
        only = seen(db) if seen else None
        found, total = find.search(db, bought, allowed, about.get('bought_days'), only and only.among)
        if only:
            found = [{**r, 'row': only.plain(r['row'])} for r in found]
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
        if only:
            lines.append(text)
            entries.append({'tag': f'B{n}', 'type': 'purchase', 'id': r['id'], 'title': str(r['row'].get('plan') or next((i['name'] for i in r['row'].get('items', ())), '') or r['row'].get('supplier') or '')[:160],
                            'from': r['row'].get('supplier') or '', 'at': r['day'] or '', 'line': text.partition('<<<')[2].removesuffix('>>>')[:160]})
            continue
        if event < 0:  # nothing to open
            lines.append(text)
            continue
        message = metas[event]
        memory_use.note('signal', event, text, 'match', source='signal', at=message['occurred_at'])
        lines.append(text)
        entries.append({'tag': f'B{n}', 'type': 'document', 'id': event, 'title': ' '.join(str(message['title'] or '').split())[:160],
                        'from': kinds.KINDS[message['kind']]['name'] or 'email', 'at': str(message['occurred_at'] or '')[:32], 'kind': message['kind']})
    return lines, entries
