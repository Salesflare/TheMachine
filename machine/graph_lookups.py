"""What the sources (machine/sources/) ask the Graph: which addresses are meeting rooms, and what a Slack member is called.
Reads of the Graph's tables, nothing of machine/graph/core.py's own, so the sources need not import it. machine/graph/core.py hands these names out too (graph.slack_names)."""
from __future__ import annotations

import json
import re
import sqlite3

from machine.kinds import KINDS
from machine.names import SERVICES
from machine.slack_names import SLACK_MEMBER

LAYER = 1  # small reads of the Graph's tables, for the sources and everything above them

# Never a person's name: each kind's ("Slack", "GitHub", machine/kinds.py) and each service's ("Stripe", machine/names.py)
SOURCE_NAMES = frozenset({row['name'] for row in KINDS.values() if row['name']} | set(SERVICES.values()))

_WHO = (" FROM graph_nodes n WHERE n.kind='person' AND n.id IN "
        '(SELECT node_id FROM graph_identifiers WHERE identifier IN (SELECT value FROM json_each(?))) ORDER BY n.rowid')
READS = {'n.name,n.info': 'SELECT n.name,n.info' + _WHO, 'n.*': 'SELECT n.*' + _WHO}  # the columns a reader asks for


def people_with(db, columns, identifiers, scan, scan_args=()):
    """graph_nodes rows (`columns`, of `n`: one of READS) for the people with any of these identifiers, in the order a
    pass over graph_nodes reads them (rowid). `scan` with `scan_args`: that pass, for a database without the table (an
    old one, or dropped)."""
    identifiers = [str(i) for i in identifiers]
    if not identifiers:
        return []
    try:
        return db.execute(READS[columns], (json.dumps(identifiers),)).fetchall()
    except sqlite3.OperationalError as error:
        if 'graph_identifiers' not in str(error):
            raise
        return db.execute(scan, list(scan_args)).fetchall()


def resources(db):
    """Identifiers (email:…) of meeting rooms and other things booked on invites: never people in the graph."""
    try:
        return {r[0] for r in db.execute('SELECT identifier FROM graph_resources WHERE resource=1')}
    except sqlite3.OperationalError:
        return set()


def not_resources(db):
    """Identifiers the owner said are no meeting room (graph resource false): a room-like address or name stays a person."""
    try:
        return {r[0] for r in db.execute("SELECT identifier FROM graph_resources WHERE resource=0 AND source='owner'")}
    except sqlite3.OperationalError:
        return set()


def slack_names(db, ids):
    """{Slack member id: name}: the name the people graph shows for them (the name from their mail over a lower-case
    Slack handle; one matched by their email too), else the one Slack's users.info gave (identity_names), else the
    name kept for one who is no person (slack_members.label: an app, the owner, a former member). Unknown ones are left
    out."""
    ids = sorted({i for i in ids if isinstance(i, str) and re.fullmatch(r'[UW][A-Z0-9]{8,11}', i)})
    if not ids:
        return {}
    try:
        found_rows = db.execute('SELECT identifier,name,email FROM identity_names WHERE identifier IN (SELECT value FROM json_each(?))',
                                (json.dumps(['slack:' + i for i in ids]),)).fetchall()
        names = {r[0].split(':', 1)[1]: r[1] for r in found_rows if r[1]}
        emails = {r[0].split(':', 1)[1]: str(r[2]).lower() for r in found_rows if r[2]}
        likes = ['%"slack:' + i + '"%' for i in ids] + ['%"email:' + e + '"%' for e in sorted(set(emails.values()))]
        rows = people_with(db, 'n.name,n.info', ['slack:' + i for i in ids] + ['email:' + e for e in sorted(set(emails.values()))],
                           "SELECT name,info FROM graph_nodes WHERE kind='person' AND EXISTS(SELECT 1 FROM json_each(?) l WHERE info LIKE l.value)", (json.dumps(likes),))
        labels = {r[0]: r[1] for r in db.execute("SELECT user_id,label FROM slack_members WHERE label>'' AND user_id IN (SELECT value FROM json_each(?))", (json.dumps(ids),))}
    except sqlite3.OperationalError:
        return {}  # no graph tables yet
    for name, info in rows:
        try:
            found = set(json.loads(info or '{}').get('identifiers') or ())
        except ValueError:
            continue
        if name and name not in SOURCE_NAMES and not SLACK_MEMBER.fullmatch(name):
            names.update({i: name for i in ids if 'slack:' + i in found or ('email:' + emails[i] if i in emails else None) in found})
    return {**{i: label for i, label in labels.items() if label}, **names}
