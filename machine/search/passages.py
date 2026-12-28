"""Passages: the owner's documents and notes split into short parts, each with where it is in its document, and found
by words (SQLite FTS5, BM25) without a model. One index for every kind machine/kinds.py calls notes (a Google Doc's or
a Word file's text, docs.page; a Notion page; an Obsidian note), so a search hands back the part that answers, not a
document's first lines. Embeddings are optional: when they are on, a caller may hand each document's closeness in
meaning (rank), and it only reorders what the words found.

- What is split: a document's whole text up to DOC_CHARS (a docs.page event carries it as `passages`, beyond the
  TEXT_KEEP its event body keeps, doc_pages.page), else the event's own title and body. Never a model call: split by
  its own structure (blocks): headings start a part and name its section, a PDF's pages and a sheet's rows are never
  mixed in one part, and a long paragraph is cut at a sentence. Each part is at most PASSAGE_CHARS.
- Where it is (ref): {'section': the headings above it}, {'page': n} for a PDF, {'range': 'A2:F40'} for a sheet's
  rows (with the tab when it has one, 'Tab!A2:F40'), shown by `where`.
- Stored (doc_passages): its event, its place (seq), its head (the document's title and section, also searched, at
  twice a word's weight), where it is (spot, as JSON) and its text, sealed like the events they come from
  (message_seal.DERIVED); and the words the index matches on (`hwords`, `words`): each word in a plain form (stem,
  so "invoices" finds "invoice"), keyed-hashed when message protection is on (message_seal.Sealer.words), never the
  words themselves then. The FTS index (passage_search) reads those columns; triggers keep it current from any path.
- Kept current: written in the same transaction as their event (machine/store/events.py commit_page, write), a new
  version's over the old ones. An event deleted at its source or removed takes its passages out (the triggers on
  events, whoever writes), so a document deleted, unshared, retired or purged leaves the index with it. What was
  never split (kept before this) is split a batch at a time (backfill, from the retention worker every ten minutes):
  incremental, a few hundred rows a step, memory flat.
- Found (search): BM25 over the area's own accounts (the caller's, never wider), then reranked in code: how much of
  the asked words the part holds and how close together (the one sentence or sheet row with most of them; a word few
  found parts hold counts more than a common one), the document's title, how recent it is, documents tied to the
  records the question is about (`linked`: the Graph's people and projects) and, when the caller has it, closeness in
  meaning (`near`). At most PER_DOC parts of one document, so one long file never fills the room. `excerpt` cuts a
  found part to the sentences around the asked words, for a prompt line."""
import functools
import json
import math
import re

from machine import message_seal
from machine import kinds
from machine.doc_blocks import csv_blocks, DOC_CHARS, HEADING, text_blocks  # noqa: F401 (handed out as passages.<name> too)

KINDS = kinds.of(flag='notes')  # the kinds split into passages: every notes kind (a new one joins by its flag)
PASSAGE_CHARS = 900   # one part: about 220 tokens, a paragraph or a few
MAX_PASSAGES = 200
HEAD_CHARS = 300
BATCH = 200           # events a backfill step splits
CHUNK = 20            # of them in one write transaction: the writer lock held a moment, never the whole step
FEW = 500             # an account's parts that are read one by one instead of through everyone's index
PER_DOC = 2           # parts of one document in one answer
POOL = 60             # BM25's best parts reranked
SEP = ' › '

