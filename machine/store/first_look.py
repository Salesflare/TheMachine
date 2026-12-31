"""The Store's first look (refactor PR 18): a new Machine's first steps. The first import and first look, the greeting,
first tips and when setup is done. A mixin of Store (assistant.py), like App's mixins. Moved out of assistant.py as
is."""
import datetime as dt
import json
import re
import secrets
import sqlite3
import time

from machine.runs import activity
from machine.graph import core as graph
from machine.config import LOG
from machine.owner_name import first_name
from machine.store.review import REVIEW_SESSION_PREFIX
from machine.store.views import sender_first_name
from machine.text import _address, encoded
from machine.timing import answering, aside
import next_actions
from machine.todos import still_needed
from timeutil import local_tz, now
from machine import todo_states


SEARCHED_BY_MEANING = 'searched_by_meaning'  # milestones row: the day someone last searched by meaning (Store.searched_by_meaning)
# First-use tips on the dashboard (Store.first_tips): 'change' on a new person's first to-do (Ask for changes and
# Not needed), 'send' on their first ready draft (nothing goes out until Send). Each goes once its button was used.
FIRST_TIPS = ('change', 'send')


TIP_USED = {'change': {'other', 'reject'}, 'send': {'send'}}


TIP_SOURCES = ('dashboard', 'telegram', 'owner-chat', 'voice')  # the owner's own decisions


GREETING_HOURS = 24  # the dashboard's hello (Store.greeting) shows this long from a new owner's first view


FIRST_TIPS_UNTIL = 10  # to-dos decided: past their first to-dos, every tip is gone


FIRST_ACTIONS = {'accept': 'approve', 'other': 'approve', 'prepare_next': 'approve', 'send': 'send', 'complete': 'done', 'reject': 'dismiss'}


def first_action(db, since, choices=tuple(FIRST_ACTIONS)):
    """(choice, created_at) of the owner's first decision on a to-do from the dashboard or Telegram since `since`, one of
    `choices`; None before it. first_cards_report's first_action and first_approved."""
    return db.execute("SELECT choice,created_at FROM decisions WHERE source IN ('dashboard','telegram') AND created_at>=? AND choice IN ("
                      + ','.join('?' for _ in choices) + ') ORDER BY created_at LIMIT 1', (since, *choices)).fetchone()


FIRST_MAGIC_SETTLE_SECONDS = 900  # no card shown yet: a finished review counts as the first look after this long


# Onboarding value past the first approval (a click), for first_cards_report: the first to-do whose preparation finished
# with a result or draft (first_prepared: 'result' or 'draft'), and the first action the provider confirmed went through
# (first_verified_action: its kind). A demo send and a fix merged into The Machine itself don't count.
VERIFIED_KINDS = tuple(k for k in next_actions.APPROVE_KINDS if k not in ('email_demo', 'merge'))


def first_value(db, marks, since):
    """{first_prepared_at, first_prepared, first_prepared_backfill, first_verified_action_at, ...} for first_cards_report.
    From the marks (note_first); on an install that had them before they were marked, estimated from what it kept: when a
    draft first showed or a preparation last finished, when a confirmed send or final step was last updated. Those are
    never earlier than the real first, so they are flagged as backfill. Nothing from before tracking_since."""
    out = {}
    found = {}
    for at, kind in db.execute("SELECT min(saved_at),'draft' FROM draft_saves WHERE saved_at>=? UNION ALL "
                               "SELECT min(updated_at),'result' FROM preparations WHERE status='done' AND updated_at>=?", (since, since)).fetchall():
        if at and ('first_prepared' not in found or at < found['first_prepared'][0]):
            found['first_prepared'] = (at, kind)
    # payload keeps only `kind` in the clear when messages are sealed (message_seal.DERIVED_JSON): how a final step
    # ended (finish_result) is read from the row, the first one that was completed
    for at, kind, payload in db.execute("SELECT updated_at,json_extract(payload,'$.kind'),payload FROM action_jobs WHERE updated_at>=? AND (status='sent' "
                                        "AND message_id IS NOT NULL AND json_extract(payload,'$.kind') IN (" + ','.join('?' for _ in VERIFIED_KINDS) + ") "
                                        "OR status='done' AND json_extract(payload,'$.kind')='finish') ORDER BY updated_at", (since, *VERIFIED_KINDS)):
        if kind != 'finish' or _finished(payload):
            found['first_verified_action'] = (at, kind)
            break
    for name in ('first_prepared', 'first_verified_action'):
        mark = marks.get(name)
        at, kind = mark if mark else found.get(name, (None, None))
        out[name + '_at'], out[name], out[name + '_backfill'] = at, kind, bool(at and not mark)
    return out


