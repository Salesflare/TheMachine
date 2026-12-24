"""The owner's own addresses (machine/own_addresses.py): found from the connected sources, never a shared one, and used
wherever the owner is told apart from other people."""
import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from machine.sources import ms_graph
from machine import own_addresses as oa
import test_graph as tg
import machine.sources.calendar as machine_sources_calendar
import machine.store.review as machine_store_review
from test_shared_connectors import shared_as
import threading

graph = tg.graph

NOW = tg.NOW.isoformat()
CONFIG = {'accounts': [
    {'id': 'work-mail', 'service': 'gmail', 'transport': 'gog', 'email': 'sam@acme.test'},
    {'id': 'side-mail', 'service': 'gmail', 'transport': 'gog', 'email': 'sam.lee@sideco.test'},
    {'id': 'work-cal', 'service': 'calendar', 'transport': 'gog', 'email': 'sam@acme.test', 'calendar_id': 'primary'},
    # A calendar of someone else's the owner reads: its self attendee is that person, never the owner
    {'id': 'kid-cal', 'service': 'calendar', 'transport': 'gog', 'email': 'sam.lee@sideco.test', 'calendar_id': 'robin@example.test'},
    {'id': 'work-slack', 'service': 'slack', 'transport': 'maton', 'email': 'sam@acme.test', 'user_id': 'U1'},
    # Shared from a Fleet: whatever it says, never the owner's
    {'id': 'team-intercom', 'service': 'intercom', 'transport': 'api', 'email': 'kim@acme.test', 'shared': {'fleet': 'f1'}},
]}


def sendas(*entries):
    return {'sendAs': [{'verificationStatus': 'accepted', **e} for e in entries]}


def mail(account, sender, labels=(), to='someone@client.test'):
    return (1, account, 'gmail.message', dt.datetime(2026, 10, 20, tzinfo=dt.timezone.utc), {'from': sender, 'to': to, 'labels': list(labels)})


def meeting(account, *attendees):
    return (2, account, 'calendar.event', dt.datetime(2026, 10, 20, tzinfo=dt.timezone.utc), {'attendees': list(attendees)})


