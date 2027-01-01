"""The desktop robot (desktop/) as a place a notification goes: while it is there on a computer, it shows a to-do's
notification in a small bubble instead of that computer's browser or installed app, never next to it.

It has no channel of its own: the robot asks api/status every half minute anyway (look=1), says which desk it is and
whether it may speak (desk=, up=1), and gets what waits for it with the answer. Whether something notifies at all is
decided before this (deliver.py, machine/notify.py, push_send): hours, the day's cap, calm, a dashboard in use, the kinds the
owner turned off. Here only where it shows: a notification that would buzz, of one to-do, goes to the desks that are up
and not to the browsers of those computers. Phones and other computers get theirs as ever.

Which browser is on the robot's computer: the robot opens the dashboard with ?desk=<its random id>, and the page says
it with its own push subscription (push_desk; none is fine: nothing to stand in for). A robot whose computer isn't
known yet stays quiet while a browser that may be on it has notifications on: better one notification than two. A phone
or a browser on another system isn't. The app without its robot asks the person about the rest (none=): those on until
then are not on its computer. The robot is a desktop device: it shows nothing of a kind the owner turned off for
Desktop (notify.push_to).

What it got it names in its next look (got=); until then it gets it again, as an answer can be lost on the way. A
notification it doesn't name in LATE seconds (the computer slept, the robot went quiet or away) goes to that computer's
browser after all (late). On a computer whose browser has no notifications on it waits KEEP seconds for the robot. What waits for a desk is in memory only, ids and no text: the robot asks api/notice for the
words, as the phone app does, so hidden text stays hidden and what no longer waits shows nothing."""
import datetime as dt
import json
import re
import secrets
import sqlite3
import threading

from machine.fleet import meet
from machine.meetings import meeting_notes
from machine.briefings import prep as meeting_prep
from machine import notify
from machine import security_levels
from machine import services
from machine.sources.calendar import calendar_owned

ID = re.compile(r'[a-f0-9]{32}')
TODO = re.compile(r'[a-f0-9]{16}')
LEASE = 75  # seconds after its last look a robot counts as there (it looks every 30)
LATE = 90   # seconds a notification waits for its robot to have it before that computer's browser gets it
KEEP = 15 * 60  # seconds it waits when there is no browser to get it instead
DESKS = 8   # robots at once; a longer-gone one gives way
LINKS = 40  # known pairs of a robot and a browser
SOON = 10 * 60  # seconds before a meeting the robot says so
NOW = 2 * 60  # seconds before its start a meeting counts as going on, for the desktop app's Record prompt (call)
NOTED = 30  # days: a video service whose own notes came in this recently brings this meeting's too (noted)
HOSTED = {'zoom'}  # services whose own notes come in only for meetings the owner hosts (connectors/zoom.py)
# What a browser with notifications on runs on (other: a phone or a tablet; chromeos: a computer without the desktop app)
COMPUTERS = ('mac', 'windows', 'linux', 'chromeos', 'other')
SCHEMA = ('CREATE TABLE IF NOT EXISTS notify_desks(desk TEXT NOT NULL,endpoint TEXT NOT NULL,at TEXT NOT NULL,'
          'PRIMARY KEY(desk,endpoint))')
SEEN = 'desktop_app'  # the milestone once a robot looked (Store.note_desktop_app, seen)
_lock = threading.Lock()
_desks = {}  # id -> {'at', 'up', 'on', 'none', 'waiting': [{'key', 'id', 'kind', 'at', 'payload', 'instead'}]}


def reset():
    with _lock:
        _desks.clear()


def computer(agent):
    """The system a browser runs on, of COMPUTERS, by its User-Agent. An iPad can say it is a Mac."""
    agent = str(agent or '')
    if re.search(r'Android|iPhone|iPad|iPod|Mobi', agent):
        return 'other'
    if 'CrOS' in agent:
        return 'chromeos'
    return next((name for name, word in (('mac', 'Macintosh'), ('windows', 'Windows'), ('linux', 'Linux')) if word in agent), None)


