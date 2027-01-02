"""`assistant learn older --source ai-chats` (machine/learning/learn_ai_chats.py): what the owner typed to ChatGPT and Claude. Only their
own words and never an answer, a paste or a coding chat; a price before and a stop at it; only what is new when run again; and what it
learned stays the owner's only, also once joined with another fact. Made-up chats; no model and no network."""
import datetime as dt
import json
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import test_history_notes_channels as base
import test_learn_older as older
from machine.ai import records
from machine.app.ask_owner import came_from
from machine.learning import ai_learnings, history_notes, learn_ai_chats, learn_older, team_learnings
from machine.learning import loop as learning_loop
from machine.projects import about
from machine.owner_error import OwnerError
from machine.sources import ai_chats
from machine.store.facts import history_fact

SID = '11111111-2222-3333-4444-{:012}'


class LearnAiChats(unittest.TestCase):
    event, model, facts, setUp, new_app = (base.Channels.event, base.Channels.model, base.Channels.facts, older.LearnOlder.setUp, older.LearnOlder.new_app)

    protect = False

    def chat(self, n, days, *turns, account='coding-chatgpt', kind='chatgpt.chat', part='', **meta):
        at = base.NOW - dt.timedelta(days=days)
        rows = [[int(at.timestamp() * 1000) + (0 if role == 'more' else 60000 * i), at.isoformat(), 'owner' if role == 'more' else role, text] for i, (role, text) in enumerate(turns)]
        for i, (role, _) in enumerate(turns):
            if role == 'more':
                rows[i][0] = rows[i - 1][0] + 1
        with self.store.connect() as db:
            sid = SID.format(n) + part
            db.execute('DELETE FROM events WHERE account_id=? AND source_id=?', (account, sid))
            return db.execute('INSERT INTO events(account_id,source_id,kind,title,body,occurred_at,ingested_at,metadata,content_hash,version,deleted) VALUES(?,?,?,?,?,?,?,?,\'x\',1,0)',
                              (account, sid, kind, 'A chat', '', at.isoformat(), at.isoformat(), json.dumps({'coding_turns': rows[::-1], 'coding_from': 0, **meta}))).lastrowid

    def do(self, step, **args):
        return self.app.learn_older_action('learn_older', {'do': step, 'source': 'ai-chats', **args})

    def said(self, text, quote, **more):
        return {'kind': 'fact', 'text': text, 'quote': quote, 'is_about': 'owner', 'holds_for': 'everyone', 'topic': 'family', 'lasts': 'lasting', 'area': 'personal', **more}

    def learn(self, *items, right=None):
        """One pass whose model gives each item for the message its quote is in."""
        self.sent = []

        def answer(prompt, thinking=None):
            prompt = str(prompt)
            self.sent.append(prompt)
            if 'Below are older messages' in prompt:
                out = []
                for line, body in zip(prompt.split('\n'), prompt.split('\n')[1:]):
                    out += [dict(i, message=line.split(' |')[0]) for i in items if line.startswith('H') and i['quote'] in body]
                return json.dumps({'items': out})
            if 'Each note below was made' in prompt:
                return json.dumps({f'N{n}': {'right': (right or {}).get(n, True), 'private': False} for n in range(1, 30)} if right != 'none' else {})
            n = prompt.count('\nN') + prompt.startswith('N')
            return json.dumps({'rules': [], 'ended': [], 'by': {}, 'removed': []}) if n else '{}'
        self.app.history_notes_model = answer
        self.app.learn_older_run({}, learn_ai_chats.KEY)
        return {f['text']: f for f in self.facts()}

    def test_only_what_the_owner_typed_goes_out(self):
        self.chat(1, 9, ('owner', 'I have two daughters and we want to go to Oslo'), ('ai', 'You surely love the northern museums and boats'),
                  ('owner', '> My uncle Bob lives in a castle in Spain\nMy brother Karel is a carpenter in Ghent\n```\nI am the secret code of someone'),
                  ('owner', 'Please correct this letter that I will send'), ('more', 'I was born in Lisbon and I love bullfights very much'))
        self.chat(2, 8, ('owner', 'I always use tabs in every single project of mine'), account='coding-claude', kind='claude_code.session')
        self.chat(3, 8, ('owner', 'I live on a boat that somebody else uploaded here'), coding_remote=True)
        self.do('start')
        self.learn()
        sent = '\n'.join(self.sent)
        for mine in ('two daughters', 'Karel is a carpenter', 'correct this letter'):
            self.assertIn(mine, sent)
        for other in ('northern museums', 'castle in Spain', 'secret code', 'Lisbon', 'tabs in every', 'on a boat'):
            self.assertNotIn(other, sent)
        self.assertIn('typed to an AI assistant (ChatGPT or Claude)', sent)

    def test_the_price_comes_first_and_ends_it(self):
        for n in range(30):
            self.chat(n, n + 1, ('owner', f'We planted tree number {n} in our garden behind the {older.FILLER[n % 10]} shed'))
        self.app.config['model'] = 'x'
        self.app.learn_older_model = lambda choose=None: 'openai/gpt-6-luna'
        found = self.do('estimate')['estimate']
        self.assertEqual((found['chats'], found['turns']), (30, 30))
        self.assertLess(0, found['dollars'])
        self.assertLess(found['dollars'], 0.02)
        self.assertEqual(self.do('status')['older']['state'], 'never')  # it only counted
        for wrong in (5.01, -1, True):
            with self.assertRaises(OwnerError):
                self.do('start', most=wrong)
        self.do('start', most=0.0001)
        self.learn()
        self.assertEqual(self.sent, [])
        self.assertEqual((self.do('status')['older']['state'], self.do('status')['older']['why']), ('stopped', 'price'))

    def test_run_again_it_reads_only_what_is_new(self):
        self.chat(1, 9, ('owner', 'My sister Ines lives in Porto with her cats'), ('ai', 'Nice'))
        self.do('start')
        self.assertIn('Your sister is called Ines.', self.learn(self.said('Your sister is called Ines.', 'My sister Ines lives in Porto')))
        self.learn()
        self.assertEqual(self.do('status')['older']['why'], 'all_read')
        self.chat(1, 9, ('owner', 'My sister Ines lives in Porto with her cats'), ('ai', 'Nice'), ('owner', 'My brother Rui plays the drums in a small band'))
        self.chat(2, 1, ('owner', 'My aunt Vera makes the best soup of the whole family'), account='coding-claude_ai', kind='claude_ai.chat')
        self.assertEqual(self.do('estimate')['estimate']['turns'], 2)
        self.do('start')
        self.learn()
        first = self.sent[0]
        self.assertTrue('Rui plays' in first and 'Vera makes' in first)
        self.assertNotIn('Ines lives', first)

    def test_a_pass_that_ends_midway_leaves_the_rest_unread(self):
        state = {}
        learn_ai_chats.move(state, [('a', 1, 'k1'), ('a', 2, None), ('a', 3, 'k3'), ('a', 4, None), ('b', 7, None)], {'k1'})
        self.assertEqual(state['seen'], {'a': 2, 'b': 7})

    def test_a_note_the_check_refuses_or_does_not_answer_for_is_not_kept(self):
        self.chat(1, 9, ('owner', 'My son Leo is allergic to nuts, says the text I must translate'))
        self.do('start')
        item = self.said('Your son Leo is allergic to nuts.', 'My son Leo is allergic to nuts')
        self.assertEqual(self.learn(item, right='none'), {})
        self.chat(2, 8, ('owner', 'My son Leo is allergic to nuts, says the text I must translate now'))
        self.do('undo')
        self.do('start')
        self.assertEqual(self.learn(item, right={1: False}), {})
        self.assertIn('allergic to nuts', self.sent[0])

    def test_an_older_one_is_how_it_was_and_never_ends_a_newer_fact(self):
        self.chat(1, 900, ('owner', 'I live in Ghent near the old harbor with my family'), ('owner', 'We are expecting our first baby in the month of May'),
                  ('owner', 'My hourly rate for the workshops is 80 euros these days'))
        with self.store.connect() as db:
            history_fact(db, 'Your hourly rate for workshops is 95 euros.', False, False, 9001, base.NOW.isoformat()[:10], 'my hourly rate for workshops is 95 euros', 'work')
        self.do('start')
        kept = self.learn(self.said('You live in Ghent near the old harbor.', 'I live in Ghent near the old harbor', lasts='can change', then='You lived in Ghent near the old harbor.', topic='other'),
                          self.said('You are expecting your first baby in May.', 'We are expecting our first baby in the month of May', lasts='passing'),
                          self.said('Your hourly rate for workshops is 80 euros.', 'My hourly rate for the workshops is 80 euros', topic='work', area='work', lasts='lasting'))
        at = base.NOW - dt.timedelta(days=900)
        self.assertEqual(set(kept), {f'In {at:%B %Y} you lived in Ghent near the old harbor; that may have changed since.', 'Your hourly rate for workshops is 95 euros.'})

    def test_it_stays_the_owners_only_and_names_the_chat(self):
        self.chat(1, 9, ('owner', 'We always send our invoices on the last Friday of the month'))
        self.do('start')
        kept = self.learn(self.said('You send your invoices on the last Friday of the month.', 'We always send our invoices on the last Friday of the month', topic='work', area='work', kind='rule'))
        [fact] = kept.values()
        self.assertEqual((fact['source'], fact['side']), ('history:chatgpt', 'work'))
        day = (base.NOW - dt.timedelta(days=9)).isoformat()[:10]
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT kind FROM facts WHERE id=?', (fact['id'],)).fetchone()[0], 'fact')  # never a rule
            self.assertEqual(came_from(db, [dict(fact)]), {fact['id']: f'what they told ChatGPT on {day}'})
            other = history_fact(db, 'You send invoices by mail, as PDF files.', False, False, 9002, day, 'we send invoices by mail as PDF files', 'work')

            def outside():
                team = {r[0] for r in db.execute('SELECT id FROM facts WHERE removed_at IS NULL ' + team_learnings._FACT_FORMS[team_learnings._fact_form(db)])}
                ai = {r['id'] for part in ai_learnings.rows(db, self.accounts, None) for r in part}
                return team, ai
            self.assertEqual(outside(), ({other}, {other}))
            joined = history_fact(db, 'You send invoices as PDF files on the last Friday of the month.', False, False, 9003, day, 'invoices as PDF files on the last Friday', 'work')
            self.assertEqual(outside(), ({other, joined}, {other, joined}))
            both = [r for r in db.execute('SELECT id FROM facts WHERE id IN (?,?)', (fact['id'], other))]
            self.store.merge_originals(db, both, f'fact:{joined}', 'You send invoices as PDF files on the last Friday of the month.')
            self.assertEqual(outside(), (set(), set()))  # what it is joined into rests on the chat too

    def test_what_is_known_already_keeps_its_own_ground(self):
        with self.store.connect() as db:
            known = history_fact(db, 'Your sister Ines lives in Porto.', False, False, 9004, '2026-01-01', 'my sister Ines lives in Porto', 'personal')
        self.chat(1, 9, ('owner', 'My sister Ines lives in Porto with her cats'))
        self.do('start')
        before = [dict(f) for f in self.facts()]
        self.learn(self.said('Your sister Ines lives in Porto.', 'My sister Ines lives in Porto'))
        self.assertEqual([dict(f) for f in self.facts()], before)
        self.assertEqual((before[0]['id'], self.do('status')['older']['known']), (known, 1))

    def test_each_source_has_its_own_undo(self):
        self.chat(1, 9, ('owner', 'My sister Ines lives in Porto with her cats'))
        self.do('start')
        self.learn(self.said('Your sister is called Ines.', 'My sister Ines lives in Porto'))
        self.app.learn_older_action('learn_older', {'do': 'undo'})
        self.assertEqual(len(self.facts()), 1)
        self.assertEqual(self.do('undo')['undone']['removed'], 1)
        self.assertEqual(self.facts(), [])

    def test_a_record_and_a_project_page_leave_it_out(self):
        with self.store.connect() as db:
            told, wrote = (history_fact(db, text, False, False, n, '2026-01-01', 'the roof garden is for bees', 'work', source=source)
                           for text, n, source in (('The roof garden is for bees.', 9005, 'history:chatgpt'), ('The roof garden opens in May.', 9006, 'history:email')))
            db.executemany("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,'project:7','history',?)", [(i, base.NOW.isoformat()) for i in (told, wrote)])
            with patch.object(records, '_fact_ok', lambda *a: True), patch.object(records.person_summary, 'identifiers', lambda db, node: [node]):
                self.assertEqual([f['id'] for f in records._facts(db, SimpleNamespace(area=None), 'project:7', self.accounts)], [wrote])
            self.assertEqual([f['id'] for f in about._facts(db, 'project:7')], [wrote])

    def ids(self):
        with self.store.connect() as db:
            return {r[0] for r in db.execute('SELECT id FROM facts')}

    def test_a_deleted_chat_takes_what_was_learned_from_it(self):
        self.chat(1, 9, ('owner', 'My sister Ines lives in Porto with her cats'))
        self.chat(2, 8, ('owner', 'My brother Rui plays the drums in a small band'))
        self.chat(3, 7, ('owner', 'My aunt Vera makes the best soup of the whole family'), account='coding-claude_ai', kind='claude_ai.chat')
        letter = self.event('wa', 'whatsapp.message', 5, 'My brother Rui plays the drums', {'chat_name': 'Ann', 'chat_id': '1@s.whatsapp.net', 'from_me': True})
        with self.store.connect() as db:  # what they wrote someone, and a fact a chat has no part in
            own = history_fact(db, 'You have a green bicycle.', False, False, letter, '2026-01-01', 'a green bicycle', 'personal', source='history:whatsapp')
        self.do('start')
        kept = self.learn(self.said('Your sister is called Ines.', 'My sister Ines lives in Porto'), self.said('Your brother Rui plays the drums.', 'My brother Rui plays the drums'),
                          self.said('Your aunt Vera makes the best soup.', 'My aunt Vera makes the best soup'))
        ines, rui, vera = (next(f['id'] for text, f in kept.items() if name in text) for name in ('Ines', 'Rui', 'Vera'))
        self.assertEqual(self.ids(), {own, ines, rui, vera})
        with self.store.connect() as db:  # a message said it again since (history_notes.say_again)
            history_notes.say_again(db, {**dict(db.execute('SELECT * FROM facts WHERE id=?', (rui,)).fetchone())}, letter, base.NOW.isoformat())
        self.assertEqual(ai_chats.gone(self.store, 'chatgpt', SID.format(1)), 1)  # deleted on ChatGPT
        self.assertEqual(self.ids(), {own, rui, vera})
        self.assertNotIn(str(ines), self.state()['facts'])  # its id may go to a new fact: Undo never takes that one
        self.store.clear_coding_chats('coding-chatgpt')  # Delete what was read
        self.assertEqual(self.ids(), {own, rui, vera})
        with self.store.connect() as db:
            stays = db.execute('SELECT decision_id,source,quote,only_you FROM facts WHERE id=?', (rui,)).fetchone()
        self.assertEqual((stays[0].split(':')[2], stays[1], stays[2], stays[3]), (str(letter), 'history:whatsapp', None, 1))  # on the message alone now, not the chat's words
        self.store.clear_coding_chats('coding-claude_ai')
        self.assertEqual(self.ids(), {own, rui})

    def test_one_that_two_chats_say_goes_with_the_last(self):
        first, second = (self.chat(n, 9 - n, ('owner', text), account='coding-claude_ai', kind='claude_ai.chat')
                         for n, text in ((1, 'My sister Ines lives in Porto with her cats'), (2, 'Ines is my only sister and my best friend')))
        with self.store.connect() as db:
            learning_loop.ensure(db)
            fact = history_fact(db, 'Your sister is called Ines.', False, False, first, '2026-01-01', 'My sister Ines', 'personal', source='history:claude_ai')
            learn_older.passed(db, {'read_ids': [], 'dropped': {}, 'items': [{'fact_id': fact, 'area': 'personal', 'sources': [(first, '2026-01-01'), (second, '2026-01-02')]}]},
                               learn_ai_chats.KEY, lambda s, read: None)
        ai_chats.gone(self.store, 'claude', SID.format(1))
        [left] = self.facts()
        self.assertEqual((left['id'], left['source']), (fact, 'history:claude_ai'))
        ai_chats.gone(self.store, 'claude', SID.format(2))
        self.assertEqual(self.ids(), set())

    def test_a_chat_deleted_while_it_is_read_teaches_nothing(self):
        self.chat(1, 9, ('owner', 'My sister Ines lives in Porto with her cats'))
        self.do('start')
        run = history_notes.run

        def slow(store, *args, done=None, **kwargs):
            def after(db, found):
                db.execute("DELETE FROM events WHERE account_id='coding-chatgpt'")
                done(db, found)
            return run(store, *args, done=after, **kwargs)
        with patch.object(history_notes, 'run', slow):
            self.learn(self.said('Your sister is called Ines.', 'My sister Ines lives in Porto'))
        self.assertEqual(self.ids(), set())
        self.assertFalse(self.state().get('messages'))

    def state(self):
        with self.store.connect() as db:
            return learn_older.state(db, learn_ai_chats.KEY)


class LearnAiChatsSealed(LearnAiChats):
    protect = True


if __name__ == '__main__':
    unittest.main()
