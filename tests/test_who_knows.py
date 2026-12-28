"""Who the owner knows best at an organization, who else is seen with the people there, who could introduce the owner, and which
relations hold (machine/graph/who_knows.py, flag people_known)."""
import unittest

import timeutil
from machine.graph import core as graph
import test_people_around
from test_people_around import ANN, BO, CY, OWNER

KIM, JO, OLD = 'kim@home.example', 'jo@elsewhere.example', 'olga@elsewhere.example'


class WhoKnows(unittest.TestCase):
    mail, meeting, chat, build, page, exchange = (getattr(test_people_around.PeopleAround, name) for name in ('mail', 'meeting', 'chat', 'build', 'page', 'exchange'))

    def setUp(self):
        test_people_around.PeopleAround.setUp(self)
        self.app.config = self.store.config = self.config = {**self.config, 'people_relations': None, 'people_known': True}

    def talk(self, days, who, thread, others=()):
        """They write, the owner answers."""
        self.mail(days, who, [OWNER, *others], thread=thread)
        self.mail(days, OWNER, [who, *others], thread=thread, minute=5)

    def known(self, who):
        return self.page(who)['known']

    def test_best_there_is_who_writes_both_ways_not_who_writes_most(self):
        for n in range(12):
            self.mail(3 * n, BO, [OWNER], thread=f'news{n}')  # never answered
        for n in (4, 20, 40):
            self.talk(n, ANN, f'a{n}')
        self.talk(300, CY, 'long ago')
        self.build()
        self.assertEqual([(p['name'], p['last']) for p in self.known('org:client.example')['known']], [('Ann', '2026-12-16'), ('Cy', '2026-02-23')])

    def test_a_large_meeting_is_no_contact_and_a_small_one_is(self):
        self.meeting(3, [ANN, *(f'p{n}@other.example' for n in range(12))])
        self.meeting(5, [CY])
        self.build()
        self.assertEqual([p['name'] for p in self.known('org:client.example')['known']], [CY])

    def test_a_colleague_seen_with_people_there(self):
        for n in (30, 20, 10):
            self.exchange(n, KIM, ANN, f'k{n}')
            self.talk(n, KIM, f'kim{n}')
            self.exchange(n, JO, ANN, f'j{n}')  # the owner never writes with Jo
            self.exchange(n, BO, ANN, f'b{n}')  # works there too
        self.build()
        known = self.known('org:client.example')
        self.assertEqual([(p['name'], p['days'], p['with']['name']) for p in known['through']], [('Kim', 3, 'Ann')])
        self.talk(1, ANN, 'in touch now')
        self.build()
        self.assertEqual([p['name'] for p in self.known('org:client.example')['known']], ['Ann'])
        self.assertNotIn('through', self.known('org:client.example'))

    def test_who_could_introduce_the_owner(self):
        for n in (30, 20, 10):
            self.mail(n, KIM, [ANN], cc=[OWNER], thread=f'k{n}')
            self.mail(n, ANN, [KIM], cc=[OWNER], thread=f'k{n}', minute=5)
            self.talk(n, KIM, f'kim{n}')
        self.build()
        self.assertEqual([(p['name'], p['days'], p['last']) for p in self.known(ANN)['introduce']], [('Kim', 3, '2026-12-10')])
        self.assertEqual(self.known(KIM), {})  # a colleague needs no introduction
        self.talk(1, ANN, 'now in touch')
        self.build()
        self.assertNotIn('introduce', self.known(ANN))

    def test_first_in_touch_through_a_mail(self):
        self.mail(300, CY, [OWNER], thread='the oldest')
        self.talk(200, JO, 'before')
        self.mail(100, JO, [OWNER, ANN], thread='meet')
        self.mail(99, OWNER, [ANN], thread='meet')
        self.mail(98, ANN, [OWNER], thread='meet')
        self.mail(50, OWNER, [BO], thread='own')  # the owner wrote first
        self.mail(49, BO, [OWNER], thread='own')
        self.build()
        self.assertEqual(self.known(ANN)['first_through'], {'id': 'email:' + JO, 'name': 'Jo', 'on': '2026-09-11'})
        self.assertEqual(self.known(BO), {})

    def test_a_relation_from_one_message_needs_a_second_sign(self):
        for n in (30, 20, 10):
            self.exchange(n, ANN, BO, f'a{n}')
            self.exchange(n, ANN, JO, f'j{n}')
        self.exchange(5, ANN, CY, 'once')
        self.build()
        ids = {p: 'email:' + p for p in (ANN, BO, CY, JO)}
        with self.store.connect() as db:
            for other in (BO, CY, JO):
                graph.relate(db, ids[other], ids[ANN], 'assistant of', 'review', timeutil.stamp())
        self.build()
        said = lambda: sorted(r['a_name'] for r in self.page(ANN).get('relations', []))
        self.assertEqual(said(), ['Bo'])  # one organization and seen together; Cy once, Jo elsewhere
        with self.store.connect() as db:
            graph.relate(db, ids[JO], ids[ANN], 'sister of', 'owner', timeutil.stamp())
        self.build()
        self.assertEqual(said(), ['Bo', 'Jo'])
        self.app.config = {**self.config, 'people_known': None}
        self.assertEqual(said(), ['Bo', 'Cy', 'Jo'])
        self.assertNotIn('known', self.page(ANN))

    def test_nothing_is_written_and_no_model_reads_it(self):
        self.talk(3, ANN, 'a')
        self.build()
        with self.store.connect() as db:
            before = list(db.iterdump())
        self.known(ANN), self.known('org:client.example')
        with self.store.connect() as db:
            self.assertEqual(list(db.iterdump()), before)
        self.assertNotIn('known', self.app.graph_read({'node_id': 'email:' + ANN}))


if __name__ == '__main__':
    unittest.main()
