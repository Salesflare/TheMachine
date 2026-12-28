"""The people and organizations of the Graph, counted and picked in plain code: by position, organization, country, industry, tag, connection, last contact
or since when. Every count is of the same records its list shows, and what isn't known is counted too, so they add up to the whole.

`people` and `organizations` read them once, as plain rows; `only` keeps some of them, `count` groups them. sees(record) -> bool, when given,
leaves out a record before anything is counted: who asks may not know it is there."""
import datetime as dt
import json
import re
import unicodedata

from machine.graph import describe, positions
from machine.people import linkedin_connections

UNKNOWN = ''  # the group of those nothing is known of
WAIT = '?'    # a title not read yet (positions)
PEOPLE_BY = ('position', 'organization', 'country', 'industry', 'tag', 'connection', 'contact', 'since')
ORGANIZATIONS_BY = ('industry', 'country', 'tag', 'people', 'contact')
MANY = ('tag', 'connection')  # a record can be in more than one of these
CONTACT = ((30, 'month'), (90, 'quarter'), (365, 'year'))  # days since the last contact


def clean_name(name):
    """A name as people say it: without the emoji, badges and slogans some write behind it."""
    kept = ''.join(' ' if unicodedata.category(c) in ('So', 'Sk', 'Cs', 'Co', 'Cn') or c in '\ufe0f\u200d\u20e3' else c for c in str(name or ''))
    short = re.split(r'\s{0,3}[|•]\s{0,3}|\s{1,3}[–—-]\s{1,3}', kept.strip(' ,;|•-'), maxsplit=1)[0]
    return ' '.join((short or kept).split()).strip(' ,;') or str(name or '').strip()


