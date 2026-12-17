"""Connected AI search: one granted read snapshot, exact matches ahead of meaning."""
import json
import logging
import re

import ai_access
import ai_meetings
import attachment_passages
import embeddings
import follow_ups
import graph
import i18n
import message_seal
import passages
import shared_graph
import timeutil
from machine import names
from machine.app import ai_connections, ai_gaps, ai_suggest
from machine.app.message_reads import day_start
from machine.kinds import KINDS
from machine.sources import android
from machine.store import coverage_spans, events
from telegram_store import SEARCH_COVERAGE as TELEGRAM_COVERAGE

READABLE = {**follow_ups.READ_CHANNELS, **dict.fromkeys(ai_meetings.KINDS, ai_meetings.CHANNEL)}
SNIPPET_CHARS, FILE_PARTS, WEAK = 300, 4, 3
FILTERS = ('person', 'from', 'to', 'participant')
ADDRESS = re.compile(r'[\w.+%-]+@[\w-]+(?:\.[\w-]+)+')
QUOTES = re.compile(r'"([^"]*)"|“([^”]*)”')
mark = ai_access.untrusted


def gate(app, db, want, owner, accounts, graph_owner=None):
    hidden = events.message_check(db, app.config, want, owner=graph_owner)
    stays = ai_meetings.check(db, hidden, owner, set(accounts))
    return hidden, lambda row: not hidden(row) and not stays(row)


def dates(args):
    for k in ('after', 'before'):
        if args.get(k) and not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', args[k]):
            raise ValueError(k + ' is a day, YYYY-MM-DD')
    after, before = (day_start(args.get(k), k) for k in ('after', 'before'))
    if after and before and after >= before:
        raise ValueError('after must be earlier than before')
    return (after or '0000', before or '9999') if after or before else None


def account_scope(app, connection, args, kinds):
    ids, want = app.ai_accounts(connection, args.get('area'))
    accounts = ai_connections.own(app, app.ai_accounts(connection)[0])
    if value := args.get('account'):
        key = value.strip().casefold()
        matches = [a for a in accounts if a['id'] in ids and (
            key in {str(a.get(k) or '').casefold() for k in ('id', 'email')} or key in ai_connections.name_keys(a, accounts))]
        if not matches:
            raise ValueError('No such account here. Choose a name or address from list_connections.')
        if len(matches) > 1:
            raise ValueError('More than one account matches. Use the account ID from list_connections.')
        ids &= {matches[0]['id']}
    services = {KINDS[k]['service'] for k in kinds} | (ai_gaps.MAIL if 'gmail.message' in kinds else set())
    shown = [a for a in accounts if a['id'] in ids and names.account_service(a) in services]
    # Calendar accounts also hold the notes added directly to their meetings.
    if ai_meetings.CHANNEL in {READABLE[k] for k in kinds}:
        shown.extend(a for a in accounts if a['id'] in ids and names.account_service(a) in ai_gaps.CALENDARS and a not in shown)
    phone = not args.get('channel') and any(a['id'] in ids and names.account_service(a) == 'android' for a in accounts)
    return sorted(ids), want, shown, phone, accounts


