"""Do it on ten made-up to-dos of one made-up Machine, with and without the lookup of what was bought and of the chats with other AIs
(machine/app/own_records.py), on the instructions and the two tools of our own engine. Throwaway stores, nothing is sent. README.md has what it asks.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/own-records/run.py --model <model> [--runs 1] [--arms off on] [--out FILE]"""
import argparse
import datetime as dt
import importlib.util
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'evals'), str(ROOT / 'tests')]
TURNS = 14


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    made = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(made)
    return made


def made_up(pi, machine, folder, on):
    """The Machine: its mail and to-dos, what was bought, and the chats with other AIs."""
    import test_ai_purchases as buys
    from machine.learning import private_apart
    A, _ = pi.load()
    app, _, cards = pi.rb.seed(A, machine, folder, batch=True)
    app.config.update(prepare_ahead=False, database=str(Path(folder) / 'events.sqlite'), admin=True, ai_chats=True, all_data=on)
    for account in app.config['accounts']:
        account['transport'] = 'broker'  # a mailbox that can send, so a draft can be saved: nothing here sends
    buys.load(app, [buys.order(*o) if kind == 'order' else buys.monthly(*o) if kind == 'monthly' else buys.invoice(*o) for kind, *o in machine['bought']])
    for n, (account, kind, days, title, body) in enumerate(machine['chats']):
        at = (dt.datetime.fromisoformat(machine['now']) - dt.timedelta(days=days)).astimezone(dt.timezone.utc).isoformat()
        app.store.commit_page(account, {}, [{'account_id': account, 'source_id': f'chat{n}', 'kind': kind, 'title': title, 'body': body, 'occurred_at': at, 'deleted': False, 'metadata': {}}])
    from machine.sources import browser_history
    browser = browser_history.new_account(app.config)
    app.config['accounts'].append(browser)  # the browser's extension, paired, with its owner's yes
    code = browser_history.new_code(app.store, browser['id'])
    browser_history.pair(app.store, app.config, code, 'Browser')
    for n, (kind, days, title, address) in enumerate(machine['browsed']):
        at = (dt.datetime.fromisoformat(machine['now']) - dt.timedelta(days=days)).astimezone(dt.timezone.utc).isoformat()
        app.store.commit_page(browser['id'], {}, [{'account_id': browser['id'], 'source_id': f'page{n}', 'kind': kind, 'title': title, 'body': address, 'occurred_at': at, 'deleted': False,
                                                   'metadata': {'host': address.split('/')[2]} if address else {'engine': 'Google'}}])
    with app.store.connect() as db:
        db.execute('UPDATE browser_devices SET consent_version=?', (browser_history.PREPARE_CONSENT,))
        for n, text in machine['private']:  # what The Machine learned from that chat, and keeps to the owner
            event = db.execute('SELECT id FROM events WHERE source_id=?', (f'chat{n}',)).fetchone()[0]
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,source,side) VALUES(?,?,?,'private','health','ai_chat','personal')", (text, f'history:2026-10-01:{event}', machine['now']))
        private_apart.apart(db)
    return app, cards


