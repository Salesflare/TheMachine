"""What the owner agreed in a chat, offered for their calendar: one to-do per plan with one step, Add to calendar, ready without a run
or a model. The batched review gives the entries (machine/meetings/chat_plans.py), plain code checks them, a second time on the day
(plan_days.py). Flag chat_plans, and only while reviews run on a model that met the bar of evals/chat-plans (PASSED).

Nothing is written by itself: the step is an ordinary calendar change (machine/sending/calendar_writes.py), the owner's own press.
The to-do says the day in words beside the message it came from, so a wrong one is easy to see. On Included AI two models find the
plans together (plan_look.py); where a chat's words can mean two days, its to-do asks which one, and the answer writes the step (picked).

Once: the to-do's key names the chat, the day and the time, and a to-do is never made twice for a key, whatever became of the first; the
same moment agreed in another chat is the same plan. None when a calendar already has it. An open one the owner did nothing on closes by
itself when the plan is called off or moved, or a calendar has it (step), and any once its moment passed (expires_at).
No table: the key has the day offered, and the step pressed or the event it made the day kept (days), so how often a day is wrong
can be read off any Machine: plan_step logs the counts once a day, never a text."""
import datetime as dt
import hashlib
import json
import re
import time

import i18n
import models
import next_actions
from machine import feature_flags, reactions, todo_states
from machine.app import plan_days
from machine.config import LOG
from machine.graph import core as graph
from machine.meetings import calendar_busy, chat_plans
from machine.sending import calendar_writes
from machine.sources.calendar import calendar_edit_times, calendar_write_events
from machine.sources.connectors import writable_calendars
from machine.store.conversation import CONTEXT_KEYS, conversation_ids
from machine.store.review import own_message
from machine.talk_question import long_day_text
from timeutil import local_tz, now

KEY = 'chat-plan:'
PASSED = ('gpt-6.2-sol',)  # the models that met the bar in evals/chat-plans/README.md; None: any, for the evals themselves
CHATS = tuple(k for k in CONTEXT_KEYS if k != 'gmail.message')
BACK, SPAN = 30, dt.timedelta(days=7)  # what is read of a chat before the message that settles it
NEAR = dt.timedelta(hours=1)  # an event this close that shares a word is the plan
CHECK_SECONDS = 900
QUOTE_MAX = 160
RAW_NAME = re.compile(r'[^\W\d_]{0,80}[\d+@][\w@.+:-]{0,200}|[A-Z0-9]{8,200}')  # an address, a number or an app's own id, never a person's name


def passed(model):
    return PASSED is None or str(model or '').rpartition('/')[2] in PASSED


def on(app, model=None):
    """model: the review's own, else the main one."""
    return feature_flags.on(app.config, 'chat_plans') and (PASSED is None or passed(model or models.main_model(app.config)))


def _meta(row):
    return row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'] or '{}')


def chat_key(row):
    return hashlib.sha256(json.dumps([row['account_id'], row['kind'], str(_meta(row)[CONTEXT_KEYS[row['kind']]])]).encode()).hexdigest()[:12]


def chat(db, row, owner_ids, tz):
    """The chat up to a message as chat_plans.checked takes it, oldest first; names: what its people are called. A reaction is no message of
    its own: it is on the one it reacts to (reacted, the last of each person), so its text is never quoted and never says who agreed."""
    before = [r['id'] for r in conversation_ids(db, row, 'before')[:BACK * 2]]
    out, put = [], {}
    for r in db.execute('SELECT id,kind,occurred_at,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at,id',
                        (json.dumps([*before, row['id']]),)):
        at, meta = calendar_busy.moment(r['occurred_at']), _meta(r)
        if r['kind'] != row['kind'] or not at or at < calendar_busy.moment(row['occurred_at']) - SPAN:
            continue
        owner = bool(own_message(r, owner_ids))
        name = str(meta.get('sender_display') or meta.get('from') or '')
        who = 'owner' if owner else str(meta.get('sender_id') or meta.get('user_id') or name or meta.get('chat_name') or '')
        if found := reactions.of(r['kind'], meta, r['body']):
            put.setdefault(found['to'], {})[who] = {'who': who, 'owner': owner, 'name': '' if owner else name, 'emoji': found['emoji']}
            continue
        out.append({'id': r['id'], 'at': at.astimezone(tz), 'who': who, 'owner': owner, 'text': r['body'] or '', 'name': '' if owner else name or str(meta.get('chat_name') or ''),
                    'key': reactions.key_of(meta)})
    return [{**m, 'reacted': [x for x in put.get(m['key'], {}).values() if x['emoji']] if m['key'] else []} for m in out[-BACK - 1:]]


