"""Whose matter it is: may these messages show this to-do done (someone_else), and may they rewrite it (apart)? "Timo
settled Ashgrove's dispute" once closed the to-do about Pinewood's, and a second customer's dispute took the place of the
first one's to-do (2026-12-23, evals/payment-alerts).

A message counts when it shares a thread, a person, an organization, a project or a number (an invoice, an order, an
amount) with the to-do, or when its words name someone the to-do is about, or the to-do's words name who it is from: a
colleague, a second address of the same organization, a bank. It is refused only when everyone who can be read from the
messages is someone else. Nobody to read on either side (a signing service, a to-do about a colleague) refuses nothing:
a done to-do that stays open is a fault too."""
import datetime as dt
import json
import re
import sqlite3

from machine.sources import enrichment
from machine import timeutil
from machine import folding, own_addresses
from machine.graph import core as graph
from machine.people_names import FREEMAIL, person_name

AMOUNT = re.compile(r'\d(?:[\d.,]*\d)?')
YEAR = re.compile(r'(?:19|20)\d\d')


def numbers(text):
    """The numbers of three digits or more in a text that can tell one matter from another, without decimals and
    separators ("1,250.00": 1250), and without years."""
    found = {re.sub(r'\D', '', re.sub(r'[.,]\d{1,2}$', '', n)) for n in AMOUNT.findall(str(text or ''))}
    return {n for n in found if len(n) >= 3 and not YEAR.fullmatch(n)}


def name_words(name):
    """The folded words of a name that can stand for it in a sentence ("Harbor" for Harbor Reading Club); short ones
    only when it has no other."""
    words = folding.words(person_name(name)) if name and '@' not in str(name) else []
    return {w for w in words if len(w) >= 3 or not w.isascii()} or set(words)


class Side:
    """Who a set of messages is from, to and about: outsiders by every id and name known, and colleagues apart."""
    def __init__(self, db, rows, owner):
        from machine.store.cards import thread_keys  # cards.py may ask here too
        self.ids, self.orgs, self.names, self.org_names, self.colleagues, self.threads, self.numbers = set(), set(), [], set(), set(), set(), set()
        self.threads |= thread_keys(rows)
        self.text = ''
        for r in rows:
            m = json.loads(r['metadata'] or '{}')  # read here, not in SQL: a sealed message opens on its way out of the store
            key, _ = graph.thread_key(r['kind'], m)
            self.threads |= {(r['account_id'], key)} if key else set()
            self.text += f"\n{r['title']}\n{r['body']}"
            for identifier, name, *_ in graph.touches(r['kind'], graph.relayed(r['kind'], m), owner, set()):
                self.add(db, str(identifier), name, owner)
            if r['kind'] == 'stripe.event' and '@' not in str(m.get('customer_name') or '@'):
                self.names.append(m['customer_name'])
            else:  # Stripe names its customer: the same amount at another one says nothing
                self.numbers |= numbers(f"{r['title']}\n{r['body']}")

    def add(self, db, identifier, name, owner):
        node = db.execute("SELECT n.id,n.name,o.id org,o.name org_name FROM graph_nodes n LEFT JOIN graph_nodes o ON o.id=json_extract(n.info,'$.org') "
                          "WHERE n.id=? OR n.id=(SELECT node_id FROM graph_identifiers WHERE identifier=? LIMIT 1) LIMIT 1", (identifier, identifier)).fetchone()
        who = {identifier} | ({node['id']} if node else set())
        address = next((i for i in sorted(who) if i.startswith('email:')), '')  # a colleague on Slack is one by their address in the Graph
        domain = own_addresses.email_domain(address[6:]) if address else ''
        if domain and domain in owner.domains:
            self.colleagues |= who
            return
        self.ids |= who
        self.names += [n for n in (name, node and node['name'], node and node['org_name']) if n]
        if node and node['org']:
            self.orgs.add(node['org'])
            self.org_names.add(node['org_name'])
        if domain and domain not in FREEMAIL:
            self.orgs.add(enrichment.registrable(domain))


