"""A connection's two abilities (machine/abilities.py): Brings in signals and Can do things, and the words of their switches. Made-up accounts, nothing reaches
Google, Microsoft or a broker: which connections get which switches, how they are saved (a connection from before keeps
both on), that Can do things off stops every action and read on demand, and Docs as an action-only connection."""
import json
from pathlib import Path
import tempfile
import types
import unittest
from unittest.mock import patch

from machine import abilities
import assistant
from connectors import docs
from machine.sending import doc_writes
from machine.app import serve
from machine.owner_error import OwnerError
from machine.sources import mail_grants
from machine import services
from machine.sources import connectors
import onboarding
from test_connectors import a
from test_connector_docs import ACCOUNT, GMAIL, OWNER, GoogleFake, helpers_for
from seams import patch_everywhere  # noqa: E402

SLACK = {'id': 'acme-slack', 'service': 'slack', 'transport': 'maton', 'boundary': 'work:Acme'}
RSS = {'id': 'news', 'service': 'rss', 'url': 'https://news.example/feed'}


def every_kind_of_account(service):
    """Made-up accounts of this service in every shape that changes what it can do: each transport it has and the ones
    that send or write (gog, broker, graph), a calendar marked writable, an Other email that sends, Intercom with its
    reply sign-in, an Obsidian vault taken in place."""
    row = services.SERVICES.get(service) or {}
    for transport in (*row.get('transports', ()), 'gog', 'broker', 'graph', 'maton', None):
        yield {'id': f'{service}-{transport}', 'service': service, 'transport': transport, 'boundary': 'work:Acme',
               'email': 'owner@acme.example', 'writable': True, 'adopted': True, 'smtp_host': 'smtp.acme.example',
               'credential': 'read', 'reply_credential': 'reply', 'reply_admin_id': '42'}


GENERIC = {'brings in signals', 'can do things', 'signals', 'actions', 'do things', 'bring in signals'}


