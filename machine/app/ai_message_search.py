"""Connected AI search: one granted read snapshot, exact matches ahead of meaning."""
import json
import logging
import re

from machine import ai_access
from machine.ai import meetings as ai_meetings
from machine.search import attachment_passages
from machine.search import embeddings
from machine.people import follow_ups
from machine.graph import core as graph
import i18n
from machine import message_seal
from machine.search import passages
from machine.shared_graph import core as shared_graph
import timeutil
from machine import names
from machine.app import ai_connections, ai_gaps, ai_suggest
from machine.app.message_reads import day_start
from machine.kinds import KINDS
from machine.sources import android
from machine.store import coverage_spans, events
from machine.chat_stores.telegram_store import SEARCH_COVERAGE as TELEGRAM_COVERAGE

READABLE = {**follow_ups.READ_CHANNELS, **dict.fromkeys(ai_meetings.KINDS, ai_meetings.CHANNEL)}
OWN_READABLE = {**follow_ups.OWN_READ_CHANNELS, **READABLE}  # what the owner's own chats read: also Teams and iMessage
SNIPPET_CHARS, FILE_PARTS, WEAK = 300, 4, 3
FILTERS = ('person', 'from', 'to', 'participant')
ADDRESS = re.compile(r'[\w.+%-]+@[\w-]+(?:\.[\w-]+)+')
QUOTES = re.compile(r'"([^"]*)"|“([^”]*)”')
SEALED_CHAT_IDS = {'tg': 'telegram.message', 'sig': 'signal.message', 'x': 'x.dm'}
mark = ai_access.untrusted


def readable(connection):
    """The kinds this connection's messages are of: a connected AI gets those it always had."""
    return OWN_READABLE if connection.get('owner_surface') else READABLE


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
    services = {KINDS[k]['service'] for k in kinds} | (ai_gaps.MAIL if 'gmail.message' in kinds else set())
    # Calendar accounts also hold the notes added directly to their meetings.
    if ai_meetings.CHANNEL in {OWN_READABLE[k] for k in kinds}:
        services |= ai_gaps.CALENDARS
    shown = [a for a in accounts if a['id'] in ids and names.account_service(a) in services]
    if value := args.get('account'):
        key = value.strip().casefold()
        matches = [a for a in shown if a['id'].casefold() == key]
        if not matches:
            matches = [a for a in shown if (a.get('email') or '').casefold() == key]
        if not matches:
            matches = [a for a in shown if key in ai_connections.name_keys(a, accounts)]
            if len(matches) > 1:
                raise ValueError('More than one account matches. Use the account ID from list_connections.')
        if not matches:
            raise ValueError('No such account here. Choose a name or address from list_connections.')
        shown, ids = matches, {a['id'] for a in matches}
    phone = not args.get('channel') and any(a['id'] in ids and names.account_service(a) == 'android' for a in accounts)
    return sorted(ids), want, shown, phone, accounts


def person_view(row):
    view = graph.node_view(row)
    return {**view, 'identifiers': json.loads(row['info'] or '{}').get('identifiers') or ()}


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
    found = [v for v in map(person_view, rows) if v['kind'] in ('person', 'org') and app.ai_node_ok(v, want)]
    if len(found) > 1:
        options = [f"{mark(v['name'], 'messages')} ({mark(v['id'], 'messages')})" for v in found[:5]]
        raise ValueError('More than one person matches: ' + ', '.join(options) + '. Use a Graph ID.')
    if found:
        return found[0]
    if row is None and ADDRESS.fullmatch(key):
        return {'id': 'email:' + key, 'kind': 'person', 'literal': True}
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
    people = {v['id']: v for v in map(person_view, rows) if app.ai_node_ok(v, want)}
    for address in ADDRESS.findall(lower):
        row = graph.resolve(db, 'email:' + address)
        view = person_view(row) if row else None
        if view and app.ai_node_ok(view, want):
            people[view['id']] = view
        elif not view:
            people['email:' + address] = {'id': 'email:' + address, 'literal': True}
    return list(people.values())


def identities(view):
    return {i.casefold() for i in (view['id'], *view.get('identifiers', ()))}


