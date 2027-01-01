"""How do you know this? on a person's or organization's page (docs/intelligence.md, "Where each detail comes from"), with
`detail_sources` on: for one detail, which sources say what now, since when and in which message, and what it was before.

page() is what the page itself needs: the numbers and addresses only a source knows, and two values nobody can choose
between. answer() is worked out when the owner presses a detail. record() is all of it at once with the log, for
`assistant details`. A teammate or a shared record gets none of it. Reads only, and no model."""
import collections
import json

from machine import change_log
from machine.graph import core as graph
from machine.owner_error import OwnerError
from machine.people import departures, signature_details, signature_shared
from machine.sources import detail_rules, detail_sources, enrichment

BEFORE = 5            # earlier values shown
LINES = 200           # of the log, the latest
NAMES_FROM = 200      # their latest messages, for how their name is written
LOOKED_UP = {'location': 'city'}  # a detail the look-up has under another name


def _person(db, node):
    row = graph.resolve(db, str(node or ''))
    if not row or row['kind'] not in ('person', 'org'):
        return None, {}, []
    info = json.loads(row['info'] or '{}')
    return row, info, sorted(set(info.get('identifiers') or ()) | {row['id']}) if row['kind'] == 'person' else [row['id']]


def _made(value, rank, source, at, **more):
    """A row for what is kept in its own table: a look-up's detail, the owner's edit."""
    return {'value': str(value), 'rank': rank, 'source': source, 'first_at': at, 'changed_at': at, 'seen_at': at, 'place': None, 'how': 'field', 'event_id': None, **more}


def _said(db, ids, fields):
    """{field: rows}: detail_sources' with the look-ups' and the owner's own edits."""
    out = detail_sources.everyone(db, ids, fields)
    for profile, at in db.execute("SELECT profile,fetched_at FROM person_profiles WHERE status='found' AND profile IS NOT NULL "
                                  'AND identifier IN (SELECT value FROM json_each(?))', (json.dumps(ids),)).fetchall():
        found = json.loads(profile)
        for field in fields:
            value = found.get(field) or found.get(LOOKED_UP.get(field))
            if isinstance(value, str) and value and field != 'name':
                out.setdefault(field, []).append(_made(value, 0, 'lookup', at))
    for kept, at in db.execute('SELECT fields,updated_at FROM person_edits WHERE identifier IN (SELECT value FROM json_each(?)) ORDER BY updated_at', (json.dumps(ids),)):
        edits = json.loads(kept)
        for field in fields:
            for value in (edits.get(field + 's') or {}).get('added', ()) if field in detail_sources.LISTS | {'email'} else [edits[field]] if isinstance(edits.get(field), str) else ():
                out.setdefault(field, []).append(_made(value, detail_rules.OWNER, 'owner', at))
    return out


def page(db, found):
    """{'details': {'on', 'phones': [{value, place, by}], 'addresses': [{line, place, by}], 'either': {field: [{value, source}]}, 'hidden': [field]}}
    for a person's page, {'details': {'on'}} for an organization's, {} with the rules off. hidden: shows nothing after "Not
    right", as what is left is older; Edit still says what the sources have."""
    if found.get('kind') not in ('person', 'org') or found.get('team_only') or not enrichment.rules_on(db):
        return {}
    if found['kind'] == 'org':
        return {'details': {'on': True, **_offices(db, found['id'], (found.get('domain') or found['id']))}}
    _, info, ids = _person(db, found['id'])
    wrong, code, domains = enrichment.not_right(db, ids), enrichment.own_code(db), enrichment.domains(ids)
    edits = graph.person_edits_for(db, ids)
    fields = ('title', 'company', 'location', 'phone', 'address')
    said = _said(db, ids, fields)
    out = {'on': True, 'phones': [], 'addresses': [], 'either': {}, 'hidden': []}
    for field in ('title', 'company', 'location'):
        got = detail_rules.judge(field, said.get(field, ()), code, wrong.get(field) or (), domains)
        if field in wrong and got['kind'] == 'none' and any(not detail_rules.not_right(field, r['value'], wrong[field], code) for r in said.get(field, ())):
            out['hidden'].append(field)
        if got['kind'] == 'undecided' and not (field == 'company' and info.get('org')):
            out['either'][field] = [{'value': _best(g)['value'], 'source': _best(g)['source']} for g in got['groups'][:2]]
    shown = [p['value'] for p in info.get('phones') or ()]
    gone = [*wrong.get('phone', ()), *(edits.get('phones') or {}).get('removed', ())]
    places = {}
    numbers = detail_rules.judge('phone', said.get('phone', ()), code, gone)['groups']
    for group in sorted(numbers, key=lambda g: max(map(detail_rules.said_on, g)), reverse=True):  # the one a source said last first
        row, place = _best(group), next((r['place'] for r in group if r['place']), None)
        known = next((v for v in shown if any(detail_rules.same('phone', v, r['value'], code) for r in group)), None)
        if known and place:
            places[known] = place
        elif not known:
            out['phones'].append({'value': row['value'], 'place': place, 'by': row['source']})
    out['places'] = places
    for group in detail_rules.judge('address', said.get('address', ()), code, wrong.get('address') or ())['groups']:
        row = _best(group)
        out['addresses'].append({'value': row['value'], 'line': json.loads(row['value'])['line'], 'place': next((r['place'] for r in group if r['place']), None)})
    return {'details': out}


