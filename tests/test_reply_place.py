"""A to-do from an Intercom conversation tells its run in the start where the reply goes (machine/app/reply_place.py), so its first
save isn't the one that finds out."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import next_actions  # noqa: E402
import test_intercom_replies as replies  # noqa: E402
import test_start_fits as fits  # noqa: E402
from machine import timeutil  # noqa: E402

MAIL = {'id': 'work', 'service': 'gmail', 'transport': 'gog', 'email': 'alex@example.com', 'boundary': 'work:Example Support'}


class ReplyPlace(unittest.TestCase):
    do, step, continues = fits.Start.do, fits.Start.step, fits.Start.continues

    def setUp(self):
        fits.Start.setUp(self)
        self.app.config = {'accounts': [dict(MAIL), dict(replies.ACCOUNT)]}

    def from_intercom(self):
        self.store.commit_page('intercom', {}, [{'account_id': 'intercom', 'source_id': '7', 'kind': 'intercom.conversation', 'occurred_at': timeutil.now(), 'title': 'Export',
                                                 'body': 'How do I export?', 'metadata': {'conversation_id': '7', 'contact_email': 'casey@example.org'}, 'deleted': False}])
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE account_id='intercom'").fetchone()[0]
        self.do('UPDATE suggestions SET event_ids=?,account_ids=?', json.dumps([event]), json.dumps(['intercom']))

    def test_the_start_says_the_reply_the_save_wants(self):
        self.from_intercom()
        message = self.step()['message']
        self.assertIn('{kind:intercom,account_id:intercom,conversation_id:7,body}', message)
        with self.assertRaises(ValueError) as refused:  # the very words the refusal gives
            next_actions.intercom_channel({}, {'to': ['casey@example.org'], 'cc': [], 'bcc': []}, self.app.config, {'7': {'account_id': 'intercom', 'contact': 'casey@example.org'}})
        self.assertIn('{kind:intercom,account_id:intercom,conversation_id:7,body}', str(refused.exception))

    def test_a_run_that_carries_on_is_told_too(self):
        self.from_intercom()
        self.continues()
        self.assertIn('conversation is in Intercom: reply there', self.step()['message'])

    def test_not_where_it_cannot_reply_or_there_is_none(self):
        self.assertNotIn('conversation is in Intercom', self.step()['message'])
        self.from_intercom()
        self.app.config['accounts'][1] = {k: v for k, v in replies.ACCOUNT.items() if not k.startswith('reply_')}
        self.continues()
        self.assertNotIn('conversation is in Intercom', self.step()['message'])


if __name__ == '__main__':
    unittest.main()
