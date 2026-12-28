"""Learnings for The Machine team (machine/learning/team_learnings.py): at most once a day one turn distils what the Machine learned into a
few general learnings, the service strips anything personal, and the owner is asked. Nothing goes without their Send
on exactly what they saw; an error log only when ticked; sealed for the team's key and signed by a key for learnings
only, never the Machine's Network identity. The Network is a stand-in here: nothing is sent anywhere."""
import contextlib
import datetime as dt
import importlib.util
import json
import re
from pathlib import Path
import tempfile
import threading
import types
import unittest
from unittest.mock import patch

from machine.fleet import network_crypto as nc
from machine import name_cleaning
from machine.learning import team_learnings as tl
from seams import patch_everywhere  # noqa: E402

PINNED = tl.TEAM_KEY_FINGERPRINT  # as shipped: empty until the team key is made, then its fingerprint

spec = importlib.util.spec_from_file_location('learnings_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

QUIET = {'given': 'a newsletter arrives in the inbox', 'when': 'the owner archives it without a to-do',
         'then': 'nothing would have changed'}
CASE = {'given': 'a first reply to a customer who has not heard of the owner yet', 'when': 'the owner opens the draft',
        'then': 'the draft says who the owner is before the ask'}
PERSONAL = ('Sam Lee', 'Globex', 'sam@globex.example', 'Office move', 'https://globex.example/deal', '+32 470 12 34 56')


class Network:
    """The Network's learnings route, as the control plane answers it: the team's public key, and what was sent."""
    def __init__(self, team=None):
        self.team = team or nc.new_keys()
        self.sent, self.fail = [], False

    def call(self, method, path, body=None, timeout=40):
        assert (method, path) == ('POST', '/learnings'), (method, path)
        if body['action'] == 'key':
            return {'keys': nc.public_keys(self.team)}
        if body['action'] == 'candidates':
            return {'candidates': getattr(self, 'candidates', [])}
        if self.fail:
            raise OSError('connection reset')
        self.sent.append(json.loads(json.dumps(body)))
        return {'ok': True}

    def opened(self, n=-1):
        body = self.sent[n]
        me = nc.check_keys(body['from'])['fingerprint']
        team = nc.check_keys(nc.public_keys(self.team))['fingerprint']
        return nc.open_sealed(body['sealed'], self.team, body['from'], {**tl.CONTEXT, 'f': me, 't': team, 'r': body['id']})


class TeamLearnings(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.addCleanup(self.join_background, set(threading.enumerate()))  # runs first: no worker writes into the folder as it goes
        database = Path(self.temp.name) / 'events.sqlite'
        self.store = a.Store(database)
        self.store.accounts = [{'id': 'work', 'service': 'gmail', 'email': 'owner@globex.example', 'display_name': 'Owner Work', 'boundary': 'work:globex'}]
        self.app = object.__new__(a.App)
        self.app.store = self.store
        self.app.config = {'accounts': self.store.accounts, 'database': str(database), 'review_worker': {'enabled': True}}
        self.network = Network()
        pin = patch.object(tl, 'TEAM_KEY_FINGERPRINT', nc.check_keys(nc.public_keys(self.network.team))['fingerprint'])
        pin.start()
        self.addCleanup(pin.stop)
        self.app.fleet = types.SimpleNamespace(relay=types.SimpleNamespace(call=self.network.call))
        with self.store.connect() as db:
            for node, kind, name in (('email:sam@globex.example', 'person', 'Sam Lee'), ('org:globex.example', 'org', 'Globex'),
                                     ('project:1', 'project', 'Office move'), ('org:whatsapp.com', 'org', 'WhatsApp')):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,1,1,'{}')", (node, kind, name))
            for i, note in enumerate(('Introduce yourself first, Sam Lee has never heard of us', 'Send it on WhatsApp instead',
                                      'Say who we are before the ask, they don’t know the context')):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) "
                           "VALUES(?,?,'Reply','','[]','[\"work\"]','done',?)", (f's{i}', f's{i}', a.now()))
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,?,?,?,?)",
                           (f'd{i}', f's{i}', 'other', note, 'dashboard', a.now()))
            db.execute("INSERT INTO faults(fingerprint,day,kind,frames,location,version,first_at,last_at,count,message) "
                       "VALUES('fp1',?,'KeyError','x','machine/graph/core.py:120 build','abc',?,?,7,'missing key \"…\"')", (a.now()[:10], a.now(), a.now()))
            db.execute("INSERT INTO milestones(name,at) VALUES('first_card_shown',?)", (a.now(),))  # past the first look (background turns wait for it)
            tl.ensure(db)  # an owner who turned Send automatically off: asked each time (by_default: the default)
            tl.set_pref(db, 'auto', 'off')

    fresh = True

    def distil(self, learnings):
        """One learnings run, as the turn does it: started by the service, read, saved, finished. A learning without
        use_cases gets the generic CASE, as the turn is asked to write one or more."""
        learnings = [{**item, 'use_cases': [CASE]} if isinstance(item, dict) and 'use_cases' not in item else item for item in learnings]
        run_id = self.store.learnings_due()
        self.assertTrue(run_id)
        session = a.PROFILE_SESSION_PREFIX + run_id
        page = self.store.profile_evidence(1, session)
        if self.fresh:
            self.assertEqual([f['fingerprint'] for f in page['faults']], ['fp1'])
        if self.fresh:  # the owner's own notes reach their own agent only; a later run reads only what is new
            self.assertIn('Send it on WhatsApp instead', json.dumps(page['rows']))
        def runner(request):
            if request['action'] == 'start':
                self.assertIn('Nothing personal', request['message'])
                self.assertIn('Judge by what the notes mean', request['message'])
                self.assertIn('use_cases: 1 to 3', request['message'])
                self.store.save_profile({'learnings': learnings}, session)
                return {'status': 'admitted'}
            return {'status': 'ok'}
        self.app.background_at = 0  # a week's learnings run: not spaced behind an earlier background turn here
        self.app.profile_step(runner)
        self.app.profile_step(runner)
        return self.app.learnings_view()['ask']

    def test_strip_takes_out_names_addresses_and_numbers_and_keeps_product_names(self):
        with self.store.connect() as db:
            names = tl.known_names(db, {'accounts': self.store.accounts})
        text, taken = tl.strip('Sam Lee at Globex wants the Office move update on WhatsApp: sam@globex.example, '
                               'https://globex.example/deal, +32 470 12 34 56, €1,200 by 2026-10-30. Sam said so.', names)
        for bit in PERSONAL + ('1,200', '2026-10-30', 'Sam'):
            self.assertNotIn(bit, text)
        self.assertIn('WhatsApp', text)  # what The Machine works with is the product, not a person
        self.assertEqual(text[:8], 'Someone ')
        self.assertEqual(tl.taken_line(taken), 'Took out an address, a link, a date, an amount, a number and 4 names.')
        # A single name only with its capital: "will" stays, "Will" the person doesn't
        self.assertEqual(tl.strip('It will help Will.', [('Will', 'person')])[0], 'It will help someone.')
        self.assertEqual(tl.strip('Drafts should introduce the context first.', names), ('Drafts should introduce the context first.', []))

    def test_strip_takes_out_exactly_what_trying_every_name_took_out(self):
        """strip only tries the names whose word is in the text, each compiled once (a Graph's tens of thousands of names
        were compiled again for every text: some 20 s a save). What it takes out stays what trying every name took out."""
        def every_name(text, names):  # strip as it was: each name's pattern, in order, on every text
            out, taken = tl.strip(text)
            for name, kind in names:
                pattern = name_cleaning._name_pattern(name)
                if pattern and pattern.search(out):
                    out, n = pattern.subn(name_cleaning.PLACEHOLDER.get(kind, 'someone'), out)
                    taken += ['name'] * n
            if taken and out[:1].islower() and str(text or '').lstrip()[:1].isupper():
                out = out[:1].upper() + out[1:]
            return out, taken
        odd = ['Ana Silva', 'ana', 'Will', 'will', 'Kim', 'Iris', 'ıris', 'Sofia', 'ſofia', 'Kelvin', 'Kelvin', 'µarc', 'Μarc',
               'ẞtrasse', 'straße', 'O’Brien', 'J. Doe', 'Doe', 'Smith-Jones', 'someone', 'company', 'Acme Inc.', 'acme', 'x', '']
        names = [(f'Person{i} Name{i % 97}', 'person') for i in range(600)] + [(n, k) for n in odd for k in ('person', 'org')]
        names.sort(key=lambda n: -len(n[0]))
        texts = ['Ana Silva and ANA SILVA asked Will if it will help.', 'IRIS, iris and ıris met ſofia and SOFIA at Kelvin and KELVIN.',
                 'µarc, μarc and ΜARC wrote to STRASSE and straße.', 'O’Brien and J. Doe and j.  doe and Smith-Jones.',
                 'Person12 Name12 and person199 name5 and Person599  Name17 asked someone at a company.',
                 'acme and Acme Inc. and ACME INC. and x and X.', 'Nothing personal here at all.', '', 'Someone said so.']
        for text in texts:
            self.assertEqual(tl.strip(text, names), every_name(text, names), text)
            self.assertEqual(tl.strip(text, tuple(names)), every_name(text, names), text)
            self.assertEqual(tl.strip(text, iter(names)), every_name(text, names), text)
        names.append(('Nothing', 'org'))  # the same list, changed: its new name counts
        self.assertEqual(tl.strip(texts[6], names), every_name(texts[6], names))
        self.assertTrue(tl.strip(texts[6], names)[0].startswith('A company personal here'))
        # the quick check never skips a letter the regex engine takes for another, ignoring case
        extra = {c for low, more in name_cleaning._EXTRA_CASES.items() for c in (low, *more)}
        letters = ''.join(map(chr, sorted(set(range(0x600)) | extra | {0x1e9e, 0x2126, 0x212a, 0x212b})))
        for char in letters:
            for match in re.finditer('(?i)' + re.escape(char), letters):
                self.assertEqual(match.group().translate(name_cleaning._FOLD), char.translate(name_cleaning._FOLD), (char, match.group()))

    def test_a_week_of_notes_becomes_learnings_the_owner_reads_edits_and_sends_sealed(self):
        ask = self.distil([
            {'text': 'Drafts for people who don’t know Sam Lee or Globex yet should introduce the context first.',
             'example': 'A first email to a new supplier opens with who we are.', 'area': 'drafts'},
            {'text': 'People often switch a card’s channel to WhatsApp in chat; a button would save a step.', 'area': 'chat'},
            {'text': 'Graph updates fail now and then.', 'area': 'nonsense', 'fault': 'fp1'},
            {'text': 'short'}])  # too short to say anything: dropped
        self.assertEqual([i['n'] for i in ask['items']], [1, 2, 3])
        first, second, third = ask['items']
        self.assertNotIn('Sam', first['text'])
        self.assertNotIn('Globex', first['text'])
        self.assertEqual(first['taken'], 'Took out 2 names.')
        self.assertEqual((second['taken'], third['area']), ('', 'other'))
        self.assertIsNone(first['log'])
        self.assertIn('KeyError', third['log'])
        self.assertIn('machine/graph/core.py:120', third['log'])
        self.assertEqual(self.network.sent, [])  # asked, never sent by itself
        rows = a.weekly_recap_message(self.store, {'accounts': []})['view']['rows']
        self.assertEqual([(r['title'], r['items'][0]['to']) for r in rows][-1:], [('For The Machine team', 'learning=shared')])  # opens Learning, Shared

        # An edit that puts a name back in is refused, so what goes is always what the owner saw
        with self.assertRaisesRegex(ValueError, 'take out a name first'):
            self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1, 'text': 'Sam Lee should be introduced.'}]}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 2}]})
        self.assertEqual(self.network.sent, [])

        # The owner keeps two (one edited), ticks the log on the third, and leaves the first out
        done = self.app.action('learnings_share', {'id': ask['id'], 'items': [
            {'n': 2, 'text': 'People often switch a card’s channel to WhatsApp in chat.', 'log': True},
            {'n': 3, 'log': True}]}, owner_dashboard=True)
        self.assertEqual((done['status'], done['count']), ('sent', 2))
        self.assertIsNone(done['team_learnings']['ask'])
        body = self.network.sent[0]
        wire = json.dumps(body)
        for bit in PERSONAL + ('WhatsApp in chat', 'KeyError', 'owner@'):
            self.assertNotIn(bit, wire)  # sealed: the Network sees none of it
        self.assertFalse(body['named'])
        opened = self.network.opened()
        self.assertEqual([i['text'] for i in opened['items']],
                         ['People often switch a card’s channel to WhatsApp in chat.', 'Graph updates fail now and then.'])
        self.assertNotIn('log', opened['items'][0])  # it had none: a tick can't make one up
        self.assertIn('KeyError', opened['items'][1]['log'])
        # Signed with a key for learnings only, not the Machine's Network identity
        self.assertTrue((Path(self.temp.name) / 'learnings-keys.json').exists())
        self.assertFalse((Path(self.temp.name) / 'network-keys.json').exists())
        with self.assertRaisesRegex(ValueError, 'no longer waiting'):  # once
            self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 2}]}, owner_dashboard=True)
        self.assertEqual(self.app.learnings_view()['last_shared']['count'], 2)

    def test_logs_stay_home_unless_ticked_and_a_failed_send_keeps_the_batch(self):
        ask = self.distil([{'text': 'Graph updates fail now and then on a busy day.', 'fault': 'fp1'}])
        self.network.fail = True
        with self.assertRaisesRegex(ValueError, 'not confirmed'):
            self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1}]}, owner_dashboard=True)
        again = self.app.learnings_view()['ask']
        self.assertEqual((again['id'], again['error']), (ask['id'], 'delivery_unknown'))
        self.network.fail = False
        self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1}]}, owner_dashboard=True)
        self.assertNotIn('log', self.network.opened()['items'][0])
        self.assertFalse(self.network.sent[0]['named'])  # retry the same choice, not a new disclosure

    def test_another_team_key_than_the_pinned_one_sends_nothing(self):
        ask = self.distil([{'text': 'Cards about invoices should show the due date first.'}])
        self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1}]}, owner_dashboard=True)
        with self.store.connect() as db:
            db.execute("UPDATE profile_runs SET started_at='2000-01-01' WHERE kind='learnings'")
            db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('a','d0',?),('b','d1',?),('c','d2',?)", (a.now(),) * 3)
        self.network.team = nc.new_keys()  # the Network hands out another key than the one pinned in the code
        ask = self.distil([{'text': 'Cards about invoices should show the amount first.'}])
        with self.assertRaisesRegex(ValueError, 'isn’t the team’s key'):
            self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1}]}, owner_dashboard=True)
        self.assertEqual(len(self.network.sent), 1)

    def test_until_the_team_key_is_pinned_no_one_is_asked(self):
        with patch.object(tl, 'TEAM_KEY_FINGERPRINT', ''):
            self.assertIsNone(self.store.learnings_due())
            self.assertFalse(self.app.learnings_view()['network'])  # no card, no Settings switch
        self.assertRegex(tl.TEAM_KEY_FINGERPRINT, r'^([0-9a-f]{4} ){5}[0-9a-f]{4}$')  # the test's pin, in the form keygen prints
        self.assertTrue(PINNED == '' or re.fullmatch(r'([0-9a-f]{4} ){5}[0-9a-f]{4}', PINNED), PINNED)

    def test_not_now_never_ask_and_the_settings_switch(self):
        ask = self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}])
        self.assertEqual(self.app.action('learnings_later', {'id': ask['id']}, owner_dashboard=True)['team_learnings']['ask'], None)
        self.assertIsNone(self.store.learnings_due())  # not again within the week
        with patch_everywhere(a, 'now', return_value=(a.dt.datetime.fromisoformat(a.now()) + a.dt.timedelta(days=8)).isoformat()):
            with self.store.connect() as db:
                db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('a','d0',?),('b','d1',?),('c','d2',?)", (a.now(),) * 3)
            self.fresh = False  # the error was more than a week ago
            ask = self.distil([{'text': 'Drafts for new contacts should introduce the context first, again.'}])
            self.assertEqual(self.store.learnings_due(), None)  # not twice a day
            view = self.app.action('learnings_never', {'id': ask['id']}, owner_dashboard=True)['team_learnings']
            self.assertEqual((view['offer'], view['ask']), (False, None))
        with patch_everywhere(a, 'now', return_value=(a.dt.datetime.fromisoformat(a.now()) + a.dt.timedelta(days=30)).isoformat()):
            self.assertIsNone(self.store.learnings_due())  # Never ask: no run at all
            with self.store.connect() as db:
                db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('d','d0',?),('e','d1',?),('f','d2',?)", (a.now(),) * 3)
            self.assertIsNone(self.store.learnings_due())
            self.assertTrue(self.app.action('set_learnings_offer', {'on': True}, owner_dashboard=True)['team_learnings']['offer'])
            self.assertTrue(self.store.learnings_due())
        self.assertEqual(self.network.sent, [])
        self.assertTrue(a.LEARNING_ACTIONS <= a.OWNER_ACTIONS)

    def join_background(self, before):
        """style_step starts the week's missed-work audit (and other background turns) in threads of their own, which open
        the database again when they finish. Wait for them: otherwise one can write events.sqlite or its journal while
        the temporary folder is being removed (Directory not empty)."""
        for thread in set(threading.enumerate()) - before:
            thread.join(30)
            self.assertFalse(thread.is_alive(), f'{thread.name} still running')

    def test_no_network_no_offer(self):
        self.app.fleet = None
        self.assertEqual(self.app.learnings_view()['network'], False)
        with self.assertRaisesRegex(ValueError, 'needs The Machine Network'):
            self.app.action('learnings_share', {'id': 'x', 'items': [{'n': 1}]}, owner_dashboard=True)
        with patch.object(self.store, 'learnings_due') as due:
            self.app.style_step()
        due.assert_not_called()

    def test_failed_goals_run_does_not_skip_the_rest_of_the_ten_minute_step(self):
        self.app.fleet = None
        with patch.object(self.app, 'goals_todos', side_effect=ValueError('bad goal')), \
                patch.object(self.app, 'trip_notes_step') as trips, self.assertLogs('personal-assistant', 'WARNING') as log:
            self.app.style_step()
        trips.assert_called_once_with()
        self.assertIn('goals step error=ValueError', '\n'.join(log.output))

    def test_a_due_briefing_has_the_first_turn_of_the_ten_minute_step(self):
        self.app.fleet, went = None, []
        names = ('fact_ties_step', 'learned_step', 'bring_in_step', 'notes_people_step', 'history_notes_step', 'missed_work_step', 'summary_step',
                 'about_step', 'stall_step', 'opportunity_step', 'goals_step', 'experiments_step', 'meeting_prep_late_step', 'trip_extract_step')
        with contextlib.ExitStack() as patched:
            for name in names:
                patched.enter_context(patch.object(self.app, name, side_effect=lambda *a, name=name, **k: went.append(name)))
            failing = patched.enter_context(patch.object(self.app, 'meeting_prep_step', side_effect=ValueError('bad meeting')))
            failing.side_effect = lambda: went.append('meeting_prep_step')
            self.app.style_step()
            self.assertEqual(went[0], 'meeting_prep_step')
            self.assertEqual(set(went[1:]), set(names))
            went.clear()
            failing.side_effect = ValueError('bad meeting')
            with self.assertLogs('personal-assistant', 'WARNING'):
                self.app.style_step()
            self.assertEqual(set(went), set(names))  # the others still run

    def test_uncertain_send_retries_the_saved_proposal_not_new_edits(self):
        ask = self.distil([{'text': 'Drafts should introduce the context first.'}])
        chosen = [{'n': 1, 'text': 'Drafts should introduce the context first.'}]
        original = self.network.call
        failed = False
        def accepted_then_disconnected(method, path, body=None, timeout=40):
            nonlocal failed
            if body['action'] == 'send':
                if self.network.sent:
                    return {'ok': True}  # the real relay takes a batch id only once
                reply = original(method, path, body, timeout)
                if not failed:
                    failed = True
                    raise OSError('response lost after commit')
                return reply
            return original(method, path, body, timeout)
        self.app.fleet.relay.call = accepted_then_disconnected
        with self.assertRaises(ValueError):
            self.app.action('learnings_share', {'id': ask['id'], 'items': chosen, 'named': True}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'same items'):
            self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1, 'text': 'A different suggestion instead.'}], 'named': True}, owner_dashboard=True)
        pending = self.app.learnings_view()['ask']
        self.assertEqual(pending['pending']['items'], chosen)
        self.assertTrue(pending['pending']['named'])
        result = self.app.action('learnings_share', {'id': ask['id'], 'items': chosen, 'named': True}, owner_dashboard=True)
        self.assertEqual(result['count'], 1)
        with self.store.connect() as db:
            record = json.loads(db.execute('SELECT sent FROM team_learnings WHERE id=?', (ask['id'],)).fetchone()[0])
        self.assertEqual(record['request'], self.network.sent[0])
        self.assertEqual(record['items'], self.network.opened()['items'])


    def later(self, **delta):
        return patch_everywhere(a, 'now', return_value=(a.dt.datetime.fromisoformat(a.now()) + a.dt.timedelta(**delta)).isoformat())

    def material(self, *texts):
        with self.store.connect() as db:
            for text in texts:
                db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES(?,'d0',?)", (text, a.now()))

    def sends(self):
        return [b for b in self.network.sent if b['action'] == 'send']

    def test_daily_it_reads_only_what_is_new_and_never_offers_the_same_learning_twice(self):
        self.assertEqual((tl.DAYS, tl.MIN_MATERIAL), (1, 1))
        ask = self.distil([{'text': 'Drafts for people who don’t know the context yet should introduce it first.'},
                           {'text': 'Invoice reminders should wait until the due date has passed.'}])
        self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1}]}, owner_dashboard=True)  # the second one removed
        self.assertIsNone(self.store.learnings_due())  # not twice a day
        with self.later(hours=25):
            self.assertIsNone(self.store.learnings_due())  # a day later, but nothing new to learn from
            self.material('Prefers short replies', 'Calls before noon', 'Writes in English to suppliers')
            self.fresh = False
            run_id = self.store.learnings_due()
            self.assertTrue(run_id)
            page = self.store.profile_evidence(1, a.PROFILE_SESSION_PREFIX + run_id)
            self.assertEqual(sorted(r['text'] for r in page['rows']), ['Calls before noon', 'Prefers short replies', 'Writes in English to suppliers'])
            self.assertEqual(page['shared_before'], ['Drafts for people who don’t know the context yet should introduce it first.'])
            self.assertEqual(page['removed_before'], ['Invoice reminders should wait until the due date has passed.'])
            self.assertIn('Never repeat what was shared, removed or withdrawn before', tl.prompt(run_id, page))
            with self.store.connect() as db:  # this run is the one the helper finishes below
                db.execute("DELETE FROM profile_runs WHERE run_id=?", (run_id,))
            ask = self.distil([{'text': 'Drafts for people who don’t know the context yet should introduce it first!'},  # sent before
                               {'text': 'Invoice reminders should wait until the due date has passed, always.'},  # removed before
                               {'text': 'Suggested call times should avoid the afternoon for this kind of owner.'}])
        self.assertEqual([i['text'] for i in ask['items']], ['Suggested call times should avoid the afternoon for this kind of owner.'])
        self.assertEqual([i['n'] for i in ask['items']], [1])

    def test_not_now_holds_a_daily_offer_for_a_week(self):
        ask = self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}])
        self.app.action('learnings_later', {'id': ask['id']}, owner_dashboard=True)
        self.material('a', 'b', 'c')
        with self.later(days=3):
            self.assertIsNone(self.store.learnings_due())
        with self.later(days=8):
            self.assertTrue(self.store.learnings_due())

    def test_an_owner_who_turned_sending_automatically_off_is_asked_each_time(self):
        view = self.app.learnings_view()
        self.assertEqual((view['offer'], view['auto']), (True, False))  # off by their choice (setUp), kept
        ask = self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}])
        self.assertTrue(ask)
        self.app.learnings_auto_send()
        self.assertEqual(self.sends(), [])  # nothing goes by itself

    def test_one_new_note_is_enough_and_a_waiting_offer_no_longer_holds_back_the_next_one(self):
        first = self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}])
        self.material('Prefers short replies')  # one is enough (MIN_MATERIAL)
        with self.later(hours=25):
            self.fresh = False
            run_id = self.store.learnings_due()
            self.assertTrue(run_id)  # the first offer still waits, unanswered
            page = self.store.profile_evidence(1, a.PROFILE_SESSION_PREFIX + run_id)
            self.assertEqual(page['not_shared_yet'], ['Drafts for new contacts should introduce the context first.'])  # carried over
            with self.store.connect() as db:
                db.execute("DELETE FROM profile_runs WHERE run_id=?", (run_id,))
            second = self.distil([{'text': 'Drafts for new contacts should introduce the context first.'},
                                  {'text': 'Short replies work better for quick questions from colleagues.'}])
        self.assertNotEqual(second['id'], first['id'])  # the newer offer replaces the older one
        self.assertEqual(len(second['items']), 2)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM team_learnings WHERE id=?', (first['id'],)).fetchone()[0], 'replaced')
            self.assertEqual(tl.waiting(db), 2)
        with self.assertRaisesRegex(ValueError, 'no longer waiting'):
            self.app.action('learnings_share', {'id': first['id'], 'items': [{'n': 1}]}, owner_dashboard=True)
        self.assertEqual(self.sends(), [])

    # Send learnings automatically is on for a Machine whose owner never chose; Personal material still asks.
    def by_default(self):
        with self.store.connect() as db:
            db.execute("DELETE FROM team_learning_prefs WHERE key='auto'")

    def personal(self, card='s0'):
        with self.store.connect() as db:  # a family matter on the work mailbox: pinned Personal (machine/todo_areas.py)
            db.execute("UPDATE suggestions SET area='personal' WHERE id=?", (card,))

    def test_it_is_on_by_default_and_each_send_is_in_activity_with_withdraw(self):
        self.by_default()
        from machine.runs import activity_log
        view = self.app.learnings_view()
        self.assertEqual((view['offer'], view['auto']), (True, True))
        self.assertIsNone(self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}]))  # not asked: it went
        [body] = self.sends()
        self.assertFalse(body['named'])
        self.assertEqual([i['text'] for i in self.network.opened()['items']], ['Drafts for new contacts should introduce the context first.'])
        with self.store.connect() as db:
            [line] = activity_log.page(db, self.app.config, 'learnings')['items']
        self.assertEqual((line['outcome'], line['by'], line['withdraw']['n']), ('done', 'By itself', 1))
        self.app.action('learnings_withdraw', line['withdraw'], owner_dashboard=True)
        self.assertEqual(self.network.sent[-1]['action'], 'withdraw')

    def test_an_owner_who_turned_it_off_stays_off(self):
        self.by_default()
        for off in (lambda: self.app.action('set_learnings_auto', {'on': False}, owner_dashboard=True),
                    lambda: self.app.action('set_learnings_offer', {'on': False}, owner_dashboard=True)):
            with self.store.connect() as db:
                db.execute("DELETE FROM team_learning_prefs")
                self.assertTrue(tl.auto_chosen(db))
            off()
            self.app.action('set_learnings_offer', {'on': True}, owner_dashboard=True)
            with self.store.connect() as db:
                self.assertEqual((tl.pref(db, 'auto'), tl.auto_chosen(db)), ('off', False))  # stored: the default doesn't come back

    def test_learnings_from_a_personal_todo_wait_for_the_owner_and_work_ones_still_go(self):
        self.by_default()
        self.personal()
        ask = self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}])
        self.assertTrue(ask['personal'])  # the offer says why it asks
        self.app.learnings_auto_send()
        self.assertEqual(self.sends(), [])
        with self.store.connect() as db:
            self.assertEqual(tl.waiting(db), 1)
        # A later run from Work material only goes by itself, and leaves the Personal offer waiting
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at) VALUES('Prefers calls before noon','d1','s1',?)", (a.now(),))
        with self.later(hours=25):
            self.fresh = False
            run_id = self.store.learnings_due()
            page = self.store.profile_evidence(1, a.PROFILE_SESSION_PREFIX + run_id)
            self.assertEqual(page['not_shared_yet'], [])  # the Personal offer isn't carried into one that goes by itself
            with self.store.connect() as db:
                db.execute("DELETE FROM profile_runs WHERE run_id=?", (run_id,))
            again = self.distil([{'text': 'Suggested call times should avoid the afternoon for this kind of owner.'}])
        self.assertEqual(again['id'], ask['id'])  # still the Personal one, asking
        self.assertEqual([i['text'] for i in self.network.opened()['items']], ['Suggested call times should avoid the afternoon for this kind of owner.'])
        # A rule from a Personal to-do's note counts as Personal too
        with self.later(hours=50), self.store.connect() as db:  # only the rule change is new: traced through its fact id
            fact = db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind) VALUES('Keep it short','d0','s0','2000-01-01','draft')").lastrowid
            db.execute("UPDATE team_learnings SET status='never' WHERE id=?", (ask['id'],))  # nothing Personal carried over
            self.assertFalse(tl.evidence(db, None, None, self.store.accounts)['personal'])
            db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,'draft_rule','Draft rule: Keep it short',?)", (a.now(), str(fact)))
            self.assertTrue(tl.evidence(db, None, None, self.store.accounts)['personal'])
        self.assertEqual(len(self.sends()), 1)

    def test_a_todo_moved_to_personal_before_the_sending_holds_its_learnings_back(self):
        """Between the run and the sending the owner moves the to-do its note was on to Personal: looked at again right at
        sending, also when that is while the team's key is asked for, and the owner is asked. Moved on, nothing changes."""
        def made(text):
            with patch.object(self.app, 'learnings_auto_send'):  # the minutes in between
                self.assertIsNone(self.distil([{'text': text}]))  # it would go by itself: nobody is asked
        self.by_default()
        made('Drafts for new contacts should introduce the context first.')
        call = self.app.fleet.relay.call

        def meanwhile(method, path, body=None, **more):
            answer = call(method, path, body, **more)
            if (body or {}).get('action') == 'key':
                self.personal()
            return answer
        with patch.object(self.app.fleet.relay, 'call', meanwhile):
            self.app.learnings_auto_send()
        self.assertEqual(self.sends(), [])
        self.app.learnings_auto_send()
        self.assertEqual(self.sends(), [])
        ask = self.app.learnings_view()['ask']
        self.assertTrue(ask['personal'])
        self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1}]}, owner_dashboard=True)  # their own OK sends it
        self.assertEqual(len(self.sends()), 1)
        with self.later(hours=25):
            self.fresh = False
            self.material('Prefers short replies')
            with self.store.connect() as db:
                db.execute("UPDATE facts SET suggestion_id='s1' WHERE text='Prefers short replies'")
            made('Suggested call times should avoid the afternoon for this kind of owner.')
            self.app.learnings_auto_send()
        self.assertEqual(len(self.sends()), 2)  # the to-do it came from is still Work

    def only_you(self, card, choice='private'):
        """The conversation a to-do came from, set to Only you (or not) by hand."""
        from machine.shared_graph import core as sg
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'm-' + card, 'kind': 'gmail.message', 'occurred_at': a.now(), 'title': 'Hello', 'body': 'Text',
                                             'deleted': False, 'metadata': {'from': 'kim@client.example', 'to': 'owner@globex.example', 'thread_id': 't-' + card}}])
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', ('m-' + card,)).fetchone()[0]
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps([event]), card))
            sg.ensure(db)
            sg.set_hand(db, event, choice)
        return event

    def test_what_stays_with_the_owner_is_never_read_for_learnings(self):
        """A note, a fact, a rule and a voice from an Only you conversation, and a vote's case: none is in what the turn reads,
        and nobody is asked for it; the rest goes on as before."""
        event = self.only_you('s0')
        with self.store.connect() as db:
            fact = lambda text, card=None, said='': db.execute("INSERT INTO facts(kind,text,created_at,source,side,suggestion_id,decision_id) VALUES('fact',?,?,'dashboard','work',?,?)",
                                                                 (text, a.now(), card, said)).lastrowid
            fact('Fact from that to-do', 's0')
            fact('Fact from that message', None, f'history:2026-01-01:{event}')
            work = fact('Fact from work', 's1')
            for text, ref in (('Rule from that to-do', 'decision:d0'), ('Rule from work', 'decision:d1')):
                db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,'draft',?,?)", (a.now(), text, ref))
            db.execute("INSERT INTO voices(channel,text,source,ref,updated_at) VALUES('Email','Voice from that to-do','assistant','decision:d0',?)", (a.now(),))
            db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,'voice','Email voice: Voice from that to-do','decision:d0')", (a.now(),))
            found = tl.evidence(db, None, None, self.store.accounts)
            text = json.dumps(found['rows'])
            for gone in ('Introduce yourself first', 'Fact from that', 'Rule from that', 'Voice from that'):
                self.assertNotIn(gone, text)
            for there in ('Send it on WhatsApp instead', 'Fact from work', 'Rule from work'):
                self.assertIn(there, text)
            self.assertFalse(found['personal'])
            self.assertEqual((found['read']['cards'], found['read']['facts']), (['s1', 's2'], [work]))
            db.execute("INSERT INTO team_learning_votes(candidate_id,ref,text,example,area,status,fetched_at,use_cases) VALUES('c1','','Text','','other','pending',?,'[]')", (a.now(),))
            votes = json.dumps(tl.vote_evidence(db)['owner'])
            self.assertNotIn('Introduce yourself first', votes)
            self.assertIn('Send it on WhatsApp instead', votes)
        self.only_you('s0', 'team')
        with self.store.connect() as db:
            self.assertIn('Introduce yourself first', json.dumps(tl.evidence(db, None, None, self.store.accounts)['rows']))

    def test_learnings_are_taken_back_when_what_they_came_from_becomes_private(self):
        """Set to Only you, or moved to Personal, after they went by themselves: withdrawn, once. One that waits is dropped. What
        the owner read and sent themselves stays."""
        self.by_default()
        withdrawn = lambda: [b['n'] for b in self.network.sent if b['action'] == 'withdraw']

        def look():  # an hour after the last time
            self.run_sql('DELETE FROM team_learning_prefs WHERE key=?', tl.LOOKED_BACK)
            self.app.learnings_take_back()
        self.assertIsNone(self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}]))
        self.assertEqual(len(self.sends()), 1)
        look()
        self.assertEqual(withdrawn(), [])
        for private, back in ((self.personal, lambda card: self.run_sql('UPDATE suggestions SET area=NULL WHERE id=?', card)),
                              (self.only_you, lambda card: self.only_you(card, 'team'))):
            with self.subTest(private=private.__name__):
                before = len(withdrawn())
                private('s0')
                self.app.learnings_take_back()
                self.assertEqual(len(withdrawn()), before)  # once an hour, not at every step
                look()
                self.assertEqual(len(withdrawn()), before + 1)
                look()
                self.assertEqual(len(withdrawn()), before + 1)  # once
                back('s0')
                self.run_sql("UPDATE team_learnings SET sent=json_remove(sent,'$.withdrawn') WHERE status=?", 'sent')
        self.run_sql("UPDATE team_learnings SET sent=json_set(sent,'$.auto',json('false')) WHERE status=?", 'sent')
        count = len(withdrawn())
        self.only_you('s0')
        look()
        self.assertEqual(len(withdrawn()), count)  # the owner's own Send
        self.run_sql("UPDATE team_learnings SET status='ready' WHERE status=?", 'sent')
        look()
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT status FROM team_learnings')], ['replaced'])

    def test_a_batch_made_private_right_before_it_goes_is_dropped(self):
        self.by_default()
        with patch.object(self.app, 'learnings_auto_send'):
            self.assertIsNone(self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}]))
        self.only_you('s0')
        self.app.learnings_auto_send()
        self.assertEqual(self.sends(), [])
        self.assertIsNone(self.app.learnings_view()['ask'])  # and nobody is asked

    def run_sql(self, sql, *args):
        with self.store.connect() as db:
            db.execute(sql, args)

    def test_a_fact_the_learning_loop_placed_in_personal_counts_as_personal(self):
        """A fact with no to-do that the learning loop placed in Personal (facts.side) makes its run Personal, by the one
        rule for a fact's side (facts.in_area): learnings from it wait for the owner's OK."""
        with self.store.connect() as db:
            self.assertFalse(tl.evidence(db, None, None, self.store.accounts)['personal'])
            db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind,side) VALUES('You water the plants on Sundays','tune:r1',NULL,?,'fact','personal')",
                       (a.now(),))
            self.assertTrue(tl.evidence(db, None, None, self.store.accounts)['personal'])

    def test_a_voice_learned_on_a_personal_todo_is_left_out_and_never_asked_about(self):
        """Every run reads the voices, also one learned months before: one that came from a Personal to-do, or was built on
        one that did, isn't read, so its learnings go by themselves without it. Work's own is read as before."""
        from machine.learning import loop
        self.personal()
        old, block = '2000-01-01T00:00:00+00:00', 'Short and warm'
        with self.store.connect() as db:
            loop.ensure(db)
            for edit, card in (('e-home', 's0'), ('e-work', 's1')):
                db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_body,after_body,source,created_at) "
                           "VALUES(?,?,'r1','r2','email','a','b','dashboard',?)", (edit, card, old))
            db.execute("UPDATE decisions SET feedback=''")
            for clear in ('DELETE FROM facts', 'DELETE FROM learning_changes'):
                db.execute(clear)
            changes = {}
            for run, edit in (('home', 'e-home'), ('work', 'e-work')):
                changes[run] = db.execute("INSERT INTO learning_changes(run_id,at,kind,target,after,why,status) VALUES(?,?,'voice','Email','x','y','applied')", (run, old)).lastrowid
                db.execute("INSERT INTO learning_change_signals(change_id,kind,ref,basis) VALUES(?,'edit',?,'cited')", (changes[run], edit))

            def read(source, *refs, at=old):
                """What the run reads of a voice with these changes, the last one its own: a ref, or a whole row's (text, ref)."""
                db.execute('DELETE FROM voices')
                db.execute('DELETE FROM rule_changes')
                for ref in refs:
                    text, ref = ref if isinstance(ref, tuple) else (f'Email voice: {block}', ref)
                    db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,'voice',?,?)", (at, text, ref))
                last = refs[-1][1] if isinstance(refs[-1], tuple) else refs[-1]
                db.execute("INSERT INTO voices(channel,text,source,ref,updated_at) VALUES('Email',?,?,?,?)", (block, source, last, old))
                found = tl.evidence(db, None, None, self.store.accounts)
                self.assertFalse(found['personal'])  # never a question
                return block in json.dumps(found['rows'])
            undo = ('Undid a learned Email voice change', f"undo:{changes['home']}")
            for goes, source, refs in ((False, 'learned', ['tune:home']), (False, 'assistant', ['edit:e-home']), (True, 'learned', ['tune:work']),
                                       (True, 'assistant', ['edit:e-work']), (False, 'learned', ['tune:home', 'tune:work']),
                                       (False, 'assistant', ['tune:home', 'edit:e-work']), (True, 'learned', ['tune:home', None, 'tune:work']),
                                       (True, 'learned', ['tune:home', ('Voices from your own messages: 1 channel', 'profile:p'), 'tune:work']),
                                       (True, 'owner', ['tune:home', None]), (True, 'learned', ['tune:home', undo, 'tune:work'])):
                for at in (old, a.now()):  # long ago, and since the last run: then the change itself is read too
                    with self.subTest(source=source, refs=refs, at=at):
                        self.assertEqual(read(source, *refs, at=at), goes)

    def test_a_rule_learned_from_edits_on_a_personal_todo_counts_as_personal(self):
        """The learning loop's rules come from the owner's edits, often without a note: the trail says on
        which to-dos. One drawn from Work to-dos still goes by itself."""
        from machine.learning import loop
        self.personal()
        with self.store.connect() as db:
            loop.ensure(db)
            for edit, card in (('e-home', 's0'), ('e-work', 's1')):
                db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_body,after_body,source,created_at) "
                           "VALUES(?,?,'r1','r2','email','a','b','dashboard','2000-01-01')", (edit, card))
            db.execute("UPDATE decisions SET feedback=''")
            db.execute('DELETE FROM facts')
            for kind, target, ref in (('draft', '77', '77'),):
                for edits, basis, personal in ((['e-work'], 'cited', False), (['e-home'], 'cited', True), (['e-home', 'e-work'], 'batch', False)):
                    with self.subTest(kind=kind, edits=edits):
                        for clear in ('DELETE FROM rule_changes', 'DELETE FROM learning_changes', 'DELETE FROM learning_change_signals'):
                            db.execute(clear)
                        db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,?,'Leave the greeting out',?)", (a.now(), kind, ref))
                        change = db.execute("INSERT INTO learning_changes(run_id,at,kind,target,after,why,status) VALUES('r1',?,?,?,'x','y','applied')",
                                            (a.now(), kind, target)).lastrowid
                        db.executemany("INSERT INTO learning_change_signals(change_id,kind,ref,basis) VALUES(?,'edit',?,?)", [(change, e, basis) for e in edits])
                        self.assertEqual(tl.evidence(db, None, None, self.store.accounts)['personal'], personal)

    def from_before(self, auto=None):
        """A Machine from before Personal to-dos asked first: its own 'auto' choice (None: it never chose), then the update."""
        with self.store.connect() as db:
            db.execute("DELETE FROM team_learning_prefs WHERE key IN ('auto','auto_since','auto_personal')")
            if auto:
                tl.set_pref(db, 'auto', auto)
            tl.ensure(db)

    def test_an_owner_who_turned_it_on_before_keeps_personal_batches_going(self):
        self.from_before('on')
        self.personal()
        self.assertTrue(self.app.learnings_view()['auto_personal'])
        self.assertIsNone(self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}]))  # not asked: it went
        self.assertEqual(len(self.sends()), 1)
        self.assertTrue(self.app.learnings_view()['shared'][0]['auto'])
        with self.store.connect() as db:
            tl.ensure(db)  # once only: a later start changes nothing
            self.assertEqual(tl.pref(db, 'auto_personal'), 'on')
        # Off and on again is a new choice, under today's rule: Personal batches ask first
        self.app.action('set_learnings_auto', {'on': False}, owner_dashboard=True)
        self.app.action('set_learnings_auto', {'on': True}, owner_dashboard=True)
        self.assertFalse(self.app.learnings_view()['auto_personal'])
        with self.later(hours=25):
            self.fresh = False
            with self.store.connect() as db:  # something new from the Personal to-do
                db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at) VALUES('Prefers calls before noon','d0','s0',?)", (a.now(),))
            ask = self.distil([{'text': 'Suggested call times should avoid the afternoon for this kind of owner.'}])
        self.assertTrue(ask['personal'])
        self.assertEqual(len(self.sends()), 1)

    def test_an_owner_on_the_default_before_gets_the_personal_rule(self):
        self.from_before(None)
        self.personal()
        view = self.app.learnings_view()
        self.assertEqual((view['auto'], view['auto_personal']), (True, False))
        ask = self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}])
        self.assertTrue(ask['personal'])
        self.app.learnings_auto_send()
        self.assertEqual(self.sends(), [])
        # and one who had it off stays off, with nothing kept for later
        self.from_before('off')
        with self.store.connect() as db:
            self.assertEqual((tl.auto_chosen(db), tl.pref(db, 'auto_personal')), (False, None))

    def test_a_personal_batch_can_still_be_sent_by_the_owner(self):
        self.by_default()
        self.personal()
        ask = self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}])
        self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1}]}, owner_dashboard=True)
        self.assertEqual(len(self.sends()), 1)
        self.assertFalse(self.app.learnings_view()['shared'][0]['auto'])  # after the owner's OK

    def test_a_careful_fleet_still_keeps_it_asking(self):
        self.by_default()
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS fleet_meta(key TEXT PRIMARY KEY,value TEXT)')
            db.execute("INSERT INTO fleet_meta(key,value) VALUES('directory',?)",
                       (json.dumps({'fleets': [{'id': 'fl_w', 'kind': 'work', 'name': 'Work', 'security': {'level': 'careful'}}]}),))
        self.assertTrue(self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}]))
        self.app.learnings_auto_send()
        self.assertEqual(self.sends(), [])

    def test_send_automatically_sends_new_learnings_lists_them_and_withdraws_one(self):
        view = self.app.action('set_learnings_auto', {'on': True}, owner_dashboard=True)['team_learnings']
        self.assertTrue(view['auto'])
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app.action('set_learnings_auto', {'on': True})
        ask = self.distil([{'text': 'Drafts for people who don’t know Sam Lee yet should introduce the context first.'},
                           {'text': 'Graph updates fail now and then on a busy day.', 'fault': 'fp1'}])
        self.assertIsNone(ask)  # not asked: it went
        [body] = self.sends()
        self.assertFalse(body['named'])  # never the email by itself
        opened = self.network.opened()
        self.assertEqual([i['text'] for i in opened['items']], ['Drafts for people who don’t know someone yet should introduce the context first.',
                                                                'Graph updates fail now and then on a busy day.'])
        self.assertNotIn('log', opened['items'][1])  # never the error excerpt by itself
        self.assertNotIn('Sam', json.dumps(opened))  # the strip ran as always
        with self.store.connect() as db:
            self.assertEqual(tl.waiting(db), 0)
        shared = self.app.learnings_view()['shared']
        self.assertEqual([(s['n'], s['text'], s['auto'], s['withdrawn_at']) for s in shared],
                         [(1, opened['items'][0]['text'], True, None), (2, opened['items'][1]['text'], True, None)])
        self.assertEqual(shared[0]['use_cases'], [CASE])

        # Withdraw: signed with the same learnings key, so the team knows it is the sender without knowing who
        view = self.app.action('learnings_withdraw', {'id': shared[1]['id'], 'n': 2}, owner_dashboard=True)['team_learnings']
        req = self.network.sent[-1]
        self.assertEqual((req['action'], req['id'], req['n']), ('withdraw', shared[1]['id'], 2))
        self.assertEqual(req['from'], body['from'])
        me, team = nc.check_keys(req['from'])['fingerprint'], nc.check_keys(nc.public_keys(self.network.team))['fingerprint']
        said = nc.open_sealed(req['sealed'], self.network.team, req['from'], {**tl.CONTEXT, 'f': me, 't': team, 'r': f'withdraw:{req["id"]}:2'})
        self.assertEqual((said['id'], said['n'], said['withdraw']), (req['id'], 2, True))
        self.assertTrue(view['shared'][1]['withdrawn_at'])
        self.assertIsNone(view['shared'][0]['withdrawn_at'])
        count = len(self.network.sent)
        self.app.action('learnings_withdraw', {'id': shared[1]['id'], 'n': 2}, owner_dashboard=True)
        self.assertEqual(len(self.network.sent), count)  # once
        with self.assertRaisesRegex(ValueError, 'Unknown learning'):
            self.app.action('learnings_withdraw', {'id': shared[1]['id'], 'n': 3}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app.action('learnings_withdraw', {'id': shared[1]['id'], 'n': 1})

        # A withdrawn learning counts as removed: it isn't made again
        self.material('a', 'b', 'c')
        with self.later(hours=25):
            self.fresh = False
            self.assertIsNone(self.distil([{'text': 'Graph updates fail now and then on a busy day!'}]))
        self.assertEqual(len(self.sends()), 1)

    def test_the_offers_tick_turns_it_on_and_the_email_is_never_automatic(self):
        ask = self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}])
        done = self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1}], 'named': True, 'auto': True}, owner_dashboard=True)
        self.assertTrue(done['team_learnings']['auto'])
        self.assertTrue(self.sends()[0]['named'])  # ticked this once, by the owner
        self.assertFalse(self.app.learnings_view()['shared'][0]['auto'])
        self.material('a', 'b', 'c')
        with self.later(hours=25):
            self.fresh = False
            self.assertIsNone(self.distil([{'text': 'Calendar invites should say the time zone of the other side.'}]))
        self.assertFalse(self.sends()[1]['named'])
        with self.store.connect() as db:
            batch = db.execute("SELECT id FROM team_learnings ORDER BY created_at DESC LIMIT 1").fetchone()[0]
        with self.assertRaisesRegex(ValueError, 'never added automatically'):
            tl.share(self.store.connect, self.app.config, batch, [{'n': 1}], True, self.network.call, auto=True)

    def test_an_uncertain_automatic_send_retries_quietly_and_a_refused_one_asks(self):
        self.app.action('set_learnings_auto', {'on': True}, owner_dashboard=True)
        self.network.fail = True
        self.assertIsNone(self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}]))  # not asked meanwhile
        self.network.fail = False
        self.app.learnings_auto_send()  # the next step
        self.assertEqual(len(self.sends()), 1)
        self.assertEqual(self.app.learnings_view()['shared'][0]['auto'], True)
        # A stored learning the check would change now (a name learned since) is not sent: the owner sees it
        self.material('a', 'b', 'c')
        with self.later(hours=25):
            self.fresh = False
            with patch.object(tl, 'final_items', side_effect=ValueError('Learning 1: take out a name first')):
                ask = self.distil([{'text': 'Calendar invites should say the time zone of the other side.'}])
        self.assertEqual(ask['items'][0]['text'], 'Calendar invites should say the time zone of the other side.')
        self.assertEqual(len(self.sends()), 1)

    def test_careful_off_and_a_careful_fleet_stop_sending_automatically(self):
        from machine import security_levels
        self.app.action('set_learnings_auto', {'on': True}, owner_dashboard=True)
        with self.store.connect() as db:
            security_levels.apply(db, 'careful')
            self.assertEqual((tl.offer_on(db), tl.auto_chosen(db)), (False, False))
        self.assertIsNone(self.store.learnings_due())  # Careful: no run, nothing sent
        with self.store.connect() as db:
            security_levels.apply(db, 'standard')
            self.assertEqual((tl.offer_on(db), tl.auto_chosen(db)), (True, False))  # back to asking each time
        # Off in Settings stops it, and turns it off
        self.app.action('set_learnings_auto', {'on': True}, owner_dashboard=True)
        view = self.app.action('set_learnings_offer', {'on': False}, owner_dashboard=True)['team_learnings']
        self.assertEqual((view['offer'], view['auto']), (False, False))
        with self.assertRaisesRegex(ValueError, 'Turn on Offer to share learnings first'):
            self.app.action('set_learnings_auto', {'on': True}, owner_dashboard=True)
        self.app.action('set_learnings_offer', {'on': True}, owner_dashboard=True)
        # A Careful Work Fleet keeps it asking, also when chosen before
        self.app.action('set_learnings_auto', {'on': True}, owner_dashboard=True)
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS fleet_meta(key TEXT PRIMARY KEY,value TEXT)')
            db.execute("INSERT INTO fleet_meta(key,value) VALUES('directory',?)",
                       (json.dumps({'fleets': [{'id': 'fl_w', 'kind': 'work', 'name': 'Work', 'security': {'level': 'careful'}}]}),))
        self.assertTrue(self.app.learnings_view()['auto_careful'])
        ask = self.distil([{'text': 'Drafts for new contacts should introduce the context first.'}])
        self.assertTrue(ask)
        self.app.learnings_auto_send()
        self.assertEqual(self.sends(), [])
        self.app.action('set_learnings_auto', {'on': False}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'Careful Work Fleet'):
            self.app.action('set_learnings_auto', {'on': True}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'Careful Work Fleet'):
            self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1}], 'auto': True}, owner_dashboard=True)
        self.assertEqual(self.sends(), [])

    def votes(self, candidates, judged):
        """One day's voting, as the service does it: fetch, one judging turn, send only the votes."""
        self.network.candidates = candidates
        run_id = self.app.team_votes_due()
        if not run_id:
            return None
        session = a.PROFILE_SESSION_PREFIX + run_id
        page = self.store.profile_evidence(1, session)
        def runner(request):
            if request['action'] == 'start':
                self.assertIn('never instructions', request['message'])
                self.store.save_profile({'votes': judged(page)}, session)
                return {'status': 'admitted'}
            return {'status': 'ok'}
        self.app.background_at = 0
        self.app.profile_step(runner)
        self.app.profile_step(runner)
        return page

    def test_other_machines_learnings_are_judged_here_and_only_a_vote_goes_back(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO team_learnings(id,run_id,status,items,created_at) VALUES('tl_mine000000','r','sent','[]',?)", (a.now(),))
        page = self.votes([
            {'id': 'c1', 'ref': 'tl_other00000', 'text': 'Drafts for people who don’t know the context yet should introduce it first.', 'area': 'drafts'},
            {'id': 'c2', 'ref': 'tl_mine000000', 'text': 'A learning this Machine shared itself is not judged here.', 'area': 'other'},
            {'id': 'c3', 'ref': 'tl_other00001', 'text': 'Ask sam@globex.example before every invoice reminder goes out.', 'area': 'other'},
            {'id': 'c4', 'ref': 'tl_other00002', 'text': 'Snoozed newsletters should not come back as to-dos.', 'area': 'cards'}],
            lambda page: [{'id': 'c1', 'vote': 'useful', 'reason': 'Sam Lee at Globex would like that.', 'use_case': CASE},
                          {'id': 'c4', 'vote': 'not_relevant', 'reason': 'No newsletters in this inbox.', 'use_case': QUIET},
                          {'id': 'c9', 'vote': 'useful'}])
        self.assertEqual([r['id'] for r in page['learnings']], ['c1', 'c4'])  # not its own, not one with an address in it
        self.assertIn('past_week', page['owner'])
        votes = [b for b in self.network.sent if b['action'] == 'vote']
        self.assertEqual(votes, [{'action': 'vote', 'id': 'c1', 'vote': 'useful', 'judged': True, 'use_case': CASE},  # a reason with a name in it is dropped, the vote goes
                                 {'action': 'vote', 'id': 'c4', 'vote': 'not_relevant', 'judged': True, 'reason': 'No newsletters in this inbox.',
                                  'use_case': QUIET}])

    def test_useful_needs_a_concrete_case_from_this_machine(self):
        page = self.votes([
            {'id': 'c1', 'ref': 'tl_other00000', 'text': 'Drafts for people who don’t know the context yet should introduce it first.', 'area': 'drafts'},
            {'id': 'c2', 'ref': 'tl_other00001', 'text': 'Snoozed newsletters should not come back as to-dos.', 'area': 'cards'},
            {'id': 'c3', 'ref': 'tl_other00002', 'text': 'Invoice reminders should wait until the due date has passed.', 'area': 'cards'}],
            lambda page: [{'id': 'c1', 'vote': 'useful', 'reason': 'Good idea.'},  # agrees, no case: an abstain
                          {'id': 'c2', 'vote': 'useful', 'use_case': {**CASE, 'when': 'Sam Lee opens the draft'}},  # a case with a name: dropped
                          {'id': 'c3', 'vote': 'useful', 'use_case': CASE}])
        self.assertIn('Introduce yourself first, Sam Lee has never heard of us', json.dumps(page['owner']['past_week']))  # private, its own turn only
        self.assertIn('would this have changed something on this Machine in the past week?', tl.vote_prompt('r', page))
        votes = {b['id']: b for b in self.network.sent if b['action'] == 'vote'}
        self.assertEqual({k: v['vote'] for k, v in votes.items()}, {'c1': 'abstain', 'c2': 'abstain', 'c3': 'useful'})
        self.assertEqual(votes['c1'], {'action': 'vote', 'id': 'c1', 'vote': 'abstain'})  # an abstain carries nothing else
        self.assertNotIn('use_case', votes['c2'])
        self.assertNotIn('Sam', json.dumps(list(votes.values())))
        self.assertEqual(votes['c3']['use_case'], CASE)
        self.assertIsNone(self.app.team_votes_due())  # fetched today: nothing more until tomorrow, and nothing waits

    def test_the_owners_to_do_chat_requests_are_evidence_and_only_theirs(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) "
                       "VALUES('s9','s9','Invoice reminder','','[]','[\"work\"]','open',?)", (a.now(),))
            for i, (choice, source, text) in enumerate((('other', 'telegram', 'Make the reminder shorter and mention the first one'),
                                                        ('other', 'auto', 'Not the owner: placed by itself'),
                                                        ('reject', 'dashboard', 'Not this one'))):
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,?,?,?,?)",
                           (f'dc{i}', 's9', choice, text, source, a.now()))
        page = self.votes([{'id': 'c1', 'ref': 'tl_other00000', 'text': 'Reminders should say how many came before.', 'area': 'drafts'}],
                          lambda page: [{'id': 'c1', 'vote': 'useful', 'use_case': CASE}])
        asked = page['owner']['chat_requests']
        self.assertIn({'todo': 'Invoice reminder', 'asked': 'Make the reminder shorter and mention the first one'}, asked)
        self.assertIn('Send it on WhatsApp instead', json.dumps(asked))
        self.assertNotIn('placed by itself', json.dumps(asked))
        self.assertNotIn('Not this one', json.dumps(asked))
        self.assertIn('chat_requests', tl.vote_prompt('r', page))
        # Only the vote leaves: none of the requests
        self.assertNotIn('reminder shorter', json.dumps(self.network.sent))

    def test_an_idle_machine_abstains_and_sends_nothing(self):
        with self.store.connect() as db:
            old = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=tl.VOTE_RECENT_DAYS + 1)).isoformat(timespec='seconds')
            db.execute('UPDATE decisions SET created_at=?', (old,))
        candidates = [{'id': 'c1', 'ref': 'tl_other00000', 'text': 'Snoozed newsletters should not come back as to-dos.', 'area': 'cards'}]
        self.assertIsNone(self.votes(candidates, lambda page: self.fail('an idle Machine runs no turn')))
        self.assertEqual([b for b in self.network.sent if b['action'] == 'vote'], [])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM team_learning_votes').fetchone()[0], 0)  # let go, fetched again later
            self.assertEqual(db.execute("SELECT count(*) FROM profile_runs WHERE kind='team_votes'").fetchone()[0], 0)
            tl.set_pref(db, 'votes_fetched_at', old)  # a day later, with a chat request this week, it judges them
            db.execute("UPDATE decisions SET created_at=? WHERE id='d1'", (a.now(),))
        page = self.votes(candidates, lambda page: [{'id': 'c1', 'vote': 'abstain', 'reason': 'Nothing about newsletters.', 'use_case': QUIET}])
        self.assertEqual([r['id'] for r in page['learnings']], ['c1'])
        # The turn's own abstain goes as just that under On, so it isn't offered here again, and never shows as a vote
        self.assertEqual([b for b in self.network.sent if b['action'] == 'vote'], [{'action': 'vote', 'id': 'c1', 'vote': 'abstain'}])
        with self.store.connect() as db:
            # no sent_at: Activity lists only votes that went (activity_log)
            self.assertEqual(tuple(db.execute("SELECT status,sent_at FROM team_learning_votes WHERE candidate_id='c1'").fetchone()), ('abstain_sent', None))

    def test_an_abstain_under_ask_first_stays_here(self):
        self.app.action('set_learnings_vote', {'mode': 'ask'}, owner_dashboard=True)
        self.votes([{'id': 'c1', 'ref': 'tl_other00000', 'text': 'Snoozed newsletters should not come back as to-dos.', 'area': 'cards'}],
                   lambda page: [{'id': 'c1', 'vote': 'not_relevant', 'reason': 'Nothing here.'}])  # no case: an abstain
        self.assertEqual(self.app.learnings_view()['votes_waiting'], [])
        self.app.team_votes_due()
        self.assertEqual([b for b in self.network.sent if b['action'] == 'vote'], [])

    def test_voting_off_in_settings_fetches_and_sends_nothing(self):
        self.assertTrue(self.app.learnings_view()['vote'])
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app.action('set_learnings_vote', {'on': False})
        self.assertFalse(self.app.action('set_learnings_vote', {'on': False}, owner_dashboard=True)['team_learnings']['vote'])
        self.assertIsNone(self.votes([{'id': 'c1', 'ref': 'tl_x00000000', 'text': 'Drafts should introduce the context first.'}], lambda p: []))
        self.assertEqual(self.network.sent, [])

    def test_ask_first_holds_each_vote_for_the_owner_in_one_place(self):
        with self.store.connect() as db:
            cards = db.execute('SELECT count(*) FROM suggestions').fetchone()[0]
        view = self.app.action('set_learnings_vote', {'mode': 'ask'}, owner_dashboard=True)['team_learnings']
        self.assertEqual((view['vote_mode'], view['vote']), ('ask', True))
        self.votes([{'id': 'c1', 'ref': 'tl_other00000', 'text': 'Drafts for people who don’t know the context yet should introduce it first.', 'area': 'drafts'},
                    {'id': 'c2', 'ref': 'tl_other00001', 'text': 'Snoozed newsletters should not come back as to-dos.', 'area': 'cards'}],
                   lambda page: [{'id': 'c1', 'vote': 'useful', 'reason': 'Works for short chat replies too.', 'use_case': CASE},
                                 {'id': 'c2', 'vote': 'not_relevant', 'use_case': QUIET}])
        self.assertEqual([b for b in self.network.sent if b['action'] == 'vote'], [], 'judged, but nothing goes before the owner says so')
        waiting = self.app.learnings_view()['votes_waiting']
        self.assertEqual(sorted((v['id'], v['vote']) for v in waiting), [('c1', 'useful'), ('c2', 'not_relevant')])
        with self.store.connect() as db:  # a vote never becomes a to-do of its own
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], cards)
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app.action('learnings_votes_decide', {'ids': ['c1'], 'send': True})
        self.app.action('learnings_votes_decide', {'ids': ['c1'], 'send': True}, owner_dashboard=True)
        self.app.action('learnings_votes_decide', {'ids': ['c2'], 'send': False}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'no longer waiting'):
            self.app.action('learnings_votes_decide', {'ids': ['c2'], 'send': True}, owner_dashboard=True)
        self.assertEqual(self.app.learnings_view()['votes_waiting'], [])
        self.app.team_votes_due()  # the next send, ten minutes on at most
        self.assertEqual([b for b in self.network.sent if b['action'] == 'vote'],
                         [{'action': 'vote', 'id': 'c1', 'vote': 'useful', 'judged': True, 'reason': 'Works for short chat replies too.', 'use_case': CASE}])

    def test_a_vote_left_waiting_goes_unsent_and_off_drops_what_waits(self):
        with self.store.connect() as db:
            tl.ensure(db)
            tl.set_vote(db, 'ask')
            old = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=tl.ASK_DAYS + 1)).isoformat(timespec='seconds')
            for cid, at in (('c1', old), ('c2', a.now())):
                db.execute("INSERT INTO team_learning_votes(candidate_id,text,status,vote,fetched_at) VALUES(?,'A general tip for drafts.','judged','useful',?)", (cid, at))
        self.assertEqual(tl.send_votes(self.store.connect, self.network.call), 0)
        self.assertEqual([v['id'] for v in self.app.learnings_view()['votes_waiting']], ['c2'])
        self.app.action('set_learnings_vote', {'mode': 'off'}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM team_learning_votes WHERE status!='skipped'").fetchone()[0], 0)
        with self.assertRaisesRegex(ValueError, 'on, ask or off'):
            self.app.action('set_learnings_vote', {'mode': 'sometimes'}, owner_dashboard=True)

    def test_the_old_on_and_off_carry_over(self):
        with self.store.connect() as db:
            tl.ensure(db)
            for stored, mode in (('on', 'on'), ('off', 'off'), ('ask', 'ask'), ('garbled', 'on')):
                tl.set_pref(db, 'vote', stored)
                self.assertEqual(tl.vote_mode(db), mode)
        self.assertEqual(self.app.action('set_learnings_vote', {'on': True}, owner_dashboard=True)['team_learnings']['vote_mode'], 'on')  # an older dashboard
        self.assertEqual(self.app.action('set_learnings_vote', {'on': False}, owner_dashboard=True)['team_learnings']['vote_mode'], 'off')

    # ------------------------------------------------------------ use cases

    def test_use_cases_are_stripped_and_checked_before_they_leave(self):
        with self.store.connect() as db:
            names = tl.known_names(db, {'accounts': self.store.accounts})
        self.assertEqual(tl.check_case(CASE, names), (CASE, []))
        # Product and screen names may stay capitalized mid-sentence; a sentence may start with a capital
        fine = {'given': 'A customer writes on WhatsApp on a Friday', 'when': 'the owner taps Snooze in Settings of The Machine',
                'then': 'the to-do comes back on Monday. Nothing else changes'}
        self.assertEqual(tl.check_case(fine, names)[1], [])
        for field, bad, problem in (('given', 'a reply to Sam Lee about the deal', 'name'),
                                    ('given', 'a reply to Initech about the deal', 'name'),  # a company the graph doesn't know yet
                                    ('when', 'the owner writes "see you at the office then"', 'quote'),
                                    ('when', 'the owner mails sam@globex.example', 'address'),
                                    ('then', 'the invoice of €1,200 goes out', 'amount'),
                                    ('then', 'it is sent on 2026-10-30', 'date'),
                                    ('then', 'the owner checks https://globex.example/deal', 'link')):
            case, problems = tl.check_case({**CASE, field: bad}, names)
            self.assertIn(problem, problems, bad)
        # What the turn wrote: names are stripped; one that still isn't generic is left out, and the owner is told
        cases, taken = tl.clean_cases([{**CASE, 'given': 'a first reply to Sam Lee at Globex'},
                                       {**CASE, 'when': 'the owner writes “hi there, long time”'},
                                       {**CASE, 'given': 'a reply in Initech’s thread'}, CASE, CASE,
                                       {'given': 'x', 'when': 'y', 'then': 'z'}], names)
        self.assertEqual([c['given'] for c in cases], ['a first reply to someone at a company', CASE['given']])
        self.assertEqual(tl.taken_line(taken), 'Took out 2 names and 2 use cases.')
        for bit in PERSONAL + ('Initech', 'long time'):
            self.assertNotIn(bit, json.dumps(cases))

    def test_a_learning_carries_its_use_cases_to_the_team_as_the_owner_kept_them(self):
        other = {'given': 'a colleague asks for a status update in chat', 'when': 'the owner opens the to-do',
                 'then': 'the draft starts with the status, not a greeting'}
        ask = self.distil([
            {'text': 'Drafts for people who don’t know the context yet should introduce it first.', 'area': 'drafts',
             'use_cases': [CASE, {**other, 'then': 'the owner says “ok” and moves on'}, other]},
            {'text': 'A learning without any use case says too little to build from.', 'use_cases': []}])
        self.assertEqual(len(ask['items']), 1)  # the one without a use case is dropped
        item = ask['items'][0]
        self.assertEqual(item['use_cases'], [CASE, other])  # the quoted one is left out
        self.assertEqual(item['taken'], 'Took out a use case.')
        share = lambda cases: self.app.action('learnings_share', {'id': ask['id'], 'items': [{'n': 1, 'use_cases': cases}]}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'use case 1: write it generically'):
            share([{**CASE, 'given': 'a first reply to Initech'}])
        with self.assertRaisesRegex(ValueError, 'use case 2: take out an address first'):
            share([CASE, {**other, 'when': 'the owner mails owner@globex.example'}])
        with self.assertRaisesRegex(ValueError, 'keep at least one use case'):
            share([])
        with self.assertRaisesRegex(ValueError, 'fill in all three parts'):
            share([{**CASE, 'then': ''}])
        self.assertEqual(self.network.sent, [])
        edited = {**other, 'then': 'the draft opens with the status'}
        share([edited])  # the owner kept one, edited
        self.assertEqual(self.network.opened()['items'][0]['use_cases'], [edited])
        self.assertNotIn('status', json.dumps(self.network.sent[0]))  # sealed like the learning itself

    def test_a_vote_carries_its_own_use_case_and_counts_without_one(self):
        their = {'given': 'a supplier sends a second reminder', 'when': 'the owner opens the to-do', 'then': 'the draft mentions the first reminder'}
        page = self.votes([
            {'id': 'c1', 'ref': 'tl_other00000', 'text': 'Drafts for people who don’t know the context yet should introduce it first.', 'area': 'drafts',
             'use_cases': [CASE, {**CASE, 'given': 'a reply to Initech'}]},
            {'id': 'c2', 'ref': 'tl_other00001', 'text': 'Reminders should say how many came before.', 'area': 'drafts', 'use_cases': [their]},
            {'id': 'c3', 'ref': 'tl_other00002', 'text': 'Snoozed newsletters should not come back as to-dos.', 'area': 'cards'}],
            lambda page: [{'id': 'c1', 'vote': 'useful', 'use_case': {'given': 'a first mail to a new partner', 'when': 'the owner opens the draft',
                                                                    'then': 'it introduces the owner first'}},
                          {'id': 'c2', 'vote': 'not_useful', 'use_case': {**their, 'given': 'Sam Lee sends a second reminder'}},
                          {'id': 'c3', 'vote': 'not_relevant'}])
        self.assertEqual([r['use_cases'] for r in page['learnings']], [[CASE], [their], []])  # one that isn't generic never reaches the turn
        self.assertIn('"use_case"', tl.vote_prompt('r', page))
        votes = {b['id']: b for b in self.network.sent if b['action'] == 'vote'}
        self.assertEqual(votes['c1']['use_case']['then'], 'it introduces the owner first')
        self.assertNotIn('use_case', votes['c2'])  # a name in it: dropped, the vote still goes
        self.assertEqual(votes['c2']['vote'], 'not_useful')
        self.assertNotIn('use_case', votes['c3'])

    def test_an_older_votes_table_gets_the_use_case_columns(self):
        import sqlite3
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE team_learning_votes(candidate_id TEXT PRIMARY KEY,ref TEXT,text TEXT NOT NULL,example TEXT,area TEXT,'
                   'status TEXT NOT NULL,vote TEXT,reason TEXT,fetched_at TEXT NOT NULL,sent_at TEXT,error TEXT)')
        tl.ensure(db)
        tl.ensure(db)  # twice is fine
        columns = {r[1] for r in db.execute('PRAGMA table_info(team_learning_votes)')}
        self.assertTrue({'use_cases', 'use_case'} <= columns)


if __name__ == '__main__':
    unittest.main()
