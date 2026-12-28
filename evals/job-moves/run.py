"""What changed?, a person's new job as the news (machine/routines/what_changed.py, moves): do the two judges find the reason in
someone's own earlier words, and stay quiet when there is none? Made-up people (cases.json), a real model, graded in code.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/job-moves/run.py --model <model> [--runs 2] [--cap 200000]

Every person moved this week and wrote with the owner earlier; `reason`: their words give one to write now. The pass as it
ships, eight people at a time, but without the weekly cap, so that every person is judged and counted."""
import argparse
import datetime as dt
import json
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent), str(HERE.parent / 'historical-revisit'), str(HERE.parent)]
import timeutil  # noqa: E402
NOW = dt.datetime(2026, 11, 9, 18, tzinfo=dt.timezone.utc)
ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'boundary': 'work:Larkspur', 'email': 'robin@larkspur.example'},
            {'id': 'wa', 'service': 'whatsapp', 'boundary': 'work:Larkspur'}]


def load(store, people):
    from machine.graph import core as graph
    from machine.people import crm, job_news
    from machine.store import first_look
    events = []
    with store.connect() as db:
        graph.ensure(db)
        crm.ensure(db)
        for a in ACCOUNTS:  # each connection's first import is in, as the sync marks it
            first_look.note_first_import(db, a['id'], {'mode': 'incremental'})
        db.commit()
    for n, p in enumerate(people):
        address, number = f'person{n}@mail{n}.example', f'1555000{n:04d}'
        for mine, days, text in ((False, p['days'], p['said']), (True, p['days'] - 1, p['answer'])):
            source = f"{p['id']}-{int(mine)}"
            if p['channel'] == 'email':
                them, me = f"{p['name']} <{address}>", 'Robin Hale <robin@larkspur.example>'
                account, kind, title = 'w', 'gmail.message', 'Re: ' + p['old']
                meta = {'from': me if mine else them, 'to': them if mine else me, 'thread_id': p['id'], 'labels': ['SENT' if mine else 'INBOX']}
            else:
                account, kind, title = 'wa', 'whatsapp.message', p['name']
                meta = {'chat_id': number + '@s.whatsapp.net', 'chat_name': p['name'], 'from': 'Robin' if mine else p['name'], 'sender_display': p['name'],
                        'from_me': mine, 'message_id': source, 'display_text': False}
            at = (NOW - dt.timedelta(days=days)).isoformat()
            store.commit_page(account, {}, [{'account_id': account, 'source_id': source, 'kind': kind, 'deleted': False, 'occurred_at': at, 'title': title,
                                             'body': text, 'metadata': meta}], history=True)
            events.append((source, f'person:{n}', at))
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        for n, p in enumerate(people):
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,'{}')", (f'person:{n}', p['name']))
        for source, node, at in events:
            db.execute('INSERT OR REPLACE INTO graph_events(event_id,node_id,direct,at) SELECT id,?,1,? FROM events WHERE source_id=?', (node, at, source))
        for n, p in enumerate(people):
            job_news.moved(db, f'person:{n}', {'title': p['title'], 'company': p['new']}, (NOW - dt.timedelta(days=2)).isoformat(), 'catch_up', old={'company': p['old']}, now=NOW.isoformat())


def main():
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--effort', default='low')
    p.add_argument('--runs', type=int, default=2)
    p.add_argument('--cap', type=int, default=200000)
    p.add_argument('--show', action='store_true')
    a = p.parse_args()
    from run import ask  # evals/historical-revisit/run.py
    import machine.main as main_module
    from machine.routines import opportunities, what_changed
    what_changed.MOVES_A_WEEK = opportunities.CAP = 99
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    cases, spent, totals = json.loads((HERE / 'cases.json').read_text())['cases'], [0, 0], []
    parts = -(-len(cases) // opportunities.GROUPS)
    for n in range(a.runs):
        found, dropped = {}, {}
        for start in range(parts):
            people = cases[start::parts]  # some with a reason in each
            with tempfile.TemporaryDirectory() as temp:
                timeutil.pin(NOW)
                store = main_module.Store(Path(temp) / 'r.sqlite')
                store.accounts = ACCOUNTS
                load(store, people)
                app = object.__new__(main_module.App)
                app.store, app.config, app.fleet, app.opportunity_dropped = store, {'accounts': ACCOUNTS, 'owner_name': 'Robin Hale'}, None, dropped
                talk = []
                app.opportunity_model = lambda config, text: talk.append((text, ask(base, key, a.model, a.effort, text, spent, a.cap))) or talk[-1][1]
                with store.connect() as db:
                    run_id = opportunities.begin(db)
                _, error = app.opportunity_pass(run_id, NOW, revisit=True)
                if error:
                    raise SystemExit(error)
                with store.connect() as db:
                    for row in db.execute('SELECT title,body FROM suggestions'):
                        who = next(p for p in people if p['name'] in row['title'] + row['body'])
                        found[who['id']] = (row['title'], row['body'])
                timeutil.pin(None)
                missed = [p for p in people if p['expect'] == 'reason' and p['id'] not in found] if a.show else ()
                for p in missed:
                    print(f"--- missed {p['id']}:", *(answer for text, answer in talk if p['name'] in text), sep='\n')
        right = [c['id'] for c in cases if c['expect'] == 'reason' and c['id'] in found]
        wrong = [c['id'] for c in cases if c['expect'] == 'nothing' and c['id'] in found]
        totals.append({'found': len(right), 'of': sum(c['expect'] == 'reason' for c in cases), 'missed': [c['id'] for c in cases if c['expect'] == 'reason' and c['id'] not in found],
                       'wrong': wrong, 'nothing': sum(c['expect'] == 'nothing' for c in cases), 'dropped': dropped})
        if a.show:
            for one, (title, body) in found.items():
                print(f'--- {one}: {title}\n{body}\n')
    print(json.dumps({'model': a.model, 'effort': a.effort, 'runs': totals, 'tokens_in_out': spent}, indent=1))


if __name__ == '__main__':
    main()