def key(chat_id, plan):
    return f"{KEY}{chat_id}:{plan['day']}T{plan['time'] or ''}"


def kept(db):
    """[(to-do id, its chat, its day, its time or None, its status)] of every plan ever offered."""
    out = []
    for r in db.execute("SELECT id,dedupe_key,status FROM suggestions WHERE dedupe_key>='chat-plan:' AND dedupe_key<'chat-plan;'"):
        _, chat_id, when = r['dedupe_key'].split(':', 2)
        day, _, clock = when.partition('T')
        out.append((r['id'], chat_id, day, clock.partition('#')[0] or None, r['status']))  # '#': a change of an event it made (plan_later.py)
    return out


def _words(*texts):
    return {w for text in texts for w in re.findall(r'\w+', str(text or '').casefold()) if len(w) > 3 or not w.isascii()}


def in_calendar(db, config, plan, names, tz, ahead=None):
    """Whether a calendar here has the plan: something that starts within the hour and shares a word with it, or starts at that very time
    on the owner's own (not one that repeats: that is another matter); without a time, something that day naming one of its people. ahead: what was read live
    of a day past what is stored (calendar_ahead.Found)."""
    first = dt.datetime.combine(dt.date.fromisoformat(plan['day']), dt.time(), tz)
    start = plan['time'] and dt.datetime.combine(first.date(), dt.time.fromisoformat(plan['time']), tz)
    accounts = [a['id'] for a in config.get('accounts', []) if 'calendar' in str(a.get('service'))]
    people, words = _words(*names), _words(plan['what'], plan['where'], *names)
    for r in [*(ahead.unstored() if ahead else ()), *db.execute("SELECT account_id,title,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 "
                        'AND +account_id IN (SELECT value FROM json_each(?)) AND occurred_at>=? AND occurred_at<?',
                        (json.dumps(accounts), *(x.astimezone(dt.timezone.utc).isoformat() for x in (first - dt.timedelta(days=1), first + dt.timedelta(days=2)))))]:
        meta = r['metadata'] if isinstance(r['metadata'], dict) else _meta(r)
        mine = calendar_busy.mine(meta)
        if meta.get('status') == 'cancelled' or not mine and meta.get('access') != 'shared_read_only':
            continue
        begins, _, all_day = calendar_edit_times(meta)
        said = _words(r['title'], meta.get('location'), *(a.get('displayName') for a in meta.get('attendees') or () if isinstance(a, dict)))
        at = None if all_day else calendar_busy.moment(begins) or calendar_busy.moment(r['occurred_at'])
        day = str(begins)[:10] if all_day else at and at.astimezone(tz).date().isoformat()
        if start and at:
            if abs(at - start) <= NEAR and said & words or at == start and mine and not meta.get('recurring_event_id'):
                return True
        elif day == plan['day'] and said & (words if start else people):
            return True
    return False


def changed_already(db, action):
    """Whether the event is what this change makes of it by now: the owner did it in their calendar."""
    now = calendar_write_events(db, [action['event']]).get(action['event'])
    if not now:
        return False
    same = lambda a, b: a == b or 'T' in str(a) and 'T' in str(b) and calendar_busy.moment(a) == calendar_busy.moment(b)  # noqa: E731
    place = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (action['event'],)).fetchone()[0]).get('location') or ''
    return same(now['start'], action.get('start', now['start'])) and place == action.get('location', place)


def moment_now(current=None):
    """(the owner's zone, the moment now in it)."""
    tz = local_tz()
    return tz, (current or dt.datetime.fromisoformat(now())).astimezone(tz)


def own_chat(app, db, event_id, batch):
    """The message of its batch an entry names, in a chat of the owner's own; else None."""
    row = db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id=? AND deleted=0', (int(event_id),)).fetchone() \
        if str(event_id).isdigit() and int(event_id) in batch else None
    shared = {a['id'] for a in app.config.get('accounts', []) if a.get('shared')}
    return row if row and row['kind'] in CHATS and row['account_id'] not in shared and _meta(row).get(CONTEXT_KEYS[row['kind']]) else None


def with_whom(row, messages, does=None):
    """What a plan is called: what they do, in the chat's own words, with the other person, or in a group by its name."""
    others = {m['name'] for m in messages if not m['owner'] and m['name'] and not RAW_NAME.fullmatch(m['name'])}
    name = (next(iter(others)) if len(others) == 1 else str(_meta(row).get('chat_name') or ''))[:60]
    name = '' if RAW_NAME.fullmatch(name) else name
    does = does and does[0].upper() + does[1:]
    if does:
        return i18n.t('{} with {}', does, name) if name and name.casefold() not in does.casefold() else does
    return i18n.t('Plan with {}', name) if name else i18n.t('Plan from a chat')


