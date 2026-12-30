"""School days, the App's part (flag school_days, off; docs/help/calendar.md "School days"): days without school and activities from
mail of a school, daycare, club or camp, also when the other parent sent it on. The rules of what stands are in
machine/knowledge/school_days.py. A mixin of App (APP_MIXINS).

Which mails: the first pass's small model, which reads each batch of automated mail anyway, names them (first_pass.KEYS). A mail
from a person (a teacher, the other parent) isn't in those batches; it rides along in the next one, once, only to be named
(riders): no call is made for it alone. Then one call reads the named ones, MAILS_DAY a day at most, on a model as good as the one
evals/school-days measured (reader): the owner's own main model, on Included AI Terra; never a small one.

What shows: a line above the to-dos (dashboard/todos-trips.js) and in the morning summary and the spoken brief, a week ahead. A
to-do (school_todos) only when a closing falls on a work day of theirs or a day needs something done; one per day, none when
another to-do already rests on that mail. Always Personal. Adding to a calendar is its step, the owner's press, on a personal calendar only."""
import datetime as dt
import json
import threading
import time

import chat_model
import i18n
import models
import next_actions
from machine import feature_flags, locale_prefs, model_reply, todo_states
from machine.app import plan_todos
from machine.config import LOG
from machine.graph import core as graph
from machine.knowledge import school_days
from machine.mail_senders import header_address
from machine.meetings import calendar_busy
from machine.meetings.chat_plans import short
from machine.prompts.school_days import school_days_prompt
from machine.sending import calendar_writes
from machine.sources.connectors import writable_calendars
from machine.store import ahead_budget, trip_line
from machine.store.facts import suggestion_scope
from machine.store.review import own_message
from machine.text import unquoted
from timeutil import WORK_HOURS, clock, is_work_day, local_tz, now

FLAG = 'school_days'
MAILS_DAY = 5
READ_SECONDS, TODO_SECONDS = 600, 900
TURN_SECONDS = 180
TEXT_MAX = 8000  # of one mail
RIDERS = 4  # mails from people asked about in one first pass, as measured: with 20 the sorting got worse (evals/school-days)
RIDER_DAYS = 3
WORK_ENDS = '18:00'  # the work hours setting often runs into the evening: a closing after this is no clash
TODO_DAYS = 14  # a to-do comes this long before the day, or before the last day to do what it needs
FAMILY_LINES, FAMILY_MAX = 30, 200
KEY = 'school-day:'
TERRA = f'{models.INCLUDED}/gpt-6.1-terra'  # what evals/school-days measured


def on(config):
    return feature_flags.on(config, FLAG)


def reader(app):
    """The model that reads the mails, or None: nothing is read until there is a good one with room."""
    main = models.openclaw_model(app.config) or ''
    if models.included(app.config):
        room = ahead_budget.better_room((getattr(app, 'included_budget_seen', None) or (None, None))[1], time.time())
        return TERRA if room and chat_model.allowed(app.config, TERRA) else None
    small = models.small_model(app.config)
    name = main.rpartition('/')[2]
    return main if main and name not in models.SMALL_MODELS.values() and not (small and small[0] == main) and 'haiku' not in name else None


def own_people(db):
    """The addresses of the people in the owner's own life by the Graph (work_or_personal.own_life): family, friends, who they marked so."""
    out = set()
    for r in db.execute("SELECT id,info FROM graph_nodes WHERE kind='person' AND json_extract(info,'$.side')='personal'"):
        info = json.loads(r['info'] or '{}')
        if graph.own_life(info):
            out |= {str(i)[6:].lower() for i in (r['id'], *(info.get('identifiers') or ())) if str(i).startswith('email:')}
    return out


