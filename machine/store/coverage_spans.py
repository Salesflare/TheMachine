"""Which periods of each account were read (docs/intelligence.md, "Coverage spans").

A connection's checkpoint (`checkpoints`) holds one state that each successful read overwrites, and its sync receipts
(`sync_activity`) go after 30 days. So nobody could later tell which weeks an account was read in, and which it was
not. Each successful read now also extends a dated span of its account, taken from the checkpoint before that is
overwritten, in the same transaction as the page:

- `coverage_spans`: one row per stretch of reading without a pause longer than `quiet` (QUIET_MIN, or three times
  the account's poll when that is longer). `started_at` and `ended_at` are when the reads happened; `oldest_at` and
  `newest_at` the times of the oldest and newest message read in it; `reads` the successful reads, `signals` the
  messages that were new or changed, `set_aside` the rows a source could not take (the checkpoint's `skipped_rows`,
  machine/sources/rows.py) and `excluded` what was read and left out. `mode` is `live` (the sync) or `history` (a backfill of
  older mail, machine/app/history.py), which have their own spans.
- `coverage_span_counts`: what was set aside or excluded, by what, as references in rows: `tally_kind`
  (`set_aside` or `excluded`) and the (`kind`, `ref_id`, `version`) of the cause, with a count. Kinds: `skip_reason`
  (a source's reason for a row it could not take), `owner_rule` (the owner's own exclusion rule: its position in
  the account's `exclude` list, and a hash of the rule as `version`, so an edited rule counts apart), `default_rule`
  (one of machine/sources/exclusions.py's own, by name; the phone's connected apps as
  'android_connected_apps:<connection id>' with the rule's version), `source_filter` (a source's own filter, by service) and
  `forgotten_person` (someone the owner deleted permanently, never named). Numbers only: no message text, title,
  sender or rule text is kept here.

A read that follows the span's end within `quiet` extends it, so a Machine that reads all year keeps one row per
account and mode, plus one per pause: a connection that was off for a week shows as two spans with the week between
them (`gaps`). Rows have no timer: they are the record of when the Machine was looking.

They go with their account: a Work Fleet removal sweeps them by `account_id` (work_removal.purge, both tables have
the column), a deleted span takes its counts (a trigger), and deleting the account deletes the whole database. A
connection that is removed keeps them, as it keeps its checkpoint and what it brought in. A covered Fleet share's
spans stay its own (shared_connectors.OWN_HISTORY)."""
import datetime as dt
import hashlib
import json

from machine.sources.exclusions import DEFAULT_RULES

QUIET_MIN = 6 * 3600  # seconds without a read before a span ends: longer than any normal wait between reads
POLL = 300  # the poll when neither the account nor config.json sets poll_seconds (machine/app/sync.py)
MODES = ('live', 'history')


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS coverage_spans(id INTEGER PRIMARY KEY,account_id TEXT NOT NULL,mode TEXT NOT NULL,'
               'started_at TEXT NOT NULL,ended_at TEXT NOT NULL,reads INTEGER NOT NULL DEFAULT 0,signals INTEGER NOT NULL DEFAULT 0,'
               'oldest_at TEXT,newest_at TEXT,set_aside INTEGER NOT NULL DEFAULT 0,excluded INTEGER NOT NULL DEFAULT 0)')
    db.execute('CREATE INDEX IF NOT EXISTS coverage_spans_account ON coverage_spans(account_id,mode,ended_at)')
    db.execute('CREATE TABLE IF NOT EXISTS coverage_span_counts(span_id INTEGER NOT NULL,account_id TEXT NOT NULL,tally_kind TEXT NOT NULL,'
               "kind TEXT NOT NULL,ref_id TEXT NOT NULL,version TEXT NOT NULL DEFAULT '',count INTEGER NOT NULL,"
               'PRIMARY KEY(span_id,tally_kind,kind,ref_id,version))')
    db.execute('CREATE TRIGGER IF NOT EXISTS coverage_span_counts_gone AFTER DELETE ON coverage_spans BEGIN '
               'DELETE FROM coverage_span_counts WHERE span_id=old.id; END')


