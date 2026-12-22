"""assistant_signals in our own engine: what each kind of run is told of it, and how many lookups run at once."""
import json
import sys
import threading
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.engine import tools  # noqa: E402
from machine.engine.tools import policy, signals  # noqa: E402
from test_engine_gate import Case, run_of  # noqa: E402


class Lookups(Case):
    def test_dozens_at_once_take_turns(self):
        going, most, lock = [0], [0], threading.Lock()

        def act(name, args):
            if name == 'events':
                with lock:
                    going[0] += 1
                    most[0] = max(most[0], going[0])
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

    def test_a_kind_is_told_only_what_it_can_use(self):
        for kind, rules in policy.RULES.items():
            tool = signals.tools(kind)[0]
            named = {a for a in signals.ACTIONS if '_' in a and a in tool['description']}
            self.assertLessEqual(named, set(rules.actions), kind)
            self.assertLessEqual(named, set(tool['parameters']['properties']['action']['enum']), kind)
        self.assertNotIn('meeting_notes', signals.told('routine'))
        self.assertIn('graph (query', signals.told('routine'))


if __name__ == '__main__':
    unittest.main()