# The first useful to-do (first_useful, for first_cards_report): one the owner approved (Do it, Send, Mark done) that came
# from someone's message: not the owner's own to-do, not one of The Machine's own (its faults, logs, set-aside fixes,
# reconnect asks: signal kinds machine.*) and not one made only from its own words (decisions.MACHINE_OWN).
USEFUL_OWN_KINDS = ('routine.draft',)


def first_useful(db, since):
    """When the first useful to-do came: the creation of the earliest to-do the owner approved from the dashboard or
    Telegram, from someone's message (USEFUL_OWN_KINDS). It is known only once approved, so it is reported then, with
    the time it showed up: the time a new owner waited for something worth doing. None before that."""
    approved = [choice for choice, action in FIRST_ACTIONS.items() if action != 'dismiss']
    row = db.execute("SELECT min(s.created_at) FROM suggestions s WHERE s.created_at>=? AND s.dedupe_key NOT LIKE 'owner:%' "
                     "AND EXISTS (SELECT 1 FROM decisions d WHERE d.suggestion_id=s.id AND d.source IN ('dashboard','telegram') AND d.choice IN ("
                     + ','.join('?' for _ in approved) + ")) AND EXISTS (SELECT 1 FROM json_each(s.event_ids) j JOIN events e ON e.id=j.value "
                     "WHERE e.kind NOT LIKE 'machine.%' AND e.kind NOT IN (" + ','.join('?' for _ in USEFUL_OWN_KINDS) + '))',
                     (since, *approved, *USEFUL_OWN_KINDS)).fetchone()
    return row[0] if row else None


def _finished(payload):
    try:
        result = json.loads(payload).get('finish_result')
    except (ValueError, TypeError, AttributeError):
        return False
    return isinstance(result, dict) and result.get('state') == 'completed'


# The live first look (first_look_names): at most this many names, from the signals of its newest batches
FIRST_LOOK_NAMES, FIRST_LOOK_NAME_SIGNALS = 6, 80


def note_first_import(db, account, state):
    """Milestones of a source's first import: its first page in, and the whole import in (its checkpoint leaves
    bootstrap). Only a source that starts here is timed: one already past its first import keeps no milestone."""
    row = db.execute('SELECT state FROM checkpoints WHERE account_id=?', (account,)).fetchone()
    try:
        before = json.loads(row['state'] or '{}') if row else {}
    except (TypeError, ValueError):
        return
    if before.get('mode') not in ('bootstrap', None) or (before and 'mode' not in before):
        return  # past its first import (or a plugin's own cursor): not timed
    db.execute('INSERT OR IGNORE INTO milestones(name,at) VALUES(?,?)', ('first_page:' + account, now()))
    if (state or {}).get('mode', 'incremental') not in ('bootstrap', 'resync') and not (state or {}).get('page_token'):
        db.execute('INSERT OR IGNORE INTO milestones(name,at) VALUES(?,?)', ('first_import:' + account, now()))


def reviews_failing(db):
    """How many reviews in a row ended without going well, the newest back to the last one that did (at most a dozen
    counted). For the dashboard's first look (App.first_look, App.first_dig_live): from the third on, it says the
    tries keep failing instead of "Reading on"; and App.review_step's backoff. A run that met the plan's usage limit
    is no failure: it waits for the reset (App.note_usage_limit)."""
    failed = 0
    for status, error in db.execute('SELECT status,error FROM review_runs WHERE finished_at IS NOT NULL ORDER BY finished_at DESC LIMIT 12'):
        if status == 'ok':
            break
        failed += error != 'usage_limited'
    return failed


