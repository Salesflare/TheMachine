"""Finding people you know on the Network (machine/fleet/discovery.py): on by default at Standard, off at Careful, the owner's choice kept; contacts go out blinded, only matches are
looked up, a card only with a concrete reason, colleague read from structure, connect is a friend request, Not now,
Never, findable, and leaving. A fake Network stands in for the control plane; no network, no sends."""
import contextlib
import datetime as dt
import json
import secrets
import sqlite3
import sys
import unittest

import test_fleet as tf
import test_friends as tfr
from test_fleet import CONFIG, NOW

from machine.fleet import core as fleet  # noqa: E402
from machine.graph import core as graph  # noqa: E402
import machine.sources.whatsapp as machine_sources_whatsapp
from machine import own_addresses
from machine import security_levels
from test_shared_connectors import shared_as

discovery = fleet.discovery

ON_NETWORK = {'nia@nia.example': ('nia', 'Nia North', False), 'lou@lou.example': ('lou', 'Lou', True),
              'sam@acme.example': ('sam', 'Sam', False)}


class NetworkRelay(tfr.FriendsRelay):
    def __init__(self):
        super().__init__()
        self.b = secrets.randbits(256) | 1
        self.joined = []
        self.found = {e: discovery.hexed(pow(discovery.to_group(e), self.b, discovery.P)) for e in ON_NETWORK}

    def call(self, method, path, body=None, timeout=40):
        if path != '/discover':
            return super().call(method, path, body, timeout)
        self.calls.append((method, path, body))
        if body['action'] == 'match':
            return {'items': [discovery.hexed(pow(int(x, 16), self.b, discovery.P)) for x in body['items']],
                    'found': sorted(y for e, y in self.found.items() if discovery.bucket(e) in body['buckets'])}
        if body['action'] == 'resolve':
            return {'people': [{'email': e, 'username': ON_NETWORK[e][0], 'name': ON_NETWORK[e][1], 'friends': ON_NETWORK[e][2]}
                               for e in body['emails'] if e in ON_NETWORK]}
        if body['action'] == 'status':
            return {'discoverable': False, 'username': 'owner', 'joined': self.joined, 'at': '2026-10-21T12:00:00+00:00'}
        if body['action'] == 'discoverable':
            self.findable = body.get('emails') if body['on'] else []
            return {'discoverable': body['on'], 'addresses': ([{'email': 'owner@acme.example', 'source': 'account'}] if body['on'] else []) +
                    [{'email': e, 'source': 'machine'} for e in self.findable if e != 'owner@acme.example']}
        return {'left': True, 'friends_removed': 1}


class PhoneRelay(NetworkRelay):
    """A Network that also takes numbers: findable ones kept as tokens, answered only with a mutual reason."""
    def __init__(self, mutual=('+12025550142',)):
        super().__init__()
        self.numbers = {'+12025550142': ('ria', 'Ria Park'), '+12025550143': ('tom', 'Tom')}  # Tom has a Machine, no mutual reason
        self.mutual = set(mutual)
        self.tokens = {discovery.phone_token(discovery.hexed(pow(discovery.to_group(n), self.b, discovery.P))): n for n in self.numbers}

    def call(self, method, path, body=None, timeout=40):
        if path == '/discover' and body['action'] == 'phone_resolve':
            self.calls.append((method, path, body))
            hits = [(t, self.tokens[t]) for t in body['tokens'] if t in self.tokens and self.tokens[t] in self.mutual]
            return {'people': [{'token': t, 'username': self.numbers[n][0], 'name': self.numbers[n][1], 'friends': False} for t, n in hits]}
        found = super().call(method, path, body, timeout)
        if path == '/discover' and body['action'] == 'discoverable' and body['on']:
            found['phones'] = body.get('phones') or []
        return found


