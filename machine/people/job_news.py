"""One job move, told once (docs/intelligence.md, "Someone's new job"): LinkedIn's connections, its Catch Up page and
LeadDelta can each see the same move, in other words and on other days. Every one of them comes here.

The same move: the same person and company, seen by another route within SAME_DAYS, or by the same route with the same title. A
side that doesn't know the company, or knows only THAT they moved, is the same move too. The first line on their page
stays; a later route is added to it and fills in what the line didn't say. Another title from the same route is a new move.

The line is crm.record_changes, field job: new {'title', 'company', 'via', 'routes': [{'route', 'at', 'title', 'company'}]}, put
together from its routes (_line).

`at` is when it was true: the item's date. Never when it was read. The caller holds the transaction."""
import datetime as dt
import json

from machine.graph import core as graph
from machine.people import crm
from machine.sources import detail_rules, detail_sources, enrichment

SAME_DAYS = 60
NEWS_DAYS = 14  # older: their details are filled in, but it is no news
# route: (what the line says saw it, the source its details are kept as; None: the caller keeps them itself)
ROUTES = {'connections': ('LinkedIn', None), 'leaddelta': ('LeadDelta', None),
          'catch_up': ('LinkedIn', 'linkedin_catch_up')}
PARTS = ('title', 'company')
LISTED = 'leaddelta'  # an imported list: it only counts where LinkedIn itself says nothing, and the agent gets no such line (App.graph_query_action)


def folded(text):
    return graph.folded_words(text)


def same_company(a, b):
    a, b = folded(a), folded(b)
    return bool(a and b) and (a == b or f' {a} ' in f' {b} ' or f' {b} ' in f' {a} ')


def same_part(part, a, b):
    return detail_rules.same(part, a, b) or part == 'company' and same_company(detail_rules.company_key(a), detail_rules.company_key(b))


def _when(value):
    at = dt.datetime.fromisoformat(str(value))
    return at if at.tzinfo else at.replace(tzinfo=dt.timezone.utc)


def _kept(db):
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='record_changes'").fetchone()


def _lines(db, group):
    out = []
    for r in db.execute("SELECT id,new,at FROM record_changes WHERE field='job' AND node_id IN (SELECT value FROM json_each(?)) ORDER BY at DESC,id DESC",
                        (json.dumps(group),)):
        try:
            said = json.loads(r['new'] or '{}')
            if isinstance(said, dict):
                out.append({'id': r['id'], 'at': _when(r['at']), 'said': said})
        except ValueError:
            continue
    return out


def _routes(line):
    """What saw it; a line from before routes were kept says it by `via`."""
    said = line['said']
    return said.get('routes') or [{'route': next((r for r, (via, _) in ROUTES.items() if via == said.get('via')), None), 'at': line['at'].isoformat(),
                                  **{p: said[p] for p in PARTS if said.get(p)}}]


def _line(routes):
    """What the line says, from all that saw the move: the first to name each part."""
    knows = [r for r in routes if any(r.get(p) for p in PARTS)]
    said = [r for r in knows if r['route'] != LISTED] or knows or routes
    return {**{p: v for p in PARTS if (v := next((r[p] for r in said if r.get(p)), None))}, 'via': (ROUTES.get(said[0]['route']) or ROUTES['connections'])[0], 'routes': routes}


def _same(line, new, route, at, last):
    """Whether what this route says now is the move of this line. last: it is their latest one."""
    said = line['said']
    agree = {p: same_part(p, said[p], new[p]) for p in PARTS if said.get(p) and new.get(p)}
    if last and new and all(agree.get(p) for p in new):
        return True  # also long after: a slow source
    if abs(at - line['at']) > dt.timedelta(days=SAME_DAYS) or agree.get('company') is False:
        return False
    return agree.get('title') is not False or route not in {r.get('route') for r in _routes(line)}


def _group(db, node_id):
    row = graph.resolve(db, str(node_id or ''))
    return (row, crm.group_of(row)) if row and row['kind'] == 'person' else (None, [])


def outdated(db, group, field, value, at):
    """Whether something else was said of this detail after `at`: what was true then says nothing about now. A record first
    read later (an old contact, imported today) doesn't say how old it is, their own words then do."""
    day = at.isoformat()[:10]
    return any(r['value'] and (detail_rules.changed_on(r) > day or r['rank'] >= enrichment.STATED and detail_rules.said_on(r) > day)
               and not detail_rules.same(field, r['value'], value)
               for r in detail_sources.everyone(db, group, (field,)).get(field, ()))


