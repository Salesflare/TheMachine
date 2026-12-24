"""What a Graph build of only some people (part.py) goes by: a row per person, and notes of whom something changed about.

They are there only while config.json's graph_lists is 'changed' or 'changed-checked': follow makes them before a build,
unfollow takes them away, and without them nothing here is written. The notes are made by triggers, so whoever writes, an
older version included, is noted. A note never says who: it has the table and a group (one of GROUPS) of ids, and a build
looks at everyone of that group. A person's row is emptied in the transaction that deletes the last message with them, or
with a name of theirs, and all of it goes with the lists (lists.empty)."""
import contextlib

GROUPS = 4096
TABLES = (
    'CREATE TABLE IF NOT EXISTS graph_person(n INTEGER PRIMARY KEY,digest INTEGER NOT NULL,what)',  # n: graph_who's number of the person, or of an organization; 0: the questions (part.SAME); -1: every row went
    # mark: a keyed mark, a small number (graph_who's, of an identifier or an organization) or a group (below 0)
    'CREATE TABLE IF NOT EXISTS graph_find(mark INTEGER NOT NULL,n INTEGER NOT NULL,PRIMARY KEY(mark,n)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS graph_find_n ON graph_find(n)',
    'CREATE INDEX IF NOT EXISTS graph_pairs_b ON graph_pairs(b)',
    'CREATE INDEX IF NOT EXISTS graph_root_node ON graph_root(node)',  # lists.unrooted
    'CREATE TABLE IF NOT EXISTS graph_who_due(at INTEGER PRIMARY KEY AUTOINCREMENT,n INTEGER NOT NULL)',
    'CREATE TABLE IF NOT EXISTS graph_about(at INTEGER PRIMARY KEY AUTOINCREMENT,what TEXT NOT NULL,mark INTEGER NOT NULL)',
    "CREATE VIEW IF NOT EXISTS graph_noted AS SELECT '' AS what,'' AS id",  # what the triggers write to: only the group is kept (group)
    "CREATE TRIGGER IF NOT EXISTS graph_noted_insert INSTEAD OF INSERT ON graph_noted WHEN new.id NOT LIKE 'project:%' BEGIN "
    "INSERT INTO graph_about(what,mark) VALUES(new.what,(length(new.id)*961+ifnull(unicode(substr(new.id,5,1)),0)*3+ifnull(unicode(substr(new.id,7,1)),0)*29791+ifnull(unicode(substr(new.id,8,1)),0)*31+ifnull(unicode(substr(new.id,9,1)),0)*131+ifnull(unicode(substr(new.id,10,1)),0)*17+ifnull(unicode(substr(new.id,12,1)),0)*7+ifnull(unicode(substr(new.id,14,1)),0)*1033)%4096); END",
    'CREATE TRIGGER IF NOT EXISTS graph_part_emptied AFTER DELETE ON graph_lists BEGIN '
    'DELETE FROM graph_person; DELETE FROM graph_find; DELETE FROM graph_who_due; DELETE FROM graph_about; END',
    """CREATE TRIGGER IF NOT EXISTS graph_part_event_gone AFTER DELETE ON events WHEN old.deleted=0 AND (SELECT count(*) FROM (SELECT 1 FROM graph_touched LIMIT 501))<=500 BEGIN
    UPDATE graph_person SET what=NULL,digest=0 WHERE what IS NOT NULL AND n IN (
    WITH lost(n) AS (
        SELECT o.n FROM graph_on o WHERE o.event_id=old.id AND CASE WHEN o.name IS NULL
            THEN NOT EXISTS(SELECT 1 FROM (SELECT event_id FROM graph_on WHERE n=o.n AND event_id!=old.id LIMIT 200) p JOIN events e ON e.id=p.event_id WHERE e.deleted=0)
            ELSE (SELECT c FROM graph_names_on WHERE n=o.n AND name=o.name)<=8*(1+(SELECT count(*) FROM graph_touched))
                AND NOT EXISTS(SELECT 1 FROM graph_on p JOIN events e ON e.id=p.event_id WHERE p.n=o.n AND p.name=o.name AND p.event_id!=old.id AND e.deleted=0) END
        UNION SELECT s.key FROM graph_says s WHERE s.event_id=old.id
            AND NOT EXISTS(SELECT 1 FROM graph_says t JOIN events e ON e.id=t.event_id WHERE t.key=s.key AND t.what=s.what AND t.value=s.value AND t.event_id!=old.id AND e.deleted=0)),
    theirs(n) AS (SELECT f.n FROM lost l CROSS JOIN graph_find f ON f.mark=l.n)
    SELECT n FROM theirs UNION SELECT g.mark FROM theirs t CROSS JOIN graph_find g ON g.n=t.n WHERE g.mark>0 AND g.mark<4294967296 UNION SELECT 0 FROM theirs); END""",
    """CREATE TRIGGER IF NOT EXISTS graph_part_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted!=0 AND old.deleted=0 AND (SELECT count(*) FROM (SELECT 1 FROM graph_touched LIMIT 501))<=500 BEGIN
    UPDATE graph_person SET what=NULL,digest=0 WHERE what IS NOT NULL AND n IN (
    WITH lost(n) AS (
        SELECT o.n FROM graph_on o WHERE o.event_id=old.id AND CASE WHEN o.name IS NULL
            THEN NOT EXISTS(SELECT 1 FROM (SELECT event_id FROM graph_on WHERE n=o.n AND event_id!=old.id LIMIT 200) p JOIN events e ON e.id=p.event_id WHERE e.deleted=0)
            ELSE (SELECT c FROM graph_names_on WHERE n=o.n AND name=o.name)<=8*(1+(SELECT count(*) FROM graph_touched))
                AND NOT EXISTS(SELECT 1 FROM graph_on p JOIN events e ON e.id=p.event_id WHERE p.n=o.n AND p.name=o.name AND p.event_id!=old.id AND e.deleted=0) END
        UNION SELECT s.key FROM graph_says s WHERE s.event_id=old.id
            AND NOT EXISTS(SELECT 1 FROM graph_says t JOIN events e ON e.id=t.event_id WHERE t.key=s.key AND t.what=s.what AND t.value=s.value AND t.event_id!=old.id AND e.deleted=0)),
    theirs(n) AS (SELECT f.n FROM lost l CROSS JOIN graph_find f ON f.mark=l.n)
    SELECT n FROM theirs UNION SELECT g.mark FROM theirs t CROSS JOIN graph_find g ON g.n=t.n WHERE g.mark>0 AND g.mark<4294967296 UNION SELECT 0 FROM theirs); END""",
    # past 500 changed messages, what each deletion took with it is not worked out (an account removed): every row goes, and row -1 says so
    """CREATE TRIGGER IF NOT EXISTS graph_part_events_gone AFTER DELETE ON events WHEN old.deleted=0 AND (SELECT count(*) FROM (SELECT 1 FROM graph_touched LIMIT 501))>500 BEGIN
    DELETE FROM graph_find; DELETE FROM graph_person WHERE n>=0; INSERT OR REPLACE INTO graph_person(n,digest,what) VALUES(-1,random(),NULL); END""",
    """CREATE TRIGGER IF NOT EXISTS graph_part_events_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted!=0 AND old.deleted=0 AND (SELECT count(*) FROM (SELECT 1 FROM graph_touched LIMIT 501))>500 BEGIN
    DELETE FROM graph_find; DELETE FROM graph_person WHERE n>=0; INSERT OR REPLACE INTO graph_person(n,digest,what) VALUES(-1,random(),NULL); END""",
)
TRIGGERS = {  # table: what notes whom a change there is about, written out (tests/test_graph_lists.py: no SQL is put together)
    'person_roles': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_roles_insert AFTER INSERT ON person_roles BEGIN "
        "INSERT INTO graph_noted VALUES('person_roles',new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_roles_delete AFTER DELETE ON person_roles BEGIN "
        "INSERT INTO graph_noted VALUES('person_roles',old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_roles_update AFTER UPDATE ON person_roles BEGIN "
        "INSERT INTO graph_noted VALUES('person_roles',old.identifier); INSERT INTO graph_noted VALUES('person_roles',new.identifier); END",
    ),
    'person_orgs': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_orgs_insert AFTER INSERT ON person_orgs BEGIN "
        "INSERT INTO graph_noted VALUES('person_orgs',new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_orgs_delete AFTER DELETE ON person_orgs BEGIN "
        "INSERT INTO graph_noted VALUES('person_orgs',old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_orgs_update AFTER UPDATE ON person_orgs BEGIN "
        "INSERT INTO graph_noted VALUES('person_orgs',old.identifier); INSERT INTO graph_noted VALUES('person_orgs',new.identifier); END",
    ),
    'person_edits': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_edits_insert AFTER INSERT ON person_edits BEGIN "
        "INSERT INTO graph_noted VALUES('person_edits',new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_edits_delete AFTER DELETE ON person_edits BEGIN "
        "INSERT INTO graph_noted VALUES('person_edits',old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_edits_update AFTER UPDATE ON person_edits BEGIN "
        "INSERT INTO graph_noted VALUES('person_edits',old.identifier); INSERT INTO graph_noted VALUES('person_edits',new.identifier); END",
    ),
    'person_profiles': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_profiles_insert AFTER INSERT ON person_profiles BEGIN "
        "INSERT INTO graph_noted VALUES('person_profiles',new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_profiles_delete AFTER DELETE ON person_profiles BEGIN "
        "INSERT INTO graph_noted VALUES('person_profiles',old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_profiles_update AFTER UPDATE ON person_profiles BEGIN "
        "INSERT INTO graph_noted VALUES('person_profiles',old.identifier); INSERT INTO graph_noted VALUES('person_profiles',new.identifier); END",
    ),
    'person_photos': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_photos_insert AFTER INSERT ON person_photos BEGIN "
        "INSERT INTO graph_noted VALUES('person_photos',new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_photos_delete AFTER DELETE ON person_photos BEGIN "
        "INSERT INTO graph_noted VALUES('person_photos',old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_photos_update AFTER UPDATE ON person_photos BEGIN "
        "INSERT INTO graph_noted VALUES('person_photos',old.identifier); INSERT INTO graph_noted VALUES('person_photos',new.identifier); END",
    ),
    'person_facts': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_facts_insert AFTER INSERT ON person_facts BEGIN "
        "INSERT INTO graph_noted VALUES('person_facts',new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_facts_delete AFTER DELETE ON person_facts BEGIN "
        "INSERT INTO graph_noted VALUES('person_facts',old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_facts_update AFTER UPDATE ON person_facts BEGIN "
        "INSERT INTO graph_noted VALUES('person_facts',old.identifier); INSERT INTO graph_noted VALUES('person_facts',new.identifier); END",
    ),
    'graph_names': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_names_insert AFTER INSERT ON graph_names BEGIN "
        "INSERT INTO graph_noted VALUES('graph_names',new.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_names_delete AFTER DELETE ON graph_names BEGIN "
        "INSERT INTO graph_noted VALUES('graph_names',old.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_names_update AFTER UPDATE ON graph_names BEGIN "
        "INSERT INTO graph_noted VALUES('graph_names',old.node_id); INSERT INTO graph_noted VALUES('graph_names',new.node_id); END",
    ),
    'identity_names': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_identity_names_insert AFTER INSERT ON identity_names BEGIN "
        "INSERT INTO graph_noted VALUES('identity_names',new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_identity_names_delete AFTER DELETE ON identity_names BEGIN "
        "INSERT INTO graph_noted VALUES('identity_names',old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_identity_names_update AFTER UPDATE ON identity_names BEGIN "
        "INSERT INTO graph_noted VALUES('identity_names',old.identifier); INSERT INTO graph_noted VALUES('identity_names',new.identifier); END",
    ),
    'manual_nodes': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_manual_nodes_insert AFTER INSERT ON manual_nodes BEGIN "
        "INSERT INTO graph_noted VALUES('manual_nodes',new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_manual_nodes_delete AFTER DELETE ON manual_nodes BEGIN "
        "INSERT INTO graph_noted VALUES('manual_nodes',old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_manual_nodes_update AFTER UPDATE ON manual_nodes BEGIN "
        "INSERT INTO graph_noted VALUES('manual_nodes',old.identifier); INSERT INTO graph_noted VALUES('manual_nodes',new.identifier); END",
    ),
    'record_owners': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_record_owners_insert AFTER INSERT ON record_owners BEGIN "
        "INSERT INTO graph_noted VALUES('record_owners',new.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_record_owners_delete AFTER DELETE ON record_owners BEGIN "
        "INSERT INTO graph_noted VALUES('record_owners',old.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_record_owners_update AFTER UPDATE ON record_owners BEGIN "
        "INSERT INTO graph_noted VALUES('record_owners',old.node_id); INSERT INTO graph_noted VALUES('record_owners',new.node_id); END",
    ),
    'crm_tags': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_crm_tags_insert AFTER INSERT ON crm_tags BEGIN "
        "INSERT INTO graph_noted VALUES('crm_tags',new.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_crm_tags_delete AFTER DELETE ON crm_tags BEGIN "
        "INSERT INTO graph_noted VALUES('crm_tags',old.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_crm_tags_update AFTER UPDATE ON crm_tags BEGIN "
        "INSERT INTO graph_noted VALUES('crm_tags',old.node_id); INSERT INTO graph_noted VALUES('crm_tags',new.node_id); END",
    ),
    'project_people': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_project_people_insert AFTER INSERT ON project_people BEGIN "
        "INSERT INTO graph_noted VALUES('project_people',new.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_project_people_delete AFTER DELETE ON project_people BEGIN "
        "INSERT INTO graph_noted VALUES('project_people',old.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_project_people_update AFTER UPDATE ON project_people BEGIN "
        "INSERT INTO graph_noted VALUES('project_people',old.node_id); INSERT INTO graph_noted VALUES('project_people',new.node_id); END",
    ),
    'graph_nodes': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_nodes_insert AFTER INSERT ON graph_nodes BEGIN "
        "INSERT INTO graph_noted VALUES('graph_nodes',new.id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_nodes_delete AFTER DELETE ON graph_nodes BEGIN "
        "INSERT INTO graph_noted VALUES('graph_nodes',old.id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_nodes_update AFTER UPDATE ON graph_nodes BEGIN "
        "INSERT INTO graph_noted VALUES('graph_nodes',old.id); INSERT INTO graph_noted VALUES('graph_nodes',new.id); END",
    ),
    'graph_links': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_links_insert AFTER INSERT ON graph_links BEGIN "
        "INSERT INTO graph_noted VALUES('graph_links',new.a); INSERT INTO graph_noted VALUES('graph_links',new.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_links_delete AFTER DELETE ON graph_links BEGIN "
        "INSERT INTO graph_noted VALUES('graph_links',old.a); INSERT INTO graph_noted VALUES('graph_links',old.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_links_update AFTER UPDATE ON graph_links BEGIN "
        "INSERT INTO graph_noted VALUES('graph_links',old.a); INSERT INTO graph_noted VALUES('graph_links',old.b); INSERT INTO graph_noted VALUES('graph_links',new.a); INSERT INTO graph_noted VALUES('graph_links',new.b); END",
    ),
    'graph_same': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_same_insert AFTER INSERT ON graph_same BEGIN "
        "INSERT INTO graph_noted VALUES('graph_same',new.a); INSERT INTO graph_noted VALUES('graph_same',new.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_same_delete AFTER DELETE ON graph_same BEGIN "
        "INSERT INTO graph_noted VALUES('graph_same',old.a); INSERT INTO graph_noted VALUES('graph_same',old.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_same_update AFTER UPDATE ON graph_same BEGIN "
        "INSERT INTO graph_noted VALUES('graph_same',old.a); INSERT INTO graph_noted VALUES('graph_same',old.b); INSERT INTO graph_noted VALUES('graph_same',new.a); INSERT INTO graph_noted VALUES('graph_same',new.b); END",
    ),
    'graph_relations': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_relations_insert AFTER INSERT ON graph_relations BEGIN "
        "INSERT INTO graph_noted VALUES('graph_relations',new.a); INSERT INTO graph_noted VALUES('graph_relations',new.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_relations_delete AFTER DELETE ON graph_relations BEGIN "
        "INSERT INTO graph_noted VALUES('graph_relations',old.a); INSERT INTO graph_noted VALUES('graph_relations',old.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_relations_update AFTER UPDATE ON graph_relations BEGIN "
        "INSERT INTO graph_noted VALUES('graph_relations',old.a); INSERT INTO graph_noted VALUES('graph_relations',old.b); INSERT INTO graph_noted VALUES('graph_relations',new.a); INSERT INTO graph_noted VALUES('graph_relations',new.b); END",
    ),
    'graph_merges': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_merges_insert AFTER INSERT ON graph_merges BEGIN "
        "INSERT INTO graph_noted VALUES('graph_merges',new.a); INSERT INTO graph_noted VALUES('graph_merges',new.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_merges_delete AFTER DELETE ON graph_merges BEGIN "
        "INSERT INTO graph_noted VALUES('graph_merges',old.a); INSERT INTO graph_noted VALUES('graph_merges',old.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_merges_update AFTER UPDATE ON graph_merges BEGIN "
        "INSERT INTO graph_noted VALUES('graph_merges',old.a); INSERT INTO graph_noted VALUES('graph_merges',old.b); INSERT INTO graph_noted VALUES('graph_merges',new.a); INSERT INTO graph_noted VALUES('graph_merges',new.b); END",
    ),
    'org_profiles': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_profiles_insert AFTER INSERT ON org_profiles BEGIN "
        "INSERT INTO graph_noted VALUES('org_profiles','org:'||new.domain); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_profiles_delete AFTER DELETE ON org_profiles BEGIN "
        "INSERT INTO graph_noted VALUES('org_profiles','org:'||old.domain); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_profiles_update AFTER UPDATE ON org_profiles BEGIN "
        "INSERT INTO graph_noted VALUES('org_profiles','org:'||old.domain); INSERT INTO graph_noted VALUES('org_profiles','org:'||new.domain); END",
    ),
    'org_edits': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_edits_insert AFTER INSERT ON org_edits BEGIN "
        "INSERT INTO graph_noted VALUES('org_edits','org:'||new.domain); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_edits_delete AFTER DELETE ON org_edits BEGIN "
        "INSERT INTO graph_noted VALUES('org_edits','org:'||old.domain); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_edits_update AFTER UPDATE ON org_edits BEGIN "
        "INSERT INTO graph_noted VALUES('org_edits','org:'||old.domain); INSERT INTO graph_noted VALUES('org_edits','org:'||new.domain); END",
    ),
    'share_threads': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_share_threads_insert AFTER INSERT ON share_threads BEGIN "
        "INSERT INTO graph_noted VALUES('share_threads',new.thread); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_share_threads_delete AFTER DELETE ON share_threads BEGIN "
        "INSERT INTO graph_about(what,mark) VALUES('',0); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_share_threads_update AFTER UPDATE ON share_threads BEGIN "
        "INSERT INTO graph_noted VALUES('share_threads',old.thread); INSERT INTO graph_noted VALUES('share_threads',new.thread); END",
    ),
    'events': (  # a chat's words, a signature: the lists have nothing of them
        'CREATE TRIGGER IF NOT EXISTS graph_about_events_insert AFTER UPDATE OF body ON events BEGIN '
        'INSERT OR IGNORE INTO graph_touched VALUES(new.id); END',
    ),
    'event_projects': (
        'CREATE TRIGGER IF NOT EXISTS graph_about_event_projects_insert AFTER INSERT ON event_projects BEGIN '
        'INSERT OR IGNORE INTO graph_touched VALUES(new.event_id); END',
        'CREATE TRIGGER IF NOT EXISTS graph_about_event_projects_delete AFTER DELETE ON event_projects BEGIN '
        'INSERT OR IGNORE INTO graph_touched VALUES(old.event_id); END',
        'CREATE TRIGGER IF NOT EXISTS graph_about_event_projects_update AFTER UPDATE ON event_projects BEGIN '
        'INSERT OR IGNORE INTO graph_touched VALUES(old.event_id); INSERT OR IGNORE INTO graph_touched VALUES(new.event_id); END',
    ),
}
UNFOLLOW = (
    'DROP TRIGGER IF EXISTS graph_about_person_roles_insert',
    'DROP TRIGGER IF EXISTS graph_about_person_roles_delete',
    'DROP TRIGGER IF EXISTS graph_about_person_roles_update',
    'DROP TRIGGER IF EXISTS graph_about_person_orgs_insert',
    'DROP TRIGGER IF EXISTS graph_about_person_orgs_delete',
    'DROP TRIGGER IF EXISTS graph_about_person_orgs_update',
    'DROP TRIGGER IF EXISTS graph_about_person_edits_insert',
    'DROP TRIGGER IF EXISTS graph_about_person_edits_delete',
    'DROP TRIGGER IF EXISTS graph_about_person_edits_update',
    'DROP TRIGGER IF EXISTS graph_about_person_profiles_insert',
    'DROP TRIGGER IF EXISTS graph_about_person_profiles_delete',
    'DROP TRIGGER IF EXISTS graph_about_person_profiles_update',
    'DROP TRIGGER IF EXISTS graph_about_person_photos_insert',
    'DROP TRIGGER IF EXISTS graph_about_person_photos_delete',
    'DROP TRIGGER IF EXISTS graph_about_person_photos_update',
    'DROP TRIGGER IF EXISTS graph_about_person_facts_insert',
    'DROP TRIGGER IF EXISTS graph_about_person_facts_delete',
    'DROP TRIGGER IF EXISTS graph_about_person_facts_update',
    'DROP TRIGGER IF EXISTS graph_about_graph_names_insert',
    'DROP TRIGGER IF EXISTS graph_about_graph_names_delete',
    'DROP TRIGGER IF EXISTS graph_about_graph_names_update',
    'DROP TRIGGER IF EXISTS graph_about_identity_names_insert',
    'DROP TRIGGER IF EXISTS graph_about_identity_names_delete',
    'DROP TRIGGER IF EXISTS graph_about_identity_names_update',
    'DROP TRIGGER IF EXISTS graph_about_manual_nodes_insert',
    'DROP TRIGGER IF EXISTS graph_about_manual_nodes_delete',
    'DROP TRIGGER IF EXISTS graph_about_manual_nodes_update',
    'DROP TRIGGER IF EXISTS graph_about_record_owners_insert',
    'DROP TRIGGER IF EXISTS graph_about_record_owners_delete',
    'DROP TRIGGER IF EXISTS graph_about_record_owners_update',
    'DROP TRIGGER IF EXISTS graph_about_crm_tags_insert',
    'DROP TRIGGER IF EXISTS graph_about_crm_tags_delete',
    'DROP TRIGGER IF EXISTS graph_about_crm_tags_update',
    'DROP TRIGGER IF EXISTS graph_about_project_people_insert',
    'DROP TRIGGER IF EXISTS graph_about_project_people_delete',
    'DROP TRIGGER IF EXISTS graph_about_project_people_update',
    'DROP TRIGGER IF EXISTS graph_about_graph_nodes_insert',
    'DROP TRIGGER IF EXISTS graph_about_graph_nodes_delete',
    'DROP TRIGGER IF EXISTS graph_about_graph_nodes_update',
    'DROP TRIGGER IF EXISTS graph_about_graph_links_insert',
    'DROP TRIGGER IF EXISTS graph_about_graph_links_delete',
    'DROP TRIGGER IF EXISTS graph_about_graph_links_update',
    'DROP TRIGGER IF EXISTS graph_about_graph_same_insert',
    'DROP TRIGGER IF EXISTS graph_about_graph_same_delete',
    'DROP TRIGGER IF EXISTS graph_about_graph_same_update',
    'DROP TRIGGER IF EXISTS graph_about_graph_relations_insert',
    'DROP TRIGGER IF EXISTS graph_about_graph_relations_delete',
    'DROP TRIGGER IF EXISTS graph_about_graph_relations_update',
    'DROP TRIGGER IF EXISTS graph_about_graph_merges_insert',
    'DROP TRIGGER IF EXISTS graph_about_graph_merges_delete',
    'DROP TRIGGER IF EXISTS graph_about_graph_merges_update',
    'DROP TRIGGER IF EXISTS graph_about_org_profiles_insert',
    'DROP TRIGGER IF EXISTS graph_about_org_profiles_delete',
    'DROP TRIGGER IF EXISTS graph_about_org_profiles_update',
    'DROP TRIGGER IF EXISTS graph_about_org_edits_insert',
    'DROP TRIGGER IF EXISTS graph_about_org_edits_delete',
    'DROP TRIGGER IF EXISTS graph_about_org_edits_update',
    'DROP TRIGGER IF EXISTS graph_about_share_threads_insert',
    'DROP TRIGGER IF EXISTS graph_about_share_threads_delete',
    'DROP TRIGGER IF EXISTS graph_about_share_threads_update',
    'DROP TRIGGER IF EXISTS graph_about_events_insert',
    'DROP TRIGGER IF EXISTS graph_about_event_projects_insert',
    'DROP TRIGGER IF EXISTS graph_about_event_projects_delete',
    'DROP TRIGGER IF EXISTS graph_about_event_projects_update',
    'DROP TRIGGER IF EXISTS graph_part_event_gone',
    'DROP TRIGGER IF EXISTS graph_part_event_deleted',
    'DROP TRIGGER IF EXISTS graph_part_events_gone',
    'DROP TRIGGER IF EXISTS graph_part_events_deleted',
    'DROP TRIGGER IF EXISTS graph_part_emptied',
    'DROP VIEW IF EXISTS graph_noted',
    'DROP INDEX IF EXISTS graph_pairs_b',
    'DROP INDEX IF EXISTS graph_root_node',
    'DROP TABLE IF EXISTS graph_person',
    'DROP TABLE IF EXISTS graph_find',
    'DROP TABLE IF EXISTS graph_who_due',
    'DROP TABLE IF EXISTS graph_about',
)
STATE = ('people', 'writing', 'counted')  # what the lists' state (lists.state) has only for these builds


