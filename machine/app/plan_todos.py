"""What the owner agreed in a chat, offered for their calendar: one to-do per plan with one step, Add to calendar, ready without a run
or a model. The batched review gives the entries (machine/meetings/chat_plans.py), plain code checks them, a second time on the day
(plan_days.py). Flag chat_plans, and only while reviews run on a model that met the bar of evals/chat-plans (PASSED).

Nothing is written by itself: the step is an ordinary calendar change (machine/sending/calendar_writes.py), the owner's own press.
Once: the to-do's key names the chat, the day and the time, and a to-do is never made twice for a key, whatever became of the first; the
same moment agreed in another chat is the same plan. None when a calendar already has it. An open one the owner did nothing on closes by
itself when the plan is called off or moved, or a calendar has it (step), and any once its moment passed (expires_at).
No table: the key says it all."""
import datetime as dt
import hashlib
import json
import re
import time

import i18n
import models
import next_actions
from machine import feature_flags, todo_states
from machine.app import plan_days
from machine.config import LOG
from machine.graph import core as graph
from machine.meetings import calendar_busy, chat_plans
from machine.sources.calendar import calendar_edit_times
from machine.sources.connectors import writable_calendars
from machine.store.conversation import CONTEXT_KEYS, conversation_ids
from machine.store.review import own_message
from timeutil import local_tz, now

KEY = 'chat-plan:'
PASSED = ('gpt-6.2-sol',)  # the models that met the bar in evals/chat-plans/README.md; None: any, for the evals themselves
CHATS = tuple(k for k in CONTEXT_KEYS if k != 'gmail.message')
BACK, SPAN = 30, dt.timedelta(days=7)  # what is read of a chat before the message that settles it
LONG = dt.timedelta(hours=1)  # nobody says when it ends
NEAR = dt.timedelta(hours=1)  # an event this close that shares a word is the plan
CHECK_SECONDS = 900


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
    """The chat up to a message as chat_plans.checked takes it, oldest first; names: what its people are called."""
    before = [r['id'] for r in conversation_ids(db, row, 'before')[:BACK]]
    out = []
    for r in db.execute('SELECT id,kind,occurred_at,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at,id',
                        (json.dumps([*before, row['id']]),)):
        at, meta = calendar_busy.moment(r['occurred_at']), _meta(r)
        if r['kind'] != row['kind'] or not at or at < calendar_busy.moment(row['occurred_at']) - SPAN:
            continue
        owner = bool(own_message(r, owner_ids))
        name = str(meta.get('sender_display') or meta.get('from') or '')
        out.append({'id': r['id'], 'at': at.astimezone(tz), 'who': 'owner' if owner else str(meta.get('sender_id') or meta.get('user_id') or name or meta.get('chat_name') or ''),
                    'owner': owner, 'text': r['body'] or '', 'name': '' if owner else name or str(meta.get('chat_name') or '')})
    return out


def key(chat_id, plan):
    return f"{KEY}{chat_id}:{plan['day']}T{plan['time'] or ''}"


def kept(db):
    """[(to-do id, its chat, its day, its time or None, its status)] of every plan ever offered."""
    out = []
    for r in db.execute("SELECT id,dedupe_key,status FROM suggestions WHERE dedupe_key>='chat-plan:' AND dedupe_key<'chat-plan;'"):
        _, chat_id, when = r['dedupe_key'].split(':', 2)
        day, _, clock = when.partition('T')
        out.append((r['id'], chat_id, day, clock or None, r['status']))
    return out


def _words(*texts):
    return {w for text in texts for w in re.findall(r'\w+', str(text or '').casefold()) if len(w) > 3 or not w.isascii()}


def in_calendar(db, config, plan, names, tz):
    """Whether a calendar here has the plan: something that starts within the hour and shares a word with it, or starts at that very time
    on the owner's own (not one that repeats: that is another matter); without a time, something that day naming one of its people."""
    first = dt.datetime.combine(dt.date.fromisoformat(plan['day']), dt.time(), tz)
    start = plan['time'] and dt.datetime.combine(first.date(), dt.time.fromisoformat(plan['time']), tz)
    accounts = [a['id'] for a in config.get('accounts', []) if 'calendar' in str(a.get('service'))]
    people, words = _words(*names), _words(plan['what'], plan['where'], *names)
    for r in db.execute("SELECT account_id,title,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 "
                        'AND +account_id IN (SELECT value FROM json_each(?)) AND occurred_at>=? AND occurred_at<?',
                        (json.dumps(accounts), *(x.astimezone(dt.timezone.utc).isoformat() for x in (first - dt.timedelta(days=1), first + dt.timedelta(days=2))))):
        meta = _meta(r)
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
        change.update(start=start.isoformat(), end=(start + LONG).isoformat())
    else:
        change.update(all_day=True, start=plan['day'], end=plan['day'])
    return next_actions.validate(change, app.config, [calendar['id']])


