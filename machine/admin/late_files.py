"""An invoice or receipt whose amount stands only in its attached file (`file-late:<message>` in admin_state, ids only).

A mail waits papers.FILE_WAIT hours for its file's text, then it is read without it. The files of older mail are read a few at a
time (machine/search/attachment_passages.py), so theirs often comes later. Once it is there, the reader gets that mail once more, and
what it says counts only when it brings the amount. Mail read before this was here: the newest MOST, once; and once more each time the
reader of PDFs learns new kinds (pdfs)."""
import json
import re
import zlib

from machine.admin import alike, names as names_, papers
from machine.admin.checks import Text, mended, plain, unlisted
from machine.store import first_pass

VERSION = '6'
ASKED = 'asked'  # the value of a mark whose mail doesn't say which files it has
_CENTS = re.compile(r'\d[.,]\d{2}(?!\d)')
SEVERAL = '2'    # the reading of amounts that knows a message with several of them
SEVERAL_TOKENS, SEVERAL_WAIT = 60_000, 24  # what giving it the older mail once more may take of the approved total, and the hours before it starts
SAID = 300       # tokens of its answer about one mail, and of what stands around it in the prompt
WAITS, READ = 'file-late', 'file-again'
MOST = 300      # of the mail read before this was here
ROUND = 60      # put back in one go
TOKENS = 1600   # what the reader takes for one mail, about, for the count beforehand
KINDS = ('invoice', 'receipt')
WAS = 'was '    # the value of a mark whose file is read again, and after it which text there was: only another one goes to the reader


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
    if before in ('2', '3', '4', '5'):  # only the working out changed: nothing is asked again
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


def once(db, stamp):
    """Once, with the version that reads an amount without a currency or of nothing, and a file another mail holds: the invoices and receipts without an
    amount, the newest MOST. One kept before a mail's files were noted has its mailbox asked for them, in the gaps of the history
    (attachment_passages.step); one that does have a number like an amount goes back to the reader. In a write transaction."""
    if papers.state(db, 'amounts-began'):
        return several(db, stamp)
    papers.state(db, 'amounts-began', SEVERAL)
    by_mail = {}
    for r in db.execute('SELECT event_id,said FROM admin_papers WHERE event_id>0'):
        by_mail.setdefault(r['event_id'], []).append(json.loads(r['said']))
    short, back = sorted((e for e, found in by_mail.items() if _short(found) and not all(p.get('off') for p in found)), reverse=True)[:MOST], []
    for r in db.execute('SELECT id,account_id,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY id DESC', (json.dumps(short),)).fetchall():
        if 'attachments' not in first_pass.meta(r) and papers.attachment_passages.ask_for(db, r['id'], r['account_id']):
            papers.state(db, f"{WAITS}:{r['id']}", ASKED)
        elif _CENTS.search(str(r['body'] or '')) or _CENTS.search(papers._files(db, r['id'])):
            back.append(r['id'])
    put_back(db, back, stamp)


def several(db, stamp):
    """Once, on a Machine that had once() before a message with several amounts was read well: again() goes back to the reader, SEVERAL_WAIT hours after this is
    first here, so that `assistant raw admin_again_counts` can say beforehand what it takes. In a write transaction."""
    if papers.state(db, 'amounts-began') == SEVERAL:
        return
    if not (since := papers.state(db, 'amounts-again')):
        papers.state(db, 'amounts-again', stamp)
    elif stamp >= papers.later(since, SEVERAL_WAIT):
        found, tokens = again(db)
        papers.state(db, 'amounts-began', SEVERAL)
        papers.state(db, 'amounts-again', f'{len(found)} {tokens}')
        put_back(db, found, stamp)