def said_in(plan, messages):
    """The message to show beside the day: of those the model quoted, else of the chat's, the newest that names that day, else one that
    says a time; else what was said just before the owner's last word."""
    if plan.get('said_id'):
        return next(m for m in messages if m['id'] == plan['said_id'])
    quoted = plan['asked_id'] != plan['event_id'] and [m for m in messages if m['id'] in (plan['event_id'], plan['asked_id'])]
    on = dt.date.fromisoformat(plan['day'])
    said = [(plan_days.names(m['text'], m['at'].date(), on), n) for n, m in enumerate(quoted or messages)]
    if max(said)[0]:
        return (quoted or messages)[max(said)[1]]
    if quoted:
        return quoted[0]
    last = max((n for n, m in enumerate(messages) if m['owner']), default=len(messages))  # none: they only put an emoji on one
    return next((m for m in reversed(messages[:last]) if not m['owner']), messages[min(last, len(messages) - 1)])


def told(plan, messages):
    """What was said, the sentence that names the day, and the one that settled the time when that is another message: short enough to stand
    beside that day without Show more, on a phone too. Who said it is in the to-do's source line."""
    first, on = said_in(plan, messages), dt.date.fromisoformat(plan['day'])
    found = [first, *(m for m in messages if m['id'] == plan.get('time_id') and m['id'] != first['id'])]
    most, out = QUOTE_MAX // len(found), []
    for m in found:
        parts = [' '.join(x.split()) for x in plan_days.SENTENCES.split(m['text']) if x.strip()] or [m['text']]
        words = max(parts, key=lambda x: (plan_days.names(x, m['at'].date(), on), any(c.isdigit() for c in x), len(x)))
        out.append('“' + (words if len(words) <= most else words[:most].rsplit(' ', 1)[0] + '…') + '”')
    return ' '.join(out)


def dated(day, words):
    return f'**{long_day_text(day)}:** {words}'


def at_work(app, row):
    return graph.account_side(next((a for a in app.config.get('accounts', []) if a['id'] == row['account_id']), {})) == 'work'


def step_of(app, plan, account_id, tz):
    """The calendar change, on a calendar of the chat's own side when there is one; None without a calendar that can be changed."""
    sides = {a['id']: graph.account_side(a) for a in app.config.get('accounts', [])}
    able = [c for c in writable_calendars(app.config, told=True) if c['own']]
    if not able:
        return None
    calendar = next((c for c in able if sides.get(c['id']) == sides.get(account_id)), able[0])
    change = {'kind': 'calendar', 'op': 'create', 'calendar': calendar['id'], 'title': plan['what'], **({'location': plan['where']} if plan['where'] else {})}
    if plan['time']:
        start = dt.datetime.combine(dt.date.fromisoformat(plan['day']), dt.time.fromisoformat(plan['time']), tz)
        change.update(start=start.isoformat(), end=(start + calendar_writes.USUAL).isoformat())
    else:
        change.update(all_day=True, start=plan['day'], end=plan['day'])
    return next_actions.validate(change, app.config, [calendar['id']])


def gone(app, found, why):
    reason = {'off': i18n.t('The plan was called off'), 'moved': i18n.t('The plan moved'), 'changed': i18n.t('The plan changed in the chat')}.get(why) or i18n.t('It is in the calendar already')
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        for suggestion_id in found:
            app.store.clash_gone(db, suggestion_id, why, kind='plan', reason=reason)


