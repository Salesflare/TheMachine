"""What a chat says later about a plan already offered for the calendar (plan_todos.py): a time or place given, changed, only suggested, or
taken back. Flag chat_plans, as the plans themselves. The review that reads the message anyway is told which offers its chats have (asked)
and answers `plan_news`; on Included AI it only names the chat, and the one look at it answers the same (plan_look.py). No run of its own.

What it does with it (apply), always with one line that says from what:
- an offer the owner did nothing on gets it filled in, as a new revision, also when it was only suggested: adding it is their press;
- one they edited, snoozed or talked about keeps what they made of it: the box offers the change, one press (`later.edit`);
- one already in the calendar: a to-do of its own that changes that same event, never a second event.
The latest word wins, and a suggestion taken back leaves what there was. A message counts once (the to-do's event_ids), and the times an
offer had stay its keys (suggestion_keys), so none of them is offered again as a plan. `later`, on the step: the line, its message, whether it was
only suggested, and what there was before; editing the step drops it, and it is no part of its revision."""
import datetime as dt
import json
import re

import i18n
import next_actions
from machine import todo_states
from machine.app import plan_todos
from machine.meetings import calendar_busy, chat_plans
from machine.sending import calendar_writes
from machine.sources.calendar import calendar_write_events, expiry_moment
from machine.store.conversation import conversation_ids
from timeutil import local_tz

FIELD = ('"plan_news": [{"offer": "id", "time": "HH:MM" or null, "where": "place" or null, "said": "the words that say it, copied from the message", '
         '"only_suggested": true or false, "taken_back": true or false}]')
RULE = ('These plans of the chats were already offered to the owner for their calendar. When a message newer than the plan gives, suggests or changes the time or the place of that same plan '
        'on that same day, add it to plan_news: the time and place by the latest such message (null for what it doesn\'t say; a part of the day, like "in the afternoon", is no time). '
        'only_suggested is false once it is settled: both agreed, or it answers what the other asked. '
        'When the latest time or place was turned down or withdrawn and no other took its place, only taken_back: true, with the words that do so in said. '
        'Nothing for another plan, another day, someone else\'s plan, or a time that is not when it starts (when they leave, call or finish).')
NAMES = ('These plans were already offered to the owner for their calendar. When a message newer than the plan says anything about the time or place of one, '
         'also only suggested or turned down, add that message to `plans` too: ')
APART = ' Such a to-do only puts the plan in the calendar: when an answer is still owed, that is a to-do of its own, never with its card_id, and it is not handled or waiting because of these messages.'
CLOCK = re.compile(r'([01]\d|2[0-3]):[0-5]\d')


def offers(db, chat_id, current):
    """The plans of a chat that can still hear news: open with their step, or in the calendar; the day not past. An event that has a change
    to-do open is that to-do's."""
    out, today = {}, current.date().isoformat()
    for sid, chat, day, clock, status in plan_todos.kept(db):
        if chat != chat_id or day < today:
            continue
        row = db.execute('SELECT title,body,event_ids,next_action FROM suggestions WHERE id=?', (sid,)).fetchone()
        action = next((a for a in next_actions.actions(row['next_action']) if a['kind'] == 'calendar'), None)
        if not action:
            continue
        job = db.execute("SELECT payload,message_id FROM action_jobs WHERE suggestion_id=? AND status='sent' ORDER BY updated_at DESC LIMIT 1", (sid,)).fetchone()
        added = json.loads(job['payload']) if job else None
        if not added and status not in todo_states.OPEN:
            continue  # the owner had their say
        event = (added or action).get('event_id') or job and str(job['message_id']).partition(':')[2]
        offer = {'id': sid, 'day': day, 'time': clock, 'title': (added or action).get('title') or ((added or action).get('was') or {}).get('title') or '', 'where': (added or action).get('location') or '',
                 'body': row['body'], 'event_ids': json.loads(row['event_ids']), 'action': action, 'open': not added, 'event': event,
                 'since': db.execute('SELECT max(occurred_at) FROM events WHERE id IN (SELECT value FROM json_each(?))', (row['event_ids'],)).fetchone()[0] or ''}
        if added:
            known = db.execute("SELECT id,metadata,deleted FROM events WHERE kind='calendar.event' AND account_id=? AND source_id=?", (added['account_id'], event)).fetchone()
            if not known:  # added just now, and not read back from the calendar yet: nothing to change, and no plan of its own either
                out[event] = {**offer, 'now': None}
                continue
            now = calendar_write_events(db, [known['id']]).get(known['id'])
            if known['deleted'] or not now or json.loads(known['metadata']).get('status') == 'cancelled':
                continue
            at = None if now['all_day'] else calendar_busy.moment(now['start'])
            start = at.astimezone(local_tz()) if at else None
            if (start.date().isoformat() if start else str(now['start'])[:10]) != day:
                continue  # they moved it themselves
            offer.update(event_row=known['id'], now=now, time=start and start.strftime('%H:%M'), title=now['title'], where=json.loads(known['metadata']).get('location') or '')
        if not event or event not in out or offer['open'] or not out[event]['open']:
            out[event or sid] = offer
    return list(out.values())


