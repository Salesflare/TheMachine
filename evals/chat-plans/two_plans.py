"""Plans in one chat side by side: are the to-dos open at the end the plans that still stand? Each chat goes through the product's own code
(machine/app/plan_look.py) on a throwaway Machine, read again at each of its cuts, with only the better model asked. The older sets, read once
at their end, say whether a new wording of the prompt lost what the last one had. Every answer is kept in --out, so scoring again costs nothing.
  python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 -u evals/chat-plans/two_plans.py --set two-plans --cap 0.3 --spend x.json --out y.json"""
import argparse
import datetime as dt
import json
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

import run as chats

sys.path[:0] = [str(chats.HERE.parent.parent), str(chats.HERE.parent)]
if __name__ == '__main__':
    import fence
    fence.close()
import next_actions  # noqa: E402
import timeutil  # noqa: E402
from machine import locale_prefs, main as machine_main, todo_states  # noqa: E402
from machine.app import plan_look, plan_todos  # noqa: E402
from machine.sending import calendar_writes  # noqa: E402

MODEL = plan_look.DECIDES.partition('/')[2]
ACCOUNTS = [{'id': 'cal', 'service': 'calendar', 'boundary': 'personal:home', 'email': 'alex@home.example', 'transport': 'gog', 'client': 'default'},
            {'id': 'chat', 'service': 'whatsapp', 'boundary': 'personal:home'}]


def shaped(case):
    """An older set's chat as one of this set: read once, at its end."""
    if 'stand' in case:
        return {**case, 'stand': [{'days': [p['day']], **p} for p in case['stand']]}
    return {**case, 'cuts': [len(case['messages'])], 'stand': [case['plan']] if case['plan'] else [], 'gone': []}


def prompts(case):
    """What is asked at each cut; the product keeps at most a week and 30 messages of a chat."""
    return [chats_prompt(case['messages'][:n]) for n in case['cuts']]


def chats_prompt(messages):
    return plan_look.plan_look_prompt([(chats.moment(m['at']), m['from'], m['text']) for m in messages])


def end(case, answers):
    """[(day, time, title, days asked)] of the to-dos open at the end, and of those that were open at some point."""
    with tempfile.TemporaryDirectory() as folder:
        store = machine_main.Store(Path(folder) / 'e.sqlite')
        app = object.__new__(machine_main.App)
        app.store, app.config = store, {'accounts': ACCOUNTS, 'chat_plans': True}
        store.accounts, done, ever = ACCOUNTS, 0, set()
        name = 'Friends' if case['group'] else next(m['from'] for m in case['messages'] if m['from'] != 'owner')
        for cut, answer in zip(case['cuts'], answers):
            for n, m in enumerate(case['messages'][done:cut], done):
                store.commit_page('chat', {}, [{
                    'account_id': 'chat', 'source_id': f'm{n}', 'kind': 'whatsapp.message', 'occurred_at': chats.moment(m['at']).astimezone(dt.timezone.utc).isoformat(), 'title': name,
                    'body': m['text'], 'deleted': False, 'metadata': {'chat_id': 'c', 'chat_name': name, 'from_me': m['from'] == 'owner', 'from': m['from'], 'sender_id': m['from']}}])
            with store.connect() as db:
                ids = [r[0] for r in db.execute('SELECT id FROM events ORDER BY occurred_at,id')][done:]
            done = cut
            app.plan_look_turn = lambda prompt, answer=answer: answer
            plan_look.keep(app, [{'event_id': ids[-1]}], set(ids), chats.moment(case['messages'][cut - 1]['at']) + dt.timedelta(minutes=2))
            with store.connect() as db:
                now_open = []
                for sid, _, day, clock, status in plan_todos.kept(db):
                    if status in todo_states.OPEN_NOT_SNOOZED:
                        title = db.execute('SELECT title FROM suggestions WHERE id=?', (sid,)).fetchone()[0].partition(': ')[2]
                        asks = db.execute('SELECT questions FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
                        now_open.append((day, clock, title, bool(asks and asks[0])))
                ever |= {x[:2] for x in now_open}
        return now_open, ever


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--set', required=True, choices=(*chats.SETS, 'two-plans', 'two-plans-2'))
    p.add_argument('--without-plan', action='store_true', help='only the chats of an older set in which nothing stands')
    for name in ('--spend', '--out'):
        p.add_argument(name, required=True)
    p.add_argument('--cap', type=float, required=True)
    a = p.parse_args()
    cases = [c for c in map(shaped, chats.cases_of(a.set)) if not (a.without_plan and c['stand'])]
    out = json.loads(Path(a.out).read_text()) if Path(a.out).exists() else {}
    spend = chats.Spend(a.spend, a.cap)
    jobs = [(c['id'], n, prompt) for c in cases for n, prompt in enumerate(prompts(c)) if f"{c['id']}/{n}" not in out]
    with ThreadPoolExecutor(4) as pool:
        for (i, n, _), text in zip(jobs, pool.map(lambda j: spend.call(j[2], MODEL, 'two plans'), jobs)):
            out[f'{i}/{n}'] = text
            Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False))
    total = dict.fromkeys(('stand', 'open right', 'closed wrongly', 'never found', 'gone', 'still open', 'open wrong', 'asks', 'named', 'could be named'), 0)
    locale_prefs._current.update(locale='en-US', language='en')
    with patch.object(timeutil, 'LOCAL_TZ', chats.ZONE), patch.object(next_actions, 'granted_scopes', lambda *_: {calendar_writes.SCOPE}):
        for c in cases:
            now_open, ever = end(c, [out[f"{c['id']}/{n}"] for n in range(len(c['cuts']))])
            fits = lambda p, x: x[0] in p['days'] and x[1] == p['time']  # noqa: E731
            right = [next((x for x in now_open if fits(p, x)), None) for p in c['stand']]
            lost = [any(fits(p, x) for x in ever) for p, x in zip(c['stand'], right) if not x]
            gone = {(g['day'], g['time']) for g in c['gone']}
            stale = [x for x in now_open if x[:2] in gone]
            wrong = [x for x in now_open if x not in right and x not in stale]
            named = [any(w.casefold() in x[2].casefold() for w in p['words']) for p, x in zip(c['stand'], right) if x and p.get('words')]
            for k, v in (('stand', len(right)), ('open right', len(right) - len(lost)), ('closed wrongly', sum(lost)), ('never found', len(lost) - sum(lost)), ('gone', len(gone)), ('still open', len(stale)),
                         ('open wrong', len(wrong)), ('asks', sum(x[3] for x in now_open)), ('named', sum(named)), ('could be named', len(named))):
                total[k] += v
            if lost or stale or wrong:
                print(c['id'], c['scene'], '| open:', now_open, '| stand:', [(p['days'], p['time']) for p in c['stand']], '| gone:', sorted(gone, key=str))
            if a.set.startswith('two-plans'):
                print('  ', c['id'], [x[2] for x in now_open])
    print(a.set, len(cases), 'chats', total, 'spend', json.dumps(spend.kept))


if __name__ == '__main__':
    main()