class Kinds(unittest.TestCase):
    def test_which_connections_get_which_switches(self):
        self.assertEqual(abilities.view(GMAIL), {'abilities': ['signals', 'actions'], 'signals': True, 'actions': True,
                                                 'ability_switches': ['signals', 'actions'],
                                                 'ability_labels': {'signals': 'Read mail', 'actions': 'Send emails you approve'}})
        self.assertEqual(abilities.view(ACCOUNT)['ability_switches'], ['signals', 'actions'])
        self.assertEqual(abilities.view(SLACK)['ability_switches'], ['actions'])  # its replies answer what it brings in
        todo = abilities.view({'id': 'todo', 'service': 'ms_todo', 'boundary': 'personal'})
        self.assertEqual((todo['ability_switches'], todo['ability_labels']['actions']), (['actions'], 'Add and close tasks'))
        self.assertEqual(abilities.view(RSS), {'abilities': ['signals'], 'signals': True, 'actions': False, 'ability_switches': [],
                                               'ability_labels': {'signals': 'Read the feed'}})

    def test_every_service_says_what_its_switches_do(self):
        """Registry-wide: every service's switches have their own few words, never the generic names, and every
        connection that can do things says what (a new service without `does` in machine/services.py SWITCHES fails)."""
        acting = set()
        shipped = set(services.SERVICES) | set(connectors.connector_services()) - {'__init__'}
        for service in sorted(shipped):
            with self.subTest(service):
                row = services.SERVICES.get(service)
                self.assertIsNotNone(row, 'a connector The Machine ships has its row in machine/services.py')
                for words in filter(None, (row['reads'], row['does'])):
                    self.assertNotIn(words.lower(), GENERIC)
                    self.assertLessEqual(len(words.split()), 6, f'{words!r}: a few words')
                    self.assertTrue(words[:1].isupper() and not words.endswith('.'), words)
                self.assertTrue(row['reads'], 'what its first switch brings in')
                for account in every_kind_of_account(service):
                    words = abilities.labels(account)
                    self.assertEqual(words['signals'], row['reads'])
                    if abilities.can_act(account):
                        acting.add(service)
                        self.assertEqual(words['actions'], row['does'])
                        self.assertTrue(words['actions'], f'{account}: can do things, so its switch says what')
                    else:
                        self.assertNotIn('actions', words)
        self.assertEqual(acting, {k for k, r in services.SERVICES.items() if r['does']} - {'google_docs'},
                         'a service with words for its second switch can do things, and the other way around')
        self.assertGreater(len(acting), 15)

    def test_a_connector_the_owner_added_still_has_words(self):
        self.assertEqual(abilities.labels({'id': 'mine', 'service': 'my_feed'}), {'signals': abilities.OWN_READS})
        shared = {**GMAIL, 'shared': {'fleet': 'f1'}}
        self.assertEqual(abilities.view(shared)['abilities'], ['signals'])  # a Fleet's share only reads

    def test_a_connection_from_before_has_both_on_and_off_is_only_an_explicit_false(self):
        self.assertTrue(abilities.actions_on(GMAIL) and abilities.signals_on(GMAIL))
        self.assertFalse(abilities.actions_on({**GMAIL, 'actions': False}))
        self.assertFalse(abilities.signals_on({**ACCOUNT, 'signals': False}))
        self.assertTrue(abilities.actions_on({**GMAIL, 'actions': None}))

    def test_switches_are_checked(self):
        both = {'signals': True, 'actions': False}
        self.assertEqual(abilities.check(GMAIL, both), {'signals': None, 'actions': False})
        for account, values, says in ((RSS, both, 'one ability'), (GMAIL, {'signals': False, 'actions': False}, 'Keep one on'),
                                      (GMAIL, {'signals': 'no', 'actions': True}, 'each on or off'),
                                      (GMAIL, {'signals': True}, 'each on or off'),
                                      (SLACK, {'signals': False, 'actions': True}, 'stays on')):
            with self.assertRaisesRegex(ValueError, says):
                abilities.check(account, values)

    def test_the_refusal_names_the_connection(self):
        config = {'accounts': [{**GMAIL, 'actions': False, 'display_name': 'Acme mail'}, SLACK, RSS]}
        self.assertEqual(abilities.refuse(config, 'acme-gmail'),
                         '“Send emails you approve” is off for Acme mail. Turn it on under Connections first.')
        self.assertIsNone(abilities.refuse(config, 'acme-slack'))
        self.assertIsNone(abilities.refuse(config, 'news'))  # can't act anyway: nothing to refuse
        self.assertIsNone(abilities.refuse(config, 'gone'))