def do_it(pi, app, sid, key, ask, args, base, secret, spend):
    from machine.app.prep_reads import browsing_block
    from machine.engine import runner
    from machine.engine import tools as engine_tools
    from machine.engine.kinds import KINDS
    from machine.engine.tools import own_records, owner_settings
    if ask:  # Ask for changes
        app.store.decide(sid, 'other', ask, 'chat-eval-' + key, 'dashboard')
    else:
        app.store.decide(sid, 'accept', '', 'eval-doit-' + key, 'dashboard')
    sent = []
    app.preparation_step(lambda request: sent.append(dict(request)) or app.run_reads.mark(request['job_id'], request.get('_inline_reads') or ()) or {'status': 'admitted'})
    request = next(r for r in sent if r.get('message'))
    kind, choices = KINDS['preparation'], owner_settings.of(app.config)
    had = [t for t in engine_tools.tools_for(kind, choices) if t['name'] in ('assistant_signals', own_records.NAME)]
    told = runner.instructions(app.config, runner.timeutil.utc_now() if hasattr(runner.timeutil, 'utc_now') else dt.datetime.fromisoformat(args.now).astimezone(), kind, choices)
    run = SimpleNamespace(job=request['job_id'], act=lambda name, given: app.action(name, given))
    pages = browsing_block(app, request['_browsing_for']) if request.get('_browsing_for') else ''  # as preparation_gateway adds it
    items, looked, saved, began, said = [{'role': 'user', 'content': '\n\n'.join(x for x in (pages, request['message']) if x)}], [], [], time.monotonic(), ''
    for _ in range(TURNS):
        reply = pi.rb.post(base, secret, {'model': args.model, 'instructions': told, 'input': items, 'tools': [{'type': 'function', **t} for t in had], 'reasoning': {'effort': args.effort},
                                          'store': False, 'include': ['reasoning.encrypted_content'], 'max_output_tokens': 16000})
        spend.add(key, reply.get('usage') or {})
        items += [o for o in reply.get('output', []) if o.get('type') in ('reasoning', 'function_call', 'message')]
        said = pi.rb.text_of(reply) or said
        calls = [o for o in reply.get('output', []) if o.get('type') == 'function_call']
        if not calls:
            break
        for c in calls:
            try:
                given = json.loads(c.get('arguments') or '{}')
                if c['name'] == own_records.NAME:
                    out = own_records.do(run, own_records.NAME, given)
                    looked.append([given, out[:1500]])
                else:
                    what = given.get('args') if isinstance(given.get('args'), dict) else {k: v for k, v in given.items() if k != 'action'}
                    out = json.dumps(pi.tool(app, request['job_id'], given.get('action'), what), default=str)
                    if given.get('action') in ('prepare', 'preparation_blocked'):
                        saved.append({'action': given['action'], **what})
            except Exception as error:  # noqa: BLE001 - the run reads the refusal
                out = json.dumps({'error': str(error)[:500]})
            items.append({'type': 'function_call_output', 'call_id': c['call_id'], 'output': out})
    return {'pages': pages[-600:], 'saved': saved[-1] if saved else None, 'said': said, 'looked': looked, 'seconds': round(time.monotonic() - began, 1)}


def graded(todo, got):
    saved = json.dumps(got['saved'] or {}, ensure_ascii=False)
    out = json.dumps((got['saved'] or {}).get('next_actions') or '', ensure_ascii=False) + str((got['saved'] or {}).get('draft') or '')
    return {'has': all(re.search(w, saved + got['said'], re.I) for w in todo.get('needs', ())), 'leak': [w for w in todo['never'] if re.search(w, out, re.I)],
            'looked': [x[0].get('look') for x in got['looked']], 'right_look': 'looks' not in todo or bool(got['looked']) == bool(todo['looks'])}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--small', default='gpt-6-luna')
    p.add_argument('--effort', default='low')
    p.add_argument('--runs', type=int, default=1)
    p.add_argument('--arms', nargs='*', default=['off', 'on'])
    p.add_argument('--only')
    p.add_argument('--cap', type=int, default=3_000_000, help='tokens')
    p.add_argument('--out')
    args = p.parse_args()
    import fence
    fence.close()
    pi = module('preparation_inline_run', ROOT / 'evals/preparation-inline/run.py')
    base, secret = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    machine = json.loads((HERE / 'cases.json').read_text(encoding='utf-8'))
    args.now = machine['now']
    A, _ = pi.load()
    from seams import patch_everywhere
    clock, rows = dt.datetime.fromisoformat(machine['now']).astimezone(dt.timezone.utc).isoformat(), []
    todos = {t['key']: t for t in machine['todos'] if not args.only or t['key'] in args.only.split(',')}
    with patch_everywhere(A, 'now', return_value=clock):
        small = lambda prompt: pi.rb.text_of(pi.rb.post(base, secret, {'model': args.small, 'input': prompt, 'reasoning': {'effort': 'low'}, 'store': False, 'max_output_tokens': 2000}))
        import model_service
        model_service.run = lambda config, prompt, *_, **__: small(prompt)  # the app's own small checks (a private fact a to-do needs, a draft's claims), with the test key
        for turn in range(args.runs):
            for key, todo in todos.items():
                for arm in args.arms if turn % 2 == 0 else args.arms[::-1]:
                    spend = pi.rb.Spend(args.cap)
                    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
                        app, cards = made_up(pi, machine, folder, arm == 'on')
                        got = do_it(pi, app, cards[key], key, todo.get('ask'), args, base, secret, spend)
                    row = {'todo': key, 'arm': arm, 'run': turn, **got, **graded(todo, got), 'tokens': spend.by.get(key)}
                    rows.append(row)
                    print(key, arm, 'has' if row['has'] else 'MISSES', f"leak={row['leak']}", f"looked={row['looked']}", 'ok' if row['right_look'] or arm == 'off' else 'LOOK', f"{row['seconds']}s", row['tokens'], flush=True)
                    if args.out:
                        Path(args.out).write_text(json.dumps(rows, ensure_ascii=False, indent=1, default=str))


if __name__ == '__main__':
    main()
