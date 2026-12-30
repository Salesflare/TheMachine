"""A plan is offered for the calendar, and the chat goes on: does the open offer end up with the time and place it has now (machine/app/plan_later.py)?
The offer is made by the product's own code, then the later messages are read as they would be: by the one look of Included AI (--way look, each
message a read of its own, or --at-once), by the whole batched review (--way review), or only named by its small model (--way names).
Every answer goes through the product's checks on a throwaway Machine; what counts is the step on the to-do at the end.
  python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 -u evals/chat-plans/later.py --way look --cap 0.2 --spend x.json --out y.json"""
import argparse
import collections
import datetime as dt
import json
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import run as chats

sys.path[:0] = [str(chats.HERE.parent.parent), str(chats.HERE.parent), str(chats.HERE.parent.parent / 'tests')]
import fence  # noqa: E402
fence.close()  # before anything of the app is imported
import two_plans  # noqa: E402
import next_actions  # noqa: E402
import timeutil  # noqa: E402
from machine import locale_prefs  # noqa: E402
from machine.app import plan_look, plan_todos  # noqa: E402
from machine.sending import calendar_writes  # noqa: E402

MODELS = {'look': two_plans.MODEL, 'review': 'gpt-6.2-sol', 'names': 'gpt-6-luna'}


def offer(app, db_ids, case):
    """The to-do as it was made when the plan was agreed."""
    with app.store.connect() as db:
        row = db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id=?', (db_ids[-1],)).fetchone()
        messages = plan_todos.chat(db, row, app.store.owner_user_ids, chats.ZONE)
    p = case['plan']
    plan = {'event_id': db_ids[-1], 'asked_id': db_ids[0], 'day': p['day'], 'time': p['time'], 'what': p['what'], 'where': None}
    sid = plan_todos.offer(app, plan, row, messages, chats.ZONE)
    assert sid, 'no offer for ' + case['id']
    return sid


def shown(app, sid):
    """(its time, its place, whether it says it was only suggested) and how many offers there are."""
    with app.store.connect() as db:
        open_ones = [k[0] for k in plan_todos.kept(db) if k[4] == 'prepared']
        action = next(iter(next_actions.actions(db.execute('SELECT next_action FROM suggestions WHERE id=?', (sid,)).fetchone()[0])))
    at = None if action['all_day'] else dt.datetime.fromisoformat(action['start']).astimezone(chats.ZONE).strftime('%H:%M')
    return {'time': at, 'where': action.get('location') or None, 'suggested': bool((action.get('later') or {}).get('suggested')), 'offers': len(open_ones)}


def message(case, n, m):
    name = 'Friends' if case['group'] else next(x['from'] for x in case['agreed'] if x['from'] != 'owner')
    return {'account_id': 'chat', 'source_id': f'm{n}', 'kind': 'whatsapp.message', 'occurred_at': chats.moment(m['at']).astimezone(dt.timezone.utc).isoformat(), 'title': name, 'body': m['text'], 'deleted': False,
            'metadata': {'chat_id': 'c', 'chat_name': name, 'from_me': m['from'] == 'owner', 'from': m['from'], 'sender_id': m['from']}}


def by_look(case, ask, at_once):
    with tempfile.TemporaryDirectory() as folder:
        app = object.__new__(two_plans.machine_main.App)
        app.store = two_plans.machine_main.Store(Path(folder) / 'e.sqlite')
        app.store.accounts = two_plans.ACCOUNTS
        app.config = app.store.config = {'accounts': two_plans.ACCOUNTS, 'chat_plans': True}

        def add(rows, first):
            for n, m in enumerate(rows, first):
                app.store.commit_page('chat', {}, [message(case, n, m)])
            with app.store.connect() as db:
                return [r[0] for r in db.execute('SELECT id FROM events ORDER BY occurred_at,id')][first:]
        sid = offer(app, add(case['agreed'], 0), case)
        done = len(case['agreed'])
        for n, part in enumerate([case['then']] if at_once else [[m] for m in case['then']]):
            ids = add(part, done)
            done += len(part)
            app.plan_look_turn = lambda prompt, n=n: ask(f"{case['id']}/{'all' if at_once else n}", prompt, {case['id']: sid})
            plan_look.keep(app, [{'event_id': ids[-1]}], set(ids), chats.moment(part[-1]['at']) + dt.timedelta(minutes=2))
        return shown(app, sid)


