"""What the look back takes from the other parts of The Machine (machine/routines/further_leads.py): money back Admin read of, a canceled subscription that
still charges, two subscriptions side by side, a project that went quiet, a message that changes an older one. Made-up data, no model."""
import datetime as dt
import json
import unittest
from unittest import mock

import test_look_further as base
from machine.admin import papers
from machine.projects import stall, success
from machine.routines import further_leads, look_further, subscriptions
from machine.store import findings

OWNER = base.OWNER


class Leads(base.Base):
    def setUp(self):
        super().setUp()
        with self.store.connect() as db:
            for line in papers.SCHEMA:
                db.execute(line)
            subscriptions.ensure(db)

    def id(self, name):
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (name,)).fetchone()[0]

    def leads(self, begin=base.YEAR, end=base.END, accounts=('work',), side='work'):
        with self.store.connect() as db:
            return look_further.look(db, '', side, begin, end, None, OWNER, base.TODAY.isoformat(), list(accounts))['picked']

    def test_what_runs_on_stands_side_by_side_from_the_mail_alone(self):
        for name, body, day in (('a', 'Hivetask Team: €49.00 for September 2026 was charged.', '2026-09-20'), ('b', 'Votre abonnement Planneur : 39,00 € par mois.', '2026-09-25'), ('b-old', 'Votre abonnement Planneur : 39,00 € par mois.', '2026-08-25'),
                                ('shop', 'Your order of €80.00 was shipped.', '2026-09-26'), ('none', 'Your plan has a new look.', '2026-09-26')):
            self.older(name, day + 'T08:00:00+00:00', name, title='Receipt', body=body, who=f"billing@{'planneur' if name[0] == 'b' else name}.example")
            with self.store.connect() as db:
                db.execute("UPDATE events SET metadata=json_set(metadata,'$.precedence','bulk') WHERE source_id=?", (name,))
        twice = [ids for _, _, _, ids, which in self.leads(begin='2026-09-19T09:00:00+00:00') if which == 'twice']
        self.assertEqual(twice, [sorted([self.id('a'), self.id('b')])])
        self.assertEqual([x for x in self.leads() if x[4] == 'twice'], [])  # once, in the newest stretch

    def buy(self, name, *said, **row):
        """A purchase as Admin keeps it: said is (message, kind of paper, day)."""
        for n, (mail, _, day) in enumerate(said):
            self.mail(mail, day, who='shop@parcelwise.example', body=f'Message {n} about order 88120.')
        with self.store.connect() as db:
            db.execute('INSERT INTO admin_buys(id,bought_on,said) VALUES(?,?,?)', (name, said[0][2], json.dumps(
                {'supplier': name, 'papers': [{'event': self.id(m), 'role': role, 'at': day} for m, role, day in said], **row})))

    def contract(self, name, *days, side='work', **row):
        for day in days:
            self.mail(f'{name}{day}', day, who=f'billing@{name.lower()}.example', body=f'{name} charged you €12.00.')
        kept = [{'event': self.id(f'{name}{d}'), 'role': 'receipt', 'at': d} for d in days]
        with self.store.connect() as db:
            db.execute('INSERT INTO admin_contracts(id,kind,said) VALUES(?,?,?)', ('c:' + name, 'subscription', json.dumps(
                {'supplier': name, 'plan': 'Pro', 'price': '12.00', 'currency': 'EUR', 'period': 'month', 'side': side, 'papers': kept,
                 'charges': [{'on': d, 'total': '12.00', 'currency': 'EUR', 'event': e['event']} for d, e in zip(days, kept)], **row})))

    def test_money_back_is_read_with_all_of_its_order_once_it_had_time_to_come(self):
        self.buy('Parcelwise', ('o1', 'order', '2026-07-01'), ('r1', 'refund', '2026-07-20'), refunds=[{'total': '180.00', 'currency': 'EUR', 'on': '2026-07-20', 'event': 1}])
        self.buy('Nocharge', ('o2', 'order', '2026-07-02'), ('c2', 'canceled', '2026-07-21'))                # never paid
        self.buy('Early', ('o3', 'order', '2026-10-01'), ('r3', 'refund', '2026-10-08'), refunds=[{}])         # eleven days ago
        self.buy('Plain', ('o4', 'order', '2026-07-03'), paid={'on': '2026-07-03'})
        found = self.leads()
        self.assertEqual([(f[2], f[3], f[4]) for f in found], [('refund:Parcelwise', [self.id('o1'), self.id('r1')], 'refund')])
        self.assertEqual(self.leads(begin='2026-09-19T00:00:00+00:00'), [])  # not of this stretch
        self.assertEqual(self.leads(accounts=['other']), [])

    def test_a_canceled_one_that_charges_and_two_side_by_side(self):
        self.contract('Notely', '2026-07-05', '2026-08-05', '2026-09-05')
        self.contract('Scribble', '2026-08-09', '2026-09-09', '2026-10-09')
        self.contract('Inkwell', '2026-08-10', '2026-09-10', '2026-10-10')
        self.contract('Homeplay', '2026-08-11', '2026-09-11', '2026-10-11', side='personal')
        chosen = {'choice': 'canceled', 'at': '2026-08-10', 'from': '2026-08-20', 'clear': '2026-08-19', 'ends': '', 'spare': False}
        with mock.patch('machine.admin.subs.chosen', lambda db, r: chosen if r['id'] == 'c:Notely' else None):
            found = self.leads()
            charged = next(f for f in found if f[4] == 'charged')
            self.assertEqual(charged[3][-1], self.id('Notely2026-09-05'))
            twice = [f for f in found if f[4] == 'twice']
            self.assertEqual([set(f[3]) for f in twice], [{self.id('Scribble2026-10-09'), self.id('Inkwell2026-10-10')}])  # one of Personal alone is no pair
            self.assertEqual([f for f in self.leads(begin='2026-09-19T00:00:00+00:00') if f[4] == 'twice'], [])  # once, with the last stretch

    def test_a_project_quiet_for_longer_than_the_weekly_check_looks(self):
        for n, day in enumerate(('2026-06-01', '2026-06-03', '2026-06-05')):
            self.mail(f'p{n}', day, 'p', sent=n == 1)
        with self.store.connect() as db:
            stall.ensure(db)
            success.ensure(db)
        quiet = [{'pid': 7, 'name': 'Annex', 'node': 'project:7', 'days': 120, 'latest': self.id('p2')}]
        events = [{'id': self.id(f'p{n}')} for n in (2, 1, 0)]
        with mock.patch('machine.projects.stall.candidates', return_value=quiet) as asked, mock.patch('machine.graph.core.project_events', return_value=events), \
                mock.patch('timeutil.clock', return_value=dt.datetime(2026, 10, 19, 9, tzinfo=dt.timezone.utc)):
            self.assertIn(['work', further_leads.POINTS['project'], 'project:Annex', [e['id'] for e in reversed(events)], 'project'], self.leads())
            begin, until = asked.call_args.kwargs['quiet']
            self.assertEqual((begin, until[:10]), (base.YEAR, '2026-09-04'))
            asked.reset_mock()
            self.leads(begin='2026-09-19T00:00:00+00:00')
            asked.assert_not_called()

    def answer(self, lead, rows, **said):
        a = {'reason': 'changed', 'message': f"E{rows[0][0]['id']}", 'quote': 'charged you €12.00', 'due': None, 'value': 2, **said}
        return look_further.answers(json.dumps({'C1': a}), [rows], base.TODAY, (), leads={1: lead} if lead else None)

    def test_changed_is_a_reason_only_beside_another_message(self):
        for name in ('Scribble', 'Inkwell', 'Third'):
            self.contract(name, '2026-09-09')
        with self.store.connect() as db:
            rows = [(dict(r), json.loads(r['metadata'])) for r in db.execute('SELECT * FROM events ORDER BY id')]
            self.assertEqual(self.answer(None, rows[:1]), [])
            self.assertEqual(self.answer('project', rows[:1]), [])
            self.assertEqual(self.answer('twice', rows), [])  # without the other one
            found = self.answer('twice', rows, **{'with': f"E{rows[1][0]['id']}"})[0][1]
            fid = look_further.keep(db, 'work', rows, found)
            kept = db.execute('SELECT vein,text FROM findings WHERE id=?', (fid,)).fetchone()
            self.assertEqual((kept['vein'], json.loads(kept['text'])['lead']), ('twice', 'twice'))
            self.assertEqual({r[0] for r in db.execute('SELECT event_id FROM finding_events WHERE finding_id=?', (fid,))}, {rows[0][0]['id'], rows[1][0]['id']})
            said = look_further.ask([rows], base.TODAY, lambda e: False, (), {1: 'twice'})
            self.assertIn('C1 (running subscriptions', said)
            self.assertIsNotNone(findings)


if __name__ == '__main__':
    unittest.main()
