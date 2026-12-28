"""Open between you on a record's page (machine/graph/open_items.py): only what is really open, only with or about them, a promise
and its to-do as one line, what is set aside last."""
import datetime as dt
import json
import unittest

import test_graph as made
from machine.graph import core as graph, open_items

ANN, ANN_MAIL = 'email:ann@client.com', 'Ann Example <ann@client.com>'
ME = 'Sam <sam@acme.com>'
LATER = (made.NOW + dt.timedelta(days=6)).isoformat()


class OpenItems(unittest.TestCase):
    setUp, add, build, ids = made.Graph.setUp, made.Graph.add, made.Graph.build, made.Graph.ids

    def mail(self, sender, to=ME, labels=('INBOX',), cc='', **more):
        e = made.mail(2, sender, to, labels, cc=cc, **more)
        self.add(e)
        return self.ids([e['source_id']])[0]

    def todo(self, title, event, body='Made up.', **change):
        saved = self.store.suggest('k-' + title, title, body, [event])
        with self.store.connect() as db:
            for column, value in change.items():
                db.execute(f'UPDATE suggestions SET {column}=? WHERE id=?', (value, saved['id']))
        return saved['id']

    def promise(self, event, what, direction='mine', card=None):
        self.store.owner_user_ids = set()
        self.app.action('promise', {'direction': direction, 'event_id': event, 'who': 'Ann Example', 'what': what})
        if card:
            with self.store.connect() as db:
                db.execute("UPDATE promises SET status='carded',suggestion_id=? WHERE what=?", (card, what))

    def page(self, node=ANN):
        self.build()
        found = self.app.graph_read({'node_id': node, 'lines': False})['open']
        return {k: [(x.get('what') or x['title'], x.get('back')) for x in found[k]] for k in ('you_promised', 'they_promised', 'cards') if k in found}

    def test_only_what_is_open_and_what_is_set_aside_last(self):
        ask = self.mail(ANN_MAIL)
        self.todo('Pick a color', ask, status='snoozed', snoozed_until=LATER, resume_status='pending', due='2026-10-17')
        self.todo('Answer Ann', ask)
        self.todo('Book the table', ask, handled_hint=json.dumps({'reason': 'Booked'}))
        self.todo('Send the photos', ask, status='prepared', outcome=json.dumps({'state': 'already_done'}))
        self.todo('Wait for the form', ask, status='prepared', outcome=json.dumps({'state': 'waiting', 'waiting_on': 'Ann'}))
        self.todo('Calendar clash: lunch with Ann', ask, expires_at=(made.NOW - dt.timedelta(days=1)).isoformat())
        self.assertEqual(self.page(), {'cards': [('Answer Ann', None), ('Wait for the form', None), ('Pick a color', LATER)]})

    def test_merely_on_the_message_is_not_between_you(self):
        self.mail(ANN_MAIL)
        self.mail(ME, ANN_MAIL, ('SENT',))
        bill = self.mail('Brightwave Energy <kim@brightwave.example>', cc=ANN_MAIL)
        self.todo('Pay the energy bill', bill, body='Ann is on copy.')
        self.assertEqual(self.page(), {})  # and no section
        self.todo('Ask Ann who pays the energy bill', bill)
        for days in (3, 6, 9, 12, 20):  # someone the owner is in touch with: a first name alone says who
            self.add(made.mail(days, ANN_MAIL, ME)), self.add(made.mail(days, ME, ANN_MAIL, ('SENT',)))
        self.todo('Book the dentist for Bo', self.mail('Dental Care <desk@dental.example>'))
        self.todo('Book the dentist for Ann', self.mail('Dental Care <desk@dental.example>'))  # she is on no message of it, but it is about her
        self.todo('Answer the question about the garden', self.mail(ME, ANN_MAIL, ('SENT',)))  # the owner wrote it to her
        self.assertEqual({t for t, _ in self.page()['cards']}, {'Ask Ann who pays the energy bill', 'Book the dentist for Ann', 'Answer the question about the garden'})

    def test_a_project_has_all_its_open_to_dos(self):
        bill = self.mail('Brightwave Energy <kim@brightwave.example>', cc=ANN_MAIL)
        self.store.suggest('p1', 'Pay the energy bill', 'Made up.', [bill], project='New house')
        done = self.store.suggest('p2', 'Send the contract', 'Made up.', [bill], project='New house')
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET handled_hint=? WHERE id=?', (json.dumps({'reason': 'Sent'}), done['id']))
        self.build()
        with self.store.connect() as db:
            node = db.execute("SELECT id FROM graph_nodes WHERE kind='project'").fetchone()[0]
            self.assertEqual([c['title'] for c in open_items.on_page(db, node, 'project', graph.open_between(db, node))['cards']], ['Pay the energy bill'])

    def test_a_promise_and_its_to_do_are_one_line(self):
        ask, yes = self.mail(ANN_MAIL), self.mail(ME, ANN_MAIL, ('SENT',))
        self.promise(yes, 'send the deck', card=self.todo('Send Ann the deck', ask))
        self.promise(yes, 'lend the climbing book')  # no to-do of its own, but one says the same
        self.todo('Lend Ann the climbing book', ask)
        self.promise(yes, 'bring the ladder', card=self.todo('Bring the ladder', ask, handled_hint=json.dumps({'reason': 'Brought'})))
        self.promise(yes, 'plan the walk', card=self.todo('Plan the walk', ask, status='snoozed', snoozed_until=LATER, resume_status='pending'))
        self.promise(ask, 'sign the contract', 'theirs')
        self.todo('Check the contract with the lawyer', ask)
        found = self.page()
        self.assertEqual((sorted(found['you_promised'][:2]), found['you_promised'][2:]), ([('lend the climbing book', None), ('send the deck', None)], [('plan the walk', LATER)]))
        self.assertEqual(found['they_promised'], [('sign the contract', None)])
        self.assertEqual(found['cards'], [('Check the contract with the lawyer', None)])


if __name__ == '__main__':
    unittest.main()
