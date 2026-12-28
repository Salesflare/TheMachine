"""Who the owner works with, as far as a teammate may hear it: from the messages and meetings that may count alone, never
from the Graph's own marks (wrote, quiet), which a private chat moves too (machine/fleet/core.py brief_facts)."""
import datetime as dt
import itertools
import json

from machine.fleet.brief import QUIET_MIN_DAYS
from machine.graph import core as graph
from machine.store import graph_identifiers

# A node's signals and its history (machine/store/graph_history.py): who knows someone counts both, under the same rules
NODE_EVENTS = '(SELECT node_id,event_id FROM graph_events UNION ALL SELECT node_id,event_id FROM graph_history_events)'


def took_part(kind, m, mine, slack=()):
    """Whether the owner took part in one signal themselves: wrote it, is at the meeting, or wrote in a shared-inbox
    conversation. Mail that only came in (a newsletter, a CC), an automated one, someone else's group or channel
    message and a support conversation a teammate handled don't. slack: the owner's own Slack user ids."""
    if kind == 'gmail.message':
        sender = (graph.addresses(m.get('from')) or [('', '')])[0][1]
        return ('SENT' in set(m.get('labels') or ()) or sender in mine) and not graph.automated(m)
    if kind == 'calendar.event':
        return m.get('status') != 'cancelled' and any(
            isinstance(a, dict) and (a.get('self') or str(a.get('email') or '').lower() in mine) and a.get('responseStatus') != 'declined'
            for a in m.get('attendees') or ())
    if kind in ('intercom.conversation', 'fleet.intercom'):
        wrote = m.get('admin_emails') if isinstance(m.get('admin_emails'), dict) else {}
        return bool({str(v).lower() for v in wrote.values()} & mine)
    if kind == 'slack.message':
        return m.get('from_me') is True or bool(m.get('user_id')) and m.get('user_id') in slack
    return m.get('from_me') is True


def shared_events(db, node_id, accounts, ok):
    """Someone's signals in the work accounts that may count (ok), newest first. From their own links, each message read
    only when its turn comes: never through an account's messages, however many it has (CROSS JOIN keeps that order)."""
    for (event_id,) in db.execute(f'SELECT e.id FROM {NODE_EVENTS} g CROSS JOIN events e ON e.id=g.event_id WHERE g.node_id=? AND e.deleted=0 '
                                  f'AND e.account_id IN ({",".join("?" * len(accounts))}) ORDER BY e.occurred_at DESC', (node_id, *accounts)):
        row = db.execute('SELECT id,occurred_at,account_id,kind,metadata FROM events WHERE id=?', (event_id,)).fetchone()
        if ok(row):
            yield row


def work_contact(db, node_id, accounts, ok, mine, today, slack=()):
    """(whether the owner works with someone, the day they went quiet since or None), from the messages and meetings in the
    work accounts that may count (ok) alone, newest first and only as many as that takes, 200 at most: a private chat with
    them never says anything here. Quiet as the Graph has it (machine/graph/people.py): silent far longer than usual."""
    days, wrote, engaged, now_ = [], set(), False, (today + dt.timedelta(days=1)).isoformat()
    for row in itertools.islice(shared_events(db, node_id, accounts, ok), 200):
        took = took_part(row['kind'], json.loads(row['metadata'] or '{}'), mine, slack)
        engaged = engaged or took
        if row['occurred_at'] >= now_:
            continue  # a meeting to come
        day = dt.date.fromisoformat(row['occurred_at'][:10])
        if not days or days[-1] != day:
            days.append(day)
        if took and row['kind'] != 'calendar.event':
            wrote.add(day)
        if engaged and ((today - days[0]).days <= QUIET_MIN_DAYS or len(days) > 8 and len(wrote) > 1):
            break
    gaps = sorted((a - b).days for a, b in zip(days[:9], days[1:9]))
    since = (today - days[0]).days if days else 0
    quiet = len(gaps) >= 3 and len(wrote) > 1 and max(QUIET_MIN_DAYS, 3 * gaps[len(gaps) // 2]) < since < 365
    return engaged, days[0].isoformat() if quiet else None


def person_at(db, address):
    """The person with an email address, the first the Graph has: from the index of identifiers (graph_identifiers), as reading
    every person's details for each sender of two weeks was half of a brief."""
    found = [node_id for node_id, _ in graph_identifiers.having(db, ['email:' + address])]
    return db.execute("SELECT * FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?)) ORDER BY rowid LIMIT 1",
                      (json.dumps(found),)).fetchone() if found else None