# Getting the desktop app: each system's file from the newest signed release on GitHub (docs/help/desktop-app.md says how
# to install each; the site's How it works links the same files). mac_store: the Mac App Store's listing (one with the
# phone app); a Mac gets the store instead of the zip, with its badge in Settings, Apps. The help keeps the zip for macOS 13.
FILE = 'https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-'
APP = {'windows': FILE + 'setup.exe', 'mac': FILE + 'mac.zip', 'linux': FILE + 'x86_64.AppImage',
       'help': 'https://themachine.computer/help/desktop-app', 'mac_store': 'https://apps.apple.com/app/id6829875215'}


def app(agent):
    """The desktop app for a browser with this User-Agent, for Settings, Apps and the setup to-do's row (api/status
    desktop_app): each system's link and the help, `on` (this computer's system, None on a phone or a computer without
    the app, like a Chromebook) and `get` (this computer's link; for Linux the help's Linux part, as it has three)."""
    on = computer(agent)
    on = on if on in ('windows', 'mac', 'linux') else None
    links = {**APP, 'mac': APP['mac_store'] or APP['mac']}
    return {**links, 'on': on, 'get': links['help'] + '#linux' if on == 'linux' else links.get(on)}


def look(desk, up, got=(), clock=notify.wall, on='', none='', hand='', there=False):
    """The robot asked for the status: it is there, whether it may speak now (up), and the keys of what it got before.
    What else waits for it: [{'key', 'id', 'kind'}]. on: its computer's system, of COMPUTERS; none: the person said the
    browsers `maybe` asked about then are not on it. hand ('1', '0' without a robot, '' for an app from before) and there: for_hand."""
    if not ID.fullmatch(str(desk or '')):
        return []
    at = clock()
    with _lock:
        row = _desks.pop(desk, None) or {'waiting': []}
        for gone in list(_desks)[:max(0, len(_desks) - DESKS + 1)]:  # the longest unseen first
            del _desks[gone]
        _desks[desk] = row
        row['at'], row['up'] = at, bool(up)
        row['hand'], row['there'] = hand, there
        row['on'] = on if on in COMPUTERS else ''
        row['none'] = int(none) if re.fullmatch(r'[0-9]{1,12}', str(none)) else 0
        row['waiting'] = [w for w in row['waiting'] if w['key'] not in got]
        there = [w for w in row['waiting'] if up and not _over(w, at)]  # later ones are the browser's now (late)
    return [{k: w[k] for k in ('key', 'id', 'kind')} for w in there]


def had(desk, got):
    """The to-dos of the notifications this robot says it got (look's got)."""
    with _lock:
        return [w['id'] for w in (_desks.get(desk) or {'waiting': ()})['waiting'] if w['key'] in got]


def link(db, desk, endpoint, at):
    """A page the robot opened says which push subscription its browser has ('' for none)."""
    if not ID.fullmatch(str(desk or '')):
        raise ValueError('Invalid push subscription')
    db.execute(SCHEMA)
    if endpoint:  # it has one now: no longer a browser without
        db.execute("DELETE FROM notify_desks WHERE desk=? AND endpoint=''", (desk,))
    db.execute('INSERT INTO notify_desks(desk,endpoint,at) VALUES(?,?,?) ON CONFLICT(desk,endpoint) DO UPDATE SET at=excluded.at', (desk, endpoint, at))
    db.execute('DELETE FROM notify_desks WHERE rowid NOT IN (SELECT rowid FROM notify_desks ORDER BY at DESC LIMIT ?)', (LINKS,))