class Discovery(unittest.TestCase):
    def setUp(self):
        tf.Fleet.setUp(self)
        self.relay = NetworkRelay()
        self.fleet = fleet.Fleet(self.store.connect, CONFIG, lambda: 'token', relay=self.relay)
        self.fleet.directory(refresh=True)
        meeting = NOW + dt.timedelta(days=3)
        self.store.commit_page('home', {}, [{'account_id': 'home', 'source_id': 'cal-nia', 'kind': 'calendar.event', 'occurred_at': meeting.isoformat(),
                                            'title': 'Picnic', 'body': '', 'deleted': False, 'metadata': {}}])
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='cal-nia'").fetchone()[0]
            for node, name, emails, strength in [('p-nia', 'Nia North', ['nia@nia.example'], 5), ('p-lou', 'Lou', ['lou@lou.example'], 4),
                                                 ('p-sam', 'Sam', ['sam@acme.example'], 3), ('p-zed', 'Zed', ['zed@zed.example'], 2),
                                                 ('p-me', 'Owner', ['owner@gmail.com'], 9)]:
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,?,?,?)',
                           (node, 'person', name, strength, 3, json.dumps({'identifiers': ['email:' + e for e in emails]})))
            db.execute('INSERT INTO graph_events(node_id,event_id,at) VALUES(?,?,?)', ('p-nia', event, meeting.isoformat()))

    def people(self):
        return {p['username']: p for p in self.fleet.network_view()['people']}

    def test_the_view_reads_while_another_step_holds_the_write_lock(self):
        """A long history import holds the write lock for minutes: the Network view (polled by the app) only reads, so
        it answers, and a friend already shows as connected without a write."""
        from unittest import mock
        self.fleet.network_action('find_on')
        self.befriend('nia', 'Nia North')
        self.fleet.directory(refresh=True)
        real = sqlite3.connect
        with contextlib.closing(real(self.store.path, isolation_level=None)) as holder, \
                mock.patch.object(sqlite3, 'connect', lambda *a, **k: real(*a, **{**k, 'timeout': 0.2})):
            holder.execute('BEGIN IMMEDIATE')
            people = {p['username']: p for p in self.fleet.network_view()['people']}
            tab = self.fleet.view()  # the whole Fleet tab, which carries the Network view
            holder.execute('ROLLBACK')
        self.assertEqual(people['nia']['status'], 'connected')
        self.assertEqual(people['lou']['status'], 'connected')
        self.assertEqual(tab['network']['people'], list(people.values()))

    def test_incomplete_match_response_does_not_commit_negative_matches(self):
        real = self.relay.call
        for answer in ({}, {'items': [], 'found': []}):
            with self.subTest(answer=answer):
                def incomplete(method, path, body=None, timeout=40):
                    return answer if path == '/discover' and body['action'] == 'match' else real(method, path, body, timeout)
                self.relay.call = incomplete
                result = self.fleet.network_action('find_on')
                self.assertIn('Looking up later', result['note'])
                with self.store.connect() as db:
                    self.assertEqual(db.execute('SELECT count(*) FROM network_looked').fetchone()[0], 0)
                self.assertIsNone(self.fleet.network_settings().get('last'))
        self.relay.call = real
        self.fleet.discovery_round()
        self.assertIn('nia', self.people())

    def test_unresolved_matches_remain_eligible_after_rate_limit(self):
        real = self.relay.call
        def limited(method, path, body=None, timeout=40):
            if path == '/discover' and body['action'] == 'resolve':
                raise ValueError('HTTP 429')
            return real(method, path, body, timeout)
        self.relay.call = limited
        self.fleet.network_action('find_on')
        with self.store.connect() as db:
            looked = {r[0] for r in db.execute('SELECT email FROM network_looked')}
        self.assertIn('zed@zed.example', looked)  # a confirmed non-match is done
        self.assertNotIn('nia@nia.example', looked)  # a match with no answer is not
        self.relay.call = real
        self.ago(new_at=discovery.NEW_EVERY + 1)
        self.fleet.discovery_round()
        self.assertIn('nia', self.people())

    def test_failed_known_person_refresh_is_retried_incrementally(self):
        self.fleet.network_action('find_on')
        self.ago(last=86401, refreshed=8 * 86400)
        real = self.relay.call
        def limited(method, path, body=None, timeout=40):
            if path == '/discover' and body['action'] == 'resolve':
                raise ValueError('HTTP 429')
            return real(method, path, body, timeout)
        self.relay.call = limited
        self.fleet.discovery_round()
        self.relay.call = real
        before = len([b for b in self.relay.sent('/discover') if b['action'] == 'resolve'])
        self.ago(new_at=discovery.NEW_EVERY + 1)
        self.fleet.discovery_round()
        self.assertGreater(len([b for b in self.relay.sent('/discover') if b['action'] == 'resolve']), before)

    def test_matches_beyond_the_per_round_cap_are_checked_next_round(self):
        contacts = [(f'person{i}@example.test', None, str(i)) for i in range(105)]
        self.fleet._set_network(find=True)
        from unittest.mock import patch
        with patch.object(self.fleet, 'network_contacts', return_value=contacts), \
                patch.object(discovery, 'blind', return_value=(1, [], [])), \
                patch.object(discovery, 'matches', side_effect=lambda emails, *args: emails):
            self.fleet.discovery_round(force=True)
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT count(*) FROM network_looked').fetchone()[0], 100)
            self.ago(new_at=discovery.NEW_EVERY + 1)
            self.fleet.discovery_round()
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT count(*) FROM network_looked').fetchone()[0], 105)

    def level(self, name):
        with self.store.connect() as db:
            rules = security_levels.apply(db, name)
        for ref, kind, rule in rules:  # as the dashboard does (assistant.py, security_level)
            self.fleet.set_rule(ref, security_levels.ALL, kind, rule)
        self.fleet.network_defaults()

    def defaults_log(self):
        with self.store.connect() as db:
            return [r['what'] for r in db.execute("SELECT what FROM fleet_log WHERE outcome='default' ORDER BY id")]

    def test_careful_level_leaves_both_off(self):
        self.level('careful')
        self.assertEqual(self.fleet.discovery_round(force=True), 0)
        self.assertEqual(self.relay.sent('/discover'), [])
        view = self.fleet.view()['network']
        self.assertEqual(view, {'find': None, 'discoverable': None, 'asked': False, 'ask': True, 'default_at': None, 'last': None, 'people': [],
                                'addresses': view['addresses']})
        self.assertFalse(any(a['findable'] for a in view['addresses']))
        self.assertEqual(self.defaults_log(), [])

    def test_the_question_is_only_asked_where_the_default_leaves_it_off(self):
        ask = lambda: self.fleet.network_view()['ask']
        self.assertFalse(ask())  # Standard, before its first round: that round turns it on, so nothing is asked
        self.fleet.discovery_round()
        self.assertFalse(ask())
        self.fleet.set_meta('network', {})
        self.level('careful')
        self.fleet.discovery_round()
        self.assertTrue(ask())  # Careful: it stays through the rounds, until answered
        self.fleet.network_action('asked')
        self.assertFalse(ask())

    def test_standard_turns_both_on_and_says_so_once(self):
        self.fleet.discovery_round()
        found = self.relay.sent('/discover')
        self.assertEqual(found[0], {'action': 'discoverable', 'on': True, 'emails': ['owner@acme.example', 'owner@gmail.com']})
        self.assertEqual([b['action'] for b in found[1:]], ['match', 'resolve'])  # and the first lookup, in the same round
        view = self.fleet.network_view()
        self.assertEqual((view['find'], view['discoverable'], view['asked']), (True, True, False))
        self.assertTrue(view['default_at'])  # the Network block: "Now findable by people who have your email. Turn off"
        self.assertEqual(self.defaults_log(), ['Now findable by people who have your email, and checking your contacts privately'])
        self.ago(new_at=discovery.NEW_EVERY + 1)
        self.fleet.discovery_round()
        self.assertEqual(len(self.defaults_log()), 1)  # once
        self.assertEqual(self.fleet.network_settings()['chosen'], [])  # still the default: a level change moves it
        # Turn off is the owner's own choice: kept, and the line goes
        self.fleet.network_action('discoverable_off')
        self.ago(new_at=discovery.NEW_EVERY + 1)
        self.fleet.discovery_round()
        view = self.fleet.network_view()
        self.assertEqual((view['find'], view['discoverable'], view['default_at']), (True, False, None))
        self.assertEqual(len(self.defaults_log()), 1)

    def test_an_earlier_choice_is_kept(self):
        """A Machine from before the defaults: a switch with a value was set by the owner (and Not now answered the
        contacts check); only a switch they never touched turns on."""
        for before, want in [({'find': False, 'discoverable': False, 'asked': True}, (False, False)),
                             ({'find': True}, (True, True)),
                             ({'asked': True}, (None, True)),
                             ({'discoverable': False}, (True, False))]:
            with self.subTest(before=before):
                self.fleet.set_meta('network', before)
                self.fleet.discovery_round()
                view = self.fleet.network_view()
                self.assertEqual((view['find'], view['discoverable']), want)

    def test_picking_a_level_resets_the_switches_to_its_default(self):
        self.fleet.network_action('discoverable_off')  # the owner's choice, kept by the rounds
        self.fleet.discovery_round()
        self.assertEqual(self.fleet.network_view()['discoverable'], False)
        self.level('careful')
        self.assertEqual(self.fleet.network_view()['find'], False)
        self.assertEqual(self.defaults_log()[-1], 'Careful level: contacts not checked')
        self.level('standard')
        view = self.fleet.network_view()
        self.assertEqual((view['find'], view['discoverable']), (True, True))
        self.assertEqual(self.defaults_log()[-1], 'Now findable by people who have your email, and checking your contacts privately')

    def test_a_careful_work_fleet_keeps_them_off(self):
        self.relay.directory['fleets'][0]['security'] = {'level': 'careful'}
        self.fleet.directory(refresh=True)
        self.fleet.discovery_round()
        self.assertEqual(self.relay.sent('/discover'), [])

    def test_no_username_yet_is_tried_again_within_the_hour(self):
        real, asked = self.relay.call, []
        def refused(method, path, body=None, timeout=40):
            if path == '/discover' and body['action'] == 'discoverable':
                asked.append(body)
                raise ValueError('Choose your username first: people connect to you by it.')
            return real(method, path, body, timeout)
        self.relay.call = refused
        self.fleet.discovery_round()
        tries = lambda: len(asked) + len([b for b in self.relay.sent('/discover') if b['action'] == 'discoverable'])
        self.assertEqual((self.fleet.network_view()['find'], self.fleet.network_view()['discoverable'], tries()), (True, None, 1))
        self.assertEqual(self.defaults_log(), ['Now checking your contacts privately'])
        self.fleet.discovery_round()
        self.assertEqual(tries(), 1)  # not every round
        self.relay.call = real
        self.ago(default_failed=discovery.DEFAULT_RETRY + 1)
        self.fleet.discovery_round()
        self.assertEqual((self.fleet.network_view()['discoverable'], tries()), (True, 2))
        self.assertEqual(self.defaults_log()[-1], 'Now findable by people who have your email')

    def test_someone_findable_by_default_is_suggested_with_their_family_role(self):
        """Both Machines on the defaults: the other one becomes findable, this one looks up their bucket within 15 minutes
        and suggests them right away (FRESH_CARDS). Someone the owner calls Father: friend or family, the owner picks."""
        self.fleet.discovery_round()  # this Machine joined earlier
        self.person('p-dad', 'dad@home.example', strength=8)
        with self.store.connect() as db:
            graph.set_role(db, 'p-dad', 'Father', 'owner', discovery.now())
        self.ago(first_done=60, new_at=discovery.NEW_EVERY + 1, joined_checked=discovery.JOINED_EVERY + 1)
        self.fleet.discovery_round()
        self.assertNotIn('dad', self.people())  # not findable yet: nothing
        ON_NETWORK['dad@home.example'] = ('dad', 'Dad', False)  # their Machine turned "find me" on by default
        self.addCleanup(ON_NETWORK.pop, 'dad@home.example')
        self.relay.found['dad@home.example'] = discovery.hexed(pow(discovery.to_group('dad@home.example'), self.relay.b, discovery.P))
        self.relay.joined = [discovery.bucket('dad@home.example')]
        self.ago(new_at=discovery.NEW_EVERY + 1, joined_checked=discovery.JOINED_EVERY + 1)
        self.fleet.discovery_round()
        dad = self.people()['dad']
        self.assertEqual((dad['status'], dad['hint'], dad['role'], [r['kind'] for r in dad['reasons']]), ('new', 'personal', 'Father', ['joined']))
        self.assertEqual(self.fleet.network_action('connect', 'dad@home.example', 'family'), {'status': 'requested', 'relation': 'family'})

    def befriend(self, username, name):
        """They are friends now on the Network (a request accepted): the next directory has them in the friends group."""
        friends = next(f for f in self.relay.directory['fleets'] if f['kind'] == 'friends')
        friends['members'].append({'member_id': 'fp_' + username, 'name': name, 'role': 'member', 'username': username, 'emails': []})

    def test_accepting_their_friend_request_ends_their_network_suggestion(self):
        """Their friend request accepted on the dashboard: the Network suggestion for them goes at once, not after a round."""
        self.fleet.network_action('find_on')
        self.assertEqual(self.people()['nia']['status'], 'new')
        self.fleet.take_notice({**tfr.NOTICE, 'text': 'Nia North (@nia) wants to be friends.'})
        self.befriend('nia', 'Nia North')
        self.assertEqual(self.fleet.decide_notice(tfr.NOTICE['id'], 'confirm', 'x')['status'], 'confirmed')
        self.assertEqual(self.people()['nia']['status'], 'connected')

    def test_connect_with_someone_who_is_a_friend_already_closes_the_card(self):
        """A card left from before they became friends: Friend closes it and sends nothing; the Network's 409 for a
        friendship the directory did not show yet closes it too; a 409 for anything else still says why."""
        self.fleet.network_action('find_on')
        self.befriend('nia', 'Nia North')
        self.fleet.directory(refresh=True)
        with self.store.connect() as db:  # a card stuck from before: the next view clears it
            db.execute("UPDATE network_people SET status='new' WHERE username='nia'")
        self.assertEqual(self.people()['nia']['status'], 'connected')
        with self.store.connect() as db:
            db.execute("UPDATE network_people SET status='new' WHERE username='nia'")
        sent = len(self.relay.sent('/friends'))
        self.assertEqual(self.fleet.network_action('connect', 'nia@nia.example', 'friend'), {'status': 'connected', 'relation': 'friend'})
        self.assertEqual(len(self.relay.sent('/friends')), sent)
        real, refused = self.relay.call, []

        def friends_already(method, path, body=None, timeout=40):
            if path == '/friends':
                refused.append(body)
                if body['username'] == 'sam':
                    self.befriend('sam', 'Sam')  # they accepted a moment ago
                error = ValueError('You are friends already.' if body['username'] == 'sam' else 'Remove one first.')
                error.code = 409
                raise error
            return real(method, path, body, timeout)
        self.relay.call = friends_already
        self.assertEqual(self.fleet.network_action('connect', 'sam@acme.example', 'colleague'), {'status': 'connected', 'relation': 'colleague'})
        self.assertNotIn('sam', [p['username'] for p in self.fleet.network_view()['people'] if p['status'] == 'new'])
        with self.store.connect() as db:
            db.execute("UPDATE network_people SET status='new' WHERE username='nia'")
            db.execute("UPDATE network_people SET username='notyet' WHERE username='nia'")
        with self.assertRaisesRegex(ValueError, 'Remove one first'):
            self.fleet.network_action('connect', 'nia@nia.example', 'friend')
        self.assertEqual(len(refused), 2)

    def test_lookup_is_blinded_and_only_matches_are_resolved(self):
        self.fleet.network_action('find_on')
        match, resolve = [b for b in self.relay.sent('/discover') if b['action'] in ('match', 'resolve')]
        self.assertEqual(match['action'], 'match')
        with self.store.connect() as db:
            contacts = [c[0] for c in self.fleet.network_contacts(db)]
        self.assertEqual(len(match['items']), len(contacts))
        self.assertNotIn('owner@gmail.com', contacts)  # the owner's own addresses stay out
        self.assertIn('zed@zed.example', contacts)
        self.assertNotIn('@', json.dumps(match))
        self.assertEqual(sorted(resolve['emails']), ['lou@lou.example', 'nia@nia.example', 'sam@acme.example'])  # not Zed
        people = self.people()
        self.assertEqual(people['lou']['status'], 'connected')
        self.assertEqual((people['nia']['status'], people['nia']['hint']), ('new', 'personal'))
        self.assertEqual([r['kind'] for r in people['nia']['reasons']], ['meeting'])
        self.assertEqual((people['sam']['hint'], [r['kind'] for r in people['sam']['reasons']]), ('colleague', ['contact']))  # same work domain; found on joining: suggested now
        # A day has not passed and nobody new: no second lookup
        self.fleet.discovery_round()
        self.assertEqual(len(self.relay.sent('/discover')), 3)  # with "find me", on by default
        with self.store.connect() as db:
            self.assertIn(f'Checked {len(contacts)} contacts privately; 3 on the Network', [r['what'] for r in db.execute('SELECT what FROM fleet_log')])

    def test_a_failing_lookup_is_logged_once_and_tried_again(self):
        import urllib.error
        self.fleet.network_action('find_on')
        self.fleet._set_network(last='2000-01-01T00:00:00+00:00')
        real, sent = self.relay.call, len(self.relay.sent('/discover'))

        def cut(method, path, body=None, timeout=40):
            if path == '/discover':
                raise urllib.error.URLError(ConnectionResetError(104, 'Connection reset by peer'))
            return real(method, path, body, timeout)
        self.relay.call = cut
        with self.assertLogs(fleet.LOG.name, 'INFO') as logs:
            for _ in range(3):
                self.fleet.discovery_step()  # the rest of the step goes on
            self.relay.call = real
            self.fleet.discovery_step()
        self.assertEqual([m.split(':', 2)[2] for m in logs.output],
                         ['network discovery failed error=URLError; tried again every round', 'network discovery works again'])
        self.assertEqual(len(self.relay.sent('/discover')), sent + 1)  # the lookup was done once it worked (the people found before: not again)

    def ago(self, **values):
        self.fleet._set_network(**{k: (dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=v)).isoformat(timespec='seconds')
                                   for k, v in values.items()})

    def lookups(self):
        return [b for b in self.relay.sent('/discover') if b['action'] == 'match']

    def person(self, node, email, strength=1):
        with self.store.connect() as db:
            db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,?,?,?)',
                       (node, 'person', node, strength, 3, json.dumps({'identifiers': ['email:' + email]})))

    def test_daily_and_soon_after_someone_new_is_met(self):
        self.fleet.network_action('find_on')
        self.assertEqual(len(self.lookups()), 1)
        ON_NETWORK['kit@kit.example'] = ('kit', 'Kit', False)
        self.addCleanup(ON_NETWORK.pop, 'kit@kit.example')
        self.relay.found['kit@kit.example'] = discovery.hexed(pow(discovery.to_group('kit@kit.example'), self.relay.b, discovery.P))
        self.person('p-kit', 'kit@kit.example')  # someone new met
        self.fleet.discovery_round()
        self.assertEqual(len(self.lookups()), 1)  # not within NEW_EVERY of the last look
        self.ago(new_at=discovery.NEW_EVERY + 1)
        self.fleet.discovery_round()
        self.assertEqual(len(self.lookups()[-1]['items']), 1)  # only Kit, and only Kit is looked up by address
        self.assertEqual(self.relay.sent('/discover')[-1], {'action': 'resolve', 'emails': ['kit@kit.example']})
        self.assertEqual(self.people()['kit']['status'], 'new')
        self.ago(new_at=discovery.NEW_EVERY + 1)
        self.fleet.discovery_round()
        self.assertEqual(len(self.lookups()), 2)  # nobody new: nothing
        resolves = len([b for b in self.relay.sent('/discover') if b['action'] == 'resolve'])
        self.ago(last=86400 + 1)
        self.fleet.discovery_round()
        with self.store.connect() as db:
            contacts = self.fleet.network_contacts(db)
        self.assertEqual(len(self.lookups()[-1]['items']), len(contacts))  # the daily one: everyone
        self.assertEqual(len([b for b in self.relay.sent('/discover') if b['action'] == 'resolve']), resolves)  # all known: not again this week
        self.assertEqual(self.fleet.network_view()['last'][:10], dt.datetime.now(dt.timezone.utc).date().isoformat())

    def test_someone_newly_findable_looks_up_the_contacts_in_their_bucket(self):
        self.fleet.network_action('find_on')
        self.relay.joined = [discovery.bucket('zed@zed.example')]
        self.ago(new_at=discovery.NEW_EVERY + 1)
        self.fleet.discovery_round()
        status = [b for b in self.relay.sent('/discover') if b['action'] == 'status'][-1]
        self.assertTrue(status['joined_since'])
        self.assertEqual(len(self.lookups()), 2)
        same = [e for e in ('nia@nia.example', 'lou@lou.example', 'sam@acme.example', 'zed@zed.example') if discovery.bucket(e) == self.relay.joined[0]]
        self.assertEqual(len(self.lookups()[-1]['items']), len(same))
        self.assertEqual(self.lookups()[-1]['buckets'], self.relay.joined)
        self.assertEqual(self.fleet.network_settings()['joined_since'], '2026-10-21T12:00:00+00:00')  # the Network's clock
        self.ago(new_at=discovery.NEW_EVERY + 1)
        self.fleet.discovery_round()
        self.assertEqual(len(self.lookups()), 2)  # asked hourly only, and those buckets are done

    def test_joining_suggests_the_contacts_already_on_the_network_right_away(self):
        result = self.fleet.network_action('find_on')
        self.assertEqual(result, {'find': True})
        people = self.people()
        self.assertEqual([r['kind'] for r in people['sam']['reasons']], ['contact'])  # no card or meeting with Sam: a suggestion anyway
        self.assertEqual([r['kind'] for r in people['nia']['reasons']], ['meeting'])  # the concrete reason comes first
        self.assertEqual(people['lou']['status'], 'connected')
        # Someone who joins later: suggested in the next round, as newly joined
        self.ago(first_done=60, new_at=discovery.NEW_EVERY + 1, joined_checked=discovery.JOINED_EVERY + 1)
        ON_NETWORK['zed@zed.example'] = ('zed', 'Zed', False)
        self.addCleanup(ON_NETWORK.pop, 'zed@zed.example')
        self.relay.found['zed@zed.example'] = discovery.hexed(pow(discovery.to_group('zed@zed.example'), self.relay.b, discovery.P))
        self.relay.joined = [discovery.bucket('zed@zed.example')]
        self.fleet.discovery_round()
        self.assertEqual([r['kind'] for r in self.people()['zed']['reasons']], ['joined'])
        # Not now hides it; it doesn't come back for the same find
        self.fleet.network_action('later', 'zed@zed.example')
        self.fleet.discovery_round()
        self.assertEqual(self.people()['zed']['status'], 'later')
        # A week on, a match without a card or meeting waits quietly in the Network block again
        with self.store.connect() as db:
            db.execute("UPDATE network_people SET found_at='2026-01-01T00:00:00+00:00'")
        self.fleet.discovery_round()
        self.assertEqual(self.people()['sam']['reasons'], [])

    def test_fresh_suggestions_are_the_strongest_few(self):
        with self.store.connect() as db:
            discovery.ensure(db)
            for i in range(discovery.FRESH_CARDS + 3):
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,?,?,?)', (f'p-f{i}', 'person', f'F{i}', i, 1, '{}'))
                db.execute("INSERT INTO network_people(email,node_id,username,name,hint,status,found_at) VALUES(?,?,?,?,?,?,?)",
                           (f'f{i}@f.example', f'p-f{i}', f'f{i}', f'F{i}', 'personal', 'new', discovery.now()))
            fresh = self.fleet.fresh_people(db)
        self.assertEqual(sorted(fresh), sorted(f'f{i}@f.example' for i in range(3, discovery.FRESH_CARDS + 3)))

    def test_connect_later_never(self):
        self.fleet.network_action('find_on')
        self.assertEqual(self.fleet.network_action('connect', 'nia@nia.example', 'family'), {'status': 'requested', 'relation': 'family'})
        self.assertEqual(self.relay.sent('/friends')[-1], {'action': 'add', 'username': 'nia'})
        self.assertEqual(self.people()['nia']['relation'], 'family')
        self.fleet.network_action('never', 'sam@acme.example')
        self.assertNotIn('sam', self.people())
        with self.assertRaises(ValueError):
            self.fleet.network_action('connect', 'zed@zed.example')

    def gone(self):
        with self.store.connect() as db:
            return {r[0]: r[1] for r in db.execute('SELECT email,gone_at FROM network_people')}

    def test_whether_they_still_have_a_machine_follows_the_last_lookup(self):
        self.fleet.network_action('find_on')
        self.assertEqual(self.gone(), {'lou@lou.example': None, 'nia@nia.example': None, 'sam@acme.example': None})
        lou = self.relay.found.pop('lou@lou.example')  # Lou closed their Machine, or stopped being findable
        self.fleet.discovery_round(force=True)
        gone = self.gone()
        self.assertIsNotNone(gone['lou@lou.example'])
        self.assertIsNone(gone['nia@nia.example'])
        self.relay.found['lou@lou.example'] = lou  # back
        self.fleet.discovery_round(force=True)
        self.assertIsNone(self.gone()['lou@lou.example'])

    def test_an_address_the_owner_added_is_looked_up_too(self):
        """Someone signed up with an address their messages never used: the owner adds it to them (Edit)."""
        with self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET info=? WHERE id='p-zed'", (json.dumps({'identifiers': ['email:zed@zed.example'],
                       'emails': [{'value': 'zed@zed.example', 'by': 'messages'}, {'value': 'Nia@Nia.example', 'by': 'owner'}]}),))
            db.execute("DELETE FROM graph_nodes WHERE id='p-nia'")
            contacts = {c[0]: c[1] for c in self.fleet.network_contacts(db)}
        self.assertEqual((contacts['nia@nia.example'], contacts['zed@zed.example']), ('p-zed', 'p-zed'))
        self.fleet.network_action('find_on')
        self.assertEqual(self.people()['nia']['status'], 'new')

    def test_someone_in_a_fleet_together_is_not_suggested_until_they_leave(self):
        work = self.relay.directory['fleets'][0]
        work['members'].append({'member_id': 'nia1', 'name': 'Nia North', 'role': 'member', 'emails': ['nia@nia.example'], 'username': 'nia'})
        self.fleet.directory(refresh=True)
        self.fleet.network_action('find_on')
        self.assertNotIn('nia', self.people())  # connected already through the Fleet: no card, not under the Network block
        self.assertEqual(self.people()['lou']['status'], 'connected')  # a friendship stays as it is
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM network_people WHERE username='nia'").fetchone())
        # Known by username only (another address of theirs matched): the same
        work['members'][-1]['emails'] = ['nia@work.example']
        self.fleet.directory(refresh=True)
        self.fleet.discovery_round(force=True)
        self.assertNotIn('nia', self.people())
        # Nia leaves the Fleet: suggestable again, with the meeting as the reason
        work['members'].pop()
        self.fleet.directory(refresh=True)
        self.fleet.discovery_round(force=True)
        self.assertEqual((self.people()['nia']['status'], [r['kind'] for r in self.people()['nia']['reasons']]), ('new', ['meeting']))
        # Back in a Family Fleet: hidden again at once, before the next lookup
        self.relay.directory['fleets'].append({'id': 'fl_' + 'f' * 16, 'kind': 'family', 'name': 'Home', 'secret': 's' * 64, 'asks': [], 'members': [
            {'member_id': 'me2', 'name': 'Owner', 'role': 'owner', 'me': True, 'emails': ['owner@gmail.com']},
            {'member_id': 'nia2', 'name': 'Nia North', 'role': 'member', 'emails': ['nia@nia.example']}]})
        self.fleet.directory(refresh=True)
        self.assertNotIn('nia', self.people())

    def test_later_comes_back_only_with_something_new(self):
        self.fleet.network_action('find_on')
        self.fleet.network_action('later', 'nia@nia.example')
        self.fleet.discovery_round()
        self.assertEqual(self.people()['nia']['status'], 'later')  # the same meeting: stays hidden
        # An open card with them comes up: back, with that reason
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='cal-nia'").fetchone()[0]
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,?,?)",
                       ('s-nia', 'k-nia', 'Bring the tent', '', json.dumps([event]), '["home"]', 'pending', NOW.isoformat()))
        self.fleet.discovery_round()
        nia = self.people()['nia']
        self.assertEqual((nia['status'], nia['reasons'][0]), ('new', {'kind': 'card', 'card': 's-nia', 'title': 'Bring the tent'}))

    def test_findable_and_leave(self):
        self.assertEqual(self.fleet.network_action('discoverable_on'), {'discoverable': True})
        self.fleet.network_action('find_on')
        self.assertEqual(self.fleet.network_action('leave'), {'left': True})
        self.assertEqual(self.relay.sent('/discover')[-1], {'action': 'leave'})
        view = self.fleet.network_view()
        self.assertEqual((view['find'], view['discoverable'], view['people']), (False, False, []))

    def test_findable_by_each_connected_address_and_each_can_be_turned_off(self):
        self.assertEqual(self.fleet.own_addresses(), ['owner@acme.example', 'owner@gmail.com'])
        self.fleet.network_action('discoverable_on')
        self.assertEqual(self.relay.sent('/discover')[-1],
                         {'action': 'discoverable', 'on': True, 'emails': ['owner@acme.example', 'owner@gmail.com']})
        view = self.fleet.network_view()['addresses']
        self.assertEqual([(a['email'], a['account'], a['on'], a['findable']) for a in view],
                         [('owner@acme.example', True, True, True), ('owner@gmail.com', False, True, True)])
        self.assertEqual(self.fleet.network_action('address_off', 'Owner@Gmail.com'), {'email': 'owner@gmail.com', 'findable': False})
        self.assertEqual(self.relay.sent('/discover')[-1]['emails'], ['owner@acme.example'])
        self.assertEqual([(a['on'], a['findable']) for a in self.fleet.network_view()['addresses']], [(True, True), (False, False)])
        with self.assertRaises(ValueError):
            self.fleet.network_action('address_off', 'someone@else.example')  # only the owner's own
        # A newly connected account goes out with the next round, without asking again
        sent = len([b for b in self.relay.sent('/discover') if b['action'] == 'discoverable'])
        self.fleet.discovery_round()
        self.assertEqual(len([b for b in self.relay.sent('/discover') if b['action'] == 'discoverable']), sent)  # nothing changed
        self.fleet.config = {**self.fleet.config, 'accounts': self.fleet.config['accounts'] + [
            {'id': 'side', 'email': 'owner@side.example', 'transport': 'gog'}, {'id': 'chat', 'email': 'owner@chat.example', 'service': 'slack'}]}
        self.fleet.discovery_round()
        self.assertEqual(self.relay.sent('/discover')[-1]['emails'], ['owner@acme.example', 'owner@side.example'])  # not the chat login
        self.fleet.network_action('discoverable_off')
        self.assertEqual(self.fleet.network_view()['addresses'][0]['findable'], False)

    def test_shared_addresses_stay_off_unless_the_owner_turns_one_on(self):
        """Findable by the sign-in and every connected address, except shared ones: a role or team inbox by its name,
        one a Fleet teammate also has, one marked as the team's in Settings. Listed off, with the reason."""
        self.fleet.config = {**self.fleet.config, 'accounts': self.fleet.config['accounts'] + [
            {'id': 'info', 'email': 'info@acme.example', 'transport': 'gog'}, {'id': 'desk', 'email': 'desk@acme.example', 'transport': 'gog'},
            {'id': 'pat', 'email': 'pat@acme.example', 'transport': 'gog'}]}
        with self.store.connect() as db:
            own_addresses.ensure(db)
            db.execute("INSERT INTO own_address_choices(address,choice,at) VALUES('desk@acme.example','team',?)", (discovery.now(),))
        self.fleet.discovery_round()  # on by default
        sent = [b for b in self.relay.sent('/discover') if b['action'] == 'discoverable'][-1]
        self.assertEqual(sent['emails'], ['owner@acme.example', 'owner@gmail.com'])
        view = {a['email']: (a['on'], a['shared']) for a in self.fleet.network_view()['addresses'] if not a['account']}
        self.assertEqual(view, {'owner@gmail.com': (True, False), 'info@acme.example': (False, True), 'desk@acme.example': (False, True),
                                'pat@acme.example': (False, True)})  # pat: the Work Fleet teammate's address
        # The owner turns one on: kept, whatever it looks like
        self.fleet.network_action('address_on', 'info@acme.example')
        self.assertIn('info@acme.example', self.relay.sent('/discover')[-1]['emails'])
        self.fleet.discovery_round()
        self.assertIn('info@acme.example', self.fleet._findable_wanted())
        self.fleet.network_action('address_off', 'info@acme.example')
        self.assertNotIn('info@acme.example', self.relay.sent('/discover')[-1]['emails'])

    def test_sharing_their_own_intercom_never_makes_the_owners_address_shared_and_a_fleet_grants_does(self):
        intercom = {'id': 'ic', 'service': 'intercom', 'transport': 'api', 'email': 'owner@gmail.com'}
        for origin, shared in ((True, False), (False, True)):
            self.fleet.config = {**CONFIG, 'accounts': [*CONFIG['accounts'], {**intercom, 'shared': shared_as('intercom', origin=origin)}]}
            self.assertEqual('owner@gmail.com' in self.fleet.shared_addresses(), shared, origin)

    def test_upgrade_stops_a_shared_address_the_owner_never_chose(self):
        """A Machine findable before by every connected address: its next round sends them again without the shared ones."""
        self.fleet.config = {**self.fleet.config, 'accounts': self.fleet.config['accounts'] + [{'id': 'sales', 'email': 'sales@acme.example', 'transport': 'gog'}]}
        everything = ['owner@acme.example', 'owner@gmail.com', 'sales@acme.example']
        self.fleet.set_meta('network', {'find': True, 'discoverable': True, 'findable': everything, 'findable_sent': everything,
                                        'findable_at': discovery.now(), 'account_email': 'owner@acme.example'})
        self.fleet.discovery_round()
        self.assertEqual([b for b in self.relay.sent('/discover') if b['action'] == 'discoverable'][-1]['emails'], ['owner@acme.example', 'owner@gmail.com'])

    def test_group_matches_the_network(self):
        a, items, buckets = discovery.blind(['x@example.com'], secret=7)
        self.assertEqual(items, [discovery.hexed(pow(discovery.to_group('X@Example.com '), 7, discovery.P))])
        self.assertEqual(buckets, [discovery.bucket('x@example.com')])