SCHEMA = (
    'CREATE TABLE IF NOT EXISTS doc_passages(id INTEGER PRIMARY KEY,event_id INTEGER NOT NULL,seq INTEGER NOT NULL,'
    'head TEXT NOT NULL,spot TEXT NOT NULL,text TEXT NOT NULL,hwords TEXT NOT NULL,words TEXT NOT NULL,UNIQUE(event_id,seq))',
    # which events are split (also those with no text to split): what backfill skips
    'CREATE TABLE IF NOT EXISTS doc_passage_state(event_id INTEGER PRIMARY KEY)',
    "CREATE VIRTUAL TABLE IF NOT EXISTS passage_search USING fts5(hwords,words,content='doc_passages',content_rowid='id')",
    'CREATE TRIGGER IF NOT EXISTS passage_insert AFTER INSERT ON doc_passages BEGIN '
    'INSERT INTO passage_search(rowid,hwords,words) VALUES(new.id,new.hwords,new.words); END',
    'CREATE TRIGGER IF NOT EXISTS passage_delete AFTER DELETE ON doc_passages BEGIN '
    "INSERT INTO passage_search(passage_search,rowid,hwords,words) VALUES('delete',old.id,old.hwords,old.words); END",
    'CREATE TRIGGER IF NOT EXISTS passage_update AFTER UPDATE OF hwords,words ON doc_passages BEGIN '
    "INSERT INTO passage_search(passage_search,rowid,hwords,words) VALUES('delete',old.id,old.hwords,old.words); "
    'INSERT INTO passage_search(rowid,hwords,words) VALUES(new.id,new.hwords,new.words); END',
    # an event deleted at its source (a tombstone, by any path) or removed: its passages go. A new version's are
    # written over by commit_page (write); text sealed or opened again in place (message_seal) leaves them as they are
    'CREATE TRIGGER IF NOT EXISTS passages_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM doc_passages WHERE event_id=new.id; DELETE FROM doc_passage_state WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS passages_event_gone AFTER DELETE ON events BEGIN '
    'DELETE FROM doc_passages WHERE event_id=old.id; DELETE FROM doc_passage_state WHERE event_id=old.id; END',
    'CREATE INDEX IF NOT EXISTS doc_passages_event ON doc_passages(event_id)',
)
# one partial index per kind (as machine/store/core.py's events_kind_*): backfill finds a kind's events without a pass over all
KIND_INDEX = "CREATE INDEX IF NOT EXISTS events_kind_{name} ON events(id) WHERE kind='{kind}'"


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)
    for kind in KINDS:
        db.execute(KIND_INDEX.format(name=kind.replace('.', '_'), kind=kind))


# ------------------------------------------------------------------------------------------------- words

WORD = message_seal.WORD


def fold(text):
    """Words as SQLite's unicode61 splits them: accents off, case folded."""
    return WORD.findall(message_seal.folded(str(text or '')))


@functools.lru_cache(maxsize=20_000)  # a document's words repeat a lot
def stem(word):
    """A word's plain form, cheaply and the same on both sides (machine/app/ask_memory.py's rule): plurals, -ing and -ed
    off, a doubled last letter and a final e dropped. Numbers and short words stay as they are."""
    w = word
    if len(w) <= 3 or not w.isalpha():
        return w
    if len(w) > 4 and w.endswith('ies'):
        w = w[:-3] + 'y'
    elif len(w) > 4 and w.endswith(('ches', 'shes', 'xes', 'zes')):
        w = w[:-2]
    elif w.endswith('s') and not w.endswith(('ss', 'us', 'is')):
        w = w[:-1]
    if len(w) > 5 and w.endswith('ing'):
        w = w[:-3]
    elif len(w) > 4 and w.endswith('ed') and not w.endswith('eed'):
        w = w[:-2]
    if w != word and len(w) > 3 and w[-1] == w[-2] and w[-1] not in 'lsz':
        w = w[:-1]
    if len(w) > 3 and w.endswith('e') and not w.endswith('ee'):
        w = w[:-1]
    return w


def stems(text):
    return [stem(w) for w in fold(text)]


def index_words(text, sealer=None):
    """What the index matches on for a text: its words' plain forms, keyed-hashed when the database is sealed."""
    plain = ' '.join(stems(text))
    return sealer.words(plain) if sealer else plain


def query_terms(query, sealer=None):
    """The asked words (a question's own words left out, embeddings.search_words) as index terms, in order, once each."""
    from machine.search import embeddings  # noqa: PLC0415 - kept lazy, as embeddings loads late
    seen, out = set(), []
    for w in embeddings.search_words(str(query or '')):
        for s in stems(w):
            if s not in seen and len(s) > 1:
                seen.add(s)
                out.append(s)
    return out, [(sealer.words(s) if sealer else s) for s in out]


# ------------------------------------------------------------------------------------------------- splitting

SENTENCE = re.compile(r'(?<=[.!?…])\s+')
CLAUSE = re.compile(r'(?<=[.!?;])\s+|\n')  # a sentence, or a sheet's row (a part keeps its rows on lines of their own)


def heading(style):
    """A heading's level from a paragraph's style (Google's h1, heading_4, title; Word's Heading2, Title), 0 for text."""
    style = str(style or '').casefold().replace(' ', '').replace('_', '')
    if style == 'title':
        return 1
    found = re.fullmatch(r'(?:h|heading)([1-9])', style)
    return int(found[1]) + 1 if found else 0


