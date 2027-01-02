"""What stands beside a conversation in the owner's other ones: with the same people, or about the same name, amount or number, on any channel, a
channel's or a group's news too. The look back (machine/routines/look_further.py) gives it to its reader, and the gate to its judges: a matter is often
in two places, and what ends or changes it in a third. Plain code, reads only, one area only."""
from __future__ import annotations

import datetime as dt
import itertools
import json
import re

from machine import kinds, message_seal
from machine.mail_senders import addresses
from machine.people_names import FREEMAIL
from machine.routines import file_words, opportunities
from machine.site_names import registrable
from machine.store import findings
from machine.store.newer_messages import NEWER_KINDS

DESKS = tuple(k for k in kinds.KINDS if k.endswith('.conversation'))  # one row holds the whole conversation
KINDS = (*NEWER_KINDS, *DESKS)
DAYS = 60                # before the conversation's first message; after it, everything
WHOLE = (*kinds.of(family=kinds.MAIL), *DESKS)  # one message says it all
LINES = 3                # of a chat
PEOPLE, WORDS, FIRM = 3, 3, 2  # conversations of each: with the same people, about the same, from another address of the same company
TERMS, HITS, COMMON = 12, 60, 150  # a word in more messages than that tells nothing
RARE = 12                # and one in so few tells twice as much
ENOUGH = 3               # to stand beside it: a rare word and another, or the same day
ENDS = ('s', 'e', 'n', 'es', 'en', 'd', 'ed', 'er')  # of the same word in another form
FIELDS = 'id,account_id,kind,occurred_at,title,body,metadata,side'
NUMBER = re.compile(r'\b\d[\d.,-]{2,}\d\b|[€$£]\s?\d+|\b\d{2,}\s?(?:€|euros?|EUR|USD)\b')
NAMED = re.compile(r'(?<![.!?:\n]\s)(?<!^)\b[^\W\d_a-z][^\W\d_]{3,}', re.M)  # a name inside a sentence
WITH_THEM = (f'SELECT {FIELDS} FROM (SELECT event_id,at FROM graph_events WHERE direct=1 AND node_id IN (SELECT value FROM json_each(:people)) AND at>:since UNION '
             'SELECT event_id,at FROM graph_history_events WHERE direct=1 AND node_id IN (SELECT value FROM json_each(:people)) AND at>:since ORDER BY 2 DESC LIMIT 120) g '
             'CROSS JOIN events e ON e.id=g.event_id WHERE +e.deleted=0 AND +e.account_id IN (SELECT value FROM json_each(:accounts)) AND (e.side IS NULL OR e.side=:area) AND +e.kind IN (SELECT value FROM json_each(:kinds)) ORDER BY g.at DESC')
SAME_NAME = ("SELECT o.id FROM graph_nodes n JOIN graph_nodes o ON o.name=n.name COLLATE NOCASE WHERE n.id IN (SELECT value FROM json_each(?)) AND instr(n.name,' ') AND o.kind='person' LIMIT 12")
FULL_NAME = re.compile(r'(?=\b([^\W\d_a-z][^\W\d_]+(?:[ -][^\W\d_]+)?[ ][^\W\d_a-z][^\W\d_]+)\b)')
BY_NAME = "SELECT id FROM graph_nodes WHERE kind='person' AND name COLLATE NOCASE IN (SELECT value FROM json_each(?)) ORDER BY strength DESC,id LIMIT 4"
SEEN = 'SELECT count(*) FROM (SELECT 1 FROM event_search WHERE event_search MATCH ? LIMIT ?)'
ABOUT = (f'SELECT {FIELDS} FROM (SELECT rowid AS r,rank FROM event_search WHERE event_search MATCH :match ORDER BY rank LIMIT 300) s CROSS JOIN events e ON e.id=s.r '
         'WHERE e.deleted=0 AND e.occurred_at>:since AND e.account_id IN (SELECT value FROM json_each(:accounts)) AND (e.side IS NULL OR e.side=:area) AND e.kind IN (SELECT value FROM json_each(:kinds)) ORDER BY s.rank LIMIT :most')

