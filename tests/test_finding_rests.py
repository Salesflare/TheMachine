"""What a to-do of the look back rests on (machine/routines/finding_gate.py): the messages its judges name, and only ones they had in front of them, are part of it
with all that hangs on that: its area, what is kept out, a message that goes, what the to-do opens and the check for doubles. Made-up data on a sealed
database, stand-ins for the models."""
import datetime as dt
import json
import unittest

import test_finding_gate as gate
import test_handled_first as handled
from machine.routines import beside, finding_gate, further_leads, look_further
from machine.store import findings

NEWS = 'Sam called: the contract has to be there on September 30.'


class Rests(gate.Judged):
    def setUp(self):
        super().setUp()
        self.app.config = {'accounts': [*self.app.config['accounts'], {**handled.GMAIL, 'id': 'home', 'boundary': 'personal'}]}
        self.older('news', '2026-04-20T08:00:00+00:00', 'n1', title='A call', body=NEWS)
        self.build()
        self.news = self.event('news')

    def on(self, fid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT event_id,role FROM finding_events WHERE finding_id=?', (fid,)).fetchall())

    def passed(self, *says, **more):
        self.asked, self.says = [], list(says)
        fid = self.finding(**more)
        return fid, finding_gate.passes(self.app, fid)

    def test_either_judge_names_them_and_only_what_was_in_the_question(self):
        self.older('strange', '2026-04-21T08:00:00+00:00', 'n2', who='pat@other.example', title='Lunch', body='Nothing of it.')
        fid, out = self.passed(gate.YES, {**gate.RIGHT, 'rests': [f'E{self.news}', f"E{self.event('strange')}", 'E999', None, 7]})
        self.assertTrue(out['ok'])
        self.assertEqual(self.on(fid), {self.past: None, self.news: findings.RESTS})
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT newest_at FROM findings WHERE id=?', (fid,)).fetchone()[0][:10], '2026-04-20')

    def test_a_number_written_without_its_letter_counts(self):
        fid, _ = self.passed(gate.YES, {**gate.RIGHT, 'rests': [self.news]})
        self.assertIn(self.news, self.on(fid))

    def test_days_as_people_write_them(self):
        says = lambda text: finding_gate._days({'occurred_at': '2026-12-07T10:00:00+00:00', 'kind': 'whatsapp.message', 'title': '', 'body': text, 'metadata': '{}'})  # noqa: E731
        for text, *days in (('Hanging is on January 9, so bring them on the 8th.', (1, 8), (1, 9)), ('livre de 11 a 15 de janeiro, até dia 21', (1, 11), (1, 15), (12, 21)),
                            ('vom 3. bis 5. März', (3, 3), (3, 5)), ('du 11 au 15 janvier', (1, 11), (1, 15)), ('I need it by the 3rd', (1, 3))):
            self.assertLessEqual({('md', *d) for d in days}, says(text), text)
        self.assertEqual(says('The 2,400 euros and room 14'), {('md', 12, 7)})

    def test_the_newest_word_is_one_of_them(self):
        fid, _ = self.passed({**gate.YES, 'newest': f'E{self.news}'}, gate.RIGHT)
        self.assertIn(self.news, self.on(fid))

    def test_a_day_its_words_name_brings_the_message_of_that_day(self):
        fid, _ = self.passed({**gate.YES, 'why': 'On April 20, Sam said when it has to be there.'}, gate.RIGHT)
        self.assertIn(self.news, self.on(fid))
        self.older('second', '2026-04-20T09:00:00+00:00', 'n3', title='Something else', body='See you at the fair.')
        self.build()
        with self.store.connect() as db:
            db.execute('DELETE FROM findings')
        fid, _ = self.passed({**gate.YES, 'why': 'On April 20, Sam said when it has to be there.'}, gate.RIGHT)
        self.assertEqual(list(self.on(fid)), [self.past])  # two conversations on that day: nobody knows which

    def test_one_that_goes_takes_a_waiting_one_along_and_the_words_of_a_shown_one(self):
        for shown in (False, True):
            with self.subTest(shown=shown):
                with self.store.connect() as db:
                    db.execute('DELETE FROM findings')
                    db.execute('UPDATE events SET deleted=0 WHERE id=?', (self.news,))
                fid, _ = self.passed({**gate.YES, 'rests': [f'E{self.news}']}, gate.RIGHT)
                todo = findings.show(self.app, fid, 'rests:1') if shown else None
                with self.store.connect() as db:
                    if shown:
                        self.assertEqual(json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (todo,)).fetchone()[0]), [self.news, self.past])  # the newest opens first
                    db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.news,))
                self.assertEqual(self.state(fid) and self.state(fid)[:3], ('shown', None, False) if shown else None)

    def test_one_that_goes_while_it_is_judged_is_never_taken_in(self):
        def gone():
            with self.store.connect() as db:
                db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.news,))
            return {**gate.RIGHT, 'rests': [f'E{self.news}']}
        fid, out = self.passed(gate.YES, gone)
        self.assertEqual((out['reason'], list(self.on(fid))), ('moved', [self.past]))
        with self.store.connect() as db:
            findings.belongs(db, fid, [self.news])
        self.assertEqual(list(self.on(fid)), [self.past])

    def test_what_is_kept_out_today_or_of_the_other_area_is_neither_read_nor_taken_in(self):
        for how in ('excluded', 'personal'):
            with self.subTest(how=how):
                with self.store.connect() as db:
                    db.execute('DELETE FROM findings')
                    db.execute('UPDATE events SET side=? WHERE id=?', ('personal' if how == 'personal' else 'work', self.news))
                self.app.config['accounts'][0] = {**handled.GMAIL, **({'exclude': [{'titles': ['A call']}]} if how == 'excluded' else {})}
                fid, out = self.passed({**gate.YES, 'rests': [f'E{self.news}']}, {**gate.RIGHT, 'rests': [f'E{self.news}']})
                self.assertTrue(out['ok'])
                self.assertNotIn(NEWS, self.asked[0])
                self.assertEqual(list(self.on(fid)), [self.past])

    def test_the_other_half_the_reader_named_is_before_the_judges(self):
        self.older('far', '2026-04-01T08:00:00+00:00', 'f1', who='pat@other.example', title='Papers', body='The lawyer wants four pages.')
        with self.store.connect() as db:
            fid = findings.add(db, 'look_further', 'asked', 'work', {'title': '', 'reason': 'asked', 'with': [self.event('far')], 'quotes': [{'event_id': self.past, 'quote': 'Could you send the contract?'}]}, [self.past], 2, True)
        finding_gate.passes(self.app, fid)
        self.assertIn('The lawyer wants four pages', self.asked[0])

    def test_one_decision_asked_in_two_places_is_one_to_do(self):
        first = self.finding()
        second = self.finding(self.news, quote='the contract has to be there on September 30')
        self.says = [gate.YES, gate.RIGHT, gate.YES, {**gate.RIGHT, 'rests': [f'E{self.past}']}]
        self.assertTrue(self.app.look_further_check(first))
        self.assertEqual(list(self.on(first)), [self.past])
        self.assertTrue(self.app.look_further_check(second))  # only now it shows that they are the same
        self.assertEqual((self.state(first)[0], self.state(second)[:2]), ('waiting', ('dropped', 'has_todo')))
        self.assertIn(self.news, self.on(first))

    def test_two_matters_may_rest_on_the_same_third_message(self):
        self.older('two', '2026-04-22T08:00:00+00:00', 't2', title='The invoice', body='Could you send the invoice?')
        self.build()
        first, second = self.finding(), self.finding(self.event('two'), quote='Could you send the invoice?')
        both = {**gate.RIGHT, 'rests': [f'E{self.news}']}
        self.says = [gate.YES, both, {**gate.YES, 'why': 'Sam asked for the invoice on April 22.'}, both]
        for fid in (first, second):
            self.assertTrue(self.app.look_further_check(fid))
        self.assertEqual((self.state(first)[0], self.state(second)[0]), ('waiting', 'waiting'))
        made = {findings.show(self.app, fid, f'rests:{fid}') for fid in (first, second)}
        self.assertEqual(len(made - {None}), 2)

    def test_a_to_do_that_is_there_already_on_the_message_it_rests_on_is_the_same_one(self):
        there = self.store.suggest('there', 'Send the contract', 'Sam called about it.', [self.news])['id']
        fid, _ = self.passed({**gate.YES, 'rests': [f'E{self.news}']}, gate.RIGHT)
        self.assertEqual(findings.show(self.app, fid, 'rests:there'), there)
        self.assertEqual(self.state(fid)[:2], ('dropped', 'has_todo'))


