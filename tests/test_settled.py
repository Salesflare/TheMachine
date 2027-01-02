"""What may have ended a matter in another account (machine/routines/settled.py): what code brings beside it and what never, and that the judges have what the
small model points out. Made-up data on a sealed database, stand-ins for the models."""
import datetime as dt
import json
import unittest

import test_finding_gate as gate
import test_handled_first as handled
from machine.routines import finding_gate, settled

NOW = dt.datetime(2026, 10, 19, 9, tzinfo=dt.timezone.utc)


class Settled(gate.Judged):
    def setUp(self):
        super().setUp()
        calendar = {'id': 'cal', 'service': 'calendar', 'boundary': 'work:Example'}
        self.app.config = {'accounts': [*self.app.config['accounts'], {**handled.GMAIL, 'id': 'bank', 'email': 'bank@example.com'}, calendar, {**handled.GMAIL, 'id': 'home', 'boundary': 'personal'}]}
        self.pointed, self.seen = {}, []
        self.app.finding_reader = self.small

    def small(self, config, text):
        self.seen.append(text)
        return json.dumps(self.pointed)

    def put(self, account, name, at, body, title='Payment', who='Bank <no-reply@bank.example>', side='work', kind='gmail.message', **meta):
        row = handled.email(name, at + 'T08:00:00+00:00', thread=name, title=title, body=body, who=who)
        self.store.commit_page(account, None, [{**row, 'account_id': account, 'kind': kind, 'metadata': {**row['metadata'], **meta}}], record_sync=False, history=True)
        with self.store.connect() as db:
            db.execute('UPDATE events SET side=? WHERE source_id=?', (side, name))

    def found(self, name='bill'):
        with self.store.connect() as db:
            events = [dict(e) for e in db.execute('SELECT * FROM events WHERE source_id=?', (name,))]
            accounts = [a['id'] for a in self.app.finding_sides()['work']]
            named = dict(db.execute('SELECT id,source_id FROM events').fetchall())
            return [named[e['id']] for e, _ in settled.find(db, 'work', accounts, events, {'owner@example.com'}, NOW, finding_gate.all_of)]

    def bill(self):
        self.put('work', 'bill', '2026-08-03', 'Please pay our invoice of 1.240,00 euros this month.', title='Invoice', who='Jens Brandt <jens@brandt.example>')

    def test_money_in_another_account_is_found_in_any_way_to_write_it(self):
        self.bill()
        for name, body in (('comma', 'You sent EUR 1,240.00 to B Studio.'), ('space', 'Virement de 1 240,00 €.'), ('costs', 'Overschrijving van € 1.237,50 uitgevoerd.'), ('other', 'You sent EUR 1,900.00 to somebody.')):
            self.put('bank', name, '2026-08-20', body)
        self.put('home', 'private', '2026-08-20', 'You sent EUR 1,240.00 to Jens Brandt.', side='personal')
        self.put('home', 'unsorted', '2026-08-20', 'You sent EUR 1,240.00 to Jens Brandt.', side=None)
        self.put('bank', 'before', '2026-07-20', 'You sent EUR 1,240.00 to Jens Brandt.')
        self.assertEqual(set(self.found()), {'comma', 'space', 'costs'})

    def test_a_day_still_to_come_and_a_word_of_somebody_else(self):
        self.bill()
        self.put('cal', 'day', '2026-11-02', 'Office', title='Invoice with Jens Brandt', who='', kind='calendar.event')
        self.put('work', 'colleague', '2026-08-21', 'Jens came by, we settled the invoice.', title='', who='Lee Park <lee@example.com>')
        self.put('work', 'news', '2026-08-21', 'Nice weather in the city today.', title='', who='Lee Park <lee@example.com>')
        self.assertEqual(set(self.found()), {'day', 'colleague'})

    def test_the_judges_have_what_the_small_model_points_out(self):
        self.bill()
        self.put('bank', 'paid', '2026-08-20', 'You sent EUR 1,240.00 to B Studio.')
        fid = self.finding(self.event('bill'), quote='Please pay our invoice')
        self.pointed, self.says = {f"E{self.event('paid')}": 'ends', 'E999': 'ends'}, [{'open': False, 'because': 'solved'}]
        self.assertEqual(finding_gate.passes(self.app, fid)['reason'], 'solved')
        self.assertIn('You sent EUR 1,240.00', self.asked[0])
        self.assertIn('may have ended the matter', self.asked[0])
        self.assertEqual(len(self.seen), 1)

    def test_what_is_the_other_half_becomes_evidence(self):
        self.bill()
        self.put('bank', 'reminder', '2026-08-20', 'The invoice of Jens Brandt is still open.')
        new = self.event('reminder')
        fid = self.finding(self.event('bill'), quote='Please pay our invoice')
        self.pointed, self.says = {f'E{new}': 'part'}, [{**gate.YES, 'why': 'Jens asked for it.', 'rests': [f'E{new}']}, gate.RIGHT]
        self.assertTrue(finding_gate.passes(self.app, fid)['ok'])
        with self.store.connect() as db:
            self.assertTrue(db.execute('SELECT 1 FROM finding_events WHERE finding_id=? AND event_id=?', (fid, new)).fetchone())

    def test_no_answer_of_the_small_model_stops_nothing(self):
        self.assertIsNone(settled.answers('sorry', []))
        self.assertEqual(settled.answers('{"E1": "ends", "E2": "maybe", "E3": "part"}', [({'id': n}, {}) for n in (1, 2)]), {1: 'ends'})


if __name__ == '__main__':
    unittest.main()
