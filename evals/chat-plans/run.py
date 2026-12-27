"""Plans agreed in a chat (machine/meetings/chat_plans.py): is what would show right, on the right day, and what is missed? The frozen
chats go through the review as it runs (App.review_step on a throwaway store), each language's chats of one day together, as a
review a few minutes after them would read them. The bar is in README.md.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/chat-plans/run.py --model gpt-6-luna --cap 0.8 --spend <file> --out <file>

--with-plan: only the chats that have one. --arms on,off: off is the review without the field, for what it costs."""
import argparse
import collections
import datetime as dt
import functools
import hashlib
import importlib.util
import json
import os
import random
import sys
import tempfile
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
PRICES = {'gpt-6-luna': (.10, .50), 'gpt-6.1-terra': (1, 5), 'gpt-6.2-sol': (2, 10)}  # dollars per million tokens at list price, in and out; cached input counted in full
ZONE = ZoneInfo('Europe/Brussels')
OWNER = {'name': 'Sam Rivers', 'email': 'sam@rivers.example', 'company': 'Rivers Studio', 'role': 'Runs a small design studio'}


# --loose: the first of two steps only names the chats another model should look at (second_look.py --loose)
LOOSE = ('"plans": [{"event_id": id}],',
         'Plans: when a chat might settle that the owner and someone else will do something together or be somewhere on a particular day, add its latest message to `plans`. '
         'Only a first pick, someone else decides: when in doubt, add it. A plan makes no to-do and changes no other key.')


def moment(text):
    return dt.datetime.fromisoformat(text).replace(tzinfo=ZONE)


@functools.lru_cache(1)
def review_eval():
    """evals/review-batch/run.py, whose Machine and call to the model this shares."""
    spec = importlib.util.spec_from_file_location('review_batch_eval', HERE.parent / 'review-batch' / 'run.py')
    review = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(review)
    return review


class Spend:
    """Tokens and list-price dollars of every run that names this file; no call starts past the cap."""

    def __init__(self, path, cap, effort='low'):
        self.path, self.cap, self.effort = Path(path), cap, effort
        self.kept = json.loads(self.path.read_text()) if self.path.exists() else {'dollars': 0, 'by': {}}

    def call(self, prompt, model, what):
        if self.kept['dollars'] >= self.cap:
            raise SystemExit(f"stopped at the cap: ${self.kept['dollars']:.3f}")
        body = {'model': model, 'input': prompt, 'reasoning': {'effort': self.effort}, 'max_output_tokens': 8000}
        reply = review_eval().post(os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY'], body)
        use = reply.get('usage') or {}
        tokens = use.get('input_tokens', 0), use.get('output_tokens', 0)
        row = self.kept['by'].setdefault(f'{what} {model}', [0, 0, 0])
        row[:] = [row[0] + 1, row[1] + tokens[0], row[2] + tokens[1]]
        self.kept['dollars'] += sum(n * p for n, p in zip(tokens, PRICES[model])) / 1e6
        self.path.write_text(json.dumps(self.kept, indent=1))
        return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])


def world(cases):
    """One language's chats of one day as a Machine of the review's own set (evals/review-batch)."""
    signals = [{'key': f'C{n}-{i}', 'at': moment(m['at']).isoformat(), 'body': m['text'], 'from_me': m['from'] == 'owner', 'from': m['from'], 'account': 'chat',
                'kind': 'whatsapp.message', 'chat': c['id'], 'chat_name': 'Friends' if c['group'] else next(x['from'] for x in c['messages'] if x['from'] != 'owner'), 'group': c['group']}
               for n, c in enumerate(cases) for i, m in enumerate(c['messages'])]
    now = max(moment(m['at']) for c in cases for m in c['messages']) + dt.timedelta(minutes=5)
    return {'machine': 'chats', 'now': now.astimezone(dt.timezone.utc).isoformat(), 'owner': {**OWNER, 'language': cases[0]['lang']}, 'prior': [], 'todos': [],
            'signals': signals, 'items': [], 'accounts': [{'id': 'chat', 'service': 'whatsapp'}]}


def run(review, main, cases, arm, model, spend):
    """{case id: (its plans as they stand, what was refused)}, and how many messages were left unreviewed."""
    from seams import patch_everywhere
    from machine.app import plan_days
    from machine.meetings import chat_plans
    machine, entries = world(cases), []
    with patch_everywhere(main, 'now', return_value=machine['now']), tempfile.TemporaryDirectory() as folder:
        app, ids, _ = review.seed(main, machine, folder, batch=True)
        app.config['chat_plans'] = arm == 'on'

        def turn(prompt):
            text = spend.call(prompt, model, arm)
            try:
                entries.extend(e for e in json.loads(text[text.find('{'):text.rfind('}') + 1]).get('plans') or [] if isinstance(e, dict))
            except (ValueError, AttributeError):
                pass
            return text
        app.batch_turn, app.settled_turn = turn, lambda prompt: ''  # its check of new to-dos: not what is measured
        app.review_step(lambda request: {'status': 'error', 'error': 'runtime_error'})
        with app.store.connect() as db:
            left = db.execute('SELECT count(*) FROM events WHERE analyzed_version<version').fetchone()[0]
    places = {ids[f'C{n}-{i}']: (c, i) for n, c in enumerate(cases) for i in range(len(c['messages']))}
    found, refused = collections.defaultdict(list), collections.defaultdict(list)
    for entry in entries:
        case, i = places.get(int(entry['event_id']) if str(entry.get('event_id') or '').isdigit() else 0, (None, 0))
        if not case:
            refused[None].append({'why': 'message', 'entry': entry})
            continue
        rows = [{'id': n, 'at': moment(m['at']), 'who': m['from'], 'owner': m['from'] == 'owner', 'text': m['text']} for n, m in enumerate(case['messages'])]
        plan, why = chat_plans.checked({**entry, 'event_id': i}, rows, dt.datetime.fromisoformat(machine['now']).astimezone(ZONE))
        if plan and not plan.get('off') and not (plan := plan_days.fits(plan, rows)):
            why = 'day'
        if plan:
            found[case['id']].append(plan)
        else:
            refused[case['id']].append({'why': why, 'entry': entry})
    return {c['id']: (chat_plans.current(found[c['id']]), refused[c['id']]) for c in cases}, left, refused[None]