def group(text):
    """The group a note of this id has (the trigger graph_noted_insert), one of GROUPS."""
    at = lambda i: ord(text[i - 1]) if len(text) >= i else 0
    return (len(text) * 961 + at(5) * 3 + at(7) * 29791 + at(8) * 31 + at(9) * 131 + at(10) * 17 + at(12) * 7 + at(14) * 1033) % GROUPS


def following(db):
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='graph_about'").fetchone() is not None


def watched(db):
    """The tables whose changes are noted."""
    made = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND name GLOB 'graph_about_*'")}
    return sorted(t for t in TRIGGERS if f'graph_about_{t}_insert' in made)


@contextlib.contextmanager
def _alone(db):
    db.execute('BEGIN IMMEDIATE')
    try:
        yield
        db.execute('COMMIT')
    finally:
        if db.in_transaction:
            db.execute('ROLLBACK')


def follow(db):
    """Before a build: what changes is noted from here on, once the lists are there."""
    there = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if not {'graph_lists', 'graph_touched', 'events'} <= there or following(db) and not there & TRIGGERS.keys() - set(watched(db)):
        return
    with _alone(db):
        made = watched(db)
        for sql in (*TABLES, *(sql for table, sqls in TRIGGERS.items() if table in there and table not in made for sql in sqls)):
            db.execute(sql)