def _offices(db, node, key):
    """What an organization's people have in common in their signatures: {'phones': [{value}], 'addresses': [{value, line, people}], 'website'}. people: whose
    signature says so, where it has more than one address."""
    kept = db.execute('SELECT fields FROM org_edits WHERE domain=?', (key,)).fetchone()
    found = signature_details.of_org(db, node, json.loads(kept['fields']).get('not_right') if kept else None)
    several = len(found.get('address', ())) > 1
    out = {'phones': [{'value': p['value']} for p in found.get('phone', ())],
           'addresses': [{'value': a['value'], 'line': _line(a['value'], 'address'), 'people': _whose(db, a['rows']) if several else []} for a in found.get('address', ())]}
    return {**out, **({'website': found['website'][0]['value']} if found.get('website') else {})}


def _whose(db, rows):
    """Names of the people whose signature these rows come from."""
    ids = json.dumps(sorted({r['ref'] for r in rows}))
    return [r[0] for r in db.execute('SELECT DISTINCT n.name FROM graph_identifiers i JOIN graph_nodes n ON n.id=i.node_id WHERE i.identifier IN (SELECT value FROM json_each(?)) '
                                     'ORDER BY n.strength DESC,n.name', (ids,))]


def _best(group):
    return max(group, key=lambda r: (r['rank'], str(r['changed_at'] or ''), r['source']))


def _line(value, field):
    return json.loads(value)['line'] if field == 'address' else '' if field == detail_sources.PICTURE else value


def _values(rows, field, shown, code):
    """[{value, agrees, said: [{source, at, event_id}]}], one per value: what the page shows first, then the higher rank and
    the later one, and each value's sources in that order, a source once."""
    same = (lambda a, b: a == b) if field in ('name', 'birthday') else (lambda a, b: detail_rules.same(field, a, b, code))
    agrees = lambda r: bool(shown) and detail_rules.same(field, r['value'], shown, code)  # noqa: E731
    out = []
    for r in sorted(rows, key=lambda r: (agrees(r), r['rank'], str(r['seen_at'])[:10], r['source']), reverse=True):
        value = next((v for v in out if same(v['kept'], r['value'])), None)
        if not value:
            out.append(value := {'kept': r['value'], 'value': _line(r['value'], field), 'agrees': agrees(r), 'said': []})
        said = next((s for s in value['said'] if s['source'] == r['source']), None)
        if not said:
            value['said'].append({'source': r['source'], 'at': str(r['seen_at'])[:10], 'event_id': r['event_id']})
        elif not said['event_id']:
            said['event_id'] = r['event_id']
    return [{k: v for k, v in value.items() if k != 'kept'} for value in out]


NAMES = {'graph_nodes': 'messages', 'graph_names': 'owner'}  # their name as shown, and as the owner gave it


