"""Plans agreed in a chat on Included AI (flag chat_plans): its small review model misses a third of them, so the review only names the
chats that may hold one (chat_plans.LOOSE) and the better model reads each of those once, a short question of its own
(machine/prompts/plan_look.py). Measured together in evals/chat-plans: 74 of 75 found, one on a wrong day.

What it says counts only when the owner wrote in that chat too and the day is still ahead. It gives the day, the time and what they
will do, which counts only in words of the chat. Every plan of the chat has its own to-do: one closes only when the answer says that day and
time no longer hold (closed), so two plans in a chat never close each other.
"In 8 days" is a week from today in some languages, and it took 3 of 20 such ways to count a day too late: where the chat holds one and the
day is one of the two it can mean, the to-do asks which (either).

It counts as review work on Included AI's month. Nothing is named or asked while that month is at its step-down (ahead_budget.better_room).
It runs beside the review, never holding it up; what a restart interrupts is not asked again until that chat has a new message."""
import datetime as dt
import json
import re
import threading
import time

import chat_model
import model_service
import models
from machine import feature_flags, todo_states
from machine.app import plan_later, plan_todos
from machine.config import LOG
from machine.meetings import chat_plans
from machine.prompts.plan_look import plan_look_prompt
from machine.store import ahead_budget

NAMES, DECIDES = ('gpt-6-luna',), f'{models.INCLUDED}/gpt-6.1-terra'  # the pair evals/chat-plans measured
SECONDS = 60
DAY_MAX = 40  # chats asked about in a day, over twice a busy person's
TEXT_MAX = 1500
WHAT_MAX = 40
_WEEK = (r'(?:in|über|binnen)\s+(?:8|acht)\s+tagen|dans\s+(?:8|huit)\s+jours|aujourd.hui\s+en\s+huit|(?:over|binnen)\s+(?:8|acht)\s+dagen|'
         r'(?:tra|fra)\s+(?:8|otto)\s+giorni|oggi\s+a\s+otto|(?:en|dentro\s+de)\s+(?:8|ocho)\s+d[ií]as|hoy\s+en\s+ocho|(?:em|daqui\s+a)\s+(?:8|oito)\s+dias|hoje\s+a\s+oito')
_TWO = r'dans\s+(?:15|quinze)\s+jours|(?:tra|fra)\s+(?:15|quindici)\s+giorni|(?:en|dentro\s+de)\s+(?:15|quince)\s+d[ií]as|(?:em|daqui\s+a)\s+(?:15|quinze)\s+dias'
COUNTS = ((7, re.compile(rf'(?<!\w)(?:{_WEEK})(?!\w)', re.I)), (14, re.compile(rf'(?<!\w)(?:{_TWO})(?!\w)', re.I)))


def on(app, model):
    """Whether this review names chats for the better model: both are Included AI's, and its month has room."""
    return (feature_flags.on(app.config, 'chat_plans') and models.included(app.config) and str(model or '').rpartition('/')[2] in NAMES
            and chat_model.allowed(app.config, DECIDES) and ahead_budget.better_room(getattr(app, 'included_budget_seen', (None, None))[1], time.time()))


def either(day, messages):
    """(the two days a chat's own way to count can mean, the message that says it), when the day given is one of them; else None. Counted from a named day
    ("Friday in 8 days") the given day is seldom one of them, and it was right on those."""
    for days, said in COUNTS:
        for m in reversed(messages):
            first = m['at'].date() + dt.timedelta(days=days)
            if day in (first, first + dt.timedelta(days=1)) and said.search(m['text']):
                return [first.isoformat(), (first + dt.timedelta(days=1)).isoformat()], m['id']
    return None


def _when(said):
    """(day, time or None) as an answer gives them; None without a day."""
    day, clock = chat_plans.day_in(said.get('day')), str(said.get('time') or '')
    return day and (day, clock if re.fullmatch(r'([01]\d|2[0-3]):[0-5]\d', clock) else None)


def read(text, messages, current):
    """(the plans that stand, the (day, time) of those that no longer do), or None for an answer that can't be read."""
    try:
        said = json.loads(text[text.index('{'):text.rindex('}') + 1])
        agreed = said['agreed']
    except (ValueError, TypeError, KeyError):
        return None
    if agreed not in (True, False) or not isinstance(agreed, bool) or agreed and not _when(said):
        return None
    others = [x for x in said.get('others') or [] if isinstance(x, dict) and _when(x)] if isinstance(said.get('others'), list) else []
    last, words, stand = messages[-1], ' '.join(m['text'] for m in messages), {}
    for one in [*([said] if agreed else []), *(x for x in others if x.get('stands') is True)]:
        day, clock = _when(one)
        if day > current.date() + dt.timedelta(days=chat_plans.AHEAD_DAYS) or (day.isoformat(), clock or '99') <= (current.date().isoformat(), current.strftime('%H:%M')):
            continue
        what = ' '.join(str(one.get('what') or '').split())
        two, said_id = either(day, messages) or (None, None)
        stand.setdefault((day.isoformat(), clock), {
            'event_id': last['id'], 'asked_id': last['id'], 'at': last['at'].isoformat(), 'was': None, 'day': day.isoformat(), 'time': clock, 'where': None, 'what': None,
            'does': what if len(what) <= WHAT_MAX and chat_plans.says(what, words) else None, 'either': two, 'said_id': said_id})  # only words of the chat
    return list(stand.values()), [(d.isoformat(), c) for d, c in (_when(x) for x in others if x.get('stands') is False)]