def review_batch_saved(db, run_id):
    """The run's reviewer saved its batch (finish_analysis) and left no batch of its own unfinished: a first look's
    pass that did its work, also when its runtime reported a failure after it (App.review_step)."""
    session = REVIEW_SESSION_PREFIX + run_id
    return bool(db.execute("SELECT 1 FROM analyses WHERE owner_run=? AND owner_session=? AND status='complete' LIMIT 1", (run_id, session)).fetchone()
                and not db.execute("SELECT 1 FROM analyses WHERE owner_run=? AND status IN ('running','retryable') LIMIT 1", (run_id,)).fetchone())


def first_look_phase(look):
    return tuple((look or {}).get(k) for k in ('state', 'why', 'starting', 'failed'))


def note_first_look(db, look):
    """The first look's last state, for the health report (first_cards_report): kept only when it changed."""
    state = ({**{k: look[k] for k in ('state', 'why', 'quick', 'waiting', 'retry_at', 'starts_at', 'batch', 'starting') if k in look},
              **({'failed': True} if 'error' in look else {})}) if look else None
    detail = encoded(state) if state else None
    row = db.execute("SELECT at,detail FROM milestones WHERE name='first_look_state'").fetchone()
    if not row or row['detail'] != detail:
        previous = json.loads(row['detail'] or 'null') if row else None
        at = row['at'] if row and first_look_phase(previous) == first_look_phase(state) else now()
        db.execute("INSERT OR REPLACE INTO milestones(name,at,detail) VALUES('first_look_state',?,?)", (at, detail))


def note_model_check(db, found):
    """The AI's last real check (model_check.py: {model, ok, at, error, ...}), for the first look's gate and the health
    report."""
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', ('model_check', found['at'], json.dumps(found, sort_keys=True)))


def note_review_signed_out(db):
    """The last review ended on a bare runtime_error and the AI's check said why: its sign-in ended."""
    db.execute("UPDATE review_runs SET error='auth_failed',last_error='auth_failed' WHERE error='runtime_error' AND run_id="
               '(SELECT run_id FROM review_runs WHERE finished_at IS NOT NULL ORDER BY finished_at DESC LIMIT 1)')


def note_review_pause(db, name, at, detail):
    """Whether reviews of new signals, or routines that are due, wait by design, as their worker last saw it (review_pause.py)."""
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (name, at, json.dumps(detail, sort_keys=True)))


def note_ai_signin_told(db, name, at, lapse, mailed=None):
    """The model sign-in lapse that was told on the phone and in Telegram, and the sign-in that was emailed
    (machine/app/ai_signin.py), so each is told once."""
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (name, at, json.dumps({'lapse': lapse, 'mailed': mailed})))


def note_chatgpt_later(db, name, at, times, lapse=None):
    """Later on the dashboard's card about The Machine's own ChatGPT sign-in (machine/app/chatgpt_own.py): how often,
    and the sign-in that had stopped working then."""
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (name, at, json.dumps({'times': times, 'lapse': lapse})))


def note_draft_language(db, name, known):
    """What the notes on how the owner writes say about a language (machine/app/draft_language.py): {hash: yes or no}, never a text."""
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (name, now(), json.dumps(known)))


def note_chatgpt_try(db, name, at, detail):
    """Whether a ChatGPT sign-in is open in someone's browser, and the step and code the last one failed at: fixed words only."""
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (name, at, json.dumps(detail)))


def note_chatgpt_switch(db, name, at, state):
    """How far the move to The Machine's own ChatGPT sign-in is: switching, done (its day) or told, so the owner hears it once."""
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (name, at, state))


def note_ai_signin_reminder(db, name, **found):
    """The reminders about that lapse: the day each was last tried, and the lapse it was sent for (again: the second). When it was told stays,
    and telling the next lapse starts over (note_ai_signin_told)."""
    for key, value in found.items():
        db.execute("UPDATE milestones SET detail=json_set(detail,'$.'||?,?) WHERE name=?", (key, value, name))


def note_recap_taps(db, name, at, counts):
    """How often each kind of line of the weekly recap was opened, per week (machine/app/recap_week.py): counts only."""
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (name, at, json.dumps(counts, sort_keys=True)))


