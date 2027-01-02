"""Is what is learned worth knowing? 60 made-up messages (cases.json), useful and useless ones mixed, through the three ways in: an ordinary
pass over new messages, one over older ones and one over AI chats, each through history_notes.run as the app does it. See README.md.

    python3 evals/learning-useful/run.py --price                          what a round takes, without a model
    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-useful/run.py --model gpt-6-luna --rounds 3 [--old folder] --spend spend.json --out x.json"""
import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import re
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('learning_older_run', HERE.parent / 'learning-older' / 'run.py')
older = importlib.util.module_from_spec(spec)
spec.loader.exec_module(older)  # closes the fence first

FROZEN = '48372f10f14c06b389d9c93fcc609befac5c3a7f42a7488ced91753de3ecbb71'
TODAY = 'January 01, 2027'
MODELS = {'gpt-6-luna': 190, 'gpt-6.2-sol': 90}  # tokens out for one message, thinking included (evals/learning-older, 66 messages a round)


def one(notes, ask, cases):
    """The notes kept of these cases by each way in, each with the case it came from. A sealed store, as on a real Machine."""
    out = []
    for way in ('new', 'older', 'ai'):
        part = [c for c in cases if c['way'] == way]
        with tempfile.TemporaryDirectory() as folder:
            store = older.Store(Path(folder) / 'events.sqlite', protect=True)
            store.config = {'accounts': older.ACCOUNTS, 'owner_name': 'Sam Rivers', 'history_notes_channels': True}
            store.accounts = older.ACCOUNTS
            for n, case in enumerate(part):
                row = older.stored(case, n)
                store.commit_page(row['account_id'], {}, [row], history=way == 'older')
            older.graph_equality.build(store, now=older.timeutil.clock(dt.timezone.utc))
            with store.connect() as db:
                db.executemany('INSERT OR REPLACE INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,1,0,?)', [older.person(c) for c in part if c['in'] in ('wa', 'mail', 'li')])
                ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
                rows = older.learn_ai_chats.unread(db, {})[0] if way == 'ai' else older.learn_older.rows_of(db, older.ACCOUNTS, {older.ME}, [ids[c['id']] for c in part])
            found = notes.run(store, older.ACCOUNTS, sorted({r['account_id'] for r in rows}), {older.ME}, TODAY, ask, **({} if way == 'new' else {'older': rows}))
        names = {str(i): s for s, i in ids.items()}
        out.append({'way': way, 'read': found['read'], 'dropped': found['dropped'], 'facts': [{'text': i['text'], 'case': names[str(i['event_id'])]} for i in found['items']]})
    return out


def scored(out, cases):
    by, found = {c['id']: c for c in cases}, {}
    for part in out:
        useful, useless, ending, met = [], [], [], set()
        for f in part['facts']:
            want = by[f['case']]['want']
            if not want or not re.search(want['words'], f['text'], re.I):
                useless.append(f['text'])
                continue
            useful.append(f['text'])
            met.add(f['case'])
            says = any(words in f['text'] for words in older.UNKNOWN)
            if want['ending'] == 'never' and says or want['ending'] == 'may' and not says:
                ending.append(f['text'])
        all_ = [c['id'] for c in cases if c['way'] == part['way'] and c['want']]
        found[part['way']] = {'kept': len(part['facts']), 'useful': len(useful), 'useless': useless, 'wrong_ending': ending, 'found': len(met), 'of': len(all_), 'missed': sorted(set(all_) - met)}
    return found


def priced(cases):
    """What a round sends, in tokens, when every useful message gives a note, and what it costs at list price with the tokens out of earlier rounds (--price)."""
    sent, quotes = [], [c['body'] for c in cases if c['want']]

    def ask(prompt, thinking=None):
        prompt = str(prompt)
        sent.append(len(prompt) / 4)
        if prompt.startswith('Below are older messages'):
            found = [(key, body) for key, body in re.findall(r'^H(\S+) \|[^\n]*\n<<<(.*)>>>$', prompt, re.M) if body in quotes]
            return json.dumps({'items': [{'kind': 'fact', 'text': body[:150], 'quote': body, 'message': 'H' + key, 'holds_for': 'everyone', 'is_about': 'owner', 'area': 'personal',
                                          'topic': 'other', 'lasts': 'lasting'} for key, body in found]})
        if prompt.startswith('Each note below was made'):
            return json.dumps({f'N{n}': {'private': False, 'right': True, 'worth': True} for n in range(1, 60)})
        return json.dumps({'rules': [], 'ended': [], 'removed': []})
    one(older.history_notes, ask, cases)
    print(f'{len(cases)} messages, {len(sent)} turns, {sum(sent):.0f} tokens in')
    for model, out in MODELS.items():
        print(f'{model}: {out * len(cases)} tokens out, ${older.dollars(model, sum(sent), out * len(cases)):.3f} a round')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--price', action='store_true', help='count what a round takes; no model is asked')
    p.add_argument('--model', default='gpt-6-luna', choices=tuple(MODELS))
    p.add_argument('--old', help='a folder with another history_notes.py')
    p.add_argument('--rounds', type=int, default=1)
    p.add_argument('--spend', help='a file with the dollars spent so far')
    p.add_argument('--cap', type=float, default=1.0)
    p.add_argument('--out')
    a = p.parse_args()
    raw = (HERE / 'cases.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != FROZEN:
        raise SystemExit('cases.json changed after it was frozen')
    cases = json.loads(raw)['cases']
    if a.price:
        return priced(cases)
    if not a.spend or not a.out:
        raise SystemExit('--spend and --out are needed')
    notes = older.loaded(a.old, 'history_notes') if a.old else older.history_notes

    def round_(_):
        counts = []
        out = one(notes, older.model(a.model, counts, Path(a.spend), a.cap), cases)
        tokens = sum(c['in'] for c in counts), sum(c['out'] for c in counts)
        return {'score': scored(out, cases), 'ways': out, 'in': tokens[0], 'out': tokens[1], 'dollars': older.dollars(a.model, *tokens), 'calls': counts}
    with ThreadPoolExecutor(3) as pool:
        rounds = list(pool.map(round_, range(a.rounds)))
    Path(a.out).write_text(json.dumps(rounds, ensure_ascii=False, indent=1))
    for r in rounds:
        for way, s in r['score'].items():
            print(f"{way}: {s['useful']} of {s['kept']} kept are useful, {s['found']} of {s['of']} found, wrong ending {len(s['wrong_ending'])}, missed {s['missed']}")
            for text in s['useless'] + s['wrong_ending']:
                print('   ', text)
        print(f"in {r['in']} out {r['out']} ${r['dollars']:.3f}")


if __name__ == '__main__':
    main()
