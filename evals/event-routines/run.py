"""Runs the made-up messages in development.json or held-out.json through the real trigger code (machine/routines/triggers.py:
read, the plain-code filter, then the small model in batches) for four triggers, and scores which messages would have
started each routine against the labels. A throwaway store; no routine runs, nothing is sent.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/event-routines/run.py --model gpt-6-luna [--set held-out] [--root <checkout>]

Prints, per trigger: precision and recall by conversation (each starts one run: one with a labeled message should,
one without shouldn't) and the small model's tokens per 1,000 incoming messages; next to it a keyword baseline (no
model, history left out). README.md has more."""
import argparse
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRIGGERS = {'bug': 'Whenever a customer reports a bug, check GitHub for existing reports and prepare a follow-up',
            'invoice': 'Whenever an invoice comes in, add it to my expenses sheet',
            'meeting': 'Whenever someone asks me for a meeting, propose two times',
            'lead': 'Whenever a new lead reaches out, look them up and draft a reply'}
KEYWORDS = {'bug': ('bug', 'error', 'broken', 'crash'), 'invoice': ('invoice', 'factuur', 'rechnung', 'facture'),
            'meeting': ('meeting', 'call', 'meet'), 'lead': ('pricing', 'demo', 'trial', 'interested')}
ACCOUNTS = [{'id': 'work', 'service': 'gmail', 'email': 'sam@larkspur.example', 'boundary': 'work:Larkspur'},
            {'id': 'slack', 'service': 'slack', 'boundary': 'work:Larkspur'},
            {'id': 'intercom', 'service': 'intercom', 'boundary': 'work:Larkspur'},
            {'id': 'cal', 'service': 'calendar', 'boundary': 'work:Larkspur', 'email': 'sam@larkspur.example'},
            {'id': 'home', 'service': 'gmail', 'email': 'sam@home.example', 'boundary': 'personal'},
            {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal'}]
TOKEN_CAP = 1_000_000


def ask(base, key, model, prompt):
    """(text, input tokens, output tokens) of one turn."""
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': 'low'}, 'max_output_tokens': 2000}
    for attempt in range(6):
        try:
            request = urllib.request.Request(base + '/responses', json.dumps(body).encode(), {'Authorization': key, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=180) as r:
                reply = json.load(r)
            used = reply.get('usage') or {}
            return (''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or []),
                    used.get('input_tokens', 0), used.get('output_tokens', 0))
        except urllib.error.HTTPError as error:
            if error.code == 400 or attempt == 5:
                raise
            time.sleep(2 ** attempt)
        except (OSError, ValueError) as error:
            if attempt == 5:
                raise ValueError(type(error).__name__) from None
            time.sleep(2 ** attempt)


def account_of(m):
    """The made-up account of the message's service in its area (mail: the one the message names)."""
    from machine import kinds
    service = kinds.KINDS[m['kind']]['service']
    if service == 'gmail':
        return 'home' if m.get('account') == 'home' else 'work'
    return next(a['id'] for a in ACCOUNTS if a['service'] == service)


def event_of(m, n, now):
    """A made-up message as its source stores it."""
    import datetime as dt
    meta = {'thread_id': m.get('thread') or m['id'], 'from': m.get('from', '')}
    if m.get('from_me'):
        meta.update(from_me=True, labels=['SENT'])
        if m['kind'] == 'slack.message':
            meta['user_id'] = 'UOWNER'
    if m.get('list'):
        meta['list_unsubscribe'] = '<https://list.example/u>'
    if m['kind'] == 'calendar.event':
        organizer = m.get('organizer') or ('sam@larkspur.example' if not m.get('invite') else 'someone@other.example')
        meta.update(organizer={'email': organizer, 'self': organizer == 'sam@larkspur.example'},
                    attendees=[{'email': 'sam@larkspur.example', 'responseStatus': 'needsAction'}])
    return {'account_id': account_of(m), 'source_id': m['id'], 'kind': m['kind'], 'title': m.get('title') or '',
            'body': m.get('body') or '', 'deleted': False, 'metadata': meta,
            'occurred_at': (now - dt.timedelta(minutes=5 * n)).isoformat()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', default='gpt-6-luna')
    parser.add_argument('--set', default='development')
    parser.add_argument('--root', default=str(HERE.parent.parent))
    args = parser.parse_args()
    sys.path[:0] = [args.root]
    import machine.main as main
    from machine.routines import triggers as tr
    from machine.store import events as event_store
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    messages = json.loads((HERE / f'{args.set}.json').read_text())
    folder = tempfile.TemporaryDirectory()
    store = main.Store(Path(folder.name) / 'e.sqlite')
    store.accounts = ACCOUNTS
    store.owner_user_ids = {'UOWNER'}
    now = sys.modules['machine.timeutil'].clock()  # loaded by machine.main from --root
    by_source = {}
    with store.connect() as db:  # connections whose first import is in before these: every message here comes in live
        for a in ACCOUNTS:
            store.note_first_import(db, a['id'], {})
    for n, m in enumerate(messages):
        e = event_of(m, n, now)
        store.commit_page(e['account_id'], {}, [e], history=bool(m.get('history')))
    with store.connect() as db:
        for row in db.execute('SELECT id,source_id FROM events'):
            by_source[row['id']] = row['source_id']
    labels = {m['id']: set(m.get('labels') or []) for m in messages}
    thread = {m['id']: m.get('thread') or m['id'] for m in messages}
    spent = 0
    print(f'{args.set}: {len(messages)} messages, model {args.model}\n')
    print('| Trigger | Precision | Recall | Tokens per 1,000 messages | Keyword baseline P / R |')
    print('| --- | --- | --- | --- | --- |')
    for name, words in TRIGGERS.items():
        trigger = tr.read(words, ACCOUNTS)['trigger']
        ids = [a['id'] for a in tr.accounts_for(trigger, ACCOUNTS)]
        used = [0]

        def model(prompt):
            text, i, o = ask(base, key, args.model, prompt)
            used[0] += i + o
            return text
        with store.connect() as db:
            rows, _ = tr.candidates(db, trigger, ids, 0, event_store.message_check(db, {'accounts': ACCOUNTS}), {'UOWNER'})
        if spent > TOKEN_CAP:
            sys.exit('token cap reached')
        found = tr.judge(trigger, rows, model) or []
        spent += used[0]
        # scored by conversation, as runs start: one that should start a run (any message labeled) against one that would
        fired = {thread[by_source[r['id']]] for r in found}
        truth = {thread[i] for i, keys in labels.items() if name in keys}
        hits = len(fired & truth)
        keyword = {thread[m['id']] for m in messages if not m.get('history')
                   and any(k in (m.get('title', '') + ' ' + m.get('body', '')).lower() for k in KEYWORDS[name])}
        kh = len(keyword & truth)
        print(f'| {name} | {hits}/{len(fired)} = {hits / max(1, len(fired)):.2f} | {hits}/{len(truth)} = {hits / max(1, len(truth)):.2f} | '
              f'{round(used[0] * 1000 / len(messages))} | {kh / max(1, len(keyword)):.2f} / {kh / max(1, len(truth)):.2f} |')
        wrong = sorted(fired - truth)
        missed = sorted(truth - fired)
        if wrong or missed:
            print(f'|  | extra: {", ".join(wrong) or "none"} | missed: {", ".join(missed) or "none"} | | |')
    print(f'\nTokens in all: {spent}')


if __name__ == '__main__':
    main()
