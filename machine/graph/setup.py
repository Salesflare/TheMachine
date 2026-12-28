"""A Graph build's setup, and what it is computed from (its mark).

The setup: the owner's own addresses (machine/own_addresses.py), organization profiles saved before their check, the people the
owner made from their own addresses (About you), and the change counters a build needs. It reads the signals once,
outside the write lock, and writes only what changed, each under the write lock for a moment; with nothing to change
(most builds) it takes no lock at all, so it never waits on a sync's or a request's write.

The mark: the change counters (machine/stamps.py) of every table a build reads, as the build found them, with its own
publish's writes added. While they are all the same, nothing a build reads changed: the graph worker skips its next
timed build (unchanged, App.graph_build keep). tests/test_graph_skip.py traces a build to keep GRAPH_INPUTS whole."""
import json
import logging
import sqlite3

from machine.graph import core as graph
from machine import own_addresses
from machine import stamps
from machine.kinds import BROWSING

# What a build reads besides events (counted by events_shared: what a message shows, not the review's bookkeeping on it)
GRAPH_INPUTS = tuple(sorted({
    *graph.GRAPH_WATCHED, 'contact_marks', 'crm_tags', 'decision_annotations', 'decisions', 'enrich_prefs', 'event_projects', 'event_vectors',
    'forgotten_salt', 'graph_events', 'graph_history', 'graph_history_events', 'graph_links', 'graph_probable', 'graph_unnamed', 'leaddelta_people', 'mail_hidden',
    'mail_shown', 'org_aliases', 'org_profiles', 'own_address_choices', 'own_address_fetched', 'own_addresses', 'own_domains',
    'owner_numbers', 'person_facts', 'person_photos', 'person_profiles', 'project_org_backfill', 'promises', 'share_private',
    'share_threads', 'side_rule', 'suggestions'}))
INPUT_COUNTERS = ('events_shared', *GRAPH_INPUTS)


def learn_sent(owner, sent_by):
    """graph.Owner.learn from what own_addresses.evidence read already: {From address of sent mail: its plain names}."""
    for address, names in sent_by.items():
        if address not in owner.excluded:
            owner.emails.add(address)
            owner.names |= names - {None, ''}


def prepare(db, config, signals, team, now, locked, fence=None, still=None, found=None):
    """The setup, in the build's transaction when locked. Returns (graph.Owner, how far its own writes moved graph_edits:
    the publish fence counts those as the build's own). Its writes are the owner's detected addresses and a cache's
    cleanup, both made again by any build; folding a person into About you, which the owner sees, waits for the publish
    (graph._build_in). fence: graph_edits before the signals were read (before_signals); still: config.json's owner as
    this try read it (setup.build): an edit, a removal or a change there since stops the setup before it writes
    (Outdated: the build reads them again). found: what the lists have of own_addresses.evidence, without the signals."""
    ours = 0
    found = own_addresses.evidence(config, signals) if found is None else found
    from machine.graph import organizations  # noqa: PLC0415 - a cycle at import time (it imports graph)
    if locked or unusable_profiles(db) or organizations.misfiled(db) or own_addresses.unsaved(  # the counters: before_signals
            db, own_addresses.detect(config, own_addresses.fetched(db, config), found, team)):
        if not locked:
            db.execute('BEGIN IMMEDIATE')
        start = _fenced(db, locked, fence, ours, still)
        own_addresses.refresh(db, config, signals, team, now, found)  # the owner's own addresses, before anyone is told apart from them
        graph._drop_unusable_profiles(db)
        organizations.file_apart(db)
        ours += graph._edits(db) - start
        if not locked:
            db.execute('COMMIT')
    owner = graph.Owner(config, db)
    if locked and signals is not None:  # reads the signals again, as every build once did (tests/test_graph_skip.py compares the two)
        owner.learn(signals)
    else:
        learn_sent(owner, found['sent_by'])
    for identifier in graph.self_records(db, owner) if graph._table(db, 'person_edits') else ():  # what folding them in at the publish gives the owner, counted already
        owner.phones.update(graph.self_record_numbers(db.execute('SELECT fields FROM person_edits WHERE identifier=?', (identifier,))))
    return owner, ours


# The parts of the config that say who the owner is (graph.Owner, own_addresses.configured, the accounts' own sign-ins)
IDENTITY = ('accounts', 'owner_emails', 'not_owner_emails', 'owner_phones', 'owner_name')


