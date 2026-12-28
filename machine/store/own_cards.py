"""Each to-do's view (ViewsStore.card_views) kept by itself: after a press on one to-do only that one is made again.

All views were kept as one answer, so a press on one to-do made every other again: some 15 s on a busy Machine with a
large history. What a press writes are rows that belong to one to-do (OWN): they are compared per to-do. A change to any
other table a view reads (views.CARD_TABLES) still makes all of them, and so does a message one of them reads.

What a view says from the clock ("Older", "Ahead", a gap's days) is made for the whole list each time (ViewsStore._card_clock).
A view that looked at the clock elsewhere, at a file or at an open tab (timeutil.look) is kept for two minutes, as all were.

config.json's own_cards: 'on' (also without it); 'compare': all are made each time, and the kept ones are only held against
them; 'off'. On 'on' they are held against a full build on the side: an hour after a start, then every six hours. A view that differs is an error in the
log (which fields, never what they say), and from then on all are made each time for the rest of the day."""
import collections
import datetime as dt
import hashlib
import json
import logging
import sqlite3
import threading
import time

import timeutil
from machine import stamps

LOG = logging.getLogger(__name__)
TELL_SECONDS = 3600  # between two log lines
CHECK_FIRST, CHECK_SECONDS = 3600, 6 * 3600  # on 'on': from a start to the first check, and between two
MOST_KEPT, MOST_HOURS = 600, 6  # views kept for one list (Done's pages add theirs), and for how long: over it, all are made and kept anew
KEPT_LISTS = 4
CHECK_AFTER, CHECK_SOME = 20, 20  # seconds after the list was given, and how many to-dos before it looks whether somebody asks for one
# The tables whose rows belong to one to-do, and those rows, written out in full: a row changed in any column makes its
# to-do's view again (tests/test_own_cards.py holds the columns against the tables'). In one row each, as each row read
# lets the background work go first. suggestions: a to-do's own row is what card_views is given.
ROWS = {
    'decisions': "SELECT json_group_array(json_array(sid,said)) FROM (SELECT suggestion_id sid,rowid||','||quote(id)||','||quote(choice)||','||quote(feedback)||','||quote(source)"
                 "||','||quote(created_at)||','||quote(on_revision)||','||quote(actor)||','||quote(surface)||','||quote(until) said FROM decisions "
                 'WHERE suggestion_id IN (SELECT value FROM json_each(?)) ORDER BY suggestion_id,rowid)',
    'preparations': "SELECT json_group_array(json_array(sid,said)) FROM (SELECT suggestion_id sid,quote(decision_id)||','||quote(job_id)||','||quote(status)||','||quote(created_at)"
                    "||','||quote(updated_at)||','||quote(error)||','||quote(reason)||','||quote(retry_at)||','||quote(attempts)||','||quote(action_id)||','||quote(details)"
                    "||','||quote(started_at)||','||quote(questions)||','||quote(move_to)||','||quote(use_events)||','||quote(connect)||','||quote(update_retry)"
                    "||','||quote(auto_retries)||','||quote(retries_spent)||','||quote(session_job_id)||','||quote(provider_wait) said FROM preparations "
                    'WHERE suggestion_id IN (SELECT value FROM json_each(?)) ORDER BY suggestion_id)',
    'todo_moves': "SELECT json_group_array(json_array(sid,said)) FROM (SELECT suggestion_id sid,id||','||quote(at)||','||quote(from_status)||','||quote(to_status)||','||quote(reason) said "
                  'FROM todo_moves WHERE suggestion_id IN (SELECT value FROM json_each(?)) ORDER BY suggestion_id,id)',
    # an email's snooze is a to-do's by the send it came with
    'thread_snoozes': "SELECT json_group_array(json_array(sid,said)) FROM (SELECT j.suggestion_id sid,quote(t.job_id)||','||quote(t.account_id)||','||quote(t.thread_id)||','||quote(t.until)"
                      "||','||quote(t.status)||','||quote(t.error)||','||quote(t.attempts)||','||quote(t.retry_at)||','||quote(t.created_at)||','||quote(t.updated_at)"
                      "||','||quote(t.anchor)||','||quote(t.operation) said FROM action_jobs j JOIN thread_snoozes t ON t.job_id=j.id "
                      'WHERE j.suggestion_id IN (SELECT value FROM json_each(?)) ORDER BY j.suggestion_id,t.job_id)',
    # the days it was opened: activity_seen's rows of a to-do, by their own counter (stamps.ACTIVITY_OPENED)
    'activity_opened': "SELECT json_group_array(json_array(sid,said)) FROM (SELECT ref sid,day said FROM activity_seen WHERE kind='opened' "
                       'AND ref IN (SELECT value FROM json_each(?)) ORDER BY ref,day)',
}
OWN = ('suggestions', *ROWS)

One = collections.namedtuple('One', 'mark added moment tabs until')  # a view: its rows' mark, what was added, when, the open browser tabs it saw, and the two minutes it holds for (None: any)
Held = collections.namedtuple('Held', 'at cards reads first')  # ({table: counter}, {to-do: One}, the reads of messages (stamps.Reads), how many those were at first)


