"""Work or Personal on the row: the side a signal and a fact had when they were written, kept on the row itself
(docs/intelligence.md, "Work or Personal on the row"). The proposal log stamps its own rows the same way
(machine/store/proposals.py).

Today every reader places a row by today's config.json: remove an account, or label it the other way, and its old
messages and what was learned from them would change sides after the fact. So each row keeps the side it had then:

- `events.side`: the side of the account the signal came in on, as config.json labeled that account when it was
  written (graph.account_side: its scope, else its boundary). NULL: an account that was never placed, or one no longer
  in config.json. It says where a signal came in, not what it is about: a work matter on a personal channel is Work
  by meaning, and that is decided for its to-do (machine/todo_areas.py), never from this column.
- `facts.written_side`: the side of what a fact was written from: the area a connected AI, a note from older email
  or the learning loop gave it (`facts.side`), else its to-do's (facts.suggestion_scope). NULL: written from nothing
  placed (a chat note, an import, a fact the owner added on a page).
- `side_by` next to each: `written` when stamped as the row was written; `inferred` when filled in later from the
  config.json of that day (backfill below), so a reader can tell a stamp from a guess. NULL: neither yet.
- `facts.scope_inferred`: for a fact the learning loop wrote before it said where its facts hold (`facts.scope`
  NULL), where it would hold, worked out once from the signals on its pass's evidence page (learning_loop.scope_of)
  as the Graph and the to-dos read on that day: `with:<node>`, `area:work`, `area:personal` or `channel:<name>`;
  `unplaced` when its signals share nothing. Inferred by its name.

Only the portable copy for another AI reads these columns yet (`written_side` and `written_side_by` on its sources and
facts, machine/export/knowledge.py): today's other readers still go by config.json and `facts.scope`, and each switches
to the stamp in a change of its own. Deletion reaches them with their rows; a person deleted permanently also leaves no
inferred scope that names them (forget).

The backfill runs with the nightly retention (retention.run), in short batches, and touches only rows with no stamp,
so it is done once per row and a second night finds nothing to do."""
from __future__ import annotations

import functools
import json

from machine.private_life import reads_private
from timeutil import now

AREAS = ('work', 'personal')
WRITTEN, INFERRED = 'written', 'inferred'
UNPLACED = 'unplaced'  # scope_inferred: its signals share no person, area or channel
BATCH = 2000      # rows per backfill transaction: a short write lock, never one long pass over every signal
MAX_BATCHES = 250  # per night: half a million signals; the rest the next night
SCOPES_FIX = 'loop-fact-scopes'  # store_fixes: the inferred scopes of the older loop facts were worked out


def ensure(db):
    """The columns, and the index that finds what the backfill has left (empty once it is done)."""
    for table, columns in (('events', {'side': 'ALTER TABLE events ADD COLUMN side TEXT',
                                       'side_by': 'ALTER TABLE events ADD COLUMN side_by TEXT'}),
                           ('facts', {'written_side': 'ALTER TABLE facts ADD COLUMN written_side TEXT',
                                      'side_by': 'ALTER TABLE facts ADD COLUMN side_by TEXT',
                                      'not_private': 'ALTER TABLE facts ADD COLUMN not_private INTEGER',  # 1: read by its meaning, and not about private life
                                      'scope_inferred': 'ALTER TABLE facts ADD COLUMN scope_inferred TEXT',
                                      # 1: rests on what they told an AI (facts.TOLD_AN_AI): never for a team or a connected AI
                                      'only_you': 'ALTER TABLE facts ADD COLUMN only_you INTEGER'})):
        have = {r[1] for r in db.execute(f'PRAGMA table_info({table})')}
        for column, statement in columns.items():
            if have and column not in have:
                db.execute(statement)
    db.execute('CREATE INDEX IF NOT EXISTS events_side_unset ON events(id) WHERE side_by IS NULL')


def known(db):
    """The configured accounts this connection writes under (StoreCore._connect), or None when it has none: then
    nothing is stamped and the backfill labels the row inferred later."""
    accounts = getattr(db, 'accounts', None)
    return accounts if isinstance(accounts, list) and accounts else None


def account_side(accounts, account_id):
    """'work', 'personal' or None for one account id, the way its to-dos are labeled (graph.account_side)."""
    from machine.graph import core as graph  # it imports the store's modules
    account = next((a for a in accounts if isinstance(a, dict) and a.get('id') == account_id), None)
    return graph.account_side(account) if account else None


def todo_side(db, suggestion_id, accounts):
    """A to-do's side as a preparation judges it (facts.suggestion_scope), or None when there is no such to-do."""
    from machine.store import facts  # it imports this module
    row = db.execute('SELECT account_ids,area FROM suggestions WHERE id=?', (suggestion_id,)).fetchone() if suggestion_id else None
    return facts.suggestion_scope(row['account_ids'], accounts, row['area']) if row else None


def event(db, account_id):
    """(side, side_by) for a signal written now on this account: the columns every writer of events adds."""
    accounts = known(db)
    return (account_side(accounts, account_id), WRITTEN) if accounts else (None, None)