def unfollow(db):
    """Nothing of it left, and nothing noted from here on."""
    from machine.graph import lists  # it imports this module
    if following(db):
        with _alone(db):
            for sql in UNFOLLOW:
                db.execute(sql)
            lists.set_state(db, {k: v for k, v in lists.state(db).items() if k not in STATE})


def concern(db, numbers):
    """These are, or were, on a message that changed."""
    if following(db):
        db.executemany('INSERT INTO graph_who_due(n) VALUES(?)', [(n,) for n in numbers])


@contextlib.contextmanager
def moving(db, *people, events=()):
    """Around writes to graph_events that aren't a build's, about these people of the Graph and these messages only: the next build
    makes them again with all their messages. A change there that isn't said here sends it over everyone."""
    from machine import stamps
    from machine.graph import lists  # it imports this module
    before = stamps.counter(db, 'graph_events') if following(db) else None
    yield
    if before is None or 'people' not in (state := lists.state(db)) or state['people']['mark'].get('graph_events') != before:
        return
    who = lists.Who(db)
    numbers = {i: who.number(i, make=False) for i in people}
    concern(db, [n for n in numbers.values() if n is not None])
    lists.unrooted(db, [n or -abs(who.mark(i)) for i, n in numbers.items()])
    db.executemany('INSERT OR IGNORE INTO graph_touched VALUES(?)', [(e,) for e in events])
    state['people']['mark']['graph_events'] = stamps.counter(db, 'graph_events')
    lists.set_state(db, state)


