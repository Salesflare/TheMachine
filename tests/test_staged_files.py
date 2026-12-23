#!/usr/bin/env python3
"""machine/staged_files.py: the files of a confirmed step reach the browser, also where the app's service has a /tmp of its own."""
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from machine import staged_files  # noqa: E402
from machine.app import preparation  # noqa: E402

SHARED = '25 1 0:23 / / rw,relatime shared:1 - ext4 /dev/sda1 rw\n40 25 0:36 / /tmp rw,nosuid,nodev shared:19 - tmpfs tmpfs rw\n'
OWN = SHARED + '812 640 0:36 /systemd-private-0a1b-made-up.service-x/tmp {} rw,nosuid,nodev shared:400 master:19 - tmpfs tmpfs rw\n'
# in place of systemd-run: notes what it was asked, and does it
STAND_IN = '#!/bin/sh\necho "$@" >> "$ASKED"\nwhile [ "$1" != -- ]; do shift; done\nshift\nexec "$@"\n'


class StagedFiles(unittest.TestCase):
    def setUp(self):
        self.home = Path(os.path.realpath(tempfile.mkdtemp(prefix='staged-')))
        self.addCleanup(shutil.rmtree, self.home, ignore_errors=True)
        self.asked = self.home / 'asked'
        (self.home / 'bin').mkdir()
        self.runs = self.home / 'bin' / 'systemd-run'
        self.runs.write_text(STAND_IN)
        self.runs.chmod(0o755)
        for patch in (mock.patch.dict(os.environ, {'PATH': f"{self.home / 'bin'}:{os.environ['PATH']}", 'ASKED': str(self.asked)}),
                      mock.patch.object(preparation.next_actions, 'attachment_bytes', lambda record, config: record['data'])):
            patch.start()
            self.addCleanup(patch.stop)

    def mounts(self, text):
        (self.home / 'mounts').write_text(text)
        patch = mock.patch.object(staged_files, 'MOUNTS', str(self.home / 'mounts'))
        patch.start()
        self.addCleanup(patch.stop)

    def stage(self):
        step = {'attachments': [{'name': 'café bill.pdf', 'data': b'%PDF-1 \x00\xff'}, {'name': 'b.txt', 'data': b'two'}]}
        return [Path(p) for p in preparation.stage_finish_files(step, 'job-1', {'browser_upload_dir': str(self.home / 'tmp/uploads')})]

    def right(self, paths):
        self.assertEqual([(p.name, p.read_bytes(), p.stat().st_mode & 0o777) for p in paths], [('café bill.pdf', b'%PDF-1 \x00\xff', 0o600), ('b.txt', b'two', 0o600)])
        self.assertEqual({p.parent for p in paths}, {self.home / 'tmp/uploads/machine-job1'})
        self.assertEqual(paths[0].parent.stat().st_mode & 0o777, 0o700)

    def test_written_outside_a_service_with_its_own_tmp(self):
        self.mounts(OWN.format(self.home / 'tmp'))
        self.right(self.stage())
        asked = self.asked.read_text()
        self.assertIn('--user', asked)
        self.assertNotIn('bill', asked)  # what is in them, and their names, never on a command line

    def test_written_here_where_the_browser_sees_it(self):
        for text in (SHARED, OWN.format('/elsewhere/tmp')):
            self.mounts(text)
            self.right(self.stage())
        with mock.patch.object(staged_files, 'MOUNTS', str(self.home / 'none')):  # macOS has no such file
            self.right(self.stage())
        self.assertFalse(self.asked.exists())

    def test_said_when_it_cannot(self):
        self.mounts(OWN.format(self.home / 'tmp'))
        self.runs.write_text('#!/bin/sh\nexit 1\n')
        with self.assertRaisesRegex(ValueError, 'where the browser finds them'):
            self.stage()
        self.assertFalse((self.home / 'tmp').exists())

    def test_a_link_in_its_place_is_not_followed(self):
        self.mounts(SHARED)
        first = self.stage()[1]
        first.unlink()
        (self.home / 'private').write_text('mine')
        first.symlink_to(self.home / 'private')
        self.right(self.stage())
        self.assertEqual((self.home / 'private').read_text(), 'mine')


if __name__ == '__main__':
    unittest.main()