def block(app, batch, names=False, current=None):
    """What the review's prompt says of the offers its messages may be about, '' without any. names: it only names the chats (Included AI)."""
    found = asked(app, batch, current)
    return '' if not found else (NAMES if names else f'Also answer {FIELD}. {RULE} They are: ') + json.dumps(found, ensure_ascii=False) + APART


def apart(db, answer):
    """A review's answer that leaves the offers alone: a to-do it hung on one (a reply about the time) is its own, or its new words would take
    the calendar step's place, and one it only waits on stays as it is."""
    parts = {k: answer[k] for k in ('todos', 'handled') if isinstance(answer.get(k), list) and answer[k]}
    if not parts:
        return answer
    mine = {k[0] for k in plan_todos.kept(db) if k[4] in todo_states.OPEN}

    def own(e, key):
        return isinstance(e, dict) and str(e.get(key)) in mine
    if 'todos' in parts:
        parts['todos'] = [{**{k: v for k, v in e.items() if k not in ('card_id', 'reopen')}, 'separate': True} if own(e, 'card_id') else e
                          for e in parts['todos'] if not (own(e, 'card_id') and e.get('waiting_on'))]
    if 'handled' in parts:
        parts['handled'] = [e for e in parts['handled'] if not (own(e, 'suggestion_id') and (e.get('waiting_on') or e.get('next')))]
    return {**answer, **parts}


def rule(found):
    """The same for the one look at a chat (plan_look.py)."""
    return f'Also add to that object {FIELD}. {RULE} They are: {json.dumps([told(o) for o in found], ensure_ascii=False)}'


def entries(answer):
    try:
        said = json.loads(answer[answer.index('{'):answer.rindex('}') + 1]).get('plan_news')
    except (ValueError, TypeError, AttributeError):
        return []
    return [x for x in said if isinstance(x, dict)] if isinstance(said, list) else []


def told(offer):
    return {'offer': offer['id'], 'plan': offer['title'], 'day': offer['day'], 'time': offer['time'], **({'where': offer['where']} if offer['where'] else {})}


def asked(app, batch, current=None):
    """The offers whose chat has a message in this batch, each with those messages, for the review's prompt; [] without any."""
    _, current = plan_todos.moment_now(current)
    out = {}
    with app.store.connect() as db:
        if not any(day >= current.date().isoformat() for _, _, day, _, _ in plan_todos.kept(db)):
            return []
        chats = {}
        for event_id in sorted(batch):
            if row := plan_todos.own_chat(app, db, event_id, batch):
                chats.setdefault(plan_todos.chat_key(row), []).append(event_id)
        for chat_id, ids in chats.items():
            for offer in offers(db, chat_id, current):
                out[offer['id']] = {**told(offer), 'messages': ids}
    return list(out.values())


def newer(offer, messages):
    since = calendar_busy.moment(offer['since'])
    return [m for m in messages if not since or m['at'] > since or m['at'] == since and m['id'] not in offer['event_ids']]


