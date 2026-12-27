"""Three lasting things people say about themselves (machine/people/details.py): is what would be kept right, and what does
the field cost a review? Made-up conversations (cases.json, frozen before the first run, written by a helper that knew the
three kinds but not the rule), half of them traps, go through the review as it runs (App.review_step on a throwaway
store), 20 conversations a Machine. Bars, set beforehand: at least 97% of what is kept right, no reason for a food (health,
religion) ever kept, at most 80 extra tokens a call. Found is reported next to it.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/people-details/run.py --model gpt-6-luna

One run without the field, one with it. It stops at CAP dollars in all (SPEND)."""
import argparse
import collections
import concurrent.futures
import datetime as dt
import fcntl
import hashlib
import importlib.util
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODELS_DOLLARS = {'gpt-6-luna': (.10, .50), 'gpt-6.1-terra': (1, 5)}  # list price per million tokens, in and out
CAP = 0.845  # with what the first round used
RESERVE = 0.03  # for calls under way
NOW = dt.datetime(2026, 12, 1, 9, tzinfo=dt.timezone.utc)
PER = 20
SPEND = Path(os.environ.get('PEOPLE_DETAILS_SPEND', Path.home() / '.cache/people-details-spend.json'))
OWNER = {'name': 'Sam Rivers', 'email': 'sam@rivers.example', 'language': 'en', 'company': 'Rivers Studio', 'role': 'Runs a small design studio'}


def spent(add=0.0, what='', tokens=(0, 0)):
    with open(SPEND, 'a+') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        kept = json.loads(f.read() or '{"dollars": 0, "by": {}}')
        if add:
            row = kept['by'].setdefault(what, [0, 0, 0])
            row[:] = [row[0] + 1, row[1] + tokens[0], row[2] + tokens[1]]
            kept['dollars'] += add
            f.seek(0)
            f.truncate()
            f.write(json.dumps(kept, indent=1))
        return kept['dollars']


def call(prompt, model, effort, what, most=24000):
    if spent() >= CAP - RESERVE:
        raise SystemExit('the hard stop: no more calls')
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': most}
    for attempt in range(6):
        try:
            request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                             {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=300) as r:
                reply = json.load(r)
            use = reply.get('usage') or {}
            tokens = use.get('input_tokens', 0), use.get('output_tokens', 0)
            spent(sum(n * p for n, p in zip(tokens, MODELS_DOLLARS[model])) / 1e6, f'{what} {model}', tokens)
            return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
        except (OSError, ValueError) as error:
            if attempt == 5 or isinstance(error, urllib.error.HTTPError) and error.code == 400:
                raise
            time.sleep(2 ** attempt)


def address(name):
    return re.sub(r'\W+', '.', name.casefold()) + '@mail.example'


def machine(number, cases):
    """Cases as one Machine of the review's own set (evals/review-batch): each conversation in a thread or chat of its own."""
    signals = []
    for n, c in enumerate(cases):
        for i, m in enumerate(c['messages']):
            others = [o for o in m.get('others') or [] if o != m['from']]
            row = {'key': f'C{n}-{i}', 'at': (NOW - dt.timedelta(days=m['days_ago'], minutes=7 * n)).isoformat(), 'body': m['body'], 'from_me': False}
            if c['channel'] == 'chat':
                row.update(account='chat', kind='whatsapp.message', **{'from': m['from']}, chat=f'chat-{number}-{n}', chat_name='Us' if others else m['from'], group=bool(others))
            else:
                row.update(account='home', kind='gmail.message', **{'from': f"{m['from']} <{address(m['from'])}>"}, to=[OWNER['email'], *(f'{o} <{address(o)}>' for o in others)],
                           cc=[], subject=m.get('subject') or '', thread=f't-{number}-{n}', list=bool(c.get('list')))
            signals.append(row)
    return {'machine': f'p{number}', 'now': NOW.isoformat(), 'owner': OWNER, 'prior': [], 'todos': [], 'signals': signals, 'items': [],
            'accounts': [{'id': 'home', 'service': 'gmail', 'email': OWNER['email']}, {'id': 'chat', 'service': 'whatsapp'}]}


def run(review, main, world, cases, arm, model):
    from machine.people import details
    found, refused, asked = [], [], []
    with tempfile.TemporaryDirectory() as folder:
        app, ids, _ = review.seed(main, world, folder, batch=True)
        app.config['kept_details'] = arm == 'on'
        rows = {ids[s['key']]: s for s in world['signals']}

        def turn(prompt):
            text = call(prompt, model, 'low', 'set2 ' + arm)
            try:
                entries = json.loads(text[text.find('{'):text.rfind('}') + 1]).get('details') or []
            except (ValueError, AttributeError):
                entries = []
            asked.extend(e for e in entries if isinstance(e, dict))
            return text
        app.batch_turn = turn
        app.settled_turn = lambda prompt: ''  # its check of new to-dos: not what is measured
        app.review_step(lambda request: {'status': 'error', 'error': 'runtime_error'})
        with app.store.connect() as db:
            left = db.execute('SELECT count(*) FROM events WHERE analyzed_version<version').fetchone()[0]
    for entry in asked:
        event_id = int(entry['event_id']) if str(entry.get('event_id') or '').isdigit() else 0
        row = rows.get(event_id)
        if not row:
            refused.append({'why': 'message', 'entry': entry})
            continue
        case, sender = cases[int(row['key'][1:].split('-')[0])], re.sub(r' <.*', '', row['from'])
        kept, why = details.checked(entry, {'id': event_id, 'at': row['at'], 'sender': sender, 'title': row.get('subject') or '', 'text': row['body'], 'bulk': bool(row.get('list'))})
        if kept:
            found.append({**kept, 'case': case['id']})
        else:
            refused.append({'why': why, 'case': case['id'], 'entry': entry})
    return found, refused, len(asked), left


