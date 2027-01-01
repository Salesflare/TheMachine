"""Earlier readings of a signal, and when it was first seen (docs/intelligence.md, "Earlier readings").

`events` holds the latest reading of each signal. A source that changes one (an edited chat message, a moved meeting,
a guest who answered, a conversation that grew) makes the sync overwrite it. Before that, `keep` copies the reading
that is about to go into `event_versions`, in the same transaction as the overwrite: both happen or neither does.

- One row per reading that was replaced: (`event_id`, `version`) is the event's own version number, so a replayed
  page adds nothing, and A, then B, then A again leaves A, B and the current A, in order.
- A reading whose content is the same as the stored one never gets here: the sync skips it before any write.
- The row is copied inside SQLite as it is stored: sealed stays sealed (machine/message_seal.py) and nothing is opened.
- `seen_at` is when The Machine first had that reading, `replaced_at` when the next one came.
- `events.first_seen_at` is when The Machine first had the signal at all. It is set once and a trigger refuses a
  change. A row from before this column keeps it empty; `first_seen` answers for it only when that is provable
  (never updated, so its `ingested_at` is still the first one) and says None otherwise.

Deletion wins over keeping:
- A signal deleted at its source (a deleted mail, a message deleted for everyone, a disappearing message whose timer
  ran out, a note the owner removed) has every earlier reading cleared: title, text, metadata and content hash go,
  the times and the version numbers stay (`state` 'cleared').
- A canceled meeting is a change of status: its text goes in every reading, as it does on the event, and its title,
  time and guests stay (`state` 'text_cleared').
- An event that is deleted (Delete permanently, an exclusion, a forgotten sender, Work Fleet removal, a merged twin)
  takes its readings with it: a trigger on `events`, so no way of deleting an event can leave them behind.

Deleted or revoked at the source (the sources guide, "Deleted at the source"): one rule for every source. The text is
cleared, as above, and a tombstone keeps that it existed and when it went, without content: one `source_deletions`
row per event (its id, account, source id, kind, when it happened, when the deletion was seen, and `deletion_kind`,
'deleted' or 'revoked'; the first one seen stays). A collector says a signal is gone with `gone` on the event
(`gone_kind`); a chat message marked `revoked` counts too. A canceled meeting is not one: it is a change of status
and keeps its title and time. The tombstone goes with its event (a trigger), as the readings do.

Every UPDATE of what an event says either calls `keep` first or says in one line why it is not a version
(`# not a version: ...`); tests/test_architecture.py (EarlierReadings) fails for one that does neither.

No cap on evidence. EPHEMERAL names the only kinds with one: a phone notification that keeps updating and The
Machine's own log lines, which tick like counters. They keep the newest EPHEMERAL_KEPT readings; what is dropped
leaves one marker row without content (`state` 'gap', `dropped` readings, from `seen_at` to `replaced_at`).

Nothing reads these rows into a prompt, a draft, search, the similarity index or sharing: only `readings` here does,
for the owner's own Machine. `changed_lines` compares with one to pick lines of the current reading; what it said before
stays here. The portable copy for another AI (machine/export/knowledge.py) reads only the version
numbers and times of a non-private source's earlier readings, never what they said. `"keep_versions": false` in config.json stops new
rows (`keeps`); clearing and deleting go on regardless."""
import collections
import difflib
import json

# A phone notification's updates, and the Machine's own lines about itself (gateway.alert, machine.system_log,
# machine.fault and the like): no one's message, re-read from its logs, and updated as a count goes up
EPHEMERAL = ('android.notification',)
EPHEMERAL_PREFIXES = ('gateway.', 'machine.')
EPHEMERAL_KEPT = 50

COMPARED_LINES, COMPARED_PAIRS = 2000, 100_000  # changed_lines, between the first and the last change: lines a side, and pairs of equal lines

COLUMNS = 'kind,occurred_at,title,body,metadata,deleted,content_hash'
# In SQL on events, in the UPDATE that replaces a reading: the first-seen time stays, and a row from before the
# column takes the one time that is provably its first (never updated: ingested_at is still the first one)
FIRST_SEEN_KEPT = 'first_seen_at=COALESCE(first_seen_at,CASE WHEN version=1 THEN ingested_at END)'