def empty(db):
    """Nothing kept of anyone, and nothing noted."""
    for sql in ('DELETE FROM graph_person', 'DELETE FROM graph_find', 'DELETE FROM graph_who_due', 'DELETE FROM graph_about'):
        db.execute(sql)


# What the triggers above do for each message that goes, for all that went since the lists were last brought up to date
EMPTIED_SINCE = """UPDATE graph_person SET what=NULL,digest=0 WHERE what IS NOT NULL AND n IN (
    WITH went(id) AS (SELECT t.event_id FROM graph_touched t WHERE NOT EXISTS(SELECT 1 FROM events e WHERE e.id=t.event_id AND e.deleted=0)),
    lost(n) AS (
        SELECT o.n FROM went CROSS JOIN graph_on o ON o.event_id=went.id WHERE CASE WHEN o.name IS NULL
            THEN NOT EXISTS(SELECT 1 FROM (SELECT event_id FROM graph_on WHERE n=o.n AND event_id!=went.id LIMIT 200) p JOIN events e ON e.id=p.event_id WHERE e.deleted=0)
            ELSE (SELECT c FROM graph_names_on WHERE n=o.n AND name=o.name)<=8*(1+(SELECT count(*) FROM graph_touched))
                AND NOT EXISTS(SELECT 1 FROM graph_on p JOIN events e ON e.id=p.event_id WHERE p.n=o.n AND p.name=o.name AND e.deleted=0) END
        UNION SELECT s.key FROM went CROSS JOIN graph_says s ON s.event_id=went.id
            WHERE NOT EXISTS(SELECT 1 FROM graph_says t JOIN events e ON e.id=t.event_id WHERE t.key=s.key AND t.what=s.what AND t.value=s.value AND e.deleted=0)),
    theirs(n) AS (SELECT f.n FROM lost l CROSS JOIN graph_find f ON f.mark=l.n)
    SELECT n FROM theirs UNION SELECT g.mark FROM theirs t CROSS JOIN graph_find g ON g.n=t.n WHERE g.mark>0 AND g.mark<4294967296 UNION SELECT 0 FROM theirs)"""


