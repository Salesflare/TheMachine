"""Connections, + Add: "Suggested for you", the few sources this Machine would gain most from, each with the signal it
rests on. Only from what the Machine already has: mail from the service (mail_senders.mails_from, as the setup hints count it),
meetings on the calendar with its video link (video_links.VIDEO_LINKS), links to it in mail and chat, and a setup started on
the dashboard that didn't finish. No signal, no suggestion: nothing is offered for its own sake, and never a source that
is connected already. Counts only, read on this Machine; nothing leaves it. After those, what teammates use, as the cloud
counts it (machine/fleet/team_connections.py, behind a switch)."""
from __future__ import annotations

import datetime as dt
import json
import re

import timeutil

from machine.meetings.video_links import VIDEO_LINKS, join_link, video_call
from machine.sources.mail_senders import HINT_MAILS, HINT_SOURCES, mails_from
from machine import table_names

SHOWN = 3      # at most this many suggestions
ENOUGH = HINT_MAILS  # signals of one kind before it counts: the setup hints' bar for "mails you often"
COUNT_UP_TO = 99
DAYS = 30
MESSAGES_READ = 400  # the latest mail and chat messages looked through for links
# Mail from these senders too, on top of the setup hints' (HINT_SOURCES)
MAIL_DOMAINS = {**{service: domains for service, _, domains in HINT_SOURCES}, 'trello': ('trello.com',), 'shortcut': ('shortcut.com',), 'linear': ('linear.app',)}
# The + Add tile a meeting's video link points to
MEETING_TILES = {'zoom': 'zoom', 'meet': 'google_meet', 'teams': 'teams'}
# The + Add tile a link in a message points to: (host, path it starts with)
LINKS = {'google_docs': (('docs.google.com', '/'),), 'docs': (('sharepoint.com', '/'), ('onedrive.live.com', '/'), ('1drv.ms', '/')),
         'github': (('github.com', '/'),), 'trello': (('trello.com', '/c/'), ('trello.com', '/b/')), 'shortcut': (('app.shortcut.com', '/'),),
         'linear': (('linear.app', '/'),),
         'zoom': (('zoom.us', '/j/'),), 'google_meet': (('meet.google.com', '/'),), 'teams': (('teams.microsoft.com', '/l/meetup-join'),)}
LINK_RE = {name: re.compile('|'.join(r'https?://(?:[a-z0-9-]+\.)*' + re.escape(host) + re.escape(path) for host, path in marks), re.I)
           for name, marks in LINKS.items()}
MESSAGE_KINDS = ('gmail.message', 'ms_graph.message', 'outlook.message', 'slack.message', 'teams.message')


def suggestions(db, sources, unfinished=(), now=None, accounts=None, *, visible=None, team=None):
    """[{name, why, count}] for the + Add tiles in `sources` (onboarding.catalog's, as the dashboard shows them) that
    aren't connected and have a signal: why is 'unfinished' (a setup of it on the dashboard failed: `unfinished` holds
    those tile names), 'meetings' (that many calendar meetings use its video link), 'mail' (that many mails from it in
    DAYS days) or 'links' (that many messages link to it). The strongest signal per tile; a setup that didn't finish
    first, then the most signals. At most SHOWN; [] when nothing has a signal. accounts: only what these account ids
    brought in (a connected AI's area, machine/app/offers.py). team: {service: how many teammates have it}, 'team', for
    the places the Machine's own signals leave."""
    open_ = {s['name']: s for s in sources if isinstance(s, dict) and not s.get('connected')}
    if not open_:
        return []
    since = ((now or timeutil.clock()) - dt.timedelta(days=DAYS)).isoformat()
    ids = None if accounts is None else json.dumps(sorted(accounts))
    found = {}

    def note(name, why, count):
        if name in open_ and count >= ENOUGH and count > found.get(name, ('', 0))[1]:
            found[name] = (why, min(count, COUNT_UP_TO))

    for name, domains in MAIL_DOMAINS.items():
        if name in open_:
            note(name, 'mail', mails_from(db, domains, since, COUNT_UP_TO, accounts, visible=visible))
    meetings = dict.fromkeys(VIDEO_LINKS, 0)
    rows = db.execute("SELECT * FROM events WHERE kind='calendar.event' AND deleted=0 AND occurred_at>=? "
                      'AND (? IS NULL OR account_id IN (SELECT value FROM json_each(?))) ORDER BY occurred_at DESC LIMIT 400',
                      (since, ids, ids)).fetchall()
    for row in rows:
        if visible is None:
            text = str(row['metadata'] or '').lower()
            kind = next((k for k, marks in VIDEO_LINKS.items() if any(m in text for m in marks)), None)
        elif visible(row):
            link = join_link(json.loads(row['metadata'] or '{}'))
            call = video_call(link) if link else None
            kind = call[0] if call else None
        else:
            continue
        if kind:
            meetings[kind] += 1
    for kind, count in meetings.items():
        note(MEETING_TILES.get(kind, ''), 'meetings', count)
    wanted = [name for name in LINK_RE if name in open_]
    if wanted:
        links = dict.fromkeys(wanted, 0)
        for row in db.execute(f'SELECT * FROM events WHERE account_id IN {table_names.ACCOUNTS} AND kind IN (SELECT value FROM json_each(?)) AND deleted=0 AND occurred_at>=? '
                              'AND (? IS NULL OR account_id IN (SELECT value FROM json_each(?))) ORDER BY occurred_at DESC LIMIT ?',
                              (json.dumps(MESSAGE_KINDS), since, ids, ids, MESSAGES_READ)):
            text = row['body'] if isinstance(row['body'], str) else ''
            for name in wanted:
                if LINK_RE[name].search(text) and (visible is None or visible(row)):
                    links[name] += 1
        for name, count in links.items():
            note(name, 'links', count)
    out = [{'name': name, 'why': 'unfinished', 'count': 0} for name in dict.fromkeys(unfinished) if name in open_]
    ranked = sorted(found.items(), key=lambda item: (-item[1][1], open_[item[0]].get('label') or item[0]))
    out += [{'name': name, 'why': why, 'count': count} for name, (why, count) in ranked if name not in {o['name'] for o in out}]
    taken, seen = {o['name'] for o in out}, set()
    for s in sorted((s for s in open_.values() if (team or {}).get(s.get('service'))), key=lambda s: (-team[s['service']], s.get('label') or s['name'])):
        if s['name'] not in taken and s['service'] not in seen:  # a service with two tiles: one of them
            seen.add(s['service'])
            out.append({'name': s['name'], 'why': 'team', 'count': min(team[s['service']], COUNT_UP_TO)})
    return out[:SHOWN]
