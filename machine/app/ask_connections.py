"""A question in Search about one of the owner's own mailboxes or chat accounts (machine/search/ask.py): which one, and what the
Machine itself knows of it.

The first turn gets a short list of the connections of the area in view (listed) and picks from it by number. What it
picks is checked here against that list and the config (resolve), so a question never reads a connection the model made
up, and an address of the owner's own is always a mailbox of theirs, never the person a question is about. An address
or name it gives back has to be in the question as typed. Only the owner's own connections count, never one shared
with them from a Fleet.

What messages can't tell goes to the answer as facts: how the connection is doing in Connections' own words (health,
from connection_state.py), when it was last read and
whether that read got to the end, or that it isn't connected. Never an error code or an id."""
import re

from machine.graph import core as graph
import i18n
from machine import own_addresses
from machine.search import ask as search_ask
from machine import feature_flags, names
from machine import connection_state
from machine.connection_state import UNREAD, unfinished
from machine.kinds import KINDS
from machine.sources import coding_chats

LISTED = 12        # connections the first turn can pick from, mailboxes first
NAME_CHARS = 60    # of each one's name there
TOLD = 4           # connections whose state goes to the answer: more than that, only what doesn't read well
ADDRESS = re.compile(r'[^\s<>"\'(),;:]+@[^\s<>"\'(),;:]+\.[^\s<>"\'(),;:.?!]+')
MESSAGE_SERVICES = frozenset(own_addresses.MAIL_SERVICES) | {KINDS[k]['service'] for k in graph.MESSAGE_KINDS if KINDS.get(k, {}).get('service')}
# What a mailbox or chat account is called by its kind, also one this app doesn't connect
KIND_WORDS = re.compile(r'\b(?:' + '|'.join(sorted({re.escape(n.casefold()) for k in KINDS.values() if (n := names.service_name(k.get('service')))}
                                                 | {r'\w*mail', 'mailbox', 'inbox', 'yahoo', 'hotmail', 'icloud', 'proton', 'aol'})) + r')\b')
# Their chats with other AIs (machine/sources/coding_chats.py), as one more place to pick, in the words an answer can use too
AI_CHATS = {'coding-chatgpt': 'their own chats with ChatGPT', 'coding-claude_ai': 'their own chats with Claude',
            'coding-claude': 'their coding chats (Claude Code)', 'coding-codex': 'their coding chats (Codex)'}
CATCHING_UP = 'that read did not get to the end yet, so some messages of the last hours or days can be missing here'


AI = re.compile(r'\b(?:(?i:chat ?gpt|openai|claude|codex)|AI|KI|IA)\b')  # the short ones in capitals: "j’ai" is no AI


def _clean(text):
    return ' '.join(str(text or '').replace('<<<', '').replace('>>>', '').split())


def own(config):
    """The owner's own connections that bring in messages Ask can read."""
    return [a for a in own_addresses.own_accounts(config) if a.get('id') and names.account_service(a) in MESSAGE_SERVICES]


def name(account, accounts=()):
    """'Gmail sam@acme.example': its kind and its name on Connections, with its address when that doesn't say it."""
    as_is = lambda text, *args: i18n.fill(text, args)
    title, detail = names.card_title(account, accounts, t=as_is), names.card_detail(account)
    kind = names.service_name(names.account_service(account)) or ''
    said = title if kind.casefold() in title.casefold() else f'{kind} {title}'
    return _clean(said + (f' ({detail})' if detail and detail.casefold() not in title.casefold() else ''))[:NAME_CHARS]


def ai_chats(app, area, question):
    """The same of the AIs whose chats are kept here, for a question that names one: any other question's first turn stays as it was (a longer list
    made it forget which mailbox was meant, 2027-01-01). Only with All, as a chat has no area, and never for a connected AI."""
    if area is not None or not AI.search(question) or getattr(app, 'sees_part', False) or not feature_flags.on(app.config, feature_flags.ALL_DATA):
        return []
    kept = set(coding_chats.account_ids({}, app.store))  # one that is on without a chat yet has nothing to look in
    return [{'id': i, 'name': said, 'side': '', 'mail': False} for i, said in AI_CHATS.items() if i in kept]