def column(n):
    out = ''
    while n:
        n, r = divmod(n - 1, 26)
        out = chr(65 + r) + out
    return out


def pieces(text, size=PASSAGE_CHARS):
    """A paragraph longer than a part, cut at its sentences (a sentence longer than a part at a word)."""
    if len(text) <= size:
        return [text]
    out, cur = [], ''
    for sentence in SENTENCE.split(text):
        while len(sentence) > size:
            cut = sentence.rfind(' ', 0, size)
            cut = cut if cut > size // 2 else size
            if cur:
                out.append(cur)
                cur = ''
            out.append(sentence[:cut].strip())
            sentence = sentence[cut:].strip()
        if cur and len(cur) + 1 + len(sentence) > size:
            out.append(cur)
            cur = sentence
        else:
            cur = (cur + ' ' + sentence).strip()
    if cur:
        out.append(cur)
    return [p for p in out if p]


def split(blocks, limit=DOC_CHARS):
    """[{'ref', 'head', 'text'}] of a document's blocks: a part never crosses a heading, a page or a sheet's tab, and
    holds at most PASSAGE_CHARS. Up to `limit` characters of text and MAX_PASSAGES parts."""
    out, stack, cur, used, file = [], [], None, 0, None

    def flush():
        nonlocal cur
        if cur and cur['lines']:
            ref = dict(cur['ref'])
            if cur.get('rows'):
                first, last = cur['rows']
                spot = f"{column(1)}{first}:{column(cur['cols'])}{last}"
                ref['range'] = f"{cur['tab']}!{spot}" if cur.get('tab') else spot
            out.append({'ref': ref, 'head': cur['head'], 'text': ('\n' if cur.get('rows') else ' ').join(cur['lines'])})
        cur = None

    for block in blocks:
        text = ' '.join(str(block.get('text') or '').split())
        if not text or used >= limit or len(out) >= MAX_PASSAGES:
            continue
        if block.get('file') != file:  # one email's next file (machine/search/attachment_passages.py): its own headings from the start
            flush()
            stack, file = [], block.get('file')
        level = int(block.get('heading') or 0)
        if level:
            flush()
            stack = [s for s in stack if s[0] < level] + [(level, text[:120])]
            continue
        section = SEP.join(s[1] for s in stack)
        place = {key: block[key] for key in ('page', 'slide') if block.get(key)}
        if file:
            place['file'] = str(file)[:HEAD_CHARS]
        if section:
            place['section'] = section[:HEAD_CHARS]
        head = section or ''
        if 'row' in block:
            head = SEP.join(x for x in (section, block.get('header') or '') if x)[:HEAD_CHARS]
        if file:
            head = SEP.join(x for x in (str(file), head) if x)[:HEAD_CHARS]
        key = (json.dumps(place, sort_keys=True), block.get('tab'), 'row' in block)
        text = text[:max(0, limit - used)]
        for piece in pieces(text):
            if cur and (cur['key'] != key or cur['size'] + len(piece) + 1 > PASSAGE_CHARS):
                flush()
            if cur is None:
                cur = {'key': key, 'ref': place, 'head': head, 'lines': [], 'size': 0, 'tab': block.get('tab'), 'cols': 1}
            cur['lines'].append(piece)
            cur['size'] += len(piece) + 1
            if 'row' in block:
                first = cur.get('rows', (block['row'], block['row']))[0]
                cur['rows'] = (first, block['row'])
                cur['cols'] = max(cur['cols'], int(block.get('cols') or 1))
            used += len(piece)
    flush()
    return out[:MAX_PASSAGES]


def where(ref):
    """Where a part is, in a few words for a prompt: "p. 4", "Pricing › Discounts", "Q3!A2:F40"; an email's file first
    ("Offer.pdf · p. 2", "Deck.pptx · slide 3")."""
    ref = ref if isinstance(ref, dict) else {}
    parts = []
    if ref.get('file'):
        parts.append(str(ref['file']))
    if ref.get('page'):
        parts.append(f"p. {ref['page']}")
    if ref.get('slide'):
        parts.append(f"slide {ref['slide']}")
    if ref.get('range'):
        parts.append(str(ref['range']))
    if ref.get('section'):
        parts.append(str(ref['section']))
    return ' · '.join(parts)


# ------------------------------------------------------------------------------------------------- writing

