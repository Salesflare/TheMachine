"""What the owner agreed with someone to do together, or to be at, on a day ("Saturday at 2 at ours"), from the review that reads
the message anyway (config chat_plans, off by default).

The review gives an entry (RULE, `plans` in its answer); plain code decides whether it counts (checked): the words that
proposed it and the words that accepted it are really in the chat, from two people, one of them the owner, so something only
asked never counts in any language; its weekday fits its day; and it is still ahead. One that was called off needs only the
words that did. A later entry takes the place of the plan it moves or calls off (current).
What passes is offered for the calendar (machine/app/plan_todos.py), on the models that met the bar of evals/chat-plans."""
import datetime as dt
import re
import unicodedata

FIELD = ('"plans": [{"event_id": id, "what": "...", "day": "YYYY-MM-DD", "weekday": "Mon", "time": "HH:MM", "time_said": "...", "where": "...", "open": "...", "asked": "...", "yes": "...", "was": "YYYY-MM-DD"}\n'
         '           or {"event_id": id, "what": "...", "was": "YYYY-MM-DD", "off": true, "yes": "the words that call it off"}],')
# Worded by someone who had not seen the test set
RULE = ('Plans: when a message settles that the owner and someone else will do something together or be somewhere on a particular day, add it to `plans`. '
        'Both sides must have really agreed: a question, a maybe, a joke, a no, a habit, or a task one of them will do is not a plan. '
        'One for the owner\'s child or partner, which the owner said yes to, counts. '
        'Count the day from that message\'s own local_time; just after midnight, "tomorrow" may still mean the coming daytime. '
        '`what` is short: the activity, and who with or the group\'s own name, never a list of names. '
        '`time` and `where` are only what they settled for this plan. Both are null while a choice is still open (never take the first of two), for a question nobody answered, '
        'for a time or place of another day, and for what you would guess; `where` is null too for somebody\'s home ("at ours"). `time_said` is the words that settled the time; `open` is only the part of a question that still leaves the time or place open ("the park or the pool?"), else null. '
        'An emoji somebody put on a message can be the yes to it, not a pick between two: then `yes` is that emoji. '
        '`asked` and `yes` are by two people, one of them the owner. Copy `where`, `asked`, `yes`, `time_said` and `open` word for word from the chat, in its own language. For a plan that moves, give the old day in `was`; for one called off, also `off`: true. '
        'When unsure, leave it out. A plan makes no to-do and changes no other key.')
# On Included AI the review only names the chat; a better model reads that chat and decides (machine/app/plan_look.py)
LOOSE = ('"plans": [{"event_id": id}],',
         'Plans: when a chat might settle that the owner and someone else will do something together or be somewhere on a particular day, add its latest message to `plans`. '
         'Only a first pick, someone else decides: when in doubt, add it. A plan makes no to-do and changes no other key.')
WHAT_MAX = 90
AHEAD_DAYS = 366
WEEKDAYS = ('mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun')


def _folded(text):
    return ' '.join(re.sub(r'[^\w:]+', ' ', unicodedata.normalize('NFKC', str(text or '')).casefold()).split())


def says(quote, text):
    quote = _folded(quote)
    return bool(quote) and quote in _folded(text)


def day_in(value):
    try:
        return dt.date.fromisoformat(value) if re.fullmatch(r'\d{4}-\d\d-\d\d', str(value or '')) else None
    except ValueError:
        return None


def short(text, limit=WHAT_MAX):
    """At most limit characters, cut after a whole word: it is read as a to-do's title and written in a calendar."""
    text = ' '.join(str(text or '').split())
    return text if len(text) <= limit else (text[:limit - 1].rsplit(' ', 1)[0] if ' ' in text[:limit - 1] else text[:limit - 1]) + '…'


def liked(entry, chat):
    """The places in the chat of a proposal the other side said yes to with an emoji on it."""
    yes = str(entry.get('yes') or '')
    return [n for n, m in enumerate(chat) if says(entry.get('asked'), m['text'])
            and any(r['emoji'] in yes and r['who'] != m['who'] and (r['owner'] or m['owner']) for r in m.get('reacted') or ())]


def settled(entry, chat):
    """(the message that says its time or None, its place or None, the question still open or None): a time or a place that only the open
    question has is still a choice."""
    left = entry.get('open') if any(says(entry.get('open'), m['text']) for m in chat) else None
    said = lambda words: next((m for m in reversed(chat) if says(words, m['text']) and not (says(words, left) and says(left, m['text']))), None)  # noqa: E731
    where = short(entry.get('where')) or None
    return said(entry.get('time_said')), where if where and (not says(where, left) or said(where)) else None, left and short(left, 160)


def checked(entry, chat, current):
    """(the plan, None) or (None, why not). chat: the messages of the chat it is in, oldest first, {id, at (an aware datetime in the
    owner's zone), who, owner, text, reacted (who put which emoji on it)}; current: the moment now, alike. The message that settles it is the
    one that says `yes`: the one it names, else another of that chat (a model that quotes both right sometimes names the question), or the
    proposal itself when the yes is an emoji on it."""
    what, was = short(entry.get('what')), day_in(entry.get('was'))
    said = [n for n, m in enumerate(chat) if says(entry.get('yes'), m['text'])]
    by_emoji = [] if said else liked(entry, chat)
    said = said or by_emoji
    if not said:
        return None, 'yes'
    at = next((n for n in said if chat[n]['id'] == entry.get('event_id')), said[-1])
    message, earlier = chat[at], chat[:at]
    base = {'event_id': message['id'], 'at': message['at'].isoformat(), 'what': what, 'was': was and was.isoformat()}
    if entry.get('off') is True:
        return ({**base, 'off': True}, None) if was else (None, 'shape')
    day, clock = day_in(entry.get('day')), str(entry.get('time') or '')
    clock = clock if re.fullmatch(r'([01]\d|2[0-3]):[0-5]\d', clock) else None
    if not what or not day:
        return None, 'shape'
    if WEEKDAYS[day.weekday()] != str(entry.get('weekday') or '').casefold()[:3]:
        return None, 'weekday'
    # "Lunch, 12 or 1?" "1" "Booked!": what the other side picked in between is what the yes is to
    asked = message if by_emoji else next((m for words in (entry.get('asked'), entry.get('time_said')) for m in reversed(earlier)
                                           if m['who'] != message['who'] and (m['owner'] or message['owner']) and says(words, m['text'])), None)
    if not asked:
        return None, 'asked'
    if day > message['at'].date() + dt.timedelta(days=AHEAD_DAYS):
        return None, 'far'
    timed, where, left = settled(entry, chat)
    clock = clock if timed or 'time_said' not in entry else None
    for moment in (message['at'], current):
        if day < moment.date() or day == moment.date() and clock and clock <= moment.strftime('%H:%M'):
            return None, 'past'
    return {**base, 'asked_id': asked['id'], 'day': day.isoformat(), 'time': clock, 'where': where, 'open': left,
            'time_id': timed['id'] if timed and clock else None}, None


def current(found):
    """One chat's plans as they stand: a later entry takes the place of the one on the day it was, and the same day and time is once."""
    out = {}
    for p in sorted(found, key=lambda p: (p['at'], p['event_id'])):
        if p['was']:
            out = {k: v for k, v in out.items() if v['day'] != p['was']}
        if not p.get('off'):
            out[p['day'], p['time']] = p
    return list(out.values())