def riders(app, own=()):
    """Mail from people not asked about yet, to be named along with the next first pass: first from someone in the owner's own life, then to a
    personal mailbox, then the newest. The owner's own mailboxes only."""
    shared = {a['id'] for a in app.config.get('accounts', []) if a.get('shared')}
    since = (clock() - dt.timedelta(days=RIDER_DAYS)).astimezone(dt.timezone.utc).isoformat()
    with app.store.connect() as db:
        close = own_people(db)
        rows = [r for r in db.execute("SELECT e.id,e.account_id,e.occurred_at,e.kind,e.title,e.body,e.metadata FROM first_pass f JOIN events e ON e.id=f.event_id AND e.version=f.version "
                                      "WHERE f.at>=? AND f.verdict='review' AND f.by='rules' AND e.kind='gmail.message' AND e.deleted=0 AND e.history=0 "
                                      'AND NOT EXISTS (SELECT 1 FROM school_mail m WHERE m.event_id=e.id) ORDER BY f.at DESC,e.id DESC LIMIT 200', (since,))
                if r['account_id'] not in shared and not own_message(r, app.store.owner_user_ids, own)]
    work = {a['id'] for a in app.config.get('accounts', []) if graph.account_side(a) == 'work'}
    return [dict(r) for r in sorted(rows, key=lambda r: (header_address(json.loads(r['metadata'] or '{}').get('from')) not in close, r['account_id'] in work))[:RIDERS]]


def named(app, rows, along, ids):
    """What the first pass said: the mails it named wait to be read, and a rider it didn't name isn't asked about again."""
    shared, ids, at = {a['id'] for a in app.config.get('accounts', []) if a.get('shared')}, set(ids), now()
    keys = lambda found: [(r['id'], r['account_id'], r['occurred_at']) for r in found if r['kind'] == 'gmail.message' and r['account_id'] not in shared]
    wait = keys(r for r in [*rows, *along] if r['id'] in ids)
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        school_days.mark(db, wait, school_days.WAIT, at)
        school_days.mark(db, keys(r for r in along if r['id'] not in ids), school_days.NO, at)
    return len(wait)