def blocks_of(kind, title, body, given=None):
    """The blocks to split for an event: what its source handed (`passages`), else its own text."""
    if given:
        return given
    return text_blocks(body)


def parts(title, blocks, sealer=None):
    """[(seq, head, spot, text, hwords, words)] of a document's blocks, as a passage table stores them: sealed and
    with hashed index words when `sealer` is given. Also machine/search/result_search.py's."""
    seal = sealer.seal if sealer else (lambda v: v)
    title = ' '.join(str(title or '').split())[:HEAD_CHARS]
    rows = []
    for seq, p in enumerate(split(blocks or [])):
        head = SEP.join(x for x in (title, p['head']) if x)[:HEAD_CHARS * 2]
        rows.append((seq, seal(head), seal(json.dumps(p['ref'], sort_keys=True, ensure_ascii=False)), seal(p['text']),
                     index_words(head, sealer), index_words(p['text'], sealer)))
    return rows


def ahead(db, account, events, sealer=None):
    """The passages of a page's documents, made before the page's first write takes the lock, by source id: splitting,
    hashing and sealing two hundred notes took seconds that every other writer waited out. A document whose title and text
    are as stored is left out (read again, not changed). `ready` hands them out."""
    notes = {e['source_id']: e for e in events if e['kind'] in KINDS and not e['deleted']}
    same = {r['source_id'] for r in db.execute('SELECT source_id,title,body FROM events WHERE account_id=? AND source_id IN (SELECT value FROM json_each(?))',
                                               (account, json.dumps(list(notes))))
            if (r['title'], r['body']) == (notes[r['source_id']]['title'], notes[r['source_id']]['body'])}
    return {key: ((e['title'], e['body'], e.get('passages'), sealer), parts(e['title'], blocks_of(e['kind'], e['title'], e['body'], e.get('passages')), sealer))
            for key, e in notes.items() if key not in same}


def ready(made, event, given, sealer=None):
    """What `ahead` made of this event, when it is still of the title, the text and the protection it is written with, else None."""
    of, rows = made.pop(event['source_id'], (None, None))
    return rows if of == (event['title'], event['body'], given, sealer) else None


def write(db, event_id, title, blocks, sealer=None, made=None):
    """An event's passages, in its own write transaction: the old ones go first. Sealed when `sealer` is given.
    made: its rows from `ready`."""
    rows = [(event_id, *row) for row in (parts(title, blocks, sealer) if made is None else made)]  # made before the first write takes the lock
    db.execute('DELETE FROM doc_passages WHERE event_id=?', (event_id,))
    db.executemany('INSERT INTO doc_passages(event_id,seq,head,spot,text,hwords,words) VALUES(?,?,?,?,?,?,?)', rows)
    db.execute('INSERT OR IGNORE INTO doc_passage_state(event_id) VALUES(?)', (event_id,))
    return len(rows)


# how this index's passages are read, their words rewritten and its search rebuilt (written out, never put together)
REWORD = ('SELECT id,head,text FROM doc_passages', 'UPDATE doc_passages SET hwords=?,words=? WHERE id=?',
          "INSERT INTO passage_search(passage_search) VALUES('rebuild')")


def reword(db, sealer=None, statements=REWORD):
    """The index's words made anew from the passages' text (message protection turned on or off): hashed with the key,
    or plain. statements: another index of the same shape, its owner's own REWORD (machine/search/result_search.py's)."""
    read, write, rebuild = statements
    last = 0
    while rows := db.execute(f'{read} WHERE id>? ORDER BY id LIMIT 500', (last,)).fetchall():  # a part at a time: all of it is every document's text
        for row in rows:  # opened by the connection's rows (attach)
            head, text = row[1], row[2]
            if type(head) is bytes or type(text) is bytes:
                raise message_seal.SealError(message_seal.STAYED_SEALED)
            db.execute(write, (index_words(head, sealer), index_words(text, sealer), row[0]))
        last = rows[-1][0]
    db.execute(rebuild)