def note_source_stop(db, name, at, detail):
    """A source that stopped until the owner signs in again, and when they were told (machine/app/source_stopped.py): times only."""
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (name, at, json.dumps(detail, sort_keys=True)))


def forget_source_stop(db, name):
    db.execute('DELETE FROM milestones WHERE name=?', (name,))


def first_magic_done(db):
    """The first look has done its job, so the rest of onboarding (profile, voices, roles, organizations, drafts
    beyond the first) may start: the first card was shown, or a review finished a while ago (one that found no card,
    an install from before this was recorded)."""
    if db.execute("SELECT 1 FROM milestones WHERE name='first_card_shown'").fetchone():
        return True
    settled = (dt.datetime.fromisoformat(now()) - dt.timedelta(seconds=FIRST_MAGIC_SETTLE_SECONDS)).isoformat()
    return bool(db.execute("SELECT 1 FROM review_runs WHERE status='ok' AND finished_at<=? LIMIT 1", (settled,)).fetchone())


def own_turns_waiting(db):
    """One of The Machine's own turns (profile_runs with auto: profile, voices, roles...) is queued and the first look
    has let them go (first_magic_done): the next background gap is its (App.background_spaced, profile_step)."""
    return bool(db.execute("SELECT 1 FROM profile_runs WHERE status='starting' AND auto=1 AND kind IS NOT 'roles_backlog' LIMIT 1").fetchone()) and first_magic_done(db)


def greeting_name(db, row):
    """Who to name in the hello for this message: the sender's first name as the message gives it, else the name the
    Graph knows them by, else their organization ("Acme Town Hall"). '' when only a mailbox name ("billing",
    "frontdesk") or an address is known: no line then, never a name made up from an address."""
    m = row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'] or '{}')
    person = sender_first_name(m)
    if person:
        return person
    address = _address(m.get('from'))
    for r in db.execute("SELECT n.name,o.name org FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id LEFT JOIN graph_nodes o "
                        "ON o.id=json_extract(n.info,'$.org') AND o.kind='org' WHERE g.direct=1 AND n.kind='person' AND g.event_id=? "
                        "ORDER BY n.strength DESC", (row['id'],)):
        name = sender_first_name({'from': graph.person_name(r['name'] or '') + (f' <{address}>' if address else '')})
        if name:
            return name
        org = ' '.join(str(r['org'] or '').split())
        if org and '@' not in org and re.search(r'[^\W\d_]{2}', org):
            return org
    return ''


def owners_name(name, owner_name):
    """True when `name` is the owner's own full name ("Sam Lee <sam@other.example>" for owner Sam Lee): their other
    mailbox, which own_addresses rightly doesn't take on a name alone, still isn't someone else to name to them
    (2026-11-09: "Sam has been waiting on your reply" to Sam). Full names only: a first name is no match."""
    owner = graph.plain_name(owner_name)
    return bool(owner) and graph.plain_name(name) == owner


def still_needed_ask(db, stamp, skip=lambda row: False, tz=dt.timezone.utc):
    """Still needed? (machine/todos/still_needed.py) in the weekly recap's choices table: ends the question of a to-do that closed
    (dropped when it was rejected), then asks once on each to-do still_needed.due names. Returns the ids asked now."""
    db.execute("UPDATE recap_items SET status=CASE WHEN (SELECT status FROM suggestions WHERE id=recap_items.ref)='rejected' THEN 'dropped' "
               "ELSE 'closed' END,decided_at=? WHERE kind=? AND status='open' AND COALESCE((SELECT status FROM suggestions WHERE id=recap_items.ref),"
               f"'rejected') IN {todo_states.sql(todo_states.CLOSED)}", (stamp, still_needed.KIND))
    rows = still_needed.due(db, stamp, skip, tz)
    for r in rows:
        db.execute("INSERT INTO recap_items(id,week,n,kind,ref,line,data,status) VALUES(?,'',0,?,?,?,?,'open')",
                   ('sn_' + secrets.token_hex(6), still_needed.KIND, r['id'], r['title'], json.dumps({'asked_at': stamp})))
    return [r['id'] for r in rows]