def gone(app, found, why):
    reason = {'off': i18n.t('The plan was called off'), 'moved': i18n.t('The plan moved')}.get(why) or i18n.t('It is in the calendar already')
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        for suggestion_id in found:
            app.store.clash_gone(db, suggestion_id, why, kind='plan', reason=reason)


def offer(app, plan, row, messages, tz):
    """The plan's to-do, or None: offered before, in a calendar already, or no calendar to add it to."""
    chat_id = chat_key(row)
    with app.store.connect() as db:
        that_day = [k for k in kept(db) if k[2] == plan['day']]
        if in_calendar(db, app.config, plan, [m['name'] for m in messages], tz):
            return None
    if any(clock == plan['time'] or c == chat_id and not plan['time'] for _, c, _, clock, _ in that_day):
        return None
    vague = [sid for sid, c, _, clock, status in that_day if c == chat_id and not clock]
    if any(k[0] in vague and k[4] not in todo_states.OPEN_NOT_SNOOZED for k in that_day):
        return None  # the owner had their say on that plan before its time was known
    action = step_of(app, plan, row['account_id'], tz)
    if not action:
        return None
    start = f"{plan['day']}T{plan['time']}" if plan['time'] else plan['day']
    body = i18n.t('Agreed in a chat. No end was said, so it takes an hour.') if plan['time'] else i18n.t('Agreed in a chat. No time was said, so it is for the whole day.')
    saved = app.store.suggest(key(chat_id, plan), i18n.t('Add to your calendar: {}', plan['what'])[:90], body, [plan['event_id'], *([plan['asked_id']] if plan['asked_id'] != plan['event_id'] else [])],
                              work=graph.account_side(next((a for a in app.config.get('accounts', []) if a['id'] == row['account_id']), {})) == 'work',
                              quiet=True, expires_at=start, expires_what=plan['what'][:80])
    if saved.get('duplicate'):
        return None
    app.store.code_draft(saved['id'], action)
    if vague:
        gone(app, vague, 'moved')
    return saved['id']


def keep(app, entries, batch, current=None):
    """The `plans` of a review's answer: the ids of the to-dos made. Only for messages of its batch, in a chat of the owner's own."""
    tz, counts, made = local_tz(), {}, []
    current = (current or dt.datetime.fromisoformat(now())).astimezone(tz)
    shared = {a['id'] for a in app.config.get('accounts', []) if a.get('shared')}
    chats = {}
    with app.store.connect() as db:
        for entry in entries:
            event_id = entry.get('event_id')
            row = db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id=? AND deleted=0', (int(event_id),)).fetchone() \
                if str(event_id).isdigit() and int(event_id) in batch else None
            if not row or row['kind'] not in CHATS or row['account_id'] in shared or not _meta(row).get(CONTEXT_KEYS[row['kind']]):
                counts['message'] = counts.get('message', 0) + 1
                continue
            found = chats.setdefault(chat_key(row), {'row': row, 'plans': []})
            messages = chat(db, row, app.store.owner_user_ids, tz)
            messages += [m for later in batch_after(db, row, batch) for m in chat(db, later, app.store.owner_user_ids, tz) if m['id'] not in {x['id'] for x in messages}]
            messages.sort(key=lambda m: (m['at'], m['id']))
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
            if plan['was']:
                gone(app, [sid for sid, c, day, clock, _ in open_ones if c == chat_id and day == plan['was'] and (plan.get('off') or clock != plan['time'] or day != plan['day'])],
                     'off' if plan.get('off') else 'moved')
        for plan in chat_plans.current(found['plans']):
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
            for sid, _, day, clock, status in kept(db):
                if status not in todo_states.OPEN_NOT_SNOOZED:
                    continue
                row = db.execute('SELECT event_ids,next_action FROM suggestions WHERE id=?', (sid,)).fetchone()
                action = next(iter(next_actions.actions(json.loads(row['next_action'] or 'null'))), {})
                names = [m['name'] for r in db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (row['event_ids'],)).fetchall()
                         for m in chat(db, r, self.store.owner_user_ids, tz)]
                if in_calendar(db, self.config, {'day': day, 'time': clock, 'what': action.get('title'), 'where': action.get('location')}, names, tz):
                    has.append(sid)
        if has:
            gone(self, has, 'calendar')