def when(value):
    """A stored time as an aware datetime, None when it is not one."""
    try:
        found = dt.datetime.fromisoformat(str(value))
    except ValueError:
        return None
    return found if found.tzinfo else found.replace(tzinfo=dt.timezone.utc)


def quiet(config, account_id):
    """Seconds without a read after which an account's span ends: QUIET_MIN, or three polls when that is longer."""
    config = config or {}
    account = next((a for a in config.get('accounts') or () if isinstance(a, dict) and a.get('id') == account_id), {})
    try:
        poll = float(account.get('poll_seconds', config.get('poll_seconds', POLL)))
    except (TypeError, ValueError):
        poll = POLL
    return max(QUIET_MIN, 3 * poll)


def service(config, account_id):
    return next((str(a.get('service') or '') for a in (config or {}).get('accounts') or ()
                 if isinstance(a, dict) and a.get('id') == account_id), '')


def rule_ref(rules, index):
    """(kind, ref_id, version) of the exclusion rule at `index` of an account's rules: a default one by its name, an
    owner's own by its place in the list and a hash of what it says."""
    rule = rules[index]
    name = next((n for n, d in DEFAULT_RULES.items() if d == rule), None)
    if name:
        return 'default_rule', name, ''
    return 'owner_rule', str(index), hashlib.sha256(json.dumps(rule, sort_keys=True, default=str).encode()).hexdigest()[:12]


def times(events):
    """(oldest, newest) message time of a page as UTC ISO text, (None, None) for none that can be read."""
    found = [t.astimezone(dt.timezone.utc) for e in events if (t := when(e.get('occurred_at') or ''))]
    return (min(found).isoformat(), max(found).isoformat()) if found else (None, None)


def set_aside(before, after):
    """{reason: rows} the checkpoint's `skipped_rows` (rows.Skips.note, kept across pages) grew by in this read."""
    before = before if isinstance(before, dict) else {}
    after = after if isinstance(after, dict) else {}
    out = {}
    for reason, n in after.items():
        try:
            grew = int(n) - int(before.get(reason) or 0)
        except (TypeError, ValueError):
            continue
        if grew > 0:
            out[str(reason)] = grew
    return out


def note(db, account, mode, at, quiet_s, reads=1, signals=0, oldest=None, newest=None, last_success=None, counts=()):
    """One successful read of `account` at `at`, in the caller's transaction: extends its latest span of `mode` when
    that ended within `quiet_s` seconds, else starts one (at the checkpoint's `last_success` from before this read,
    when that was within `quiet_s`). counts: [(tally_kind, kind, ref_id, version, n)]. Returns the span's id."""
    now_ = when(at)
    row = db.execute('SELECT id,ended_at,oldest_at,newest_at FROM coverage_spans WHERE account_id=? AND mode=? '
                     'ORDER BY ended_at DESC LIMIT 1', (account, mode)).fetchone()
    aside = sum(n for tally, *_, n in counts if tally == 'set_aside')
    left = sum(n for tally, *_, n in counts if tally == 'excluded')
    ended = when(row[1]) if row else None
    if ended and now_ and (now_ - ended).total_seconds() <= quiet_s:
        span = row[0]
        db.execute('UPDATE coverage_spans SET ended_at=?,reads=reads+?,signals=signals+?,set_aside=set_aside+?,excluded=excluded+?,'
                   'oldest_at=?,newest_at=? WHERE id=?',
                   (at if now_ >= ended else row[1], reads, signals, aside, left,
                    min(x for x in (row[2], oldest) if x) if (row[2] or oldest) else None,
                    max(x for x in (row[3], newest) if x) if (row[3] or newest) else None, span))
    else:
        before = when(last_success) if last_success else None
        start = last_success if before and now_ and 0 <= (now_ - before).total_seconds() <= quiet_s else at
        span = db.execute('INSERT INTO coverage_spans(account_id,mode,started_at,ended_at,reads,signals,oldest_at,newest_at,set_aside,excluded) '
                          'VALUES(?,?,?,?,?,?,?,?,?,?)', (account, mode, start, at, reads, signals, oldest, newest, aside, left)).lastrowid
    for tally, kind, ref_id, version, n in counts:
        if n:
            db.execute('INSERT INTO coverage_span_counts(span_id,account_id,tally_kind,kind,ref_id,version,count) VALUES(?,?,?,?,?,?,?) '
                       'ON CONFLICT(span_id,tally_kind,kind,ref_id,version) DO UPDATE SET count=count+excluded.count',
                       (span, account, tally, kind, ref_id, version, n))
    return span


