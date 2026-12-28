"""What changed? with a person's new job as the news (machine/routines/what_changed.py, moves): only a move LinkedIn told, next
to what that person wrote the owner before, and only when both judges find a reason in those words. Made-up people, a stand-in
model."""
import datetime as dt
import json
import re

from machine.graph import core as graph
from machine.people import crm, job_news
from machine.routines import opportunities, what_changed
from test_linkedin_catch_up import NOW, Base, at

ADA, BO = 'wa:15550001', 'wa:15550002'
REASON = 'We loved the pilot but Globex did not approve the budget, maybe another time.'
ANSWER = {'propose': True, 'value': 3, 'change': 'move', 'title': 'Write Ada Quill about the pilot again',
          'why': 'Ada Quill moved from Globex to Hooli, LinkedIn says; an earlier WhatsApp message said Globex did not approve the budget.',
          'work': 'Hi Ada, back then Globex did not approve the pilot. Is it worth another look now?'}


class ImportantChanges(Base):
    def setUp(self):
        super().setUp()
        self.prompts, self.verdict = [], lambda text, sample: self.answer(text)
        self.app.opportunity_model = self.model
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_import:wa',?)", (at(-900),))

    def message(self, body, days, mine=False, node=ADA, chat=None, account='wa', group=False):
        self.n += 1
        name = {ADA: 'Ada Quill', BO: 'Bo Tamsin'}[node]
        chat = chat or node.split(':')[1] + ('@g.us' if group else '@s.whatsapp.net')
        meta = {'chat_id': chat, 'chat_name': name, 'from': 'Me' if mine else name, 'sender_display': name, 'from_me': mine, 'message_id': f'm{self.n}', 'display_text': False}
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': f's{self.n}', 'kind': 'whatsapp.message', 'deleted': False,
                                              'occurred_at': at(-days), 'title': name, 'body': body, 'metadata': meta}], history=days > 14)
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (f's{self.n}',)).fetchone()[0]
            db.execute('INSERT OR REPLACE INTO graph_events(event_id,node_id,direct,at) VALUES(?,?,1,?)', (event, node, at(-days)))
        return event

    def talk(self, node=ADA, reason=REASON, days=200):
        said = self.message(reason, days, node=node)
        self.message('No problem at all, thanks for telling me so quickly.', days - 1, mine=True, node=node)
        return said

    def moved(self, node=ADA, days=2, route='catch_up', old='Globex', new='Hooli', title='Head of Design'):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            self.assertEqual(job_news.moved(db, node, {'title': title, 'company': new}, at(-days), route, old={'company': old} if old else None, now=at()), 'new')

    def answer(self, text, **changed):
        """What a judge says of the first pair: both sides quoted from what it was shown."""
        quotes = [{'source': f'E{n}', 'quote': body} for n, body in re.findall(r'^  E(\d+) \|[^\n]*\n  <<<(.*)>>>', text, re.M)
                  if body == REASON or ' now works at ' in body]
        return dict(ANSWER, quotes=quotes, **changed)

    def model(self, config, text):
        self.prompts.append(text)
        found = self.verdict(text, (len(self.prompts) - 1) % 2)
        out = {f'G{n}': {'propose': False} for n in re.findall(r'^G(\d+): threads', text, re.M)}
        pair = next((g for g, members in re.findall(r'^G(\d+): threads (.+)$', text, re.M) if self.reason_in(text, members)), None)
        return json.dumps({**out, **({f'G{pair}': found} if pair and found else {})})

    @staticmethod
    def reason_in(text, members):
        blocks = dict(re.findall(r'^(T\d+) \|[^\n]*\n((?:  .*\n?)+)', text, re.M))
        return any(REASON in blocks[t] for t in members.split(', '))

    def look(self, current=NOW, dry=False, most=None):
        with self.store.connect() as db:
            run_id = opportunities.begin(db)
        titles, error = self.app.opportunity_pass(run_id, current, dry=dry, revisit=True, most=most)
        self.assertIsNone(error)
        return titles

    def test_their_own_words_and_the_move_make_one_to_do(self):
        said = self.talk()
        self.message('See you at the game on Saturday with everyone from the office then.', 300)
        self.moved()
        self.assertEqual(self.look(), [ANSWER['title']])
        (todo,) = self.todos()
        self.assertEqual(json.loads(todo['event_ids']), [said])  # the move is no message: only theirs is its evidence
        self.assertTrue(todo['body'].endswith(ANSWER['work']))
        self.assertEqual(len(self.prompts), 2)  # two judges, no third look
        text = self.prompts[0]
        self.assertIn('LinkedIn news | with Ada Quill', text)
        self.assertIn('<<<Ada Quill now works at Hooli as Head of Design. Before this Ada Quill worked at Globex.>>>', text)
        self.assertIn('No problem at all', text)  # what was said right after, so a settled matter shows
        self.assertNotIn('15550001', text)
        self.assertNotIn('shipped fix', text)  # not the rule for messages
        self.prompts.clear()
        self.assertEqual(self.look(NOW + dt.timedelta(days=7)), [])
        self.assertEqual(self.prompts, [])  # told once, whatever else they wrote

    def test_both_judges_must_give_it_the_top_score(self):
        self.talk()
        self.moved()
        for verdict in (lambda text, n: self.answer(text) if n else None, lambda text, n: self.answer(text, value=3 - n),
                        lambda text, n: self.answer(text, value=2), lambda text, n: self.answer(text, change='need'),
                        lambda text, n: self.answer(text, title='Write about the pilot again', why='She moved to Hooli and Globex did not approve it.'),
                        lambda text, n: dict(self.answer(text), quotes=[{'source': 'E1', 'quote': 'we would love to buy it now'}])):
            self.prompts.clear()
            self.verdict = verdict
            with self.store.connect() as db:
                opportunities.ensure(db)
                db.execute('DELETE FROM opportunity_asked')
            self.assertEqual(self.look(), [])
            self.assertEqual(len(self.prompts), 2)

    def silent(self, **moved):
        self.moved(**moved)
        self.assertEqual(self.look(), [])
        self.assertEqual(self.prompts, [])  # not even asked

    def test_an_edited_headline_or_an_imported_list_is_not_enough(self):
        self.talk()
        self.silent(route='connections')

    def test_the_same_company_put_differently_is_no_move(self):
        self.talk()
        self.silent(new='Globex Group')

    def test_a_move_from_an_unknown_company_says_too_little(self):
        self.talk()
        with self.store.connect() as db:
            db.execute('DELETE FROM person_facts')
        self.silent(old=None)

    def test_never_when_only_they_ever_wrote(self):
        self.message(REASON, 200)
        self.silent()

    def test_never_from_a_group(self):
        self.message(REASON, 200, group=True)
        self.message('No problem at all, thanks for telling us so quickly.', 199, mine=True, group=True)
        self.silent()

    def test_never_when_they_were_in_touch_since(self):
        self.talk()
        self.message('Thanks! Yes, new job, exciting.', 1)
        self.moved()
        self.assertEqual(self.look(), [])
        self.assertFalse([p for p in self.prompts if 'LinkedIn news' in p])

    def test_never_beside_a_to_do_that_names_them(self):  # the congratulation, or LinkedIn's own mail about it
        said = self.talk()
        self.store.suggest('job_move:x', 'Congratulate Ada Quill on the new job', 'Ada Quill now works at Hooli.', [said], 'now')
        self.silent()

    def test_no_move_costs_no_question(self):
        self.talk()
        self.assertEqual(self.look(), [])
        self.assertEqual(self.prompts, [])

    def test_work_words_are_never_judged_on_the_personal_side(self):
        self.talk()
        self.moved()
        self.look()
        self.assertTrue(self.prompts)
        self.assertFalse([p for p in self.prompts if 'its owner\'s work mail' in p])

    def test_at_most_one_a_week_and_the_next_person_a_week_later(self):
        self.talk()
        self.talk(BO)
        self.moved()
        self.moved(BO, days=1, old='Initech')

        def both(config, text):
            self.prompts.append(text)
            out = {}
            for g, members in re.findall(r'^G(\d+): threads (.+)$', text, re.M):
                blocks = dict(re.findall(r'^(T\d+) \|[^\n]*\n((?:  .*\n?)+)', text, re.M))
                mine = ''.join(blocks[t] for t in members.split(', '))
                name = 'Ada Quill' if 'Ada Quill now' in mine else 'Bo Tamsin'
                quotes = [{'source': f'E{n}', 'quote': body} for n, body in re.findall(r'^  E(\d+) \|[^\n]*\n  <<<(.*)>>>', mine, re.M) if body == REASON or ' now works at ' in body]
                out[f'G{g}'] = dict(ANSWER, title=f'Write {name} about the {"pilot" if name[0] == "A" else "budget plan"} again', why=f'{name} moved, LinkedIn says; they wrote that Globex did not approve it.', quotes=quotes)
            return json.dumps(out)
        self.app.opportunity_model = both
        first = self.look()
        self.assertEqual(len(first), 1)
        second = self.look(NOW + dt.timedelta(days=7))
        self.assertEqual(len(second), 1)
        self.assertNotEqual(first, second)

    def test_the_weeks_to_dos_count_it_too(self):
        self.talk()
        self.moved()
        self.assertEqual(self.look(most=0), [])

    def test_try_it_makes_nothing(self):
        self.talk()
        self.moved()
        self.assertEqual(self.look(dry=True), [ANSWER['title']])
        self.assertEqual(self.todos(), [])

    def test_changed_or_deleted_while_judged_it_makes_nothing(self):
        self.talk()
        self.moved()

        def gone(text, sample):
            if sample:
                with self.store.connect() as db:
                    graph.delete_person(db, ADA, self.app.config, at())
            return self.answer(text)
        self.verdict = gone
        self.assertEqual(self.look(), [])
        self.assertEqual(self.todos(), [])

    def test_everyones_latest_words_are_judged_before_a_second_of_anyone(self):
        for node in (ADA, BO):
            for days in (100, 150, 200):
                self.talk(node, f'Our finance team refused budget round number {days} again sadly.', days)
        self.moved()
        self.moved(BO, days=1, old='Initech')
        with self.store.connect() as db:
            crm.ensure(db)
            found, order = what_changed.moves(db, ['wa'], 'personal', set(), set(), NOW)
        self.assertEqual(len(order), 6)
        self.assertEqual([found[new]['events'][0]['name'] for _, new in order[:4]], ['Bo Tamsin', 'Ada Quill'] * 2)
        self.assertIn('100', found[order[0][0]]['events'][0]['body'])


del Base  # its own tests run in test_linkedin_catch_up
