"""R0 regeneration eval: the one place that names the tables and columns each part may read (protocol section 2), the
cutoff filter (section 3) and the refusal. The frozen copy is opened here, read-only, and only `Reader.rows` queries it:
the rest of the harness never holds the connection.

Purposes: `B` and `C` are the two readers' arms (what may reach their prompts), `sampling` draws the units, `heldout`
builds the held-out check's prompts (a later to-do's own messages, never its decision), `scorer` reads what is scored
against (later decisions, facts) and never reaches a prompt, `judge` reads the facts the blinded judge compares a
finding with (the evidence it reads is what that reader's own prompts held)."""
import datetime as dt
import sqlite3
import urllib.parse

B, C, SAMPLING, HELDOUT, SCORER, JUDGE = 'B', 'C', 'sampling', 'heldout', 'scorer', 'judge'
PROMPTED = (B, C)  # what these read may reach a reader's prompt: always before the cutoff

EVENTS = ('id', 'account_id', 'kind', 'occurred_at', 'title', 'body', 'metadata', 'ingested_at')
SUGGESTION_LINK = ('id', 'event_ids', 'created_at')  # the link only: title, body, status and outcome are today's state
DRAFT_EDITS = ('id', 'suggestion_id', 'old_revision', 'new_revision', 'kind', 'before_subject', 'before_body',
               'after_subject', 'after_body', 'source', 'created_at')

# {table: {purpose: columns}}. A table or column not named here is refused, whatever asks.
ALLOWED = {
    'events': {B: EVENTS, C: EVENTS, SAMPLING: ('id', 'occurred_at', 'metadata'), HELDOUT: EVENTS},
    'suggestions': {C: SUGGESTION_LINK, SAMPLING: SUGGESTION_LINK, HELDOUT: SUGGESTION_LINK},
    'decisions': {C: ('id', 'suggestion_id', 'choice', 'feedback', 'source', 'created_at'),
                  SAMPLING: ('suggestion_id', 'choice', 'created_at'), SCORER: ('suggestion_id', 'choice', 'created_at')},
    'draft_edits': {C: DRAFT_EDITS, SAMPLING: ('suggestion_id', 'created_at'), SCORER: ('suggestion_id', 'created_at')},
    'todo_moves': {C: ('suggestion_id', 'at', 'from_status', 'to_status', 'reason')},
    'action_jobs': {C: ('suggestion_id', 'revision', 'payload', 'status', 'source', 'basis', 'created_at', 'updated_at')},
    'deliveries': {C: ('suggestion_id', 'status', 'updated_at'), SAMPLING: ('suggestion_id', 'status', 'updated_at')},
    'promises': {C: ('id', 'direction', 'who', 'what', 'due', 'event_id', 'created_at')},  # not status: today's state
    'promise_log': {C: ('promise_id', 'at', 'kind', 'detail')},
    'preparation_runs': {C: ('job_id', 'suggestion_id', 'started_at', 'finished_at')},  # never params or result
    'preparation_calls': {C: ('job_id', 'tool', 'started_at', 'finished_at')},
    # The Machine's facts as frozen: the scorer pre-marks "possibly known", the judge reads them for "already known".
    # Never in a reader's prompt.
    'facts': {SCORER: ('id', 'text', 'source', 'created_at', 'removed_at'), JUDGE: ('text', 'created_at', 'removed_at')},
}
# Each row's own timestamps: a row counts as before the cutoff only when every one it has is (an empty one, such as a
# run not finished, is no later than the row's start).
TIMES = {'events': ('occurred_at', 'ingested_at'), 'suggestions': ('created_at',), 'decisions': ('created_at',),
         'draft_edits': ('created_at',), 'todo_moves': ('at',), 'action_jobs': ('created_at', 'updated_at'),
         'deliveries': ('updated_at',), 'promises': ('created_at',), 'promise_log': ('at',),
         'preparation_runs': ('started_at', 'finished_at'), 'preparation_calls': ('started_at', 'finished_at'),
         'facts': ('created_at',)}