def header_people(kind, m, owner):
    """Identities actually sending or receiving a message, using the same header readers as Graph."""
    m = graph.relayed(kind, m)
    sender = {'email:' + address for _, address in graph.addresses([m.get('from'), m.get('from_email')])}
    to = {'email:' + address for _, address in graph.addresses([graph.mail_senders.to_people(m), m.get('cc')])}
    if kind == 'intercom.conversation':
        sender.update('email:' + a for _, a in graph.addresses(m.get('contact_email')))
    elif kind in follow_ups.OWN_READ_CHANNELS and follow_ups.OWN_READ_CHANNELS[kind] != 'email':
        # Graph already knows the other person in a direct chat, or the sender in groups.
        for identifier, _, _, role in graph.touches(kind, m, owner, set()):
            (to if role == 'owner' else sender).add(identifier)
        if kind == 'slack.message' and m.get('user_id'):
            sender.add('slack:' + str(m['user_id']))
    return {i.casefold() for i in sender}, {i.casefold() for i in to}


def mail_addresses(who):
    return sorted(i[6:] for i in who if i.startswith('email:') and i[6:])


def _side_sql(name, headers):
    """One participant filter's cheap superset as fixed text, with its values as named parameters (_side_args). A display
    name or part of an address may match here; Graph parses the actual header below."""
    sql = ("(EXISTS(SELECT 1 FROM json_each(:NAME_mail) WHERE " + ' OR '.join(f'instr(lower({h}),value)>0' for h in headers) + ')'
           # Keep non-ASCII and unusual RFC address spellings for the full header parser.
           + ''.join(f" OR (:NAME_mail<>'[]' AND instr({h},'@')>0 AND ({h} GLOB '*[^ -~]*' OR {h} GLOB '*[(\\]*' "
                     f"OR {h} GLOB '* @*' OR {h} GLOB '*@ *'))" for h in headers)
           # Intercom can have a real sender (contact_email) behind a relay, both read from the opened metadata.
           + " OR (:NAME_mail<>'[]' AND e.kind='intercom.conversation')"
           # Teams keeps the address in from_email, or only with the others of a chat it was sent to
           " OR (:NAME_mail<>'[]' AND e.kind='teams.message')"
           # A group's sender or a DM's partner can be kept in the sealed part, even when the chat ID is in the clear.
           " OR e.kind IN (SELECT value FROM json_each(:NAME_sealed))"
           # Slack supplies a sender ID in every channel. In a DM, the partner can also be in its sealed name.
           " OR (:NAME_slack<>'[]' AND e.kind='slack.message' AND (json_extract(e.metadata,'$.channel_id') IS NULL "
           "OR json_extract(e.metadata,'$.channel_id') GLOB 'D*' "
           "OR lower(json_extract(e.metadata,'$.user_id')) IN (SELECT value FROM json_each(:NAME_slack))))"
           " OR (:NAME_wa<>'[]' AND e.kind='whatsapp.message' AND ((json_extract(e.metadata,'$.chat_id') GLOB '*@g.us' "
           "AND json_type(e.metadata,'$.from_me') IS NOT 'true') OR lower(substr(json_extract(e.metadata,'$.chat_id'),1,"
           "instr(json_extract(e.metadata,'$.chat_id'),'@')-1)) IN (SELECT value FROM json_each(:NAME_wa))))"
           " OR (:NAME_li<>'[]' AND e.kind='linkedin.message' AND lower(json_extract(e.metadata,'$.conversation_id')) "
           "IN (SELECT value FROM json_each(:NAME_li))))")
    return f"(:NAME_on=0 OR {sql})".replace('NAME', name)


SENDER, RECIPIENT = "json_extract(e.metadata,'$.from')", "json_extract(e.metadata,'$.to')"
SIDES = {'from': (SENDER,), 'to': (RECIPIENT,), 'participant': (SENDER, RECIPIENT), 'person': (SENDER, RECIPIENT)}
DIRECT_SQL = '(' + ' AND '.join(_side_sql(side, headers) for side, headers in SIDES.items()) + ')'
# One scoped pass, fixed text. The bounce index only covers outbound copies to currently flagged addresses. For other
# mail (:cc_kinds), the metadata is opened once, and the header parser runs only if Cc could match.
HEADERS_SQL = ('SELECT e.id,e.kind,e.metadata,' + DIRECT_SQL + ' AS direct FROM events e WHERE e.deleted=0 '
               'AND e.account_id IN (SELECT value FROM json_each(:accounts)) AND e.kind IN (SELECT value FROM json_each(:kinds)) '
               'AND e.occurred_at>=:start AND e.occurred_at<:end '
               'AND ((e.kind IN (SELECT value FROM json_each(:cc_kinds)) AND ' + _side_sql('from', (SENDER,)) + ') OR direct)')
