"""Why a line stands under Subscriptions and not under Bills (flag `admin`): `assistant raw admin_why '{"line": "its name"}'`. It works the
line out again as the sorting does (rows.py) and writes nothing. The answer holds no name, amount, day or text of the owner's: only the kind of each
message, which facts it has, how many amounts the text of one without an amount has, and the conditions that kept the line."""
import json

from machine.admin import alike, papers, rows
from machine.admin.checks import Text

FACTS = ('items', 'plan', 'product')


def _paper(db, p):
    seen = {}
    if not p.get('total') and (r := db.execute('SELECT body FROM events WHERE id=?', (p.get('event'),)).fetchone()):
        seen = {'text': Text(r['body']).amounts(), 'file': Text(papers._files(db, p['event'])).amounts()}
    return {'role': p['role'], 'amount': bool(p.get('total')), **seen, 'tells': [k for k in rows.TELLS if p.get(k)], **{k: bool(p.get(k)) for k in FACTS}, 'domains': bool(alike.domains(p))}


def why(db, name, areas, today):
    """{'lines': [{'kept_by': the conditions, 'waiting': whether it still has to be sorted, 'papers'}]}, one for each line of that name."""
    held = [r['id'] for r in db.execute('SELECT id,said FROM admin_contracts ORDER BY id') for row in [json.loads(r['said'])]
            if any(alike.same_name(name, row.get(k)) for k in ('product', 'supplier') if row.get(k))]
    refs = {i: {r[0] for r in db.execute("SELECT r.ref_key FROM admin_uses u JOIN admin_papers p ON p.event_id=u.event_id JOIN admin_refs r ON r.paper_id=p.id "
                                         "WHERE u.row_id=? AND r.ref_key GLOB '[st]:*'", (i,))} for i in held}
    waiting = {r[0][len('again:'):] for r in db.execute("SELECT name FROM admin_state WHERE name>='again:' AND name<'again;'")}
    looked = []
    if every := sorted(set().union(*refs.values())):
        rows._worked_out(db, every, areas, today, looked)
    found = {r['id']: (kept, g.papers) for r, g, kept in looked}
    out = []
    for i in held:
        kept, its = found.get(i, (['brought by the Subscriptions routine' if i.startswith('r:') else 'worked out as another line now'], []))
        out.append({'kept_by': kept or ['nothing: it is a bill once it is sorted again'], 'waiting': bool(refs[i] & waiting), 'papers': [_paper(db, p) for p in its]})
    return {'lines': out}