def record(db, config, account, at, read, changed, history=False, state=None, rules=(), by_rule=(), filtered=0, forgotten=0):
    """A page a sync committed (EventsStore.commit_page), noted on its account's span before the checkpoint is
    overwritten: `read` the events it read (before any was left out), `changed` how many were new or changed, `by_rule`
    the position in `rules` of the rule that left out each event it did, `filtered` what the source's own filter left
    out and `forgotten` what came from someone deleted permanently. `state` is the checkpoint about to be written
    (None for a history page, which has none)."""
    last, before = None, None
    if not history:
        try:
            row = db.execute("SELECT last_success,json_extract(state,'$.skipped_rows') FROM checkpoints WHERE account_id=?", (account,)).fetchone()
        except Exception:  # noqa: BLE001 - a checkpoint that is not JSON: no count, never a failed page
            row = None
        if row:
            last = row[0]
            try:
                before = json.loads(row[1]) if isinstance(row[1], str) else None
            except ValueError:
                before = None
    counts = [('set_aside', 'skip_reason', reason, '', n) for reason, n in sorted(set_aside(before, (state or {}).get('skipped_rows')).items())]
    tally = {}
    for index in by_rule:  # a (kind, ref_id, version) of its own: the phone's connected apps (EventsStore.commit_page)
        ref = tuple(index) if isinstance(index, (tuple, list)) else rule_ref(rules, index)
        tally[ref] = tally.get(ref, 0) + 1
    counts += [('excluded', *ref, n) for ref, n in sorted(tally.items())]
    if filtered:
        counts.append(('excluded', 'source_filter', service(config, account), '', filtered))
    if forgotten:
        counts.append(('excluded', 'forgotten_person', '', '', forgotten))
    oldest, newest = times(read)
    return note(db, account, 'history' if history else 'live', at, quiet(config, account), signals=changed,
                oldest=oldest, newest=newest, last_success=last, counts=counts)


def oldest(db, accounts):
    """Earliest source coverage recorded for each account, including the history import. No message counts."""
    return dict(db.execute('SELECT account_id,min(coalesce(oldest_at,started_at)) FROM coverage_spans '
                           'WHERE account_id IN (SELECT value FROM json_each(?)) GROUP BY account_id', (json.dumps(accounts),)))


def spans(db, account, mode='live'):
    """An account's spans, oldest first, as dicts with their counts ([{tally_kind, kind, ref_id, version, count}])."""
    rows = [dict(r) for r in db.execute('SELECT * FROM coverage_spans WHERE account_id=? AND mode=? ORDER BY started_at,id', (account, mode))]
    counts = {}
    for c in db.execute('SELECT * FROM coverage_span_counts WHERE account_id=? ORDER BY span_id,tally_kind,kind,ref_id', (account,)):
        counts.setdefault(c['span_id'], []).append({k: c[k] for k in ('tally_kind', 'kind', 'ref_id', 'version', 'count')})
    return [{**r, 'counts': counts.get(r['id'], [])} for r in rows]


def gaps(found, start, end, quiet_s):
    """The stretches longer than `quiet_s` of [start, end] (aware datetimes) that `found` spans (oldest first, as
    `spans` gives) do not cover, each (from, to, where): 'before' the account's first span, 'between' two spans, or
    'since' its last one."""
    found = [(b, e) for s in found if (b := when(s['started_at'])) and (e := when(s['ended_at']))]
    first = found[0][0] if found else None
    out, cursor = [], start
    for began, ended in found:
        if began > cursor:
            out.append((cursor, min(began, end), 'before' if began == first else 'between'))
        cursor = max(cursor, ended)
        if cursor >= end:
            break
    if cursor < end:
        out.append((cursor, end, 'before' if first is None or first >= end else 'since'))
    return [g for g in out if (g[1] - g[0]).total_seconds() > quiet_s]