def checked(entry, found, messages, current):
    """(the offer, what is new, the message that says it), or None: only words of a message newer than those the offer rests on, a time that
    is one, a place in the chat's own words, and something that differs. A suggestion that got its yes counts again, for its line."""
    offer = next((o for o in found if o['id'] == str(entry.get('offer') or '')), None)
    if not offer:
        return None
    later, fresh = offer['action'].get('later') or {}, newer(offer, messages)
    said = next((m for m in reversed(messages) if chat_plans.says(entry.get('said'), m['text']) and (m in fresh or m['id'] == later.get('event_id'))), None)
    if not said:
        return None
    old = said not in fresh
    if entry.get('taken_back') is True:
        return (offer, {'taken_back': True}, said) if later.get('suggested') and not old else None
    clock, where = str(entry.get('time') or ''), chat_plans.short(entry.get('where'))
    clock = clock if CLOCK.fullmatch(clock) and clock != offer['time'] and (offer['day'], clock) > (current.date().isoformat(), current.strftime('%H:%M')) else None
    where = where if where and chat_plans.says(where, ' '.join(m['text'] for m in messages)) and not chat_plans.says(where, offer['where']) else None
    suggested = entry.get('only_suggested') is not False
    if old:
        return (offer, {'settled': True}, said) if later.get('suggested') and not suggested else None
    if not clock and not where:
        return None
    return offer, {'time': clock, 'where': where, 'suggested': suggested}, said


def line(message, suggested, words=None):
    """What was said and by whom, the sentence that says it."""
    parts = [' '.join(x.split()) for x in plan_todos.plan_days.SENTENCES.split(message['text']) if x.strip()]
    text = next((x for x in parts if chat_plans.says(words, x)), ' '.join(message['text'].split()))
    text = text if len(text) <= plan_todos.QUOTE_MAX else text[:plan_todos.QUOTE_MAX].rsplit(' ', 1)[0] + '…'
    name = '' if plan_todos.RAW_NAME.fullmatch(message['name'] or '') else message['name'][:60]
    if message['owner'] or not name:
        return i18n.t('Said later: “{}”', text)
    return i18n.t('Suggested by {}: “{}”', name, text) if suggested else f'{name}: “{text}”'


def edit_of(offer, news, base):
    """What changes in the step (calendar_writes.revise's edit), as long as it was, or the usual length."""
    out = {'location': news['where']} if news.get('where') else {}
    if news.get('time'):
        start = dt.datetime.combine(dt.date.fromisoformat(offer['day']), dt.time.fromisoformat(news['time']))
        begins, ends = (None, None) if base.get('all_day') else (calendar_busy.moment(base.get(k)) for k in ('start', 'end'))
        out.update(all_day=False, start=start.strftime('%Y-%m-%dT%H:%M'), end=(start + (ends - begins if begins and ends else calendar_writes.USUAL)).strftime('%Y-%m-%dT%H:%M'))
    return out


def back_to(action):
    """The edit that gives a step's own time and place back."""
    clock = lambda v: calendar_busy.moment(v).astimezone(local_tz()).strftime('%Y-%m-%dT%H:%M')  # noqa: E731
    at = {k: action[k] if action.get('all_day') else clock(action[k]) for k in ('start', 'end')} if action.get('start') else {}
    return {**({'all_day': bool(action.get('all_day')), **at} if at else {}), 'location': action.get('location') or ''}


def says_what(edit):
    """What a press changes it to: "13:00", "13:00, Café Nord"."""
    at = i18n.t('all day') if edit.get('all_day') else str(edit.get('start') or '')[11:]
    return ', '.join(x for x in (at, edit.get('location')) if x)


def _put(app, db, offer, action, message):
    """The step in its place with the same revision: what a press adds is the same, only what the box says about it changed."""
    row = db.execute('SELECT next_action,event_ids FROM suggestions WHERE id=?', (offer['id'],)).fetchone()
    value = json.loads(row['next_action'])
    if not any(a.get('revision') == action['revision'] for a in next_actions.actions(value)):
        return False
    value = {**value, 'actions': [action if a.get('revision') == action['revision'] else a for a in value['actions']]} if value.get('kind') == 'menu' else action
    ids = list(dict.fromkeys([*json.loads(row['event_ids']), message['id']]))
    app.store.step_news(db, offer['id'], value, ids)
    return True