def backfill(store, batch=BATCH):
    """One step: up to `batch` events of the indexed kinds that were never split, split from their own title and body.
    Returns how many were split (0: all are). Each CHUNK commits on its own, so the app's own writes go between."""
    sealer = store.sealer if store.protected else None
    done = 0
    for kind in KINDS:
        while done < batch:
            want = min(CHUNK, batch - done)
            with store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                # the kind spelled out (one of KINDS, never input): only then may SQLite read its partial index
                rows = db.execute(f"SELECT e.id,e.kind,e.title,e.body FROM events e INDEXED BY events_kind_{kind.replace('.', '_')} "
                                  'LEFT JOIN doc_passage_state s ON s.event_id=e.id '
                                  f"WHERE e.kind='{kind}' AND e.deleted=0 AND s.event_id IS NULL LIMIT ?",
                                  (want,)).fetchall()
                for r in rows:
                    write(db, r['id'], r['title'], blocks_of(r['kind'], r['title'], r['body']), sealer)
            done += len(rows)
            if len(rows) < want:
                break  # this kind is all split
    return done


# ------------------------------------------------------------------------------------------------- finding

def rarest(db, words, most):
    """The rarest of these index words, as many as `most` parts have together; all of them when no more parts than that do,
    and the one rarest when it alone has more."""
    found = {w: db.execute('SELECT count(*) FROM (SELECT 1 FROM passage_search WHERE passage_search MATCH ? LIMIT ?)', (w, most + 1)).fetchone()[0] for w in words}
    out = []
    for w in sorted((w for w in words if found[w]), key=found.get):
        most -= found[w]
        if most < 0:
            return out or [w]
        out.append(w)
    return words


def within(db, own, terms, most):
    """[[id]]: which of `own` (the ids of the wanted accounts' parts) to rank, at most `most` at a time: those with the rarest
    of the words, counted among `own` alone (as rarest), then, for when those are too few, with any of them, the newest of
    the rest filling it up. What other accounts hold never takes a place. Few of them (FEW): all are read, not the index."""
    if len(own) <= FEW:
        return [own]
    mine, held = set(own), {}
    for w in terms:
        held[w] = {r[0] for r in db.execute('SELECT rowid FROM passage_search WHERE passage_search MATCH ?', (w,)) if r[0] in mine}
    first, room = set(), most
    for w in sorted((w for w in terms if held[w]), key=lambda w: len(held[w])):
        room -= len(held[w])
        if room < 0 and first:
            break
        first |= held[w]
    first = set(sorted(first, reverse=True)[:most])
    rest = set().union(*held.values()) - first
    return [sorted(first)] + ([sorted(first) + sorted(rest, reverse=True)[:most - len(first)]] if rest and len(first) < most else [])


# Which parts a search may find: ?2 the accounts, ?3 the kinds, ?4 the documents, ?5 to ?6 the days; one not asked for is
# NULL. ?1 is the words asked for (_HITS), or the parts to look through (_AMONG).
_WHERE = ('WHERE e.deleted=0 AND e.account_id IN (SELECT value FROM json_each(?2)) AND e.kind IN (SELECT value FROM json_each(?3)) '
          'AND (?4 IS NULL OR p.event_id IN (SELECT value FROM json_each(?4))) AND (?5 IS NULL OR (e.occurred_at>=?5 AND e.occurred_at<?6))')
# LIMIT -1 keeps SQLite from flattening the index scan into the joins. CROSS JOIN keeps the
# ranked cursor outermost, so the joins run only as far as the caller reads.
_HITS = ('SELECT p.id,p.event_id,hits.rank FROM (SELECT rowid,rank FROM passage_search WHERE passage_search MATCH ?1 '
         "AND rank MATCH 'bm25(2.0,1.0)' ORDER BY rank LIMIT -1) AS hits CROSS JOIN doc_passages p ON p.id=hits.rowid "
         f'CROSS JOIN events e ON e.id=p.event_id {_WHERE}')
_AMONG = f'SELECT p.id,p.event_id,p.hwords,p.words FROM json_each(?1) o CROSS JOIN doc_passages p ON p.id=o.value CROSS JOIN events e ON e.id=p.event_id {_WHERE}'


