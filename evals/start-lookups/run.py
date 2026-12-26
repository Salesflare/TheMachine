"""Each made-up to-do on our own engine, through evals/own-loop/run.py: README.md has the bar.

    python3 evals/start-lookups/run.py --arm own --relay http://127.0.0.1:18096 --home DIR --openclaw DIR --engine FILE --out FILE [--config '{"start_lookups": false}']

Adds to that eval what these to-dos need: a phone notification or a routine's draft as their message, the owner's notes, and an
earlier run that opened a skill. EVAL_MODEL is the model (gpt-6.2-sol). OTHER_NOTES=1 puts other-notes.json, which answers none
of them, in every to-do's workspace too, as a real one always has notes."""
import importlib.util
import json
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('own_loop_run', HERE.parent / 'own-loop/run.py')
rl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rl)
rl.HERE = HERE
rl.MODEL = os.environ.get('EVAL_MODEL', 'gpt-6.2-sol')
OTHER = json.loads((HERE / 'other-notes.json').read_text()) if os.environ.get('OTHER_NOTES') else {}
KIND = {'android': 'android.notification', 'routine': 'routine.draft'}
seed, event, left = rl.ot.seed, rl.ot.event, rl.ot.left


def our_event(channel, m, n, key, thread, cc=''):
    if channel not in KIND:
        return event(channel, m, n, key, thread, cc)
    who, at, text = m[:3]
    return {'account_id': channel, 'source_id': f'{key}-{n}', 'kind': KIND[channel], 'occurred_at': rl.ot.utc(at), 'title': who, 'body': text, 'deleted': False,
            'metadata': {'package_name': 'app.example', 'app': who} if channel == 'android' else {'sender_display': who, 'routine': 'made-up'}}


def our_seed(A, case, folder):
    first = case.get('first')
    app, sid = seed(A, {k: v for k, v in case.items() if k != 'first'}, folder)
    workspace = Path(os.environ['HOME']) / 'workspace'
    shutil.rmtree(workspace / 'memory', ignore_errors=True)
    notes = {**OTHER, **(case.get('notes') or {})}
    for name, text in notes.items():
        (workspace / 'memory').mkdir(exist_ok=True)
        (workspace / 'memory' / name).write_text(text)
    if notes:
        from machine.search import recall_index
        with app.store.connect() as db:
            recall_index.ensure(db)
        while recall_index.step(app.store.connect, workspace, False):
            pass
    if first:
        from machine.runs import preparation_state
        ids = [r[0] for r in rows(app, "SELECT id FROM events WHERE source_id LIKE ?", case['key'] + '-m%')]
        rl.ot.earlier(app, sid, {'note': first['note'], 'draft': ''}, ids[-1], 0, chat=True)
        with app.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparation_runs WHERE suggestion_id=?', (sid,)).fetchone()[0]
            path, end = f"{workspace}/skills/the-machine/{first['opened']}/SKILL.md", '2999-01-01T00:00:00+00:00'
            preparation_state.insert_call(db, {'job_id': job, 'call_id': 'opened', 'tool': 'read', 'params': {'path': path}}, end)
            preparation_state.tool_result(db, {'job_id': job, 'call_id': 'opened', 'result': ''}, end)
            preparation_state.end_run(db, job, 'ok', '2026-12-10T09:00:00+00:00')
    return app, sid


def our_left(app, sid):
    """With what a step does once the owner confirms it, which the judges need to see."""
    found = left(app, sid)
    import next_actions
    held = next_actions.actions(json.loads(rows(app, 'SELECT next_action FROM suggestions WHERE id=?', sid)[0][0] or 'null'))
    for draft, action in zip(found.get('drafts') or [], held):
        if action.get('kind') == 'finish':
            draft.update({'the owner confirms this step first; it then does': action.get('instructions'), 'text': action.get('message')})
    return found


def rows(app, sql, *args):
    with app.store.connect() as db:
        return db.execute(sql, args).fetchall()


def with_memory(a, work, write=rl.openclaw_json):
    """As on a real Machine, a run can also search the owner's notes."""
    path = write(a, work)
    settings = json.loads(path.read_text())
    settings['tools'] = {'allow': ['assistant_signals', 'read', 'memory_search', 'memory_get'], 'toolSearch': False}
    del settings['memory']
    path.write_text(json.dumps(settings, indent=1))
    return path


rl.ot.event, rl.ot.seed, rl.ot.left, rl.openclaw_json = our_event, our_seed, our_left, with_memory

if __name__ == '__main__':
    rl.main()