if __name__ == '__main__':
    unittest.main()


class PhoneDiscovery(unittest.TestCase):
    """Numbers: the owner's own (normalized in their region) findable, contacts' numbers looked up blinded, a match only
    with a mutual reason, and a Network without phone lookups leaves everything else working. Made-up numbers only."""
    config = {**CONFIG, 'country': 'US', 'owner_phones': ['(202) 555-0100']}

    def setUp(self):
        tf.Fleet.setUp(self)
        self.relay = PhoneRelay()
        self.fleet = fleet.Fleet(self.store.connect, self.config, lambda: 'token', relay=self.relay)
        self.fleet.directory(refresh=True)
        with self.store.connect() as db:
            for node, name, info, strength in [
                    ('p-ria', 'Ria', {'identifiers': ['wa:12025550142'], 'wrote': 3}, 5),
                    ('p-tom', 'Tom', {'identifiers': ['wa:12025550143'], 'met': 1}, 4),
                    ('p-kim', 'Kim', {'identifiers': ['email:kim@kim.example'], 'phones': [{'value': '(202) 555-0144', 'by': 'owner'}]}, 3),
                    ('p-odd', 'Stranger', {'identifiers': ['wa:12025550145'], 'heard': 2}, 6),  # only wrote to the owner
                    ('p-me', 'Owner', {'identifiers': ['wa:12025550100'], 'wrote': 1}, 9)]:
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,?,?,?)',
                           (node, 'person', name, strength, 3, json.dumps(info)))

    def people(self):
        return {p['username']: p for p in self.fleet.network_view()['people']}

    def test_a_number_only_the_phones_calls_show_is_never_looked_up(self):
        """Calls go only to the owner's Machine: an answered call counts as writing, yet its number stays out of discovery
        unless something else shows it too (here, WhatsApp for Ria)."""
        with self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET info=? WHERE id='p-tom'", (json.dumps({'identifiers': ['wa:12025550143'], 'wrote': 2, 'call_only': ['wa:12025550143']}),))
            self.assertEqual([c[0] for c in self.fleet.network_numbers(db)], ['+12025550142', '+12025550144'])

    def test_own_numbers_are_normalized_and_each_can_be_turned_off(self):
        self.assertEqual(self.fleet.own_numbers(), ['+12025550100'])
        self.fleet.network_action('discoverable_on')
        self.assertEqual(self.relay.sent('/discover')[-1]['phones'], ['+12025550100'])
        number = next(a for a in self.fleet.network_view()['addresses'] if a.get('phone'))
        self.assertEqual((number['email'], number['on'], number['findable']), ('+12025550100', True, True))
        self.fleet.network_action('address_off', '+12025550100')
        self.assertEqual(self.relay.sent('/discover')[-1]['phones'], [])
        self.assertFalse(next(a for a in self.fleet.network_view()['addresses'] if a.get('phone'))['on'])

    def test_contacts_numbers_go_blinded_and_only_a_mutual_match_comes_back(self):
        with self.store.connect() as db:
            self.assertEqual([c[0] for c in self.fleet.network_numbers(db)], ['+12025550142', '+12025550143', '+12025550144'])  # not the stranger, not the owner
        self.fleet.network_action('find_on')
        match = [b for b in self.relay.sent('/discover') if b['action'] == 'match' and not b['buckets']][-1]
        resolve = [b for b in self.relay.sent('/discover') if b['action'] == 'phone_resolve'][-1]
        self.assertEqual((len(match['items']), len(resolve['tokens'])), (3, 3))
        for digits in ('5550142', '5550143', '5550144'):
            self.assertNotIn(digits, json.dumps(self.relay.sent('/discover')))
        self.assertEqual(set(self.people()), {'ria'})  # Tom has a Machine, but no mutual reason: not found
        self.assertEqual((self.people()['ria']['email'], self.people()['ria']['hint']), ('+12025550142', 'personal'))
        with self.store.connect() as db:  # People say "Has a Machine"
            marks = graph.network_marks(db, {})
        self.assertEqual(list(marks), ['p-ria'])
        self.assertEqual((marks['p-ria']['machine'], marks['p-ria']['network']['email'], marks['p-ria']['network']['can_add']), (True, '+12025550142', True))
        # Kept (a person's page, the Graph tab): the same marks without a pass over every person, until the people change
        kept = sys.modules['machine.shared_graph.kept']  # the module the assistant loaded
        with self.store.connect() as db:
            self.assertEqual(kept.fleet_marks(db, {}), marks)
            seen = []
            db.set_trace_callback(seen.append)
            self.assertEqual(kept.fleet_marks(db, {}), marks)
            db.set_trace_callback(None)
            self.assertEqual([s for s in seen if 'json_each(n.info' in s], [])
            db.execute("UPDATE graph_nodes SET info=? WHERE id='p-ria'", (json.dumps({'identifiers': ['wa:12025550199']}),))
        with self.store.connect() as db:
            self.assertEqual(kept.fleet_marks(db, {}), {})
        # Tom looks the owner up too: found on the next daily lookup; numbers seen are not sent again before that
        self.relay.mutual.add('+12025550143')
        self.fleet.discovery_round()
        self.assertNotIn('tom', self.people())
        self.fleet.discovery_round(force=True)
        self.assertEqual(set(self.people()), {'ria', 'tom'})

    def test_the_linked_whatsapp_number_is_findable_by_default_at_standard_and_off_at_careful(self):
        class Linked:
            def profile(self):
                return {'authenticated': True, 'linked_jid': '12025550101:7@s.whatsapp.net'}

            def read(self, command):
                return {'messages': []}
        self.assertIsNone(graph.linked_number('12025550101@lid'))
        machine_sources_whatsapp.sync_whatsapp(self.store, self.config, {'id': 'wa', 'store': '/nonexistent'}, Linked())
        with self.store.connect() as db:  # kept in plain form here only: the Network gets it hashed
            self.assertEqual([tuple(r) for r in db.execute('SELECT number,source FROM owner_numbers')], [('+12025550101', 'whatsapp')])
        self.assertEqual(self.fleet.own_numbers(), ['+12025550100', '+12025550101'])
        self.fleet.discovery_round()  # Standard: on by default, the numbers with the addresses
        self.assertEqual(self.relay.sent('/discover')[0]['phones'], ['+12025550100', '+12025550101'])
        linked = next(a for a in self.fleet.network_view()['addresses'] if a['email'] == '+12025550101')
        self.assertEqual((linked['on'], linked['findable'], linked['source']), (True, True, 'whatsapp'))
        # Careful: off, and the Network is told so (numbers with it)
        Discovery.level(self, 'careful')
        self.assertEqual(self.relay.sent('/discover')[-1], {'action': 'discoverable', 'on': False})
        self.assertFalse(any(a['findable'] for a in self.fleet.network_view()['addresses']))

    def test_a_network_without_phone_lookups_changes_nothing_else(self):
        old = NetworkRelay()
        self.fleet.relay = old
        self.fleet.network_action('discoverable_on')
        self.assertFalse(next(a for a in self.fleet.network_view()['addresses'] if a.get('phone'))['findable'])
        self.fleet.network_action('find_on')
        self.assertEqual(self.people(), {})
        self.assertTrue(self.fleet.network_settings().get('numbers_unsupported'))
        self.assertIsNotNone(self.fleet.network_settings().get('last'))  # the address lookup went through