def named(names, others, text):
    """Whether a text names one of these, by any word of the name but one it shares with an other (Bakery Smets and
    Bakery Somers are two bakeries)."""
    said = folding.words(text)
    shared = set().union(*(name_words(n) for n in others)) if others else set()
    return any(any(s.startswith(w) if len(w) > 3 else s == w for s in said) or (not w.isascii() and any(w in s for s in said))
               for name in names for w in name_words(name) - shared)


def alike(a, b):
    """Whether one name is the other, or a part of it: "Lena" and "Lena Frisk", "L. Frisk" and "Lena Frisk"; not "Lena B"
    and "Lena K", nor "Unit 7" and "Unit 67"."""
    if not name_words(a) & name_words(b):
        return False
    short, long = sorted((set(folding.words(person_name(n))) for n in (a, b)), key=len)
    begins = lambda x, y: len(x) == 1 and x.isalpha() and y.startswith(x)
    return all(any(x == y or begins(x, y) or begins(y, x) for y in long) for x in short)


def same_names(todo, proof):
    """Whether two sides hold one person's or organization's name. One word alone ("Lena", "Support") says nothing between
    two organizations: each has its own. The same full name at two addresses is one person."""
    apart = todo.orgs and proof.orgs  # not the same ones: someone_else asked that first
    whole = lambda side, name: name in side.org_names or len(folding.words(person_name(name))) > 1
    return any(alike(x, y) and (not apart or whole(todo, x) and whole(proof, y)) for x in todo.names for y in proof.names)


def called(orgs, text):
    """Whether a text writes an organization as its domain does: "Drayton Hall" for draytonhall.com."""
    run = ''.join(folding.words(text))
    return any(len(label := o.split('.')[0]) >= 5 and label in run for o in orgs if ':' not in o)


def new_projects(db, event_ids):
    """The projects these messages were put in within the last hour: by the very review that now asks, so no proof."""
    since = (timeutil.clock() - dt.timedelta(hours=1)).isoformat()
    return {r[0].lower() for r in db.execute("SELECT p.name FROM event_projects e JOIN projects p ON p.id=e.project_id WHERE e.source!='owner' "
                                             'AND e.created_at>=? AND e.event_id IN (SELECT value FROM json_each(?))', (since, json.dumps([int(i) for i in event_ids])))}