class Kept(gate.Judged):
    """From what the small model named to a finding."""
    def chat(self, *lines):
        rows = []
        for n, (at, text) in enumerate(lines):
            self.store.commit_page('wa', None, [{'source_id': f'c{n}', 'occurred_at': at + 'T08:00:00+00:00', 'title': '', 'body': text, 'deleted': False, 'account_id': 'wa', 'kind': 'whatsapp.message',
                                                 'metadata': {'chat_id': '1@s.whatsapp.net', 'chat_name': 'Kim', 'from': 'Kim', 'sender_name': 'Kim', 'message_id': f'c{n}'}}], record_sync=False, history=True)
        with self.store.connect() as db:
            for n in range(len(lines)):
                e = dict(db.execute('SELECT * FROM events WHERE source_id=?', (f'c{n}',)).fetchone())
                rows.append((e, json.loads(e['metadata'])))
        return rows

    def keep(self, rows, event, reason='asked', **more):
        with self.store.connect() as db:
            return look_further.keep(db, 'work', rows, {'reason': reason, 'event_id': event['id'], 'quote': event['body'], 'due': None, 'value': 2, **more})

    def test_two_matters_of_one_chat_are_two_findings(self):
        rows = self.chat(('2026-08-01', 'Could you send the plan?'), ('2026-08-02', 'It is for the roof.'), ('2026-09-10', 'Who pays the painter?'))
        first, second = self.keep(rows, rows[0][0]), self.keep(rows, rows[2][0])
        self.assertTrue(first and second)
        with self.store.connect() as db:
            self.assertEqual([len(db.execute('SELECT 1 FROM finding_events WHERE finding_id=?', (f,)).fetchall()) for f in (first, second)], [2, 1])
        self.assertIsNone(self.keep(rows, rows[1][0]))  # the same talk once more

    def test_a_slip_in_an_answer_loses_nothing_else(self):
        rows = self.chat(('2026-08-01', 'Could you send the plan?'), ('2026-09-10', 'Who pays the painter?'))
        talks, good = [rows[:1], rows[1:]], '{"reason": "asked", "message": "E%d", "quote": "%s", "due": null, "value": 2, "with": ["C1"]}'
        one, two = (good % (r[0]['id'], r[0]['body']) for r in rows)
        read = lambda text: look_further.answers(text, talks, dt.date(2026, 10, 19))  # noqa: E731
        whole = read('{"C1": %s, "C2": %s}' % (one, two))
        self.assertEqual([n for n, _ in whole], [1, 2])
        self.assertEqual(whole[1][1]['with'], [rows[0][0]['id']])  # named by its conversation, in another block of the same question
        self.assertEqual(read('{"C1": {"uses": "x"}, "C2": %s}}}' % two), whole[1:])
        self.assertEqual(read('{"C1": {"reason": asked}, "C2": %s}' % two), whole[1:])
        across = '{"C1": {"reason": "%s", "message": "E%d", "quote": "%s", "value": 2, "with": ["E%d"]}}'
        self.assertEqual([(n, a['event_id'], a['with']) for n, a in read(across % ('changed', rows[1][0]['id'], rows[1][0]['body'], rows[0][0]['id']))], [(1, rows[1][0]['id'], [rows[0][0]['id']])])
        self.assertEqual(read(across % ('asked', rows[1][0]['id'], rows[1][0]['body'], rows[0][0]['id'])), [])  # that one has its own block
        self.assertEqual((read('{}'), read('```json\n{ }\n```'), read('sorry'), read('')), ([], [], None, None))

    def test_two_receipts_side_by_side_give_way_to_what_says_more(self):
        self.older('r1', '2026-09-20T08:00:00+00:00', 'r1', who='billing@one.example', body='One: 9 euros for September 2026.')
        self.older('r2', '2026-09-21T08:00:00+00:00', 'r2', who='billing@two.example', body='Two: 8 euros for September 2026.')
        with self.store.connect() as db:
            rows = [(dict(db.execute('SELECT * FROM events WHERE source_id=?', (n,)).fetchone()), {}) for n in ('r1', 'r2')]
        pair = self.keep(rows, rows[0][0], 'changed', lead='twice', **{'with': [rows[1][0]['id']]})
        alone = self.keep(rows[:1], rows[0][0], 'changed')
        self.assertTrue(pair and alone)
        self.assertIsNone(self.state(pair))

    def test_what_somebody_says_of_a_company_stands_beside_its_receipt_and_the_other_way_round(self):
        self.older('bill', '2026-09-20T08:00:00+00:00', 'b', who='billing@planwise.example', title='Receipt', body='Charged 54 kr for September 2026.')
        self.older('said', '2026-08-20T08:00:00+00:00', 's', who='kim@elsewhere.example', title='Tools', body='By the way, nobody is on Planwise any longer.')
        self.older('bill2', '2026-09-21T08:00:00+00:00', 'b2', who='billing@planwise.example', title='Planwise receipt', body='Planwise: 54 kr for October 2026.')
        self.build()
        with self.store.connect() as db:
            ids = {n: dict(db.execute('SELECT * FROM events WHERE source_id=?', (n,)).fetchone()) for n in ('bill', 'said', 'bill2')}
            find = lambda n: {e['id'] for e, _ in beside.find(db, 'work', ['work'], [ids[n]], finding_gate.all_of)}  # noqa: E731
            self.assertIn(ids['said']['id'], find('bill'))
            self.assertIn(ids['bill2']['id'], find('said'))

    def test_a_company_of_more_words_than_its_address_has(self):
        for name, day, who, body in (('stop', '01', 'Cine en Casa Ayuda <ayuda@cineencasa.example>', 'Hola Sam: tu baja ya figura. No hay nada que hacer.'), ('pay', '20', 'Cine en Casa <recibos@cineencasa.example>', 'Cine en Casa: 15,99 €.')):
            row = handled.email(name, f'2026-09-{day}T08:00:00+00:00', thread=name, title='Aviso', body=body)
            row['metadata']['from'] = who
            self.store.commit_page('work', None, [row], record_sync=False, history=True)
        self.build()
        with self.store.connect() as db:
            ids = {n: dict(db.execute('SELECT * FROM events WHERE source_id=?', (n,)).fetchone()) for n in ('stop', 'pay')}
            self.assertEqual([e['id'] for e, _ in beside.find(db, 'work', ['work'], [ids['stop']], finding_gate.all_of)], [ids['pay']['id']])

    def test_what_somebody_else_asks_about_the_same_goes_with_it_and_another_matter_does_not(self):
        rows = self.chat(('2026-08-01', 'The dry dock of Southyard is taken.'))
        for n, (body, same) in enumerate((('Southyard here, the dry dock came free. Do you take it?', True), ('Could you send the invoice?', False))):
            self.older(f'b{n}', '2026-10-10T08:00:00+00:00', f'b{n}', who='pat@other.example', body=body)
            with self.store.connect() as db:
                e = dict(db.execute('SELECT * FROM events WHERE source_id=?', (f'b{n}',)).fetchone())
            said = look_further.answers(json.dumps({'C1': {'reason': 'asked', 'message': f"E{e['id']}", 'quote': body, 'value': 2}}), [rows], dt.date(2026, 10, 19), beside={1: [(e, json.loads(e['metadata']))]})
            self.assertEqual([(a['reason'], a['with']) for _, a in said], [('changed', [rows[0][0]['id']])] if same else [])

    def test_money_in_other_currencies_is_money(self):
        for text in ('45 kr dragna', '2 400 kr', '59 zł', '300 Kč', 'CHF 12', '₹99', '1 990 Ft'):
            self.assertTrue(look_further.AMOUNT.search(text), text)
        for text in ('24 krabben', 'chapter 4 left', '3 ronda'):
            self.assertFalse(look_further.AMOUNT.search(text), text)
        self.assertIn('twice', further_leads.TOLD)


if __name__ == '__main__':
    unittest.main()