def among(db, ids, terms, args):
    """[(id, event id, rank)] of these parts that hold one of the words, best first, by BM25 as the index has it (the head
    twice, below zero), counted among these parts alone. Reads their index words, hashed when sealed, never the index."""
    words, held, sizes = [t.strip('"') for t in terms], [], 0
    rows = db.execute(_AMONG, (json.dumps(ids), *args)).fetchall()
    for i, event_id, head, text in rows:
        head, text = head.split(), text.split()
        sizes += len(head) + len(text)
        if times := {w: n for w in words if (n := 2 * head.count(w) + text.count(w))}:
            held.append((i, event_id, times, len(head) + len(text)))
    usual = sizes / len(rows) if rows else 1
    weight = {w: max(1e-6, math.log((len(rows) - n + .5) / (n + .5))) for w in words for n in [sum(w in t for _, _, t, _ in held)]}
    score = lambda times, size: sum(weight[w] * n * 2.2 / (n + 1.2 * (.25 + .75 * size / usual)) for w, n in times.items())  # noqa: E731
    return sorted(((i, event_id, -score(times, size)) for i, event_id, times, size in held), key=lambda r: (r[2], r[0]))


def search(db, accounts, query, limit=6, *, only_kinds=None, event_ids=None, linked=(), near=None, per_doc=PER_DOC,
           visible=None, now=None, days=None, carrier=None, part_visible=None, most=None, own=None):
    """[{event_id, id, seq, head, ref, text, score}] best first: the parts of the accounts' documents (KINDS, or
    `only_kinds`) that answer the query, by words (BM25), reranked (the module's note). event_ids: only these documents.
    linked: event ids tied to the records asked about (the Graph). near: {event id: closeness in meaning} when
    embeddings are on. visible(row of the event): the caller's own gate (area, held), before any cut. most: for a question
    nobody typed, which holds common words too: when more parts than this have one of its words, only the rarest words
    choose, as many as have `most` parts together (rarest). All of them still weigh in the order. own (with most): the ids of
    all these accounts' parts, which are then ranked among themselves (within, among), whatever other accounts hold."""
    if not accounts:
        raise ValueError('Explicit account_ids are required')
    if carrier is None and (seen := getattr(db, 'seen', None)):  # a connected AI's Ask (machine/app/ask_seen.py): before the pool is cut
        from machine.search import embeddings  # noqa: PLC0415
        carrier = lambda i: embeddings.visible_ids(db, [i], seen)  # noqa: E731
    sealer = getattr(db, 'sealer', None) if getattr(db, 'protected', False) else None
    asked, terms = query_terms(query, sealer)
    if not terms:
        return []
    want = list(only_kinds or KINDS)
    terms = ['"' + t.replace('"', '""') + '"' for t in terms]
    chosen = rarest(db, terms, most) if most and own is None else terms
    columns = ('p.id,p.event_id,p.seq,p.head,p.spot,p.text,e.account_id,e.kind,e.title,e.occurred_at,e.metadata,e.side')
    joins = (" FROM doc_passages p JOIN events e ON e.id=p.event_id")
    ids = None if event_ids is None else [int(i) for i in event_ids]
    if ids == []:
        return []
    args = (json.dumps(list(accounts)), json.dumps(want), None if ids is None else json.dumps(ids), *(days or (None, None)))
    carriers = {}
    tries = within(db, own, terms, most) if own is not None else (chosen, terms)[:1 if chosen == terms else 2]
    for some in tries:  # the rarest first; all of them when those name too few here
        rows = []
        hits = among(db, some, terms, args) if own is not None else db.execute(_HITS, (' OR '.join(some), *args))
        for i, event_id, rank in hits:
            if carrier is not None:
                if event_id not in carriers:
                    carriers[event_id] = carrier(event_id)
                if not carriers[event_id]:
                    continue
            row = dict(db.execute('SELECT ' + columns + joins + ' WHERE p.id=?', (i,)).fetchone(), rank=rank)
            if part_visible is not None and not part_visible(row, carriers.get(event_id)):
                continue
            rows.append(row)
            if len(rows) == POOL:
                break
        if visible is not None:
            rows = [r for r in rows if visible(r)]
        if len({r['event_id'] for r in rows}) >= limit:
            break
    out = []
    for score, r in ranked(rows, asked, 'event_id', {int(i) for i in linked or ()}, near, per_doc, limit):
        out.append({'event_id': r['event_id'], 'id': r['id'], 'seq': r['seq'], 'head': r['head'], 'ref': spot(r['spot']), 'text': r['text'],
                    'score': score, 'kind': r['kind'], 'title': r['title'], 'occurred_at': r['occurred_at'],
                    'account_id': r['account_id']})
    return out