def build(db, config, now, team, kin, history, lock_last, tries=None, saved=None, run=None, lists=True):
    """graph.build's tries: BUILD_TRIES (tries) computed from a read snapshot, then one under the write lock throughout
    (unless lock_last=False: Outdated). The connection carries no authorizer of its own: an unlocked try guards its
    computing with reads_only and lifts it after. saved: config.json's path: each try builds from the owner identities
    it reads there (IDENTITY) and publishes only when they are the same right before its publish, locked or not, so a
    sign-in any writer removed never comes back. run(locked): one try elsewhere (a child of its own, machine/graph/apart.py:
    it reads config.json itself), None when it can't. lists: graph._build's; a try that fails with them is made once more without. The summary's identity: the digest the published try built from."""
    tries = graph.BUILD_TRIES if tries is None else tries
    last = tries + (1 if lock_last or not tries else 0)
    for i in range(last):
        locked = i == tries
        try:
            if run is not None:
                return run(locked)
            built_from, digest = owner_config(config, saved)
            one = lambda lists: graph._build(db, built_from, now, team, kin, locked=locked, history=history, lists=lists, patient=lock_last,
                                             still=None if saved is None else lambda: owner_config(config, saved)[1] == digest)
            try:
                built = one(lists)
            except graph.Outdated:
                raise
            except Exception as error:  # noqa: BLE001 - the lists could not be written (a full disk) or read: rolled back, and the messages say the same
                if locked or lists is not True:
                    raise
                logging.getLogger('personal-assistant').error('graph build with the lists failed, made again from the messages error=%s', type(error).__name__)
                built = one(False)
            return {**built, 'identity': digest}
        except graph.Outdated as met:
            if i == last - 1 or isinstance(met, graph.TooSlow):
                raise
    raise graph.Outdated()


def owner_config(config, path):
    """(config with its owner identities (IDENTITY) as config.json at path has them now, none it lacks, and their
    digest): config as it is without a path or a readable file."""
    import hashlib
    import os
    try:
        if isinstance(path, (str, os.PathLike)):
            with open(path, encoding='utf-8') as handle:
                saved = json.load(handle)
            config = {**{k: v for k, v in config.items() if k not in IDENTITY}, **{k: saved[k] for k in IDENTITY if k in saved}}
    except (OSError, ValueError, TypeError):
        pass
    part = {k: config.get(k) for k in IDENTITY}
    return config, hashlib.blake2b(json.dumps(part, sort_keys=True, default=str).encode(), digest_size=16).hexdigest()


def temp_tables(db):
    """The connection's temp tables and views, newest last (SQLite's own, like sqlite_sequence, aside): the ones a
    build makes go when it ends (end)."""
    return [(r[0], r[1]) for r in db.execute("SELECT type,name FROM temp.sqlite_master WHERE type IN ('table','view') "
                                             "AND name NOT LIKE 'sqlite\\_%' ESCAPE '\\' ORDER BY rowid")]


def drop(db, made):
    """Those of temp_tables, newest first: a view before what it reads."""
    for kind, name in reversed(made):
        db.execute(f'DROP {kind.upper()} IF EXISTS temp."' + name.replace('"', '""') + '"')  # what sqlite_master lists


def end(db, temps):
    """However a try ends (published, Outdated, an error; graph._build_in lifts its own guard): its transaction closed, and the temp tables and views it made dropped, also those an unlocked try committed before its
    publish check, so the next try starts clean. Foreign keys are off while they go: whatever order they were made in
    (a child made before its parent too), all of them go."""
    if db.in_transaction:
        db.execute('ROLLBACK')
    made = [t for t in temp_tables(db) if t not in temps]
    if made:
        keys = db.execute('PRAGMA foreign_keys').fetchone()[0]
        db.execute('PRAGMA foreign_keys=OFF')  # no transaction is open here, so it takes effect
        try:
            drop(db, made)
        finally:
            db.execute(f'PRAGMA foreign_keys={1 if keys else 0}')


def _fenced(db, locked, fence, ours, still=None):
    """graph_edits now, in the setup's write; Outdated when anything but the setup's own writes moved it since the
    signals were read, or config.json's owner changed since the try read it."""
    edits = graph._edits(db)
    if not locked and fence is not None and edits != fence + ours or (still and not still()):
        raise graph.Outdated()  # rolled back as the try ends (end)
    return edits