def accounts_of(account_sides):
    """account id -> side as the accounts list the label reads (facts.suggestion_scope reads an account's scope)."""
    return [{'id': a, 'scope': s} for a, s in (account_sides or {}).items() if s]


def promise_side(row, accounts):
    """A promise's side: the area the review placed it in (promises.area: Personal, or a company's Work), whatever
    mailbox it came on; else its account's. row: its area and account_id. The one rule for a person's summary lines
    (person_summary.sides_of), a preparation's People lines, meeting briefings, connected AIs and a Work Fleet's
    meeting answer (machine/fleet/promises.py)."""
    area = row['area'] if 'area' in row.keys() else None
    if area:
        return 'personal' if area == 'personal' else 'work'
    return account_side(accounts or [], row['account_id'])


def fact_side(db, row, accounts):
    """A fact's side: its own area when it has one (facts.side: a connected AI's, an older email note's, the learning
    loop's), else Personal when it reads as someone's private life (unmarked_private; only for a row that has its
    text), else that of the to-do it was told on (todo_side), else None. row: its side and suggestion_id. The one
    rule for the stamp, a person's summary lines (person_summary.sides_of) and what a preparation may carry
    (Store.facts_picked, graph.open_in_sides)."""
    side = row['side'] if 'side' in row.keys() and row['side'] in AREAS else None
    if side is None and unmarked_private(row):
        return 'personal'
    if side is None and row['suggestion_id']:
        side = todo_side(db, row['suggestion_id'], accounts)
    return side


def unmarked_private(row):
    """Whether a fact without a mark of its own (facts.side) reads as someone's private life (machine/private_life.py):
    it counts as Personal until it is marked, or read as not private (facts.not_private: whoever saved it said so, or the
    learning pass, machine/learning/loop.py). Never a rule, nor a row read without its text (the stamp below)."""
    has = row.keys()
    return ('text' in has and row['side'] not in AREAS and not ('not_private' in has and row['not_private'])
            and ('kind' not in has or row['kind'] == 'fact') and reads_private(row['text']))


def fact_sides(db, facts, accounts):
    """{fact id: its side} of many facts (fact_side), each to-do read once."""
    of = functools.lru_cache(maxsize=None)(lambda sid: todo_side(db, sid, accounts))
    return {f['id']: f['side'] if f.get('side') in AREAS else 'personal' if unmarked_private({'side': None, **f}) else of(f['suggestion_id']) if f['suggestion_id'] else None for f in facts}


def fact(db, fact_id):
    """Stamps a fact just written (in the writer's transaction): its own area when it has one, else its to-do's."""
    row = db.execute('SELECT side,suggestion_id FROM facts WHERE id=?', (fact_id,)).fetchone()
    if not row:
        return
    accounts = known(db)
    if row['side'] not in AREAS and accounts is None:
        return  # where it was written isn't known here: the backfill says inferred
    db.execute('UPDATE facts SET written_side=?,side_by=? WHERE id=? AND side_by IS NULL', (fact_side(db, row, accounts), WRITTEN, fact_id))


# The backfill ----------------------------------------------------------------------------------------------------

def backfill_events(db, accounts, limit=BATCH):
    """One batch of signals with no stamp: the side today's config.json gives their account, labeled inferred. How
    many."""
    rows = db.execute('SELECT id,account_id FROM events WHERE side_by IS NULL ORDER BY id LIMIT ?', (limit,)).fetchall()
    sides = {}
    for r in rows:
        if r['account_id'] not in sides:
            sides[r['account_id']] = account_side(accounts, r['account_id'])
    db.executemany('UPDATE events SET side=?,side_by=? WHERE id=? AND side_by IS NULL',
                   [(sides[r['account_id']], INFERRED, r['id']) for r in rows])
    return len(rows)


def backfill_facts(db, accounts, limit=BATCH):
    """One batch of facts with no stamp, the same way: their own area, else their to-do's as it reads today."""
    rows = db.execute('SELECT id,side,suggestion_id FROM facts WHERE side_by IS NULL ORDER BY id LIMIT ?', (limit,)).fetchall()
    db.executemany('UPDATE facts SET written_side=?,side_by=? WHERE id=? AND side_by IS NULL',
                   [(fact_side(db, r, accounts), INFERRED, r['id']) for r in rows])
    return len(rows)


