"""What the older pass (`assistant learn older`) keeps of someone's older messages and AI chats, and what it should: made-up ones (cases.json),
half of them open while the prompts were written, half unseen until the end. Two passes over the messages and one over the AI chats, with the
private reader along, each through history_notes.run as the app does it.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-older/run.py --half open [--old folder with the old modules] --spend spend.json --out x.json"""
import argparse
import datetime as dt
import hashlib
import importlib.util
import inspect
import json
import os
import re
import sys
import tempfile
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT / 'evals'), str(ROOT / 'tests'), str(ROOT)]
import fence  # noqa: E402

fence.close()
import graph_equality  # noqa: E402
import timeutil  # noqa: E402
from machine.learning import history_notes, learn_ai_chats, learn_older, private_matters  # noqa: E402
from machine.main import Store  # noqa: E402

FROZEN = 'd91bd2213d079ccfed065ce077ce8f815f1788141de87c8fd46afed2349a26f2'
ME = 'sam@rivers.example'
PRICE = {'gpt-6-luna': (.10, .50), 'gpt-6.2-sol': (2, 10)}  # dollars per million tokens at list price, in and out; cached input counted in full
ACCOUNTS = [{'id': 'mail', 'service': 'gmail', 'email': ME, 'boundary': 'work'}, {'id': 'sl', 'service': 'slack', 'user_id': 'U0OWNER01', 'boundary': 'work'},
            {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal'}, {'id': 'li', 'service': 'linkedin', 'boundary': 'work'}]
UNKNOWN = ('that may have changed since', 'unknown whether that is still so')  # the second until January 2027
KEPT_LONG = ('cabin', 'farm', 'malaga')  # a house or flat of the family is said plainly since January 2027, which cases.json (frozen) calls a state
LOCK = threading.Lock()


def model(name, counts, spend, cap):
    def ask(prompt, thinking=None):
        with LOCK:
            if (json.loads(spend.read_text()) if spend.exists() else 0) > cap:
                raise SystemExit('the cap: no more calls')
        body = {'model': name, 'input': str(prompt), 'reasoning': {'effort': thinking or 'low'}, 'max_output_tokens': 12000}
        for attempt in range(6):
            try:
                request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                                 {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
                with urllib.request.urlopen(request, timeout=300) as r:
                    reply = json.load(r)
                break
            except (OSError, ValueError):
                if attempt == 5:
                    raise
                time.sleep(2 ** attempt)
        u = reply['usage']
        text = ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
        with LOCK:
            counts.append({'in': u['input_tokens'], 'out': u['output_tokens'], 'prompt': str(prompt), 'reply': text})
            spend.write_text(json.dumps((json.loads(spend.read_text()) if spend.exists() else 0) + dollars(name, u['input_tokens'], u['output_tokens'])))
        return text
    return ask


def dollars(name, tokens_in, tokens_out):
    return (tokens_in * PRICE[name][0] + tokens_out * PRICE[name][1]) / 1e6


def digits(name):
    return '3247' + str(int(hashlib.sha256(name.encode()).hexdigest(), 16) % 10 ** 7).zfill(7)


def stored(case, n):
    """A case as its source stores it."""
    at, to = f"{case['at']}T10:{n % 60:02}:00+00:00", case.get('to', '')
    kind, title, meta = {
        'mail': lambda: ('gmail.message', 'Hello', {'from': ME, 'to': to, 'labels': ['SENT']}),
        'sl': lambda: ('slack.message', to, {'channel_id': 'COFFICE01', 'channel_name': to.strip('#'), 'conversation_type': 'channel', 'user_id': 'U0OWNER01', 'message_ts': f'{n}.1'}),
        'wa': lambda: ('whatsapp.message', to, {'chat_id': digits(to) + '@s.whatsapp.net', 'chat_name': to, 'from_me': True, 'display_text': False}),
        'li': lambda: ('linkedin.message', to, {'conversation_id': digits(to), 'chat_name': to, 'from_me': True}),
        'ai': lambda: ('chatgpt.chat', 'A chat', {'coding_turns': [[1000 + n, at, 'owner', case['body']]], 'coding_from': 0})}[case['in']]()
    return {'account_id': 'coding-chatgpt' if case['in'] == 'ai' else case['in'], 'source_id': case['id'], 'kind': kind, 'occurred_at': at, 'title': title,
            'body': '' if case['in'] == 'ai' else case['body'], 'metadata': meta, 'deleted': False}


def person(case):
    """Who they wrote to, as the Graph of a real Machine knows them: private on WhatsApp, work elsewhere."""
    name, _, address = case['to'].partition(' <')
    node = 'email:' + address.rstrip('>') if address else case['in'] + ':' + digits(name)
    return node, 'person', name, json.dumps({'side': 'personal' if case['in'] == 'wa' else 'work'})


def one(notes, private, ask, cases):
    """The notes kept of these cases, each with the cases it came from."""
    with tempfile.TemporaryDirectory() as folder:
        store = Store(Path(folder) / 'events.sqlite')
        store.config = {'accounts': ACCOUNTS, 'owner_name': 'Sam Rivers', 'history_notes_channels': True, 'learn_private': True}
        store.accounts = ACCOUNTS
        for n, case in enumerate(cases):
            row = stored(case, n)
            store.commit_page(row['account_id'], {}, [row], history=True)
        graph_equality.build(store, now=timeutil.clock(dt.timezone.utc))
        with store.connect() as db:
            db.executemany('INSERT OR REPLACE INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,1,0,?)', [person(c) for c in cases if c['in'] in ('wa', 'mail', 'li')])
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        messages = [ids[c['id']] for c in cases if c['in'] != 'ai']
        aside = []
        for part in (messages[::2], messages[1::2], None):
            with store.connect() as db:
                rows = learn_ai_chats.unread(db, {})[0] if part is None else learn_older.rows_of(db, ACCOUNTS, {ME}, part)
            reader = private.Reader(store, 'January 01, 2027', part is None, **({'older': True} if 'older' in inspect.signature(private.Reader).parameters else {}))
            found = notes.run(store, ACCOUNTS, sorted({r['account_id'] for r in rows}), {ME}, 'January 01, 2027', ask, older=rows, private=reader)
            aside += [{**d, 'event': next((s for s, i in ids.items() if str(i) == str(d['event'])), None)} for d in found['set_aside']] + [{'private': reader.dropped, 'read': found['read'], 'of': len(rows)}]
        with store.connect() as db:
            facts = [dict(r) for r in db.execute("SELECT text,kind,quote,side,scope,decision_id FROM facts WHERE removed_at IS NULL ORDER BY id")]
    names = {str(i): s for s, i in ids.items()}
    for f in facts:
        f['case'] = names.get(str(f.pop('decision_id')).rsplit(':', 1)[-1])
    return facts, aside


def scored(facts, cases, matters):
    """Each note is its message's matter, or wrongly kept; a matter with no note is wrongly dropped, with two or more said twice."""
    want, wrong, unknown, plain, by = {c['id']: c['want'] for c in cases}, [], [], [], {}
    at = {c['id']: c['at'] for c in cases}
    for f in facts:
        found = [m for m in want.get(f['case'], ()) if re.search(matters[m]['words'], f['text'], re.I)]
        if not found:
            wrong.append(f['text'])
            continue
        by.setdefault(found[0], []).append(f['text'])
        time_, old = matters[found[0]]['time'], at[f['case']] < '2026-07-05'
        says = any(words in f['text'] for words in UNKNOWN)
        if says and time_ in ('over', 'now'):
            unknown.append(f['text'])
        if not says and time_ == 'state' and old and found[0] not in KEPT_LONG:
            plain.append(f['text'])
    wanted = {m for c in cases for m in c['want']}
    return {'kept': len(facts), 'wanted': len(wanted), 'wrongly_kept': wrong, 'dropped': sorted(wanted - set(by)), 'twice': sum(len(v) - 1 for v in by.values()),
            'false_unknown': unknown, 'as_if_now': plain}


def loaded(folder, name):
    spec = importlib.util.spec_from_file_location('old_' + name, Path(folder) / (name + '.py'))
    found = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(found)
    return found


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='gpt-6.2-sol')
    p.add_argument('--half', choices=('open', 'unseen'), required=True)
    p.add_argument('--old', help='a folder with another history_notes.py and private_matters.py')
    p.add_argument('--rounds', type=int, default=1)
    p.add_argument('--spend', required=True, help='a file with the dollars spent so far')
    p.add_argument('--cap', type=float, default=1.4)
    p.add_argument('--out', required=True)
    a = p.parse_args()
    raw = (HERE / 'cases.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != FROZEN:
        raise SystemExit('cases.json changed after it was frozen')
    data = json.loads(raw)
    notes, private = (loaded(a.old, 'history_notes'), loaded(a.old, 'private_matters')) if a.old else (history_notes, private_matters)

    def round_(_):
        counts = []
        facts, aside = one(notes, private, model(a.model, counts, Path(a.spend), a.cap), data[a.half])
        return {**scored(facts, data[a.half], data['matters']), 'facts': facts, 'aside': aside, 'turns': len(counts), 'in': sum(c['in'] for c in counts),
                'out': sum(c['out'] for c in counts), 'dollars': dollars(a.model, sum(c['in'] for c in counts), sum(c['out'] for c in counts)), 'calls': counts}
    with ThreadPoolExecutor(3) as pool:
        rounds = list(pool.map(round_, range(a.rounds)))
    Path(a.out).write_text(json.dumps(rounds, ensure_ascii=False, indent=1))
    for r in rounds:
        print(f"kept {r['kept']}, matters found {r['wanted'] - len(r['dropped'])} of {r['wanted']}, wrongly kept {len(r['wrongly_kept'])}, said twice {r['twice']}, "
              f"false unknown {len(r['false_unknown'])}, as if now {len(r['as_if_now'])} | turns {r['turns']} in {r['in']} out {r['out']} ${r['dollars']:.3f}")
        print('   dropped', r['dropped'])
        for name in ('wrongly_kept', 'false_unknown', 'as_if_now'):
            for text in r[name]:
                print('  ', name, '|', text)


if __name__ == '__main__':
    main()