def offer(app, plan, row, messages, tz, beside=False):
    """The plan's to-do, or None: offered before, in a calendar already, or no calendar to add it to. beside: that day has a plan without
    a time too, which is another one."""
    chat_id = chat_key(row)
    plan = {**plan, 'what': plan['what'] or with_whom(row, messages, plan.get('does'))}
    days = plan.get('either') or [plan['day']]
    ahead = {day: app.calendar_ahead(*(dt.datetime.combine(dt.date.fromisoformat(day) + dt.timedelta(days=n), dt.time(), tz) for n in (-1, 2))) for day in days}
    with app.store.connect() as db:
        that_day = [k for k in kept(db) if k[2] in days]
        if any(in_calendar(db, app.config, {**plan, 'day': day}, [m['name'] for m in messages], tz, ahead[day]) for day in days):
            return None
    if any(clock == plan['time'] if plan['time'] else c == chat_id for _, c, _, clock, _ in that_day):
        return None
    vague = [] if beside else [sid for sid, c, _, clock, status in that_day if c == chat_id and not clock]
    if any(k[0] in vague and k[4] not in todo_states.OPEN_NOT_SNOOZED for k in that_day):
        return None  # the owner had their say on that plan before its time was known
    action = step_of(app, plan, row['account_id'], tz)
    if not action:
        return None
    start = f"{days[-1]}T{plan['time']}" if plan['time'] else days[-1]
    words = told(plan, messages)
    evidence = list(dict.fromkeys([plan['event_id'], said_in(plan, messages)['id'] if plan['asked_id'] == plan['event_id'] else plan['asked_id']]))
    saved = app.store.suggest(key(chat_id, plan), chat_plans.short(i18n.t('Add to your calendar: {}', plan['what'])), words if len(days) > 1 else dated(dt.date.fromisoformat(plan['day']), words), evidence,
                              work=at_work(app, row),
                              quiet=True, expires_at=start, expires_what=plan['what'][:80])
    if saved.get('duplicate'):
        return None
    if len(days) > 1:
        which = i18n.t('Which day did you agree on?')
        app.store.code_ask(saved['id'], which, [{'question': which, 'options': [long_day_text(dt.date.fromisoformat(day)) for day in days]}])
    else:
        if plan.get('open'):  # on the step, as what the chat says later is: that takes its place, and so does their own edit
            action = {**action, 'later': {'event_id': plan['event_id'], 'suggested': False, 'line': i18n.t('Still open: “{}”', plan['open'])}}
        app.store.code_draft(saved['id'], action)
    if vague:
        gone(app, vague, 'moved')
    return saved['id']


def picked(app, suggestion_id, answer):
    """The owner's answer to which of the two days it is, as its step: no run and no model. None for any other answer or to-do, which a
    run takes as ever. Answered twice is answered once."""
    with app.store.connect() as db:
        row = db.execute("SELECT s.id,s.title,s.body,s.status,s.event_ids,p.questions FROM suggestions s JOIN preparations p ON p.suggestion_id=s.id "
                         "WHERE s.id=? AND s.dedupe_key LIKE 'chat-plan:%' AND p.decision_id LIKE 'code-ask:%'", (str(suggestion_id),)).fetchone()
        found = next((k for k in kept(db) if row and k[0] == row['id']), None)
        source = row and db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id=?', (json.loads(row['event_ids'])[0],)).fetchone()
        head = i18n.t('Add to your calendar: {}', '')
        what = source and (row['title'].removeprefix(head) if row['title'].startswith(head) else with_whom(source, chat(db, source, app.store.owner_user_ids, local_tz())))
    question = next(iter(json.loads(row['questions'] or '[]')), None) if row else None
    choice = ' '.join(str(answer or '').split()).removeprefix(question['question']).strip() if question else ''
    if not question or choice not in question['options'] or not source:
        return None
    if row['status'] != todo_states.PENDING:
        return {'id': row['id'], 'status': row['status'], 'duplicate': True}
    offered = dt.date.fromisoformat(found[2])  # the model's day, which is one of the two
    day = next(d for d in (offered + dt.timedelta(days=n) for n in (-1, 0, 1)) if long_day_text(d) == choice)
    action = step_of(app, {'day': day.isoformat(), 'time': found[3], 'what': what, 'where': None}, source['account_id'], local_tz())
    if not action:
        return None
    return app.store.code_draft(row['id'], action, dated(day, row['body']))


def days(db):
    """[{offered, time, kept, kept_time, status}] of every plan: the day it was offered for and the day it has now, on the event it made
    or, before that is read back, in the step that was pressed. kept: None when it was not added. No text of any chat."""
    out = []
    for sid, _, day, clock, status in kept(db):
        job = db.execute("SELECT payload,message_id FROM action_jobs WHERE suggestion_id=? AND status='sent' ORDER BY updated_at DESC LIMIT 1", (sid,)).fetchone()
        start = json.loads(job['payload']).get('start') if job else None
        event = job and db.execute("SELECT metadata FROM events WHERE kind='calendar.event' AND source_id=? AND deleted=0", (str(job['message_id']).partition(':')[2],)).fetchone()
        start = event and calendar_edit_times(_meta(event))[0] or start
        at = calendar_busy.moment(start) if start and 'T' in str(start) else None
        out.append({'offered': day, 'time': clock, 'kept': at.astimezone(local_tz()).date().isoformat() if at else start,
                    'kept_time': at.astimezone(local_tz()).strftime('%H:%M') if at else None, 'status': status})
    return out


