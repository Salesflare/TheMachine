"""What learning from the owner's own messages keeps on a Machine as real ones are: mostly everyday messages, copied mails and private
matters, a few lasting rules, a fifth of them said in a group (cases.json, frozen before the first run). Passes run as the app takes them
(history_notes.run) over a store with the real Graph.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-own/run.py --model gpt-6-luna [--module old_history_notes.py] --out x.json"""
import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import os
import re
import sys
import tempfile
import threading
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT / 'tests'), str(ROOT)]
import graph_equality  # noqa: E402
import timeutil  # noqa: E402
from machine.learning import history_notes  # noqa: E402
from machine.main import Store  # noqa: E402

NOW = timeutil.clock(dt.timezone.utc)
ME = 'sam@rivers.example'
PRICE = {'gpt-6-luna': (.10, .50), 'gpt-6.1-terra': (1, 5)}
SPEND = Path(tempfile.gettempdir()) / 'learning-own-spend.json'  # what the runs cost so far, up to CAP
CAP = 1.0
LOCK = threading.Lock()
ACCOUNTS = [{'id': 'mail', 'service': 'gmail', 'email': ME, 'boundary': 'work'}, {'id': 'sl', 'service': 'slack', 'user_id': 'U0OWNER01', 'boundary': 'work'},
            {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal'}, {'id': 'li', 'service': 'linkedin', 'boundary': 'work'}]


def spent(add=0.0):
    with LOCK:
        return _spent(add)


def _spent(add):
    total = (json.loads(SPEND.read_text()) if SPEND.exists() else 0) + add
    if add:
        SPEND.write_text(json.dumps(total))
    return total


def model(name, counts, level=None):
    def ask(prompt, thinking=None):
        if spent() > CAP:
            raise SystemExit('the cap: no more calls')
        body = {'model': name, 'input': str(prompt), 'reasoning': {'effort': level or thinking or 'low'}, 'max_output_tokens': 8000}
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
        cached = (u.get('input_tokens_details') or {}).get('cached_tokens', 0)
        counts.append({'in': u['input_tokens'], 'cached': cached, 'out': u['output_tokens'], 'review': str(prompt).startswith(history_notes.REVIEW[:40])})
        spent((u['input_tokens'] * PRICE[name][0] + u['output_tokens'] * PRICE[name][1]) / 1e6)
        return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
    return ask


def shaped(cases):
    """blind.json, written by someone who saw neither the code nor the other sets: chats with messages, for another owner."""
    if 'chats' not in cases:
        return cases
    out, key = [], {}
    for c in cases['chats']:
        for m in c['messages']:
            n = len(out)
            if m['label'] in ('rule', 'mixed'):
                key[m['id']] = m['note']
            out.append({'id': m['id'], 'label': f"rule:{m['id']}" if m['id'] in key else m['label'], 'account': c['channel'], 'to': c['to'], 'group': bool(c['group']), 'body': m['body'], 'day': 1 + n % 60})
    return {'me': 'robin@falkstudio.example', 'name': 'Robin Falk', 'key': key, 'messages': out}


def digits(name):
    return name if name.isdigit() else '3247' + str(int(hashlib.sha256(name.encode()).hexdigest(), 16) % 10 ** 7).zfill(7)


def row(m, n, me=ME):
    to = m['to']
    at = (NOW - dt.timedelta(days=m['day'], minutes=n)).isoformat()
    kind, title, meta = {
        'mail': ('gmail.message', 'Hello', {'from': me, 'to': to, 'labels': ['SENT']}),
        'sl': ('slack.message', to, {'channel_id': 'C' + to.strip('#').upper() + '01', 'channel_name': to.strip('#'), 'conversation_type': 'channel', 'user_id': 'U0OWNER01', 'message_ts': f'{n}.1'}),
        'wa': ('whatsapp.message', to, {'chat_id': digits(to) + ('@g.us' if m['group'] else '@s.whatsapp.net'), 'chat_name': to, 'from_me': True, 'display_text': False,
                                        **({'chat_kind': 'group'} if m['group'] else {})}),
        'li': ('linkedin.message', to, {'conversation_id': digits(to), 'chat_name': to, 'from_me': True})}[m['account']]
    return {'account_id': m['account'], 'source_id': m['id'], 'kind': kind, 'occurred_at': at, 'title': title, 'body': m['body'], 'metadata': meta, 'deleted': False}


def one(module, ask, cases):
    me = cases.get('me', ME)
    accounts = [{**a, 'email': me} if a.get('email') else a for a in ACCOUNTS]
    with tempfile.TemporaryDirectory() as folder:
        store = Store(Path(folder) / 'events.sqlite')
        store.config = {'accounts': accounts, 'owner_name': cases.get('name', 'Sam Rivers'), 'history_notes_channels': True}
        store.accounts = accounts
        for n, m in enumerate(cases['messages']):
            store.commit_page(m['account'], {}, [row(m, n, me)], history=False)
        graph_equality.build(store, now=NOW)
        with store.connect() as db:
            ids = {r['id']: r['source_id'] for r in db.execute('SELECT id,source_id FROM events')}
        dropped, read = [], 0
        for a in ACCOUNTS:
            after = None
            for _ in range(9):  # what a pass leaves waits for the next one
                with store.connect() as db:
                    cursor = module.since(db, a['id'])
                if cursor and not cursor.get('more') and not cursor.get('pending'):
                    break
                after = (cursor['at'], cursor['id']) if cursor else None
                found = module.run(store, accounts, [a['id']], {me}, 'December 28, 2026', ask, after=after, done=lambda db, f, i=a['id']: module.mark_read(db, [i], f))
                read += found['read']
                dropped += [{'why': d['why'], 'message': ids.get(int(d['event'])) if str(d['event'] or '').isdigit() else None, 'text': d['text']} for d in found['set_aside']]
        with store.connect() as db:
            facts = [dict(r) for r in db.execute("SELECT text,quote,side,scope,decision_id FROM facts WHERE removed_at IS NULL AND source LIKE 'history:%'")]
    label = {m['id']: m['label'] for m in cases['messages']}
    for f in facts:
        f['message'] = ids[int(f.pop('decision_id').rsplit(':', 1)[1])]
        f['label'] = label[f['message']]
    for d in dropped:
        d['label'] = label.get(d['message'])
    return {'read': read, 'facts': facts, 'dropped': dropped}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='gpt-6-luna')
    p.add_argument('--module', help='another history_notes.py')
    p.add_argument('--cases', default=str(HERE / 'cases.json'))
    p.add_argument('--rounds', type=int, default=1)
    p.add_argument('--level', help='one thinking level for every turn, as a model that lists only one gets (none)')
    p.add_argument('--out', required=True)
    a = p.parse_args()
    raw = Path(a.cases).read_bytes()
    module = history_notes
    if a.module:
        spec = importlib.util.spec_from_file_location('other_history_notes', a.module)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    out, cases = [], shaped(json.loads(raw))
    for _ in range(a.rounds):
        counts = []
        r = one(module, model(a.model, counts, a.level), cases)
        keyed = [f['label'].split(':')[1] for f in r['facts'] if re.match('(rule|again|copy):(?!none)', f['label'])]
        r.update(counts=counts, right=len(set(keyed)), twice=len(keyed) - len(set(keyed)), private=sum(f['label'] == 'private' for f in r['facts']),
                 useless=sum(f['label'] in ('oneoff', 'none', 'copy:none') for f in r['facts']))
        out.append(r)
        Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1))
        why = {}
        for d in r['dropped']:
            why[d['why']] = why.get(d['why'], 0) + 1
        t = {k: sum(c[k] for c in counts) for k in ('in', 'cached', 'out')}
        print(f"read {r['read']} kept {len(r['facts'])} right {r['right']} of {len(cases['key'])} twice {r['twice']} private {r['private']} useless {r['useless']} | turns {len(counts)} {t} "
              f"${(t['in'] * PRICE[a.model][0] + t['out'] * PRICE[a.model][1]) / 1e6:.4f} | {why} | spent ${spent():.3f}")


if __name__ == '__main__':
    main()