def _kept(profile, field):
    found = json.loads(profile) if profile else {}
    return found.get(field) or found.get(LOOKED_UP.get(field))


def _before(db, ids, tables, field, now_said, code):
    """[{value, source, until}]: what it was before, each value once with when it last changed, the latest first."""
    found = {}
    for r in change_log.history(db, ids):
        table = r['tbl']
        if table not in tables:
            continue
        if table == 'person_facts':
            if r['field'] != field:
                continue
            old, new, source = r['old'], r['new'], json.loads(r['old_row'] or '{}').get('source')
        elif table in NAMES:
            old, new, source = r['old'], r['new'], NAMES[table]
        else:
            old, new = (_kept(x, field) for x in (r['old'], r['new']))
            source = 'lookup' if table in change_log.LOOK_UPS else 'owner'
        if not isinstance(old, str | int) or not old or old == new or any(detail_rules.same(field, str(old), v, code) for v in now_said):
            continue
        key = next((v for v in found if detail_rules.same(field, v, str(old), code)), str(old))
        found[key] = {'value': str(old), 'source': source, 'until': str(r['at'])[:10]}
    return sorted(found.values(), key=lambda b: b['until'], reverse=True)


def _names(db, node, ids, owner):
    """How their messages write their name: [{name: times}], over their latest."""
    from machine.graph.identities import count_name
    names, orgs = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
    for kind, metadata in db.execute('SELECT e.kind,e.metadata FROM (SELECT event_id FROM graph_events WHERE node_id=? ORDER BY at DESC LIMIT ?) g '
                                     'JOIN events e ON e.id=g.event_id WHERE e.deleted=0', (node, NAMES_FROM)):
        for identifier, name, *_ in graph.touches(kind, json.loads(metadata or '{}'), owner, ()):
            if identifier in ids:
                count_name(names, orgs, identifier, name)
    return sum(names.values(), collections.Counter())


def _picture(db, info, rows, edits):
    """(the shown picture's fingerprint, the rows that gave it): its own row when the owner picked it."""
    link = str((info.get('profile') or {}).get('photo') or '')
    found = db.execute('SELECT data,saved_at FROM person_photos WHERE key=?', (link[-32:],)).fetchone() if graph.PICTURE.fullmatch(link) else None
    shown = detail_sources.fingerprint(found['data']) if found else None
    if found and edits.get('photo') == link:
        return shown, [_made(shown, detail_rules.OWNER, 'owner', found['saved_at'])]
    return shown, [r for r in rows if r['value'] == shown]


