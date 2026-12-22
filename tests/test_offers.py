"""What could be suggested in a conversation with a connected AI, and the one memory of what the owner said to it
(machine/app/offers.py, docs/ai-connections.md "Suggestions"). Fake data only; the clock is passed in."""
import datetime as dt
import json
import tempfile
import types
import unittest
from pathlib import Path

import assistant as a
import machine.app.setup_card as setup_card
from machine.routines import offers as routine_offers
from machine.app import offers, setup_nudge
from machine.app.first_look import FirstLookApp

NOW = dt.datetime(2026, 11, 20, 10, 0, tzinfo=dt.timezone.utc)
DAY = dt.timedelta(days=1)
TILES = [{'name': n, 'label': n.title()} for n in ('gmail', 'calendar', 'outlook_calendar', 'slack', 'zoom', 'github', 'whatsapp')]
WORK, HOME = 'me-work', 'me-home'


class Offers(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = a.Store(Path(temp.name) / 'events.sqlite')
        self.config = {'accounts': [{'id': WORK, 'service': 'gmail', 'email': 'sam@example.org', 'boundary': 'work:example.org'},
                                    {'id': HOME, 'service': 'gmail', 'email': 'sam@home.example', 'boundary': 'personal:sam'},
                                    {'id': 'cal', 'service': 'calendar', 'email': 'sam@example.org', 'boundary': 'work:example.org'}]}
        self.n = 0

    def mail(self, sender, n=1, account=WORK, body=''):
        when = (NOW - DAY).isoformat()
        with self.store.connect() as db:
            for _ in range(n):
                self.n += 1
                db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(?,?,?,?,?,?,?,?,?)',
                           (account, f's{self.n}', 'gmail.message', when, 'Hello', body, json.dumps({'from': sender}), 'h', when))

    def slack(self, n=4, account=WORK):
        self.mail('Slack <no-reply@slack.com>', n, account)

    def pick(self, current=NOW, moment='use', via='claude', show=False, **more):
        more.setdefault('tiles', TILES)
        with self.store.connect() as db:
            o = offers.pick(db, self.config, moment, current, via=via, **more)
            if o and show:
                offers.shown(db, o, via, more.get('conversation'), current)
        return o

    def key(self, *args, **more):
        o = self.pick(*args, **more)
        return o and o['key']

    def say(self, key, choice, current=NOW, via='claude'):
        with self.store.connect() as db:
            offers.answer(db, key, choice, via, current)

    def suggested_routine(self, rid='r1', origin='pattern:ask:1'):
        with self.store.connect() as db:
            columns = {r[1]: r for r in db.execute('PRAGMA table_info(routines)')}
            row = {'id': rid, 'name': 'Open tickets', 'instructions': 'Sum them up', 'state': 'suggested', 'origin': origin,
                   'created_at': NOW.isoformat(), 'updated_at': NOW.isoformat()}
            for name, r in columns.items():
                if name not in row and r[3] and r[4] is None and not r[5]:
                    row[name] = 0 if 'INT' in r[2].upper() else '{}' if name == 'rule' else NOW.date().isoformat()
            db.execute(f"INSERT INTO routines({','.join(row)}) VALUES({','.join('?' * len(row))})", tuple(row.values()))

    # --- what is picked

    def test_nothing_without_a_reason(self):
        self.mail('Friend <friend@home.example>', 5)
        self.assertIsNone(self.pick())
        self.assertIsNone(self.pick(moment='first_look'))

    def test_the_source_a_request_needs_goes_first(self):
        self.slack()
        self.assertEqual(self.pick()['key'], 'source:slack')
        self.assertEqual(self.pick(wanted='whatsapp'), {'key': 'source:whatsapp', 'kind': 'wanted', 'n': 0, 'source': 'whatsapp'})
        connected = [{**t, 'connected': t['name'] == 'whatsapp'} for t in TILES]
        self.assertEqual(self.key(wanted='whatsapp', tiles=connected), 'source:slack')  # it is there already
        self.assertEqual(self.key(wanted='no-such-source'), 'source:slack')

    def test_the_most_evidence_first_and_a_setup_that_failed_before_it(self):
        self.slack(4)
        self.mail('Zoom <no-reply@zoom.us>', 6)
        self.assertEqual((self.pick()['key'], self.pick()['n']), ('source:zoom', 6))
        self.assertEqual(self.key(failed=('whatsapp',)), 'source:whatsapp')

    def test_whatsapp_counts_the_mails_that_mention_it(self):
        self.mail('Kim <kim@client.example>', setup_nudge.ENOUGH, body='Join https://chat.whatsapp.com/x')
        o = self.pick()
        self.assertEqual((o['key'], o['kind'], o['n']), ('source:whatsapp', 'mentions', setup_nudge.ENOUGH))

    def test_after_the_first_look_what_is_broken_then_no_calendar_then_evidence(self):
        self.slack()
        config, self.config = self.config, {'accounts': self.config['accounts'][:2]}
        broken = [(WORK, 'signed_out', NOW)]
        self.assertEqual(self.key(moment='first_look', broken=broken), 'fix:' + WORK)
        self.assertEqual(self.key(moment='first_look'), 'source:calendar')
        self.config = config
        self.assertEqual(self.key(moment='first_look', found={'todos': 2}), 'source:slack')

    def test_whatsapp_after_the_first_look_only_when_it_found_something_and_once(self):
        self.assertIsNone(self.pick(moment='first_look', found={'todos': 0, 'promises': 0}))
        o = self.pick(moment='first_look', found={'todos': 4, 'promises': 2}, show=True)
        self.assertEqual((o['key'], o['found']), ('source:whatsapp', {'todos': 4, 'promises': 2}))
        self.assertIsNone(self.pick(NOW + 60 * DAY, moment='first_look', via='chatgpt', found={'todos': 4}))

    def test_a_cleanup_and_a_routine_with_its_preview_but_never_stay_in_touch(self):
        self.suggested_routine('r0', 'template:touch')
        self.assertIsNone(self.pick())
        self.suggested_routine()
        self.assertEqual(self.key(), 'routine:r1')
        with self.store.connect() as db:
            routine_offers.look(db, {'newsletters': (40, 9)}, NOW.isoformat())
        self.assertEqual((self.key(), self.pick()['n']), ('routine:newsletters', 40))
        self.assertIn('touch', offers.NEVER)

    # --- when

    def test_never_twice_in_one_conversation_and_free_in_the_next(self):
        self.slack()
        self.mail('Zoom <no-reply@zoom.us>', 3)
        self.assertEqual(self.key(conversation='c1', show=True), 'source:slack')
        self.assertEqual(self.key(NOW + 9 * DAY, conversation='c1', show=True), 'source:zoom')  # no cap: another one may help too
        self.assertIsNone(self.pick(NOW + 9 * DAY, conversation='c1'))
        self.assertEqual(self.key(NOW + dt.timedelta(minutes=5), conversation='c2'), 'source:slack')

    def test_without_a_conversation_id_a_day_counts_as_one(self):
        self.slack()
        self.assertEqual(self.key(show=True), 'source:slack')
        self.assertIsNone(self.pick(NOW + dt.timedelta(hours=23)))
        self.assertEqual(self.key(NOW + dt.timedelta(hours=25)), 'source:slack')
        self.assertEqual(self.key(via='chatgpt'), 'source:slack')

    def test_no_is_final_in_every_ai_and_whatever_comes_in(self):
        self.slack()
        self.say('source:slack', 'no')
        self.slack(40)
        for via in ('claude', 'chatgpt'):
            self.assertIsNone(self.pick(NOW + 10 * DAY, via=via))
            self.assertIsNone(self.pick(NOW + 10 * DAY, via=via, wanted='slack'))
        self.say('source:slack', 'later')  # never softens it
        self.assertIsNone(self.pick(NOW + 10 * DAY, wanted='slack'))

    def test_until_the_owner_brings_it_up(self):
        self.slack()
        self.say('source:slack', 'no')
        with self.store.connect() as db:
            offers.raised(db, 'source:slack', NOW + DAY)
        self.assertEqual(self.key(NOW + 2 * DAY), 'source:slack')
        with self.store.connect() as db:  # the row its no closed stays closed; a newer × on the dashboard is a new no
            db.execute("INSERT OR REPLACE INTO milestones(name,at) VALUES('setup:hint-nudge-slack',?)", ((NOW + 3 * DAY).isoformat(),))
        self.assertIsNone(self.pick(NOW + 4 * DAY))

    def test_not_now_comes_back_only_with_new_evidence(self):
        self.slack(4)
        self.pick(show=True)
        self.say('source:slack', 'later')
        self.slack(2)
        self.assertIsNone(self.pick(NOW + 2 * DAY))  # 6, was 4
        self.slack(1)
        self.assertEqual(self.key(NOW + 2 * DAY), 'source:slack')  # 7
        self.say('source:slack', 'later')
        self.assertEqual(self.key(NOW + 2 * DAY, wanted='slack'), 'source:slack')  # a request needs it

    # --- one memory with the dashboard

    def test_no_on_the_dashboard_is_never_picked(self):
        self.slack()
        self.mail('Zoom <no-reply@zoom.us>', 3)
        self.mail('GitHub <noreply@github.com>', 3)
        setup_card.setup_dismiss(self.store, self.config, 'hint-nudge-slack')
        setup_card.setup_dismiss(self.store, self.config, 'hint-source-zoom')
        setup_card.setup_dismiss(self.store, self.config, 'hint-nudge-retry-github')
        self.assertIsNone(self.pick())
        setup_card.setup_dismiss(self.store, self.config, 'whatsapp')
        self.assertIsNone(self.pick(wanted='whatsapp'))
        with self.store.connect() as db:
            routine_offers.look(db, {'spam': 9}, NOW.isoformat())
            routine_offers.answer(db, 'spam', False, NOW.isoformat())
        self.assertIsNone(self.pick())

    def test_no_here_is_no_on_the_dashboard(self):
        self.slack()
        self.say('source:slack', 'no')
        self.say('source:whatsapp', 'no')
        card = setup_card.setup_card(self.store, self.config)
        self.assertLessEqual({'hint-nudge-slack', 'hint-source-slack', 'whatsapp'}, set(card['dismissed']))
        app = types.SimpleNamespace(store=self.store, config=self.config)
        self.assertEqual(FirstLookApp.connect_suggested(app, TILES), [])
        self.assertEqual(FirstLookApp.first_look_connect(app, ['gmail']), [])

    def test_no_here_to_a_cleanup_or_a_routine(self):
        self.suggested_routine()
        self.say('routine:r1', 'no')
        self.say('routine:newsletters', 'no')
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT state FROM routines WHERE id='r1'").fetchone()[0], 'stopped')
            routine_offers.look(db, {'newsletters': (40, 9)}, NOW.isoformat())
            self.assertIsNone(routine_offers.view(db))
        self.assertIsNone(self.pick())

    def test_a_row_brought_back_on_the_dashboard_ends_the_no(self):
        self.slack()
        self.say('source:slack', 'no')
        setup_card.setup_restore(self.store, self.config, 'hint-nudge-telegram')  # another one's row
        self.assertIsNone(self.pick())
        setup_card.setup_restore(self.store, self.config, 'all')
        self.assertEqual(self.key(), 'source:slack')

    # --- areas

    def test_an_area_hears_only_what_its_own_accounts_say(self):
        self.slack(5, HOME)
        self.suggested_routine()
        self.assertIsNone(self.pick(accounts={WORK, 'cal'}, failed=('zoom',)))
        self.assertEqual(self.key(accounts={HOME}), 'source:slack')
        self.assertIsNone(self.pick(accounts=set()))
        self.say('source:slack', 'no')  # said in one area, it holds for both
        self.slack(5, WORK)
        self.assertIsNone(self.pick(accounts={WORK, 'cal'}))

    # --- what is kept

    def test_only_keys_counts_and_times_are_kept(self):
        self.slack()
        self.pick(conversation='conversation-secret', show=True)
        self.say('source:slack', 'no')
        with self.store.connect() as db:
            kept = json.dumps([[tuple(r) for r in db.execute('SELECT * FROM ' + t)] for t in ('offers', 'offers_shown')])
        for hidden in ('conversation-secret', 'sam@', 'Hello', 'no-reply'):
            self.assertNotIn(hidden, kept)

    def test_an_answer_names_something_it_knows(self):
        for key, choice in (('source:slack', 'maybe'), ('plan:work', 'no'), ('source:', 'no'), ('', 'no')):
            with self.assertRaises(ValueError):
                self.say(key, choice)


if __name__ == '__main__':
    unittest.main()