def _fill(app, offer, chat_id, action, message, clock, stamp):
    """The step as it is now, as a new revision; False once the owner did something on it."""
    class Touched(Exception):
        pass

    def guard(db):
        now = db.execute('SELECT next_action FROM suggestions WHERE id=?', (offer['id'],)).fetchone()
        if not app.store.clash_untouched(db, offer['id']) or not any(a.get('revision') == offer['action']['revision'] for a in next_actions.actions(now['next_action'])):
            raise Touched
        ends, _ = expiry_moment(f"{offer['day']}T{clock}" if clock else offer['day'], offer['title'][:80])
        event_ids = list(dict.fromkeys([*offer['event_ids'], message['id']]))
        old, key = db.execute('SELECT dedupe_key FROM suggestions WHERE id=?', (offer['id'],)).fetchone()[0], plan_todos.key(chat_id, {'day': offer['day'], 'time': clock})
        app.store.step_moved(db, offer['id'], event_ids, ends, key + (old[old.index('#'):] if '#' in old else ''), stamp)
    try:
        app.store.prepare(offer['id'], offer['body'], next_action=action, guard=guard, title=named(offer, action) if action['op'] == 'update' else None)
    except (Touched, ValueError):
        return False
    return True


def named(offer, action):
    base = action if action.get('start') else {}
    return chat_plans.short(i18n.t('{}: change it to {}', (action.get('was') or {}).get('title') or offer['title'], says_what(back_to(base) if base else {'location': action.get('location')})))


def apply(app, chat_id, news, row, current, words=None):
    """One piece of news (checked) on its offer. Returns the id of the to-do that changed or was made, or None."""
    offer, new, message = news
    stamp = current.astimezone(dt.timezone.utc).isoformat()
    if not offer['open']:
        return _change(app, chat_id, offer, new, message, row, words) if offer['now'] and not new.get('taken_back') and not new.get('settled') else None
    action = offer['action']
    later = action.get('later') or {}
    if new.get('settled'):
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return offer['id'] if _put(app, db, offer, {**action, 'later': {**later, 'suggested': False, 'line': line(message, False, words)}}, message) else None
    if new.get('taken_back'):
        if later.get('edit'):  # never filled in: only no longer offered
            with app.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                return offer['id'] if _put(app, db, offer, {k: v for k, v in action.items() if k != 'later'}, message) else None
        if action['op'] == 'update':
            plan_todos.gone(app, [offer['id']], 'changed')
            return offer['id']
        before = later['before']
        if _fill(app, offer, chat_id, before, message, later['time'], stamp):
            return offer['id']
        edit = back_to(before)
    else:
        start = action if action.get('start') else action.get('was') or {}
        edit = edit_of(offer, new, start)
        changed = next_actions.revise(action, event=edit, config=app.config)
        # What there was is what was agreed: a second suggestion in a row goes back to that too
        first = later if later.get('suggested') and later.get('before') else {'before': {k: v for k, v in action.items() if k != 'later'}, 'time': offer['time']}
        changed['later'] = {'event_id': message['id'], 'suggested': new['suggested'], 'line': line(message, new['suggested'], words), 'before': first['before'], 'time': first['time']}
        if _fill(app, offer, chat_id, changed, message, new.get('time') or offer['time'], stamp):
            return offer['id']
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('queued','sending')", (offer['id'],)).fetchone():
            return None
        suggested = bool(new.get('suggested'))
        if new.get('time'):
            app.store.also_key(db, offer['id'], plan_todos.key(chat_id, {'day': offer['day'], 'time': new['time']}), stamp)
        return offer['id'] if _put(app, db, offer, {**{k: v for k, v in action.items() if k != 'later'}, 'later': {
            'event_id': message['id'], 'suggested': suggested, 'line': line(message, suggested, words), 'edit': edit, 'label': i18n.t('Change it to {}', says_what(edit))}}, message) else None