def seen(db):
    """Whether this Machine ever had the desktop app: a robot's look (Store.note_desktop_app), or a page it opened before that was noted
    (notify_desks). The setup to-do's desktop row is done then (machine/app/setup_card.py)."""
    if db.execute('SELECT 1 FROM milestones WHERE name=?', (SEEN,)).fetchone():
        return True
    try:
        return bool(db.execute('SELECT 1 FROM notify_desks LIMIT 1').fetchone())
    except sqlite3.OperationalError:  # no robot ever opened the dashboard
        return False


def up(clock=notify.wall):
    """The robots there now that may speak."""
    at = clock()
    with _lock:
        return [d for d, row in _desks.items() if row['up'] and at - row['at'] < LEASE]


def quiet(desk):
    """Whether that robot said it may not speak now. One that hasn't looked since a restart said nothing."""
    with _lock:
        return desk in _desks and not _desks[desk]['up']


def for_hand(db, calm, clock=notify.wall):
    """(the robot that raises its hand, whether it knows hands), or None: the one on the computer somebody is at, when that is one. A robot
    from before hands doesn't say so: only for what would have been quiet (calm), and only when no other is there."""
    there = list(here(db, clock))
    with _lock:
        rows = {d: _desks[d] for d in there if d in _desks}
    used = [d for d, row in rows.items() if row.get('hand') == '1' and row.get('there')]
    if len(used) == 1:
        return used[0], True
    return (there[0], False) if calm and len(rows) == 1 and not rows[there[0]].get('hand') else None


def here(db, clock=notify.wall):
    """The robots that may stand in now: {id: {its computer's push endpoints}}. One whose computer isn't known counts
    only while no browser that may be on it has notifications on."""
    there = up(clock)
    if not there:
        return {}
    found = _known(db, there)
    return found | {d: set() for d in there if d not in found and not maybe(db, d)}


def _known(db, desks):
    try:
        rows = db.execute("SELECT desk,endpoint FROM notify_desks WHERE desk IN (SELECT value FROM json_each(?))", (json.dumps(list(desks)),)).fetchall()
    except sqlite3.OperationalError:  # no robot ever opened the dashboard
        rows = []
    found = {}
    for desk, endpoint in rows:
        found.setdefault(desk, set()).update({endpoint} if endpoint else ())
    return found


def maybe(db, desk):
    """Whether a browser with notifications on may be on this robot's computer, which isn't known: 0, or the second the
    newest was turned on (for none=). Not one on another system, nor one of another robot's computer that is there."""
    with _lock:
        row, others = _desks.get(desk) or {}, [d for d in _desks if d != desk]
    if _known(db, [desk]):
        return 0
    theirs = set().union(*_known(db, others).values())
    newest = 0
    for endpoint, created, runs in db.execute('SELECT endpoint,created_at,computer FROM push_subscriptions').fetchall():
        at = int(dt.datetime.fromisoformat(created).timestamp())
        if endpoint not in theirs and at > row.get('none', 0) and (not runs or not row.get('on') or runs == row['on']):
            newest = max(newest, at)
    return newest


def speaks(payload, kind):
    """Whether a push is one the robot shows: one to-do's, with a buzz. The digest, the Fleet and a batch's quiet ones
    stay where they are."""
    return bool(kind) and not payload.get('silent') and bool(TODO.fullmatch(str(payload.get('tag') or '')))


def stand_in(db, subscriptions, payload, kind, clock=notify.wall):
    """The browsers this push still goes to, and how many robots show it instead of theirs."""
    desks = here(db, clock) if speaks(payload, kind) else {}
    at, count, taken = clock(), 0, set()
    for desk, endpoints in desks.items():
        with _lock:
            row = _desks.get(desk)
            if not row:
                continue
            row['waiting'] = [w for w in row['waiting'] if w['id'] != payload['tag']]  # a newer one replaces it, as a push does
            row['waiting'].append({'key': secrets.token_hex(4), 'id': payload['tag'], 'kind': kind, 'at': at, 'payload': payload,
                                   'instead': [s for s in subscriptions if s['endpoint'] in endpoints]})
        count += 1
        taken |= endpoints
    return [s for s in subscriptions if s['endpoint'] not in taken], count


