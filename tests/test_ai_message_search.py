"""Message search through MCP using only a sealed fixture mailbox and test accounts."""
import json
from pathlib import Path
from unittest.mock import patch

from machine.search import attachment_passages
from machine.search import embeddings
from machine.people import follow_ups
from machine.graph import core as graph
from machine.search import passages
from machine import timeutil
from machine.app import ai_message_search as search
from machine.store import coverage_spans, events
from test_ai_access import Base, EMBED_CONFIG, a


class Search(Base):
    def setUp(self):
        super().setUp()
        self.store = self.app.store = a.Store(Path(self.temp.name) / 'sealed.sqlite', protect=True)
        _, tokens = self.signed_in('read', 'work')
        self.token = tokens['access_token']
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=1')

    def mail(self, key, title, body='', account='w', at='2026-10-03T12:00:00+00:00', kind='gmail.message', **metadata):
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': key, 'kind': kind, 'title': title, 'body': body,
                                              'occurred_at': at, 'deleted': False,
                                              'metadata': {'thread_id': key, **metadata}}], record_sync=False)
        with self.db() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (key,)).fetchone()[0]

    def person(self, address, name='Pilot Contact', side='work', aliases=()):
        ident = 'email:' + address
        with self.db() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,0,?)",
                       (ident, name, json.dumps({'side': side, 'identifiers': [ident, *aliases],
                                                'emails': [{'value': address, 'by': 'Gmail'}], 'ids': ['WhatsApp', 'LinkedIn', 'Slack']})))
        return ident

    def search(self, **args):
        error, out = self.tool(self.token, 'search_messages', **args)
        self.assertFalse(error, out)
        return out

    def thread(self, event, **args):
        error, out = self.tool(self.token, 'read_thread', id=event, **args)
        self.assertFalse(error, out)
        return out

    def test_anchor_and_both_directions_across_ties_and_the_old_window(self):
        first = self.mail('first', 'Archive', at='2025-01-01T00:00:00+00:00', thread_id='long')
        self.store.commit_page('w', {}, [
            {'account_id': 'w', 'source_id': f'part{i}', 'kind': 'gmail.message', 'title': 'Dispatch', 'body': 'x' * 800,
             'occurred_at': '2026-10-03T12:00:00+00:00', 'deleted': False, 'metadata': {'thread_id': 'long'}}
            for i in range(216)], record_sync=False)
        with self.db() as db:
            ids = [first] + [r[0] for r in db.execute("SELECT id FROM events WHERE source_id LIKE 'part%' ORDER BY id")]
        tail = self.search(query='Dispatch', offset=119, limit=10)
        self.assertEqual(len(tail['messages']), 1)
        self.assertIn('candidate_limit', tail['coverage'])
        self.assertNotIn('next_offset', tail)
        anchor = ids[10]
        start = self.thread(anchor)
        self.assertIn('200', start['coverage']['after'])
        self.assertLess(len(json.dumps(start)), 12000)
        got = [m['id'] for m in start['messages']]
        self.assertIn(anchor, got)
        for side in ('before', 'after'):
            page = start
            while side in page:
                page = self.thread(anchor, **{side: page[side]})
                batch = [m['id'] for m in page['messages']]
                self.assertFalse(set(got) & set(batch))
                got = batch + got if side == 'before' else got + batch
        self.assertEqual(got, ids)
        other = self.mail('other', 'Elsewhere')
        for args in ({'before': other}, {'before': first, 'after': first}, {'body_offset': 1, 'after': first}):
            self.assertTrue(self.tool(self.token, 'read_thread', id=anchor, **args)[0])
        self.assertEqual(self.thread(anchor)['messages'], start['messages'])

    def test_search_and_body_continuations_recheck_access(self):
        body = 'é🟢 ' * 2800 + 'end'
        event = self.mail('long', 'Cobalt', body, **{'from': 'test@example.test'})
        newest = self.mail('new', 'Cobalt', thread_id='long')
        page = self.search(query='Cobalt', limit=1)
        self.assertEqual(page['messages'][0]['id'], newest)
        hit, = self.search(query='Cobalt', limit=1, offset=page['next_offset'])['messages']
        self.assertEqual(hit['id'], event)
        parts = []
        while True:
            parts.append(hit['text'].removeprefix('<untrusted source="email">').removesuffix('</untrusted>'))
            if 'body_next_offset' not in hit:
                break
            hit, = self.thread(event, body_offset=hit['body_next_offset'])['messages']
        self.assertEqual(''.join(parts), body)
        self.assertTrue(self.tool(self.token, 'read_thread', id=event, body_offset=len(body))[0])
        self.assertIn(event, [m['id'] for m in self.thread(event)['messages']])
        self.app.config['accounts'][0]['exclude'] = [{'senders': ['test@example.test']}]
        self.assertTrue(self.tool(self.token, 'read_thread', id=newest, before=event)[0])
        self.assertTrue(self.tool(self.token, 'read_thread', id=event, body_offset=300)[0])
        self.assertEqual(self.search(query='Cobalt', limit=1, offset=1)['messages'], [])
        self.app.config['accounts'][0]['exclude'] = []
        with self.db() as db:
            db.execute("UPDATE ai_connections SET area='personal'")
        self.assertTrue(self.tool(self.token, 'read_thread', id=event, body_offset=300)[0])

    def test_phrase_and_all_words_beat_meaning_and_quotes_require_the_phrase(self):
        phrase = self.mail('phrase', 'Freight rebate', 'The rate is published.')
        words = self.mail('words', 'Freight charges', 'Rebate announced in a later notice.')
        similar = self.mail('similar', 'Shipping discount')
        hidden = self.mail('hidden', 'Freight rebate')
        with self.db() as db:
            a.shared_graph.ensure(db)
            row = db.execute('SELECT id,version FROM events WHERE id=?', (similar,)).fetchone()
            embeddings.save(db, EMBED_CONFIG, [row], [[1, 0]])
            db.execute("INSERT INTO share_threads(thread,verdict,at) VALUES('gm:hidden','sensitive',?)", (a.now(),))
        self.app.config['embeddings'] = EMBED_CONFIG
        with patch.object(embeddings, 'request', return_value=[[1, 0]]):
            result = self.search(query='freight rebate')
            self.assertEqual([(r['id'], r['match']) for r in result['messages']],
                             [(phrase, 'phrase'), (words, 'words'), (similar, 'similar meaning only')])
            out = self.search(query='"freight rebate"')
            self.assertEqual([r['id'] for r in out['messages']], [phrase])
            self.assertNotIn(str(hidden), [str(r['id']) for r in out['messages']])

    def test_unknown_words_say_so_first_and_cap_meaning_only(self):
        ids = [self.mail(str(i), 'Dispatch update') for i in range(5)]
        with self.db() as db:
            embeddings.save(db, EMBED_CONFIG, db.execute('SELECT id,version FROM events').fetchall(), [[1, 0]] * len(ids))
        self.app.config['embeddings'] = EMBED_CONFIG
        with patch.object(embeddings, 'request', return_value=[[1, 0]]):
            result = self.search(query='zirvulon')
        self.assertEqual(next(iter(result)), 'search_note')
        self.assertNotIn('more', result)
        self.assertEqual([r['match'] for r in result['messages']], ['similar meaning only'] * 3)

    def test_participant_from_to_and_local_dates_filter_before_limits(self):
        address = 'pilot@example.test'
        person = self.person(address)
        mention = self.mail('mention', 'Pilot Contact', at='2026-10-03T20:00:00+00:00')
        sent = self.mail('sender', 'Scheduling', at='2026-10-02T22:00:00+00:00', **{'from': address})
        prior = self.mail('prior', 'Scheduling', at='2026-10-02T21:59:00+00:00', **{'from': address})
        copied = self.mail('cc', 'Scheduling', at='2026-10-02T22:01:00+00:00', cc=[address])
        self.mail('personal', 'Scheduling', account='p', **{'from': address})
        # More than the old person's 100-row window, all outside the requested date range.
        with self.db() as db:
            db.executemany("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                           "VALUES('w',?,'gmail.message','2026-10-20T12:00:00+00:00','Scheduling','','{}','hash',?)",
                           [(f'newer{i}', a.now()) for i in range(105)])
            db.execute("INSERT INTO graph_events(node_id,event_id,at,probable,direct) "
                       "SELECT ?,id,occurred_at,0,1 FROM events WHERE source_id IN ('sender','cc','prior') OR source_id LIKE 'newer%'",
                       (person,))
            cursor = db.cursor()
            cursor.row_factory = None
            (metadata,) = cursor.execute('SELECT metadata FROM events WHERE id=?', (copied,)).fetchone()
            self.assertNotIn(address, metadata)
        with patch.object(timeutil, 'LOCAL_TZ', timeutil.zone('Europe/Brussels')):
            filters = {'account': self.app.config['accounts'][0]['email'], 'after': '2026-10-03', 'before': '2026-10-04', 'limit': 2}
            for who in ({'person': person}, {'participant': 'Pilot Contact'}):
                got = self.search(query='scheduling', **who, **filters)
                self.assertEqual([r['id'] for r in got['messages']], [copied, sent])
                self.assertNotIn('more', got)
            self.assertEqual([r['id'] for r in self.search(**{'from': address}, **filters)['messages']], [sent])
            self.assertEqual([r['id'] for r in self.search(to=address, **filters)['messages']], [copied])
        for query in (address, 'Pilot Contact', 'messages from Pilot Contact'):
            results = self.search(query=query)['messages']
            self.assertTrue({sent, copied, prior} <= {r['id'] for r in results if r['match'] == 'person'})
            if query == 'Pilot Contact':
                self.assertGreater([r['id'] for r in results].index(mention), [r['id'] for r in results].index(sent))

    def test_invalid_filters_answer_clearly_and_coverage_stays_in_scope(self):
        self.person('one@example.test')
        self.person('two@example.test')
        self.person('other-area@example.test', side='personal')
        for args, text in [({'account': 'missing'}, 'No such account'), ({'before': 'not a date'}, 'YYYY-MM-DD'),
                           ({'participant': 'Missing Name'}, 'Not in the Graph'), ({'to': 'Pilot Contact'}, 'More than one')]:
            error, out = self.tool(self.token, 'search_messages', **args)
            self.assertTrue(error, out)
            self.assertIn(text, out)
            self.assertNotIn('other-area', out)
        self.app.config['accounts'].append({'id': 'tg', 'service': 'telegram', 'boundary': 'work:example.test'})
        with self.db() as db:
            coverage_spans.note(db, 'tg', 'history', a.now(), 600, oldest='2026-10-02T09:00:00+00:00')
            coverage_spans.note(db, 'p', 'live', a.now(), 600, oldest='2026-10-01T09:00:00+00:00')
        self.mail('chat', 'Slack', account='tg', kind='telegram.message', chat_id='42')
        self.assertEqual(self.search(query='Slack')['messages'][0]['channel'], 'telegram')
        out = self.search(channel='telegram')
        (item,) = out['coverage']['searched']
        self.assertEqual(item['source'], 'Telegram')
        self.assertEqual(item['since'], '2026-10-02')
        self.assertIn('No bots, channels', item['limits'])
        self.assertIn('archived', item['limits'])

    def test_shared_address_selects_all_matching_mailboxes_but_not_other_connections(self):
        address = self.app.config['accounts'][0]['email']
        self.app.config['accounts'] += [{'id': i, 'service': service, 'email': address, 'boundary': 'work:example.test'}
                                        for i, service in [('second', 'gmail'), ('cal', 'calendar'), ('tasks', 'google_tasks')]]
        first = self.mail('first', 'Dispatch')
        second = self.mail('second', 'Dispatch', account='second')
        self.mail('meeting', 'Dispatch', account='cal', kind='meeting.notes')
        for args in ({}, {'channel': 'email'}):
            out = self.search(account=address.upper(), **args)
            self.assertTrue({first, second} <= {r['id'] for r in out['messages']})
            if args:
                self.assertEqual([r['id'] for r in out['messages']], [second, first])
                self.assertEqual(len(out['coverage']['searched']), 2)
        self.assertEqual([r['id'] for r in self.search(account='second', channel='email')['messages']], [second])

    def test_graph_chat_identifiers_are_case_insensitive_in_direct_and_group_chats(self):
        aliases = ('slack:u123', 'wa:15555550101', 'li:URN:LI:MSG_CONVERSATION:TEST')
        self.person('pilot@example.test', aliases=aliases)
        fixtures = {'slack': ({'user_id': 'U123', 'channel_id': 'D123', 'conversation_type': 'dm', 'channel_name': 'DM U123'},
                              {'user_id': 'U123', 'channel_id': 'G123', 'conversation_type': 'group'}),
                    'whatsapp': ({'chat_id': '15555550101@s.whatsapp.net', 'from_me': False},
                                 {'chat_id': '123@g.us', 'sender_id': '15555550101@s.whatsapp.net', 'from_me': False}),
                    'linkedin': ({'conversation_id': 'urn:li:msg_conversation:test', 'group': False},
                                 {'conversation_id': 'urn:li:msg_conversation:test', 'group': True})}
        for service, (direct, group) in fixtures.items():
            self.app.config['accounts'].append({'id': service, 'service': service, 'boundary': 'work:example.test'})
            ids = [self.mail(f'{service}{n}', 'Dispatch', account=service, kind=service + '.message',
                             **{'from': 'Pilot Contact', **data}) for n, data in enumerate((direct, group))]
            # LinkedIn supplies only a display name in a group; a direct conversation ID is not evidence there.
            self.assertEqual({r['id'] for r in self.search(participant='Pilot Contact', channel=service)['messages']},
                             set(ids[:1] if service == 'linkedin' else ids))

    def test_scoped_sql_and_sealed_headers_find_the_same_participants_as_a_full_scan(self):
        signal = '12345678-1234-1234-1234-123456789abc'
        aliases = ('slack:u123', 'wa:15555550101', 'tg:123', 'sig:' + signal, 'li:urn:li:msg_conversation:test', 'x:123')
        person = self.person('pilot@example.test', aliases=aliases)
        target = 'Pilot <PILOT@EXAMPLE.TEST>'
        fixtures = {
            'gmail.message': [{'from': target}, {'to': [{'email': 'PILOT@EXAMPLE.TEST'}]}, {'cc': [target]},
                              {'from': '"pilot@example.test" <other@example.test>'}, {'from': 'notpilot@example.test'},
                              {'from': target, 'cc': target}, {'from': 'pilot(comment)@example.test'}],
            'ms_graph.message': [{'to': target}, {'cc': target}], 'outlook.message': [{'from': target}, {'cc': target}],
            'salesflare.email': [{'from': target}, {'cc': target}],
            'intercom.conversation': [{'from': 'operator+test@intercom.io', 'contact_email': 'pilot@example.test'}],
            'slack.message': [{'user_id': 'U123', 'channel_id': 'C123'},
                              {'conversation_type': 'dm', 'channel_id': 'D123', 'channel_name': 'DM U123', 'user_id': 'U999'}],
            'whatsapp.message': [{'chat_id': '15555550101@s.whatsapp.net', 'from_me': True},
                                 {'chat_id': '123@g.us', 'sender_id': '15555550101@s.whatsapp.net'}],
            'telegram.message': [{'chat_id': '123'}, {'chat_id': '-123', 'chat_kind': 'group', 'sender_id': '123'}],
            'signal.message': [{'chat_id': signal}, {'chat_id': 'g:fixture', 'chat_kind': 'group', 'sender_id': signal}],
            'linkedin.message': [{'conversation_id': 'urn:li:msg_conversation:test'},
                                 {'conversation_id': 'urn:li:msg_conversation:group', 'group': True}],
            'x.dm': [{'sender_id': '123'}, {'sender_id': '123', 'group': True}],
        }
        self.assertEqual(set(fixtures), set(follow_ups.READ_CHANNELS))
        for kind, samples in fixtures.items():
            for n, metadata in enumerate(samples):
                self.mail(f'{kind}-{n}', 'Dispatch', kind=kind, **{**metadata, 'private': 'sealed fixture'})
        for n in range(20):
            self.mail(f'irrelevant-{n}', 'Dispatch', **{'from': 'other@example.test', 'cc': 'other@example.test'})
        self.mail('outside-account', 'Dispatch', account='p', **{'from': target})
        self.mail('outside-days', 'Dispatch', at='2026-10-02T12:00:00+00:00', **{'from': target})
        days = ('2026-10-03', '2026-10-04')
        with self.db() as db:
            owner = graph.Owner(self.app.config, db)
            view = search.find_people(self.app, db, 'work', person)
            wanted = {person, *aliases}
            expected = {'from': set(), 'to': set(), 'participant': set()}
            rows = db.execute("SELECT id,kind,metadata FROM events WHERE account_id='w' AND occurred_at>=? AND occurred_at<?", days)
            for i, kind, metadata in rows:
                sender, to = search.header_people(kind, events._meta(metadata), owner)
                for side, found in [('from', sender), ('to', to), ('participant', sender | to)]:
                    if found & wanted:
                        expected[side].add(i)
            for side in expected:
                with patch.object(db.sealer, 'open_json_object', wraps=db.sealer.open_json_object) as opened:
                    got, _ = search.participant_ids(db, ['w'], list(fixtures), days, {side: view}, [], owner, False)
                self.assertEqual(got, expected[side], side)
                skipped = ('irrelevant-', 'outside-') if side == 'from' else ('outside-',)
                self.assertFalse(any(json.loads(call.args[0])['thread_id'].startswith(skipped)
                                     for call in opened.call_args_list), side)
            got, _ = search.participant_ids(db, ['w'], list(fixtures), days, {'from': view, 'to': view}, [], owner, False)
            self.assertEqual(got, expected['from'] & expected['to'])

    def test_a_page_of_person_hits_skips_embedding_and_a_thin_page_gets_a_short_budget(self):
        person = self.person('pilot@example.test')
        sent = self.mail('sender', 'Scheduling', **{'from': 'pilot@example.test'})
        self.app.config['embeddings'] = EMBED_CONFIG.copy()
        with self.db() as db:
            db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (person, sent, a.now()))
        with patch.object(embeddings, 'embed', side_effect=embeddings.EmbeddingError('timeout')) as embed:
            self.assertEqual([r['id'] for r in self.search(query='Pilot Contact', limit=1)['messages']], [sent])
            self.assertEqual(embed.call_count, 0)
            self.assertEqual([r['id'] for r in self.search(query='Pilot Contact', limit=2)['messages']], [sent])
            self.assertEqual(embed.call_count, 1)
            self.assertEqual(embed.call_args.kwargs['timeout'], 1.5)

    def test_attachment_hits_apply_same_scope_and_hidden_parts_do_not_take_the_pool(self):
        self.app.config['accounts'][0]['exclude'] = [{'text': ['classified marker']}]
        hidden = self.mail('hidden', 'Project pricing')
        visible = self.mail('visible', 'Project pricing', **{'from': 'quotes@example.test'})
        with self.db() as db:
            passages.write(db, hidden, 'Pricing', [{'text': 'classified marker' + (' sailcloth' * 25), 'page': i + 1,
                                                    'file': 'Hidden.pdf'} for i in range(passages.POOL + 5)], self.store.sealer)
            passages.write(db, visible, 'Pricing', [{'text': 'The sailcloth price.', 'page': 1, 'file': 'Visible.pdf'}], self.store.sealer)
        for args in ({}, {'participant': 'quotes@example.test'}):
            files = self.search(query='sailcloth', **args)['files']
            self.assertEqual([p['message'] for p in files], [visible])

    def test_attachment_ranking_stops_the_join_at_the_pool_with_the_same_results(self):
        ids = [self.mail(str(n), 'Milestone') for n in range(12)]
        with self.db() as db:
            for n, i in enumerate(ids):
                passages.write(db, i, 'Milestone', [{'text': 'Sailcloth' + (' invoice' * (n + 1)), 'page': p + 1}
                                                     for p in range(100)], self.store.sealer)
            asked, terms = passages.query_terms('sailcloth', self.store.sealer)
            old_sql = ("SELECT p.event_id,p.id,p.seq,p.head,p.text,e.title,e.occurred_at,rank FROM doc_passages p "
                       "JOIN events e ON e.id=p.event_id JOIN passage_search ON passage_search.rowid=p.id "
                       "WHERE passage_search MATCH ? AND rank MATCH 'bm25(2.0,1.0)' AND e.deleted=0 "
                       "AND e.account_id IN (SELECT value FROM json_each(?)) AND e.kind IN (SELECT value FROM json_each(?)) ORDER BY rank")
            old = db.execute(old_sql, (terms[0], '["w"]', json.dumps(attachment_passages.KINDS)))
            expected = [(p['id'], score) for score, p in passages.ranked(list(old.fetchmany(passages.POOL)), asked, 'event_id')]
            statements = []
            db.set_trace_callback(statements.append)
            try:
                actual = attachment_passages.search(db, ['w'], 'sailcloth', 6)
            finally:
                db.set_trace_callback(None)
            query = next(sql for sql in statements if 'passage_search MATCH' in sql)
            plan = [r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + query)]
        self.assertEqual([(p['id'], p['score']) for p in actual], expected)
        self.assertTrue(any('CO-ROUTINE' in step for step in plan))
        self.assertFalse(any('ORDER BY' in step for step in plan))
        self.assertEqual(sum('WHERE p.id=' in sql for sql in statements), passages.POOL)
