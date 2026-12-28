"""Read-only Inbox search, using the Inbox's thread identity and the existing message word index."""
import functools
import heapq
import itertools
import json
import re
import time
import unicodedata

from machine.todos import check_now
from machine import message_seal
from machine import own_addresses
from machine import unspaced
import timeutil
from machine.app import inbox
from machine.search import word_ranking
from machine.sources.slack import slack_named
from machine.store import inbox_areas, inbox_state, message_view
from machine.store.inbox_threads import COLUMNS, EMAIL, KINDS, THREAD_SQL, _key, _latest, _meta, last_word, thread_id
from machine.store.review import intercom_admin_ids, owner_wrote
from machine.text import shown_body


QUERY_CHARS = 160
QUERY_WORDS = 12
NAME_EVENTS = 200_000
NAME_HEADS = 2_000
WORD_EVENTS = 50_000
WORD_HITS = 200
WORD_EACH = 3
RESULTS = 30
NAME_SECONDS = 20
MAIL_KINDS = json.dumps([k for k in KINDS if inbox.channel_of(k) == EMAIL])
WORD = re.compile(r'[^\W_]+')

# Only routing keys enter the grouping. Titles, bodies and sealed metadata are opened after the limits.
def _routing(group, row=''):
    return 'COALESCE(' + ','.join(f"NULLIF(NULLIF({THREAD_SQL[k].replace('metadata', row + 'metadata')},''),0)" for k in check_now.THREAD_FIELDS[group]) + f", 'event:' || {row}id)"


# One connection's messages, newest first by its (account_id, occurred_at) index: read only until enough conversations
# are found (newest_heads)
ROUTED = f"""
    SELECT occurred_at,id,kind IN (SELECT value FROM json_each(:mail)) AS mail,
           CAST(CASE WHEN kind IN (SELECT value FROM json_each(:mail)) THEN {_routing('email')}
                     ELSE {_routing('chat')} END AS TEXT) AS thread
    FROM events WHERE account_id=:account AND deleted=0 AND kind IN (SELECT value FROM json_each(:kinds))
    ORDER BY occurred_at DESC,id DESC
"""
HEADS = f'SELECT {COLUMNS} FROM events WHERE id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id DESC'


def newest_heads(db, ids, kinds):
    """The newest message of each of the NAME_HEADS conversations written in last, looking at NAME_EVENTS messages at most."""
    def walk(account):
        return ((r['occurred_at'], r['id'], account, r['mail'], r['thread'])
                for r in db.execute(ROUTED, {'account': account, 'kinds': json.dumps(kinds), 'mail': MAIL_KINDS}))
    heads = {}
    for _, event, *thread in itertools.islice(heapq.merge(*map(walk, dict.fromkeys(ids)), key=lambda r: r[:2], reverse=True), NAME_EVENTS):
        heads.setdefault(tuple(thread), event)
        if len(heads) >= NAME_HEADS:
            break
    return db.execute(HEADS, (json.dumps(list(heads.values())),)).fetchall()


# The newest matches of each conversation, so one busy chat leaves room for the others; a few of each, as the newest can
# be an automated message the Inbox leaves out
WORD_SQL = f"""
    WITH hits AS MATERIALIZED (
        SELECT e.id,e.account_id,e.occurred_at,e.kind IN (SELECT value FROM json_each(:mail)) AS mail,
               CAST(CASE WHEN e.kind IN (SELECT value FROM json_each(:mail)) THEN {_routing('email', 'e.')}
                         ELSE {_routing('chat', 'e.')} END AS TEXT) AS thread
        FROM event_search CROSS JOIN events e ON e.id=event_search.rowid
        WHERE event_search MATCH :match AND e.deleted=0 AND e.account_id IN (SELECT value FROM json_each(:accounts))
              AND e.kind IN (SELECT value FROM json_each(:kinds)) ORDER BY event_search.rowid DESC LIMIT :events
    ), ranked AS (
        SELECT id,occurred_at,row_number() OVER (PARTITION BY account_id,mail,thread ORDER BY occurred_at DESC,id DESC) AS place
        FROM hits
    )
    SELECT id FROM ranked WHERE place<=:each ORDER BY occurred_at DESC,id DESC LIMIT :hits
"""
MATCH_ROWS = f'SELECT {COLUMNS},body FROM events WHERE id IN (SELECT value FROM json_each(?))'