def answer(db, node, field, owner=None, value=None):
    """{'field', 'value', 'values', 'before', 'own', 'can_say_not_right'} for one detail, as the page asks it when pressed.
    value: which of their numbers, emails or addresses."""
    row, info, ids = _person(db, node)
    if not row or not enrichment.rules_on(db):
        return {'field': field, 'values': [], 'before': []}
    if row['kind'] == 'org':
        return _org(db, row, info, field, value)
    if field == departures.FIELD:  # that they left an organization: value is their address there
        said = departures.left(db, [value] if 'email:' + str(value) in ids else []).get(value)
        said = said and {'value': value, 'agrees': True, 'said': [{'source': departures.SOURCE, 'at': said['said_on'], 'event_id': said['event_id']}]}
        return {'field': field, 'value': value, 'values': [said] if said else [], 'own': False, 'before': [], 'can_say_not_right': bool(said)}
    if field not in graph.DETAIL_FIELDS | {'name', detail_sources.PICTURE}:
        raise OwnerError('Not a detail of a person')
    code, wrong = enrichment.own_code(db), enrichment.not_right(db, ids).get(field) or ()
    profile, rows = info.get('profile') or {}, _said(db, ids, (field,)).get(field, [])
    if field == 'name':
        named = db.execute('SELECT name,created_at FROM graph_names WHERE node_id IN (SELECT value FROM json_each(?)) ORDER BY created_at DESC LIMIT 1', (json.dumps(ids),)).fetchone()
        rows += [_made(named['name'], detail_rules.OWNER, 'owner', named['created_at'])] if named else []
        rows += [_made(name, 2, 'messages', row['last_at'] or '', days=n) for name, n in _names(db, row['id'], ids, owner).most_common(4)] if owner else []
        shown = row['name']
    elif field == 'location':
        shown = profile.get('location') or profile.get('city')
    elif field == detail_sources.PICTURE:
        shown, rows = _picture(db, info, rows, graph.person_edits_for(db, ids))
    elif field in detail_sources.LISTS | {'email'}:
        shown = str(value or '')
    else:
        shown = profile.get(field)
    org = db.execute('SELECT name,info FROM graph_nodes WHERE id=?', (info.get('org'),)).fetchone() if field == 'company' and info.get('org') else None
    if org:  # the organization they're linked to is what the page shows
        shown = org['name']
        if not any(detail_rules.same(field, r['value'], shown, code) for r in rows):
            by_address = json.loads(org['info'] or '{}').get('domain') in enrichment.domains(ids)
            rows.append(_made(shown, 2, 'address' if by_address else 'messages', row['last_at'] or '', days=0))
    if field in detail_sources.LISTS | {'email'}:
        rows += [_made(i.split(':', 1)[1] if field == 'email' else '+' + i.split(':', 1)[1], 2, 'messages', info.get('last_at') or '', days=0)
                 for i in ids if i.startswith('email:' if field == 'email' else 'wa:') and (field != 'phone' or i[3:].isdigit())]
        rows = [r for r in rows if detail_rules.same(field, r['value'], shown, code)]
    rows = [r for r in rows if r['value'] and not detail_rules.not_right(field, r['value'], wrong, code)]
    if field == 'birthday' and rows:
        shown = detail_rules.judge(field, rows, code)['row']['value']
    own = any(r['rank'] >= detail_rules.OWNER and r['source'] == 'owner' and detail_rules.same(field, r['value'], shown or r['value'], code) for r in rows)
    said = [r['value'] for r in rows]
    before = _before(db, ids, NAMES if field == 'name' else ('person_facts', 'person_profiles', *(['person_edits'] if field in graph.PERSON_FIELDS else [])), field, said, code)
    return {'field': field, 'value': shown, 'values': _values(rows, field, shown, code), 'own': own,
            'before': before[:BEFORE] if field not in detail_sources.LISTS else [],
            'can_say_not_right': bool(shown) and not own and not org and field not in ('name', detail_sources.PICTURE)}


def _org(db, row, info, field, value=None):
    """An organization's: the look-up, its address, and what the owner filled in."""
    if field not in ('name', 'phone', 'address') and field not in graph.ORG_FIELDS:
        raise OwnerError('Not a detail of an organization')
    key, rows = info.get('domain') or row['id'], []
    found = db.execute("SELECT profile,fetched_at FROM org_profiles WHERE domain=? AND status='found' AND profile IS NOT NULL", (key,)).fetchone()
    looked = json.loads(found['profile']) if found else {}
    kept = db.execute('SELECT fields,updated_at FROM org_edits WHERE domain=?', (key,)).fetchone()
    edits = json.loads(kept['fields']) if kept else {}
    signed = [r for g in signature_details.of_org(db, row['id'], edits.get('not_right')).get(field, ()) for r in g['rows']] if field in signature_shared.FIELDS else []
    if field in detail_sources.LISTS:
        rows = [r for r in signed if detail_rules.same(field, r['value'], str(value or ''), enrichment.own_code(db))]
        return {'field': field, 'value': value, 'values': _values(rows, field, value, None), 'own': False, 'before': [], 'can_say_not_right': bool(rows)}
    rows += signed
    named = db.execute('SELECT name,created_at FROM graph_names WHERE node_id=?', (row['id'],)).fetchone() if field == 'name' else None
    if edits.get(field) or named:
        rows.append(_made(named['name'] if named else edits[field], detail_rules.OWNER, 'owner', named['created_at'] if named else kept['updated_at']))
    if looked.get(field) and not detail_rules.not_right(field, str(looked[field]), (edits.get('not_right') or {}).get(field) or ()):
        rows.append(_made(looked[field], 0, 'lookup', found['fetched_at']))
    if field == 'website' and info.get('domain'):
        rows.append(_made(enrichment.website(info['domain']), 0, 'address', row['last_at'] or ''))
    shown = row['name'] if field == 'name' else str((info.get('profile') or {}).get(field) or '')
    if field == 'name' and not any(detail_rules.same(field, r['value'], shown) for r in rows):
        rows.append(_made(shown, 0, 'messages', row['last_at'] or '', days=0))
    return {'field': field, 'value': shown, 'values': _values(rows, field, shown, None), 'own': any(r['source'] == 'owner' for r in rows),
            'before': _before(db, [row['id']], NAMES if field == 'name' else ('org_edits', 'org_profiles'), field, [r['value'] for r in rows], None)[:BEFORE], 'can_say_not_right': field not in ('name', 'website')}


