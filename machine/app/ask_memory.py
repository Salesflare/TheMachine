"""What Ask reads besides messages (machine/search/ask.py): the promises the Machine tracks, what it learned, its summary of a
person, organization or project, and meeting notes. Each is a block of the `ask` purpose (machine/app/recall.py), so
it is fitted to the prompt's budget and logged like the rest (machine/learning/memory_use.py).

Only what matches the question goes in, and nothing when nothing matches: the prompt is then the one it was.
- What it is about (subjects): the person the first turn read, and each organization or project the question names.
- promises: open ones and those closed in the last CLOSED_DAYS days whose message is one the search found, or is on
  one of those records. A question about some days gets the ones said or due in those days.
- facts: the ones tied to those records, then the closest in meaning to the question (the stored fact vectors
  against the question's own, as a preparation ranks them: local embeddings, no model turn). Without embeddings (or
  when the embedding server fails) the owner's own facts that share the question's words instead (matching), so a
  fact about no one, like one about the owner themselves, is still found.
- records: the person's summary lines of the area in view, a project's stage and next step, an organization's role.
- meetings: the meeting notes the search found for the question (Ask kept only messages of what it found), or the
  ones the Graph has that person on. For a question about what was said or recorded, all of its time (heard, ask_heard.py).
- documents: the parts of the area's notes and documents that answer it (machine/search/passages.py).
- results: the parts of earlier Do it results (machine/search/result_search.py) of to-dos in the area in view, those on its records
  first, each said to be what an AI concluded, not a source or the owner's word.
- todos: the open to-dos that share the question's words, or were made from the best messages found (ask_todos.py).

Privacy is Ask's own: only the connections of the area in view (All, Work or Personal), with Work never a thread
judged to be about the owner's own life, a summary's lines only of that area, a connected AI's fact only of that
area, and no fact about people all on the other side. Nothing from the Fleet or a teammate. Each line has its own tag ([P1] a promise, [F1] something learned, [S1] a
summary, [M1] meeting notes, [D1] a document's part, [R1] an earlier result, [T1] a to-do), so the answer cites it as what it is and never as a message."""
import datetime as dt
import functools
import json
import logging
import re
import sqlite3

from machine.search import attachment_passages
from machine.graph import doc_links, name_starts
from machine.search import embeddings
from machine.people import fact_links
from machine.graph import core as graph
from machine.learning import memory_use, private_matters
from machine.search import passages
from machine.people import person_summary
from machine import feature_flags, kinds
from machine.knowledge import trip_notes
from machine.app import admin as app_admin, ask_heard, ask_open, ask_owner, ask_todos, retained_facts
from machine.store.facts import COMMON, ai_fact_by, area_facts, fact_line, fact_weight, fact_words, key_words, note_facts, with_about, word_match
from machine.store import events, row_sides
from machine.store.promise_aside import NOT_ASIDE
from machine.store.promises import promise_card, promise_state, who_named
from machine.text import shown_body
from timeutil import local_tz, now

LOG = logging.getLogger('personal-assistant')

MEMORY_CHARS = 1600   # all blocks but the to-dos together at most: about 400 tokens, inside the prompt's own limit
PROMISES = 4
PROMISE_HITS = 3          # a promise the question's records don't have: only on one of the search's best messages
FACTS = 3
PAST_FACTS = 2        # for a question about days that are over: facts no longer current, before the current ones
PAST = 'No longer current'
PAST_HEAD = (f'An F line marked {PAST} is how it was before the change it names. Its two days are when The Machine learned it and when it '
             'noted the change: it held at least in between. For a time in between, answer with it; close to one of those days, say the exact day '
             'of the change is not known. Never give them as the day something changed.')
MEETINGS = 2
CLOSED_DAYS = 30      # a promise closed longer ago is no longer brought up
PROMISE_CHARS = 220
FACT_CHARS = 260
SUMMARY_CHARS = 500
MEETING_CHARS = 450   # of one meeting's notes: the part that matched
DAYS, DAYS_CHARS = 10, 1100  # bookings and calendar of the days asked about, beside the room of the others
CALENDAR_DAYS = 15    # and no calendar for a longer time than this
DAYS_HEAD = 'E: their bookings and calendar of the days asked about.'
DOCUMENTS = 3         # parts of the owner's notes and documents (machine/search/passages.py), two a document at most
DOCUMENT_CHARS = 300  # of one part: the sentences around the asked words
RESULTS = 2           # parts of earlier Do it results (machine/search/result_search.py)
RESULT_CHARS = 300
FACT_FLOOR = 0.6           # cosine of a fact to the question: under it the fact is not about the question (unrelated ones reach 0.5)
LEARNED = 3           # facts and rules Talk's recall gets for its words (learned)
OWN_LEARNED = 8       # and of the owner's own for what is about themselves
LEARNED_TIMEOUT = 2   # seconds for the words' vector in Talk's recall; slower, and words only (a voice waits on it)
FACT_TIMEOUT = 4      # seconds for the question's vector; slower, and no fact is ranked
# seconds for the chat's lookup words' vector (assistant_memory): a tool call inside a model turn, not a voice waiting, so
# a busy embedding server still answers; past it, words only, and most questions in other words then find nothing
CHAT_TIMEOUT = 10
NAMED = 2             # organizations and projects named in one question
NAME_LETTERS = 4      # a name's first word counts alone from this many letters, when no other record has it
MEETING_KINDS = tuple(sorted(embeddings.PASSAGE_KINDS - set(graph.MESSAGE_KINDS)))
INTRO = ("Also from The Machine's own memory, matching the question. P: a promise it tracks (marked done means ticked off, never that a message was sent), F: something it learned, "
         "S: its summary of a person, organization or project, M: meeting notes, D: a doc. They count like the "
         "messages. After a "
         "fact from one put its own tag, like [P1], never a message's number.")
RESULTS_HEAD = "R: what an AI concluded in earlier work, not a source or the owner's word: say so if you use it."


class Block(str):
    """A block's text for the prompt, with what each of its lines is (entries: {'tag', 'type', 'id', 'title', 'at'})."""
    entries = ()


def _block(lines, entries):
    out = Block('\n'.join(lines))
    out.entries = list(entries)
    return out


def _data(text):
    return ' '.join(str(text or '').replace('<<<', '').replace('>>>', '').split())


def _fold(text):
    return name_starts.words(text)


def _marks(values):
    return ','.join('?' * len(values))


def _on(db, nodes):
    """The records whose signals count for these: each one itself, and for an organization its people."""
    nodes = list(nodes)
    orgs = [n for n in nodes if str(n).startswith('org:')]
    if orgs:
        nodes += [r[0] for r in db.execute("SELECT a FROM graph_links WHERE kind='member' AND b IN (SELECT value FROM json_each(?))", (json.dumps(orgs),))]
    return fact_links.every_id(db, nodes)  # what was told about someone before a merge is under the id they had then


def _in_area(db, node, accounts):
    """Whether the area's connections have a signal on this record: one known only from the other area stays out."""
    nodes = _on(db, [node])
    return bool(db.execute('SELECT 1 FROM graph_events g JOIN events e ON e.id=g.event_id WHERE g.node_id IN (SELECT value FROM json_each(?)) AND g.probable=0 '
                           'AND e.deleted=0 AND e.account_id IN (SELECT value FROM json_each(?)) LIMIT 1', (json.dumps(nodes), json.dumps(list(accounts)))).fetchone())