def headlines(db, accounts):
    """{person: their latest LinkedIn headline}, their own words about what they do. accounts: the LinkedIn ones."""
    theirs, out = {}, {}
    for node, event, headline in db.execute(
            "SELECT g.node_id,e.id,json_extract(e.metadata,'$.headline') said FROM events e JOIN graph_events g ON g.event_id=e.id "
            "WHERE e.account_id IN (SELECT value FROM json_each(?)) AND e.kind='linkedin.message' AND e.deleted=0 AND said IS NOT NULL ORDER BY e.occurred_at",
            (json.dumps(accounts),)):
        if isinstance(headline, str) and headline.strip():
            theirs.setdefault(node, []).append((event, headline))
    while theirs:  # each one's newest that is no group's, which only the row itself says (SQL can't read that field where messages are protected)
        last = {node: found.pop() for node, found in theirs.items()}
        groups = {r['id'] for r in db.execute('SELECT id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([e for e, _ in last.values()]),))
                  if loaded(r['metadata']).get('group') is not None}
        out.update({node: ' '.join(headline.split())[:200] for node, (event, headline) in last.items() if event not in groups})
        theirs = {node: found for node, found in theirs.items() if found and node not in out}
    return out


def loaded(value):
    try:
        found = json.loads(value or '{}')
    except ValueError:
        return {}
    return found if isinstance(found, dict) else {}


def record(row, info):
    profile = info.get('profile') if isinstance(info.get('profile'), dict) else {}
    return dict(id=row['id'], name=clean_name(row['name']), last=str(row['last_at'] or '')[:10], strength=row['strength'] or 0, side=info.get('side'), tags=[str(x) for x in info.get('tags') or ()],
                country=describe.country_of(profile.get('country')) or describe.country_of(profile.get('location')) or '', industry=str(profile.get('industry') or '')), profile


def organizations(db, sees=None):
    """[{id, name, last, strength, tags, country, industry, people}], the ones the owner is most in touch with first."""
    out, there = [], {}
    for row in db.execute("SELECT json_extract(info,'$.org') org,count(*) n FROM graph_nodes WHERE kind='person' GROUP BY org"):
        there[row['org']] = row['n']
    for row in db.execute("SELECT id,name,last_at,strength,info FROM graph_nodes WHERE kind='org' ORDER BY strength DESC,id"):
        found, _ = record(row, loaded(row['info']))
        if sees is None or sees(found):
            out.append(dict(found, people=there.get(row['id'], 0)))
    return out


def people(db, services=None, sees=None):
    """[{id, name, last, strength, tags, title, company, org, country, industry, connections, since}], the closest first.
    services: {account: its service}. title is their own line about themselves where no title is known."""
    services, out = services or {}, []
    orgs, said = {o['id']: o for o in organizations(db)}, headlines(db, [a for a, s in services.items() if s == 'linkedin'])
    for row in db.execute("SELECT id,name,last_at,strength,info FROM graph_nodes WHERE kind='person' ORDER BY strength DESC,id"):
        info = loaded(row['info'])
        found, profile = record(row, info)
        org = orgs.get(info.get('org')) or {}
        title, company = profile.get('title'), profile.get('company')
        if not (title and company) and said.get(row['id']):
            named = linkedin_connections.job(said[row['id']], [org['name']] if org else ())
            title, company = title or named[0], company or named[1]
        found.update(title=str(title or ''), line=str(title or said.get(row['id']) or ''), company=str(org.get('name') or company or ''), org=org.get('id'), since=str(profile.get('linkedin_since') or '')[:4],
                     country=found['country'] or org.get('country') or '', industry=found['industry'] or org.get('industry') or '',
                     connections=sorted({services[a] for a in info.get('accounts') or () if a in services} | ({'linkedin'} if any(str(i).startswith('li:') for i in info.get('identifiers') or ()) else set())))
        if sees is None or sees(found):
            out.append(found)
    return out


def days_since(row, today):
    return (today - dt.date.fromisoformat(row['last'])).days if row['last'] else None


def groups_of(row, by, today, kinds=None):
    """The groups a record is in; [UNKNOWN] when nothing is known, [WAIT] for a title not read yet. kinds: positions.kept."""
    if by == 'position':
        line = positions.plain(row['line'])
        kind = (kinds or {}).get(positions.mark(line)) if line else 'none'
        return [WAIT if kind is None else UNKNOWN if kind == 'none' else kind]
    if by == 'contact':
        days = days_since(row, today)
        return [UNKNOWN if days is None else next((name for most, name in CONTACT if days <= most), 'older')]
    if by == 'people':
        return [str(row['people'])]
    value = row[{'organization': 'company', 'tag': 'tags', 'connection': 'connections'}.get(by, by)]
    return (value or [UNKNOWN]) if isinstance(value, list) else [value or UNKNOWN]


def count(rows, by, today, kinds=None):
    """[(group, how many)], the most first and what isn't known last. One name is written in more ways ("Acme", "ACME"): it
    counts once, as most write it."""
    ways, out = {}, {}
    for row in rows:
        for group in dict.fromkeys(groups_of(row, by, today, kinds)):
            key = describe.folded(group)
            out[key] = out.get(key, 0) + 1
            ways.setdefault(key, {}).setdefault(group, 0)
            ways[key][group] += 1
    listed = [(max(ways[key].items(), key=lambda w: (w[1], w[0]))[0], n) for key, n in out.items()]
    if by in ('contact', 'since'):
        order = [name for _, name in CONTACT] + ['older']
        return sorted(listed, key=lambda g: (g[0] == UNKNOWN, order.index(g[0]) if g[0] in order else 0, '' if g[0] in order else str(9999 - int(g[0])) if g[0].isdigit() else g[0]))
    return sorted(listed, key=lambda g: (g[0] in (UNKNOWN, WAIT), g[0] == WAIT, -g[1], g[0].casefold()))


def inside(row, by, group, today, kinds=None):
    return describe.folded(group) in {describe.folded(g) for g in groups_of(row, by, today, kinds)}


def only(rows, wanted, today, kinds=None):
    """The rows that fit all of wanted: position (keys), title, organization, country (codes), industry, tag, connection,
    quiet and recent (days since the last contact)."""
    def fits(row):
        for key, value in wanted.items():
            if key in ('position', 'tag', 'connection', 'country'):
                ok = any(inside(row, key, v, today, kinds) for v in value)
            elif key == 'title':
                ok = describe.said(row['line'], value)
            elif key in ('organization', 'industry'):
                has = describe.folded(row.get('company', row['name']) if key == 'organization' else row['industry'])
                ok = describe.folded(value) in has or describe.said(has, value)  # or one of more
            elif key in ('quiet', 'recent'):
                days = days_since(row, today)
                ok = days is not None and (days > value if key == 'quiet' else days <= value)
            else:
                ok = True
            if not ok:
                return False
        return True
    return [row for row in rows if fits(row)]