def closed(still, stand, gone):
    """Which open to-dos of a chat (plan_todos.kept) go: only one whose day and time the answer calls gone. A second plan in the chat, or
    one it says nothing of, stays, and so does one it can't tell from a plan that stands."""
    def is_gone(day, clock):
        if any((p['day'], p['time']) == (day, clock) for p in stand):
            return False
        that_day = any(p['day'] == day for p in stand)
        return any(d == day and (c == clock or not (c and clock) and not that_day) for d, c in gone)
    return [k[0] for k in still if is_gone(k[2], k[3])]


def reacted(m):
    """The emojis on a message, after its words."""
    return ''.join(f" ({'owner' if r['owner'] else r['name'] or r['who']} put {r['emoji']} on this)" for r in m.get('reacted') or ())


def _ask(app, messages, offered=()):
    prompt = plan_look_prompt([(m['at'], 'owner' if m['owner'] else m['name'] or m['who'], m['text'][:TEXT_MAX] + reacted(m)) for m in messages], plan_later.rule(offered) if offered else '')
    given = app.__dict__.get('plan_look_turn')
    return given(prompt) if given else model_service.run(app.config, prompt, DECIDES, timeout=SECONDS, purpose='plan_look')


def _room(app, chat_id, last_id, today):
    """Whether this chat is asked about: once per newest message, DAY_MAX a day."""
    seen = app.__dict__.setdefault('plan_looks', {'day': None, 'count': 0, 'last': {}})
    if seen['day'] != today:
        seen.update(day=today, count=0)
    if seen['last'].get(chat_id) == last_id or seen['count'] >= DAY_MAX:
        return False
    seen['last'][chat_id] = last_id
    seen['count'] += 1
    return True


def keep(app, entries, batch, current=None):
    """The chats a review named, each read once by the better model: the ids of the to-dos made."""
    tz, current = plan_todos.moment_now(current)
    chats, made, counts = {}, [], {}
    with app.store.connect() as db:
        for entry in entries:
            if not (row := plan_todos.own_chat(app, db, entry.get('event_id'), batch)):
                continue
            row = next(iter(plan_todos.batch_after(db, row, batch)), row)
            messages = plan_todos.chat(db, row, app.store.owner_user_ids, tz)
            sides = {x['owner'] for m in messages for x in (m, *m['reacted'])}  # an emoji on their message is an answer too
            if messages and len(sides) == 2:
                chats[plan_todos.chat_key(row)] = (row, messages)
    for chat_id, (row, messages) in chats.items():
        if not _room(app, chat_id, messages[-1]['id'], current.date()):
            continue
        with app.store.connect() as db:
            offered = plan_later.offers(db, chat_id, current)
        answer = _ask(app, messages, offered)
        found = read(answer, messages, current)
        for entry in plan_later.entries(answer) if offered else ():
            if news := plan_later.checked(entry, offered, messages, current):
                plan_later.apply(app, chat_id, news, row, current, entry.get('said'))
                break  # one a look: a second would rest on what the first changed
        why = 'unclear' if not found else 'plan' if found[0] else 'none'
        counts[why] = counts.get(why, 0) + 1
        if not found:
            continue
        stand, gone = found
        alone = {p['day'] for p in stand if not p['time']}  # a plan of its own that day, not this one before its time was known
        stand = [p for p in stand if not plan_later.settled(app, chat_id, p, gone, messages, row, current, beside=p['day'] in alone)]
        with app.store.connect() as db:
            still = [k for k in plan_todos.kept(db) if k[1] == chat_id and k[4] in todo_states.OPEN_NOT_SNOOZED]
        if other := closed(still, stand, gone):
            plan_todos.gone(app, other, 'changed' if stand else 'off')
        for plan in stand:
            if sid := plan_todos.offer(app, plan, row, messages, tz, beside=plan['day'] in alone and bool(plan['time'])):
                made.append(sid)
    if counts:
        LOG.info('chat plans looked=%s offered=%d', counts, len(made))
    return made


def later(app, entries, batch):
    """keep, beside the review."""
    def run():
        try:
            keep(app, entries, batch)
        except Exception as error:  # noqa: BLE001 - no answer: no to-do, and the review is none the wiser
            LOG.warning('chat plans look error=%s', type(error).__name__)
    if app.__dict__.get('plan_look_turn'):
        return run()
    threading.Thread(target=run, name='plan-look', daemon=True).start()