def _change(app, chat_id, offer, new, message, row, words):
    """A to-do that changes the event it was added as."""
    edit = edit_of(offer, new, offer['now'])
    value = {'kind': 'calendar', 'op': 'update', 'event': offer['event_row'], **edit}
    if 'start' in edit:
        value.update({k: dt.datetime.fromisoformat(edit[k]).replace(tzinfo=local_tz()).isoformat() for k in ('start', 'end')})
    try:
        action = next_actions.validate(value, app.config, [offer['now']['account_id']], calendar_events={offer['event_row']: offer['now']})
    except ValueError:  # it has guests by now, or its calendar can't be written to any more
        return None
    action['later'] = {'event_id': message['id'], 'suggested': new['suggested'], 'line': line(message, new['suggested'], words)}
    clock = new.get('time') or offer['time']
    saved = app.store.suggest(f"{plan_todos.key(chat_id, {'day': offer['day'], 'time': clock})}#{message['id']}", named(offer, action), plan_todos.dated(dt.date.fromisoformat(offer['day']), offer['title']),
                              [message['id']], work=plan_todos.at_work(app, row), quiet=True, expires_at=f"{offer['day']}T{clock}" if clock else offer['day'], expires_what=offer['title'][:80])
    if saved.get('duplicate'):
        return None
    app.store.code_draft(saved['id'], action)
    return saved['id']


def settled(app, chat_id, plan, gone, messages, row, current, beside=False):
    """A plan an answer gives as agreed that is an offer at another time on its day (it had none, or that time is in gone; None: whichever it was, when there is one):
    news on that offer. True: it was that, so it is no plan of its own."""
    with app.store.connect() as db:
        found = [o for o in offers(db, chat_id, current) if o['day'] == plan['day']]
    here = next((o for o in found if plan['time'] in (o['time'], str(((o['action'].get('later') or {}).get('edit') or {}).get('start'))[11:])), None) if plan['time'] else None
    if here:  # as it says already; a suggestion the other side answered since is agreed now
        later = here['action'].get('later') or {}
        by = next((m for m in messages if m['id'] == later.get('event_id')), None)
        if here['open'] and later.get('suggested') and by and any(m['owner'] != by['owner'] for m in newer(here, messages)):
            apply(app, chat_id, (here, {'settled': True}, by), row, current)
        return True
    if not plan['time']:
        return False
    gone = {(o['day'], o['time']) for o in found if len(found) == 1} if gone is None else gone
    offer = next((o for o in found if (o['day'], o['time']) in gone), None) or next((o for o in found if not o['time'] and not beside), None)
    if not offer:
        return False
    fresh = newer(offer, messages)
    if not fresh:
        return bool(offer['action'].get('later')) or not offer['open']
    said = next((m for m in reversed(fresh) if any(c.isdigit() for c in m['text'])), None) or next((m for m in fresh if m['id'] == plan['event_id']), fresh[-1])
    return bool(apply(app, chat_id, (offer, {'time': plan['time'], 'where': None, 'suggested': False}, said), row, current)) or not offer['open']


def keep(app, entries, batch, current=None):
    """The `plan_news` of a review's answer: the ids of the to-dos it changed or made."""
    tz, current = plan_todos.moment_now(current)
    out = []
    for entry in entries:
        with app.store.connect() as db:
            for chat_id, row, messages in _chats(app, db, batch, tz):
                if news := checked(entry, offers(db, chat_id, current), messages, current):
                    break
            else:
                continue
        if sid := apply(app, chat_id, news, row, current, entry.get('said')):
            out.append(sid)
    return out


def _chats(app, db, batch, tz):
    """(its key, its last message here, what was said) of each chat of the batch that has a plan."""
    last = {}
    known = {chat for _, chat, _, _, _ in plan_todos.kept(db)}
    for event_id in sorted(batch):
        if (row := plan_todos.own_chat(app, db, event_id, batch)) and (chat_id := plan_todos.chat_key(row)) in known and chat_id not in last:
            after = [r['id'] for r in conversation_ids(db, row, 'after') if r['id'] in batch]
            last[chat_id] = plan_todos.own_chat(app, db, after[-1], batch) if after else row
    return [(chat_id, row, plan_todos.chat(db, row, app.store.owner_user_ids, tz)) for chat_id, row in last.items()]
