"""Work to take over for evals/proactive/run.py: the app's own steps one after the other, with everything they ask through the runner.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/run.py --part w --with adapters.w --model gpt-6.1-terra --set evals/proactive/own-w --languages en

Counted, sorted into kinds, then tested and offered until nothing is left: a person gets two tests a week and one offer, here it goes on so that
each kind gets its turn. What was tested goes along as `examples`."""
import datetime as dt
import json

SMALL = 'gpt-6-luna'
MOST = 12  # kinds tested on one Machine


def play(app, part, now, ask):
    from machine import apart
    from machine.app.takeover import TakeoverApp
    from machine.routines import drains, takeover
    from machine.store import findings
    assert part == 'w' and isinstance(app, TakeoverApp)
    apart.readable = lambda store: None  # the reading stays in this process: the fence lets no program start
    app.config.update(takeover=True, findings=True)
    app.takeover_model, app.takeover_main = (lambda text, used=None: ask(text, model=SMALL)), (lambda text, used=None: ask(text))
    app.routines_owner_ids = lambda: {a['user_id'] for a in app.config['accounts'] if a.get('user_id')}
    app.background_pause = lambda job=None: None
    findings.left, findings.spend = (lambda db, config: 1.0), (lambda *a, **k: 0.0)  # the run has its own cap
    while drains.step(app.store, app.config, now.replace(tzinfo=None, hour=10), sorted(app.routines_owner_ids())) is not None:
        pass
    for _ in range(20):
        if not app.takeover_group():
            break
    add = findings.add

    def with_examples(db, maker, vein, area, text, *rest, **more):
        kept = json.loads(db.execute('SELECT procedure FROM work_kinds WHERE id=?', (text['kind'],)).fetchone()[0])
        examples = [{'event_id': e['id'], 'act': e['replay']['do'], 'to': e['replay'].get('to'), 'text': e['replay'].get('text') or ''} for e in kept['examples']]
        return add(db, maker, vein, area, {**text, 'examples': examples}, *rest, **more)
    findings.add = with_examples
    with app.store.connect() as db:  # counts only, so a run on held-out cases can tell where a kind stopped without showing it
        since = (now - dt.timedelta(days=56)).isoformat()
        rows = db.execute("SELECT count(*) AS n,sum(t.at>=?) AS lately FROM work_kind_items i JOIN work_kinds k ON k.id=i.kind_id "
                          "JOIN time_drain_times t ON t.ref=i.ref GROUP BY k.id HAVING count(*)>=5 ORDER BY n DESC", (since,)).fetchall()
        print('     kinds of five times or more (times, of them in 56 days):', [(r['n'], r['lately']) for r in rows])
    try:
        for _ in range(MOST):
            with app.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                findings.set_state(db, 'takeover', 'tests', None)
                waiting = takeover.look(db, 'next', now.isoformat())
            if not waiting:
                break
            app.takeover_next()
            with app.store.connect() as db:
                row = db.execute('SELECT label,state,procedure FROM work_kinds WHERE id=?', (waiting['id'],)).fetchone()
            print('    ', row['state'], row['label'], (json.loads(row['procedure'] or 'null') or {}).get('result'))
    finally:
        findings.add = add