LINKED_HEADERS_SQL = HEADERS_SQL + ' AND e.id IN (SELECT value FROM json_each(:ids))'


def _side_args(name, who):
    """who None: no such filter. An empty one matches nothing."""
    on, who = who is not None, who or ()
    prefixes = {identifier.partition(':')[0] for identifier in who}
    ids = {prefix: [i[len(prefix) + 1:] for i in who if i.startswith(prefix + ':')] for prefix in ('slack', 'wa', 'li')}
    values = {'mail': mail_addresses(who), 'sealed': [kind for prefix, kind in SEALED_CHAT_IDS.items() if prefix in prefixes], **ids}
    return {name + '_on': int(on), **{f'{name}_{k}': json.dumps(v) for k, v in values.items()}}


def participant_ids(db, accounts, kinds, days, filters, people, owner, explicit_address, only=None):
    """Search real headers, including sealed Cc. Fetch metadata only, and only when a participant was asked for."""
    if not filters and not people:
        return None, set()
    strict = {k: identities(v) for k, v in filters.items()}
    asked = set().union(*(identities(v) for v in people))
    # Names already resolved by Graph need only their linked messages. An explicit address or filter can
    # find mail whose headers have not been linked yet (including a person copied to a large list).
    linked = only
    if not filters and not explicit_address:
        links = {r[0] for r in db.execute('SELECT event_id FROM graph_events WHERE probable=0 AND node_id '
                                        'IN (SELECT value FROM json_each(?))', (json.dumps([p['id'] for p in people]),))}
        linked = links if linked is None else linked & links
    filtered, matched = set(), set()

    sealer = db.sealer

    def opened(metadata):
        return sealer.open_json_object(metadata) if sealer else events._meta(metadata)

    def consider(event_id, kind, metadata):
        sender, to = header_people(kind, metadata, owner)
        both = sender | to
        parts = {'from': sender, 'to': to, 'participant': both, 'person': both}
        if all(parts[k] & who for k, who in strict.items()):
            filtered.add(event_id)
            if both & asked:
                matched.add(event_id)

    needs = strict or {'participant': asked}
    copies = {a for side, who in needs.items() if side != 'from' for a in mail_addresses(who)}
    mail = [k for k in kinds if follow_ups.READ_CHANNELS.get(k) == 'email'] if copies else []
    start, end = days or ('', '~')
    values = {'accounts': json.dumps(accounts), 'kinds': json.dumps(list(kinds)), 'start': start, 'end': end, 'cc_kinds': json.dumps(mail)}
    for side in SIDES:
        values.update(_side_args(side, needs.get(side)))
    if linked is not None:
        values['ids'] = json.dumps(list(linked))
    cursor = db.cursor()
    cursor.row_factory = None
    for event_id, kind, value, direct in cursor.execute(HEADERS_SQL if linked is None else LINKED_HEADERS_SQL, values):
        metadata = opened(value)
        cc = metadata.get('cc')
        if direct or (cc and any(address.casefold() in copies for _, address in graph.addresses(cc))):
            consider(event_id, kind, metadata)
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


def coverage(db, accounts, phone, all_accounts, channel, readable=READABLE):
    oldest = coverage_spans.oldest(db, [a['id'] for a in accounts])
    items = []
    for account in accounts:
        service = names.account_service(account)
        at = coverage_spans.when(oldest.get(account['id']))
        channels = [c for c in dict.fromkeys(readable.values()) if service in ai_gaps.channel_services(c)]
        if service in ai_gaps.CALENDARS or any(KINDS[k]['service'] == service for k in ai_meetings.KINDS):
            channels.append(ai_meetings.CHANNEL)
        items.append({'account': ai_connections.called(account, all_accounts), 'source': names.service_name(service),
                      'channels': [c for c in channels if not channel or c == channel],
                      'since': at.astimezone(timeutil.local_tz()).date().isoformat() if at else None,
                      **({'limits': TELEGRAM_COVERAGE} if service == 'telegram' else {})})
    return {'searched': items, **({'channel': channel} if channel else {}),
            **({'phone_notifications': android.MESSAGE_SEARCH_COVERAGE} if phone else {})}


