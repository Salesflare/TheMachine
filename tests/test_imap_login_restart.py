"""An IMAP login refused before a restart stays refused after it (imap_mail.seed_login_trouble, called by
App.collector from the checkpoint): a dropped login right after a restart is not a fresh blip with 5-minute retries."""
import imaplib
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

import assistant
from machine.sources import imap_mail
from seams import patch_everywhere  # noqa: E402


class LoginRestart(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.app = object.__new__(assistant.App)
        self.app.config, self.app.store, self.app.stop = {}, assistant.Store(Path(temp.name) / 'events.sqlite'), threading.Event()
        self.app.stop.wait = lambda seconds: self.app.stop.is_set()
        self.account = {'id': 'home-imap', 'service': 'imap', 'transport': 'imap', 'poll_seconds': 300}
        # a fresh process: nothing counted or seeded yet for this account
        imap_mail._login_trouble.pop(self.account['id'], None)
        imap_mail._seeded.discard(self.account['id'])
        self.addCleanup(imap_mail._login_trouble.pop, self.account['id'], None)
        self.addCleanup(imap_mail._seeded.discard, self.account['id'])

    def run_after_restart(self, stored):
        """One collector round, as the first after a restart, with the checkpoint as the last process left it; its
        read meets a login the server drops without a word. What the read raised."""
        if stored:
            self.app.store.failed(self.account['id'], assistant.SourceError(*stored))
        seen = []

        def sync(store, config, account):
            if seen:  # the round after: stop
                self.app.stop.set()
                raise assistant.SourceError('network:stop')
            error = imap_mail.login_failure(account, imaplib.IMAP4.abort('command: LOGIN => socket error: EOF'))
            seen.append((error.category, error.retry_after))
            raise assistant.SourceError(error.category, error.status, error.retry_after)
        with patch.object(self.app, 'resume_wait', return_value=0), patch.object(self.app, 'wait_for_retry', return_value=False), \
                patch_everywhere(assistant, 'sync_source', side_effect=sync):
            self.app.collector(self.account)
        return seen[0]

    def test_a_stored_refusal_keeps_a_dropped_login_a_refusal(self):
        self.assertEqual(self.run_after_restart(('imap_auth_failed', 401, 3600)), ('imap_auth_failed', 3600))

    def test_a_stored_dropped_login_streak_carries_on(self):
        self.assertEqual(self.run_after_restart(('imap_network', None, 300)), ('imap_network', 900))

    def test_a_clean_checkpoint_starts_with_the_short_wait(self):
        self.assertEqual(self.run_after_restart(None), ('imap_network', 300))


if __name__ == '__main__':
    unittest.main()