def mode(config):
    value = (config or {}).get('own_cards', 'on')
    return value if value in ('on', 'compare') else 'on' if value is True else 'off'


def marks(db, cards, holds, there):
    """{to-do: a mark of its own rows as they are now}, None on a database without one of their columns yet. there: the
    tables this one has."""
    ids, rows = json.dumps([c['id'] for c in cards]), {}
    try:
        for table, sql in ROWS.items():
            for sid, said in () if table not in there else json.loads(db.execute(sql, (ids,)).fetchone()[0]):
                rows.setdefault(sid, []).append((table, said))
    except sqlite3.OperationalError:
        return None
    return {c['id']: hashlib.blake2b(json.dumps([c, rows.get(c['id']), (holds or {}).get(c['id'])], sort_keys=True, default=str).encode('utf-8', 'surrogatepass'),
                                     digest_size=16).digest() for c in cards}


class OwnCards:
    def __init__(self):
        self.lock = threading.Lock()
        self.clear()

    def clear(self):
        with self.lock:
            self.held, self.stopped, self.asked, self.checking = {}, None, 0, None  # stopped: the day a view differed
            self.since = getattr(self, 'since', 0) + 1  # part of what lists are kept by: none from before a view differed is given again
            self.told = self.begun = time.monotonic()  # the last line; the start
            self.checked = {}  # {half: when it was last checked}
            self.counts, self.because = collections.Counter(), collections.Counter()

    def make(self, store, db, cards, jobs, key, minutes, at, copied, reads_of, again=False, listed=False):
        """Makes the views card_views asks for, in `cards` themselves: all, or on 'on' only those whose own rows changed.
        key: all else they are made from; minutes: which two minutes it is; at: {table: counter}; again: a message one reads is known to have changed.
        listed: this is the whole to-do list, the one the check is for.
        Gives (what was added to each, the reads of messages it rests on)."""
        how, holds = mode(getattr(store, 'config', None)), getattr(store, 'preparation_holds', None) if jobs else None
        mine = marks(db, cards, holds, at) if how != 'off' else None
        moment, today = timeutil.clock(), timeutil.today()
        with self.lock:
            base, stopped = self.held.get(key), self.stopped == today
        # the reads of views made again since stay among them: started anew once they are twice as many
        if base and (len(base.cards) > MOST_KEPT or len(base.reads.asked or ()) > 2 * base.first + 200):
            base = None
        moved = self._moved(base, at, db, reads_of, again) if base and mine else ()
        base = None if moved or not mine else base
        same = {c['id'] for c in cards if (one := base.cards.get(c['id'])) and one.mark == mine[c['id']] and one.until in (None, minutes)
                and abs(moment - one.moment) < dt.timedelta(hours=MOST_HOURS)} if base else set()
        partly = how == 'on' and not stopped and bool(same)
        makes = [c for c in cards if c['id'] not in same] if partly else cards
        # what they were given, for a check: taken now, as each half adds to them
        due = listed and partly and time.monotonic() - self.checked.get(jobs, self.begun + CHECK_FIRST - CHECK_SECONDS) >= CHECK_SECONDS
        given = copied(cards) if due or same and how == 'compare' else None
        before = _tabs(store)
        added, reads, timely = self._built(store, db, makes, jobs, copied, reads_of)
        tabs = before if before == _tabs(store) else None  # looked at again halfway: which one each saw isn't known
        if mine is None:
            clock, seen = self._clock(store, db, cards, jobs, copied, reads_of)
            return [{**added[c['id']], **clock[c['id']]} for c in cards], reads.joined(seen)
        new = {i: One(mine[i], a, moment, tabs, minutes if i in timely else None) for i, a in added.items()}
        for c in cards:
            if partly and c['id'] in same:
                c.update(copied(base.cards[c['id']].added))
        held = Held(at, {**(base.cards if base else {}), **new}, base.reads.joined(reads) if base else reads, base.first if base else len(reads.asked or ()))
        with self.lock:
            self.held.pop(key, None)
            self.held = dict([*self.held.items(), (key, held)][-KEPT_LISTS:])  # the settings changed: the ones from before go
            self.counts.update(some=int(partly), all=int(not partly), made=len(makes), kept=len(cards) - len(makes))
            self.because.update(moved)
        if given and not partly:
            self._compare(store, db, [c for c in given if c['id'] in same], jobs, base, added, at, copied, reads_of, listed)
        elif due:
            self._check_soon(store, given, jobs, held, copied, reads_of, holds)
        self._tell(how)
        clock, seen = self._clock(store, db, cards, jobs, copied, reads_of)
        return [{**held.cards[c['id']].added, **clock[c['id']]} for c in cards], held.reads.joined(seen)

    @staticmethod
    def _built(store, db, cards, jobs, copied, reads_of):
        """({to-do: what was added to it}, the reads of messages for it, the to-dos that looked at more than the database)."""
        before, timely = copied(cards), set()
        with stamps.Reads(reads_of).noted(db) as reads:
            if cards:
                store._card_views(db, cards, jobs, timely)
        return {c['id']: copied({k: v for k, v in c.items() if k not in b or b[k] != v}) for c, b in zip(cards, before)}, reads, timely

    @staticmethod
    def _clock(store, db, cards, jobs, copied, reads_of):
        before = [dict(c) for c in cards]
        with stamps.Reads(reads_of).noted(db) as reads:
            if not jobs:
                store._card_clock(db, cards)
        return {c['id']: copied({k: v for k, v in c.items() if k not in b or b[k] is not v and b[k] != v}) for c, b in zip(cards, before)}, reads

    @staticmethod
    def _moved(base, at, db, reads_of, again=False):
        """The tables beyond the to-dos' own whose change makes all views again."""
        moved = [t for t in at if t not in OWN and t not in reads_of and at[t] != base.at.get(t)]
        if moved:
            return moved
        if again or any(at[t] != base.at.get(t) for t in reads_of if t in at) and not base.reads.same(db):
            return ['a message']
        return []

    def _compare(self, store, db, given, jobs, held, full, at, copied, reads_of, listed=True, stop=lambda: False):
        """The kept views of `given` held against `full`. Of one that looked at the clock, what only time changed is no
        difference: made again as if at the moment the kept one was, it is the same. One that didn't has no such excuse."""
        fields, tabs = collections.Counter(), _tabs(store)
        for card in given:
            one, now = held.cards[card['id']], full[card['id']]
            if one.added == now or one.until is not None and one.tabs != tabs:  # one that saw no tab has no such excuse either
                continue
            if stop():
                return
            then = now
            if one.until is not None:
                with timeutil.as_if(one.moment):
                    then = self._built(store, db, [copied(card)], jobs, copied, reads_of)[0][card['id']]
            if then != one.added:
                fields.update(k for k in then.keys() | one.added.keys() if then.get(k) != one.added.get(k) or (k in then) != (k in one.added))
        if fields and _counters(db, at) != at:
            return  # something changed meanwhile: neither is wrong
        with self.lock:
            self.counts['checked'] += len(given)
            if listed:
                self.checked[jobs] = time.monotonic()
            if fields:
                self.stopped, self.held, self.since = timeutil.today(), {}, self.since + 1
        if fields:
            LOG.error('to-do views kept differ: %s', ' '.join(f'{k}={n}' for k, n in sorted(fields.items())))

    def _check_soon(self, store, given, jobs, held, copied, reads_of, holds):
        with self.lock:
            if self.checking:
                return
            self.checking = threading.Thread(target=self._check, args=(store, given, jobs, held, copied, reads_of, holds), name='todo-views-check', daemon=True)
            thread = self.checking
        thread.start()

    def _check(self, store, given, jobs, held, copied, reads_of, holds):
        """All views made on the side, some at a time: it stops for somebody who asks for a list, and is tried after the next press."""
        try:
            time.sleep(CHECK_AFTER)
            asked = self.asked  # from here on: the list this comes from asked twice itself
            with store.connect() as db:
                full = {}
                for n in range(0, len(given), CHECK_SOME):
                    if self.asked != asked:
                        return
                    full.update(self._built(store, db, copied(given[n:n + CHECK_SOME]), jobs, copied, reads_of)[0])
                now = _counters(db, held.at)
                if any(now[t] != held.at[t] for t in OWN if t in now) or self._moved(held, now, db, reads_of) or \
                        (getattr(store, 'preparation_holds', None) if jobs else None) != holds:
                    return  # what they are made from changed meanwhile
                self._compare(store, db, given, jobs, held, full, now, copied, reads_of, stop=lambda: self.asked != asked)
        except (sqlite3.Error, OSError, ValueError, KeyError, TypeError) as error:
            LOG.warning('to-do views not checked error=%s', type(error).__name__)
        finally:
            with self.lock:
                self.checking = None

    def _tell(self, how):
        """Once an hour: how often only some were made, and which tables made it all of them."""
        with self.lock:
            if time.monotonic() - self.told < TELL_SECONDS:
                return
            self.told, n, because = time.monotonic(), self.counts, self.because.most_common(8)
            self.counts, self.because = collections.Counter(), collections.Counter()
        LOG.info('to-do views kept how=%s some=%d all=%d made=%d kept=%d checked=%d%s all_because=%s', how, n['some'], n['all'], n['made'], n['kept'], n['checked'],
                 ' stopped' if self.stopped == timeutil.today() else '', ','.join(f"{t.replace(' ', '_')}:{c}" for t, c in because) or '-')


def _tabs(store):
    """The browser's open tabs as the views last saw them: no change in the database tells of one closed since."""
    return repr(store.__dict__.get('tab_look', {}).get('tabs'))


def _counters(db, at):
    found = dict(db.execute('SELECT name,n FROM data_stamps WHERE name IN (SELECT value FROM json_each(?))', (json.dumps(sorted(at)),)).fetchall())
    return {t: found.get(t) for t in at}


OWN_CARDS = OwnCards()
