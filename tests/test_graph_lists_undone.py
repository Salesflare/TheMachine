"""Every kind of change of test_graph_lists.py once more, with each write turn undone and done again. In a file of its own: together
they came near the time one test file gets, on a busy server."""
import sys
import time
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tests'))
import test_graph_lists  # noqa: E402
from machine import write_turns  # noqa: E402


class Undone:
    """Each write turn of the lists and of the publish done in full, undone and done again, as on a slow disk
    (machine/write_turns.py): nothing outside its transaction went on without it."""

    def setUp(self):
        super().setUp()
        self.undone, real = 0, write_turns.turns

        def twice(connect, act, *args, **how):
            tries = []

            def again(db):
                found = act(db)
                tries.append(found)
                if len(tries) == 1:
                    self.undone += 1
                    raise write_turns.TooSlow
                return found
            return real(connect, again, *args, **how)
        clock = types.SimpleNamespace(monotonic=time.monotonic, thread_time=time.thread_time, sleep=lambda _: None)  # its own: a test may patch time.sleep
        for name, value in (('turns', twice), ('time', clock)):
            patch = mock.patch.object(write_turns, name, value)
            patch.start()
            self.addCleanup(patch.stop)

    def tearDown(self):
        self.assertGreater(self.undone, 2)


class ChangesInTurnsUndone(Undone, test_graph_lists.Changes):
    pass


if __name__ == '__main__':
    unittest.main()