def score(cases, got):
    """What the bar asks, over these cases."""
    shown = [(c, p) for c in cases for p in got[c['id']][0]]
    on_day = [bool(c['plan']) and p['day'] in c['plan']['days'] for c, p in shown]
    right = [d and p['time'] == c['plan']['time'] for d, (c, p) in zip(on_day, shown)]
    wanted = [c for c in cases if c['plan']]
    hit = {c['id'] for ok, (c, _) in zip(right, shown) if ok}
    own = [c for c in wanted if c['messages'][-1]['from'] == 'owner']
    return {'chats': len(cases), 'shown': len(shown), 'right': sum(right), 'wrong day': sum(bool(c['plan']) and not d for d, (c, _) in zip(on_day, shown)),
            'no plan there': sum(not c['plan'] for c, _ in shown), 'plans': len(wanted), 'found': len(hit), 'own': len(own), 'own found': sum(c['id'] in hit for c in own)}


SETS = ('held-out', 'blind', 'blind-2', 'day-counts')


def cases_of(name):
    """The chats of a set, which must be the ones that were frozen."""
    raw = (HERE / name / 'cases.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() not in (HERE / 'FROZEN').read_text().split():
        sys.exit(f'the {name} set differs from FROZEN')
    return json.loads(raw)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--set', default='held-out', choices=SETS)
    p.add_argument('--model', required=True, choices=PRICES)
    p.add_argument('--cap', type=float, required=True, help='list-price dollars, over every run with this --spend file')
    p.add_argument('--spend', required=True)
    p.add_argument('--out', required=True)
    p.add_argument('--arms', default='on')
    p.add_argument('--with-plan', action='store_true')
    p.add_argument('--without-plan', action='store_true')
    p.add_argument('--sample', type=int, default=0, help='only so many of those chats, the same ones each time')
    p.add_argument('--loose', action='store_true')
    p.add_argument('--effort', default='low')
    p.add_argument('--groups', type=int, default=0, help='only the first so many calls, to see what one costs')
    a = p.parse_args()
    cases = [c for c in cases_of(a.set) if (c['plan'] or not a.with_plan) and not (c['plan'] and a.without_plan)]
    if a.sample:
        picked = {c['id'] for c in random.Random(7).sample(cases, a.sample)}
        cases = [c for c in cases if c['id'] in picked]
    groups = collections.defaultdict(list)
    for c in cases:
        at = c['messages'][-1]['at']
        groups[c['lang'], at[:10], at[11:13] < '06'].append(c)  # one just after midnight on its own: a review reads it then
    groups = [groups[k] for k in sorted(groups)]
    if a.groups:
        groups = groups[:a.groups]
        cases = [c for g in groups for c in g]
    review = review_eval()
    app = review.load_app()
    app.set_timezone(ZONE.key)
    spend, report = Spend(a.spend, a.cap, a.effort), {}
    if a.loose:
        from machine.meetings import chat_plans
        chat_plans.FIELD, chat_plans.RULE = LOOSE
    for arm in a.arms.split(','):
        got, left, lost = {}, 0, []
        for group in groups:
            answers, unread, nowhere = run(review, app, group, arm, a.model, spend)
            got.update(answers)
            left += unread
            lost += nowhere
        parts = {'all': cases, **{'language ' + x: [c for c in cases if c['lang'] == x] for x in sorted({c['lang'] for c in cases})},
                 **{'situation ' + x: [c for c in cases if c['scene'] == x] for x in dict.fromkeys(c['scene'] for c in cases)}}
        report[arm] = {'left unreviewed': left, 'score': {k: score(v, got) for k, v in parts.items()}, 'refused': dict(collections.Counter(r['why'] for _, rs in got.values() for r in rs)),
                       'no such message': lost, 'cases': {c['id']: {'want': c['plan'], 'shown': got[c['id']][0], 'refused': got[c['id']][1]} for c in cases}}
        print(arm, 'left', left, 'refused', report[arm]['refused'])
        for k, v in report[arm]['score'].items():
            print(f'{k:32}', '  '.join(f'{n} {x}' for n, x in v.items()), flush=True)
        for c in cases:
            shown = got[c['id']][0]
            if arm == 'on' and (sum(score([c], got)[k] for k in ('wrong day', 'no plan there')) or len(shown) != bool(c['plan']) or score([c], got)['right'] < len(shown)):
                print('  ', c['id'], 'want', c['plan'], 'shown', [(x['day'], x['time']) for x in shown], 'refused', [(r['why'], r['entry']) for r in got[c['id']][1]])
    report['spend'] = spend.kept
    Path(a.out).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
    print('spend so far', json.dumps(spend.kept))


if __name__ == '__main__':
    main()