def named(db, question, accounts):
    """The organizations and projects the question names, strongest first: every word of the name is in it, or the
    name's first word is and no other person, organization or project has that word. Names only, never a guess from
    what the words mean."""
    asked = set(_fold(question))
    if not asked or not accounts:
        return []
    rows = name_starts.beginning(db, asked)  # a name that is all there, or begins there, begins with a word of the question
    found, firsts = [], {}
    for r in rows:
        words = _fold(r['name'])
        if not words or len(''.join(words)) < 3:
            continue
        if set(words) <= asked:
            found.append(r)
        elif len(words) > 1 and len(words[0]) >= NAME_LETTERS and words[0] in asked:
            firsts.setdefault(words[0], []).append(r)
    for word, group in firsts.items():
        if len(group) > 1 or any(set(_fold(r['name'])) <= asked for r in found if word in _fold(r['name'])):
            continue
        shared = db.execute("SELECT count(*) FROM graph_nodes WHERE id!=? AND lower(name) LIKE ?", (group[0]['id'], f'%{word}%')).fetchone()[0]
        if not shared:
            found.append(group[0])
    return [{'id': r['id'], 'kind': r['kind'], 'name': r['name']} for r in found if _in_area(db, r['id'], accounts)][:NAMED]


def context(app, question, area, scope=None, hits=(), starts=None, days=None, best=(), vector=None, own=None):
    """What the pickers go on, read once per question: the area's connections, the records it is about, the search's
    own hits (event ids, best first, messages or not) and the days asked about. past: it asks about days that are
    over (or, set later, nothing kept answered it: earlier). unknown: the name of someone it asks about who isn't in the
    Graph. vector: the question's own, asked for already (ask_people.QuestionVector). own: it is about the owner themselves
    (ask_owner.py): its subject with other words for it, '' for who they are as a whole; None when it isn't."""
    accounts = app.search_ask_accounts(area)
    subjects = []
    try:
        with app.store.connect() as db:
            node = (scope or {}).get('node')
            if node and accounts:
                subjects.append({'id': node, 'kind': 'person', 'name': scope.get('name') or '', 'scoped': True})
            subjects += app.search_ask_named(db, question, accounts)
    except sqlite3.Error as error:  # no Graph yet: the question is then about no record
        LOG.info('ask memory subjects error=%s', type(error).__name__)
    days = days if days and any(days) else None
    return {'question': question, 'area': area, 'accounts': accounts, 'subjects': subjects, 'unknown': (scope or {}).get('unknown') or '', 'hits': [int(i) for i in hits or ()], 'best': [int(i) for i in best or ()][:PROMISE_HITS],
            'vector': vector, 'starts': dict(starts or {}), 'days': days, 'past': bool(days and days[1] and days[1] <= now()),
            'keep': lambda rows: app.search_ask_keep(rows, area), 'blocks': list(app.ask_blocks),
            'own': own if 'owner' in app.ask_blocks else None, 'chars': app.ask_chars or (MEMORY_CHARS if own is None else ask_owner.CHARS), 'more': {} if app.ask_chars else MORE}


def _within(value, days):
    if not days:
        return True
    try:
        at = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except ValueError:
        return False
    at = at if at.tzinfo else at.replace(tzinfo=dt.timezone.utc)
    start, until = (dt.datetime.fromisoformat(d) if d else None for d in days)
    return (not start or at >= start) and (not until or at < until)


def _lines(found, room, line_of):
    """(lines, entries) of the found ones that fit in room characters, whole lines only, tagged in order. Only a line
    that goes in is noted for the log."""
    lines, entries, used = [], [], 0
    for item in found:
        note, tag, line, entry = line_of(len(entries) + 1, item)
        if used + len(line) + 1 > room:
            break
        note()
        lines.append(line)
        entries.append({'tag': tag, **entry})
        used += len(line) + 1
    return lines, entries


def stands(state, due, settled=''):
    """How a promise stands, in words a model can't take for open: "kept, due Friday" read as one still to keep, so a closed one has no due date. settled: when it was
    marked so, which is not the day it was done, nor a sign that a message went out: with "nothing left to do" a reply that was only drafted was told as sent (2026-12-29)."""
    closed, on = {'kept': ('done', 'no longer open'), 'dropped': ('dropped', 'no longer owed'), 'answered': ('answered', 'no longer open')}, f' on {settled[:10]}' if settled else ''
    return f"{'marked ' if on else ''}{closed[state][0]}{on}, {closed[state][1]}" if state in closed else ('open, a to-do now' if state == 'card' else 'open') + (f', due {due}' if due else ', no date')


def promises(app, about, room):
    """Open and lately closed promises on the question's records or on a message the search found for it."""
    accounts, nodes, hits = about['accounts'], [s['id'] for s in about['subjects']], set(about['best'])
    side = about.get('open')
    if not accounts or not (nodes or hits or side):
        return _block([], [])
    since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=CLOSED_DAYS)).isoformat()
    area, configured = about['area'], app.config.get('accounts', [])
    with app.store.connect() as db:  # an area: the review's word on a promise, else its mailbox's (row_sides.promise_side)
        rows = [dict(r) for r in db.execute(
            'SELECT p.id,p.direction,p.who,p.what,p.due,p.status,p.event_id,p.updated_at,p.together,p.suggestion_id,p.account_id,p.area,'
            'e.occurred_at made_at,e.kind,e.metadata,s.status card_status FROM promises p JOIN events e ON e.id=p.event_id '
            "LEFT JOIN suggestions s ON s.id=p.suggestion_id WHERE e.deleted=0 AND (p.status IN ('open','carded') OR p.updated_at>=? AND " + NOT_ASIDE + ') '
            'ORDER BY e.occurred_at DESC,p.id DESC', (since,))
            if (row_sides.promise_side(r, configured) == area if area else r['account_id'] in accounts)]
        on = set()
        if nodes and rows:
            nodes = _on(db, nodes)
            on = {r[0] for r in db.execute('SELECT DISTINCT event_id FROM graph_events WHERE probable=0 AND node_id IN (SELECT value FROM json_each(?)) '
                                           'AND event_id IN (SELECT value FROM json_each(?))', (json.dumps(nodes), json.dumps([r['event_id'] for r in rows])))}
        rows = [r for r in rows if (r['direction'] == side and r['status'] in ('open', 'carded') if side else r['event_id'] in on or r['event_id'] in hits)]
        for r in rows:
            r['who'] = who_named(db, r['who'])
            if r['status'] == 'carded':  # the to-do it is now (the one it was merged into), as the promises page reads it
                card = promise_card(db, r['suggestion_id'])
                r['card_status'] = card['status'] if card else None
    kept = {r['id'] for r in about['keep']([{'id': r['event_id'], 'kind': r['kind'], 'metadata': r['metadata']} for r in rows])}
    found = []
    for r in rows:
        r['state'] = promise_state(r)
        day = (r['due'] + 'T12:00:00+00:00') if r['due'] else ''
        if r['event_id'] in kept and (_within(r['made_at'], about['days']) or (day and _within(day, about['days']))):
            found.append(r)
    if side:  # of what is open, the rest is no answer
        found = [r for r in found if r['state'] in ('open', 'card')]
    found.sort(key=lambda r: (r['event_id'] not in on, r['state'] not in ('open', 'card')))  # on the record first, open first, newest first
    def line_of(n, p):
        tag = f'P{n}'
        who = f"the owner together with {_data(p['who'])}" if p.get('together') else \
            f"the owner to {_data(p['who'])}" if p['direction'] == 'mine' else f"{_data(p['who'])} to the owner"
        line = (f"[{tag}] Promise by {who}, {stands(p['state'], p['due'])}, "
                f"said {str(p['made_at'])[:10]}: <<<{_data(p['what'])[:PROMISE_CHARS]}>>>")
        note = lambda: memory_use.note('promise', p['id'], line, 'about' if p['event_id'] in on else 'search', about=nodes if p['event_id'] in on else (),
                        source='signal', at=p['made_at'])
        return note, tag, line, {'type': 'promise', 'id': p['id'], 'title': _data(p['what'])[:160], 'from': p['who'], 'at': str(p['made_at'] or '')[:32],
                           'state': p['state']}
    return _block(*_lines(found[:ask_open.PROMISES if side else PROMISES], room, line_of))