def _over(waits, at):
    return at - waits['at'] >= (LATE if waits['instead'] else KEEP)


def late(clock=notify.wall):
    """What no robot had in time, or whose robot went quiet: [(subscriptions, payload)] to push after all."""
    at, out = clock(), []
    with _lock:
        for row in _desks.values():
            old = [w for w in row['waiting'] if _over(w, at) or w['instead'] and not row['up']]
            row['waiting'] = [w for w in row['waiting'] if w not in old]
            out += [(w['instead'], w['payload']) for w in old if w['instead']]
    return out


def recording(on, config, path=None):
    """Pilot permission on each look, separate from the status delta. Reread the file so removal takes effect too."""
    key = {'windows': 'desktop_record_windows', 'mac': 'desktop_record_mac'}.get(on)
    if not key:
        return {}
    if path:
        try:
            config = json.loads(path.read_text())
        except (OSError, ValueError):
            config = None
    return {key: isinstance(config, dict) and config.get(key) is True}


def call(db, current, accounts=()):
    """The calendar meeting with a known video service's link (meet.video_call) going on now, or starting within NOW
    seconds, for the desktop app's "Record this meeting?" (desktop/src/record.rs): {'event': its events id, 'at', 'end',
    'title', 'video': 'zoom', 'meet' or 'teams'}, or None. Of several, the one that began last. Canceled, declined and
    all-day ones aren't one (meeting_prep.start_if_on), nor one whose service's own notes already come in (noted); a
    Zoom meeting someone else organizes always is (HOSTED).
    title: '' with notification text off. Only the owner's app gets it; recording starts only when the person says so
    there, and they can always start one by hand."""
    found, has_notes = [], {}
    for row in meeting_notes.candidates(db, current):  # a day either side
        start, meta = meeting_prep.start_if_on(row['occurred_at'], row['metadata'])
        end = meeting_notes.stamp(meta.get('end_at')) or (start and start + dt.timedelta(hours=1))
        video = start and meet.video_call(' '.join(str(x or '') for x in (meta.get('location'), meta.get('video'), row['body'])))
        if not video or not start - dt.timedelta(seconds=NOW) <= current < end:
            continue
        if video[0] in HOSTED and not (meta.get('organizer') or {}).get('self'):  # someone else's: no notes of it come in
            found.append((start, row, end, video[0]))
            continue
        if video[0] not in has_notes:
            has_notes[video[0]] = noted(db, current, video[0], accounts)
        if not has_notes[video[0]]:
            found.append((start, row, end, video[0]))
    if not found:
        return None
    start, row, end, video = max(found, key=lambda f: (f[0], f[1]['id']))
    title = ' '.join(str(row['title'] or '').split())[:60] if security_levels.notify_text(db, True) else ''
    return {'event': row['id'], 'at': start.isoformat(), 'end': end.isoformat(), 'title': title, 'video': video}


AHEAD = 24 * 3600  # seconds ahead the phone app learns in-person meetings, to offer at their start (in_person)