def again(db):
    """(the invoices and receipts without an amount whose text, as the reader gets it, has one beside a currency: the newest first, as many as
    SEVERAL_TOKENS and a quarter of what is left of the approved total hold; the tokens they take at most)."""
    by_mail, out, texts = {}, [], 0
    for r in db.execute('SELECT event_id,said FROM admin_papers WHERE event_id>0'):
        by_mail.setdefault(r['event_id'], []).append(json.loads(r['said']))
    short = [e for e, found in by_mail.items() if _short(found) and not all(p.get('off') for p in found)]
    most = min(SEVERAL_TOKENS, (papers.TOKENS_ALL - int((papers.state(db, 'all') or '0 0').split()[1])) // 4)
    call = papers.tokens_of(papers.prompt([]))
    took = lambda n, words: -(-n // papers.MAILS) * call + words  # noqa: E731
    for r in db.execute('SELECT id,title,body FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id DESC LIMIT ?', (json.dumps(short), MOST)).fetchall():
        text = f"{papers.shown(r['body'])}\n{papers._files(db, r['id'])}"
        if not Text(text).has_money():
            continue
        words = papers.tokens_of(f"{r['title']}{text}") + SAID
        if took(len(out) + 1, texts + words) > most:
            break
        out.append(r['id'])
        texts += words
    return out, took(len(out), texts)


def again_counts(db):
    """What several() will put back or did, numbers only and nothing written: `assistant raw admin_again_counts`."""
    since, left = papers.state(db, 'amounts-again') or '', max(0, papers.TOKENS_ALL - int((papers.state(db, 'all') or '0 0').split()[1]))
    if papers.state(db, 'amounts-began') == SEVERAL:
        n, _, tokens = since.partition(' ')
        return {'done': True, 'emails': int(n or 0), 'tokens_at_most': int(tokens or 0), 'left_of_the_total': left}
    found, tokens = again(db)
    return {'done': False, 'emails': len(found), 'tokens_at_most': tokens, 'left_of_the_total': left, 'starts': papers.later(since, SEVERAL_WAIT) if since else None}


def pdfs(db):
    """Once for each reader of PDFs (attachment_passages.READER): the files of the newest MOST mails with a PDF whose purchase or bill has no amount are read
    again, in the gaps of the history like any other. In a write transaction."""
    done = f'pdfs-began:{papers.attachment_passages.READER}'
    if papers.state(db, done):
        return
    papers.state(db, done, '1')
    for event, account, _ in unsaid(db)[:MOST]:
        papers.attachment_passages.ask_again(db, event, account)
        papers.state(db, f'{WAITS}:{event}', f'{WAS}{_text_of(db, event)}')


def unsaid(db):
    """[(message, account, its files)], the newest first, of the mails with a PDF whose purchase or bill has no amount."""
    by_mail, known = {}, set()
    for r in db.execute('SELECT event_id,said FROM admin_papers WHERE event_id>0'):
        by_mail.setdefault(r['event_id'], []).append(json.loads(r['said']))
    for r in db.execute('SELECT u.event_id,b.said FROM admin_uses u JOIN admin_buys b ON b.id=u.row_id'):
        if json.loads(r['said']).get('total'):
            known.add(r['event_id'])  # another mail about it says it
    short = [e for e, found in by_mail.items() if e not in known and any(p['role'] in (*KINDS, 'order') and not p.get('off') for p in found) and not any(p.get('total') for p in found)]
    return [(r['id'], r['account_id'], files) for r in db.execute('SELECT id,account_id,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY id DESC', (json.dumps(short),)).fetchall()
            if (files := papers.attachment_passages._unread(r['metadata'])) and not papers.state(db, f"{READ}:{r['id']}")]


def _text_of(db, event):
    """A number for the text its files have now: 0 for none."""
    return zlib.crc32(papers._files(db, event).encode())


def ready(db):
    """The messages whose file can be read now, in the mail itself or in another that holds it (papers.HOLDERS), or that are gone or turned out to have none."""
    return [r[0] for r in db.execute(
        "SELECT CAST(substr(s.name,11) AS INTEGER) AS id FROM admin_state s WHERE s.name>='file-late:' AND s.name<'file-late;' AND ("
        "s.value NOT GLOB 'was *' AND EXISTS(SELECT 1 FROM doc_passages d WHERE d.event_id=CAST(substr(s.name,11) AS INTEGER)) OR "
        "s.value NOT GLOB 'was *' AND "
        "EXISTS(SELECT 1 FROM attachment_files f JOIN attachment_files h ON h.account_id=f.account_id AND h.digest=f.digest AND h.held=1 JOIN doc_passages d ON d.event_id=h.event_id "
        "WHERE f.event_id=CAST(substr(s.name,11) AS INTEGER) AND f.held=0) OR "
        "(s.value='asked' OR s.value GLOB 'was *') AND NOT EXISTS(SELECT 1 FROM attachment_files f WHERE f.event_id=CAST(substr(s.name,11) AS INTEGER) AND f.held IS NULL) OR "
        "NOT EXISTS(SELECT 1 FROM events e WHERE e.id=CAST(substr(s.name,11) AS INTEGER) AND e.deleted=0)) ORDER BY id DESC LIMIT ?", (ROUND,))]


def put_back(db, events, stamp):
    """In a write transaction."""
    for event in events:
        asked = papers.state(db, f'{WAITS}:{event}') or ''
        papers.forget(db, f'{WAITS}:{event}')
        if asked == ASKED and not papers._files(db, event) or asked == f'{WAS}{_text_of(db, event)}':
            continue  # it has none that can be read, or none read better: nothing new to ask the reader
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