def _closest(app, about, facts, other=''):
    """{fact id: cosine} of the facts close in meaning to the question (or to other words for it), from their stored vectors and the question's
    own (one local embedding request, with the facts that have no vector yet); None when embeddings don't run here
    or the embedding server is down or slow, so the facts are matched by words instead."""
    settings = embeddings.settings(app.config)
    if not settings:
        return None
    if not facts:
        return {}
    if about.get('vector') and about['vector'].failed:  # not asked for a second time: by words
        return None
    try:
        wait = min(FACT_TIMEOUT, about['vector'].left()) if about.get('vector') and not other else FACT_TIMEOUT  # that long after it was asked, never as long again
        return {f['id']: score for score, f in app.store.facts_ranked(embeddings.QUERY_PREFIX + (other or about['question']), facts, settings, wait, keep=True)}
    except Exception as error:  # the embedding server is down or slow: the words instead, the rest of the answer as it was
        LOG.info('ask memory facts error=%s', error if isinstance(error, embeddings.EmbeddingError) else type(error).__name__)
        return None


def owner(app, about, room):
    """Who the owner is, for a question about themselves."""
    if about.get('own') is None or not about['accounts'] or not (says := _data(ask_owner.who(app, about['area']))[:room - 20]):
        return _block([], [])
    line = f'[S0] <<<{says}>>>'
    memory_use.note('summary', graph.ME, line, 'about', source='graph')
    return _block([line], [{'tag': 'S0', 'type': 'person', 'id': graph.ME, 'title': _data(app.config.get('owner_name'))[:160], 'from': '', 'at': ''}])


def _own(app, about, known):
    """The owner's own facts for a question about themselves, best first, and how well each fits it: no floor, as what is typical of
    them may share nothing with how they ask."""
    with app.store.connect() as db:
        with_about(db, known)
    facts = [f for f in known if not f['about'] and not f.get('who')]
    fits = _closest(app, about, facts)
    if fits is None:
        asked = _stems(fact_words(f"{about['question']} {about['own']}"))
        fits = {f['id']: min(1, len(asked & _stems(fact_words(f['text']))) / 2) for f in facts}
    elif about['own']:
        for i, score in (_closest(app, about, facts, about['own']) or {}).items():
            fits[i] = max(score, fits.get(i, 0))
    return ask_owner.best(facts, fits, now()), fits


def facts(app, about, room):
    """What was learned about the question's records, then what is closest in meaning to the question, or without
    embeddings the owner's own facts that share its words (matching). For days that are over (about['past']), first
    what held earlier and no longer does (_past), and the current ones marked current: what was learned is never
    taken as true back then because of the day it was learned."""
    area, nodes, at = about['area'], [s['id'] for s in about['subjects']], now()
    known = [f for f in app.store.facts() if f['kind'] == 'fact' and (area is None or f.get('side') in (None, area)) and fact_weight(f, at) > 0]
    with app.store.connect() as db:  # only what the question itself asks about, on the owner's own surface (search_ask)
        private = private_matters.asked(db, about.get('private') or (), about['question'], area) if about.get('private') else []
    if not private and (not about['accounts'] or not (known or about.get('past'))):
        return _block([], [])
    if area:  # a fact of the other area stays out, as from a preparation (facts.in_area)
        with app.store.connect() as db:
            with_about(db, known)
            known = area_facts(db, known, area, app.config.get('accounts', []))
    tied = {}
    if nodes:
        with app.store.connect() as db:
            nodes = _on(db, nodes)  # an organization's facts are also the ones on its people
            for r in db.execute('SELECT fact_id,node_id FROM fact_about WHERE removed_at IS NULL AND node_id IN (SELECT value FROM json_each(?))', (json.dumps(nodes),)):
                tied.setdefault(r['fact_id'], []).append(r['node_id'])
    rest = [f for f in known if f['id'] not in tied]
    own, fits = _own(app, about, rest) if about.get('own') is not None else ([], {})
    closest = fits if own else _closest(app, about, rest)
    how = 'closeness' if closest is not None else 'match'
    if closest is None:  # no meaning here: by words, and only what the owner said, never a connected AI's
        scores = {f['id']: s for s, f in matching([f for f in rest if not ai_fact_by(f)], about['question'])}
    else:
        scores = {i: s for i, s in closest.items() if s >= FACT_FLOOR}
    asked = {s['id'] for s in about['subjects']}
    found = sorted((f for f in known if f['id'] in tied), key=lambda f: (bool(asked & set(tied[f['id']])), f['created_at']), reverse=True) \
        + (own or sorted((f for f in known if f['id'] in scores), key=lambda f: -scores[f['id']]))
    found = private + found[:FACTS + len(own)]
    past = _past(app, about, nodes) if about.get('past') else []
    with app.store.connect() as db:
        learned_from = ask_owner.came_from(db, [*past, *found])

    short = {f['id'] for f in own} if not past else ()

    def line_of(n, f):
        tag = f'F{n}'
        if 'state' in f:  # no longer in the current list: history, with the days The Machine knows, never when it held
            says = _data(f.get('next_says') or f['now_says'])[:120].rstrip('.')  # what took its place then: a chain of changes reads in order
            then = f"replaced {f['day']} by <<<{says}>>>" if f['replaced'] else f"ended {f['day']}" + (f", now <<<{says}>>>" if says else '')
            line = f"[{tag}] {PAST}{', about ' + _data(f['who']) if f.get('who') else ''}: <<<{_data(f['text'])[:FACT_CHARS]}>>> Learned {str(f.get('confirmed_at') or f['created_at'])[:10]}, {then}."
            note = lambda: memory_use.note('fact', f['id'], line, f['how'], about=f.get('about', ()), source='note' if f.get('suggestion_id') else 'review',
                                           at=f.get('created_at'), score=f['score'] if f['how'] == 'closeness' else None, used=False)
        else:
            if f['kind'] == private_matters.KIND:
                line = f"[{tag}] The owner said in {f['said'][:7]}: <<<{_data(f['text'])[:FACT_CHARS]}>>>"
                return lambda: memory_use.note(f['kind'], f['id'], line, 'asked', source='review', at=f['said']), tag, line, {
                    'type': 'fact', 'id': f['id'], 'title': _data(f['text'])[:160], 'from': '', 'at': f['said'], **({'learned': _data(learned_from[f['id']])} if f['id'] in learned_from else {})}
            line = f"[{tag}] {'Current, learned' if past else 'Learned'} {str(f.get('confirmed_at') or f['created_at'])[:10]}: <<<{_data(fact_line(f)[2:])[:FACT_CHARS]}>>>"
            if f['id'] in short:
                line = f"[{tag}] <<<{_data(f['text'])[:FACT_CHARS]}{' (until ' + f['valid_until'] + ')' if f.get('valid_until') else ''}>>>"
            note = lambda: memory_use.note('fact', f['id'], line, 'about' if f['id'] in tied else how, about=tied.get(f['id'], ()),
                                           source='ai' if ai_fact_by(f) else 'note' if f.get('suggestion_id') else 'review', at=f.get('created_at'),
                                           score=scores.get(f['id']), used=True)
        return note, tag, line, {'type': 'fact', 'id': f['id'], 'title': _data(f['text'])[:160], 'from': '', 'at': str(f.get('created_at') or '')[:32],
                                 **({'learned': _data(learned_from[f['id']])} if f['id'] in learned_from else {})}
    lines, entries = _lines(past + found, room - (len(PAST_HEAD) + 1 if past else 0), line_of)
    if any(e['id'] in {f['id'] for f in past} for e in entries):
        lines.insert(0, PAST_HEAD)
    return _block(lines, entries)


