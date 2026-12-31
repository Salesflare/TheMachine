"""Meeting titles for a connected AI (machine/app/ai_access.py). A calendar event's title is other
people's text, so what goes out is:

- never for an event a connected AI may not read, by the messages' own rule (knowledge.held): an Only you board's or
  project's, one judged sensitive or kept private, and with Work only, one about the owner's own life. Its time still
  counts; its title, people and place stay home (shown gives None);
- without the one-time codes, dial-in numbers and passcodes an invite puts in its title (clean): a labeled one
  ("Passcode: 4821", "Meeting ID 812 3344 5566", "PIN 1234"), a phone number with eight digits or more (a "+" one, or
  one with nine or more), a link, and a one-time code the journal scrub knows (journal_scrub.text);
- marked as other people's text (mark: ai_access.untrusted, source calendar), by the caller, after it is worded.

A meeting's link to join (join_link) comes from its call and location fields only, never the invite's description.

One rule for every tool that tells a connected AI about a meeting, so none of them says more than another."""
import json
import re
import sqlite3

from machine import ai_access
from machine import journal_scrub
from machine.knowledge import core as knowledge
from machine.meetings.video_links import join_link  # noqa: F401 (with the titles it goes out with)

SOURCE = 'calendar'
PRIVATE = 'taken (private)'  # what a to-do's run reads instead of a title it may not have
_LABELS = (r'pass\s?code|password|pwd|pin|access\s+code|participant\s+code|conference\s+id|meeting\s+(?:id|code|number)|'
           r'dial[\s-]?in|code')
# a label and its value: anything after "label:", or a value with a digit in it (several digit groups: "812 3344 5566")
_LABELED = re.compile(r'(?i)(?<!\w)(?:' + _LABELS + r')(?!\w)(?:\s*[:=#]\s*[+\w#*,./-]*(?:[\s\d#*,./-]*\d#?)?'
                       r'|\s+(?:is\s+)?[+\w#*,./-]*\d(?:[\s\d#*,./-]*\d#?)?)')
_LINK = re.compile(r'(?i)(?:https?://|www\.|tel:)\S+')
_NUMBER = re.compile(r'\+?\(?\d[\d ()./-]{6,}\d(?:[,;]+[\d#*]*)*#?')
_REDACTED = re.compile(r'\[redacted:\w+\]')
_EMPTY = re.compile(r'[(\[{][\s,;:./-]*[)\]}]')
_SEPARATORS = ' -–—|:;,/·'


def _dial(match):
    digits = sum(c.isdigit() for c in match.group(0))
    return ' ' if digits >= 9 or (match.group(0).startswith('+') and digits >= 8) else match.group(0)


def clean(title):
    """A meeting's title without its codes, dial-ins, passcodes and links, one line; '' when nothing else is left."""
    text = ' '.join(str(title or '').split())
    if not text:
        return ''
    text = _LINK.sub(' ', text)
    text = _REDACTED.sub(' ', journal_scrub.text(text))
    text = _LABELED.sub(' ', text)
    text = _NUMBER.sub(_dial, text)
    text = _EMPTY.sub(' ', text)
    text = re.sub(r'\s+([,;:])', r'\1', ' '.join(text.split()))
    text = re.sub(r'(?:\s*[-–—|·:;,/]\s*){2,}', ' - ', text)  # "Sync - - Team": once
    return text.strip(_SEPARATORS)


def shown(db, titles, area=None, ahead=(), judged=False):
    """{event id: its title as clean has it, or None where a connected AI may not read the event (knowledge.held, with
    the connection's area: 'work', 'personal' or None)} for titles {event id: title}. ahead: events that
    were read live and aren't stored (calendar_ahead). judged: of those, one no review ever judged is held on a Machine whose reviews do,
    since a stored one gets its call within minutes and these never will."""
    if not titles:
        return {}
    rows = [dict(r) for r in db.execute('SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                        (json.dumps(sorted(titles)),))]
    stored = {r['id'] for r in rows}
    live = [r for r in ahead if r['id'] in titles and r['id'] not in stored]
    rows += live
    try:
        held = knowledge.held(db, rows, area)
        if judged and live and db.execute('SELECT 1 FROM share_threads LIMIT 1').fetchone():
            verdict = knowledge.held_check(db, area).verdict
            held |= {r['id'] for r in live if not verdict(r)}
    except sqlite3.OperationalError:
        held = {r['id'] for r in rows}  # without the privacy tables, nothing is known safe: times only
    held |= set(titles) - {r['id'] for r in rows}  # gone from the events: nothing to check it by
    return {i: None if i in held else clean(t) for i, t in titles.items()}


def on_side(db, meetings, side, ahead=()):
    """{event id: its title for a to-do, or PRIVATE} for meetings {event id: (account, title)}. The one rule for all a to-do's run is told about
    the owner's calendars: only its own side's accounts, and there only what shown gives. side: App.lookup_side, None for a to-do without one."""
    _, ids, area = side or (None, (), None)  # its first is the area's own name ("work:Acme"), which shown doesn't know
    titles = shown(db, {i: title for i, (account, title) in meetings.items() if account in ids}, area, ahead)
    return {i: titles.get(i) or PRIVATE for i in meetings}


TIMES = ('start', 'end', 'end_at', 'all_day', 'timezone', 'status', 'transparency')  # what a private meeting's row keeps of its metadata


def private_rows(db, rows, side, own=()):
    """Rows a Work to-do's run searched or opened (Store.events), in the same order: a meeting its start wouldn't name (on_side's
    rule) keeps only its time. own: the to-do's own messages and meetings, which it is about."""
    meetings = {r['id']: r for r in rows if r['kind'] == 'calendar.event' and r['id'] not in own}
    titles = shown(db, {i: r['title'] for i, r in meetings.items() if r['account_id'] in side[1]}, side[2]) if meetings else {}
    out = []
    for r in rows:
        if r['id'] in meetings and titles.get(r['id']) is None:
            known = r['metadata'] if isinstance(r['metadata'], dict) else json.loads(r['metadata'] or '{}')
            r = {**r, 'title': PRIVATE, 'body': '', 'metadata': {k: known[k] for k in TIMES if k in known}}
        out.append(r)
    return out


def mark(text):
    """A meeting title (or its place or a guest's invite name) as it goes to a connected AI: other people's text."""
    return ai_access.untrusted(text, SOURCE)