def fold(text):
    return ''.join(c for c in unicodedata.normalize('NFKD', str(text or '')) if not unicodedata.combining(c)).casefold()


def name_matches(tokens, words):
    return all(any(token.startswith(w) for token in tokens) for w in words)


sign = functools.lru_cache(4096)(fold)  # one sign folded: a text has few different ones


def folded_spans(text, words):
    """Where the words are, as the index reads the text: folded first, then split. A script with marks inside its words
    (Hindi, Arabic with its vowels) splits elsewhere the other way around, and one written without spaces (Japanese,
    Chinese, Thai) has the word inside a longer run (machine/unspaced.py)."""
    at = [(i, c) for i, original in enumerate(text) for c in sign(original)]
    folded = ''.join(c for _, c in at)
    inside = {part for w in words if unspaced.HAS(w) for part in unspaced.PART.findall(w)}
    found = {m.span() for m in WORD.finditer(folded) if m[0] in words}
    if inside:
        found |= {m.span() for m in re.finditer('|'.join(map(re.escape, sorted(inside, key=len, reverse=True))), folded)}
    end = 0
    for left, right in sorted(found):
        left, right = at[left][0], at[right - 1][0] + 1
        while right < len(text) and unicodedata.category(text[right])[0] == 'M':  # the marks on its last sign
            right += 1
        if left >= end:
            yield left, right
            end = right


def excerpt(body, words):
    text = unicodedata.normalize('NFC', ' '.join(body.split()))
    spans = ((m.start(), m.end()) for m in WORD.finditer(text) if fold(m[0]) in words)
    first = next(spans, None)
    if first is None and not text.isascii():
        spans = folded_spans(text, words)
        first = next(spans, None)
    if first is None:
        return None
    left, right = first
    start = max(0, left - 26)
    end = min(len(text), right + 100)
    parts = [('…' if start else '') + text[start:left], text[left:right]]
    start = right
    for left, right in spans:
        if left >= end:
            break
        parts += [text[start:left], text[left:right]]
        start = right
    return parts + [text[start:end] + ('…' if end < len(text) else '')]