def keep(db, node_id, fields, at, source, account=None, rank=enrichment.STATED, moved=False):
    """Keeps what one item says about someone ({field: value}) as this source's, as of `at`: only where nobody, this source
    included, said something else later. moved: the item itself says it is new, so it counts over what was said before.
    Returns how many facts changed."""
    row, group = _group(db, node_id)
    if not row or not enrichment.details_on(db):
        return 0
    at, changed = _when(at), 0
    for field, value in fields.items():
        value = enrichment.clean_fact(field, value)
        if not value or outdated(db, group, field, value, at):
            continue
        mine = [r for r in detail_sources.everyone(db, group, (field,)).get(field, ()) if r['source'] == source]
        if any(_when(r['seen_at']) > at for r in mine):
            continue  # read newest first: a later item of this source said it, or something else, already
        changed += enrichment.offer_facts(db, [([row['id']], {field: value}, rank)], source, at.isoformat(), account=account)
        if moved:
            detail_sources.moved(db, row['id'], field, source, at.isoformat(), account)
            if enrichment.rules_on(db):
                changed += enrichment.settle(db, row['id'], [field], at.isoformat())
    return changed


def moved(db, node_id, new, at, route, account=None, old=None, now=None):
    """Someone moved on, as one route says it. new: {'title', 'company'}, what it knows of them, maybe neither. old: the same of
    before, when the route knows; else what their page said. Returns 'new' (the first to say so, and lately), 'same' (it is
    told already), 'older' (over NEWS_DAYS ago) or None (nobody we know)."""
    if not _kept(db) and not db.in_transaction:
        crm.ensure(db)  # a script, which would end the caller's transaction: they have the table then (linkedin_connections, crm.ensure)
    row, group = _group(db, node_id)
    if not row:
        return None
    source = ROUTES[route][1]
    at = _when(at)
    now = _when(now or crm.now_iso())
    new = {p: enrichment.clean_fact(p, new.get(p)) for p in PARTS if enrichment.clean_fact(p, new.get(p) or '')}
    was = None
    if old is None:
        facts = enrichment.best_facts(list(enrichment.people_facts(db, PARTS, group).values()))
        read = {r[0] for r in db.execute('SELECT field FROM person_facts WHERE event_id IS NOT NULL AND identifier IN (SELECT value FROM json_each(?))', (json.dumps(group),))}
        old = {p: facts[p][0] for p in PARTS if facts.get(p) and p not in read}  # one read in a message would outlive it here
        was = None if new else old.get('company')  # for whoever learns later where they went (recent)
        if not new or all(p in old and same_part(p, old[p], new[p]) for p in new) or any(outdated(db, group, p, new.get(p) or '', at) for p in PARTS):
            old = {}  # their page says it already, or was changed since: what came before isn't known
    if source:
        keep(db, node_id, new, at, source, account, moved=True)
    mark = {'route': route, 'at': at.isoformat(), **({'was': was} if was else {}), **new}
    lines = _lines(db, group)
    line = next((x for n, x in enumerate(lines) if _same(x, new, route, at, n == 0)), None)
    if line:
        routes = _routes(line)
        if not any(r['route'] == route and all(r.get(p) == new.get(p) for p in PARTS) for r in routes):
            crm.rewrite(db, line['id'], json.dumps(_line([*routes, mark])))
        return 'same'
    crm.change(db, node_id, 'job', json.dumps(old) if old else None, json.dumps(_line([mark])), at.isoformat())
    return 'older' if now - at > dt.timedelta(days=NEWS_DAYS) else 'new'


def told(db, node_id):
    """Their latest move: {'title', 'company', 'via', 'at', 'routes'}, or None. routes: which said so and when, in the order they came in."""
    row, group = _group(db, node_id)
    line = next(iter(_lines(db, group)), None) if row else None
    return line and {**{p: line['said'].get(p) for p in (*PARTS, 'via')}, 'at': line['at'].isoformat(), 'routes': _routes(line)}


def between_companies(change):
    """Whether a move of recent() is to another company, both known: never a new title or a headline put differently."""
    old, new = change['old'].get('company'), change['new'].get('company')
    return bool(old and new) and not same_company(old, new)


def in_a_todo(db, name, since):
    """Whether a to-do of these days names this person already (LinkedIn's mail about the same move, the review's own, a
    congratulation), so one move never makes two."""
    full = f' {folded(name)} '
    return any(full in f" {folded(f'{title} {body}')} " for title, body in
               db.execute("SELECT title,body FROM suggestions WHERE created_at>=? AND +created_at>''", (since,)))  # by its index suggestions_first


def recent(db, since):
    """The moves that were so since then (an ISO time), of people still in the Graph: [{'node_id', 'old', 'new', 'at', 'routes': the
    names of what saw it}]. old: also the company their page had when a route only knew that they moved."""
    out = []
    if not _kept(db):
        return out
    for r in db.execute("SELECT node_id,old,new,at FROM record_changes WHERE field='job' AND at>=? ORDER BY at,id", (_when(since).astimezone(dt.timezone.utc).isoformat(),)).fetchall():
        row = graph.resolve(db, r['node_id'])
        if row and row['kind'] == 'person':
            new, old = (json.loads(r[k] or 'null') or {} for k in ('new', 'old'))
            routes = _routes({'at': _when(r['at']), 'said': new})
            was = next((x['was'] for x in routes if x.get('was')), None)
            out.append({'node_id': row['id'], 'old': old or ({'company': was} if was else {}), 'new': new, 'at': r['at'], 'routes': {x.get('route') for x in routes}})
    return out