def earlier(app, about):
    """The question's context for a second look when nothing kept answered it ("what did we pay before the renewal?"
    names no days): with what held earlier too (past); None when nothing no longer current matches it, or it already had that."""
    if about.get('past') or not about['accounts']:
        return None
    try:
        return {**about, 'past': True} if _past(app, about, [s['id'] for s in about['subjects']]) else None
    except (sqlite3.Error, ValueError, KeyError, TypeError, json.JSONDecodeError) as error:  # never costs the answer
        LOG.warning('ask memory earlier error=%s', type(error).__name__)
        return None


def _past(app, about, nodes):
    """For a question about days that are over: what was learned and is no longer in the current list (ended or
    replaced, retained_facts.py), on the question's records, by its words, or close in meaning to the messages the
    search found (their stored vectors: no embedding request). Only of the area in view, never one the owner removed or
    a connected AI's; at most PAST_FACTS, best first, and for days asked about those The Machine knew then first (_gap):
    of a price that changed three times, the one of March for a question about March."""
    with app.store.connect() as db:
        nodes = _on(db, nodes) if nodes else []
        found, names, asked, close = retained_facts.find(db, nodes, about['question'], about['best'], embeddings.settings(app.config))
        if not found:
            return []
        with_about(db, found)
        found = area_facts(db, found, about['area'] or None, app.config.get('accounts', []))
        picked = retained_facts.matches(db, found, nodes, names, asked, close)
    if about['days']:  # of several that match, those The Machine knew in the days asked about, then the nearest to them
        picked.sort(key=lambda m: _gap(m[2], about['days']))
    picked = picked[:PAST_FACTS]
    for how, score, f in picked:
        f.update(how=how, score=score, replaced=str(f['merged_into']).startswith('fact:'))
    return [f for _, _, f in picked]


def _gap(f, days):
    """Days between the time asked about and the time The Machine had this fact (from when it learned it to the day it
    left the list: replaced, or ended): 0 when they overlap. Only the days The Machine has, never a guess at when the
    fact really held."""
    day = lambda value: dt.date.fromisoformat(str(value)[:10])
    try:
        known, left = day(f['created_at']), day(f['day'])
        start, until = (day(d) if d else None for d in days)
    except (TypeError, ValueError, KeyError):
        return float('inf')
    return max(0, (start - left).days if start else 0, (known - until).days if until else 0)


def _record(db, subject, about):
    """(name, line) for one record; ('', '') when the Machine keeps nothing specific on it in this area."""
    row = db.execute('SELECT * FROM graph_nodes WHERE id=?', (subject['id'],)).fetchone()
    if not row:
        return '', ''
    view = graph.node_view(row)
    name = _data(view['name'] or subject.get('name'))
    if row['kind'] == 'person':
        sides = {about['area']} if about['area'] else {'work', 'personal'}
        try:
            lines = person_summary.prep_lines(db, row['id'], sides)
        except (sqlite3.Error, ValueError, KeyError, TypeError):
            lines = []
        text = ''
        for line in lines:
            if len(text) + len(line) + 1 > SUMMARY_CHARS:
                break
            text += (' ' if text else '') + _data(line)
        org = db.execute('SELECT name FROM graph_nodes WHERE id=?', (view['org'],)).fetchone() if view.get('org') else None
        who = ', '.join(b for b in (_data(view.get('role')), org and 'at ' + _data(org['name'])) if b)
        return (name, f"Summary of {name}{' (' + who + ')' if who else ''}: <<<{text}>>>") if text else ('', '')
    if row['kind'] == 'project':
        try:
            p = graph.project_row(db, row['id'])
        except (sqlite3.OperationalError, ValueError):
            p = None
        if not p:
            return '', ''
        from machine.projects.next import displayed
        step, source = displayed(db, p)
        if not (p['stage'] or step):
            return '', ''
        seen = lambda event: bool(event) and bool(db.execute(  # its reason and next step come from a message: only one of this area
            'SELECT 1 FROM events WHERE id=? AND deleted=0 AND account_id IN (SELECT value FROM json_each(?))', (event, json.dumps(list(about['accounts'])))).fetchone())
        bits = ([f"stage {_data(p['stage'])}" + (f" ({_data(p['stage_reason'])})" if p['stage_reason'] and seen(p['stage_event_id']) else '')] if p['stage'] else []) \
            + ([f"next step: {_data(step)}"] if step and seen(source) else []) \
            + [f"{view['state']}, last signal {str(view['last_at'] or '')[:10] or 'never'}"]
        return name, f"Project {name}: <<<{'; '.join(bits)[:SUMMARY_CHARS]}>>>"
    bits = [b for b in (_data(view.get('role')), _data(view.get('about'))) if b]
    return (name, f"Organization {name}: <<<{'; '.join(bits)[:SUMMARY_CHARS]}>>>") if view.get('role') else ('', '')


def records(app, about, room):
    """The summary of the person the question is about, and the project or organization it names."""
    found = []
    if about['subjects']:
        with app.store.connect() as db:
            for subject in about['subjects']:
                try:
                    name, text = _record(db, subject, about)
                except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
                    LOG.info('ask memory record error=%s', type(error).__name__)
                    name, text = '', ''
                if text:
                    found.append((subject, name, text))

    def line_of(n, item):
        subject, name, text = item
        tag = f'S{n}'
        line = f'[{tag}] {"As of today: " if about.get("past") else ""}{text}'  # a summary is of now, also when the days asked about are over
        note = lambda: memory_use.note('record', subject['id'], line, 'about' if subject.get('scoped') else 'match', about=(subject['id'],), source='signal')
        return note, tag, line, {'type': subject['kind'], 'id': subject['id'], 'title': name[:160], 'from': '', 'at': ''}
    return _block(*_lines(found, room, line_of))


def heard(app, about, room):
    """What was said aloud, recorded or met about in the time asked about, or of the question's subject without one (ask_heard.py)."""
    when, words, tz = about['heard']['when'], about['heard']['words'], local_tz()
    accounts = [a for a in app.config.get('accounts', []) if a.get('id') in about['accounts']]
    found, calls, left = ask_heard.conversations(app.store, accounts, about['keep'], when, words, about['hits'], dt.datetime.fromisoformat(now()))
    part = getattr(app, 'sees_part', False)
    if part:  # who was there is for that connection's own tools to say
        found = [{**c, 'people': []} for c in found]
    about['heard']['found'] = len(found)
    name = next((s['name'] for s in about['subjects'] if s.get('scoped')), '')
    head = lambda more: ask_heard.head(found, when, tz, more, calls, name, words, part)
    room = min(room, ask_heard.CHARS) - len(head(True)) - 20
    lines, left_out = ask_heard.shown(found, calls, room, tz, words, about['starts'])

    def line_of(n, item):
        r, text = item
        tag, title, kind, at = f'M{n}', _data(r['title'])[:160], r['kind'], str(r.get('at') or r.get('occurred_at') or '')[:32]
        line = f'[{tag}] {text}'
        note = lambda: memory_use.note('signal', r['id'], line, 'about', source='signal', at=at)
        return note, tag, line, {'type': 'meeting', 'id': r['id'], 'title': title, 'from': '', 'at': at, 'kind': kind}
    lines, entries = _lines(lines, room, line_of)
    return _block([head(left or left_out), *lines], entries)


