"""Paired browser eval. Run from the repository root with the eval subscription (see PR_BODY.md)."""
import json
import subprocess
import sys
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from test_learned_skills import LearnedSkills, judge

# Independent fixture oracle: only these complete, public menu paths pass review.
PATHS = {'Invoices': [('Account', 'Billing', 'Invoices'), ('Account', 'Statements', 'Invoices')],
         'Shipments': [('Operations', 'Fulfillment', 'Shipments')],
         'Usage': [('Reports', 'Analytics', 'Usage')]}


def verified(target, result, old=()):
    clicks = result['clicks']
    if not result['ok'] or not clicks:
        return
    # Discard dead ends before the last return home.
    start = max((i for i, c in enumerate(clicks) if c['source'] == 'Home'), default=0)
    trace = clicks[start:]
    path = tuple(c['to'] for c in trace)
    if path not in PATHS[target]:
        return
    for i, c in enumerate(trace):
        if c['source'] != (path[i - 1] if i else 'Home') or path[i] not in c['shown']:
            return
        if old and old[i] != path[i]:
            # Require a complete menu at the actual fork, not a missing control alone.
            if old[i] in c['shown'] or set(c['shown']) != {path[i], 'Profile', 'Home'}:
                return
            old = ()
    return path


def save(case, target, path, job):
    label = 'Open the ' + target + ' page'
    procedure = dict(site='portal.supplier.example', label=label, steps=['Open ' + x + '.' for x in path],
                     check='The heading reads ' + target + '.')

    def review(page):
        answers = json.loads(judge(page, drop=()))
        for answer in answers.values():
            answer.update(label=label, check=dict(n=1, text=procedure['check']))
        return json.dumps(answers)

    sid = case.todo(label + ' on portal.supplier.example')
    case.learn(sid, job, procedure, review)
    [skill] = case.learned()
    assert skill['status'] == 'on' and all(step in skill['body'] for step in procedure['steps'])
    return skill['body']


def check_evidence():
    old, new = PATHS['Invoices']
    clicks = [dict(source='Home', shown=['Account'], to='Account'),
              dict(source='Account', shown=['Home', 'Profile', 'Statements'], to='Statements'),
              dict(source='Statements', shown=['Invoices'], to='Invoices')]

    def accept(trace, ok=True):
        return verified('Invoices', dict(ok=ok, clicks=trace), old)

    assert not accept([]) and not accept(clicks[:1]) and not accept(clicks, ok=False)
    for shown in (['Sign in'], ['Unavailable'], ['Statements'], ['Home', 'Profile', 'Statements', 'Billing']):
        assert not accept([clicks[0], dict(clicks[1], shown=shown), clicks[2]])
    assert not accept([clicks[0], dict(clicks[1], source='Profile'), clicks[2]])
    assert not accept([clicks[0], dict(clicks[1], to='Statements?private'), clicks[2]])
    assert accept(clicks) == new


def main():
    check_evidence()
    if '--check' in sys.argv:
        return
    cases = {arm: LearnedSkills() for arm in ('main', 'routes')}
    memory = {arm: {} for arm in cases}
    rows = []
    try:
        for case in cases.values():
            case.setUp()
        with subprocess.Popen(['node', 'tests/route-browser.mjs', *sys.argv[1:]], text=True,
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE) as browser:
            try:
                for n, target in enumerate(list(PATHS) * 5):
                    for arm in list(cases)[::1 if n % 2 == 0 else -1]:
                        cache = memory[arm]
                        path, hint = cache.get(target, ((), ''))
                        request = dict(target=target, moved=n >= 6, hint=hint)
                        print(json.dumps(request), file=browser.stdin, flush=True)
                        result = json.loads(browser.stdout.readline())
                        route = verified(target, result, path if arm == 'routes' else ())
                        if route:
                            body = save(cases[arm], target, route, f'run{n}')
                            if arm == 'main':
                                cache.clear()
                            cache[target] = route, body
                        del result['clicks']
                        row = dict(n=n, arm=arm, target=target, hinted=bool(hint), learned=bool(route), **result)
                        print(json.dumps(row), flush=True)
                        rows.append(row)
            finally:
                browser.stdin.close()
        for arm in cases:
            for phase, start, end in [('cold', 0, 3), ('repeat', 3, 15), ('all', 0, 15)]:
                group = [r for r in rows if r['arm'] == arm and start <= r['n'] < end]
                print(arm, phase, len(group), {k: sum(r[k] for r in group)
                      for k in ('ok', 'actions', 'snapshots', 'ms', 'input', 'output')},
                      'median ms', median(r['ms'] for r in group))
    finally:
        for case in cases.values():
            case.doCleanups()


if __name__ == '__main__':
    main()
