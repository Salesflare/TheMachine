"""Connections: every card says what its source brings in (the + Add line: onboarding.WHAT, a connector's SETUP['what'])
and, where it can act, that it does so only after the owner's OK (assistant.connector_says)."""
import unittest

from machine import abilities
import onboarding
from connectors import intercom
import machine.sources.connectors as machine_sources_connectors
from test_shared_connectors import shared_as

SHARED = {'fleet': 'f1', 'fleet_name': 'Example', 'grant': 'g1'}


class ConnectionLines(unittest.TestCase):
    def says(self, account):
        return machine_sources_connectors.connector_says(account, account.get('service', 'gmail'))

    def test_every_source_says_what_it_brings_in(self):
        for service in [*onboarding.LABELS, *machine_sources_connectors.connector_services()]:
            with self.subTest(service=service):
                what = self.says({'id': 'x', 'service': service}).get('what')
                self.assertTrue(what and what.endswith('.') and len(what) <= 80, what)
                self.assertNotIn('—', what)

    def test_other_email_card_reads_like_gmail_not_setup_copy(self):
        self.assertEqual(self.says({'id': 'x', 'service': 'imap'})['what'], onboarding.WHAT['gmail'])

    def test_what_it_can_do_only_where_it_can(self):
        cases = [
            ({'service': 'gmail', 'transport': 'gog'}, 'send'),
            ({'service': 'gmail', 'transport': 'broker'}, 'send'),
            ({'service': 'outlook', 'transport': 'graph'}, 'send'),
            ({'service': 'calendar', 'transport': 'broker'}, 'calendar'),
            ({'service': 'calendar', 'transport': 'broker', 'calendar_id': 'team@example.com'}, ''),  # someone else's, not marked writable
            ({'service': 'outlook_calendar', 'transport': 'graph'}, ''),  # Outlook calendars stay read-only
            ({'service': 'slack'}, 'reply'), ({'service': 'whatsapp'}, 'reply'), ({'service': 'telegram'}, 'reply'),
            ({'service': 'linkedin'}, 'reply'), ({'service': 'x'}, 'reply'),
            ({**intercom.SETUP['account'], 'reply_credential': 'intercom-reply', 'reply_admin_id': '42'}, 'reply'),
            (dict(intercom.SETUP['account']), ''),  # a pasted token: reads only
            ({'service': 'slack', 'shared': SHARED}, ''),  # a Fleet's share only reads
            ({'service': 'gmail', 'transport': 'broker', 'shared': SHARED}, ''),
            ({'service': 'salesflare'}, ''), ({'service': 'android'}, ''), ({'service': 'gateway'}, ''),
            ({'service': 'zoom'}, ''), ({'service': 'trello'}, ''), ({'service': 'google_meet'}, ''),
        ]
        for account, acts in cases:
            with self.subTest(account=account):
                self.assertEqual(self.says({'id': 'x', **account}).get('acts', ''), acts)

    def test_the_owners_own_intercom_they_share_still_replies_and_one_from_a_fleet_grant_only_reads(self):
        replies = {**intercom.SETUP['account'], 'id': 'x', 'reply_credential': 'intercom-reply', 'reply_admin_id': '42'}
        own = {**replies, 'shared': shared_as('intercom', origin=True)}
        self.assertEqual(self.says(own).get('acts'), 'reply')
        self.assertEqual(abilities.view(own)['abilities'], ['signals', 'actions'])
        self.assertTrue(abilities.view(own)['actions'])
        borrowed = {**replies, 'shared': shared_as('intercom', origin=False)}
        self.assertNotIn('acts', self.says(borrowed))
        self.assertEqual((abilities.view(borrowed)['abilities'], abilities.view(borrowed)['actions']), (['signals'], False))

    def test_no_account_still_says_what(self):
        self.assertEqual(machine_sources_connectors.connector_says(None, 'zoom'), {'what': 'Meeting summaries and transcripts from Zoom.'})


if __name__ == '__main__':
    unittest.main()