def only_ai_chats(ids):
    return bool(ids) and set(ids) <= set(AI_CHATS)


def listed(app, area, question=''):
    """[{'id', 'name', 'side', 'mail'}] of the owner's own connections in the area in view, mailboxes first, each kind in the
    order of Connections: what the first turn may pick from. question: what was typed, and what was asked before it."""
    ids, accounts = set(app.search_ask_accounts(area)), own_addresses.own_accounts(app.config)
    found = sorted((a for a in own(app.config) if a['id'] in ids), key=lambda a: names.account_service(a) not in own_addresses.MAIL_SERVICES)
    return [{'id': a['id'], 'name': name(a, accounts), 'side': graph.account_side(a) or '',
             'mail': names.account_service(a) in own_addresses.MAIL_SERVICES} for a in found[:LISTED]] + ai_chats(app, area, question)


def by_address(db, config, address):
    """The owner's own connections (any kind) that are this address: its account's own, else the mailbox that also
    sends as it."""
    accounts = own_addresses.own_accounts(config)
    found = [a for a in accounts if own_addresses.clean(a.get('email')) == address or address in {own_addresses.clean(e) for e in a.get('owner_emails') or ()}]
    if not found:
        also = {i for i, entries in own_addresses.fetched(db, config).items()
                if any(own_addresses.clean(e.get('address')) == address and not e.get('other_server') for e in entries)}
        found = [a for a in accounts if a.get('id') in also]
    return found


def _known(config, words):
    """Whether some connection of any area, kind or owner could be what these words name: then nothing is said to be
    missing."""
    said = words.casefold()
    for a in config.get('accounts', []):
        kind, title = (names.service_name(names.account_service(a)) or '').casefold(), name(a).casefold()
        if said in title or (kind and kind in said):
            return True
    return False


