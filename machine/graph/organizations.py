"""Organizations people are in: the ones the owner added by hand, and stated organizations joined to
the one with that name or domain, or standing on their own."""

from machine.sources import enrichment
from machine.graph.core import folded_words, most_seen, named_org
from machine import folding

# Where an organization's id is kept besides what a build makes itself
BUILT = ('graph_nodes', 'graph_links', 'graph_events')
ID_COLUMNS = ('node_id', 'identifier', 'org_id', 'org', 'alias', 'target', 'a', 'b', 'domain')


def misfiled(db):
    """{old id: new id} for organizations known by a name in another script than Latin, which all shared one id until
    their letters counted (Ромашка and Василек: org:named:). What the owner put on the shared one goes to the one it
    showed; renamed since, to the one most people are in. Reads only; empty once a build filed them apart."""
    shown = dict(db.execute("SELECT id,name FROM graph_nodes WHERE id GLOB 'org:named:*'"))
    if not shown:
        return {}
    found = {}
    for (name,) in db.execute("SELECT org FROM person_orgs WHERE org GLOB '*[^ -~]*' UNION ALL "
                              "SELECT name FROM manual_nodes WHERE kind='org' AND name GLOB '*[^ -~]*'"):
        if not folding.latin(name) and (new := named_org(name)):
            old = 'org:named:' + '-'.join(folding.ascii_only(name))[:80]
            if old != new and old in shown:
                names = found.setdefault(old, {})
                names[new] = names.get(new, 0) + 1
    latin = {named_org(n) for (n,) in db.execute("SELECT org FROM person_orgs UNION ALL SELECT name FROM manual_nodes WHERE kind='org'")
             if folding.latin(n)} if found else set()
    return {old: named_org(shown[old]) if named_org(shown[old]) in names else max(sorted(names), key=names.get)
            for old, names in found.items() if old not in latin}  # one a Latin name has too stays that one's


def file_apart(db):
    """Moves what is kept under a shared id to the organization it is about (misfiled), in the caller's transaction."""
    moves = misfiled(db)
    tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'") if r[0] not in BUILT] if moves else ()
    for table in tables:
        quoted = '"' + table.replace('"', '""') + '"'  # a name sqlite_master lists; the columns are the fixed ones above
        for column in {c[1] for c in db.execute(f'PRAGMA table_info({quoted})')} & set(ID_COLUMNS):
            for old, new in moves.items():
                db.execute(f'UPDATE OR IGNORE {quoted} SET {column}=? WHERE {column}=?', (new, old))
                if column == 'org':  # a project's or a to-do's: the id without its org:
                    db.execute(f'UPDATE OR IGNORE {quoted} SET org=? WHERE org=?', (new[4:], old[4:]))
    return len(moves)


def place_in_organizations(manual, named_orgs, owner, warmup, members, crm_names, edits, named, paying_names, profiles,
                           said_orgs, inboxes, mailings, nodes, stated, strength, part=None, others=()):
    """part: only these people and their organizations; others: what part.others_in adds the rest of their people to."""
    # Organizations the owner added by hand stand even with nobody in them yet.
    for r in manual:
        if r['kind'] == 'org' and r['identifier'].startswith('org:named:'):
            named_orgs.setdefault(r['identifier'], [])
        elif r['kind'] == 'org' and r['identifier'][4:] not in owner.domains | warmup:
            members.setdefault(r['identifier'][4:], [])

    # Stated organizations join the one with that name or domain, or stand as their own (no domain, never looked up).
    def org_name(domain):
        # A CRM or Stripe name that is only the domain says nothing; a looked-up or readable one reads better.
        said = [n for n in (crm_names.get(domain), paying_names.get(domain)) if n and str(n).strip().lower().removeprefix('www.') != domain]
        return (named.get('org:' + domain) or (said[0] if said else None)
                or ({**(profiles.get(domain) or {}), **edits.get(domain, {})}).get('name')
                or (most_seen(said_orgs[domain])[0] if said_orgs.get(domain) else None) or enrichment.readable_name(domain))
    if part is not None:
        part.others_in(members, named_orgs, inboxes, stated, org_name, *others)
    by_org_name = {}
    for domain in sorted(members):
        by_org_name.setdefault(folded_words(org_name(domain)), domain)
        for node, _ in inboxes.get(domain, ()): mailings.found[node][0] = org_name(domain)  # a shared inbox goes by its organization
    for domain in sorted(members):  # "Acme" is acme.com when no organization is called that
        by_org_name.setdefault(folded_words(domain.split('.')[0]), domain)
    infos = {n[0]: n[9] for n in nodes}
    own = {folded_words(d.split('.')[0]) for d in owner.domains} - {''}
    by_org_name.pop('', None)  # a name without a letter or digit is no key
    known = members
    if part is not None:
        by_org_name = known = part
    for node, said_org in stated.items():
        value = strength[node]
        if not named_org(said_org['org']):
            continue
        if folded_words(said_org['org']) in own:
            infos[node]['colleague'] = True  # the owner's own company, as with an address at the owner's domain
            continue
        given = str(said_org['org_id'] or '')
        domain = given[4:] if given.startswith('org:') and given[4:] in known else by_org_name.get(folded_words(said_org['org']))
        if domain:
            members[domain].append((node, value))
            org_id = 'org:' + domain
        else:
            org_id = named_org(said_org['org'])
            named_orgs[org_id].append((node, value, said_org['org']))
        infos[node].update(org=org_id, org_by=said_org['source'] if said_org['source'] == 'owner' else 'review', org_name=said_org['org'],
                           org_via=said_org['via'], org_event_id=said_org['event_id'], org_at=said_org['said_at'])  # the quote stays sealed
    return (org_name, infos)
