"""Whose a promise is, when its message has several people on it: a promise has a message and a name, no link to a person."""
import json
import re
import unicodedata


def plain(text):
    """A name or an identifier as it is compared: its words, folded."""
    return ' '.join(re.findall(r'\w+', unicodedata.normalize('NFKC', str(text or '')).casefold()))


def names(key, name, info=None, identifiers=None):
    """What a person can be called by exactly: their name and each identifier without its kind ("email:"), from their
    info or, given, from their identifiers."""
    found = (json.loads(info or '{}').get('identifiers') or ()) if identifiers is None else identifiers
    return {plain(name)} | {plain(str(i).partition(':')[2] or i) for i in (key, *found)}


def of_others(db, node_id):
    """Ids of the promises on this person's messages that are someone else's: who is exactly another person on that
    message (their name or an address) and can't be this one. Anything less sure (a first name, a role, two people, a
    name nobody on the message has, an older name) stays with everyone on the message."""
    row = db.execute("SELECT name,info FROM graph_nodes WHERE id=? AND kind='person'", (node_id,)).fetchone()
    if not row:
        return set()  # a project or an organization has the promises of all its messages
    mine, others = names(node_id, *row), {}
    # CROSS JOIN keeps the order: their messages, the promises on those, then who else is on them. Left to itself SQLite
    # began with everybody.
    for r in db.execute("SELECT p.id,p.who,n.id AS node,n.name,n.info FROM graph_events t CROSS JOIN promises p ON p.event_id=t.event_id "
                        "CROSS JOIN graph_events g ON g.event_id=p.event_id CROSS JOIN graph_nodes n ON n.id=g.node_id "
                        "WHERE t.node_id=? AND g.node_id<>? AND n.kind='person'", (node_id, node_id)):
        others.setdefault((r['id'], plain(str(r['who']).removeprefix('wa:'))), set()).update(names(r['node'], r['name'], r['info']))
    words = {w for name in mine for w in name.split()}
    own = lambda who: any(set(name.split()) <= set(who.split()) for name in mine if name) or set(who.split()) <= words
    return {pid for (pid, who), found in others.items() if who and who in found and not own(who)}


WHOSE_SQL = ("SELECT p.id,p.who,n.id AS node,n.name FROM promises p JOIN graph_events g ON g.event_id=p.event_id "
             "JOIN graph_nodes n ON n.id=g.node_id WHERE n.kind='person'")
UNLINKED_SQL = WHOSE_SQL + ' AND p.entity_id IS NULL'  # core.ENTITY_REFS: a promise's entity id column


def whose(db, unlinked=False):
    """{promise id: the node id of the one person on its message that who names exactly (their name or an identifier)}.
    A promise whose who fits nobody on the message, or two people, is left out: nothing is guessed. unlinked: only the
    promises with no entity id yet (entities.link). Fixed SQL: no caller text reaches the query."""
    from machine.store import graph_identifiers  # a node's info can be tens of KB: its identifiers come from the index
    graph_identifiers.ensure(db)
    rows = db.execute(UNLINKED_SQL if unlinked else WHOSE_SQL).fetchall()
    known = {}
    people = sorted({r[2] for r in rows})
    for i in range(0, len(people), 500):
        part = people[i:i + 500]
        for identifier, node in db.execute(f"SELECT identifier,node_id FROM graph_identifiers WHERE node_id IN ({','.join('?' * len(part))})", part):
            known.setdefault(node, []).append(identifier)
    found, called = {}, {}
    for promise, who, node, name in rows:
        who = plain(str(who).removeprefix('wa:'))
        if node not in called:  # once per person: a busy one is on many messages
            called[node] = names(node, name, identifiers=known.get(node, ()))
        if who and who in called[node]:
            found.setdefault(promise, set()).add(node)
    return {promise: nodes.pop() for promise, nodes in found.items() if len(nodes) == 1}
