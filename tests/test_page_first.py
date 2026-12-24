"""Background work lets a page go first (machine/page_first.py)."""
import re
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

import assistant
from machine import page_first, timing
from machine.graph import doc_links
from machine.todos import check_now


class Turns(unittest.TestCase):
    def setUp(self):
        for name, value in {'OPEN': 60.0, 'TAIL': 0.0}.items():
            patch = mock.patch.object(page_first, name, value); patch.start(); self.addCleanup(patch.stop)
        page_first._last[0] = float('-inf'); self.addCleanup(page_first._last.__setitem__, 0, float('-inf'))
        self.addCleanup(page_first._asked.clear)
        self.answer = threading.Event()

    def request(self, page=True):
        """Somebody's request, open on a thread of its own until self.answer."""
        open_ = threading.Event()

        def run():
            page_first.asked(); open_.set()
            self.answer.wait(20); page_first.answered(page)
        thread = threading.Thread(target=run, daemon=True); thread.start()
        self.addCleanup(thread.join, 20); self.addCleanup(self.answer.set)
        self.assertTrue(open_.wait(5))
        return thread

    def worker(self, work=page_first.after_you):
        done = threading.Event()

        def run():
            work(); done.set()
        threading.Thread(target=run, daemon=True).start()
        return done

    def test_a_worker_waits_until_the_request_is_answered(self):
        self.assertTrue(self.worker().wait(5))
        self.request()
        done = self.worker()
        self.assertFalse(done.wait(0.4))
        self.answer.set()
        self.assertTrue(done.wait(5))

    def test_a_request_never_waits_for_another(self):
        self.request()

        def work():
            page_first.asked(); page_first.after_you(); page_first.answered(False)
        self.assertTrue(self.worker(work).wait(5))

    def test_one_call_waits_only_so_long_however_many_requests_come(self):
        with mock.patch.object(page_first, 'OPEN', 0.4):
            stop = threading.Event()

            def ask():
                while not stop.is_set():
                    page_first.asked(); time.sleep(0.05); page_first.answered(False)
            self.addCleanup(stop.set)
            for _ in range(3):
                threading.Thread(target=ask, daemon=True).start()
            began = time.monotonic()
            self.assertTrue(self.worker().wait(5))
            self.assertLess(time.monotonic() - began, 2)

    def test_a_worker_gets_its_work_done(self):
        self.request()
        with mock.patch.object(page_first, 'MOST', 0.5):
            self.assertTrue(self.worker(lambda: [page_first.after_you() for _ in range(200)]).wait(5))  # half a second in all

    def test_the_next_click_is_waited_for_after_a_page_only(self):
        with mock.patch.object(page_first, 'TAIL', 30.0):
            for page in (False, True):
                page_first.asked(); page_first.answered(page)
                self.assertEqual(page_first.somebody_waits(), page)

    def test_check_now_has_the_workers_go_on(self):
        self.request()
        going, end = threading.Event(), threading.Event()
        with mock.patch.object(check_now, '_run', lambda check, app: (going.set(), end.wait(5))):
            check = threading.Thread(target=check_now.run, args=(None, None), daemon=True); check.start()
            self.assertTrue(going.wait(5))
            self.assertTrue(self.worker().wait(5))
            end.set(); check.join(5)
        self.assertFalse(self.worker().wait(0.4))

    def test_a_worker_whose_steps_stand_apart_waits_before_each(self):
        self.request()

        def round_(apart, waits=True):
            steps = timing.StepCpu('follow', apart=apart); steps.begin()
            with steps.step('handled', waits=waits):
                pass
        self.assertTrue(self.worker(lambda: round_(False)).wait(5))
        self.assertTrue(self.worker(lambda: round_(True, waits=False)).wait(5))
        self.assertFalse(self.worker(lambda: round_(True)).wait(0.4))

    def test_the_long_pass_over_older_messages_keeps_its_seconds(self):
        """What it waited doesn't count as its reading time, or it would never get through them."""
        folder = tempfile.TemporaryDirectory(); self.addCleanup(folder.cleanup)
        store, parts = assistant.Store(Path(folder.name) / 'a.sqlite'), []
        self.request()
        threading.Timer(0.6, self.answer.set).start()
        with mock.patch.object(doc_links, 'scan', lambda db, limit: parts.append(1) or (5 if len(parts) < 3 else 0)), \
                mock.patch.object(doc_links.apart, 'running', return_value=False):
            self.assertEqual(doc_links.walk(store, {}, seconds=0.5), 10)

    def test_it_waits_with_no_lock_held_and_no_write_begun(self):
        """Only where a new piece of work starts: a worker that waited with a lock kept a pressed Do it behind it."""
        root, places = Path(assistant.__file__).parent, {}
        for path in sorted((root / 'machine').rglob('*.py')):
            lines = path.read_text(encoding='utf-8').split('\n')
            for n, line in enumerate(lines):
                if 'page_first.after_you()' not in line or path.name == 'page_first.py':
                    continue
                places[str(path.relative_to(root))] = places.get(str(path.relative_to(root)), 0) + 1
                depth, held = len(line) - len(line.lstrip()), []
                for above in reversed(lines[:n]):
                    indent = len(above) - len(above.lstrip())
                    if above.strip() and indent < depth:
                        depth = indent
                        held += [above.strip()] if re.search(r'^with .*(lock|fence)', above.strip(), re.I) else []
                        if re.match(r'(async )?def ', above.strip()):
                            break
                self.assertEqual(held, [], f'{path}:{n + 1}')
        self.assertEqual(places, {  # a new place: is anything held, or read before it and saved after it?
            'machine/app/history.py': 1, 'machine/app/preparation.py': 1, 'machine/app/sync.py': 1,
            'machine/fleet/core.py': 2, 'machine/graph/doc_about.py': 1, 'machine/graph/doc_links.py': 1, 'machine/search/passages.py': 1,
            'machine/timing.py': 1})


if __name__ == '__main__':
    unittest.main()
