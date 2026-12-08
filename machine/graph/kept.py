"""What a Graph build keeps for the next one, so a rebuild redoes only what changed.

graph_history_records: per history row (machine/store/graph_history.py), what the identities pass reads of it: its
metadata's KEYS only, and the identifiers and names on it (graph.touches) with the one fact about the rest of the mail
they rest on (whether its sender is someone the owner wrote to). Its mark is the row as stored (account, kind, time and
the still sealed metadata), the code that made the record and the owner's own addresses: a row whose mark is the same
is read from here, without opening the message; the rest are opened. The record is sealed as messages are
(message_seal.DERIVED). Deleting someone permanently takes every record (forget); a row goes with its message or
account (inventory.LINKS), or at the next publish once it is no longer history the Graph counts.

graph_probable (machine/graph/projects.py): per signal with labeled look-alike candidates, the projects its vector
matched (cosine >= PROBABLE) and a mark of everything that answer was computed from: its own vector, and each
candidate's vector and open projects. A later build compares again only where the mark differs (a new label, a vector
made again, someone joined or told apart, a project closed). Only event and project ids and digests: no text, no identities. A row leaves at the
publish of the first build that no longer has its event as a candidate (deleted, labeled, out of the horizon).

Once a week every row counts as stale (fresh_since): the first build after Sunday 04:00 in the owner's time zone,
after the night's heavy hours, computes everything again, as a build without anything kept does."""
import datetime as dt
import functools
import hashlib
import json
import pathlib
import sqlite3

import message_seal
from graph import parse_time
from machine.store import graph_history

REFRESH_WEEKDAY, REFRESH_HOUR = 6, 4  # Sunday 04:00, the owner's time
# The metadata keys the Graph's readers name (tests/test_graph_kept.py reads their code for them): a record keeps only
# these, so no build holds a year of mail headers whole
KEYS = frozenset('''
    about all_day attendees author author_id auto_submitted bot_id calendar_event_id card_id cc channel_id channel_name
    chat_id chat_kind chat_name comment_id contact_email contact_ids contact_name contacts conversation_id
    conversation_type created crm_account customer_name edited emails expires_at file_id from from_email from_me
    from_name group headline host ical_uid in-reply-to issue_id labels list_id list_unsubscribe machine me media meeting
    member_id message-id message_ts name number organizer original_from precedence quote_author quote_sent_at
    recurring_event_id reply-to reply_to_account repo screen_name sender sender_display sender_id sent_at status subtype
    task_id text thread_id thread_ts to updated user_id username verified_sender'''.split())
MADE_BY = ('graph.py', 'signal_store.py', 'mail_senders.py', 'machine/graph/identities.py', 'machine/graph/kept.py')  # a record's code
CHUNK = 500


@functools.cache
def _code():
    root = pathlib.Path(__file__).resolve().parents[2]
    return hashlib.blake2b(b''.join((root / name).read_bytes() for name in MADE_BY), digest_size=16).digest()


def history(db, horizon, owner, fresh, metadata):
    """The history rows a build counts, from max(horizon, since) on, as [(id, account, kind, occurred_at, metadata)]
    with the metadata's KEYS only (metadata(text) opens one), and {id: (mark, (touches, probe) kept or None, at kept or
    None)}. A row kept since `fresh` with the same mark comes from its record; only the others are opened."""
    start = graph_history.since(db)
    if not start:
        return [], {}
    context = (_code(), *(sorted(s) for s in (owner.emails, owner.team, owner.domains, owner.slack, owner.handles, owner.phones)))
    raw = db.cursor()
    raw.row_factory = None  # as stored: nothing opened to tell whether a row changed
    rows = {r[0]: (digest(context, *r[1:]), *r[1:4]) for r in raw.execute(
        graph_history.COLUMNS + 'occurred_at>=? ORDER BY occurred_at', (max(start, horizon),))}
    try:
        stored = {r[0]: (bytes(r[1]), r[2]) for r in raw.execute('SELECT event_id,mark,at FROM graph_history_records WHERE at>=?', (fresh,))}
    except sqlite3.OperationalError:  # an older database: nothing kept
        stored = {}
    hits = [e for e, row in rows.items() if stored.get(e, (None,))[0] == row[0]]
    opened, info, pool = {}, {}, {}
    share = lambda value: pool.setdefault(value, value) if isinstance(value, str) else value  # noqa: E731  one copy of a repeated name
    for begin in range(0, len(hits), CHUNK):
        chunk = hits[begin:begin + CHUNK]
        for event_id, record in db.execute(f"SELECT event_id,record FROM graph_history_records WHERE event_id IN ({','.join('?' * len(chunk))})", chunk):
            m, touches, probe = json.loads(record)
            opened[event_id] = m
            info[event_id] = (rows[event_id][0], None if touches is None else ([tuple(map(share, t)) for t in touches], probe), stored[event_id][1])
    for r in graph_history.opened(db, [e for e in rows if e not in opened]):
        m = metadata(r[4])
        opened[r[0]] = {k: v for k, v in m.items() if k in KEYS} if isinstance(m, dict) else None
        info[r[0]] = (rows[r[0]][0], None, None)
    out = [(e, share(account), share(kind), parse_time(at), opened[e]) for e, (_, account, kind, at) in rows.items() if opened.get(e) is not None]
    return out, {e: info[e] for e, *_ in out}