def _evidence_rows(db, keys):
    """The signals a pass's evidence page listed ([kind, ref, at]), as learning_loop.contexts reads them today."""
    queries = {'edit': "SELECT 'edit' kind,e.id ref,e.kind channel,s.id todo,s.account_ids,s.area FROM draft_edits e "
                       'JOIN suggestions s ON s.id=e.suggestion_id WHERE e.id=?',
               'decision': "SELECT 'decision' kind,d.id ref,s.id todo,s.account_ids,s.area FROM decisions d "
                           'JOIN suggestions s ON s.id=d.suggestion_id WHERE d.id=?',
               'miss': "SELECT 'miss' kind,CAST(m.event_id AS TEXT) ref,e.kind channel,e.account_id FROM review_misses m "
                       'JOIN events e ON e.id=m.event_id WHERE m.event_id=?'}
    rows = []
    for n, key in enumerate(keys or (), 1):
        kind, ref = (key[0], key[1]) if isinstance(key, list) and len(key) >= 2 else (None, None)
        try:
            row = db.execute(queries[kind], (ref,)).fetchone() if kind in queries else None
        except Exception:  # a table an older Machine never made: that signal says nothing
            row = None
        rows.append({'n': n, **(dict(row) if row else {'kind': kind or 'gone', 'ref': ref})})
    if any(r['kind'] == 'miss' for r in rows):
        from machine.learning import missed_work
        for r in rows:
            if r['kind'] == 'miss':
                r['channel'] = missed_work.channel_of(r.get('channel')) or 'message'
    return rows


def infer_scopes(db, accounts):
    """Once (store_fixes SCOPES_FIX): for each fact the learning loop wrote before scopes (scope NULL, decision_id
    'tune:<run>'), where it would hold, from its pass's evidence page. The page's signals are placed as a scoped pass
    places them (learning_loop.contexts), the change that wrote the fact is found by its text, and scope_of decides,
    never global by default. The page is read, never changed. How many were placed."""
    from machine.learning import loop as learning_loop
    from machine.store import core
    if core.fix_done(db, SCOPES_FIX):
        return 0
    placed = 0
    facts = db.execute("SELECT id,text,kind,decision_id FROM facts WHERE decision_id LIKE 'tune:%' AND scope IS NULL AND scope_inferred IS NULL").fetchall()
    pages = {}
    for f in facts:
        run_id = f['decision_id'][5:]
        if run_id not in pages:
            page = db.execute("SELECT draft,evidence FROM profile_runs WHERE run_id=? AND kind='tune'", (run_id,)).fetchone()
            pages[run_id] = None
            if page and page['evidence']:
                try:
                    evidence, draft = json.loads(page['evidence']), json.loads(page['draft'] or '{}')
                except ValueError:
                    evidence = draft = None
                if isinstance(evidence, dict) and isinstance(draft, dict):
                    rows = _evidence_rows(db, evidence.get('keys'))
                    old = evidence.get('signals') or []
                    refs = learning_loop.contexts(db, [r for r in rows if r.get('todo') or r.get('account_id')], accounts)
                    signals = [{'n': r['n'], 'context': r.get('context') or {},
                                **({'note': old[r['n'] - 1]['note']} if len(old) >= r['n'] and isinstance(old[r['n'] - 1], dict)
                                   and old[r['n'] - 1].get('note') else {})} for r in rows]
                    pages[run_id] = ({'scoped': True, 'signals': signals, 'refs': refs}, draft.get('changes') or [])
        if not pages[run_id]:
            continue  # no page left: nothing to infer from, and nothing is made up
        evidence, changes = pages[run_id]
        change = next((c for c in changes if isinstance(c, dict) and c.get('kind') == f['kind']
                       and ' '.join(str(c.get('text') or '').split()).casefold() == ' '.join(f['text'].split()).casefold()), None)
        if change is None:
            continue
        where = learning_loop.scope_of({k: v for k, v in change.items() if k != 'scope'}, evidence)
        # not a change: a new column, filled once beside facts.scope, which stays as it was
        said = UNPLACED if not where else f'area:{where[1]}' if where[0] == 'area' else where[0]
        db.execute('UPDATE facts SET scope_inferred=? WHERE id=?', (said, f['id']))
        placed += 1
    db.execute('INSERT OR IGNORE INTO store_fixes(name,at) VALUES(?,?)', (SCOPES_FIX, now()))
    return placed


def backfill(connect, accounts, batches=MAX_BATCHES):
    """Tonight's part of the backfill (retention.run): signals, facts and the proposal log, in batches, then the older
    loop facts' scopes once. Nothing without accounts: an empty config.json would only infer nothing. Returns counts."""
    if not accounts:
        return {'skipped': 'no accounts'}
    from machine.store import proposals
    report = {}
    for name, step in (('events', backfill_events), ('facts', backfill_facts), ('proposals', proposals.backfill_sides)):
        done = 0
        for _ in range(batches):
            with connect() as db:
                db.execute('BEGIN IMMEDIATE')
                count = step(db, accounts)
            done += count
            if count < BATCH:
                break
        report[name] = done
    with connect() as db:
        db.execute('BEGIN IMMEDIATE')
        report['loop_scopes'] = infer_scopes(db, accounts)
    return report


def forget(db, node_ids):
    """A person deleted for good (graph.delete_person): no inferred scope names them."""
    if 'scope_inferred' not in {r[1] for r in db.execute('PRAGMA table_info(facts)')}:
        return  # a database with no facts, or from before this column
    db.executemany('UPDATE facts SET scope_inferred=NULL WHERE scope_inferred=?', [('with:' + str(i),) for i in node_ids])