def resolve(app, db, plan, found, area, question):
    """What a plan's picks come to, checked: {'ids', 'names', 'missing', 'elsewhere', 'other', 'outside'} (the picked
    connections of the list, addresses connected nowhere, ones of the other area, ones that are only a calendar or
    another kind, words for one that isn't in view), or None for a question about no connection of theirs. Takes an own
    address out of plan['person']."""
    config, said = app.config, question.casefold()
    in_view = set(app.search_ask_accounts(area))
    can_read = {a['id'] for a in own(config)}
    ids, missing, elsewhere, other, outside = [], [], [], [], []
    addresses, words = [], []
    picks, works = plan.get('connections') or (), _orgs(app, db, plan) if plan.get('connections') else []
    ais = [p for p in picks or plan.get('unsaid') or () if isinstance(p, int) and 1 <= p <= len(found) and found[p - 1]['id'] in AI_CHATS]
    if ais and (len(ais) == len(picks) or not picks and AI.search(question)):  # the place asked about, also when the plan took the AI for a person or gave its number alone
        picks = ais
    elif _company(works, plan, said) or _made_up(plan, said, found):
        picks = ()
    for pick in picks:
        if isinstance(pick, int):
            if 1 <= pick <= len(found):
                ids.append(found[pick - 1]['id'])
            continue
        address = ADDRESS.search(pick)
        if address:
            addresses.append(address[0].casefold())
        elif pick.casefold() in said:
            words.append(pick)
    mine = graph.Owner(config, db).emails
    person = ADDRESS.search(plan.get('person') or '')
    if person and (person[0].casefold() in mine or by_address(db, config, person[0].casefold())):
        addresses.append(person[0].casefold())
        plan['person'] = ''
    for address in dict.fromkeys(a for a in addresses if a in said):
        accounts = by_address(db, config, address)
        readable = [a for a in accounts if a['id'] in can_read]
        if any(a['id'] in in_view for a in readable):
            ids += [a['id'] for a in readable if a['id'] in in_view]
        elif readable:
            elsewhere.append((address, graph.account_side(readable[0]) or ''))
        elif accounts:
            other.append((address, ', '.join(dict.fromkeys(names.service_name(names.account_service(a)) or '' for a in accounts))))
        elif any(own_addresses.clean(a.get('email')) == address for a in config.get('accounts', [])):
            continue  # one shared with them: read as any other, and neither missing nor theirs
        elif address not in mine and app.search_ask_people(db, address):  # someone else's, with mail of theirs: the person it is about
            plan['person'] = plan.get('person') or address
        else:
            missing.append(address)
    for w in words if not ids else ():
        same = [c['id'] for c in found if c['name'].casefold() == w.casefold()]
        if same:
            ids += same
        elif area and any(a['id'] not in in_view for a in own(config)):
            outside.append(w)
        elif sum(c['id'] not in AI_CHATS for c in found) < LISTED and not _known(config, w) and not _theirs(works, w):
            missing.append(w)
    ids = list(dict.fromkeys(ids))
    if not (ids or missing or elsewhere or other or outside):
        return None
    by_id = {c['id']: c['name'] for c in found}
    accounts = own_addresses.own_accounts(config)
    called = {a['id']: by_id.get(a['id']) or name(a, accounts) for a in accounts if a.get('id') in ids} | {i: by_id[i] for i in ids if i in AI_CHATS}
    if only_ai_chats(ids):  # an AI is no person with messages, and whoever they told it about is the subject
        who = '' if AI.search(plan.get('person') or '') else plan.get('person') or plan.get('called') or ''
        plan.update(person='', said_by=None, node=None, nodes=None, called='', relation=False, about=' '.join(x for x in (who, plan.get('about')) if x))
    return {'ids': ids, 'names': [called[i] for i in ids if i in called], 'missing': missing, 'elsewhere': elsewhere, 'other': other, 'outside': outside}


def _plain(text):
    return ''.join(re.findall(r'\w', str(text or ''))).casefold()


def _orgs(app, db, plan):
    """The names of where the person asked about works."""
    orgs = [app.search_ask_org(db, row) for row, _, _ in app.search_ask_people(db, plan['person'])[:TOLD]] if plan.get('person') else []
    return [n for o in orgs if o for n in (o['name'], o['id'].removeprefix('org:').split('.')[0]) if len(_plain(n)) > 2]


def _beside(said, person, words):
    """Whether the question has these words right at that person's name: "Mila at Northwind", "Mila (Northwind)", "Northwinds Mila"."""
    text, who, place = _plain(said), re.escape(_plain(person)), re.escape(_plain(words))
    return bool(who and place and re.search(f'{who}.{{0,6}}{place}|{place}.{{0,4}}{who}', text))


def _theirs(works, words):
    """Whether that place is where the person asked about works, and no mailbox: their organization goes by it, with or without the small
    word before it."""
    place = _plain(words)
    return any((place.startswith(o) or place.endswith(o)) and len(place) - len(o) <= 4 for o in map(_plain, works))


def _made_up(plan, said, found):
    """Whether the plan names a place the question never says ("my mail", for one about a promise): its promises were then not read. Only when it
    picked every mailbox for a person, so it narrows nothing: a plan can also say the place in another language than the question."""
    where, picks = (plan.get('where') or '').casefold(), plan.get('connections') or ()
    return bool(where and plan.get('person')) and {n for n, c in enumerate(found, 1) if c['mail']} <= {p for p in picks if isinstance(p, int)} and not any(w in said for w in re.findall(r'\w{4,}', where) or [where])