def keep(app, entries, batch, current=None, settled=lambda *a: False):
    """The `plans` of a review's answer: the ids of the to-dos made. Only for messages of its batch, in a chat of the owner's own.
    settled: whether a plan is one offered before, at the time it has now (plan_later.settled)."""
    (tz, current), counts, made = moment_now(current), {}, []
    chats = {}
    with app.store.connect() as db:
        for entry in entries:
            if not (row := own_chat(app, db, entry.get('event_id'), batch)):
                counts['message'] = counts.get('message', 0) + 1
                continue
            found = chats.setdefault(chat_key(row), {'row': row, 'plans': []})
            messages = chat(db, row, app.store.owner_user_ids, tz)
            later = [m for last in batch_after(db, row, batch) for m in chat(db, last, app.store.owner_user_ids, tz)]
            messages = sorted({m['id']: m for m in [*messages, *later]}.values(), key=lambda m: (m['at'], m['id']))  # as later has it: with the reactions since
            plan, why = chat_plans.checked(entry, messages, current)
            if plan and not plan.get('off') and not (plan := plan_days.fits(plan, messages)):
                why = 'day'
            if not plan:
                counts[why] = counts.get(why, 0) + 1
                continue
            if not plan.get('off') and not chat_plans.says(plan['where'], ' '.join(m['text'] for m in messages)):
                plan['where'] = None  # "your place": the model's words, not theirs
            found['plans'].append(plan)
            found['messages'] = messages
        open_ones = [k for k in kept(db) if k[4] in todo_states.OPEN_NOT_SNOOZED]
    for chat_id, found in chats.items():
        for plan in found['plans']:
            if plan['was'] == plan.get('day') and settled(app, chat_id, plan, None, found['messages'], found['row'], current):
                continue  # another hour that day
            if plan['was']:
                gone(app, [sid for sid, c, day, clock, _ in open_ones if c == chat_id and day == plan['was'] and (plan.get('off') or clock != plan['time'] or day != plan['day'])],
                     'off' if plan.get('off') else 'moved')
        for plan in chat_plans.current(found['plans']):
            if settled(app, chat_id, plan, (), found['messages'], found['row'], current):
                continue
            if sid := offer(app, plan, found['row'], found['messages'], tz):
                made.append(sid)
    if counts or made:
        LOG.info('chat plans offered=%d left_out=%s', len(made), counts)
    return made


def batch_after(db, row, batch):
    """The last message of this chat in the batch after this one: the yes may come after the message an entry names."""
    after = [r['id'] for r in conversation_ids(db, row, 'after') if r['id'] in batch]
    return db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id=? AND kind=?', (after[-1], row['kind'])).fetchall() if after else []


class PlanTodosApp:
    ACTIONS = {}

    def plan_step(self, every=CHECK_SECONDS):
        """About every quarter hour: an open one whose plan a calendar has by now closes by itself."""
        if time.monotonic() - self.__dict__.get('plans_swept', -every) < every:
            return
        self.plans_swept = time.monotonic()
        tz, has = local_tz(), []
        with self.store.connect() as db:
            self.plan_days_told(db)
            for sid, _, day, clock, status in kept(db):
                if status not in todo_states.OPEN_NOT_SNOOZED:
                    continue
                row = db.execute('SELECT event_ids,next_action FROM suggestions WHERE id=?', (sid,)).fetchone()
                action = next(iter(next_actions.actions(json.loads(row['next_action'] or 'null'))), {})
                names = [m['name'] for r in db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (row['event_ids'],)).fetchall()
                         for m in chat(db, r, self.store.owner_user_ids, tz)]
                if action.get('op') == 'update':
                    if changed_already(db, action):
                        has.append(sid)
                    continue
                if in_calendar(db, self.config, {'day': day, 'time': clock, 'what': action.get('title'), 'where': action.get('location')}, names, tz):
                    has.append(sid)
        if has:
            gone(self, has, 'calendar')

    def plan_days_told(self, db):
        """Once a day, how the days offered turned out, as counts: the real error rate, read from the log."""
        today = now()[:10]
        if self.__dict__.get('plan_days_on') == today:
            return
        self.plan_days_on = today
        found = days(db)
        if found:
            added = [d for d in found if d['kept']]
            LOG.info('chat plans offered=%d added=%d other_day=%d other_time=%d not_needed=%d', len(found), len(added), sum(d['kept'] != d['offered'] for d in added),
                     sum(d['kept'] == d['offered'] and d['time'] != d['kept_time'] for d in added), sum(d['status'] == 'rejected' for d in found))