def in_person(db, current):
    """The owner's calendar meetings with someone else, in person, going on now or starting within AHEAD, for the phone
    app's "Record <meeting>?" at their start (mobile RecordOffer): [{'event': its events id, 'at', 'end', 'title'}] by
    start, at most 20. In person: no video call link (meet.video_call, in its conference, location or description) and
    no conference of another service, so a meeting whose notes come from Zoom, Meet or Teams is never one; a map link
    in its location is no call. The owner's: on their own calendar, or one shared with them they organize or are
    invited to (calendar_owned). Canceled, declined and all-day ones aren't one (meeting_prep.start_if_on), nor one
    with nobody else. title: '' with notification text off. Recording starts only when the person says so there."""
    found = []
    for row in meeting_notes.candidates(db, current):  # a day either side
        start, meta = meeting_prep.start_if_on(row['occurred_at'], row['metadata'])
        if not start or not calendar_owned(meta):
            continue
        end = meeting_notes.stamp(meta.get('end_at')) or start + dt.timedelta(hours=1)
        others = [a for a in meta.get('attendees') or () if isinstance(a, dict) and not a.get('self') and not a.get('resource')]
        online = meta.get('video') or meet.video_call(' '.join(str(x or '') for x in (meta.get('location'), row['body'])))
        if others and not online and end > current and start <= current + dt.timedelta(seconds=AHEAD):
            found.append((start, row, end))
    titles = security_levels.notify_text(db, True)
    return [{'event': row['id'], 'at': start.isoformat(), 'end': end.isoformat(),
             'title': ' '.join(str(row['title'] or '').split())[:60] if titles else ''}
            for start, row, end in sorted(found, key=lambda f: (f[0], f[1]['id']))[:20]]


def noted(db, current, video, accounts):
    """Whether a video service's own meeting notes come in on this Machine (connectors/zoom.py, google_meet.py,
    teams.py): an account of it is connected and brought notes or a transcript in the last NOTED days."""
    kinds = [kind for service, app in meeting_notes.SOURCES.items() if services.SERVICES.get(service, {}).get('video') == video for kind in app.values()]
    ids = [a.get('id') for a in accounts if services.SERVICES.get(a.get('service'), {}).get('video') == video and a.get('id')]
    since = (current - dt.timedelta(days=NOTED)).isoformat()
    return any(db.execute("SELECT 1 FROM events WHERE account_id=? AND occurred_at>? AND kind IN (SELECT value FROM json_each(?)) AND deleted=0 LIMIT 1",
                          (account, since, json.dumps(kinds))).fetchone() for account in ids) if kinds else False


def meeting(db, current, owner, gone):
    """The next meeting The Machine wrote a briefing for (machine/briefings/prep.py) that starts within SOON, for the robot to
    say: {'id': its briefing to-do, 'event', 'at', 'who', 'others', 'title', 'join'}, or None. Off with Desktop for
    reminders. who: the first guest from outside by first name, with how many others; title: the meeting's own name. Both
    '' when there is none, and with notification text off. join: a known video service's
    own link in the event (meet.video_link). owner: the owner's emails and domains, called only when there is one; gone:
    to-do states whose briefing the owner didn't want."""
    if not notify.allowed(db, 'reminder', 'desktop'):
        return None
    try:
        rows = db.execute("SELECT m.suggestion_id,e.id,e.title,e.body,e.occurred_at,e.metadata,s.status FROM meeting_preps m "
                          "JOIN events e ON e.id=m.event_id JOIN suggestions s ON s.id=m.suggestion_id WHERE m.verdict='made' "
                          'AND e.deleted=0 AND e.occurred_at>? AND e.occurred_at<=? ORDER BY e.occurred_at,e.id',
                          (current.isoformat(), (current + dt.timedelta(seconds=SOON)).isoformat())).fetchall()
    except sqlite3.OperationalError:  # no meeting prepared yet
        return None
    for row in rows:
        start, meta = meeting_prep.start_if_on(row['occurred_at'], row['metadata'])
        if not start or row['status'] in gone:
            continue
        who, others, title = '', 0, ''
        if security_levels.notify_text(db, True):
            guests = meeting_prep.outside_guests(meta, *owner())
            named = [g['name'].split()[0] for g in guests if g['name'] and '@' not in g['name']]
            who, others = (named[0], len(guests) - 1) if named else ('', 0)
            title = ' '.join(str(row['title'] or '').split())[:60]
        return {'id': row['suggestion_id'], 'event': row['id'], 'at': start.isoformat(), 'who': who, 'others': others, 'title': title,
                'join': meet.video_link(' '.join(str(x or '') for x in (meta.get('location'), meta.get('video'), row['body'])))}
    return None
