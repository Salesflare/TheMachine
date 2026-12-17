"""Message search through MCP using only a sealed fixture mailbox and test accounts."""
import json
from pathlib import Path
from unittest.mock import patch

import embeddings
import passages
import timeutil
from machine.store import coverage_spans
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

    def person(self, address, name='Pilot Contact', side='work'):
        ident = 'email:' + address
        with self.db() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,0,?)",
                       (ident, name, json.dumps({'side': side, 'identifiers': [ident], 'emails': [address]})))
        return ident

    def search(self, **args):
        error, out = self.tool(self.token, 'search_messages', **args)
        self.assertFalse(error, out)
        return out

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
