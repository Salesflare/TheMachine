"""Whether a message stays with the owner whatever else may go: one check for what isn't a record of the Shared Graph, so has no
visibility() of its own (claims on shared emails, the learnings for The Machine team). True for a thread or conversation set to
Only you by hand, one in an Only you board or project, and one with someone kept private on it. What the review called
sensitive isn't: the owner chose nothing there."""
from __future__ import annotations

import json
import sqlite3

from machine.graph import core as graph
from machine.shared_graph import private


def check(db, own_life=False):
    """row (id, account_id, kind, metadata) -> whether it stays with the owner. own_life: also when the review found it is
    the owner's own life (nothing of that goes to a teammate, not even that it exists). Loaded once, on the first row."""
    loaded = {}

    def load():
        loaded['person'] = private.kept_by_hand(db)
        try:
            loaded['talks'] = private._kept_conversations(db)
        except sqlite3.OperationalError:
            loaded['talks'] = set()  # no Shared Graph here
        try:
            events = set(graph.hidden_event_ids(db)) if graph.hidden_project_ids(db) else set()
        except sqlite3.OperationalError:
            events = set()  # no projects here
        loaded['threads'] = {private.thread_of(e['kind'], json.loads(e['metadata'] or '{}'), e['id']) for e in db.execute(
            'SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(events)),))} if events else set()
        loaded['events'] = events

    def kept(row):
        if not loaded:
            load()
        meta = json.loads(row['metadata'] or '{}')
        thread, talk = private.thread_of(row['kind'], meta, row['id']), private.conversation_of(row['kind'], meta)
        try:
            verdict, hand = tuple(db.execute('SELECT verdict,hand FROM share_threads WHERE thread=?', (thread,)).fetchone() or (None, None))
        except sqlite3.OperationalError:
            verdict = hand = None
        return (hand == 'private' or hand is None and talk is not None and talk in loaded['talks'] or own_life and verdict == 'personal'
                or row['id'] in loaded['events'] or thread in loaded['threads'] or loaded['person'](row))
    return kept


def events(db, ids, kept=None):
    """Which of these messages stay with the owner."""
    kept = kept or check(db)
    return {r['id'] for r in db.execute('SELECT id,account_id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                        (json.dumps(sorted(set(ids))),)).fetchall() if kept(r)}


def cards(db, ids, kept=None):
    """Which of these to-dos came from a message that stays with the owner."""
    kept, out = kept or check(db), set()
    for r in db.execute("SELECT s.id card,e.id,e.account_id,e.kind,e.metadata FROM suggestions s, json_each(coalesce(nullif(s.event_ids,''),'[]')) j "
                        'JOIN events e ON e.id=j.value WHERE s.id IN (SELECT value FROM json_each(?))', (json.dumps(sorted({i for i in ids if i})),)).fetchall():
        if r['card'] not in out and kept(r):
            out.add(r['card'])
    return out