def emptied_since(db):
    """After rows of an earlier snapshot are written: those of whom the last message went meanwhile are emptied, as a deletion does."""
    db.execute(EMPTIED_SINCE)


def wiped(db):
    """Which time every row went (the triggers for many deletions), None when none did."""
    return (db.execute('SELECT digest FROM graph_person WHERE n=-1').fetchone() or (None,))[0]


def filled_again(db, time):
    """After a build over everyone whose snapshot had this time: a later one still counts."""
    db.execute('DELETE FROM graph_person WHERE n=-1 AND digest=?', (time,))


def unsaid_after(db, at):
    """What a build from the messages wrote itself is nothing said of anyone."""
    db.execute('DELETE FROM graph_about WHERE at>?', (at,))


def noted_until(db, due, about, after):
    """A build published: what it read of the notes goes, and what its own publish made (after); others' stay for the next."""
    db.execute('DELETE FROM graph_who_due WHERE at<=?', (due,))
    db.execute('DELETE FROM graph_about WHERE at<=? OR at>?', (about, after))


def keep(db, rows, off, on, gone):
    """rows: (number, digest, text); off, on: (mark, number) that go and come; gone: whose rows go."""
    db.executemany('INSERT OR REPLACE INTO graph_person(n,digest,what) VALUES(?,?,?)', rows)
    db.executemany('DELETE FROM graph_find WHERE mark=? AND n=?', off)
    db.executemany('INSERT OR IGNORE INTO graph_find(mark,n) VALUES(?,?)', on)
    db.executemany('DELETE FROM graph_person WHERE n=?', [(n,) for n in gone])
    db.executemany('DELETE FROM graph_find WHERE n=?', [(n,) for n in gone])


def noted(db):
    """The last note of a person on a changed message, and of something changed about someone."""
    if not following(db):
        return None
    return tuple(db.execute('SELECT (SELECT coalesce(max(at),0) FROM graph_who_due),(SELECT coalesce(max(at),0) FROM graph_about)').fetchone())