def still_needed_news(db, stamp, skip=lambda row: False, tz=dt.timezone.utc):
    """Whether still_needed_ask has anything to write: a question to end or to ask. Reads only."""
    ended = db.execute("SELECT 1 FROM recap_items r LEFT JOIN suggestions s ON s.id=r.ref WHERE r.kind=? AND r.status='open' "
                       f"AND COALESCE(s.status,'rejected') IN {todo_states.sql(todo_states.CLOSED)} LIMIT 1", (still_needed.KIND,)).fetchone()
    return bool(ended or still_needed.due(db, stamp, skip, tz))


def greeting_on(db, at):
    """The hello's first view is now (`at`), whatever was decided before: for the sandbox, whose sample history is
    older than its owner's first look (the site demo shows the first view)."""
    db.execute("INSERT OR REPLACE INTO milestones(name,at,detail) VALUES('greeting',?,'on')", (at,))


def first_look_ended(db, at, why='cards'):
    """The first look stopped digging at `at` (App.first_dig's milestone), for a Machine that never ran one (tests)."""
    db.execute("INSERT OR IGNORE INTO milestones(name,at,detail) VALUES('first_dig_done',?,?)", (at, why))


FIRST_TODO_TOLD = 'first_todo_told'  # the notification of the very first to-do after an empty first look (machine/delivery/first_todo.py)


def note_first_todo_told(db):
    db.execute('INSERT OR IGNORE INTO milestones(name,at) VALUES(?,?)', (FIRST_TODO_TOLD, now()))


def setup_closed(db, step, closed=True, at=None):
    """The setup to-do's row (or card) closed with its ×, or back (closed=False; step 'all': every one), on every device
    (milestones 'setup:<step>'; machine/app/setup_card.py checks the step)."""
    if closed:
        db.execute('INSERT OR IGNORE INTO milestones(name,at) VALUES(?,?)', ('setup:' + step, at or now()))
    elif step == 'all':
        db.execute("DELETE FROM milestones WHERE name LIKE 'setup:%'")
    else:
        db.execute('DELETE FROM milestones WHERE name=?', ('setup:' + step,))