def ensure(db):
    """The table, the events.first_seen_at column and the two triggers (after any rebuild of `events`)."""
    db.execute('CREATE TABLE IF NOT EXISTS event_versions(event_id INTEGER NOT NULL,version INTEGER NOT NULL,seen_at TEXT NOT NULL,'
               'replaced_at TEXT NOT NULL,kind TEXT NOT NULL,occurred_at TEXT NOT NULL,title TEXT NOT NULL,body TEXT NOT NULL,'
               "metadata TEXT NOT NULL,deleted INTEGER NOT NULL DEFAULT 0,content_hash TEXT NOT NULL,state TEXT NOT NULL DEFAULT 'kept',"
               'dropped INTEGER NOT NULL DEFAULT 0,PRIMARY KEY(event_id,version))')
    if 'first_seen_at' not in {r[1] for r in db.execute('PRAGMA table_info(events)')}:
        db.execute('ALTER TABLE events ADD COLUMN first_seen_at TEXT')
    db.execute('CREATE TRIGGER IF NOT EXISTS event_versions_gone AFTER DELETE ON events BEGIN '
               'DELETE FROM event_versions WHERE event_id=old.id; END')
    db.execute('CREATE TRIGGER IF NOT EXISTS events_first_seen_kept BEFORE UPDATE OF first_seen_at ON events '
               'WHEN old.first_seen_at IS NOT NULL AND new.first_seen_at IS NOT old.first_seen_at BEGIN '
               "SELECT RAISE(ABORT,'events.first_seen_at is set once'); END")
    db.execute('CREATE TABLE IF NOT EXISTS source_deletions(event_id INTEGER PRIMARY KEY,account_id TEXT NOT NULL,source_id TEXT NOT NULL,'
               'kind TEXT NOT NULL,occurred_at TEXT,deleted_at TEXT NOT NULL,deletion_kind TEXT NOT NULL)')
    db.execute('CREATE TRIGGER IF NOT EXISTS source_deletions_gone AFTER DELETE ON events BEGIN '
               'DELETE FROM source_deletions WHERE event_id=old.id; END')


GONE = ('deleted', 'revoked')  # what a source can say of a signal: deleted (a mail, a Slack message, a note), revoked (for everyone)


def canceled(event):
    """A canceled meeting: a change of status, never a deletion (it keeps its title, time and guests)."""
    return event.get('kind') == 'calendar.event' and isinstance(event.get('metadata'), dict) and event['metadata'].get('status') == 'cancelled'


def gone_kind(event):
    """'deleted' or 'revoked' when the source deleted or revoked this signal, else None: a canceled meeting, and a chat
    row kept deleted only because it has nothing to read (a placeholder, a notice), are not deletions."""
    if not event.get('deleted') or canceled(event):
        return None
    if event.get('gone') in GONE:
        return event['gone']
    meta = event.get('metadata')
    return 'revoked' if isinstance(meta, dict) and meta.get('revoked') is True else None


# What a message's metadata can say of its content: what it wrote apart from a quote, its files, photo and voice note, the
# documents and people it names, a booking read from it
WORDS = ('own_text', 'attachments', 'attachment_fallback', 'photo', 'voice', 'mentions', 'documents', 'bookings', 'poll')


def emptied(event):
    """A signal its source deleted or revoked, without its words: they go from here however the source announced it."""
    meta = event.get('metadata')
    return {**event, 'title': '', 'body': '', **({'metadata': {k: v for k, v in meta.items() if k not in WORDS}} if isinstance(meta, dict) else {})}


def tombstone(db, event_id, event, at, how):
    """That this signal existed and when its source deleted it, without what it said; the first one seen stays."""
    db.execute('INSERT OR IGNORE INTO source_deletions(event_id,account_id,source_id,kind,occurred_at,deleted_at,deletion_kind) '
               'VALUES(?,?,?,?,?,?,?)', (event_id, event['account_id'], event['source_id'], event['kind'], event.get('occurred_at'), at, how))


def keeps(config):
    """Earlier readings are kept unless config.json says "keep_versions": false."""
    return (config or {}).get('keep_versions') is not False


def ephemeral(kind):
    return kind in EPHEMERAL or str(kind or '').startswith(EPHEMERAL_PREFIXES)


def keep(db, event_id, at):
    """The stored reading of this event, about to be replaced at `at`, in the caller's transaction."""
    db.execute(f'INSERT OR IGNORE INTO event_versions(event_id,version,seen_at,replaced_at,{COLUMNS}) '
               f'SELECT id,version,ingested_at,?,{COLUMNS} FROM events WHERE id=?', (at, event_id))


def bound(db, event_id):
    """An ephemeral signal keeps its newest EPHEMERAL_KEPT readings; the rest become one marker without content."""
    over = db.execute("SELECT count(*) FROM event_versions WHERE event_id=? AND state!='gap'", (event_id,)).fetchone()[0] - EPHEMERAL_KEPT
    if over <= 0:
        return 0
    gone = db.execute("SELECT version,seen_at,replaced_at FROM event_versions WHERE event_id=? AND state!='gap' ORDER BY version LIMIT ?",
                      (event_id, over)).fetchall()
    gap = db.execute("SELECT version,seen_at,dropped FROM event_versions WHERE event_id=? AND state='gap'", (event_id,)).fetchone()
    db.execute('DELETE FROM event_versions WHERE event_id=? AND version<=?', (event_id, gone[-1][0]))
    db.execute("INSERT INTO event_versions(event_id,version,seen_at,replaced_at,kind,occurred_at,title,body,metadata,content_hash,state,dropped) "
               "VALUES(?,?,?,?,'','','','','{}','','gap',?)",
               (event_id, gone[-1][0], gap[1] if gap else gone[0][1], gone[-1][2], (gap[2] if gap else 0) + len(gone)))
    return len(gone)


