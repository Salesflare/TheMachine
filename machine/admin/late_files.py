"""An invoice or receipt whose amount stands only in its attached file (`file-late:<message>` in admin_state, ids only).

A mail waits papers.FILE_WAIT hours for its file's text, then it is read without it. The files of older mail are read a few at a
time (machine/search/attachment_passages.py), so theirs often comes later. Once it is there, the reader gets that mail once more, and
what it says counts only when it brings the amount. Mail read before this was here: the newest MOST, once."""
import json

from machine.admin import alike, names as names_, papers
from machine.admin.checks import mended, plain, unlisted
from machine.store import first_pass

VERSION = '5'
WAITS, READ = 'file-late', 'file-again'
MOST = 300      # of the mail read before this was here
ROUND = 60      # put back in one go
KINDS = ('invoice', 'receipt')


def _short(found):
    """Whether these papers are an invoice or a receipt without its amount."""
    return any(p['role'] in KINDS for p in found) and not any(p.get('total') for p in found)


def begin(db):
    """Once, with the version that brought this and again with VERSION, in a write transaction: every line is worked out again and asked about
    again (names.py: whether it is a cost at all, and which two are one). The first time a line that held two suppliers' or two payers' papers
    loses its name, and so does, each time, one whose name stands nowhere in its own papers. The first time the mail whose amount may be in its file is noted."""
    before = papers.state(db, 'lines-began')
    if before == VERSION:
        return
    papers.state(db, 'lines-began', VERSION)
    if before in ('2', '3', '4'):  # only the working out changed: nothing is asked again
        papers.sort_again(db)
        return
    names = {r['id']: {k: p[k] for k in ('supplier', 'plan', 'product') if (p := json.loads(r['said'])).get(k)} for r in db.execute('SELECT id,said FROM admin_papers')}
    seen = f" {' '.join(plain(n).casefold() for of in names.values() for n in of.values())} "
    for paper, of in names.items():
        put = {k: mended(unlisted(n) if k == 'supplier' else n, seen) for k, n in of.items()}
        if put != of:
            papers.note(db, [paper], put)
    papers.unname(db, names_.lost(db))
    lines = [json.loads(r[0]).get('of', ()) for r in db.execute("SELECT said FROM admin_contracts WHERE kind<>'document'")]
    papers.note(db, sorted({i for of in lines for i in of}), {'named': None})
    papers.sort_again(db)
    if before:
        return
    said = {r['id']: (r['event_id'], json.loads(r['said'])) for r in db.execute('SELECT id,event_id,said FROM admin_papers')}
    mixed = set()
    for of in lines:
        of = [i for i in of if i in said]
        names = {said[i][1]['supplier'] for i in of if said[i][1].get('supplier')}
        billed = {said[i][1]['billed'] for i in of if said[i][1].get('company')}
        if any(not alike.same_name(a, b) for one in (names, billed) for a in one for b in one):
            mixed.update(of)
    papers.unname(db, mixed)
    by_mail = {}
    for event, p in said.values():
        by_mail.setdefault(event, []).append(p)
    short, n = sorted((e for e, found in by_mail.items() if e > 0 and _short(found)), reverse=True), 0
    for r in db.execute('SELECT e.id,e.metadata FROM json_each(?) j JOIN events e ON e.id=j.value ORDER BY j.key', (json.dumps(short),)).fetchall():
        if n < MOST and papers.attachment_passages.listed(first_pass.meta(r)):
            papers.mark(db, WAITS, [r['id']])
            n += 1


def ready(db):
    """The messages whose file can be read now, or that are gone."""
    return [r[0] for r in db.execute(
        "SELECT CAST(substr(s.name,11) AS INTEGER) AS id FROM admin_state s WHERE s.name>='file-late:' AND s.name<'file-late;' AND ("
        "EXISTS(SELECT 1 FROM doc_passages d WHERE d.event_id=CAST(substr(s.name,11) AS INTEGER)) OR "
        "NOT EXISTS(SELECT 1 FROM events e WHERE e.id=CAST(substr(s.name,11) AS INTEGER) AND e.deleted=0)) ORDER BY id DESC LIMIT ?", (ROUND,))]


def put_back(db, events, stamp):
    """In a write transaction."""
    for event in events:
        papers.forget(db, f'{WAITS}:{event}')
        if db.execute('SELECT 1 FROM events WHERE id=? AND deleted=0', (event,)).fetchone():
            papers.state(db, f'{READ}:{event}', '1')
            papers.again(db, event, stamp)


def better(db, m, found):
    """In a write transaction, before a reading is kept: whether it takes the place of what is there. One read again for its file does when it
    brings the amount; one read without its file is noted, and new mail that said nothing without it too."""
    name = f"{READ}:{m['id']}"
    again = bool(papers.state(db, name))
    if again:
        papers.forget(db, name)
    elif not m['file'] and (_short(found) or not found and m['at'] >= (papers.state(db, 'began') or '9999')):
        r = db.execute('SELECT metadata FROM events WHERE id=?', (m['id'],)).fetchone()
        if r and papers.attachment_passages.listed(first_pass.meta(r)):
            papers.mark(db, WAITS, [m['id']])
    return not again or any(p.get('total') for p in found) or not db.execute('SELECT 1 FROM admin_papers WHERE event_id=?', (m['id'],)).fetchone()


def waiting(db):
    """The messages whose file is still to be read, for the page: nothing is said of an amount that may come. One that can't be read isn't waited for."""
    return {r[0] for r in db.execute(
        "SELECT CAST(substr(s.name,instr(s.name,':')+1) AS INTEGER) FROM admin_state s WHERE s.name>='file-again:' AND s.name<'file-again;' OR s.name>='file-late:' AND s.name<'file-late;' "
        "AND EXISTS(SELECT 1 FROM attachment_files f WHERE f.event_id=CAST(substr(s.name,11) AS INTEGER) AND f.held IS NULL)")}