def someone_else(db, card, event_ids, config, colleagues=True):
    """Whether these messages are all about someone else than this to-do. colleagues: whether a colleague who names nobody
    counts as someone else."""
    read = lambda ids: db.execute('SELECT account_id,kind,title,body,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                  (json.dumps([int(i) for i in ids]),)).fetchall()
    evidence = json.loads(card['event_ids'] or '[]')
    if set(map(int, evidence)) & set(map(int, event_ids)):
        return False
    try:
        owner = graph.Owner(config, db)
        todo, proof = Side(db, read(evidence), owner), Side(db, read(event_ids), owner)
        projects = {name.lower() for found in graph.projects_for(db, event_ids).values() for name, probable in found if not probable} - new_projects(db, event_ids)
    except (sqlite3.Error, ValueError, TypeError):
        return False  # what can't be read refuses nothing
    if not (todo.ids or todo.names) or not (proof.ids or proof.names or colleagues and proof.colleagues):
        return False
    words = f"{card['title']}\n{card['body']}"
    return not (todo.threads & proof.threads or todo.ids & proof.ids or todo.orgs & proof.orgs
                or str(card['project'] or '').lower() in projects or same_names(todo, proof)
                or numbers(f'{words}\n{todo.text}') & proof.numbers
                or named(todo.names, proof.names, proof.text) or called(todo.orgs, proof.text)
                or named(proof.names, todo.names, words) or called(proof.orgs, words))


def stripe_customer(row):
    """Who a Stripe event is about: its customer's id, or the payer's address when they paid without being a customer,
    and the dispute, invoice or subscription itself, so the same one reported twice is the same."""
    m = json.loads(row['metadata'] or '{}')
    return {str(x) for x in (m.get('customer_id') or m.get('from'), m.get('source_url')) if x}


def shared_project(db, card, event_ids, config, project):
    """Whether the project the review names for these messages ties them to this to-do: it is the to-do's own, and not one
    named after somebody the to-do is about (another customer filed under the first one's project is still another)."""
    if not project or ' '.join(str(project).split()).lower() != str(card['project'] or '').lower():
        return False
    old, news = sides(db, card, event_ids, config)
    return not (named(old.names, news.names, project) or called(old.orgs, project))


def sides(db, card, event_ids, config):
    """Who a to-do's own messages are about, and who these are: (Side, Side)."""
    owner = graph.Owner(config, db)
    return tuple(Side(db, db.execute('SELECT account_id,kind,title,body,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                     (json.dumps([int(i) for i in ids]),)).fetchall(), owner)
                 for ids in (json.loads(card['event_ids'] or '[]'), event_ids))


def apart(db, card, event_ids, config, project=None):
    """The messages of these that are new to this to-do, when they are about someone else: they get a to-do of their own,
    and this one stays as it reads. [] when they may update it.

    A Stripe event updates only a to-do that already rests on an event of the same Stripe customer; with no such event on
    it, whose it is isn't known, and it is left alone. Any other message is judged by someone_else, but for a colleague
    who names nobody, and for a project the review says they share: it read what they mean. What the owner added themselves fills in their own to-do."""
    held = set(map(int, json.loads(card['event_ids'] or '[]')))
    added = [int(i) for i in event_ids if int(i) not in held]
    read = lambda ids: db.execute('SELECT kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ids)),)).fetchall()
    if not added or any(r['kind'] == 'owner.card' for r in read(set(map(int, event_ids)))):
        return []
    customers = [stripe_customer(r) for r in read(added) if r['kind'] == 'stripe.event']
    if not customers:
        return added if someone_else(db, card, added, config, colleagues=False) and not shared_project(db, card, added, config, project) else []
    known = set().union(*(stripe_customer(r) for r in read(held) if r['kind'] == 'stripe.event'))
    same = [bool(c & known) for c in customers]
    if any(same) and not all(same):
        raise ValueError(f"Not saved yet. These Stripe messages are about several customers, and to-do {card['id']} is about one of them. "
                         'Suggest again with only the messages of its own customer, and give the others a to-do of their own.')
    return [] if all(same) else added


def words_of_old(db, card, event_ids, config, text):
    """Whether a to-do's words are still this to-do's: they name someone it is about, and nobody these messages are from
    or about. A to-do of their own with those words would name the wrong customer."""
    old, news = sides(db, card, event_ids, config)
    return (named(old.names, news.names, text) or called(old.orgs, text)) and not (named(news.names, old.names, text) or called(news.orgs, text))


def words_of_another(db, card, event_ids, config, text, open_cards):
    """The open to-do whose people these new words for this to-do are about, when they name nobody of its own: a review
    once wrote customer A's request over customer B's right to-do, from B's own message (2026-12-24). None when they name
    someone this to-do or these messages are from or about, when its messages speak of that other person too, or when
    nobody can be read from them."""
    read = lambda ids: db.execute('SELECT account_id,kind,title,body,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                  (json.dumps(sorted(ids)),)).fetchall()
    rows = read({int(i) for i in [*json.loads(card['event_ids'] or '[]'), *event_ids]})
    if any(r['kind'] == 'owner.card' for r in rows):
        return None  # the owner's own to-do: who they mean is theirs to know
    try:
        owner = graph.Owner(config, db)
        mine = Side(db, rows, owner)
        said = set(folding.words(text))
        if not mine.names or called(mine.orgs, text) or any((w := name_words(n)) and w <= said for n in mine.names):
            return None
        for other in open_cards:
            if other['id'] == card['id']:
                continue
            side = Side(db, read({int(i) for i in json.loads(other['event_ids'] or '[]')}), owner)
            of_other = lambda words: named(side.names, mine.names, words) or called(side.orgs, words)
            if not side.ids & mine.ids and not side.orgs & mine.orgs and of_other(text) and not of_other(mine.text) and not named(mine.names, side.names, text):
                return other
    except (sqlite3.Error, ValueError, TypeError):
        pass  # what can't be read refuses nothing
    return None