def spot(value):
    try:
        found = json.loads(value or '{}')
    except (TypeError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def ranked(rows, asked, key, linked=(), near=None, per_doc=PER_DOC, limit=6):
    """[(score, row)] best first of BM25's rows (each with rank, head, text, title, occurred_at, seq and the document's
    `key`), reranked in code (the module's note), at most `per_doc` parts of one document. Also machine/search/result_search.py's."""
    if not rows:
        return []
    best = max(-r['rank'] for r in rows) or 1.0
    linked, near = {i for i in linked or ()}, dict(near or {})
    asked_set = set(asked)
    newest = max((str(r['occurred_at'] or '') for r in rows), default='')
    seen = []
    for r in rows:
        head_words = set(stems(r['head']))
        seen.append((r, head_words, [set(stems(b)) for b in CLAUSE.split(r['text'] or '') if b]))
    # a word few of the found parts hold says more than one most hold (a name over a common word)
    weight = {w: math.log(1 + len(seen) / (1 + sum(w in h.union(*ss) for _, h, ss in seen))) for w in asked_set}
    total = sum(weight.values()) or 1.0
    share = lambda words: sum(weight[w] for w in asked_set & words) / total  # noqa: E731
    scored = []
    for r, head_words, sentences in seen:
        covered = share(head_words.union(*sentences))
        # the asked words close together: the one sentence (or sheet row) with most of them, beside its section's name
        close = max((share(head_words | s) for s in sentences), default=0.0)
        titled = share(set(stems(r['title'])))
        score = 0.4 * (-r['rank'] / best) + 0.2 * covered + 0.35 * close + 0.1 * titled
        score += 0.03 if str(r['occurred_at'] or '')[:7] == newest[:7] else 0.0  # what is current breaks a near tie
        if r[key] in linked:
            score += 0.15
        if near.get(r[key]) is not None:
            score += 0.3 * max(0.0, float(near[r[key]]))
        scored.append((score, r))
    scored.sort(key=lambda x: (-x[0], x[1][key], x[1]['seq']))
    out, per = [], {}
    for score, r in scored:
        if per.get(r[key], 0) >= per_doc:
            continue
        per[r[key]] = per.get(r[key], 0) + 1
        out.append((round(score, 4), r))
        if len(out) >= limit:
            break
    return out


def documents(found):
    """The documents of found parts, best first, once each: [(event id, best score)]."""
    seen = {}
    for p in found:
        seen.setdefault(p['event_id'], p['score'])
    return list(seen.items())


def excerpt(text, query, size):
    """Up to `size` characters of a part around what the query asks: the sentence (or sheet row) with most of its
    words, then the ones beside it while they fit, so a prompt line carries the answer and not the part's start."""
    bits = [' '.join(b.split()) for b in CLAUSE.split(str(text or '')) if b.strip()]
    text = ' '.join(bits)
    if len(text) <= size:
        return text
    asked = set(stems(query))
    hits = [len(asked & set(stems(b))) for b in bits]
    first = last = max(range(len(bits)), key=lambda i: (hits[i], -i)) if bits else 0
    used = len(bits[first]) if bits else 0
    while True:  # grow toward the side with more asked words, else forward
        options = [i for i in (last + 1, first - 1) if 0 <= i < len(bits) and used + len(bits[i]) + 1 <= size]
        if not options:
            break
        pick = max(options, key=lambda i: (hits[i], i > last))
        used += len(bits[pick]) + 1
        first, last = min(first, pick), max(last, pick)
    out = ' '.join(bits[first:last + 1])[:size]
    return ('…' if first else '') + out + ('…' if last < len(bits) - 1 else '')


def fit(found, room, line_of):
    """The found parts' lines that fit in `room` characters, whole lines only."""
    lines, used = [], 0
    for p in found:
        line = line_of(p)
        if used + len(line) + 1 > room:
            break
        lines.append(line)
        used += len(line) + 1
    return lines


def texts(db, event_ids):
    """{event id: [each part's headings and text, in order]} for these events (opened when sealed): what a check over a whole
    document reads, past what its event keeps."""
    ids = [int(i) for i in event_ids]
    out = {}
    for n in range(0, len(ids), 500):
        part = ids[n:n + 500]
        for r in db.execute(f"SELECT event_id,head,text FROM doc_passages WHERE event_id IN ({','.join('?' * len(part))}) ORDER BY event_id,seq", part):
            out.setdefault(r['event_id'], []).append(f"{r['head']}\n{r['text']}")  # its headings too
    return out


def count(db):
    return db.execute('SELECT count(*) FROM doc_passages').fetchone()[0]