def find_people(app, db, want, value):
    """Exact Graph identity or name. Report ambiguities within the permitted Graph only."""
    value = ' '.join(value.split())
    key = value.casefold()
    row = graph.resolve(db, value)
    if row is None and ADDRESS.fullmatch(key):
        row = graph.resolve(db, 'email:' + key)
    if row is not None:
        rows = [row]
    else:
        ids = [i for i, name in db.execute("SELECT id,name FROM graph_nodes WHERE kind IN ('person','org')")
               if str(name or '').casefold() == key]
        rows = db.execute('SELECT * FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))
    found = [v for v in map(graph.node_view, rows) if v['kind'] in ('person', 'org') and app.ai_node_ok(v, want)]
    if len(found) > 1:
        options = [f"{mark(v['name'], 'messages')} ({mark(v['id'], 'messages')})" for v in found[:5]]
        raise ValueError('More than one person matches: ' + ', '.join(options) + '. Use a Graph ID.')
    if found:
        return found[0]
    if row is None and ADDRESS.fullmatch(key):
        return {'id': 'email:' + key, 'kind': 'person', 'emails': [key], 'literal': True}
    raise ValueError('Not in the Graph here. Use search_graph to check the name.')


def mentioned(app, db, want, query):
    """Find names in one pass over Graph names, then resolve only the matches and literal addresses."""
    lower = query.casefold()
    runs = set()
    tokens = list(re.finditer(r"[^\W_]+(?:['’-][^\W_]+)*", lower))
    for i, token in enumerate(tokens):
        for end in tokens[i + 1:]:
            runs.add(lower[token.start():end.end()])
    runs.add(lower.strip())
    ids = [i for i, name in db.execute("SELECT id,name FROM graph_nodes WHERE kind='person'")
           if str(name or '').casefold() in runs]
    rows = db.execute('SELECT * FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))
    people = {v['id']: v for v in map(graph.node_view, rows) if app.ai_node_ok(v, want)}
    for address in ADDRESS.findall(lower):
        row = graph.resolve(db, 'email:' + address)
        view = graph.node_view(row) if row else None
        if view and app.ai_node_ok(view, want):
            people[view['id']] = view
        elif not view:
            people['email:' + address] = {'id': 'email:' + address, 'emails': [address], 'literal': True}
    return list(people.values())


def identities(view):
    return {str(i).lower() for i in [view['id'], *view.get('ids', ()), *('email:' + e for e in view.get('emails', ()))]}


def header_people(kind, m, owner):
    """Identities actually sending or receiving a message, using the same header readers as Graph."""
    m = graph.relayed(kind, m)
    sender = {'email:' + address for _, address in graph.addresses([m.get('from'), m.get('from_email')])}
    to = {'email:' + address for _, address in graph.addresses([graph.mail_senders.to_people(m), m.get('cc')])}
    if kind == 'intercom.conversation':
        sender.update('email:' + a for _, a in graph.addresses(m.get('contact_email')))
    elif kind in follow_ups.READ_CHANNELS and follow_ups.READ_CHANNELS[kind] != 'email':
        # Graph already knows the other person in a direct chat, or the sender in groups.
        for identifier, _, _, role in graph.touches(kind, m, owner, set()):
            (to if role == 'owner' else sender).add(identifier)
        if kind == 'slack.message' and m.get('user_id'):
            sender.add('slack:' + str(m['user_id']))
    return sender, to


def participant_ids(db, accounts, kinds, days, filters, people, owner, explicit_address):
    """Search real headers, including sealed Cc. Fetch metadata only, and only when a participant was asked for."""
    if not filters and not people:
        return None, set()
    strict = {k: identities(v) for k, v in filters.items()}
    asked = set().union(*(identities(v) for v in people))
    # Names already resolved by Graph need only their linked messages. An explicit address or filter can
    # find mail whose headers have not been linked yet (including a person copied to a large list).
    linked = None
    if not filters and not explicit_address:
        linked = {r[0] for r in db.execute('SELECT event_id FROM graph_events WHERE probable=0 AND node_id '
                                         'IN (SELECT value FROM json_each(?))', (json.dumps([p['id'] for p in people]),))}
    scope, args = embeddings._candidate_scope(kinds, linked, days)
    candidates = db.execute('SELECT e.id,e.kind,e.metadata FROM events e WHERE e.deleted=0 '
                            'AND e.account_id IN (SELECT value FROM json_each(?))' + scope, (json.dumps(accounts), *args))
    filtered, matched = set(), set()
    for event_id, kind, metadata in candidates:
        sender, to = header_people(kind, events._meta(metadata), owner)
        both = sender | to
        parts = {'from': sender, 'to': to, 'participant': both, 'person': both}
        if all(parts[k] & who for k, who in strict.items()):
            filtered.add(event_id)
            if parts['participant'] & asked:
                matched.add(event_id)
    return filtered if strict else None, matched


def quote_parts(query):
    query_quotes = QUOTES.findall(query)
    plain = QUOTES.sub('', query)
    quotes = [a or b for a, b in query_quotes]
    if any(c in plain for c in '"“”') or any(not passages.fold(p) for p in quotes):
        raise ValueError('Put the exact phrase between two quotation marks.')
    return quotes


def ranked(app, db, accounts, kinds, days, only, visible, query, quotes, people, people_hits, limit, settings, vector):
    def lexical(row):
        return visible(row) and not ai_access.has_code(row['title'], row['body'], events._meta(row['metadata']))

    def word(match, ids=only):
        return embeddings.fts_ids(db, accounts, query, limit - len(order), kinds=kinds, only_ids=ids, days=days, visible=lexical,
                                  match=match, newest=True, skip=reasons)

    def newest(ids):
        return [r['id'] for r in app.store.events(accounts, event_ids=ids, kinds=kinds, days=days, visible=lambda _: visible,
                                                  search_db=db, limit=limit, page=True)]

    order, reasons, starts = [], {}, {}

    def add(ids, why):
        for i in ids:
            if i not in reasons:
                order.append(i)
                reasons[i] = why

    if not query:
        return newest(only), reasons, starts, ''
    match = lambda parts, join=' AND ': message_seal.match(db, parts, join)
    if quotes:
        # Multiple quoted phrases must all be present. Other words can refine the phrase search.
        extra = embeddings.search_words(QUOTES.sub('', query))
        if extra:
            add(word(match([*quotes, *extra])), 'phrase')
        if len(order) < limit:
            add(word(match(quotes)), 'phrase')
        return order[:limit], reasons, starts, '' if order else 'No readable messages contain the quoted phrase.'
    words = embeddings.search_words(query)
    if words:
        rest = ADDRESS.sub('', query.casefold())
        for person in people:
            if name := person.get('name'):
                rest = re.sub(r'(?<!\w)' + re.escape(name.casefold()) + r'(?!\w)', '', rest)
        person_only = people_hits and not (set(w.casefold() for w in embeddings.search_words(rest)) - embeddings.QUESTION_WORDS)
        if person_only:
            add(newest(people_hits), 'person')
        phrase, all_words = match([query]), match(words)
        for expression, reason in ((phrase, 'phrase'), (all_words, 'words')):
            if not expression or (reason == 'words' and expression == phrase):
                continue
            if people_hits and len(order) < limit:
                add(word(expression, people_hits), reason)
            if len(order) < limit:
                add(word(expression), reason)
    if people_hits and len(order) < limit:
        add(newest(people_hits), 'person')
    if len(order) < limit and vector:
        hits = embeddings.related(app.store.connect, settings, accounts, query=query, limit=limit, kinds=kinds, only_ids=only,
                                  days=days, query_vector=vector, visible=lambda _: visible, search_db=db, keyword_visible=lexical)
        needed = max(0, limit - len(order)) if order else WEAK
        add([i for i, _ in hits if i not in reasons][:needed], 'similar meaning only')
        starts = embeddings.starts(hits)
        # A fused hit can also match a subset of the words; check that in the same word index.
        subset = [i for i in order if reasons[i] == 'similar meaning only']
        for i in embeddings.fts_ids(db, accounts, query, len(subset), only_ids=subset, visible=lexical) if subset else ():
            reasons[i] = 'some words'
    elif not order and words:
        add(embeddings.fts_ids(db, accounts, query, min(limit, WEAK), kinds=kinds, only_ids=only, days=days,
                              visible=lexical), 'some words')
    note = ''
    if not order or all(reasons[i] in ('some words', 'similar meaning only') for i in order):
        note = ('No readable messages contain all the search words. These are weaker matches.' if order
                else 'No readable messages contain the search words.')
    return order[:limit], reasons, starts, note


def email_files(db, accounts, query, kinds, days, only, visible, hidden, quotes=()):
    """Search ranked attachment parts behind the same carrier gate and today's rules for the part itself."""
    if not accounts or not query or not set(kinds).intersection(attachment_passages.KINDS):
        return [], []

    def carrier(i):
        row = db.execute('SELECT * FROM events WHERE id=?', (i,)).fetchone()
        return dict(row) if visible(row) else None

    def part_ok(p, row):
        if quotes:
            chunks = [' ' + ' '.join(passages.fold(p[k])) + ' ' for k in ('text', 'head')]
            if any(not any(' ' + ' '.join(passages.fold(q)) + ' ' in chunk for chunk in chunks) for q in quotes):
                return False
        return not hidden({**row, 'body': p['text']}) and not ai_access.has_code(p['title'], p['text'], {})

    read = {}

    def keep(i):
        row = carrier(i)
        if row:
            read[i] = row
        return row

    parts = attachment_passages.search(db, accounts, query, FILE_PARTS, event_ids=only, days=days, carrier=keep, part_visible=part_ok)
    out = []
    for p in parts:
        name, where = attachment_passages.where(p['ref'])
        out.append({'message': p['event_id'], 'file': mark(name[:200], 'email'), **({'where': mark(where, 'email')} if where else {}),
                    'text': mark(passages.excerpt(p['text'], query, SNIPPET_CHARS), 'email')})
    carriers = [read[i] for i in dict.fromkeys(p['message'] for p in out)]
    for row in carriers:
        row['metadata'] = events._meta(row['metadata'])
    return out, carriers


def coverage(db, accounts, phone, all_accounts, channel):
    oldest = coverage_spans.oldest(db, [a['id'] for a in accounts])
    items = []
    for account in accounts:
        service = names.account_service(account)
        at = coverage_spans.when(oldest.get(account['id']))
        channels = [c for c in dict.fromkeys(READABLE.values()) if service in ai_gaps.channel_services(c)]
        if service in ai_gaps.CALENDARS or any(KINDS[k]['service'] == service for k in ai_meetings.KINDS):
            channels.append(ai_meetings.CHANNEL)
        items.append({'account': ai_connections.called(account, all_accounts), 'source': names.service_name(service),
                      'channels': [c for c in channels if not channel or c == channel],
                      'since': at.astimezone(timeutil.local_tz()).date().isoformat() if at else None,
                      **({'limits': TELEGRAM_COVERAGE} if service == 'telegram' else {})})
    return {'searched': items, **({'channel': channel} if channel else {}),
            **({'phone_notifications': android.MESSAGE_SEARCH_COVERAGE} if phone else {})}


def search(app, connection, args, limit, untrusted):
    query = ' '.join(str(args.get('query') or '').split())[:120]
    channel = args.get('channel') or None
    if channel is not None and channel not in ai_access.CHANNELS:
        raise ValueError('channel is ' + ', '.join(ai_access.CHANNELS))
    kinds = [k for k, c in READABLE.items() if not channel or c == channel]
    days, quotes = dates(args), quote_parts(query)
    accounts, _, _, _, _ = account_scope(app, connection, args, kinds)
    settings, vector = embeddings.settings(app.config), None
    if accounts and settings and passages.fold(query) and not quotes:
        try:
            vector = embeddings.embed(settings, [embeddings.QUERY_PREFIX + query], timeout=8)[0]
        except embeddings.EmbeddingError as error:
            logging.getLogger('personal-assistant').info('connected AI search by meaning: %s', error)
    with app.store.connect() as db:
        db.execute('BEGIN')
        connection.update(ai_access.held(db, connection, level='read'))
        if not connection['messages']:
            raise ai_access.Refused(ai_access.refusal('messages'), i18n.t(ai_access.REFUSED['messages']))
        accounts, want, sources, phone, labels = account_scope(app, connection, args, kinds)
        owner = graph.Owner(app.config, db)
        hidden, check = gate(app, db, want, app.owner_emails(aliases=owner.aliases),
                             app.ai_accounts(connection, args.get('area'))[0], graph_owner=owner)
        checked = {}

        def visible(row):
            i = row['id']
            if i not in checked:
                checked[i] = check(row)
            return checked[i]

        filters = {k: find_people(app, db, want, args[k]) for k in FILTERS if args.get(k)}
        if any(v['kind'] != 'person' for k, v in filters.items() if k != 'person'):
            raise ValueError('Use a person’s name, address or Graph ID for from, to or participant.')
        person = filters.pop('person', None)
        only = None
        if person and not person.get('literal'):
            only = graph.timeline(db, person['id'], only_events='messages')
            if ai_meetings.CHANNEL in {READABLE[k] for k in kinds}:
                only.update(ai_meetings.with_person(db, person['id'], limit=None))
        elif person:
            filters['person'] = person
        people = mentioned(app, db, want, query) if query and not quotes else []
        narrowed, people_hits = participant_ids(db, accounts, kinds, days, filters, people, owner, bool(ADDRESS.search(query)))
        if narrowed is not None:
            only = narrowed if only is None else only & narrowed
        if only is not None:
            people_hits &= only
        order, reasons, starts, note = (ranked(app, db, accounts, kinds, days, only, visible, query, quotes,
                                              people, people_hits, limit + 1, settings, vector)
                                        if accounts else ([], {}, {}, ''))
        rows = app.store.events(accounts, event_ids=order[:limit], kinds=kinds, visible=lambda _: visible, search_db=db) if order else []
        rows = {r['id']: r for r in rows}
        rows = [rows[i] for i in order[:limit] if i in rows]
        found = [{**app.ai_message(r, SNIPPET_CHARS, starts.get(r['id'])),
                  'thread': shared_graph.thread_of(r['kind'], r['metadata'], r['id']),
                  **({'match': reasons[r['id']]} if query else {})} for r in rows]
        files, carriers = email_files(db, accounts, query, kinds, days, only, visible, hidden, quotes)
        covered = coverage(db, sources, phone, labels, channel)
    seen = {r['id'] for r in rows}
    read = rows + [r for r in carriers if r['id'] not in seen]
    only_accounts = {r['account_id'] for r in read} if person or filters else None
    gaps = ai_access.setup_extra(app.config, ai_gaps.found, app, accounts, ai_gaps.channel_services(channel), named=bool(channel), only=only_accounts)
    gaps.update(ai_access.setup_extra(app.config, ai_suggest.missing_source, app, connection, None if found or args.get('account') else channel, args.get('area')))
    # The result describes the whole searched scope. It cannot be trimmed safely if access shrank during the scan.
    with app.store.connect() as db:
        current = ai_access.held(db, connection, level='read')
    if not current['messages']:
        raise ai_access.Refused(ai_access.refusal('messages'), i18n.t(ai_access.REFUSED['messages']))
    if current['area'] not in ('both', connection['area']):
        raise ValueError('Access changed before this reply could be sent. Search again with the current area.')
    more = {'more': 'Narrow the search by account, participant, channel or dates to see more.'} if len(order) > limit and not note else {}
    if not note and not found and not files and (person or filters):
        note = 'No readable messages match the participant filters.'
    return {**({'search_note': note} if note else {}), 'messages': found, **({'files': files} if files else {}),
            **more, **gaps, 'coverage': covered, 'note': untrusted}, app.ai_read_line(read)
