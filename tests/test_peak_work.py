"""Which work ran at the service's highest memory (machine/peak_work.py): one word and a number."""
import contextlib
import json
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from machine import peak_work, timing

MB = 1 << 20


class PeakWork(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        (self.folder / 'app').mkdir()
        self.stat, self.swap, self.cgroup = self.folder / 'app/memory.stat', self.folder / 'app/memory.swap.current', self.folder / 'cgroup'
        self.cgroup.write_text('0::/app\n')
        for name in ('_group', '_file', '_told'):  # the module as it was, whatever a test did
            self.enterContext(patch.object(peak_work, name, getattr(peak_work, name)))
        self.to(100)
        self.start()
        self.addCleanup(peak_work.stop)

    def start(self):
        peak_work.start(self.folder / 'events.sqlite', self.cgroup, self.folder)

    def to(self, mb, shared=0):
        fresh = self.stat.with_suffix('.new')  # as the kernel gives it: never half
        fresh.write_text(f'anon {mb * MB}\nfile {900 * MB}\nkernel {5 * MB}\nshmem {shared * MB}\n')
        fresh.replace(self.stat)

    def said(self):
        path = self.folder / peak_work.NAME
        return tuple(json.loads(path.read_text()).values()) if path.exists() else None

    def test_the_work_that_ran_as_it_rose(self):
        self.assertEqual(self.said(), ('start', 100))
        with peak_work.mark('sync'):
            self.to(200)
        self.assertEqual(self.said(), ('sync', 200))
        with peak_work.mark('history'):  # it used less: the answer stays
            pass
        self.assertEqual(self.said(), ('sync', 200))

    def test_a_rise_between_marks_is_never_the_next_ones(self):
        self.to(300)
        with peak_work.mark('sync'):
            self.assertEqual(self.said(), ('other', 300))

    def test_a_program_of_its_own_before_a_step_that_started_later(self):
        with peak_work.mark('graph'), peak_work.mark('sync'):
            self.to(400)
        self.assertEqual(self.said(), ('graph', 400))
        with peak_work.mark('review'), peak_work.mark('sync'):
            self.to(500)
        self.assertEqual(self.said(), ('sync', 500))

    def test_two_of_a_kind_end_in_any_order_and_a_failure_ends_too(self):
        first, second = peak_work.mark('sync'), peak_work.mark('sync')
        first.__enter__(), second.__enter__()
        first.__exit__(None, None, None)
        self.assertEqual(len(peak_work._open), 1)
        second.__exit__(None, None, None)
        with self.assertRaises(KeyError), peak_work.mark('sync'):
            raise KeyError
        self.assertEqual(peak_work._open, [])

    def test_a_program_that_is_gone_at_the_end_counts(self):
        with patch.object(peak_work, 'LOOK_SECONDS', 0.01), peak_work.mark('graph'):
            self.to(450)
            until = time.monotonic() + 20
            while self.said() != ('graph', 450) and time.monotonic() < until:
                time.sleep(0.01)
            self.to(100)
        self.assertEqual(self.said(), ('graph', 450))

    def test_the_file_cache_never_counts_and_shared_and_swapped_memory_do(self):
        self.assertEqual(self.said(), ('start', 100))  # with 900 MB of files in the cache
        with peak_work.mark('sync'):
            self.swap.write_text(f'{40 * MB}\n')
        self.assertEqual(self.said(), ('sync', 140))
        with peak_work.mark('openclaw'):
            self.to(100, shared=30)
        self.assertEqual(self.said(), ('openclaw', 170))

    def test_nothing_looks_while_nothing_runs(self):
        with peak_work.mark('sync'):
            self.assertTrue(peak_work._busy.is_set())
        self.assertFalse(peak_work._busy.is_set())

    def test_a_small_rise_is_not_written(self):
        with peak_work.mark('sync'):
            self.to(100 + peak_work.STEP - 1)
        self.assertEqual(self.said(), ('start', 100))

    def test_a_new_start_forgets_and_without_the_number_says_nothing(self):
        with peak_work.mark('sync'):
            self.to(900)
        self.to(50)
        self.start()
        self.assertEqual(self.said(), ('start', 50))
        self.stat.unlink()
        self.start()
        with peak_work.mark('sync'):
            pass
        self.assertIsNone(self.said())

    def test_many_threads(self):
        def work():
            for _ in range(50):
                with peak_work.mark('sync'):
                    pass
        threads = [threading.Thread(target=work) for _ in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertEqual(peak_work._open, [])

    def test_a_workers_step_says_its_worker(self):
        cpu = timing.StepCpu('review')
        cpu.begin()
        with cpu.step('profile'):
            self.to(250)
        self.assertEqual(self.said(), ('review', 250))

    def test_the_looking_ends_with_the_service_also_during_work(self):
        def looking():
            return [t for t in threading.enumerate() if t.name == 'peak-work']
        with patch.object(peak_work, 'LOOK_SECONDS', 0.01):
            for work in (contextlib.nullcontext(), peak_work.mark('graph')):
                self.start()
                with work:
                    peak_work.stop()
                for thread in looking():
                    thread.join(10)
                self.assertEqual(looking(), [])
            self.start()  # and a service that starts again looks again
            self.assertEqual(len(looking()), 1)

    def test_a_service_without_a_database_starts_all_the_same(self):
        peak_work.start(None, self.cgroup, self.folder)
        self.assertEqual(self.said(), ('start', 100))

    def test_only_a_word_and_a_number(self):
        text = (self.folder / peak_work.NAME).read_text()
        self.assertRegex(text, r'^\{"work": "[a-z_]+", "mb": \d+\}$')


if __name__ == '__main__':
    unittest.main()
