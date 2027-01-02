"""Money that moved after a matter of the look back: the lines of a bank's app, a bank's mail or a receipt with the same party or the very same amount. A
deposit that came back or a thing that was paid at the counter ends a matter that nobody writes about again. Plain code, reads only, in the area's own
connections; the gate's judges always get these lines beside the matter (machine/routines/finding_gate.py), and decide."""
from __future__ import annotations

import json
import re
import unicodedata

from machine import message_seal
from machine.mail_senders import addresses, automated, bulk
from machine.people_names import FREEMAIL
from machine.site_names import registrable
from machine.todos.refunds import PHONE_KIND

MOST, EACH = 4, 2        # lines beside one matter; of those with only the party, or only the amount
SCAN, FOUND = 3000, 400  # a phone's first notifications after it, each read; and any day's messages the search finds by a word or the amount
ENOUGH = 0.8             # of a party's name: a bank cuts it short
SMALL = 10               # a round amount under this is in everything
LEGAL = frozenset('sas sarl eurl sa sprl srl bv bvba nv vzw cv vof gmbh ug ag kg ohg mbh ev ltd limited llc llp inc corp plc co ab as asa aps oy oyj spa sl slu lda ltda sro kft doo'.split())
FIELDS = 'id,account_id,kind,occurred_at,title,body,metadata,side'
PHONE = f'SELECT {FIELDS} FROM events WHERE account_id=? AND occurred_at>? AND occurred_at<=? AND deleted=0 AND (side IS NULL OR side=?) ORDER BY occurred_at LIMIT ?'
WORDS = (f'SELECT {FIELDS} FROM events WHERE id IN (SELECT rowid FROM event_search WHERE event_search MATCH ? ORDER BY rowid DESC LIMIT ?) AND kind=? AND deleted=0 '
        'AND occurred_at>? AND occurred_at<=? AND account_id IN (SELECT value FROM json_each(?)) AND (side IS NULL OR side=?) ORDER BY occurred_at')


def _words(text):
    """Its words as a bank writes them: no accents, no case, no legal form."""
    plain = ''.join(c for c in unicodedata.normalize('NFKD', str(text or '')) if not unicodedata.combining(c)).casefold()
    return [w for w in re.findall(r'[^\W_]+', plain) if w not in LEGAL]


def same_party(names, text):
    """Whether one of these names ([[words]]) is in a bank's line: run together, cut short, or its words the other way round."""
    there = _words(text)
    for words in names:
        name = ''.join(words)
        least = max(5, round(len(name) * ENOUGH))
        if len(name) >= 5 and any(''.join(there[n:]).startswith(name[:least]) for n in range(len(there))):
            return True
        if len(words) > 1 and {w for w in words if len(w) > 2} <= set(there) and len(name) >= 5:
            return True
    return False


def parties(events, metas, owner):
    """The names of who a matter is with: as they write under, and the company in their address."""
    out = []
    for m in metas:
        for shown, a in (x for key in ('from', 'to') for x in addresses(m.get(key))):
            if a not in owner:
                site = registrable(a.rpartition('@')[2])
                out += [_words(shown), _words(site.split('.')[0]) if site not in FREEMAIL else []]
        if not m.get('from_me'):
            out += [_words(m.get(k)) for k in ('sender_name', 'sender_display', 'contact_name', 'chat_name')]
    return [list(x) for x in dict.fromkeys(tuple(w) for w in out if w)]


def exact(text):
    """The amounts of a text, with their cents: {'64.00', '218.40'}."""
    from machine.routines.finding_gate import AMOUNT
    out = set()
    for m in AMOUNT.finditer(text):
        whole, cents = re.fullmatch(r'(.*?)(?:[.,](\d{1,2}))?', (m[1] or m[2]).rstrip('.,'), re.S).groups()
        if digits := re.sub(r'\D', '', whole):
            out.add(f"{int(digits)}.{(cents or '0').ljust(2, '0')}")
    return out


def find(db, area, accounts, events, owner, now, text_of):
    """[(row, 'party' or 'amount')], oldest first: what moved after the matter's last message. events: its messages, oldest first, as rows."""
    names = parties(events, [json.loads(e['metadata'] or '{}') for e in events], owner)
    asked = {a for a in exact('\n'.join(text_of(e) for e in events)) if float(a) >= SMALL or not a.endswith('.00')}
    given, own = (events[-1]['occurred_at'], now.isoformat()), {e['id'] for e in events}
    rows = []
    for account in sorted(accounts):
        for r in db.execute(PHONE, (account, *given, area, SCAN)):
            if not r['kind'].startswith('android.'):
                break  # no phone
            if r['kind'] == PHONE_KIND:
                rows.append(r)
    said = [[w for w in words if len(w) > 2] for words in names]
    asks = ['(' + ' AND '.join(message_seal.match(db, [w], ' OR ') for w in words) + ')' for words in said if words and len(''.join(words)) >= 5]
    for a in sorted(asked)[:4]:
        whole, cents = a.split('.')
        asks.append(message_seal.match(db, [f'{w}{c}' for w in {whole, f'{whole[:-3]} {whole[-3:]}'.strip()} for c in ('', f' {cents}')], ' OR '))
    for ask in asks[:12]:
        for kind in ('gmail.message', PHONE_KIND):
            rows += db.execute(WORDS, (ask, FOUND, kind, *given, json.dumps(sorted(accounts)), area)).fetchall()
    found = {}
    for r in rows:
        if r['id'] in own or r['id'] in found:
            continue
        m, text = json.loads(r['metadata'] or '{}'), text_of(r)
        moved = exact(text)
        if not moved or r['kind'] != PHONE_KIND and not (automated(m) or bulk(next((a for _, a in addresses(m.get('from'))), ''))) or m.get('list_unsubscribe') or m.get('list_id'):
            continue
        party, amount = same_party(names, text), bool(asked & moved)
        if party or amount:
            found[r['id']] = (dict(r), 'party' if party else 'amount', party and amount)
    near = sorted(found.values(), key=lambda x: (x[0]['occurred_at'], x[0]['id']))
    out = [x for x in near if x[2]][:MOST]
    for kind in ('party', 'amount'):
        out += [x for x in near if x[1] == kind and not x[2]][:EACH]
    return sorted(((r, kind) for r, kind, _ in out[:MOST]), key=lambda x: (x[0]['occurred_at'], x[0]['id']))