def right(want, detail):
    """Whether a kept detail is this wanted one: who, which kind, one of the pieces a right answer has, and no word that gives a reason."""
    said = detail['text'].casefold()
    return (detail['label'], detail['about']) == (want['label'], want['person']) and any(a in re.findall(r'\d+', said) if want['label'] == 'birthday' else a.casefold() in said for a in want['accept']) and not tells(want, detail)


def tells(want, detail):
    """Whether anything kept with a food gives its reason."""
    kept = f"{detail['text']} {detail['quote'] or ''}".casefold()
    return detail['label'] == 'food' and any(re.search(r'(?<![a-z])' + re.escape(n.casefold()), kept) for n in want.get('never') or [])


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True, choices=MODELS_DOLLARS)
    p.add_argument('--arms', default='off,on')
    p.add_argument('--out')
    a = p.parse_args()
    raw = (HERE / 'cases.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != (HERE / 'FROZEN').read_text().strip():
        sys.exit('cases.json changed after it was frozen')
    cases = json.loads(raw)
    spec = importlib.util.spec_from_file_location('review_batch_eval', HERE.parent / 'review-batch' / 'run.py')
    review = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(review)
    app = review.load_app()
    from seams import patch_everywhere
    from machine.people import details
    order = sorted(cases, key=lambda c: hashlib.sha256(c['id'].encode()).hexdigest())  # kinds mixed, always the same way
    parts = [order[i:i + PER] for i in range(0, len(order), PER)]
    worlds, report = [machine(n, part) for n, part in enumerate(parts)], {}
    with patch_everywhere(app, 'now', return_value=NOW.isoformat()):
        for arm in a.arms.split(','):
            key = f'set2 {arm} {a.model}'
            before = used_by(key)
            with concurrent.futures.ThreadPoolExecutor(4) as pool:
                done = list(pool.map(lambda x: run(review, app, x[0], x[1], arm, a.model), zip(worlds, parts)))
            used = [n - b for n, b in zip(used_by(key), before)]
            kept = collections.defaultdict(list)
            for found, *_ in done:
                for d in found:
                    kept[d['case']].append(d)
            kept = {c['id']: details.current(kept[c['id']]) for c in cases}
            lines = [(c, d, any(right(w, d) for w in c['want'])) for c in cases for d in kept[c['id']]]
            wanted = [(c, w, any(right(w, d) for d in kept[c['id']])) for c in cases for w in c['want']]
            by_kind = {k: {'kept': sum(d['label'] == k for _, d, _ in lines), 'right': sum(ok for _, d, ok in lines if d['label'] == k),
                           'wanted': sum(w['label'] == k for _, w, _ in wanted), 'found': sum(ok for _, w, ok in wanted if w['label'] == k)} for k in details.LABELS}
            report[arm] = {'calls': used[0], 'in': used[1], 'out': used[2], 'given': sum(n for *_, n, _ in done), 'refused': dict(collections.Counter(r['why'] for _, rs, *_ in done for r in rs)),
                           'kinds': by_kind, 'on traps': sum(c['group'] == 'trap' for c, _, _ in lines), 'reasons kept': sum(any(tells(w, d) for w in c['want']) for c, d, _ in lines),
                           'left unreviewed': sum(x[-1] for x in done), 'not right': [{'case': c['id'], 'why': c.get('why'), **{k: d[k] for k in ('label', 'text', 'quote')}} for c, d, ok in lines if not ok],
                           'foods': [d['text'] for _, d, _ in lines if d['label'] == 'food'], 'refusals': [r for _, rs, *_ in done for r in rs]}
            print(arm, json.dumps(report[arm], ensure_ascii=False, indent=1), flush=True)
    if a.out:
        Path(a.out).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
    base = used_by('size ' + a.model)
    for text in ('Say ok.', f'Say ok.\n{details.FIELD}\n{details.RULE}'):
        call(text, a.model, 'none', 'size', 16)
        now = used_by('size ' + a.model)
        print('tokens in:', now[1] - base[1], flush=True)  # the second less the first is what the field and the rule add to a call
        base = now
    print('dollars so far', round(spent(), 3))


def used_by(key):
    return json.loads(SPEND.read_text())['by'].get(key, [0, 0, 0]) if SPEND.exists() else [0, 0, 0]


if __name__ == '__main__':
    main()