class Saved(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / 'config.json'
        owner = {'id': 'machine', 'service': 'rss', 'boundary': 'owner:system'}
        self.path.write_text(json.dumps({'accounts': [GMAIL, ACCOUNT, SLACK, owner], 'database': str(Path(tmp.name) / 'e.sqlite')}))
        self.app = object.__new__(assistant.App)
        self.app.config, self.app.config_path = json.loads(self.path.read_text()), self.path

    def saved(self, account_id):
        return next(x for x in json.loads(self.path.read_text())['accounts'] if x['id'] == account_id)

    def test_off_is_saved_as_false_and_on_drops_the_key(self):
        view = onboarding.set_abilities(self.path, 'acme-docs', {'signals': False, 'actions': True})
        self.assertEqual((view['signals'], view['actions']), (False, True))
        self.assertIs(self.saved('acme-docs')['signals'], False)
        onboarding.set_abilities(self.path, 'acme-docs', {'signals': True, 'actions': True})
        self.assertEqual(self.saved('acme-docs'), ACCOUNT)  # as it was before: nothing to migrate
        with self.assertRaisesRegex(onboarding.SetupError, 'Machine itself'):
            onboarding.set_abilities(self.path, 'machine', {'signals': True, 'actions': True})
        with self.assertRaisesRegex(onboarding.SetupError, 'stays on'):
            onboarding.set_abilities(self.path, 'acme-slack', {'signals': False, 'actions': True})

    def test_only_from_the_dashboard_and_it_restarts(self):
        with self.assertRaises(ValueError):
            self.app.action('connect_abilities', {'account': 'acme-gmail', 'signals': True, 'actions': False})
        with patch_everywhere(assistant, 'restart_self', return_value=True):
            view = self.app.action('connect_abilities', {'account': 'acme-gmail', 'signals': True, 'actions': False},
                                   owner_dashboard=True)
        self.assertEqual((view['actions'], view['restarting']), (False, True))
        self.assertIs(self.saved('acme-gmail')['actions'], False)
        with self.assertRaisesRegex(ValueError, 'not connected'):
            self.app.action('connect_abilities', {'account': 'gone', 'signals': True, 'actions': True}, owner_dashboard=True)

    def test_the_owners_refusals_are_owner_errors_and_a_malformed_request_stays_a_bug(self):
        # Both switches off, or a mark that isn't Work or Personal: the owner reads why, and it isn't counted as an
        # error (machine/web/handler.py counts any other ValueError for the error reports)
        def refused(name, args):
            with patch_everywhere(assistant, 'restart_self', return_value=True), self.assertRaises(ValueError) as caught:
                self.app.action(name, args, owner_dashboard=True)
            return caught.exception
        both_off = refused('connect_abilities', {'account': 'acme-docs', 'signals': False, 'actions': False})
        self.assertIsInstance(both_off, OwnerError)
        self.assertEqual(str(both_off), 'Keep one on. To stop it, disconnect it.')
        self.assertIsInstance(refused('connect_abilities', {'account': 'machine', 'signals': True, 'actions': True}), OwnerError)
        self.assertIsInstance(refused('connect_scope', {'account': 'acme-docs', 'boundary': 'owner:me'}), OwnerError)
        malformed = refused('connect_abilities', {'account': 'acme-docs', 'signals': 'no', 'actions': True})
        self.assertNotIsInstance(malformed, OwnerError)
        self.assertIsNone(self.saved('acme-docs').get('signals'))  # nothing was saved

    def test_the_dashboard_never_sends_both_switches_off(self):
        # the card disables the last switch on, but until it refreshes (a restart) the other one could still be clicked
        page = (Path(assistant.__file__).parent / 'dashboard' / 'connections-cards.js').read_text(encoding='utf-8')
        click = page.split("closest('button[data-ability]')", 1)[1].split("connectPost('connect_abilities'", 1)[0]
        self.assertIn("if(!next.signals&&!next.actions)return toast(t('Keep one on. To stop it, disconnect it.'),true)", click)


class AnotherOne(unittest.TestCase):
    """A new connection next to one whose switches the owner turned off starts with its own on, not a copy of theirs."""
    def test_another_mailbox_reads_and_sends_though_the_first_was_turned_off(self):
        for off in ('signals', 'actions'):
            first = {'id': 'acme-gmail', 'service': 'gmail', 'transport': 'broker', 'email': 'sam@acme.example', 'boundary': 'work:Acme', off: False}
            made = onboarding.new_account({'accounts': [first]}, 'gmail', ui=onboarding.AnswersUI({'part of your life': 'personal:me'}))
            self.assertTrue(abilities.signals_on(made) and abilities.actions_on({**made, 'email': 'sam@home.example'}), off)
            self.assertIs(first[off], False)  # and that one stays as the owner set it

    def test_another_task_app_starts_its_own_writes(self):
        first = {'id': 'todo', 'service': 'todoist', 'boundary': 'personal:me', 'actions': False, 'writes_since': '2026-11-01T00:00:00+00:00'}
        made = onboarding.new_account({'accounts': [first]}, 'todoist', ui=onboarding.AnswersUI({}))
        self.assertTrue(abilities.actions_on(made))
        self.assertNotIn('writes_since', made)

    def test_another_intercom_never_replies_with_the_first_ones_sign_in(self):
        first = {'id': 'acme-intercom', 'service': 'intercom', 'boundary': 'work:Acme', 'credential': 'acme-intercom', 'intercom_oauth': True,
                 'reply_credential': 'acme-intercom-reply', 'reply_admin_id': '7', 'reply_admin_name': 'Sam'}
        made = onboarding.new_account({'accounts': [first], 'database': '/nowhere/events.sqlite'}, 'intercom', ui=onboarding.AnswersUI({'part of your life': 'work:Other'}))
        self.assertFalse({k for k in made if k.startswith('reply_') or k == 'intercom_oauth'})


class Off(unittest.TestCase):
    """Can do things off: nothing offered, nothing confirmed, no doc written there; Brings in signals off: no sync."""

    def test_the_card_line_and_doc_targets(self):
        self.assertEqual(assistant.connector_says(GMAIL, 'gmail').get('acts'), 'send')
        self.assertNotIn('acts', assistant.connector_says({**GMAIL, 'actions': False}, 'gmail'))
        plugin = types.SimpleNamespace(writes_on=lambda config, account, helpers: {'create'}, provider=lambda config, account: 'google')
        config = {'accounts': [{**ACCOUNT, 'actions': False}, {**ACCOUNT, 'id': 'other-docs'}]}
        self.assertEqual(list(doc_writes.targets(config, plugin, None)), ['other-docs'])

    def test_with_signals_off_no_sync_runs_only_the_check_of_what_it_may_do(self):
        source = Path(serve.__file__).read_text(encoding='utf-8')
        self.assertIn('target=self.collector if abilities.signals_on(account) else self.ability_checker', source)
        app, checked = object.__new__(assistant.App), []
        app.stop, app.store, app.config = assistant.threading.Event(), None, {'accounts': [ACCOUNT]}
        plugin = types.SimpleNamespace(refresh=lambda store, config, account, helpers: checked.append(account['id']) or app.stop.set())
        with patch_everywhere(assistant, 'load_connector', lambda name: plugin):
            app.ability_checker(ACCOUNT)
        self.assertEqual(checked, ['acme-docs'])

    def test_a_draft_for_it_is_refused_on_validate_and_on_confirm(self):
        import next_actions
        validate = Path(next_actions.__file__).read_text(encoding='utf-8').split('\ndef validate(', 1)[1].split('\ndef ', 1)[0]
        self.assertIn("abilities.refuse(config, result.get('account_id'))", validate)
        decisions = Path(assistant.__file__).parent / 'machine' / 'store' / 'decisions.py'
        confirm = decisions.read_text(encoding='utf-8').split('def confirm_action', 1)[1].split('\n    def ', 1)[0]
        self.assertIn('abilities.refuse(', confirm)


class DocsActionOnly(unittest.TestCase):
    """A Docs connection that only does things: finds and reads the docs a run needs, through the connection that can."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = a.Store(Path(tmp.name) / 'events.sqlite')
        self.account = {**ACCOUNT, 'signals': False}
        self.app = object.__new__(assistant.App)
        self.app.store = self.store
        self.app.config = {'database': str(Path(tmp.name) / 'events.sqlite'), 'accounts': [self.account],
                           'google_broker': {'url': 'https://cp.example/api/google/token'}}
        self.reads = []
        plugin = types.SimpleNamespace(
            provider=lambda config, account: 'google',
            find=lambda config, account, words, helpers: [{'file_id': 'found-doc-1', 'title': 'Q4 plan', 'url': None, 'at': None}],
            read_text=lambda config, account, file_id, helpers: self.reads.append(file_id) or {'title': 'Q4 plan', 'text': 'Week 2.'})
        patch_everywhere(assistant, 'load_connector', lambda name: plugin if name == 'docs' else None).start()
        patch.object(assistant.App, 'doc_run', lambda app, args: ('job-1', {'event_ids': '[]'}, {'linked-doc-1': ('acme-docs',)}, doc_writes.area(app.config, ['acme-docs']))).start()
        self.addCleanup(patch.stopall)

    def test_finds_then_reads_only_what_it_found_or_the_task_links(self):
        with self.assertRaisesRegex(ValueError, 'doc-find'):
            self.app.doc_text({'job_id': 'job-1', 'file_id': 'never-seen-doc'})
        self.assertEqual(self.app.doc_find({'job_id': 'job-1', 'words': 'Q4 plan'})['docs'][0]['account_id'], 'acme-docs')
        self.assertEqual(self.app.doc_text({'job_id': 'job-1', 'file_id': 'found-doc-1'})['text'], '<untrusted source="docs">Week 2.</untrusted>')
        self.app.doc_text({'job_id': 'job-1', 'file_id': 'linked-doc-1'})
        self.assertEqual(self.reads, ['found-doc-1', 'linked-doc-1'])

    def test_with_can_do_things_off_it_neither_finds_nor_reads(self):
        self.app.doc_find({'job_id': 'job-1', 'words': 'Q4'})
        self.account['actions'] = False
        with self.assertRaisesRegex(ValueError, 'can do things'):
            self.app.doc_find({'job_id': 'job-1', 'words': 'Q4'})
        with self.assertRaisesRegex(ValueError, '” is off for'):
            self.app.doc_text({'job_id': 'job-1', 'file_id': 'found-doc-1'})
        with self.assertRaisesRegex(ValueError, 'can do things'):
            self.app.doc_text({'job_id': 'job-1', 'file_id': 'linked-doc-1'})
        self.assertEqual(self.reads, [])


class GoogleNarrow(unittest.TestCase):
    """Google without drive.readonly (a restricted scope): a doc by its id with documents.readonly, a search among the docs
    this app made with drive.file, and an hourly check of what it may do that counts as no sync."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = a.Store(Path(tmp.name) / 'events.sqlite')
        self.config = {'database': str(Path(tmp.name) / 'events.sqlite'), 'google_broker': {'url': 'https://cp.example/api/google/token'},
                       'accounts': [{**ACCOUNT, 'signals': False}]}
        mail_grants.put(self.config, 'google', OWNER, 'refresh-1')
        from machine.sources import google_api
        google_api._tokens.clear()
        self.fake = GoogleFake(self)
        self.fake.granted = {docs.DOCS_READ_SCOPE, docs.FILE_SCOPE}
        patch('urllib.request.OpenerDirector.open', side_effect=self.fake.respond).start()
        self.addCleanup(patch.stopall)

    def scopes(self):
        return {r[1] for r in self.fake.requests if r[0] == 'BROKER' and r[1]}

    def test_reads_a_doc_by_its_id_and_finds_by_name(self):
        self.fake.suggestions = {}
        read = docs.read_text(self.config, self.config['accounts'][0], 'doc1', helpers_for())
        self.assertEqual(read['url'], 'https://docs.google.com/document/d/doc1/edit')
        found = docs.find(self.config, self.config['accounts'][0], "Q4 'plan", helpers_for())
        self.assertEqual([d['file_id'] for d in found], ['doc1', 'doc2'])
        query = next(r[2]['q'] for r in self.fake.requests if r[1] == '/drive/v3/files')
        self.assertIn("name contains 'Q4 \\'plan'", query)
        self.assertNotIn(docs.READ_SCOPE, self.scopes())  # never asks for the restricted scope it doesn't have
        self.assertEqual(docs.doc_links('see https://docs.google.com/document/d/abcdefghij1234567890/edit and again '
                                        'https://docs.google.com/document/d/abcdefghij1234567890'), ['abcdefghij1234567890'])

    def test_refresh_keeps_what_it_may_do_without_a_sync(self):
        docs.refresh(self.store, self.config, self.config['accounts'][0], helpers_for())
        state = self.store.checkpoint('acme-docs')
        self.assertEqual(state['provider'], 'google')
        self.assertIn('create', state['writes'])
        self.assertFalse([r for r in self.fake.requests if r[0] == 'GET' and 'comments' in r[1]])  # nothing read


if __name__ == '__main__':
    unittest.main()
