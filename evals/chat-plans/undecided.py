"""A choice between places or times: does the to-do say only what the chat settled, and quote what was said, never a reaction's text? The made-up
chats of undecided and undecided-2 (English and Dutch; reactions as wacli stores them) go through the product's own code to the to-do:
--way review as the batched review of a Machine on its own AI, one language at once; --way look as the one read of Included AI.
  python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 -u evals/chat-plans/undecided.py --way review --cap 0.3 --spend x.json --out y.json"""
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
import next_actions  # noqa: E402
import timeutil  # noqa: E402
import two_plans  # noqa: E402
from machine import locale_prefs  # noqa: E402
from machine.app import plan_look, plan_todos  # noqa: E402
from machine.sending import calendar_writes  # noqa: E402

MODELS = {'review': 'gpt-6.2-sol', 'look': two_plans.MODEL}


def called(case):
    return case['group'] or next(m['from'] for m in case['messages'] if m['from'] != 'owner')


def machine_of(cases):
    """Every chat as messages of one Machine, for evals/review-batch's seed; a reaction has wacli's text and its marks."""
    signals = []
    for n, c in enumerate(cases):
        for i, m in enumerate(c['messages']):
            body = m['text'] if 'text' in m else f"Reacted {m['react']} to {c['messages'][m['to']]['text']}"
            signals.append({'key': f'C{n}-{i}', 'at': chats.moment(m['at']).isoformat(), 'body': body, 'from_me': m['from'] == 'owner', 'from': m['from'], 'account': 'chat', 'kind': 'whatsapp.message',
                            'chat': c['id'], 'chat_name': called(c), 'group': bool(c['group']), 'meta': {'message_id': f'C{n}-{i}', 'sender_id': m['from'], **({'reaction': {'to': f"C{n}-{m['to']}", 'emoji': m['react']}} if 'react' in m else {})}})
    now = max(chats.moment(m['at']) for c in cases for m in c['messages']) + dt.timedelta(minutes=5)
    return {'machine': 'chats', 'now': now.astimezone(dt.timezone.utc).isoformat(), 'owner': {**chats.OWNER, 'language': cases[0]['lang']}, 'prior': [], 'todos': [], 'signals': signals, 'items': [],
            'accounts': [{'id': 'chat', 'service': 'whatsapp'}]}


def todos(cases, way, ask):
    """{case id: its to-dos as the owner sees them}."""
    from seams import patch_everywhere
    review = chats.review_eval()
    main, machine = review.load_app(), machine_of(cases)
    stored = review.event
    with patch_everywhere(main, 'now', return_value=machine['now']), tempfile.TemporaryDirectory() as folder, \
            patch.object(review, 'event', lambda m, of: (lambda e: {**e, 'metadata': {**e['metadata'], **m['meta']}})(stored(m, of))):
        app, ids, _ = review.seed(main, machine, folder, batch=True)
        app.config['chat_plans'] = True
        app.config['accounts'].append(two_plans.ACCOUNTS[0])
        if way == 'review':
            app.batch_turn, app.settled_turn = (lambda prompt: ask(cases[0]['lang'], prompt)), lambda prompt: ''
            app.review_step(lambda request: {'status': 'error', 'error': 'runtime_error'})
        else:
            for n, c in enumerate(cases):
                mine = [ids[f'C{n}-{i}'] for i in range(len(c['messages']))]
                app.plan_look_turn = lambda prompt, c=c: ask(c['id'], prompt)
                plan_look.keep(app, [{'event_id': mine[-1]}], set(mine), dt.datetime.fromisoformat(machine['now']))
        out = {c['id']: [] for c in cases}
        with app.store.connect() as db:
            chat_of = {plan_todos.chat_key(db.execute('SELECT * FROM events WHERE id=?', (ids[f'C{n}-0'],)).fetchone()): c['id'] for n, c in enumerate(cases)}
            for sid, chat, *_ in plan_todos.kept(db):
                row = db.execute('SELECT title,body,next_action FROM suggestions WHERE id=?', (sid,)).fetchone()
                for a in next_actions.actions(json.loads(row['next_action'] or 'null')):
                    at = None if a['all_day'] else dt.datetime.fromisoformat(a['start']).astimezone(chats.ZONE)
                    out[chat_of[chat]].append({'day': a['start'] if a['all_day'] else at.date().isoformat(), 'time': at and at.strftime('%H:%M'), 'where': a.get('location') or None,
                                               'title': a['title'], 'body': row['body']})
    return out


def wrong(case, found):
    """What is not as the chat has it, in words; [] when all is right."""
    want = case['plan']
    if not want or len(found) != 1:
        return [] if len(found) == bool(want) else [f'{len(found)} to-dos']
    x, people = found[0], {m['from'] for m in case['messages']} - {'owner'}
    place = (x['where'] or '').casefold()
    return [what for what, bad in {
        'day': x['day'] != want['day'], 'time': x['time'] != want['time'],
        'place': not (None in want['where'] and not place) and not any(w and w.casefold() in place for w in want['where']),
        'quotes a reaction': any(m['react'] in x['body'] or 'Reacted' in x['body'] for m in case['messages'] if 'react' in m),
        'lists the people': sum(p in x['title'] for p in people) > 1}.items() if bad]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--way', required=True, choices=MODELS)
    p.add_argument('--set', default='undecided', choices=('undecided', 'undecided-2'))
    for name in ('--spend', '--out'):
        p.add_argument(name, required=True)
    p.add_argument('--cap', type=float, required=True)
    a = p.parse_args()
    cases, groups = chats.cases_of(a.set), collections.defaultdict(list)
    for c in cases:
        groups[c['lang']].append(c)
    kept = json.loads(Path(a.out).read_text()) if Path(a.out).exists() else {}
    spend = chats.Spend(a.spend, a.cap)

    def ask(key, prompt):
        if key not in kept:
            kept[key] = spend.call(prompt, MODELS[a.way], 'undecided ' + a.way)
            Path(a.out).write_text(json.dumps(kept, indent=1, ensure_ascii=False))
        return kept[key]
    locale_prefs._current.update(locale='en-US', language='en')
    tally = collections.Counter()
    with patch.object(timeutil, 'LOCAL_TZ', chats.ZONE), patch.object(next_actions, 'granted_scopes', lambda *_: {calendar_writes.SCOPE}):
        for group in groups.values():
            got = todos(group, a.way, ask)
            for c in group:
                bad = wrong(c, got[c['id']])
                tally.update({'chats': 1, 'right': not bad, **dict.fromkeys(bad, 1)})
                print('ok  ' if not bad else 'BAD ', c['id'], ', '.join(bad), [(x['day'], x['time'], x['where'], x['title'], x['body']) for x in got[c['id']]])
    print(a.way, dict(tally), 'spend', json.dumps(spend.kept))


if __name__ == '__main__':
    main()