class FirstLookStore:
    """Store methods for a new Machine's first steps."""

    def note_first_import(self, db, account, state):
        return note_first_import(db, account, state)

    def first_look_run(self, run_id, db=None):
        """Whether a review run is part of the first look: a preview it started by itself, the quick first review, or
        its digging on after (first_dig), before the first look stopped digging. `db`: a caller's open connection."""
        if db is None:
            with self.connect() as db:
                return self.first_look_run(run_id, db)
        if db.execute("SELECT 1 FROM milestones WHERE name='first_dig_done'").fetchone():
            return False
        row = db.execute('SELECT preview,auto,window_hours,promising FROM review_runs WHERE run_id=?', (run_id,)).fetchone()
        return bool(row and ((row['preview'] and row['auto']) or row['window_hours'] or row['promising']))

    reviews_failing = staticmethod(reviews_failing)  # a function of db, at the top of this module

    review_batch_saved = staticmethod(review_batch_saved)  # a function of db, at the top of this module

    def first_look_names(self, db, runs, owner_name=''):
        """Who the first look is reading about, for its live line on the owner's own dashboard ("Bumped into Mila, Acme
        and Jonah so far"): up to FIRST_LOOK_NAMES first names of people and their organizations, from the signals its
        batches claimed, first seen first (the first batch's signals in the order it read them, then the next batch's),
        so a name keeps its place from one poll to the next (2026-12-12: the newest batch first swapped names between
        polls). Each named as the Graph knows them, else, for one its reviewer sorted as from a person, as the message
        names its sender (greeting_name's rules).
        Never the owner, an address or a mailbox name, never a word of a message. Read from what the review already wrote
        (no model call). Names only, for the owner alone: nothing of it goes into a report or leaves the Machine."""
        if not runs:
            return []
        items = {}
        for row in db.execute("SELECT items FROM analyses WHERE owner_run IN (SELECT value FROM json_each(?)) "
                              "AND status IN ('running','complete') ORDER BY started_at, rowid", (json.dumps(list(runs)),)):
            for item in json.loads(row['items'] or '[]'):
                try:
                    items.setdefault(int(item['id']), item)
                except (KeyError, TypeError, ValueError):
                    continue
            if len(items) >= FIRST_LOOK_NAME_SIGNALS:
                break
        ids = list(items)[:FIRST_LOOK_NAME_SIGNALS]
        if not ids:
            return []
        marks = ','.join('?' * len(ids))
        rows = {r['id']: r for r in db.execute(f'SELECT id,metadata FROM events WHERE deleted=0 AND id IN ({marks})', ids)}
        known = {}
        try:
            for r in db.execute("SELECT g.event_id,n.name,o.name org FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id LEFT JOIN graph_nodes o "
                                "ON o.id=json_extract(n.info,'$.org') AND o.kind='org' WHERE g.direct=1 AND n.kind='person' AND g.event_id IN ("
                                + marks + ') ORDER BY n.strength DESC, n.id', ids):
                known.setdefault(r['event_id'], []).append(r)
        except sqlite3.OperationalError:
            pass  # no Graph yet on a new Machine: senders' own names only
        own = self.review_own_addresses(db)
        names, seen = [], set()

        def add(name):
            name = ' '.join(str(name or '').split())
            if name and '@' not in name and re.search(r'[^\W\d_]{2}', name) and name.casefold() not in seen:
                seen.add(name.casefold())
                names.append(name)
        for event_id in ids:
            row = rows.get(event_id)
            if not row or len(names) >= FIRST_LOOK_NAMES:
                continue
            try:
                meta = json.loads(row['metadata'] or '{}')
            except ValueError:
                continue
            sender = _address(meta.get('from')).lower()
            if (sender and sender in own) or meta.get('from_me') or owners_name(meta.get('sender_display') or meta.get('from'), owner_name):
                continue  # the owner's own message: whom they wrote to is no find
            for r in [r for r in known.get(event_id, []) if not owners_name(r['name'], owner_name)][:1]:
                add(sender_first_name({'from': graph.person_name(r['name'] or '')}))
                add(r['org'])
            if event_id not in known and items[event_id].get('read') == 'people':
                add(sender_first_name(meta))
        return names[:FIRST_LOOK_NAMES]

    def note_first_look(self, db, look):
        return note_first_look(db, look)

    def first_magic_done(self, db):
        return first_magic_done(db)

    def note_card_shown(self):
        """The first card the dashboard showed on a new install (one with cards from before this was recorded keeps none)."""
        if getattr(self, '_card_shown', False):
            return
        with self.connect() as db:
            if db.execute("SELECT 1 FROM milestones WHERE name='first_card_shown'").fetchone():
                self._card_shown = True
                return
            since = (db.execute("SELECT at FROM milestones WHERE name='tracking_since'").fetchone() or [''])[0]
            if db.execute('SELECT 1 FROM suggestions WHERE created_at<?', (since,)).fetchone():
                self._card_shown = True  # cards from before: not a new install's first
                return
            shown = db.execute(f"SELECT count(*) FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN_NOT_SNOOZED)}").fetchone()[0]
            if shown:
                db.execute("INSERT OR IGNORE INTO milestones(name,at,detail) VALUES('first_card_shown',?,?)", (now(), str(shown)))
                self._card_shown = True

    def note_activity(self, kind, ref=None):
        """Count one dashboard moment for the daily activity counts (machine/runs/activity.py): 'dashboard' (its list was asked for),
        'visit' (a page load) or 'opened' (a to-do, ref its id). Never raises: a count never costs the owner a page.
        The list's poll writes at most once a minute."""
        if kind == 'dashboard':
            if time.time() - getattr(self, '_activity_at', 0) < 60:
                return
            self._activity_at = time.time()
        try:
            with self.connect() as db:
                activity.ensure(db)
                if kind == 'dashboard':
                    activity.note_dashboard(db, now(), local_tz())
                elif kind == 'visit':
                    activity.note_visit(db, now(), local_tz())
                elif kind == 'opened' and isinstance(ref, str) and re.fullmatch(r'[a-f0-9]{16}', ref):
                    activity.note_opened(db, ref, now(), local_tz())
                self.note_used(db)
        except (sqlite3.Error, ValueError) as error:
            LOG.warning('activity not noted kind=%s error=%s', kind, type(error).__name__)

    def note_used(self, db=None):
        """The owner used The Machine now (the dashboard on screen, a message in their own chat): kept as its hour,
        only ever moving on, for the health report's last_used_at (activity.owner_dates). Never raises."""
        mark = lambda d: d.execute("INSERT INTO milestones(name,at,detail) VALUES(?,?,'') ON CONFLICT(name) DO UPDATE SET at=excluded.at "  # noqa: E731
                                   'WHERE excluded.at>milestones.at', (activity.USED, activity.hour(now())))
        try:
            if db is not None:
                return mark(db)
            with self.connect() as fresh:
                mark(fresh)
        except sqlite3.Error as error:
            LOG.warning('use not noted error=%s', type(error).__name__)

    def searched_by_meaning(self, day=''):
        """The day ('2026-12-14', UTC) someone last searched by meaning, '' for never. day: they searched then."""
        with self.connect() as db:
            kept = (db.execute('SELECT at FROM milestones WHERE name=?', (SEARCHED_BY_MEANING,)).fetchone() or ('',))[0]
            if day > kept:
                db.execute('INSERT OR REPLACE INTO milestones(name,at) VALUES(?,?)', (SEARCHED_BY_MEANING, day))
        return max(day, kept)

    def first_asked(self, db, name, detail):
        """The mark made the first time something is asked ({'at', 'detail'}; detail() says what it starts as). The
        dashboard's status asks: there the mark is written off the request (timing.aside), which answers from what
        it is about to be, so a first view never waits for the write lock behind an import."""
        row = db.execute('SELECT at,detail FROM milestones WHERE name=?', (name,)).fetchone()
        if row:
            return row
        made = (name, now(), detail())
        if not answering():
            db.execute('INSERT OR IGNORE INTO milestones(name,at,detail) VALUES(?,?,?)', made)
            return db.execute('SELECT at,detail FROM milestones WHERE name=?', (name,)).fetchone()
        aside(lambda: self.mark_first_asked(made), 'first ' + name)
        return {'at': made[1], 'detail': made[2]}

    def mark_first_asked(self, made):
        with self.connect() as db:
            db.execute('INSERT OR IGNORE INTO milestones(name,at,detail) VALUES(?,?,?)', made)

    def first_tips(self):
        """The first-use tips still to show on the dashboard (FIRST_TIPS), kept on the Machine so every device agrees.
        Only a new person gets them: the first time this is asked, someone who has already decided a to-do is past them
        for good ('tips' milestone off). A tip goes when its button was used (TIP_USED, from any device or Telegram),
        when it was closed with × (tip_done), and all of them once FIRST_TIPS_UNTIL to-dos were decided."""
        with self.connect() as db:
            decided = db.execute('SELECT count(*) FROM (SELECT 1 FROM decisions WHERE source IN (' + ','.join('?' * len(TIP_SOURCES))
                                 + ') LIMIT ?)', (*TIP_SOURCES, FIRST_TIPS_UNTIL)).fetchone()[0]
            row = self.first_asked(db, 'tips', lambda: 'off' if decided else 'on')
            if row['detail'] != 'on' or decided >= FIRST_TIPS_UNTIL:
                return []
            done = {r['name'][4:] for r in db.execute("SELECT name FROM milestones WHERE name LIKE 'tip:%'")}
            used = {r['choice'] for r in db.execute('SELECT DISTINCT choice FROM decisions WHERE source IN (' + ','.join('?' * len(TIP_SOURCES)) + ')', TIP_SOURCES)}
        return [tip for tip in FIRST_TIPS if tip not in done and not used & TIP_USED[tip]]

    def greeting(self, owner_name=''):
        """The dashboard's hello on a new owner's first views (GREETING_HOURS from their first, until they first decide a
        to-do): {'name': their first name, 'line': {'person', 'since', 'card'}} with the open to-do someone has waited
        on them for longest (greeting_wait; a ready one first), named from their own Machine; just the name when
        nothing is ready yet. The line names who wrote the to-do's own message (its first evidence, as its source line),
        never another message it carries, so it always names what it links to; a to-do whose sender has no proper name
        (greeting_name) gives no line. The dashboard leads with that to-do (line.card) and keeps the rest of the page quiet.
        None once past it, or for someone who had decided to-dos before this existed. For the owner's own dashboard only:
        nothing of it goes into a report or leaves the Machine."""
        first = first_name(owner_name)
        with self.connect() as db:
            decided = lambda since='': db.execute(
                'SELECT 1 FROM decisions WHERE source IN (' + ','.join('?' * len(TIP_SOURCES)) + ') AND choice IN ('
                + ','.join('?' * len(FIRST_ACTIONS)) + ') AND created_at>=? LIMIT 1', (*TIP_SOURCES, *FIRST_ACTIONS, since)).fetchone()
            row = self.first_asked(db, 'greeting', lambda: 'off' if decided() else 'on')
            ends = (dt.datetime.fromisoformat(row['at']) + dt.timedelta(hours=GREETING_HOURS)).isoformat()
            if row['detail'] != 'on' or decided(row['at']) or now() >= ends:
                return None
            # A ready to-do (its draft prepared) before one still to decide or preparing; within each, the longest wait
            best, own = None, None
            for card in db.execute('SELECT id,status,event_ids FROM suggestions WHERE ' + activity.SHOWN, (now(),)).fetchall():
                own = self.review_own_addresses(db) if own is None else own  # once, not per to-do
                found = self.greeting_wait(db, card, own)
                m = found and found[1]['metadata']
                m = found and (m if isinstance(m, dict) else json.loads(m or '{}'))
                if found and owners_name(m.get('sender_display') or m.get('from'), owner_name):
                    continue  # their own other mailbox: no one waits on them there
                person = found and self.greeting_name(db, found[1])
                key = found and (card['status'] != 'prepared', found[0])
                if person and (not best or key < best[0]):
                    best = (key, {'person': person, 'since': found[0], 'card': card['id']})
        line = best and best[1]
        return {'name': first, **({'line': line} if line else {})} if first or line else None

    def greeting_wait(self, db, card, own=None):
        """(since, row) for the hello: the earliest unanswered message someone waits on the owner for in the to-do's own
        conversation (its first evidence, and the rest of that thread among its evidence), or None. Another message the
        to-do also carries (its "+1 more", from someone else) never names it."""
        ids = json.loads(card['event_ids'] or '[]')
        rows = {r['id']: dict(r) for r in db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))',
                                                     (json.dumps(ids),))} if ids else {}
        rows = [rows[i] for i in ids if i in rows and rows[i]['kind'] != 'owner.card']
        if not rows:
            return None
        meta = lambda r: r['metadata'] if isinstance(r['metadata'], dict) else json.loads(r['metadata'] or '{}')
        lead, thread = rows[0], meta(rows[0]).get('thread_id')
        same = [r for r in rows if r is lead or (thread and r['kind'] == lead['kind'] and r['account_id'] == lead['account_id']
                                                 and meta(r).get('thread_id') == thread)]
        return self.waiting_since(db, same, own)

    greeting_name = staticmethod(greeting_name)  # a function of db, at the top of this module

    still_needed_ask = staticmethod(still_needed_ask)  # a function of db, at the top of this module

    still_needed_news = staticmethod(still_needed_news)  # a function of db, at the top of this module

    greeting_on = staticmethod(greeting_on)  # a function of db, at the top of this module

    first_look_ended = staticmethod(first_look_ended)  # a function of db, at the top of this module

    def setup_closed(self, step, closed=True):
        with self.connect() as db:
            setup_closed(db, step, closed)

    def note_desktop_app(self):
        """A desktop robot looked at this Machine: the setup to-do's desktop row is done (one row, kept; read by
        machine/delivery/desk.py seen)."""
        with self.connect() as db:
            db.execute("INSERT OR IGNORE INTO milestones(name,at) VALUES('desktop_app',?)", (now(),))

    def tip_done(self, tip):
        """A first-use tip closed (×) or its button used on the dashboard: it never comes back, on any device."""
        if tip not in FIRST_TIPS:
            raise ValueError('Unknown tip')
        with self.connect() as db:
            db.execute('INSERT OR IGNORE INTO milestones(name,at) VALUES(?,?)', ('tip:' + tip, now()))
        return {'first_tips': self.first_tips()}