class Detection(unittest.TestCase):
    def detect(self, aliases=(), signals=(), team=(), config=CONFIG):
        fetched = {'side-mail': oa.send_as_entries(sendas({'sendAsEmail': 'sam.lee@sideco.test', 'isPrimary': True}, *aliases), 'sam.lee@sideco.test')}
        return oa.detect(config, fetched, oa.evidence(config, list(signals)), team)

    def test_aliases_calendar_and_profiles_are_yours(self):
        found = self.detect(aliases=[{'sendAsEmail': 'sam@sideco.test', 'treatAsAlias': True}],
                            signals=[meeting('work-cal', {'email': 'sam.l@acme.test', 'self': True}, {'email': 'pat@client.test'})])
        self.assertEqual(found['sam@sideco.test'], {'sources': ['alias'], 'state': 'yours', 'reason': None})
        self.assertEqual(found['sam.l@acme.test']['state'], 'yours')
        self.assertEqual(found['sam@acme.test']['sources'], ['account', 'slack'])
        self.assertEqual(found['sam.lee@sideco.test']['state'], 'yours')
        self.assertNotIn('pat@client.test', found)

    def test_shared_account_and_someone_elses_calendar_never_count(self):
        found = self.detect(signals=[meeting('kid-cal', {'email': 'robin@example.test', 'self': True})])
        self.assertNotIn('kim@acme.test', found)
        self.assertNotIn('robin@example.test', found)

    def test_the_owners_own_intercom_they_share_is_theirs_and_one_from_a_fleet_grant_is_not(self):
        intercom = {'id': 'own-intercom', 'service': 'intercom', 'transport': 'api', 'email': 'sam.intercom@acme.test'}
        own = {'accounts': [*CONFIG['accounts'], {**intercom, 'shared': shared_as('intercom', origin=True)}]}
        self.assertEqual(self.detect(config=own)['sam.intercom@acme.test']['sources'], ['intercom'])
        borrowed = {'accounts': [*CONFIG['accounts'], {**intercom, 'shared': shared_as('intercom', origin=False)}]}
        self.assertNotIn('sam.intercom@acme.test', self.detect(config=borrowed))

    def test_role_addresses_are_only_maybe(self):
        found = self.detect(aliases=[{'sendAsEmail': 'sales@sideco.test', 'treatAsAlias': True}, {'sendAsEmail': 'support-eu@sideco.test'}])
        self.assertEqual((found['sales@sideco.test']['state'], found['sales@sideco.test']['reason']), ('maybe', 'Looks like a team address'))
        self.assertEqual(found['support-eu@sideco.test']['state'], 'maybe')

    def test_send_as_that_is_not_an_alias_is_maybe(self):
        found = self.detect(aliases=[{'sendAsEmail': 'robin.lee@sideco.test', 'treatAsAlias': False}])
        self.assertEqual(found['robin.lee@sideco.test']['state'], 'maybe')

    def test_sent_through_another_persons_server_is_shared(self):
        found = self.detect(aliases=[{'sendAsEmail': 'office.lee@sideco.test', 'treatAsAlias': True,
                                      'smtpMsa': {'host': 'smtp.sideco.test', 'username': 'kim@sideco.test'}}])
        self.assertEqual(found['office.lee@sideco.test']['state'], 'shared')

    def test_unverified_send_as_is_ignored(self):
        found = self.detect(aliases=[{'sendAsEmail': 'new@sideco.test', 'verificationStatus': 'pending'}])
        self.assertNotIn('new@sideco.test', found)

    def test_a_teammate_using_it_makes_it_shared(self):
        found = self.detect(aliases=[{'sendAsEmail': 'deals@sideco.test', 'treatAsAlias': True}], team=['deals@sideco.test'])
        self.assertEqual((found['deals@sideco.test']['state'], found['deals@sideco.test']['reason']), ('shared', 'A teammate uses it too'))

    def test_several_names_make_it_shared(self):
        # A Google Group: mail from it carries each sender's own name
        signals = [mail('work-mail', '"Sam Lee" <crew@acme.test>', ['SENT']), mail('work-mail', '"Kim Park via Crew" <crew@acme.test>')]
        found = self.detect(aliases=[{'sendAsEmail': 'crew@acme.test', 'treatAsAlias': True}], signals=signals)
        self.assertEqual((found['crew@acme.test']['state'], found['crew@acme.test']['reason']), ('shared', 'Mail from it comes under several names'))

    def test_one_name_in_several_spellings_is_still_one_person(self):
        signals = [mail('side-mail', '"Sam Lee" <sam@sideco.test>', ['SENT']), mail('work-mail', '"Sam L." <sam@sideco.test>'),
                   mail('work-mail', '"Lee, Sam" <sam@sideco.test>')]
        found = self.detect(aliases=[{'sendAsEmail': 'sam@sideco.test', 'treatAsAlias': True}], signals=signals)
        self.assertEqual(found['sam@sideco.test']['state'], 'yours')

    def test_only_sent_from_is_maybe(self):
        found = self.detect(signals=[mail('work-mail', '"Sam Lee" <desk@acme.test>', ['SENT'])])
        self.assertEqual((found['desk@acme.test']['state'], found['desk@acme.test']['reason']), ('maybe', 'Only seen in mail you sent'))

    def test_workspace_alias_with_the_owners_name_is_yours(self):
        # Mail from two people lands under it in the owner's mailbox at its domain, and it carries the owner's name
        signals = [mail('side-mail', '"Sam Lee" <sam.lee@sideco.test>', ['SENT']),
                   mail('side-mail', 'Pat <pat@client.test>', to='"Sam Lee" <s.lee@sideco.test>'),
                   mail('side-mail', 'Ivy <ivy@client.test>', to='s.lee@sideco.test')]
        self.assertEqual(self.detect(signals=signals)['s.lee@sideco.test'], {'sources': ['received'], 'state': 'yours', 'reason': None})
        # Under one sender only, or at another domain than the mailbox: a maybe at most
        self.assertEqual(self.detect(signals=signals[:2])['s.lee@sideco.test']['state'], 'maybe')
        other = [signals[0], mail('side-mail', 'Pat <pat@client.test>', to='"Sam Lee" <sam.lee@old-job.test>'),
                 mail('side-mail', 'Ivy <ivy@client.test>', to='"Sam Lee" <sam.lee@old-job.test>')]
        self.assertEqual(self.detect(signals=other)['sam.lee@old-job.test'], {'sources': ['named'], 'state': 'maybe', 'reason': 'Has your name'})

    def test_a_sender_using_the_owners_name_is_not_the_owner(self):
        signals = [mail('side-mail', '"Sam Lee" <sam.lee@sideco.test>', ['SENT']), mail('side-mail', '"Sam Lee" <sam.lee@lookalike.test>'),
                   mail('side-mail', '"Sam Lee" <sam.lee@lookalike.test>')]
        self.assertNotIn('sam.lee@lookalike.test', self.detect(signals=signals))

    def test_a_shared_inbox_with_the_owners_name_is_still_shared(self):
        signals = [mail('side-mail', '"Sam Lee" <sam.lee@sideco.test>', ['SENT']),
                   mail('side-mail', 'Pat <pat@client.test>', to='"Sam Lee" <info@sideco.test>'),
                   mail('side-mail', 'Ivy <ivy@client.test>', to='info@sideco.test'),
                   mail('work-mail', '"Kim Park" <info@sideco.test>'), mail('work-mail', '"Robin Vale" <info@sideco.test>')]
        self.assertEqual(self.detect(signals=signals)['info@sideco.test']['state'], 'shared')

    def test_people_count(self):
        self.assertEqual(oa.people({'sam lee', 'lee sam', 'sam leeman'}), 1)
        self.assertEqual(oa.people({'sam lee', 'kim park'}), 2)

    def test_config_wins(self):
        config = {**CONFIG, 'owner_emails': ['info@sam.test']}
        found = self.detect(config=config, team=['info@sam.test'])
        self.assertEqual(found['info@sam.test']['state'], 'yours')