def unusable_profiles(db):
    """Organization profiles saved before the check (a shared host's domain, another company): their domains."""
    from machine.sources import enrichment
    from machine.graph import part  # noqa: PLC0415 - a cycle at import time (it imports graph)
    if part.same_since(db, 'org_profiles'):
        return []  # none changed since a build looked
    return [r['domain'] for r in db.execute("SELECT domain,profile FROM org_profiles WHERE profile IS NOT NULL AND status='found'").fetchall()
            if not enrichment.usable(r['domain'], json.loads(r['profile']))]


def unwatched(db):
    """Whether a counter a build needs is missing (graph_edits' and those of GRAPH_INPUTS): made in the setup's write."""
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    made = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='trigger'")}
    if not set(graph.OWNER_TABLES[:-1]) <= tables or 'graph_edits' not in tables or 'data_stamps' not in tables or not db.execute('SELECT 1 FROM graph_edits WHERE id=1').fetchone():
        return True
    return any(f'graph_edit_{t}_insert' not in made for t in graph.GRAPH_WATCHED if t in tables) \
        or any(f'stamp_{t}_insert' not in made for t in GRAPH_INPUTS if t in tables) \
        or 'stamp_events_shared_insert' not in made or ('events' in tables and not set(stamps.REMOVALS) <= made)


def counters(db, signals_at=None):
    """{counter: n} for what a build reads and graph_edits, in the caller's snapshot; None without them. signals_at: the
    events counter when the signals were read, before the snapshot: a mail that came in between was not read, so the
    mark keeps the older count and the next build runs instead of skipping (tests/test_graph_skip.py)."""
    try:
        found = dict(db.execute('SELECT name,n FROM data_stamps WHERE name IN (SELECT value FROM json_each(?))',
                                (json.dumps(INPUT_COUNTERS),)).fetchall())
        found['graph_edits'] = graph._edits(db)
    except sqlite3.Error:
        return None
    if signals_at is not None and 'events_shared' in found:
        found['events_shared'] = min(found['events_shared'], signals_at)
    return found


def before_signals(db, locked):
    """Before a build reads the signals: (the events counter, graph_edits) as they are, its mark's floor and its publish
    fence. A first build installs the counters now, so nothing that comes in while it reads goes uncounted."""
    if unwatched(db):
        if not locked:
            db.execute('BEGIN IMMEDIATE')
        own_addresses.ensure(db)  # owner_numbers: graph.SCHEMA, made with the store (Store.ensure)
        graph._watch(db)
        stamps.watch(db, GRAPH_INPUTS)
        stamps.watch_events_shared(db)
        if 'events' in {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}:
            stamps.watch_removals(db, BROWSING)
        if not locked:
            db.execute('COMMIT')
    return stamps.counter(db, 'events_shared'), graph._edits(db)


_READS = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE}
_READ_PRAGMAS = {'database_list', 'table_info'}  # what the passes read; a new one adds its own


def reads_only(action, first, second, database, source):
    """The computing part of an unlocked build: reads, and writes to its own temporary tables (temp), nothing else. No
    write to the store, no writing pragma, no transaction of its own (PRAGMA query_only refused temp tables too). A
    refusal is SQLITE_AUTH, which _build turns into the next try."""
    if action in _READS:
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_PRAGMA:
        name = (first or '').lower()
        return sqlite3.SQLITE_OK if name in _READ_PRAGMAS else sqlite3.SQLITE_DENY
    if action == sqlite3.SQLITE_ALTER_TABLE:  # its database is the first argument
        return sqlite3.SQLITE_OK if first == 'temp' else sqlite3.SQLITE_DENY
    if action in (sqlite3.SQLITE_ATTACH, sqlite3.SQLITE_DETACH, sqlite3.SQLITE_TRANSACTION):
        return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK if database == 'temp' else sqlite3.SQLITE_DENY


def mark(before, pre, post):
    """The counters a build's graph stands for: those it was computed from (before), with what its own publish added
    (post - pre); a change by anyone else since then makes them differ. None when a counter came or went meanwhile."""
    if before is None or pre is None or post is None or set(before) != set(pre) or set(pre) != set(post):
        return None
    return {k: before[k] + post[k] - pre[k] for k in sorted(post)}


def unchanged(db, built):
    """Nothing a build reads changed since the build whose summary's mark this is."""
    return bool(built) and not db.in_transaction and counters(db) == built