def by_review(way, cases, ask):
    """One language's chats together, as one review reads them. names: only which chats the answer names."""
    review = chats.review_eval()
    main = review.load_app()
    both = [{'id': c['id'], 'lang': c['lang'], 'group': c['group'], 'messages': c['agreed'] + c['then']} for c in cases]
    machine = chats.world(both)
    early = {f'C{n}-{i}' for n, c in enumerate(cases) for i in range(len(c['agreed']))}
    machine['prior'], machine['signals'] = [s for s in machine['signals'] if s['key'] in early], [s for s in machine['signals'] if s['key'] not in early]
    from machine.meetings import chat_plans
    from seams import patch_everywhere
    named, out = set(), {}
    given = (chat_plans.FIELD, chat_plans.RULE) if way == 'review' else chat_plans.LOOSE
    with patch_everywhere(main, 'now', return_value=machine['now']), tempfile.TemporaryDirectory() as folder:
        app, ids, _ = review.seed(main, machine, folder, batch=True)
        app.config['chat_plans'] = True
        app.config['accounts'].append(two_plans.ACCOUNTS[0])
        app.batch_plans = lambda model=None: given
        sids = {c['id']: offer(app, [ids[f'C{n}-{i}'] for i in range(len(c['agreed']))], c) for n, c in enumerate(cases)}

        def turn(prompt):
            text = ask(f"{way}/{cases[0]['id']}", prompt, sids)
            if way == 'names':
                named.update(int(e['event_id']) for e in json.loads(text[text.find('{'):text.rfind('}') + 1]).get('plans') or [] if str(e.get('event_id')).isdigit())
                return json.dumps({k: v for k, v in json.loads(text[text.find('{'):text.rfind('}') + 1]).items() if k != 'plans'})
            return text
        app.batch_turn, app.settled_turn = turn, lambda prompt: ''
        app.review_step(lambda request: {'status': 'error', 'error': 'runtime_error'})
        for n, c in enumerate(cases):
            mine = {ids[f'C{n}-{i}'] for i in range(len(c['agreed']), len(c['agreed'] + c['then']))}
            out[c['id']] = {'named': bool(mine & named)} if way == 'names' else shown(app, sids[c['id']])
            if way != 'names':
                with app.store.connect() as db:  # the others are other chats of the same Machine
                    chat = next(k[1] for k in plan_todos.kept(db) if k[0] == sids[c['id']])
                    out[c['id']]['offers'] = sum(k[1] == chat and k[4] == 'prepared' for k in plan_todos.kept(db))
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--way', required=True, choices=MODELS)
    p.add_argument('--at-once', action='store_true', help='look: one read after all later messages')
    for name in ('--spend', '--out'):
        p.add_argument(name, required=True)
    p.add_argument('--cap', type=float, required=True)
    a = p.parse_args()
    cases = chats.cases_of('later')
    kept = json.loads(Path(a.out).read_text()) if Path(a.out).exists() else {}
    spend, got = chats.Spend(a.spend, a.cap, 'none' if a.way == 'names' else 'low'), {}  # as Included AI runs its small model

    def ask(key, prompt, sids):
        """sids: {case: its to-do}, a new id each run, so an answer is kept with the case in its place."""
        if key not in kept:
            text = spend.call(prompt, MODELS[a.way], 'later ' + a.way)
            for case, sid in sids.items():
                text = text.replace(sid, case)
            kept[key] = text
            Path(a.out).write_text(json.dumps(kept, indent=1, ensure_ascii=False))
        text = kept[key]
        for case, sid in sids.items():
            text = text.replace(case, sid)
        return text
    locale_prefs._current.update(locale='en-US', language='en')
    with patch.object(timeutil, 'LOCAL_TZ', chats.ZONE), patch.object(next_actions, 'granted_scopes', lambda *_: {calendar_writes.SCOPE}):
        if a.way == 'look':
            for c in cases:
                with patch.object(timeutil, 'now', lambda c=c: chats.moment(c['then'][-1]['at']).isoformat()):
                    got[c['id']] = by_look(c, ask, a.at_once)
        else:
            groups = collections.defaultdict(list)
            for c in cases:  # two of one moment are one plan to the product, so never together
                n = next(n for n in range(9) if all((x['plan']['day'], x['plan']['time']) != (c['plan']['day'], c['plan']['time']) for x in groups[c['lang'], n]))
                groups[c['lang'], n].append(c)
            for group in groups.values():
                got.update(by_review(a.way, group, ask))
    tally = collections.defaultdict(collections.Counter)
    for c in cases:
        want, x = c['want'], got[c['id']]
        if a.way == 'names':
            ok = x['named'] or not want
            tally[c['scene']].update(chats=1, right=ok, named=x['named'])
        else:
            end = want or {'time': c['plan']['time'], 'where': None, 'suggested': False}
            place = not end['where'] and (not x['where'] or bool(want)) or bool(end['where']) and end['where'].casefold() in (x['where'] or '').casefold()
            ok = x['time'] == end['time'] and place and x['offers'] == 1
            tally[c['scene']].update(chats=1, right=ok, **{'wrong time': x['time'] != end['time'] and x['time'] != c['plan']['time'], 'who said it right': ok and (not want or x['suggested'] == end['suggested'])})
        if not ok or want and a.way != 'names' and x['suggested'] != want['suggested']:
            print('  ', c['id'], c['lang'], c['scene'], 'want', want, 'got', x)
    for scene, t in tally.items():
        print(f'{scene:12}', dict(t))
    print(a.way, 'all', dict(sum(tally.values(), collections.Counter())), 'spend', json.dumps(spend.kept))


if __name__ == '__main__':
    main()