# Read to filter, never handed back: events are rewritten in place, so only first versions that are not deleted count.
FILTER_ONLY = {'events': ('deleted', 'version')}


class Refused(Exception):
    """A trust check failed: a table, column, purpose or write the allowlist does not allow. It stops the run."""


def at(value):
    """An aware datetime of a stored time; None for an empty one. A time without an offset is UTC."""
    if not value:
        return None
    when = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    return when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)


def open_copy(path):
    """The frozen copy, read-only twice over: the file opened with mode=ro and the connection set to query_only."""
    db = sqlite3.connect(f'file:{urllib.parse.quote(str(path))}?mode=ro', uri=True)
    db.execute('PRAGMA query_only=1')
    return db


class Reader:
    """Rows of the frozen copy for one purpose. Sealed values open in memory with `sealer`; one that does not open is
    left out of the row and counted as redacted. Left-out rows are counted by (table, reason)."""

    def __init__(self, path, cutoff, sealer):
        self._db, self.cutoff, self._sealer = open_copy(path), cutoff, sealer
        self.left_out = {}

    def close(self):
        self._db.close()

    def _count(self, table, reason, rowid):
        self.left_out.setdefault((table, reason), set()).add(rowid)  # each row once, however often it is read

    def left_out_counts(self):
        return {key: len(rows) for key, rows in sorted(self.left_out.items())}

    def rows(self, purpose, table, columns, where=None, when='before'):
        """[dict] of `columns` of `table` for `purpose`, rows matching `where` ({column: value or list}), and by time:
        'before' the cutoff (the readers' arms always), 'after' it, or 'any'."""
        allowed = ALLOWED.get(table, {}).get(purpose)
        if allowed is None:
            raise Refused(f'{table} is not readable for {purpose}')
        where = where or {}
        asked = set(columns) | set(where)
        if asked - set(allowed):
            raise Refused(f'{table}: {sorted(asked - set(allowed))} not readable for {purpose}')
        if purpose in PROMPTED and when != 'before':
            raise Refused(f'{purpose} reads only before the cutoff')
        if when not in ('before', 'after', 'any'):
            raise Refused(f'no such time filter: {when}')
        times = TIMES[table]
        read = list(dict.fromkeys([*columns, *times, *FILTER_ONLY.get(table, ())]))
        sql, params = f'SELECT rowid,{",".join(read)} FROM {table}', []
        terms = []
        for column, value in where.items():
            values = list(value) if isinstance(value, (list, tuple, set, frozenset)) else [value]
            if not values:
                return []
            terms.append(f'{column} IN ({",".join("?" * len(values))})')
            params += values
        if terms:
            sql += ' WHERE ' + ' AND '.join(terms)
        try:
            fetched = self._db.execute(sql + ' ORDER BY rowid', params).fetchall()
        except sqlite3.OperationalError as error:
            raise Refused(f'{table}: {type(error).__name__}') from None
        out = []
        for rowid, *values in fetched:
            row = dict(zip(read, values))
            if table == 'events' and (row['deleted'] or row['version'] != 1):
                self._count(table, 'deleted' if row['deleted'] else 'rewritten', rowid)
                continue
            stamps = [at(row[t]) for t in times]
            late = any(s and s >= self.cutoff for s in stamps)
            if when == 'before' and late:
                self._count(table, 'after_cutoff', rowid)
                continue
            if when == 'after' and not late:
                continue
            opened = {}
            for column in columns:
                try:
                    opened[column] = self._sealer.open_any(row[column]) if self._sealer else row[column]
                except ValueError:  # message_seal.SealError: a value that does not open is redacted, never guessed
                    opened[column] = None
                    self._count(table, 'redacted', rowid)
            out.append(opened)
        return out

    def write(self, sql):
        """Any write on the copy: refused by the connection, and a trust violation (the tests call this)."""
        try:
            self._db.execute(sql)
        except sqlite3.OperationalError:
            raise Refused('a write to the frozen copy') from None
        raise Refused('a write to the frozen copy went through')
