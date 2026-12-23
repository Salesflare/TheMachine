"""What the common presses, the import, the journal of the backup and the nightly work cost on one store.
python3 writes.py FOLDER OUT.json [only]   FOLDER is a copy: it writes"""
import datetime as dt, json, os, random, re, sys, time
sys.path[:0] = ['tests/growth', 'tests', '.']
from pathlib import Path
import sweep
from sweep import measure, app_profile, sqlwatch
import data, timeutil
folder, out = sweep.folder, sweep.out
only = sweep.only
app = app_profile.app_of(folder)
config_path = folder / 'config.json'
made = json.loads((folder / 'made.json').read_text())
conf = {**data.config(folder, made['size'])}
config_path.write_text(json.dumps(conf)); app.config_path = config_path
app.graph_worker_on = True  # as on a Machine: edits leave the rebuild to the worker
rnd, maker, at = random.Random(5), data.Maker('small', seed=1000), sweep.ids_of(app)
n = [0]
def nid():
    n[0] += 1
    return f'press-{n[0]}-{time.time_ns()}'
with app.store.connect() as db:
    todos = [r[0] for r in db.execute("SELECT id FROM suggestions WHERE status='pending' ORDER BY created_at DESC LIMIT 60")]
    done = [r[0] for r in db.execute("SELECT id FROM suggestions WHERE status='completed' ORDER BY created_at DESC LIMIT 20")]
    people = [r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength DESC LIMIT 40 OFFSET 5")]
    rare = [r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength LIMIT 5")]
    orgs = [r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='org' ORDER BY strength DESC LIMIT 10")]
    projects = [r[0] for r in db.execute("SELECT id FROM projects LIMIT 10")]
own = lambda _press, **a: app.action(_press, a, True)
take = lambda seq: seq.pop() if seq else (_ for _ in ()).throw(RuntimeError('none left'))
def old(count, stamp):
    events = []
    while len(events) < count:
        events += maker.gmail(rnd, 'work-gmail', data.NOW - dt.timedelta(days=900 + rnd.randrange(300)), f'old{stamp}-{len(events)}')
    return events[:count]
def imported(count=20):
    return app.store.commit_page('work-gmail', None, old(count, time.time_ns()), record_sync=False, history=True)
def changed(**more):
    with app.store.connect() as db:
        r = db.execute("SELECT source_id,account_id,occurred_at FROM events WHERE kind='gmail.message' AND history=0 ORDER BY id DESC LIMIT 1 OFFSET 40").fetchone()
    e = maker.gmail(rnd, r['account_id'], data.NOW, 'x')[0]
    return app.store.commit_page(r['account_id'], {}, [{**e, 'source_id': r['source_id'], 'occurred_at': r['occurred_at'], **more}], record_sync=False)
def journal():
    import backup
    with app.store.connect() as db:
        return {'digest': backup.journal_digest(backup.journal(db, timeutil.clock(), conf))}
def night():
    import retention
    return retention.run(app.store.connect, str(app.store.path), local_tz=timeutil.local_tz(), config=app.config, busy=0)
def copied():
    import chat_mirrors
    target = folder / 'copy.tmp'
    chat_mirrors.scrubbed_copy(app.store.path, target); size = target.stat().st_size; target.unlink()
    return {'mb': size >> 20}
def list_after():
    return app.status_built() if hasattr(app, 'status_built') else app.store.snapshot()
OPS = {
 'press: done': lambda: own('decide', suggestion_id=take(todos), choice='complete', decision_id=nid()),
 'press: dismiss': lambda: own('decide', suggestion_id=take(todos), choice='reject', decision_id=nid()),
 'press: later': lambda: own('decide', suggestion_id=take(todos), choice='snooze', decision_id=nid()),
 'press: Do it': lambda: own('decide', suggestion_id=take(todos), choice='accept', decision_id=nid()),
 'press: reopen': lambda: own('decide', suggestion_id=take(done), choice='reopen', decision_id=nid()),
 'press: chat on a to-do': lambda: own('decide', suggestion_id=take(todos), choice='other', feedback='shorter please', decision_id=nid()),
 'new to-do by hand': lambda: own('card_new', title='Send the numbers ' + nid(), text='Send the numbers'),
 'rename a to-do': lambda: app.store.rename_card(take(todos), 'Another name', decision_id=nid()),
 'new project': lambda: own('project_save', name='Project ' + nid()),
 'rename a person': lambda: own('graph_rename', node_id=take(people), name='New Name' + str(n[0])),
 'edit a person': lambda: own('graph_person_edit', node_id=take(people), fields={'title': 'Director'}),
 'relation of a person': lambda: own('graph_relation', node_id=take(people), related_to=people[-1], relation='manager of'),
 'fact on a person': lambda: own('graph_fact_add', node_id=take(people), text='Likes short mails'),
 'edit an organization': lambda: own('graph_org_edit', node_id=orgs[0], fields={'industry': 'Shipping'}),
 'delete a person for good, seldom written': lambda: own('graph_person_delete', node_id=take(rare)),
 'delete a person for good, often written': lambda: own('graph_person_delete', node_id=take(people)),
 'inbox: done': lambda: own('inbox_change', event=at['mail'], choice='done'),
 'inbox: unread': lambda: own('inbox_change', event=at['mail'], choice='unread'),
 'store: import 20 older mails': imported,
 'store: import 500 older mails': lambda: imported(500),
 'store: Graph takes a slice of history': app.history_graph_step,
 'store: a mail changed at its source': lambda: changed(title='Changed ' + nid()),
 'store: a mail deleted at its source': lambda: changed(deleted=True),
 'backup: journal (within ten minutes of a change)': journal,
 'backup: copy of the database (each night)': copied,
 'night: retention': night,
 'to-do list made again after all this': list_after,
}
rows = []
with app_profile.serving(app):
    for name, call in OPS.items():
        if not only.search(name):
            continue
        runs = [measure(call) for _ in range(1 if 'copy' in name or 'retention' in name else 4)]
        best = sorted(runs[1:] or runs, key=lambda r: r['steps'])[len(runs[1:] or runs) // 2]
        rows.append({'kind': 'write', 'name': name, 'first': runs[0], 'again': best})
        print(f"{name:50} first {runs[0]['s'] * 1000:8.0f} ms {runs[0]['steps']:>11,} | again {best['s'] * 1000:8.0f} ms cpu {best['cpu'] * 1000:7.0f} {best['steps']:>11,} steps {best['pages']:>8,} p  {best['error'] or runs[0]['error']}", flush=True)
        out.write_text(json.dumps({'folder': str(folder), 'at': at, 'rows': rows}))
os._exit(0)