def _changes(r):
    """[(field, old, new, rule)] of one line of the log: a look-up's and the owner's edits change several details at once."""
    if r['tbl'] in ('person_facts', 'detail_sources'):
        return [(r['field'], r['old'] and _line(r['old'], r['field']), r['new'] and _line(r['new'], r['field']), r['rule'])]
    if r['tbl'] in NAMES:
        return [('name', r['old'], r['new'], r['rule'])]
    old, new = (json.loads(x) if x else {} for x in (r['old'], r['new']))
    out = [(field, old.get(field), new.get(field), 'owner' if r['tbl'].endswith('_edits') else None)
           for field in sorted((graph.DETAIL_FIELDS | graph.ORG_FIELDS.keys() | {'phones', 'emails', 'city'}) & (old.keys() | new.keys())) if old.get(field) != new.get(field)]
    for field, values in (new.get('not_right') or {}).items():
        out += [(field, value, None, 'not_right') for value in values if value not in ((old.get('not_right') or {}).get(field) or {})]
    return out


def log(db, ids):
    """What changed in someone's details, the latest first: [{at, field, old, new, source, rule, why, counts, event_id,
    old_event_id, compared, deleted}]. counts: the value shown changed, not only what one source says. deleted: a value was
    emptied, with the message it was read in."""
    out = []
    for r in change_log.history(db, ids):
        if r['tbl'] in ('person_facts', 'detail_sources', 'person_edits', 'org_edits', *change_log.LOOK_UPS, *NAMES):
            out += [{'at': r['at'], 'field': field, 'old': old, 'new': new, 'source': r['actor'], 'rule': rule, 'why': r['why'], 'counts': r['tbl'] != 'detail_sources',
                     'event_id': r['event_id'], 'old_event_id': r['old_event_id'], 'compared': json.loads(r['compared'] or '[]'),
                     'deleted': r['old'] is None or r['new'] is None and r['why'] in ('set', 'confirmed')} for field, old, new, rule in _changes(r)]
    return out[::-1][:LINES]


def record(db, node, owner=None):
    """{'id', 'name', 'kind', 'details': [answer()], 'log': [log()]} of one person or organization, or None with the rules off."""
    row, info, ids = _person(db, node)
    if not row or not enrichment.rules_on(db):
        return None
    asked = [('name', None)]
    if row['kind'] == 'org':
        asked += [(field, None) for field in graph.ORG_FIELDS if field != 'notes']
    else:
        more = page(db, {'id': row['id'], 'kind': 'person', **info}).get('details') or {}
        asked += [(field, None) for field in ('title', 'company', 'location', 'birthday', *sorted(graph.DETAIL_FIELDS - detail_sources.LISTS - {'title', 'company', 'location', 'birthday', 'email'}))]
        asked += [('phone', p['value']) for p in (info.get('phones') or []) + more.get('phones', [])] + [('email', e['value']) for e in info.get('emails') or ()]
        asked += [('address', a['value']) for a in more.get('addresses', [])] + [(detail_sources.PICTURE, None)]
        asked += [(departures.FIELD, a) for a in departures.left(db, [i[6:] for i in ids if i.startswith('email:')])]
    details = [answer(db, row['id'], field, owner, value) for field, value in asked]
    return {'id': row['id'], 'name': row['name'], 'kind': row['kind'], 'details': [d for d in details if d['values'] or d['before']], 'log': log(db, ids)}