class Stored(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.db.row_factory = sqlite3.Row
        oa.ensure(self.db)
        fetched = {'side-mail': oa.send_as_entries(sendas({'sendAsEmail': 'sam.lee@sideco.test', 'isPrimary': True},
                                                          {'sendAsEmail': 'sam@sideco.test', 'treatAsAlias': True},
                                                          {'sendAsEmail': 'sales@sideco.test', 'treatAsAlias': True}), 'sam.lee@sideco.test')}
        oa.save(self.db, oa.detect(CONFIG, fetched, {'sent': set(), 'calendar': set(), 'names': {}}), NOW)

    def test_yours_confirm_and_remove(self):
        self.assertEqual(oa.yours(self.db, CONFIG), {'sam@acme.test', 'sam.lee@sideco.test', 'sam@sideco.test'})
        oa.choose(self.db, 'sales@sideco.test', 'confirm', NOW)
        oa.choose(self.db, 'sam@sideco.test', 'remove', NOW)
        self.assertEqual(oa.yours(self.db, CONFIG), {'sam@acme.test', 'sam.lee@sideco.test', 'sales@sideco.test'})
        self.assertIn('sam@sideco.test', oa.excluded(self.db, CONFIG))
        with self.assertRaises(ValueError):
            oa.choose(self.db, 'stranger@client.test', 'confirm', NOW)

    def test_not_owner_emails_excludes(self):
        config = {**CONFIG, 'not_owner_emails': ['sam@sideco.test']}
        self.assertNotIn('sam@sideco.test', oa.yours(self.db, config))

    def test_view(self):
        v = oa.view(self.db, CONFIG)
        self.assertEqual([a['address'] for a in v['yours']], ['sam.lee@sideco.test', 'sam@acme.test', 'sam@sideco.test'])
        self.assertEqual(v['yours'][2], {'address': 'sam@sideco.test', 'sources': ['Gmail alias'], 'removable': True})
        self.assertFalse(v['yours'][0]['removable'])
        self.assertEqual(v['maybe'], [{'address': 'sales@sideco.test', 'sources': ['Gmail alias'], 'why': 'Looks like a team address'}])
        oa.choose(self.db, 'sales@sideco.test', 'remove', NOW)
        self.assertEqual(oa.view(self.db, CONFIG)['maybe'], [])

    def test_the_teams_is_never_yours_and_changeable(self):
        oa.choose(self.db, 'sales@sideco.test', 'team', NOW)
        self.assertNotIn('sales@sideco.test', oa.yours(self.db, CONFIG))
        self.assertEqual(oa.team(self.db, CONFIG), {'sales@sideco.test'})
        self.assertIn('sales@sideco.test', oa.excluded(self.db, CONFIG))  # never learned as the owner from mail they sent
        v = oa.view(self.db, CONFIG)
        self.assertEqual((v['maybe'], v['team']), ([], [{'address': 'sales@sideco.test', 'sources': ['Gmail alias'], 'choice': 'team'}]))
        oa.choose(self.db, 'sales@sideco.test', 'confirm', NOW)  # changed later, from its row
        self.assertIn('sales@sideco.test', oa.yours(self.db, CONFIG))
        self.assertEqual(oa.team(self.db, CONFIG), set())
        self.assertEqual(next(a for a in oa.view(self.db, CONFIG)['yours'] if a['address'] == 'sales@sideco.test')['choice'], 'confirm')
        oa.choose(self.db, 'sales@sideco.test', 'remove', NOW)
        self.assertEqual([a['address'] for a in oa.view(self.db, CONFIG)['not_mine']], ['sales@sideco.test'])

    def test_nothing_is_chosen_for_the_owner(self):
        self.assertEqual(oa.choices(self.db), {})
        self.assertNotIn('sales@sideco.test', oa.yours(self.db, CONFIG) | oa.team(self.db, CONFIG))

    def test_own_sign_in_is_never_the_teams_or_removed(self):
        for choice in ('team', 'remove'):
            with self.assertRaises(ValueError):
                oa.choose(self.db, 'sam@acme.test', choice, NOW, CONFIG)
        pinned = {**CONFIG, 'owner_emails': ['sam@sideco.test']}
        with self.assertRaises(ValueError):
            oa.choose(self.db, 'sam@sideco.test', 'team', NOW, pinned)
        self.db.execute("INSERT INTO own_address_choices VALUES('sam@sideco.test','team',?)", (NOW,))  # older data
        self.assertIn('sam@sideco.test', oa.yours(self.db, pinned))
        self.assertEqual(oa.team(self.db, pinned), set())
        with self.assertRaises(ValueError):
            oa.choose(self.db, 'bogus@sideco.test', 'mine', NOW)

    def test_fetch_once_a_day_and_a_failed_read_keeps_the_last_list(self):
        self.assertTrue(oa.fetch_due(self.db, 'side-mail', NOW))
        oa.save_fetched(self.db, 'side-mail', [{'address': 'sam@sideco.test', 'alias': True}], NOW)
        later = lambda hours: (tg.NOW + dt.timedelta(hours=hours)).isoformat()
        self.assertFalse(oa.fetch_due(self.db, 'side-mail', later(11)))
        self.assertTrue(oa.fetch_due(self.db, 'side-mail', later(24)))
        oa.save_fetched(self.db, 'side-mail', None, later(24))
        self.assertEqual(oa.fetched(self.db, CONFIG), {'side-mail': [{'address': 'sam@sideco.test', 'alias': True}]})


class CompanyDomains(unittest.TestCase):
    """A second domain of the owner's company (acme.co next to acme.com): theirs to add in Settings, never a free mail
    domain, and the ones their own addresses are at need no adding."""
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        oa.ensure(self.db)

    def test_add_and_remove(self):
        self.assertEqual(oa.view(self.db, CONFIG)['domains'], [{'domain': 'acme.test', 'added': False}, {'domain': 'sideco.test', 'added': False}])
        self.assertEqual(oa.set_domain(self.db, 'Someone@Acme-Two.example', True, NOW, CONFIG), 'acme-two.example')
        self.assertEqual(oa.set_domain(self.db, 'https://www.acme-three.example/about', True, NOW, CONFIG), 'acme-three.example')
        self.assertEqual(oa.domains(self.db), {'acme-two.example', 'acme-three.example'})
        self.assertEqual(oa.view(self.db, CONFIG)['domains'][2:], [{'domain': 'acme-three.example', 'added': True},
                                                                   {'domain': 'acme-two.example', 'added': True}])
        oa.set_domain(self.db, 'acme-three.example', False, NOW, CONFIG)
        self.assertEqual(oa.domains(self.db), {'acme-two.example'})

    def test_only_email_domains_never_an_x_handle_or_a_label(self):
        # The owner's X accounts carry their handle (@acme) where a mail account has its address: no domain in that
        config = {**CONFIG, 'accounts': [*CONFIG['accounts'], {'id': 'x-work', 'service': 'x', 'email': '@AcmeHQ', 'boundary': 'work:Acme'},
                                         {'id': 'x-me', 'service': 'x', 'email': '@SamTest'}, {'id': 'wa', 'service': 'whatsapp', 'email': 'Personal WhatsApp'}]}
        self.assertEqual([d['domain'] for d in oa.view(self.db, config)['domains']], ['acme.test', 'sideco.test'])
        self.assertEqual(oa.detected_domains(None, config), {'acme.test', 'sideco.test'})
        self.assertNotIn('acmehq', machine_sources_calendar.company_domains(config))
        self.assertEqual((oa.email_domain('Sam@Acme.Test'), oa.email_domain('@acmehq'), oa.email_domain('sam@localhost')), ('acme.test', '', ''))

    def test_never_a_free_mail_domain_or_nonsense(self):
        for bad in ('gmail.com', 'not a domain', '', 'x@', 'localhost'):
            with self.assertRaises(ValueError):
                oa.set_domain(self.db, bad, True, NOW, CONFIG)
        with self.assertRaisesRegex(ValueError, 'yours already'):
            oa.set_domain(self.db, 'acme.test', True, NOW, CONFIG)
        self.assertEqual(oa.domains(self.db), set())


class SecondDomainInTheGraph(unittest.TestCase):
    """People at a domain the owner added are colleagues, and no organization is made for it."""
    add = tg.Graph.add
    build = tg.Graph.build

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.fleet = None
        self.store.accounts = tg.CONFIG['accounts']
        self.add(tg.mail(3, 'Kim Test <kim@acme-two.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'kim@acme-two.example', ('SENT',)))
        self.build()

    def org_and_kim(self):
        with self.store.connect() as db:
            org = db.execute("SELECT 1 FROM graph_nodes WHERE id='org:acme-two.example'").fetchone()
            kim = json.loads(db.execute("SELECT info FROM graph_nodes WHERE id='email:kim@acme-two.example'").fetchone()[0])
        return bool(org), bool(kim.get('colleague'))

    def test_added_domain_makes_colleagues(self):
        self.assertEqual(self.org_and_kim(), (True, False))  # a client, until the owner says it's theirs
        with self.store.connect() as db:
            oa.set_domain(db, 'acme-two.example', True, NOW, tg.CONFIG)
            self.assertIn('acme-two.example', graph.Owner(tg.CONFIG, db).domains)
        self.build()
        self.assertEqual(self.org_and_kim(), (False, True))


class Outlook(unittest.TestCase):
    def test_proxy_addresses_as_send_as(self):
        answer = ms_graph.send_as({'mail': 'Sam@Acme.test', 'proxyAddresses': ['SMTP:sam@acme.test', 'smtp:sam.lee@acme.test', 'SIP:sam@acme.test', 'x500:/o=x']})
        self.assertEqual([e['address'] for e in oa.send_as_entries(answer, 'sam@acme.test')], ['sam@acme.test', 'sam.lee@acme.test'])
        self.assertEqual([e['primary'] for e in oa.send_as_entries(answer, 'sam@acme.test')], [True, False])


class InTheGraph(unittest.TestCase):
    """The build finds the owner's alias, and their timelines say You for sent mail from it, with no "Sam Lee" among
    the people on a meeting. The graph never makes a person of it."""
    add = tg.Graph.add
    build = tg.Graph.build

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.fleet = None
        self.store.accounts = tg.CONFIG['accounts']
        with self.store.connect() as db:
            oa.save_fetched(db, 'work', oa.send_as_entries(sendas({'sendAsEmail': 'sam@acme.com', 'isPrimary': True},
                                                                  {'sendAsEmail': 'sam.lee@acme-labs.example', 'treatAsAlias': True}), 'sam@acme.com'), NOW)
        self.add(tg.mail(3, 'Ivy Park <ivy@globex.example>', 'sam@acme.com'),
                 tg.mail(2, 'Sam Lee <sam.lee@acme-labs.example>', 'ivy@globex.example', ('SENT',)),
                 {'account_id': 'work', 'source_id': 'cal1', 'kind': 'calendar.event', 'occurred_at': tg.at(1), 'title': 'Pilot call', 'body': '',
                  'deleted': False, 'metadata': {'attendees': [{'email': 'sam@acme.com', 'self': True},
                                                               {'email': 'sam.lee@acme-labs.example', 'displayName': 'Sam Lee'},
                                                               {'email': 'ivy@globex.example', 'displayName': 'Ivy Park'}]}})
        self.build()

    def test_alias_is_the_owner(self):
        with self.store.connect() as db:
            self.assertIn('sam.lee@acme-labs.example', graph.Owner(tg.CONFIG, db).emails)
            people = {r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person'")}
        self.assertNotIn('sam.lee@acme-labs.example', graph.Owner(tg.CONFIG).emails)
        self.assertIn('email:ivy@globex.example', people)
        self.assertNotIn('email:sam.lee@acme-labs.example', people)
        self.assertIn('sam.lee@acme-labs.example', self.app.owner_emails())
        items = self.app.graph_timeline('email:ivy@globex.example')['items']
        sent = next(i for i in items if i['kind'] == 'gmail.message' and i['from_me'])
        self.assertEqual(sent['from'], 'You')
        call = next(i for i in items if i['kind'] == 'calendar.event')
        self.assertEqual(call['preview'], '')  # Ivy is a given on her own page, and Sam is the owner
        views = self.store.event_views([sent['id']])
        self.assertEqual(views[0]['from'], 'You')

    def test_removed_alias_is_someone_else_again(self):
        with self.store.connect() as db:
            oa.choose(db, 'sam.lee@acme-labs.example', 'remove', NOW)
        self.assertNotIn('sam.lee@acme-labs.example', self.app.owner_emails())
        call = next(i for i in self.app.graph_timeline('email:ivy@globex.example')['items'] if i['kind'] == 'calendar.event')
        self.assertEqual(call['preview'], 'With Sam Lee')


class TheTeams(unittest.TestCase):
    """A shared address the owner marked as the team's (support@): mail that only went to it makes no to-do for the
    owner and is marked for the review, it's never the owner in the Graph and never a person, and its mail still links
    the people who wrote to it."""
    add = tg.Graph.add
    build = tg.Graph.build

    def setUp(self):
        tg.Graph.setUp(self)
        self.store.accounts = tg.CONFIG['accounts']
        self.store.config = tg.CONFIG
        with self.store.connect() as db:
            oa.save_fetched(db, 'work', oa.send_as_entries(sendas({'sendAsEmail': 'sam@acme.com', 'isPrimary': True},
                                                                  {'sendAsEmail': 'support@acme.com', 'treatAsAlias': False}), 'sam@acme.com'), NOW)
        self.customer = tg.mail(3, 'Ivy Park <ivy@globex.example>', 'support@acme.com', title='Export fails')
        self.direct = tg.mail(2, 'Ivy Park <ivy@globex.example>', 'support@acme.com', cc='sam@acme.com', title='Sam, can you look?')
        self.sent = tg.mail(1, 'Sam Lee <support@acme.com>', 'ivy@globex.example', ('SENT',), title='Re: Export fails')
        self.add(self.customer, self.direct, self.sent)
        self.build()
        with self.store.connect() as db:
            self.ids = [r[0] for r in db.execute('SELECT id FROM events ORDER BY occurred_at')]
            oa.choose(db, 'support@acme.com', 'team', NOW, tg.CONFIG)
        self.build()

    def card(self, event_id):
        return self.store.suggest(f'k{event_id}', 'Look at the export', 'Ivy says the export fails.', [event_id], match=True)

    def test_no_card_from_mail_only_to_it(self):
        with self.assertRaisesRegex(ValueError, "support@acme.com, which the owner marked as the team's"):
            self.card(self.ids[0])
        self.assertFalse(self.card(self.ids[1]).get('duplicate'))  # it went to the owner too: theirs as always

    def test_the_review_sees_why(self):
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM events ORDER BY occurred_at')]
        teams = self.store.team_inboxes(rows)
        self.assertEqual(teams, {self.ids[0]: 'support@acme.com'})
        self.assertIn("marked as the team's", machine_store_review.review_view(rows[0], team_inbox=teams.get(rows[0]['id']))['team_inbox'])
        self.assertNotIn('team_inbox', machine_store_review.review_view(rows[1]))

    def test_mine_makes_it_the_owners_again(self):
        with self.store.connect() as db:
            oa.choose(db, 'support@acme.com', 'confirm', NOW, tg.CONFIG)
        self.assertFalse(self.card(self.ids[0]).get('duplicate'))

    def test_never_the_owner_nor_a_person_in_the_graph(self):
        with self.store.connect() as db:
            owner = graph.Owner(tg.CONFIG, db)
            owner.learn([(1, 'work', 'gmail.message', None, self.sent['metadata'])])
            people = {r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person'")}
        self.assertNotIn('support@acme.com', owner.emails)  # sent from it, but the owner said it's the team's
        self.assertTrue(owner.mine('support@acme.com'))
        self.assertIn('email:ivy@globex.example', people)
        self.assertNotIn('email:support@acme.com', people)
        self.assertNotIn('support@acme.com', self.app.owner_emails())


class Dashboard(unittest.TestCase):
    """Settings, Account: the list in status, and Confirm or Remove from the dashboard only."""
    def setUp(self):
        tg.Graph.setUp(self)
        self.app.graph_dirty = threading.Event()
        with self.store.connect() as db:
            oa.save_fetched(db, 'work', oa.send_as_entries(sendas({'sendAsEmail': 'sales@acme.com', 'treatAsAlias': True}), 'sam@acme.com'), NOW)
            oa.refresh(db, tg.CONFIG, [], (), NOW)

    def test_confirm_from_the_dashboard(self):
        self.assertEqual(self.app.own_addresses_view()['maybe'][0]['address'], 'sales@acme.com')
        with self.assertRaises(ValueError):
            self.app.action('own_address', {'address': 'sales@acme.com', 'choice': 'confirm'})
        out = self.app.action('own_address', {'address': 'sales@acme.com', 'choice': 'confirm'}, owner_dashboard=True)
        self.assertEqual(out['own_addresses']['maybe'], [])
        self.assertIn('sales@acme.com', self.app.owner_emails())
        self.assertTrue(self.app.graph_dirty.is_set())

    def test_the_teams_from_the_dashboard_and_never_the_owners_own(self):
        out = self.app.action('own_address', {'address': 'sales@acme.com', 'choice': 'team'}, owner_dashboard=True)
        self.assertEqual([a['address'] for a in out['own_addresses']['team']], ['sales@acme.com'])
        self.assertNotIn('sales@acme.com', self.app.owner_emails())
        with self.assertRaisesRegex(ValueError, 'always yours'):
            self.app.action('own_address', {'address': 'sam@acme.com', 'choice': 'team'}, owner_dashboard=True)

    def test_fetch_reads_send_as_once_a_day(self):
        asked = []
        def read(config, account, api, version, method, params, scope):
            asked.append((account['id'], method, scope))
            return sendas({'sendAsEmail': 'sam@acme.com', 'isPrimary': True}, {'sendAsEmail': 'sam@acme.org', 'treatAsAlias': True})
        self.app.config = {'accounts': [{'id': 'mail', 'service': 'gmail', 'transport': 'gog', 'email': 'sam@acme.com'},
                                        {'id': 'cal', 'service': 'calendar', 'transport': 'gog', 'email': 'sam@acme.com'}]}
        self.app.own_addresses_fetch(read)
        self.app.own_addresses_fetch(read)
        self.assertEqual(asked, [('mail', 'gmail.users.settings.sendAs.list', 'https://www.googleapis.com/auth/gmail.readonly')])


if __name__ == '__main__':
    unittest.main()