THESE = (f'SELECT {FIELDS} FROM events e WHERE id IN (SELECT value FROM json_each(:ids)) AND deleted=0 AND occurred_at>:since AND account_id IN (SELECT value FROM json_each(:accounts)) '
         'AND (side IS NULL OR side=:area) AND kind IN (SELECT value FROM json_each(:kinds)) ORDER BY occurred_at DESC')


def place(event, meta):
    """The conversation of a message: its mail thread, its channel thread or chat; a word to a whole channel stands by itself."""
    if event['kind'] == 'gmail.message':
        return event['account_id'], meta.get('thread_id') or event['id']
    if event['kind'] == 'slack.message' and not str(meta.get('channel_id') or '').startswith('D'):
        return event['account_id'], meta.get('channel_id'), meta.get('thread_ts') or meta.get('ts') or event['id']
    return event['account_id'], meta.get('chat_id') or meta.get('conversation_id') or meta.get('channel_id') or event['id']


def _told(text):
    """(its telling words, the names and numbers among them)."""
    marked = {w.casefold() for w in NAMED.findall(text)} - set(opportunities.MONTHS) | {re.sub(r'\D', '', n) for n in NUMBER.findall(text)} - {''}
    words = {w for w in opportunities.WORD.findall(text.casefold()) if not w.isdigit() and w not in opportunities.STOP and opportunities.terms(w) and w not in opportunities.MONTHS}
    return words | marked, marked


def _phrase(db, word):
    """The search for one word in its usual forms ("electrician", "electricians"): a sealed index has whole words only, so a prefix finds nothing there."""
    bare = [word] if word.isdigit() else [word, *(word[:-len(e)] for e in ENDS if word.endswith(e) and len(word) - len(e) > 4)]
    forms = dict.fromkeys(b + e for b in bare for e in ('', *ENDS)) if not word.isdigit() and len(word) > 4 else bare
    return '(' + message_seal.match(db, list(forms), ' OR ') + ')'


def _named(db, text):
    """The people it names in full: somebody with a seat in it, or whose message it passes on."""
    full = {m[1] for m in FULL_NAME.finditer(text)}
    return [r[0] for r in db.execute(BY_NAME, (json.dumps(sorted(full)[:20]),))] if full else []


def _firms(metas, keys=('from', 'to')):
    """The domains of the companies these mails are from or to."""
    return {registrable(d) for m in metas for k in keys for _, a in addresses(m.get(k)) if (d := a.rpartition('@')[2].lower()) and d not in FREEMAIL}


def _of_firm(db, metas, given):
    """What is from another address of the same company (its receipts beside its support), and what somebody else says of that company by its name."""
    out = []
    for firm in sorted(_firms(metas))[:3]:
        name = _phrase(db, firm.split('.')[0])
        called = {w for m in metas for k in ('from', 'to') for shown, a in addresses(m.get(k)) if registrable(a.rpartition('@')[2].lower()) == firm for w in opportunities.WORD.findall(shown.casefold()) if w in firm}
        if len(called) > 1:  # "cineencasa" in its address is "Cine en Casa" in what it writes
            name = '(' + ' OR '.join([name, '(' + ' AND '.join(_phrase(db, w) for w in sorted(called)) + ')']) + ')'
        seen = db.execute(SEEN, (name, COMMON + 1)).fetchone()[0]
        if seen <= COMMON:  # the owner's own company is in everything
            out += [e for e in db.execute(ABOUT, {**given, 'match': name, 'most': HITS}) if firm in _firms([json.loads(e['metadata'] or '{}')], ('from',)) or seen <= RARE]
    return out


def _query(db, words, marked):
    """({a word not everybody uses: in how many messages it is}, a search for any two of the rarest together, or a long rare one alone).
    A word nobody else wrote, or everybody, tells nothing."""
    seen = {w: db.execute(SEEN, (_phrase(db, w), COMMON + 1)).fetchone()[0] for w in sorted(words, key=lambda w: (w not in marked, -len(w), w))[:40]}
    telling = sorted((w for w, n in seen.items() if 1 < n <= COMMON), key=lambda w: (seen[w], w))
    alone = [_phrase(db, w) for w in telling[:TERMS] if seen[w] <= RARE and len(w) > 7]
    return {w: n for w, n in seen.items() if n <= COMMON}, ' OR '.join([*alone, *('(' + ' AND '.join(_phrase(db, w) for w in pair) + ')' for pair in itertools.combinations(telling[:TERMS], 2))])


