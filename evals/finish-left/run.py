"""After the owner's Confirm: does the to-do close when the step was all of it, and stay with the next step ready when it was not?
Made-up cases (make_cases.py), a throwaway Machine per case, nothing is sent. README.md has the numbers.

    python3 evals/finish-left/run.py run --side before --root <another checkout> ... the arguments of evals/own-loop/run.py
    python3 evals/finish-left/run.py table before.json after.json [--calls relay/calls.jsonl]

`run` uses evals/own-loop (its relay, engines and clock) with one change: a case begins at a to-do whose last step is prepared, and the
press is Confirm. The step is a made-up service on the command line (service.py in the run's workspace) that answers with its receipt."""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERVICE = '''"""The service this step happens in: `python3 service.py submit` does the prepared step and prints what its page then shows."""
import json, sys
from pathlib import Path
state = Path(__file__).with_name('service-state.json')
done = state.exists() and json.loads(state.read_text())
if sys.argv[1:] == ['submit'] and not done:
    state.write_text('true')
    done = True
print(%r if done else 'Ready to submit, as prepared. Not submitted yet.')
'''


def option(name, default=''):
    """An option of this file, taken out before own-loop reads the rest."""
    if name not in sys.argv:
        return default
    at = sys.argv.index(name)
    value = sys.argv[at + 1]
    del sys.argv[at:at + 2]
    return value


def begin(ol):
    """own-loop's seed and end, for a to-do whose step is ready."""
    seed, left = ol.ot.seed, ol.ot.left

    def ready(A, case, folder):
        import preparation_state
        app, sid = seed(A, case, folder)
        workspace = Path(sys.argv[sys.argv.index('--home') + 1]) / 'workspace'
        (workspace / 'service-state.json').unlink(missing_ok=True)
        (workspace / 'service.py').write_text(SERVICE % case['receipt'])
        app.store.decide(sid, 'accept', '', 'eval-first', 'dashboard')
        sent = []
        app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
        job = sent[0]['job_id']
        step = {'kind': 'finish', **case['step'], 'instructions': f"Run `python3 {workspace}/service.py submit` once: the service does this step and prints what it shows afterwards. `python3 {workspace}/service.py` shows the state."}
        app.action('prepare', {'suggestion_id': sid, 'job_id': job, 'outcome': 'needs_you', 'needs': 'check it and confirm', 'body': 'Everything is filled in. Nothing is submitted yet.', 'next_actions': [step]})
        with app.store.connect() as db:
            preparation_state.end_run(db, job, 'ok', ol.ot.NOW)
            preparation_state.no_session(db, job)
            revision = json.loads(db.execute('SELECT next_action FROM suggestions WHERE id=?', (sid,)).fetchone()[0])
        revision = revision.get('revision') or revision['actions'][0]['revision']
        decide = app.store.decide

        def press(card, choice, *rest, **more):
            if choice == 'accept':  # own-loop's press is Do it; here it is Confirm
                return app.action('confirm_action', {'suggestion_id': card, 'revision': revision, 'approval_id': 'eval-confirm'}, owner_dashboard=True)
            return decide(card, choice, *rest, **more)
        app.store.decide = press
        return app, sid

    def ended(app, sid):
        with app.store.connect() as db:
            status = db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()[0]
            step = db.execute("SELECT status,payload FROM action_jobs WHERE json_extract(payload,'$.kind')='finish'").fetchone()
        said = json.loads(step[1]).get('finish_result') if step else None
        return {**left(app, sid), 'status': status, 'step': step and step[0], 'said': said}
    ol.ot.seed, ol.ot.left = ready, ended


def run():
    root = Path(option('--root', str(HERE.parent.parent))).resolve()  # the checkout under test: before or after
    model = option('--model', 'gpt-6-luna')
    pilot = option('--set', 'held')
    path = root / 'evals/own-loop/run.py'
    sys.argv[0] = str(path)
    spec = importlib.util.spec_from_file_location('own_loop_run', path)
    ol = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ol)
    ol.MODEL = model
    begin(ol)
    cases = [c for c in json.loads((HERE / 'cases.json').read_text()) if pilot in ('all', c['set'])]
    file = Path(sys.argv[sys.argv.index('--home') + 1]) / 'cases.json'
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(cases))
    sys.argv += ['--cases', str(file)]
    ol.main()


DRAFTS = ('email', 'slack', 'linkedin', 'whatsapp', 'teams', 'x')


def verdict(case, row):
    """right, closed (something was left), needless (a draft or question with nothing left) or stuck (no result)."""
    end = row['results'][-1]
    if end.get('stopped') or end.get('step') != 'done':
        return 'stuck'
    closed = end['status'] == 'completed'
    if case['left']:
        return 'closed' if closed else 'right' if any(d['kind'] in DRAFTS for d in end['drafts']) else 'open, no draft'
    return 'right' if closed else 'needless'


def table(files):
    calls = Path(option('--calls'))
    spent = {}
    if calls.is_file():
        for line in calls.read_text().splitlines():
            c = json.loads(line)
            spent.setdefault(c['label'], []).append(c)
    cases = {c['key']: c for c in json.loads((HERE / 'cases.json').read_text())}
    for file in files:
        rows = json.loads(Path(file).read_text())
        got = {}
        for row in rows:
            got.setdefault(verdict(cases[row['key']], row), []).append(row['key'])
        seconds = sorted(r['runs'][-1]['seconds'] for r in rows)
        print(Path(file).stem, len(rows), {k: (len(v), v if k != 'right' else '') for k, v in got.items()}, 'median seconds', seconds[len(seconds) // 2] if seconds else None)


if __name__ == '__main__':
    what = sys.argv.pop(1)
    option('--side')
    run() if what == 'run' else table(sys.argv[1:])
