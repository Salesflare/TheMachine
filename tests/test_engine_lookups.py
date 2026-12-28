"""assistant_signals in our own engine: how many lookups run at once."""
import json
import sys
import threading
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.engine import tools  # noqa: E402
from machine.engine.tools import signals  # noqa: E402
from test_engine_gate import Case, run_of  # noqa: E402


class Lookups(Case):
    def test_dozens_at_once_take_turns(self):
        going, most, lock, two = [0], [0], threading.Lock(), threading.Event()

        def act(name, args):
            if name == 'events':
                with lock:
                    going[0] += 1
                    most[0] = max(most[0], going[0])
                    if going[0] == 2:
                        two.set()
                two.wait(20)  # the first until the second is there too, however late its thread starts
                time.sleep(0.02)
                with lock:
                    going[0] -= 1
            return {'active': True}
        run, said = run_of(act=act), []
        calls = [threading.Thread(target=lambda n=n: said.append(tools.call(run, f'c{n}', signals.NAME, json.dumps({'action': 'events', 'args': {}})))) for n in range(40)]
        for call in calls:
            call.start()
        for call in calls:
            call.join(30)
        self.assertEqual((len(said), most[0] <= 8, most[0] > 1), (40, True, True))


if __name__ == '__main__':
    unittest.main()