def records(old, kept, made, at):
    """What the publish keeps of this build's history rows: {id: (mark, account, at, record), or None when as kept}.
    made: {id: (touches, probe)} the identities pass worked out again."""
    out = {}
    for event_id, account, _, _, m in old:
        mark, had, since = kept[event_id]
        if since is not None and event_id not in made:
            out[event_id] = None
        else:
            touches, probe = made.get(event_id) or had or (None, None)
            out[event_id] = (mark, account, at if since is None else since, json.dumps([m, touches, probe], separators=(',', ':')))
    return out


def forget(db):
    """Someone deleted permanently (graph.forget): every record goes with what it held of them. The next build makes
    them again from the messages that stay (a mail they were copied on holds their address, as that message does), and
    drops them from what it reads, as from any message."""
    db.execute('DELETE FROM graph_history_records')


def fresh_since(current, tz):
    """The moment of the weekly full rebuild before `current`, in epoch seconds: a row kept from before it is stale."""
    local = current.astimezone(tz)
    start = local.replace(hour=REFRESH_HOUR, minute=0, second=0, microsecond=0) - dt.timedelta(days=(local.weekday() - REFRESH_WEEKDAY) % 7)
    return int((start if start <= local else start - dt.timedelta(days=7)).timestamp())


def digest(*parts):
    return hashlib.blake2b(repr(parts).encode(), digest_size=16).digest()


def probable(db, since):
    """{event_id: (mark, project ids, at)} kept by earlier builds, fresh since `since` only."""
    try:
        rows = db.execute('SELECT event_id,mark,projects,at FROM graph_probable WHERE at>=?', (since,)).fetchall()
    except sqlite3.OperationalError:  # before the first publish made it
        return {}
    return {r[0]: (bytes(r[1]), set(json.loads(r[2])), r[3]) for r in rows}


def publish(db, probable_rows, history_rows):
    """This build's rows in place of the last ones (graph.ensure made the tables); only what changed is written.
    history_rows None: a build without history, which leaves its records as they are."""
    publish_probable(db, probable_rows)
    if history_rows is None:
        return
    had = {r[0] for r in db.execute('SELECT event_id FROM graph_history_records')}
    db.executemany('DELETE FROM graph_history_records WHERE event_id=?', [(e,) for e in had - set(history_rows)])
    # sealed here, as the table's guard would (message_seal.DERIVED), so a first build writes each row once
    seal = db.sealer.seal if getattr(db, 'sealer', None) and message_seal.is_protected(db) else str
    db.executemany('INSERT OR REPLACE INTO graph_history_records(event_id,mark,account_id,at,record) VALUES(?,?,?,?,?)',
                   [(e, mark, account, at, seal(record)) for e, row in history_rows.items() if row is not None for mark, account, at, record in (row,)])


def publish_probable(db, rows):
    """{event_id: (mark, project ids, at)}."""
    had = {r[0]: (bytes(r[1]), r[2], r[3]) for r in db.execute('SELECT event_id,mark,projects,at FROM graph_probable')}
    wanted = {e: (mark, json.dumps(sorted(ids)), at) for e, (mark, ids, at) in rows.items()}
    db.executemany('DELETE FROM graph_probable WHERE event_id=?', [(e,) for e in had if e not in wanted])
    db.executemany('INSERT OR REPLACE INTO graph_probable(event_id,mark,projects,at) VALUES(?,?,?,?)',
                   [(e, *v) for e, v in wanted.items() if had.get(e) != v])