def family(db, accounts):
    """What the owner and the Graph say of the owner's family, as lines: the people of their own life with what they are to them, and
    what the owner told, never what is Work. The model that reads the mail finds the child's name and class in it, if there."""
    people = []
    for r in db.execute("SELECT name,info FROM graph_nodes WHERE kind='person' AND json_extract(info,'$.side')='personal'"):
        info = json.loads(r['info'] or '{}')
        if graph.own_life(info) and info.get('role'):
            people.append(short(f"{r['name']}: {info['role']}", FAMILY_MAX))
    names = {w.casefold() for p in people for w in p.partition(':')[0].split() if len(w) > 2}
    facts = [short(r['text'], FAMILY_MAX) for r in db.execute(
        "SELECT f.text,f.side,s.account_ids,s.area FROM facts f LEFT JOIN suggestions s ON s.id=f.suggestion_id WHERE f.removed_at IS NULL AND f.kind='fact' ORDER BY f.created_at DESC LIMIT 400")
        if (f_side(r, accounts)) != 'work']
    facts.sort(key=lambda x: not any(n in x.casefold() for n in names))
    return (people[:FAMILY_LINES // 2] + facts)[:FAMILY_LINES]


def f_side(row, accounts):
    return row['side'] or (suggestion_scope(row['account_ids'], accounts, row['area']) if row['account_ids'] else None)


def label(day):
    """'School closed', 'Daycare closes at 12:00', or what the activity is called."""
    if day['kind'] == 'activity':
        return day['what']
    if day['time']:
        at = locale_prefs.clock_text(dt.datetime.combine(dt.date.fromisoformat(day['start']), dt.time.fromisoformat(day['time'])))
        return {'daycare': i18n.t('Daycare closes at {}', at), 'club': i18n.t('Club closes at {}', at), 'camp': i18n.t('Camp closes at {}', at)}.get(day['place']) or i18n.t('School closes at {}', at)
    return {'daycare': i18n.t('Daycare closed'), 'club': i18n.t('Club closed'), 'camp': i18n.t('Camp closed')}.get(day['place']) or i18n.t('School closed')


def when(day):
    first, last = dt.date.fromisoformat(day['start']), dt.date.fromisoformat(day['end'])
    text = locale_prefs.span_text(first, last) if last > first else locale_prefs.day_text(first)
    return text + (' ' + locale_prefs.clock_text(dt.datetime.combine(first, dt.time.fromisoformat(day['time']))) if day['time'] and day['kind'] == 'activity' else '')


def said(day):
    """One line: 'School closed Fri, Jan 15 (Class 3B)'."""
    return f"{label(day)} {when(day)}" + (f" ({day['who']})" if day['who'] else '')


def clash(app, db, day, today):
    """The first work day of the owner's that a closing falls on, or None: no Work account, their work days, and not a day they are off
    (an out-of-office or a busy all-day event on their own calendar)."""
    if day['kind'] != 'closed' or not any(graph.account_side(a) == 'work' for a in app.config.get('accounts', [])):
        return None
    if day['time'] and day['time'] >= min(WORK_HOURS['end'], WORK_ENDS):
        return None
    at, last = max(dt.date.fromisoformat(day['start']), today), dt.date.fromisoformat(day['end'])
    off = days_off(db, app.config, at, last)
    while at <= last:
        if is_work_day(at) and at not in off:
            return at
        at += dt.timedelta(days=1)
    return None


def days_off(db, config, first, last):
    out = set()
    for r in db.execute("SELECT metadata FROM events WHERE kind='calendar.event' AND deleted=0 AND account_id IN (SELECT value FROM json_each(?)) AND occurred_at<? AND occurred_at>=?",
                        (json.dumps(calendar_busy.calendars(config)), (last + dt.timedelta(days=2)).isoformat(), (first - dt.timedelta(days=60)).isoformat())):
        meta = json.loads(r['metadata'] or '{}')
        away = meta.get('event_type') == 'outOfOffice' or meta.get('all_day') and calendar_busy.blocks(meta)
        if not away or not calendar_busy.mine(meta):
            continue
        begins, ends, whole = plan_todos.calendar_edit_times(meta)
        start, end = dt.date.fromisoformat(str(begins)[:10]), dt.date.fromisoformat(str(ends or begins)[:10])
        if not whole and end <= start:
            continue  # some hours out of the office
        day = max(start, first)
        while day <= min(end, last):
            out.add(day)
            day += dt.timedelta(days=1)
    return out


def step_of(app, day):
    """Adding it to a calendar of the owner's own life; None without one: it never goes in a Work calendar."""
    personal = {a['id'] for a in app.config.get('accounts', []) if graph.account_side(a) != 'work'}
    calendar = next((c for c in writable_calendars(app.config, told=True) if c['own'] and c['id'] in personal), None)
    if not calendar:
        return None
    change = {'kind': 'calendar', 'op': 'create', 'calendar': calendar['id'], 'title': label(day) + (f" ({day['who']})" if day['who'] else '')}
    if day['time']:
        start = dt.datetime.combine(dt.date.fromisoformat(day['start']), dt.time.fromisoformat(day['time']), local_tz())
        change.update(start=start.isoformat(), end=(start + calendar_writes.USUAL).isoformat())
    else:
        change.update(all_day=True, start=day['start'], end=day['end'])
    return next_actions.validate(change, app.config, [calendar['id']])


class SchoolDaysApp:
    ACTIONS = {}

    def school_read_step(self, every=READ_SECONDS):
        """About every ten minutes: the named mails waiting are read in one call, MAILS_DAY a day. True when one started."""
        if not on(self.config) or time.monotonic() - self.__dict__.get('school_read_at', -every) < every:
            return False
        self.school_read_at = time.monotonic()
        thread = self.__dict__.get('_school_read_thread')
        if thread and thread.is_alive():
            return False
        mails, model = self.school_waiting(), reader(self)
        if not mails or not model or self.background_pause(job='school-days'):
            return False
        self.background_started()
        self._school_read_thread = threading.Thread(target=self.school_read, args=(mails, model), name='school-days', daemon=True)
        self._school_read_thread.start()
        return True

    def school_waiting(self):
        """The mails for the next call, oldest first."""
        midnight = clock().astimezone(local_tz()).replace(hour=0, minute=0, second=0, microsecond=0).astimezone(dt.timezone.utc).isoformat()
        with self.store.connect() as db:
            room = MAILS_DAY - school_days.read_since(db, midnight)
            wait = model_reply.waiting(self, 'school-days')
            rows = [] if room <= 0 or wait.resting() else [r for r in school_days.of_state(db, school_days.WAIT, 50) if not wait.spent(r['event_id'])][:room]
        return [{'id': r['event_id'], 'sent': calendar_busy.moment(r['occurred_at']).astimezone(local_tz()), 'sender': str(json.loads(r['metadata'] or '{}').get('from') or ''),
                 'title': r['title'] or '', 'text': unquoted(r['body'] or '', r['title'] or '')[:TEXT_MAX]} for r in reversed(rows)]

    def school_read(self, mails, model):
        """One call over these mails and what it says kept. Returns how many days it gave, None without an answer."""
        today = clock().astimezone(local_tz()).date().isoformat()
        with self.store.connect() as db:
            known = family(db, self.config.get('accounts', []))
            noted = school_days.standing(db, today)
        text = school_days_prompt(mails, known, noted, i18n.written_in())
        try:
            ask = self.__dict__.get('school_days_model')  # tests and the sandbox: (prompt) -> reply
            if ask:
                reply = ask(text)
            else:
                import model_service
                reply = model_service.run(self.config, text, model, timeout=TURN_SECONDS, purpose='school_days')
        except Exception as error:  # noqa: BLE001 - no answer now: the mails wait for the next round
            LOG.warning('school days error=%s', type(error).__name__)
            if not model_reply.tried(error):
                model_reply.waiting(self, 'school-days').failed([m['id'] for m in mails], error)
                return None
            reply = ''  # it ran and gave no answer: a try, like one that can't be read
        found = school_days.parse(reply, mails, known, noted)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            school_days.keep(db, mails, found, now())
        count = sum(map(len, found[0].values())) if found else None
        LOG.info('school days mails=%d days=%s gone=%s', len(mails), count, len(found[1]) if found else None)
        self.school_todos_at = float('-inf')
        return count

    def school_todo_step(self, every=TODO_SECONDS):
        """About every quarter hour, plain code: the to-dos of the days that stand; one whose day moved or was called off closes by itself."""
        if not on(self.config) or time.monotonic() - self.__dict__.get('school_todos_at', float('-inf')) < every:
            return []
        self.school_todos_at = time.monotonic()
        return self.school_todos()

    def school_todos(self):
        today, made = clock().astimezone(local_tz()).date(), []
        soon = (today + dt.timedelta(days=TODO_DAYS)).isoformat()
        with self.store.connect() as db:
            days = school_days.standing(db, today.isoformat())
            wanted = {f"{KEY}{d['id']}:{d['start']}" for d in days}
            kept = db.execute("SELECT id,dedupe_key,status FROM suggestions WHERE dedupe_key>='school-day:' AND dedupe_key<'school-day;'").fetchall()
            had = {r['dedupe_key'] for r in kept}
            off = [r['id'] for r in kept if r['dedupe_key'] not in wanted and r['status'] in todo_states.OPEN]
            plans = []
            for d in days:
                needs = [n for n in d['needs'] if not n['by'] or n['by'] >= today.isoformat()]
                first = min([d['start'], *(n['by'] for n in needs if n['by'])])
                if f"{KEY}{d['id']}:{d['start']}" in had or first > soon or d['start'] < today.isoformat():
                    continue
                on_work_day = clash(self, db, d, today)
                if not needs and not on_work_day:
                    continue
                if db.execute('SELECT 1 FROM events WHERE id=? AND analyzed_version<version', (d['event_id'],)).fetchone():
                    continue  # the review reads that mail first: its own to-do on it is the one
                mails = {d['event_id'], int(str(d['id']).partition('-')[0])}
                if db.execute("SELECT 1 FROM suggestions s, json_each(s.event_ids) j WHERE j.value IN (SELECT value FROM json_each(?)) AND s.dedupe_key NOT LIKE 'school-day:%'", (json.dumps(sorted(mails)),)).fetchone():
                    continue
                if plan_todos.in_calendar(db, self.config, {'day': d['start'], 'time': d['time'], 'what': d['what'], 'where': d['who']}, [d['what'], label(d)], local_tz()):
                    continue
                plans.append((d, needs, on_work_day))
        if off:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for sid in off:
                    self.store.clash_gone(db, sid, 'off', kind='school', reason=i18n.t('The day changed or was called off'))
        for d, needs, work_day in plans:
            made.append(self.school_todo(d, needs, work_day))
        return [sid for sid in made if sid]

    def school_todo(self, day, needs, work_day):
        """One day's to-do: what to do and when. Its step, for a closing that needs nothing else, adds it to a personal calendar."""
        line = said(day)
        if len(needs) == 1:
            title, parts = f"{needs[0]['what']}: {line}", []
        else:
            title, parts = line, [f"- {n['what']}" + (' (' + i18n.t('by {} (a day)', locale_prefs.day_text(dt.date.fromisoformat(n['by']))) + ')' if n['by'] else '') for n in needs]
        body = [f"**{plan_todos.long_day_text(dt.date.fromisoformat(day['start']))}:** {label(day)}" + (f" ({day['who']})" if day['who'] else '') + '.']
        if work_day:
            body.append(i18n.t('{} is a work day for you.', locale_prefs.day_text(work_day)) if day['end'] != day['start'] else i18n.t('That is a work day for you.'))
        due = min([n['by'] for n in needs if n['by']] or [day['start']])
        ends = f"{day['start']}T{day['time']}" if day['time'] else day['start']
        saved = self.store.suggest(f"{KEY}{day['id']}:{day['start']}", short(title, 89), (' '.join(body) + ('\n\n' + '\n'.join(parts) if parts else ''))[:700],
                                   list(dict.fromkeys([day['event_id'], int(str(day['id']).partition('-')[0])])), personal=True, due=due, expires_at=ends, expires_what=short(label(day), 80))
        if saved.get('duplicate'):
            return None
        action = None if needs else step_of(self, day)
        if action:
            self.store.code_draft(saved['id'], action)
        return saved['id']

    def school_standing(self):
        """The days for the line, the morning summary and the spoken brief, as they stand now."""
        if not on(self.config):
            return []
        today = clock().astimezone(local_tz()).date()
        with self.store.connect() as db:
            days = school_days.standing(db, today.isoformat())
            return school_days.ahead(days, today, trip_line.hidden(db)) if days else []

    def school_soon(self, local):
        """Those of today and tomorrow, for the morning summary and the spoken brief."""
        today, tomorrow = local.date().isoformat(), (local.date() + dt.timedelta(days=1)).isoformat()
        return [{'id': school_days.node(d), 'title': said(d), 'account': d['account_id']} for d in self.school_standing() if d['start'] <= tomorrow and d['end'] >= today]

    def school_line_view(self):
        """The status's `school`: always Personal, so never on a Work page."""
        days = self.school_standing()
        if not days:
            return []
        with self.store.connect() as db:
            titles = {r['id']: r['title'] for r in db.execute('SELECT id,title FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([d['event_id'] for d in days]),))}
        return [{'id': school_days.node(d), 'area': 'personal', 'event_id': d['event_id'], 'title': titles.get(d['event_id'], ''), 'says': label(d), 'when': when(d),
                 **{k: d[k] for k in ('who', 'start', 'end')}} for d in days]