def meetings(app, about, room):
    """The meeting notes the search found for the question, else the newest ones the Graph has its person on."""
    if about.get('heard') and about['accounts']:
        return heard(app, about, room)
    accounts, hits = about['accounts'], about['hits']
    if not accounts:
        return _block([], [])
    how, ids = 'search', hits
    scoped = [s['id'] for s in about['subjects'] if s.get('scoped')]
    if scoped:  # a question about one person: their meetings, in the days asked about
        how = 'about'
        sql = (f'SELECT e.id FROM graph_events g JOIN events e ON e.id=g.event_id WHERE g.node_id=? AND g.direct=1 AND g.probable=0 AND e.deleted=0 '
               f'AND e.account_id IN ({_marks(accounts)}) AND e.kind IN ({_marks(MEETING_KINDS)})')
        args = [scoped[0], *accounts, *MEETING_KINDS]
        for bound, mark in zip(about['days'] or (), ('>=', '<')):
            if bound:
                sql += f' AND e.occurred_at{mark}?'
                args.append(bound)
        with app.store.connect() as db:
            ids = embeddings.seen_first(db, lambda most: [r[0] for r in db.execute(sql + ' ORDER BY e.occurred_at DESC LIMIT ?', (*args, most))], MEETINGS * 2)
    if not ids:
        return _block([], [])
    rows = app.store.events(accounts, event_ids=ids, kinds=list(MEETING_KINDS))
    place = {e: n for n, e in enumerate(ids)}
    rows = sorted((r for r in about['keep'](rows) if _within(r['occurred_at'], about['days'])), key=lambda r: place.get(r['id'], len(place)))

    def line_of(n, r):
        tag = f'M{n}'
        body = ' '.join(shown_body(r['body'] or '')[0].split())
        text = embeddings.passage_text(body, about['starts'].get(r['id'], 0), MEETING_CHARS) if how == 'search' else body[:MEETING_CHARS]
        title = ' '.join(str(r['title'] or '').split())[:160]
        line = f"[{tag}] Meeting notes, {str(r['occurred_at'])[:10]}: {_data(title)}\n<<<{_data(text)}>>>"
        note = lambda: memory_use.note('signal', r['id'], line, how, source='signal', at=r['occurred_at'])
        return note, tag, line, {'type': 'meeting', 'id': r['id'], 'title': title, 'from': '', 'at': str(r['occurred_at'] or '')[:32], 'kind': r['kind']}
    return _block(*_lines(rows[:MEETINGS], room, line_of))


def days(app, about, room):
    """Where the owner was and what was on in the days asked about: their bookings (machine/knowledge/trip_notes.py), and for a week or two also
    the calendar. With a person, only what names them. Only with all_data."""
    start, until = about['days'] or ('', '')
    if not (start and until and about['accounts'] and feature_flags.on(app.config, feature_flags.ALL_DATA)):
        return _block([], [])
    tz = local_tz()
    first, end = (dt.datetime.fromisoformat(d).astimezone(tz) for d in (start, until))
    last = end - dt.timedelta(seconds=1)
    with app.store.connect() as db:
        booked = [b for b in trip_notes.bookings_now(db)[0] if b['account_id'] in about['accounts'] and not b.get('others')
                  and b['start'][:10] <= last.date().isoformat() and (b.get('end') or b['start'])[:10] >= first.date().isoformat()]
        ids = events.on_days(db, about['accounts'], first.date().isoformat(), last.date().isoformat()) if (end - first).days <= CALENDAR_DAYS else []
        sources = {r['id']: r['title'] for r in app.store.events(about['accounts'], event_ids=[b['event_id'] for b in booked])} if booked else {}
    found = [(b['start'], 'message', b['event_id'], sources[b['event_id']], trip_notes.lines({**b, 'code': '', 'seat': '', 'ticket': ''}, 'en')[0][2], b.get('end')) for b in booked if b['event_id'] in sources]
    for r in about['keep'](app.store.events(about['accounts'], event_ids=ids, kinds=['calendar.event'])) if ids else ():
        m = r['metadata'] if isinstance(r['metadata'], dict) else {}
        if m.get('status') != 'cancelled' and (m.get('end_at') or _within(r['occurred_at'], about['days'])):  # one without an end is of its own day
            who = ', '.join(str(a.get('displayName') or a.get('email') or '') for a in (m.get('attendees') or ())[:6] if isinstance(a, dict) and not a.get('self'))
            at = str(r['occurred_at'])
            at = dt.datetime.fromisoformat(at.replace('Z', '+00:00')).astimezone(tz).isoformat() if 'T' in at and not m.get('all_day') else at
            found.append((at, 'meeting', r['id'], r['title'], f"{r['title']}{f', with {who}' if who else ''}{', at ' + str(m['location']) if m.get('location') else ''}", ''))
    named = [s['name'].casefold().split()[0] for s in about['subjects'] if s.get('scoped') and s.get('name')]
    found = sorted((f for f in found if not named or any(n in f'{f[3]} {f[4]}'.casefold() for n in named)), key=lambda f: str(f[0]))

    def line_of(n, f):
        at, kind, event, title, text, ends = f
        line = f"[E{n}] {str(at)[:16].replace('T', ' ')}{f' to {str(ends)[:10]}' if ends else ''}: <<<{_data(' '.join(app.search_ask_clean(text).split()))[:200]}>>>"
        note = lambda: memory_use.note('signal', event, line, 'match', source='signal', at=str(at))
        return note, f'E{n}', line, {'type': kind, 'id': event, 'title': ' '.join(str(title or '').split())[:160], 'from': '', 'at': str(at)[:32]}
    lines, entries = _lines(found[:DAYS], min(room, DAYS_CHARS) - len(DAYS_HEAD) - 1, line_of)
    return _block([DAYS_HEAD, *lines] if lines else [], entries)


def documents(app, about, room):
    """The parts of the area's notes and documents (machine/search/passages.py: every notes kind) and of its email files
    (machine/search/attachment_passages.py, under Ask's own gate for the email) that answer the question, two a document or email at
    most, with where each is: by words, the documents on the records it names first (doc_links), no model call."""
    accounts, question = about['accounts'], about['question']
    if not accounts or not question:
        return _block([], [])
    want = [*passages.KINDS, *attachment_passages.KINDS]
    with app.store.connect() as db:
        linked = {i for s in about['subjects'] for i in doc_links._ids(db, s['id'])}
        found = passages.search(db, sorted(accounts), question, DOCUMENTS * 3, linked=linked, only_kinds=want)
    if not found:
        return _block([], [])
    rows = {r['id']: r for r in about['keep'](app.store.events(accounts, event_ids=[p['event_id'] for p in found], kinds=want))}
    found = [p for p in found if p['event_id'] in rows and _within(rows[p['event_id']]['occurred_at'], about['days'])]
    mail = [p for p in found if rows[p['event_id']]['kind'] in attachment_passages.KINDS]
    if mail:  # an email's file: under the email's own rules (an exclusion, a private thread, the other side's thread), its text too
        with app.store.connect() as db:
            kept = {id(p) for p in attachment_passages.allowed(db, app.config, rows, mail, about.get('area'))}
        found = [p for p in found if rows[p['event_id']]['kind'] not in attachment_passages.KINDS or id(p) in kept]

    def line_of(n, p):
        r, tag = rows[p['event_id']], f'D{n}'
        where = passages.where(p['ref'])
        title = ' '.join(str(r['title'] or '').split())[:160]
        name = attachment_passages.LABEL if r['kind'] in attachment_passages.KINDS else kinds.KINDS[r['kind']]['name']
        # its title and place are its author's words as much as its text: all inside the marks that say "data"
        line = (f"[{tag}] {name}, {str(r['occurred_at'])[:10]}\n<<<{_data(title)}" + (f' · {_data(where)}' if where else '')
                + f": {_data(passages.excerpt(app.search_ask_clean(p['text']), question, DOCUMENT_CHARS))}>>>")
        note = lambda: memory_use.note('signal', r['id'], line, 'about' if r['id'] in linked else 'match', source='signal', at=r['occurred_at'])
        return note, tag, line, {'type': 'document', 'id': r['id'], 'title': title, 'from': where, 'at': str(r['occurred_at'] or '')[:32], 'kind': r['kind']}
    return _block(*_lines(found[:DOCUMENTS], room, line_of))