def clear(db, event_id, text_only=False):
    """Deleted at its source: no earlier reading keeps what it said. text_only: a canceled meeting, whose text goes
    and whose title, time and guests stay, as on the event itself."""
    if text_only:
        db.execute("UPDATE event_versions SET body='',content_hash='',state='text_cleared' WHERE event_id=? AND state='kept'", (event_id,))
    else:
        db.execute("UPDATE event_versions SET title='',body='',metadata='{}',content_hash='',state='cleared' "
                   "WHERE event_id=? AND state IN ('kept','text_cleared')", (event_id,))


def without(db, event_id, key, opened=str, sealed=str):
    """An event's earlier readings without one metadata key (a canceled meeting's files: calendar.py), each opened and
    sealed again as stored (opened, sealed: the store's sealer when protected)."""
    for version, metadata in db.execute('SELECT version,metadata FROM event_versions WHERE event_id=?', (event_id,)).fetchall():
        try:
            meta = json.loads(opened(metadata) or '{}')
        except ValueError:
            continue
        if isinstance(meta, dict) and meta.pop(key, None) is not None:
            text = json.dumps(meta, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
            db.execute('UPDATE event_versions SET metadata=? WHERE event_id=? AND version=?', (sealed(text), event_id, version))


def first_seen(row):
    """When The Machine first had this event (a row with first_seen_at, version and ingested_at), None when unknown:
    one updated before the column existed lost that time, and it is never guessed."""
    return row['first_seen_at'] or (row['ingested_at'] if row['version'] == 1 else None)


def changed_lines(db, row):
    """What a signal's current text (row: its events row) has that its last reviewed reading didn't: the new and changed
    lines, each stretch with the line before and after it; '' when lines only went or spacing changed. None when that
    reading isn't here, or too much of a long note changed to compare. Only current lines are given, never what it said before."""
    old = db.execute("SELECT body FROM event_versions WHERE event_id=? AND version=? AND state='kept' AND deleted=0",
                     (row['id'], row['analyzed_version'])).fetchone() if row.get('analyzed_version') else None
    if not old:
        return None
    before, now = ([line for line in text.splitlines() if line.strip()] for text in (old[0], row['body']))
    plain = [[' '.join(line.split()) for line in lines] for lines in (before, now)]
    was, new = plain
    same = next((n for n, (a, b) in enumerate(zip(was, new)) if a != b), min(len(was), len(new)))  # the common start
    was, new = was[same:], new[same:]
    tail = next((n for n, (a, b) in enumerate(zip(reversed(was), reversed(new))) if a != b), min(len(was), len(new)))  # and end
    was, new = was[:len(was) - tail], new[:len(new) - tail]
    if max(len(was), len(new)) > COMPARED_LINES or sum(n * new.count(line) for line, n in collections.Counter(was).items()) > COMPARED_PAIRS:
        return None  # comparing takes the square of these: seconds, in a review's read
    spans = []
    for tag, _, _, start, end in difflib.SequenceMatcher(None, was, new, autojunk=False).get_opcodes():
        if tag in ('insert', 'replace'):
            start, end = max(same + start - 1, 0), min(same + end + 1, len(now))
            if spans and start <= spans[-1][1]:
                spans[-1][1] = end
            else:
                spans.append([start, end])
    return '\n[…]\n'.join('\n'.join(now[a:b]) for a, b in spans)


def events_changed(db, since):
    """(row, its readings from `since` on, oldest first) of each calendar event replaced since then that was or is still to come at that
    moment: what it said before and what it says now (machine/routines/consequences.py). The first reading is the one that was replaced."""
    rows = db.execute("SELECT id,account_id,source_id FROM events WHERE kind='calendar.event' AND occurred_at>=? AND +ingested_at>=? AND +version>1", (since, since)).fetchall()
    moved = db.execute("SELECT e.id,e.account_id,e.source_id FROM event_versions v JOIN events e ON e.id=v.event_id WHERE v.kind='calendar.event' AND v.replaced_at>=? "
                       'AND v.occurred_at>=? AND e.occurred_at<? GROUP BY e.id', (since, since, since)).fetchall()  # put back to a moment before it
    for row in [*rows, *moved]:
        found = [r for r in readings(db, row['id']) if r['current'] or r['replaced_at'] >= since]
        if len(found) > 1:
            yield row, found


def readings(db, event_id):
    """Every reading of an event the Machine still has, oldest first, the current one last ('current': True)."""
    out = [{**dict(r), 'current': False} for r in db.execute(
        f'SELECT version,seen_at,replaced_at,{COLUMNS},state,dropped FROM event_versions WHERE event_id=? ORDER BY version', (event_id,))]
    now = db.execute(f'SELECT version,ingested_at seen_at,{COLUMNS} FROM events WHERE id=?', (event_id,)).fetchone()
    if now:
        out.append({**dict(now), 'replaced_at': None, 'state': 'kept', 'dropped': 0, 'current': True})
    return out