def _shared(words, here):
    """Which of the words are there, a longer form of one too."""
    return [w for w in words if w in here or len(w) > 4 and any(h.startswith(w[:max(5, len(w) - 2)]) for h in here)]


def shared_in(words, text):
    """Which of a matter's words another text has."""
    return _shared(words, _told(text)[0])


def alike(one, other):
    """Two texts about the same: two telling words or names in both."""
    return len(_shared(_told(one)[0], _told(other)[0])) > 1


def find(db, area, accounts, events, text_of):
    """[(message, metadata)], oldest first: of each other conversation the one that says most about it, of a chat with the lines around it. events: one conversation's messages, as rows with
    `metadata`. accounts: the ids of the area's own connections, so a message whose side isn't written yet never crosses over, and nobody else's is
    read. text_of(event): all a message says."""
    metas = [json.loads(e['metadata'] or '{}') for e in events]
    own, ids = {place(e, m) for e, m in zip(events, metas)}, {e['id'] for e in events}
    since = (dt.datetime.fromisoformat(events[0]['occurred_at']) - dt.timedelta(days=DAYS)).isoformat()
    given = {'since': since, 'area': area, 'accounts': json.dumps(sorted(accounts)), 'kinds': json.dumps(KINDS)}
    text = '\n'.join(text_of(e) for e in events[-3:])
    (words, query), days = _query(db, *_told(text)), opportunities.dates_in(text)
    filed = file_words.tied(db, accounts, area, since, '9999', words, shared_in, scan=False)  # the look at one matter scans names too (settled.py)
    out, said = {}, {}

    def take(rows, most, enough):
        there = {}
        for e in rows:
            m = json.loads(e['metadata'] or '{}')
            at = place(e, m)
            if e['id'] in ids or at in own or at in out or m.get('list_unsubscribe') or m.get('list_id'):
                continue
            there_too = {*_shared(words, _told(text_of(e))[0]), *filed.get(e['id'], ())}
            score = sum(2 if words[w] <= RARE else 1 for w in there_too) + bool(days & opportunities.dates_in(text_of(e)))
            if {f.split('.')[0] for f in _firms([m], ('from',))} & set(there_too):  # it names a company, and this is from there: a receipt of what they talk about
                score += 1
            said.setdefault(at, {})[e['id']] = (dict(e), m)
            if score >= enough and (at not in there or score > there[at][0]):
                there[at] = (score, dict(e), m)
        for at in sorted(there, key=lambda k: (-there[k][0], -there[k][1]['id']))[:most]:
            out[at] = there[at][1:]
    people = findings.people_of(db, list(ids), 3) + _named(db, text)
    if people:
        people = sorted({*people, *(r[0] for r in db.execute(SAME_NAME, (json.dumps(people),)))})  # the same full name on another channel
        take(db.execute(WITH_THEM, {**given, 'people': json.dumps(people)}).fetchall(), PEOPLE, 0)
    take(_of_firm(db, metas, given), FIRM, 0)
    if query:
        take(db.execute(ABOUT, {**given, 'match': query, 'most': HITS}).fetchall(), WORDS, ENOUGH)
    if filed:
        take(db.execute(THESE, {**given, 'ids': json.dumps(sorted(filed))}).fetchall(), WORDS, ENOUGH)
    for at, (e, _) in list(out.items()):
        if e['kind'] not in WHOLE:  # one line of a chat says little: with what was said around it
            near = sorted((abs((dt.datetime.fromisoformat(o['occurred_at']) - dt.datetime.fromisoformat(e['occurred_at'])).total_seconds()), i) for i, (o, _) in said[at].items())
            for apart, i in near[1:LINES]:
                if apart < 86400:
                    out[at, i] = said[at][i]
    return sorted(out.values(), key=lambda x: (x[0]['occurred_at'], x[0]['id']))