def results(app, about, room):
    """Earlier results of The Machine's own work (machine/search/result_search.py) that answer the question, of to-dos in its area,
    those on the records it names first: each said to be an AI's conclusion, not a source or the owner's word."""
    from machine.search import result_search
    if not about['accounts'] or not about['question']:
        return _block([], [])
    area, configured, question = about['area'], app.config.get('accounts', []), about['question']
    with app.store.connect() as db:
        found = result_search.search(db, question, RESULTS * 2, records=_on(db, [s['id'] for s in about['subjects']]),
                                     visible=lambda r: not area or result_search.side_of(r, configured) == area)
        events = sorted({e for p in found for e in p['todo']['evidence']})
        rows = db.execute('SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                          (json.dumps(events),)).fetchall() if events else []
    held = {r['id'] for r in rows} - {r['id'] for r in about['keep']([dict(r) for r in rows])}
    # a result rests on its to-do's messages: one Ask keeps out of this area keeps the result out too
    found = [p for p in found if _within(p['at'], about['days']) and not held & set(p['todo']['evidence'])]

    def line_of(n, p):
        tag, todo = f'R{n}', p['todo']
        where = passages.where(p['ref'])
        names = ', '.join(todo['records'])
        line = (f"[{tag}] Earlier AI result, {str(p['at'])[:10]}, from the to-do <<<{_data(todo['title'])[:160]}>>>"
                + (f' on <<<{_data(names)}>>>' if names else '')
                + f"\n<<<{_data(p['head'])}" + (f' · {_data(where)}' if where else '')
                + f": {_data(passages.excerpt(p['text'], question, RESULT_CHARS))}>>>")
        note = lambda: memory_use.note('result', p['file_id'], line, 'about' if p['linked'] else 'match', source='ai', at=p['at'])
        return note, tag, line, {'type': 'result', 'id': todo['id'], 'title': _data(p['head'])[:160], 'from': _data(todo['title'])[:160],
                                 'at': str(p['at'] or '')[:32]}
    lines, entries = _lines(found[:RESULTS], room - len(RESULTS_HEAD) - 1, line_of)
    return _block([RESULTS_HEAD, *lines] if lines else [], entries)  # what R is, said only when one is there


def admin(app, about, room):
    """What the owner bought or pays for, when the question is about that (machine/app/admin.py, flag `admin`)."""
    return _block(*app_admin.block(app, about, room))


def todos(app, about, room):
    """The open to-dos the question is about (machine/app/ask_todos.py), or those that are open on the side it asks (ask_open.py)."""
    if not about['accounts']:
        return _block([], [])
    found, more = ask_open.todos(app, about) if about.get('open') else (ask_todos.matching(app, about, _distinct), 0)

    def line_of(n, t):
        tag, text = f'T{n}', _data(shown_body(t['body'])[0])[:ask_todos.TEXT_CHARS]
        line = f"[{tag}] To-do, {t['standing']}" + (f", due {t['due']}" if t['due'] else '') + f", made {str(t['created_at'])[:10]}: <<<{_data(t['title'])}. {text}>>>"
        note = lambda: memory_use.note('history', t['id'], line, 'match', source='signal', at=t['created_at'])
        return note, tag, line, {'type': 'todo', 'id': t['id'], 'title': _data(t['title'])[:160], 'from': '', 'at': str(t['created_at'] or '')[:32]}
    lines, entries = _lines(found, min(room, ask_open.ROOM['todos'] if about.get('open') else ask_todos.CHARS) - len(ask_todos.HEAD) - 1, line_of)
    more += len(found) - len(lines)
    return _block([ask_todos.HEAD, *lines, *([f'And {more} more such to-dos on their list.'] if more and about.get('open') else [])] if lines else [], entries)


BLOCKS = {  # in the prompt's order
    'owner': owner, 'admin': admin, 'promises': promises, 'facts': facts, 'records': records, 'meetings': meetings, 'documents': documents, 'results': results, 'todos': todos, 'days': days}
MORE = {'todos': ask_todos.CHARS, 'days': DAYS_CHARS}  # beside the room of the others, so none of them gives way


def add(memory, app):
    """Puts the six blocks on an `ask` recall (machine/app/recall.py)."""
    for name, block in app.ask_blocks.items():
        memory.add(name, functools.partial(block, app))


def read(memory, about, budget):
    """The six blocks for the prompt, each fitted (Recalled.fit) to what is left of about['chars'] inside the prompt's
    budget: (text, entries by tag). ('', {}) when nothing matched: the prompt is then the one without them."""
    parts, entries, used, most = [], {}, len(INTRO) + 1 + (len(ask_owner.HEAD) + 1 if about.get('own') is not None else 0), about['chars']
    for name in about['blocks']:
        try:
            own = (about.get('more') or {}).get(name, 0)
            room = most + own
            text = memory.fit(name, used, budget - room, about, room - used)
        except (sqlite3.Error, ValueError, KeyError, TypeError, json.JSONDecodeError) as error:  # one block never costs the answer
            LOG.warning('ask memory block=%s error=%s', name, type(error).__name__)
            memory.drop(name)
            continue
        if text:
            parts.append(text)
            used += len(text) + 1
            most += min(own, len(text) + 1)  # the others keep the room they had
            entries.update({e['tag']: e for e in text.entries})
    return ('\n'.join([INTRO, *([ask_owner.HEAD] if about.get('own') is not None else []), *parts]), entries) if parts else ('', {})


def _stem(word):
    """A word's plain form, cheaply and the same for both sides of a match: plurals, -ing and -ed off, a doubled last
    letter and a final e dropped ("seats", "seat" > seat; "booking", "booked", "books" > book; "quoting", "quotes" >
    quot). No word list and no model: a word that changes its stem ("flying", "flights") matches by meaning only."""
    w = word
    if len(w) > 4 and w.endswith('ies'):
        w = w[:-3] + 'y'
    elif len(w) > 4 and w.endswith(('ches', 'shes', 'xes', 'zes')):
        w = w[:-2]
    elif len(w) > 3 and w.endswith('s') and not w.endswith(('ss', 'us', 'is')):
        w = w[:-1]
    if len(w) > 5 and w.endswith('ing'):  # after the plural: "meetings" > meet
        w = w[:-3]
    elif len(w) > 4 and w.endswith('ed') and not w.endswith('eed'):
        w = w[:-2]
    if w != word and len(w) > 3 and w[-1] == w[-2] and w[-1] not in 'lsz':  # planned > plan, running > run
        w = w[:-1]
    if len(w) > 3 and w.endswith('e') and not w.endswith('ee'):
        w = w[:-1]
    return w


def _stems(words):
    """fact_words in their plain form (_stem), so "seat" finds "seats" and "booking" finds "booked"."""
    return {_stem(w) for w in words}


def _shared(asked, text):
    """How many of the words' content words (asked, _stems) a text has: 0 under half of them."""
    shared = len(asked & _stems(fact_words(text)))
    return shared if shared and 2 * shared >= len(asked) else 0


# Words of how a question is asked, not what it is about: they never make a fact match (matching).
QUESTION_WORDS = {'who', 'whom', 'whose', 'what', 'when', 'where', 'why', 'how', 'which', 'do', 'does', 'did', 'done', 'doing',
          'i', 'me', 'my', 'mine', 'myself', 'we', 'us', 'our', 'you', 'your', 'yours', 'was', 'were', 'am', 'been',
          'can', 'shall', 'may', 'might', 'must', 'has', 'had', 'get', 'got', 'any', 'tell', 'know', 'remember', 'again',
          'usually', 'ever', 'there', 'here', 'from', 'up', 'out', 'so', 'if', 'all', 'now', 'go', 'goes', 'going', 'went',
          'come', 'comes', 'take', 'takes', 'put', 'say', 'said', 'see', 'thing', 'things'}


def _distinct(text):
    """The words of a text that say what it is about, short ones too ("gym", "car", "tax"), in their plain form:
    content words without filler, question words or common ones, never a word list's length cut."""
    return _stems(w for w in fact_words(text) if not w.isdigit()) - _stems(QUESTION_WORDS | COMMON)


def matching(facts, words):
    """[(score 0-1, fact)] of the facts that share the words, best first, without embeddings or a model call: at
    least half of what the question is about (_distinct: "when do I go to the gym" is about the gym), or enough
    of the fact's own distinctive words (facts.word_match, as a preparation picks facts without embeddings: for a
    longer question). A question of only question words ("what do I do") finds nothing."""
    asked, keys = _distinct(words), _stems(key_words(words))
    if not asked:
        return []
    out = []
    for f in facts:
        shared = len(asked & _distinct(f['text']))
        half = shared / len(asked) if shared and 2 * shared >= len(asked) else 0
        score = max(half, word_match(f['text'], keys, _stems))
        if score:
            out.append((score, f))
    return sorted(out, key=lambda x: -x[0])


def _meaning(store, words, facts, settings):
    """{fact id: cosine} of the facts with a stored vector close in meaning to the words (at least FACT_FLOOR): the
    vectors already stored (fact_vectors: a preparation, Ask or the background pass, Store.embed_new_facts), against
    one local embedding of the words, as retained_facts.py reads them. A fact without a stored vector is matched by words only, and none is embedded here.
    {} without embeddings, or when the embedding server is down or slow."""
    if not settings or not facts:
        return {}
    key = f"{settings.get('model', '')}:{int(settings.get('dims', 256))}"
    ids = [f['id'] for f in facts]
    with store.connect() as db:
        stored = {r[0]: embeddings.unpack(r[1]) for r in db.execute(
            'SELECT fact_id,vector FROM fact_vectors WHERE model=? AND fact_id IN (SELECT value FROM json_each(?))', (key, json.dumps(ids)))}
    if not stored:
        return {}
    try:
        asked = embeddings.embed(settings, [embeddings.QUERY_PREFIX + words], LEARNED_TIMEOUT)[0]
    except Exception as error:  # words only, the rest of the recall as it was
        LOG.info('talk recall meaning error=%s', type(error).__name__)
        return {}
    close = {i: embeddings.cosine(asked, v) for i, v in stored.items()}
    return {i: c for i, c in close.items() if c >= FACT_FLOOR}


def _learned_own(store, words, settings):
    """Also what they brought in from another assistant and kept (import:...), which Talk then says it comes from (talk_live.IMPORT_NOTE):
    unedited, it is that assistant's claim. Never what a connected AI saved."""
    at, asked = now(), _stems(fact_words(words))
    known = [f for f in store.facts() if f['kind'] == 'fact' and (not ai_fact_by(f) or ask_owner.imported(f)) and fact_weight(f, at) > 0]
    with store.connect() as db:
        with_about(db, known)
    close = _meaning(store, words, known, settings)
    picked = ask_owner.best(known, {f['id']: max(close.get(f['id'], 0), min(1, len(asked & _stems(fact_words(f['text']))) / 2)) for f in known}, at)[:OWN_LEARNED]
    note_facts(picked, 'closeness', scores=close)
    return picked


def learned(store, words, settings=None, own=False):
    """What was learned that a few words are about, for Talk's recall (the `talk` recall's facts block): the owner's own
    facts and rules, never a connected AI's, that share at least half of the words' content words (in their plain
    form, _stem), most shared first, then those close in meaning to the words (their stored vectors, when the Machine
    has embeddings: settings), at most LEARNED. No model call: words alone work on every Machine. Without it, what the
    owner said in a chat ("remember ...") never came back by voice: it is a fact here, not in OpenClaw's memory files.
    Only current facts: a forgotten, ended or replaced one is not in store.facts().
    own: it is about the owner themselves: OWN_LEARNED of the facts about no one else, those that fit the words first (ask_owner.best)."""
    if own:
        return _learned_own(store, words, settings)
    asked = _stems(fact_words(words))
    if not asked:
        return []
    at = now()
    own = [f for f in store.facts() if not ai_fact_by(f) and fact_weight(f, at) > 0]
    close = _meaning(store, words, own, settings)
    scored = []
    for f in own:
        shared = _shared(asked, f['text'])
        if shared or f['id'] in close:
            scored.append((shared, close.get(f['id'], 0.0), str(f.get('last_use') or ''), f))
    picked = [x[3] for x in sorted(scored, key=lambda x: x[:3], reverse=True)[:LEARNED]]
    said = {f['id'] for s, _, _, f in scored if s}
    note_facts(picked, lambda f: 'match' if f['id'] in said else 'closeness', scores={i: c for i, c in close.items() if i not in said})
    return picked


# The owner's main chat (Telegram, the web chat) reads what was learned on demand: the bridge's assistant_memory tool,
# the `chat` recall's learned block. Nothing goes in its prompt until it asks, so a turn that doesn't ask costs nothing.
CHAT_CHARS = 900          # the whole answer at most: about 225 tokens
CHAT_LEARNED = 5          # current facts and rules
ASKING = frozenset(('what', 'which', 'where', 'when', 'who', 'whom', 'why', 'how', 'do', 'does', 'did', 'i', 'me', 'my',
                    'mine', 'you', 'your', 'we', 'our', 'us', 'know', 'remember', 'said', 'say', 'tell', 'told', 'about',
                    'again', 'there', 'anything', 'something'))
CHAT_HEAD = ('What The Machine learned that matches: the owner\'s own facts and draft rules. A line marked '
             f'"{retained_facts.HISTORY}" no longer holds: never give it as how things are now.')


def _asked(question):
    """The question's words without the ones every question has ("what do you know about my ...") and short ones
    ("go", "is"), numbers kept."""
    return ' '.join(w for w in re.findall(r'\w+', str(question or '')) if w.casefold() not in ASKING and (len(w) > 2 or w.isdigit()))


def _people_named(question, who):
    """Of these records (fact_links.records), the people the question names: their whole name, or their first name
    (three letters or more). A fact about someone else stays out unless the question asks about them."""
    asked = set(_fold(question))
    out = set()
    for node, r in who.items():
        if r['kind'] != 'person':
            continue
        name = _fold(r['name'])
        if name and (set(name) <= asked or (len(name[0]) >= 3 and name[0] in asked)):
            out.add(node)
    return out


def _chat_vector(app, question, settings):
    """The chat question's own vector (one local embedding request, CHAT_TIMEOUT), only when some fact has a stored
    vector of this model to compare it with; None without embeddings, without stored vectors, or when the embedding
    server is down or slow: the words alone then."""
    if not settings:
        return None
    key = f"{settings.get('model', '')}:{int(settings.get('dims', 256))}"
    with app.store.connect() as db:
        if not db.execute('SELECT 1 FROM fact_vectors WHERE model=? LIMIT 1', (key,)).fetchone():
            return None
    try:
        return embeddings.embed(settings, [embeddings.QUERY_PREFIX + question], CHAT_TIMEOUT)[0]
    except Exception as error:  # words only, the rest of the answer as it was
        LOG.info('chat recall meaning error=%s', type(error).__name__)
        return None


def _near_current(db, vector, settings):
    """{fact id: cosine} of the current facts and draft rules whose stored vector (fact_vectors) is at least
    FACT_FLOOR from the question's: the newest retained_facts.MEANING_WORK of them, one comparison each. None is
    embedded here: a fact without a stored vector is matched by words only."""
    key = f"{settings.get('model', '')}:{int(settings.get('dims', 256))}"
    out = {}
    for fact_id, blob in db.execute("SELECT v.fact_id,v.vector FROM fact_vectors v JOIN facts f ON f.id=v.fact_id WHERE v.model=? "
                                    "AND f.removed_at IS NULL AND f.kind IN ('fact','draft') ORDER BY f.id DESC LIMIT ?", (key, retained_facts.MEANING_WORK)):
        close = embeddings.cosine(vector, embeddings.unpack(blob))
        if close >= FACT_FLOOR:
            out[fact_id] = close
    return out


def for_chat(app, question, limit=CHAT_CHARS):
    """What was learned that the owner's chat question is about, in at most limit characters ('' when nothing
    matches): their own current facts and draft rules by words (as Talk's learned), then by meaning (their stored
    vectors against one embedding of the question, when the Machine has embeddings), then what was learned earlier and
    is no longer in the current list (retained_facts.py: ended or replaced, marked historical), by
    words or meaning too. Never a connected AI's fact, nor one the owner removed. A fact about a person comes only
    when the question names them. Noted for the use log (purpose chat)."""
    words = _asked(question)
    asked = _stems(fact_words(words))
    if not asked:
        return ''
    settings = embeddings.settings(app.config)
    vector = _chat_vector(app, question, settings)
    with app.store.connect() as db:
        near = _near_current(db, vector, settings) if vector else {}
        near_old = retained_facts.near(db, vector, settings, FACT_FLOOR) if vector else {}
    # by words as Talk's recall: half of the asked words (a short noun like "gym" counts), most shared first, then by meaning
    at, rank = now(), lambda f: (_shared(asked, f['text']), near.get(f['id'], 0.0), str(f.get('last_use') or ''))
    current = sorted((f for f in app.store.facts() if (f['id'] in near or _shared(asked, f['text'])) and not ai_fact_by(f) and fact_weight(f, at) > 0),
                     key=rank, reverse=True)
    with app.store.connect() as db:
        with_about(db, current)
        starts = {w[:-1] if w.endswith('y') and len(w) > 1 else w for w in asked}  # "party" is the stem of "parties"
        old = [f for f in retained_facts.candidates(db, retained_facts.starting(db, starts) | set(near_old))  # never one the owner removed
               if f['id'] in near_old or _shared(asked, f['text'])]
        with_about(db, old)
        people = {n for f in current + old for n in f['about']}
        who = fact_links.records(db, people)
    named = _people_named(question, who)
    mine = lambda f: not any(who.get(n, {}).get('kind') == 'person' and n not in named for n in f['about'])
    current = [f for f in current if f['kind'] in ('fact', 'draft') and mine(f)][:CHAT_LEARNED]
    old = sorted((f for f in old if mine(f)), key=lambda f: (-_shared(asked, f['text']), -near_old.get(f['id'], 0.0)))[:retained_facts.LINES]
    lines, size = [], len(CHAT_HEAD)
    for f in current + old:
        text = retained_facts.line(f) if 'state' in f else ('- Draft rule: ' + f['text']) if f['kind'] == 'draft' else fact_line(f)
        if size + len(text) + 1 > limit:
            break
        lines.append(text)
        size += len(text) + 1
        said = _shared(asked, f['text'])
        memory_use.note('rule' if f['kind'] == 'draft' else 'fact', f['id'], text, 'match' if said else 'closeness', about=f['about'],
                        source='note' if f.get('suggestion_id') else 'review', at=f.get('created_at'),
                        score=None if said else (near_old if 'state' in f else near).get(f['id']))
    return '\n'.join([CHAT_HEAD, *lines]) if lines else ''


TOPIC_CHARS = 500  # of a connected AI's learning query or brief topic


def topic_meaning(app, topic):
    """Score a topic against stored rules and facts. No scores when local embeddings are off, slow or down."""
    settings = embeddings.settings(app.config)
    vector = _chat_vector(app, topic, settings)
    if not vector:
        return {}
    with app.store.connect() as db:
        return _near_current(db, vector, settings)


def on_topic(topic, items, near=None):
    """The items (each with 'id' and 'text') that a connected AI's topic is about, best first: by words as Ask matches
    facts (matching), then, with meaning, by their stored fact vectors against one embedding of the topic (when the
    Machine has embeddings, as for_chat); items without a stored vector by words only. [] when nothing matches."""
    worded = {id(f): s for s, f in matching(items, topic)}
    near = near or {}
    scored = [(worded.get(id(f), 0.0), near.get(f['id'], 0.0), i) for i, f in enumerate(items)]
    return [items[i] for w, m, i in sorted(scored, key=lambda x: (-x[0], -x[1], x[2])) if w or m]


# The owner asks their main chat to forget something learned (the bridge's assistant_forget, forget_learned): the same
# matching as the chat's recall finds their own current facts and draft rules, and only a clear match is forgotten.
FORGET_CANDIDATES = 5


def to_forget(app, words):
    """(clear, candidates) for the owner's words about what to forget: their own current facts and draft rules that
    match by words (as for_chat), then by meaning (stored vectors, when the Machine has embeddings), best first, at
    most FORGET_CANDIDATES. Never a connected AI's fact; a teammate's learnings are not facts here at all. clear is the
    one to forget, or None: the only fact that has every one of the words. One that has only some of them, a match by
    meaning alone, or several that fit as well, is never clear: the chat asks which one."""
    asked = _stems(fact_words(_asked(words)))
    if not asked:
        return None, []
    settings = embeddings.settings(app.config)
    vector = _chat_vector(app, words, settings)
    with app.store.connect() as db:
        near = _near_current(db, vector, settings) if vector else {}
    own = [f for f in app.store.facts() if f['kind'] in ('fact', 'draft') and not ai_fact_by(f)]
    found = sorted(((_shared(asked, f['text']), near.get(f['id'], 0.0), f) for f in own if f['id'] in near or _shared(asked, f['text'])),
                   key=lambda x: x[:2], reverse=True)
    candidates = [f for _, _, f in found][:FORGET_CANDIDATES]
    full = [f for shared, _, f in found if shared == len(asked)]
    return (full[0] if len(full) == 1 else None), candidates
