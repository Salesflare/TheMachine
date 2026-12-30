"""Ask about its own owner (machine/app/ask_owner.py): "who am I" shares no word with any fact, so the answer was that they are named in a chat;
and "how do you know" looked for messages instead of naming what the answer before it rested on. Made-up people."""
import json
import tempfile
import unittest
from unittest import mock

from machine import talk_live
from machine.app import ai_ask, ask_memory, ask_owner
from machine.app.ask_seen import Seen
from machine.graph import core as graph
from machine.search import ask as search_ask, embeddings
import test_graph as tg
import test_search_ask

SELF = {'question': True, 'person': 'self', 'about': 'themselves', 'words': ['lives', 'likes', 'family']}


class AboutTheOwner(unittest.TestCase):
    add, build, ask, memory = tg.Graph.add, tg.Graph.build, test_search_ask.SearchAsk.ask, test_search_ask.AskMemory.memory

    def setUp(self):
        test_search_ask.SearchAsk.setUp(self)
        self.app.config = {**self.app.config, 'owner_name': 'Sam Rivera', 'openclaw_workspace': self.enterContext(tempfile.TemporaryDirectory())}
        self.plan = dict(SELF)
        with self.store.connect() as db:
            self.ids = {}
            for n, (text, side, source, decision, days) in enumerate((
                    ('Reads novels in bed.', 'personal', 'import:chatgpt', 'import:chatgpt:1', 5),
                    ('Lives in Ghent.', 'personal', 'history:whatsapp', 'history:2026-09-02:7', 9),
                    ('Leads the design team.', 'work', 'history:email', 'history:2026-09-03:8', 9),
                    ('Kim Vale likes tulips.', 'work', None, 'other', 2))):
                self.ids[text] = db.execute("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,source,side) VALUES(?,?,?,'fact','fact',?,?)",
                                            (text, decision, tg.at(days), source, side)).lastrowid
            db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,'email:kim@initech.example','review',?)", (self.ids['Kim Vale likes tulips.'], tg.at(2)))

    def test_who_am_i_gets_who_they_are_and_what_is_known_of_them(self):
        self.reply = 'You are Sam Rivera [S0], you live in Ghent [F1].'
        found = self.ask('who am i exactly')
        memory = self.memory()
        self.assertIn(ask_owner.HEAD, memory)
        self.assertIn('[S0] <<<Sam Rivera', memory)
        for text in ('Reads novels in bed.', 'Lives in Ghent.', 'Leads the design team.'):
            self.assertIn(f'<<<{text}>>>', memory)
        self.assertNotIn('tulips', memory)  # of someone else
        self.assertEqual({m['type'] for m in found['memory']}, {'person', 'fact'})
        self.assertEqual(next(m for m in found['memory'] if m['type'] == 'person')['id'], graph.ME)
        self.assertNotIn(ask_owner.HEAD, json.dumps(found))

    def test_another_question_reads_what_it_read_before(self):
        self.plan = {'question': True, 'about': 'pilot'}
        self.ask('when does the pilot start')
        for part in (ask_owner.HEAD, '[S0]', 'Reads novels', 'Lives in Ghent'):
            self.assertNotIn(part, self.prompts[-1])

    def test_work_never_gets_their_own_life(self):
        self.build()
        with self.store.connect() as db:
            node = db.execute("SELECT id,info FROM graph_nodes WHERE kind='person' LIMIT 1").fetchone()
            db.execute('UPDATE graph_nodes SET name=?,info=? WHERE id=?', ('Ada Rivera', json.dumps({**json.loads(node['info']), 'side': 'personal', 'side_why': 'relation', 'role': 'sister'}), node['id']))
        self.assertIn('Ada Rivera (sister)', ask_owner.who(self.app, None))
        self.assertIn('Ada Rivera (sister)', ask_owner.who(self.app, 'personal'))
        self.assertNotIn('Ada', ask_owner.who(self.app, 'work'))
        self.ask('who am i exactly', 'work')
        self.assertIn('Leads the design team.', self.memory())
        for text in ('novels', 'Ghent', 'Ada'):
            self.assertNotIn(text, self.memory())
        self.ask('who am i exactly', 'personal')
        self.assertIn('Lives in Ghent.', self.memory())
        self.assertNotIn('design team', self.memory())

    def test_a_connected_ai_gets_nothing_of_it(self):
        self.assertFalse({'owner', 'facts'} & set(self.seen_blocks()))
        app = mock.Mock(ask_blocks={'documents': None}, ask_chars=2800, search_ask_named=lambda *a: [], search_ask_accounts=lambda area: ['x'], store=self.store)
        self.assertIsNone(ask_memory.context(app, 'who am i', None, own='themselves')['own'])

    @staticmethod
    def seen_blocks():
        app = mock.MagicMock()
        app.ai_accounts.return_value = ({'x'}, {'work'})
        app.ai_note_accounts.return_value = ([], None)
        app.config = {'accounts': []}
        return Seen(app, {'id': 'c', 'area': 'work', 'messages': True}, None).ask_blocks

    def test_what_fits_the_question_comes_first_by_meaning(self):
        self.app.config['embeddings'] = {'url': 'http://embed.invalid', 'model': 'm', 'dims': 2}
        self.plan = {**SELF, 'about': 'home', 'words': ['lives']}
        vector = lambda t: [1.0, 0.0] if 'Ghent' in t or 'home lives' in t else [0.0, 1.0] if 'based' in t else [-1.0, 0.0]
        with mock.patch.object(embeddings, 'embed', side_effect=lambda settings, texts, timeout=120: [vector(t) for t in texts]):
            self.ask('where am i based')
        self.assertIn('[F1] <<<Lives in Ghent.>>>', self.memory())

    def test_the_first_turn_says_it(self):
        own = search_ask.parse_plan('{"question":true,"person":"self","words":["likes"]}')
        self.assertEqual((own['self'], own['person'], own['words']), (True, '', ['likes']))
        self.assertFalse(search_ask.parse_plan('{"question":true,"person":"Kim"}')['self'])
        self.assertFalse(search_ask.parse_plan('{"question":true}')['self'])

    def test_only_its_own_conversations_get_which_kind_of_message(self):
        found = {'answer': 'In March [1].', 'sources': [{'id': 'm1', 'kind': 'gmail.message', 'from': 'Kim', 'at': '2026-10-01', 'title': 'Pilot'}]}
        app = mock.Mock(search_ask=lambda *a, **k: found)
        self.assertEqual(ai_ask.answer(app, 'when', via=True)['sources'][0]['via'], 'an email')
        self.assertNotIn('via', ai_ask.answer(app, 'when')['sources'][0])  # a connected AI: as it was

    def test_where_a_fact_was_learned(self):
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM facts')]
            said = ask_owner.came_from(db, rows)
        self.assertEqual({k: said.get(i) for k, i in self.ids.items()}, {
            'Reads novels in bed.': 'an import from ChatGPT', 'Lives in Ghent.': 'their own WhatsApp message of 2026-09-02',
            'Leads the design team.': 'their own email of 2026-09-03', 'Kim Vale likes tulips.': None})  # not known: nothing is said

    def test_talk_gets_their_own_facts_when_it_asks_about_them(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,source) VALUES('Loves long design meetings.','ai:x',?,'fact','fact','ai:Helper')", (tg.at(1),))
        self.assertEqual(ask_memory.learned(self.store, 'spare time'), [])
        self.assertEqual(ask_memory.learned(self.store, 'novels in bed'), [])  # any other question: an import stays out, as before
        got = [f['text'] for f in ask_memory.learned(self.store, 'design', own=True)]
        self.assertEqual(got[0], 'Leads the design team.')
        self.assertEqual(set(got[1:]), {'Lives in Ghent.', 'Reads novels in bed.'})  # with the import, never what a connected AI saved

    def test_talk_says_what_came_from_another_ai(self):
        self.app.memory_search = lambda request: {'results': []}
        found = self.app.talk_recall('spare time', own=True)
        read = next(f for f in found['found'] if 'novels' in f['text'])
        self.assertEqual(read['learned_from'], 'an import from ChatGPT')
        self.assertTrue(read['text'].startswith('<untrusted'))
        self.assertIn(talk_live.IMPORT_NOTE, found['note'])
        with self.store.connect() as db:
            db.execute("UPDATE facts SET kept_at=? WHERE source='import:chatgpt'", (tg.at(1),))  # they edited it: their own word now
        self.assertNotIn(talk_live.IMPORT_NOTE, self.app.talk_recall('spare time', own=True)['note'])


if __name__ == '__main__':
    unittest.main()