def snapshot(app, connection, args, limit, query, channel, kinds, days, quotes, settings, vector, try_meaning, scans):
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
            if ai_meetings.CHANNEL in {OWN_READABLE[k] for k in kinds}:
                only.update(ai_meetings.with_person(db, person['id'], limit=None))
        elif person:
            filters['person'] = person
        people = mentioned(app, db, want, query) if query and not quotes else []
        # The pass by meaning asks the same people the same thing seconds later: reuse the header scan while every input,
        # so also this connection's accounts and the people it may see, is the same. Access is checked on the rows below.
        asked = repr((accounts, sorted(only) if only is not None else None, sorted((k, sorted(identities(v))) for k, v in filters.items()),
                      sorted(sorted(identities(v)) for v in people), owner))
        if asked not in scans:
            scans[asked] = participant_ids(db, accounts, kinds, days, filters, people, owner, bool(ADDRESS.search(query)), only)
        narrowed, people_hits = scans[asked]
        if narrowed is not None:
            only = narrowed if only is None else only & narrowed
        if only is not None:
            people_hits &= only
        offset = args.get('offset', 0)
        end = min(offset + limit, events.RUN_SIGNAL_BUDGET)
        if offset >= end:
            raise ValueError('Narrow the search by account, participant, channel or dates.')
        order, reasons, starts, note = (ranked(app, db, accounts, kinds, days, only, visible, query, quotes,
                                              people, people_hits, end + 1, settings, vector)
                                        if accounts else ([], {}, {}, ''))
        if try_meaning and accounts and (only is None or only):
            exact = sum(reasons[i] in ('phrase', 'words', 'person') for i in order)
            if exact < end:
                # Release the read snapshot during the call. The second pass gets fresh access and privacy rules.
                return 1.5 if people and exact else 8, None
        order = order[offset:events.RUN_SIGNAL_BUDGET]
        rows = app.store.events(accounts, event_ids=order[:limit], kinds=kinds, visible=lambda _: visible, search_db=db) if order else []
        rows = {r['id']: r for r in rows}
        rows = [rows[i] for i in order[:limit] if i in rows]
        found = [{**app.ai_message(r, SNIPPET_CHARS, starts.get(r['id'])),
                  'thread': shared_graph.thread_of(r['kind'], r['metadata'], r['id']),
                  **({'match': reasons[r['id']]} if query else {})} for r in rows]
        files, carriers = email_files(db, accounts, query, kinds, days, only, visible, hidden, quotes)
        covered = coverage(db, sources, phone, labels, channel, readable(connection))
        if days:
            covered['window'] = {k: args[k] for k in ('after', 'before') if args.get(k)}
        if offset + len(order) >= events.RUN_SIGNAL_BUDGET:
            covered['candidate_limit'] = f'First {events.RUN_SIGNAL_BUDGET} results only. Narrow by dates or account for more.'
        if note and order:
            covered['weak_limit'] = WEAK
    return None, (accounts, order, note, rows, found, files, carriers, covered, person, filters)


def search(app, connection, args, limit, untrusted):
    query = ' '.join(str(args.get('query') or '').split())[:120]
    channel = args.get('channel') or None
    channels = ai_access.channels(connection)
    if channel is not None and channel not in channels:
        raise ValueError('channel is ' + ', '.join(channels))
    kinds = [k for k, c in readable(connection).items() if not channel or c == channel]
    days, quotes = dates(args), quote_parts(query)
    settings = embeddings.settings(app.config)
    try_meaning = settings and passages.fold(query) and not quotes
    timeout, result = snapshot(app, connection, args, limit, query, channel, kinds, days, quotes, settings, None, try_meaning, scans := {})
    if timeout:
        vector = None
        try:
            vector = embeddings.embed(settings, [embeddings.QUERY_PREFIX + query], timeout=timeout)[0]
        except embeddings.EmbeddingError:
            logging.getLogger('personal-assistant').info('connected AI search by meaning did not complete')
        if vector:
            embeddings.wait_for_index(app.store.connect, settings)  # before the database is held for the whole search
        _, result = snapshot(app, connection, args, limit, query, channel, kinds, days, quotes, settings, vector, False, scans)
    accounts, order, note, rows, found, files, carriers, covered, person, filters = result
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
    more = {}
    if len(order) > limit and args.get('offset', 0) + limit < events.RUN_SIGNAL_BUDGET:
        more = {'more': 'Repeat the same search with next_offset as offset.', 'next_offset': args.get('offset', 0) + limit}
    if not note and not found and not files and (person or filters):
        note = 'No readable messages match the participant filters.'
    return {**({'search_note': note} if note else {}), 'messages': found, **({'files': files} if files else {}),
            **more, **gaps, 'coverage': covered, 'note': untrusted}, app.ai_read_line(read)