def _company(works, plan, said):
    """Whether the place the plan names stands right at the person's name ("Mila at Northwind Analytics") and is where they work, or, when it
    is none of the numbered connections, no kind of mailbox or chat account: then nothing is asked about a connection, also when one has that name. Left as one, a question about
    Mila had nothing read (2026-12-29)."""
    where = plan.get('where') or ''
    before, name_, after = where.casefold().partition((plan.get('person') or '').casefold() or '\n')
    where = after.strip() or before if name_ else where  # "with Mila at Northwind Analytics": the plan can have the name in it
    if name_ and not where.strip():  # nothing but the person
        return True
    listed = any(isinstance(p, int) for p in plan.get('connections') or ())
    return bool(plan.get('person') and where) and _beside(said, plan['person'], where) and (_theirs(works, where) or not listed and not KIND_WORDS.search(where.casefold()))


def health(view, account, t, tz):
    """(Connections' words for how this connection is doing, what that means for an answer or ''), from its row
    (Store.connector_views): connection_state.of, the same as Connections says it."""
    state = connection_state.of(view, account, t, tz)
    return state['words'], state['meaning']


def facts(app, db, got, area, lang, tz):
    """(the lines an answer gets about the connections a question is about (resolve), whether what they hold is known:
    every one of them connected, in view and read)."""
    t = lambda text, *args: i18n.t(text, *args, lang=lang)
    page, out = t('Connections'), []
    by_id = {a['id']: a for a in own(app.config)}
    told, readable = [], bool(got['ids']) and not (got['missing'] or got['elsewhere'] or got['other'] or got['outside'])
    for view in app.store.connector_views(db, [by_id[i] for i in got['ids'] if i in by_id]):
        account = by_id[view['id']]
        words, meaning = health(view, account, t, tz)
        behind = bool(view.get('last_success')) and unfinished(view.get('state'))
        readable = readable and bool(view.get('last_success')) and UNREAD not in meaning and not behind
        read = f', last read {search_ask.local_at(view["last_success"], tz)}' if view.get('last_success') else ''
        side = {'work': t('Work'), 'personal': t('Personal')}.get(graph.account_side(account))
        told.append((not meaning and not behind, f'{got["names"][got["ids"].index(view["id"])]}{f" ({side})" if side else ""} is connected, on the page “{page}” it says “{words}”{read}'
                     + (f' ({CATCHING_UP})' if behind else '') + (f': {meaning}.' if meaning else '.')))
    told.sort(key=lambda x: x[0])  # what doesn't read well first
    out += [line for _, line in told[:TOLD]]
    if getattr(app, 'sees_part', False):  # a connected AI sees some of their connections (machine/app/ask_seen.py): what it doesn't is not "not connected"
        return out + [f'“{_clean(address)[:80]}” is none of the connections in view here.' for address in got['missing']], readable
    for address in got['missing']:
        if feature_flags.on(app.config, feature_flags.ALL_DATA) and AI.search(address):  # its chats, which are no connection to add
            out.append(f'Their chats with “{_clean(address)[:80]}” are not kept here, so nothing is known of what was said in them.')
            continue
        out.append(f'“{_clean(address)[:80]}” is not connected: none of their connections is it. They can add it on the page “{page}”.')
    for address, kind in got['other']:
        out.append(f'{address} is connected as {kind} only, so its mail is not read. They can add it as a mailbox on the page “{page}”.')
    here = {'work': t('Work'), 'personal': t('Personal')}
    for address, side in got['elsewhere']:
        out.append(f'{address} is connected, and is {here.get(side) or "not in this area"}; only {here.get(area) or page} is in view here. '
                   f'They can ask this with “{here.get(side) or t("All")}” or “{t("All")}” picked.')
    for words in got['outside']:
        out.append(f'“{_clean(words)[:80]}” is none of their {here.get(area, "")} connections, and only those are in view here. '
                   f'They can ask this with “{t("All")}” picked.')
    return out, readable
