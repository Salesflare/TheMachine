"""The same thing changed in two connected systems (machine/routines/twice.py): counted when asked, numbers only. All made up."""
import contextlib
import io
import json
import unittest
from unittest import mock

import cli
import test_time_drains as base
from machine.routines import twice

ACCOUNTS = [{'id': 'tr', 'provider': 'trello', 'scope': 'work'}, {'id': 'sf', 'provider': 'salesforce', 'scope': 'work'}, {'id': 'sh', 'provider': 'shortcut', 'scope': 'work'}]
CONFIG = {'takeover': True, 'accounts': ACCOUNTS}


class Twice(base.Base):
    def both(self, days_ago, name, hours=(10, 11)):
        self.event(days_ago, 'trello.action', name, 'tr', hours[0])
        self.event(days_ago, 'salesforce.opportunity', f'Deal moved: {name}', 'sf', hours[1], opportunity=name)

    def report(self, config=CONFIG):
        with self.store.connect() as db:
            return twice.report(db, config, base.NOW, base.TZ)

    def test_the_same_name_in_two_systems_within_a_day(self):
        for n, d in enumerate((40, 33, 26, 19, 12, 5)):
            self.both(d, f'Harbor {n}')
        self.event(5, 'trello.action', 'harbor  5', 'tr', 15)   # the same thing again that day
        self.event(60, 'trello.action', 'Kitchen', 'tr')
        self.event(57, 'salesforce.opportunity', 'New deal: Kitchen', 'sf', opportunity='Kitchen')  # days later
        self.event(3, 'trello.action', 'Garden', 'tr')
        self.event(3, 'trello.action', 'Garden', 'tr', 12)  # one system only
        self.both(140, 'Long ago')
        self.assertEqual(self.report(), {'systems': 3, 'pairs': [{'systems': ['salesforce', 'trello'], 'times': 6, 'weeks': 6, 'at_once': 0, 'enough': True}]})

    def test_a_link_between_them_and_someone_else_are_told_apart(self):
        self.both(5, 'Harbor', hours=(10, 10))
        self.event(4, 'trello.action', 'Login page', 'tr')
        self.event(4, 'shortcut.move', 'Login page', 'sh', 11, from_me=False)
        self.event(2, 'trello.action', 'Sign up', 'tr')
        self.event(2, 'shortcut.move', 'Sign up', 'sh', 11, from_me=True)
        self.assertEqual([(p['systems'], p['times'], p['at_once'], p['enough']) for p in self.report()['pairs']],
                         [(['salesforce', 'trello'], 0, 1, False), (['shortcut', 'trello'], 1, 0, False)])

    def test_a_personal_connection_is_not_counted(self):
        self.both(5, 'Harbor')
        for side in ({'scope': 'personal'}, {'scope': None}):
            self.assertEqual(self.report({**CONFIG, 'accounts': [{**ACCOUNTS[0], **side}, ACCOUNTS[1]]}), {'systems': 1, 'pairs': []})

    def test_off_and_one_system(self):
        self.both(5, 'Harbor')
        self.assertIsNone(self.report({**CONFIG, 'takeover': False}))
        self.assertIsNone(self.report({'accounts': ACCOUNTS}))
        one = self.report({**CONFIG, 'accounts': ACCOUNTS[:1]})
        self.assertEqual((one, twice.lines(one), twice.lines(None)), ({'systems': 1, 'pairs': []}, [], []))

    def test_the_command_gives_numbers_and_no_names(self):
        self.both(5, 'Harbor')

        def run(*argv):
            out = io.StringIO()
            with mock.patch.object(cli, 'load_config', return_value={**CONFIG, 'database': str(self.path)}), \
                    mock.patch.object(cli.timeutil, 'clock', return_value=base.NOW), contextlib.redirect_stdout(out):
                cli.main(['drains', *argv])
            return out.getvalue()
        self.assertIn('1 times in 1 week  Salesforce and Trello', run())
        self.assertNotIn('Harbor', run() + run('--json'))
        self.assertEqual(json.loads(run('--json'))['twice']['pairs'][0]['times'], 1)

    def test_read_by_account_and_time(self):
        with self.store.connect() as db:
            plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + twice.CHANGED, {'account': 'tr', 'since': '2026', 'kinds': '[]'}))
        self.assertIn('account_id=? AND occurred_at>?', plan)


class TwiceSealed(Twice):
    protect = True


if __name__ == '__main__':
    unittest.main()