def search(db, accounts, own, slack_ids, owner_names, query, channel='', area='', cache=None, judged=None):
    picked, kinds = inbox.inbox_filters(accounts, channel, area)
    judged = (judged or inbox_areas.Seen()).fresh(db)
    keeps = inbox.in_area(db, accounts, area, judged)
    words = tuple(dict.fromkeys(WORD.findall(fold(query[:QUERY_CHARS]))))[:QUERY_WORDS]
    empty = {'names': [], 'messages': [], 'elsewhere': False}
    if not words or not accounts:
        return empty
    intercom, primary = intercom_admin_ids(accounts), own_addresses.mail_primaries(accounts)
    current = timeutil.clock()
    stamp = current.isoformat()

    def mine(row, meta):
        return owner_wrote(row['kind'], meta, slack_ids, own, intercom, primary=primary)

    def catalog(ids, kinds):
        marker = (tuple(ids), tuple(kinds), db.execute('SELECT max(id) FROM events').fetchone()[0])
        now = time.monotonic()
        if cache is not None and (saved := cache.get(marker)) and saved[0] > now:
            return saved[1]
        heads, seen = [], set()
        for row in newest_heads(db, ids, kinds):
            meta = _meta(row)
            if not last_word(row['kind'], meta, row['title']):
                if not (found := _latest(db, row)):
                    continue
                row, meta, key = found
            else:
                key = _key(row, meta)
            if key not in seen:
                seen.add(key)
                heads.append((row, meta, key))
        heads.sort(key=lambda x: (x[0]['occurred_at'], x[0]['id']), reverse=True)
        crm_ids = [r['id'] for r, _, _ in heads if r['kind'] == 'salesflare.email']
        bodies = {r['id']: r['body'] for r in db.execute('SELECT id,body FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                                        (json.dumps(crm_ids),))}
        named = slack_named(db, [{**dict(row), 'metadata': meta} for row, meta, _ in heads])
        names = inbox._address_names(db, (r['metadata'] for r in named))
        people = message_view.salesflare_people(db, ({**r, 'body': bodies[r['id']], 'mine': mine(r, r['metadata'])}
                                                   for r in named if r['id'] in bodies), accounts, own)
        entries = []
        for (row, _, _), shown in zip(heads, named):
            meta = shown['metadata']
            who, place = inbox.row_names(db, row, meta, mine(row, meta), names, people.get(row['id']), slack_ids, owner_names)
            subject = row['title'] if inbox.channel_of(row['kind']) == EMAIL or row['kind'] in message_view.INTERCOM_KINDS else ''
            entries.append((row['id'], WORD.findall(fold((place or who) + ' ' + str(subject or '')))))
        if cache is not None:
            if len(cache) >= 2:
                cache.clear()
            cache[marker] = (now + NAME_SECONDS, entries)
        return entries

    def hits(ids, kinds, limit, first_only=False, keep=keeps):
        if not ids or not kinds:
            return [], []
        by_name, by_message, seen = [], [], set()
        candidates = [event for event, names in catalog(ids, kinds) if name_matches(names, words)]
        for row in db.execute(f'SELECT {COLUMNS} FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) '
                              'ORDER BY occurred_at DESC,id DESC', (json.dumps(candidates),)):
            word_ranking.look()  # typed over: stops here. The names (catalog) are finished: the next letters use them too
            # A cached name may have been edited or deleted. Open the current Inbox anchor, not the cached text.
            meta = _meta(row)
            if not last_word(row['kind'], meta, row['title']) or not (anchor := _latest(db, row)):
                continue
            row, meta, key = anchor
            if key in seen or row['account_id'] not in ids or row['kind'] not in kinds:
                continue
            seen.add(key)
            if not keep(row, meta, key):
                continue
            by_name.append((row, meta, key, None))
            if len(by_name) >= limit:
                break
        if by_name and first_only:
            return by_name, []
        # An exact indexed word (including in a sealed database); a title alone cannot make a message hit.
        match = 'body : (' + message_seal.match(db, words, ' AND ') + ')'
        word_ranking.look()
        with word_ranking.stoppable(db):
            events = [r[0] for r in db.execute(WORD_SQL, {'match': match, 'accounts': json.dumps(ids), 'kinds': json.dumps(kinds), 'mail': MAIL_KINDS,
                                                         'events': WORD_EVENTS, 'each': WORD_EACH, 'hits': WORD_HITS})]
        rows = {r['id']: r for r in db.execute(MATCH_ROWS, (json.dumps(events),))}
        for event in events:
            word_ranking.look()
            row = rows[event]
            meta = _meta(row)
            key = _key(row, meta)
            if key in seen or not last_word(row['kind'], meta, row['title']):
                continue
            parts = excerpt(shown_body(row['body'])[0], words)
            if not parts or not (anchor := _latest(db, row)) or anchor[0]['kind'] not in kinds or not keep(*anchor):
                continue
            sent = mine(row, meta)
            author = slack_named(db, [{**dict(row), 'metadata': meta}])[0]['metadata']
            by = inbox.who_with(db, row, author, False)
            by_message.append((*anchor, {'event': event, 'parts': parts, 'by': by, 'mine': sent, 'at': row['occurred_at']}))
            seen.add(key)
            if len(by_message) >= limit:
                break
        return by_name, by_message

    names, messages = hits(picked, kinds, RESULTS)
    if not names and not messages and (area or channel):
        return {**empty, 'elsewhere': any(hits(*inbox.inbox_filters(accounts, '', ''), 1, first_only=True, keep=lambda *_: True))}
    items = []
    for row, meta, key, _ in names + messages:
        saved = inbox_state.get(db, thread_id(key))
        items.append(inbox._item(db, row, meta, key, current, own, slack_ids, intercom, primary, saved,
                                 inbox_state.returned(saved, stamp)))
    rows = inbox._rows(db, items, accounts, own, slack_ids, owner_names, judged)
    return {'names': rows[:len(names)], 'messages': [{**row, 'match': hit[-1]} for row, hit in zip(rows[len(names):], messages)],
            'elsewhere': False}
