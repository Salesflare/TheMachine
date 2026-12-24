"""Learning from every channel eval: what history_notes keeps from the owner's own messages on Slack, Teams, WhatsApp,
Telegram, Signal, LinkedIn, X and email. Made-up Machines (cases.json, written apart by a separate writer and frozen
before the first run), each message labeled: a lasting rule of the key (rule:rX), an older value a newer rule changed
(old:rX), a one-off, nothing, or someone else's words. Each Machine is loaded into a fresh store and every connection
gets its first pass through the app's own history_notes.run; --main FILE runs another machine/learning/history_notes.py (main's) on
the same store as the baseline. Nothing is sent anywhere but the model.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-channels/run.py --model <model> [--main old.py]

Counted per note kept, by the message its words are from: right (a key rule), one-off, outdated (an old value kept
after the newer one), noise (nothing, or not the owner's), said twice (a second note of one key rule); found is the
share of key rules kept, precision the right ones of all kept, and tokens per 1,000 of the owner's messages."""
import argparse
import concurrent.futures
import datetime as dt
import importlib.util
import json
import os
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from machine.sources import chat_groups  # noqa: E402
from machine.learning import history_notes  # noqa: E402
from machine.main import Store  # noqa: E402

NOW = dt.datetime(2026, 12, 10, 12, tzinfo=dt.timezone.utc)
OWNER_SLACK = 'U0OWNER001'


TURNS = {'extract': history_notes.EXTRACT[:40], 'review': history_notes.REVIEW[:40],
         'removed_check': getattr(history_notes, 'REMOVED_CHECK', '\0')[:40]}
RETRIES = {}  # per case: passes run again after one that read nothing
LEGACY = False  # --legacy: WhatsApp rows kept before display_text was marked, with the owner's reactions to others' words


def ask_model(base, key, model, counts):
    def ask(prompt, thinking=None):
        body = {'model': model, 'input': prompt, 'reasoning': {'effort': thinking or 'low'}, 'max_output_tokens': 8000}
        for attempt in range(6):
            try:
                request = urllib.request.Request(base + '/responses', json.dumps(body).encode(), {'Authorization': key, 'Content-Type': 'application/json'})
                with urllib.request.urlopen(request, timeout=300) as r:
                    reply = json.load(r)
                usage = reply.get('usage') or {}
                counts['in'] += usage.get('input_tokens', 0)
                counts['out'] += usage.get('output_tokens', 0)
                counts['calls'] += 1
                text = ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
                counts.setdefault('turns', []).append({  # where the tokens go: per turn, by its prompt
                    'turn': next((k for k, p in TURNS.items() if prompt.startswith(p)), 'other'), 'chars': len(prompt),
                    'in': usage.get('input_tokens', 0), 'out': usage.get('output_tokens', 0),
                    'reasoning': (usage.get('output_tokens_details') or {}).get('reasoning_tokens', 0), 'answer_chars': len(text)})
                return text
            except (OSError, ValueError) as error:
                if attempt == 5:
                    raise ValueError(type(error).__name__) from None
                time.sleep(2 ** attempt)
    return ask


def slack_id(name):
    return 'U0' + ''.join(c for c in name.upper() if c.isalnum())[:6].ljust(6, 'X') + '99'


def load(store, case):
    """The case's messages as the connectors store them."""
    owner = case['owner_email']
    with store.connect() as db:
        for p in case.get('people', ()):
            if p.get('email'):
                db.execute("INSERT OR IGNORE INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,0,'{}')", ('email:' + p['email'], p['name']))
            db.execute('INSERT OR IGNORE INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)',
                       ('slack:' + slack_id(p['name']), p['name'], p.get('email'), NOW.isoformat()))
            # as users.info says it: a member of the owner's own company, or a guest or another company's
            inside = str(p.get('email') or '').rsplit('@', 1)[-1] == owner.rsplit('@', 1)[-1]
            db.execute('INSERT OR IGNORE INTO slack_members(user_id,outside,checked_at) VALUES(?,?,?)', (slack_id(p['name']), 0 if inside else 1, NOW.isoformat()))
    ids, channels = {}, {}
    own_slack = {x['id']: x['user_id'] for x in case['accounts'] if x.get('user_id')}
    for n, m in enumerate(case['messages']):
        mine, to, kind = bool(m.get('mine')), str(m.get('to') or ''), m['kind']
        if kind == 'gmail.message':
            sender = next((p['email'] for p in case.get('people', ()) if p['name'] == m.get('from') and p.get('email')), 'someone@sender.example')
            meta = {'from': owner if mine else sender, 'to': to if mine else owner, 'labels': ['SENT'] if mine else ['INBOX']}
        elif kind == 'slack.message':
            dm = to.startswith('DM:')
            channel = 'C' + ''.join(c for c in to.upper() if c.isalnum())[:12] if not dm else 'D' + str(n)
            if not dm:
                channels.setdefault((m['account'], channel), (to, []))[1].append(m['body'])
            meta = {'channel_id': channel, 'channel_name': 'DM ' + slack_id(to[3:].strip()) if dm else to.lstrip('#'),
                    'conversation_type': 'im' if dm else 'channel', 'user_id': own_slack.get(m['account'], OWNER_SLACK) if mine else 'U0SOMEONE9',
                    'message_ts': f'{n}.1', **({'slack_connect': True} if m.get('slack_connect') else {})}
        elif kind == 'teams.message':  # a chat with one person is a one-to-one chat, with more a group
            meta = {'chat_name': 'Team chat', 'chat_kind': 'group' if ',' in to else 'oneOnOne', 'from_me': mine, 'to': [t.strip() for t in to.split(',') if t.strip()],
                    'to_complete': True, 'quoted': False}  # every member's address known, no quoted message (connectors/teams.py)
        else:
            group = to.startswith('group:')
            meta = {'chat_name': to[6:].strip() if group else to, 'from_me': mine, **({'chat_kind': 'group'} if group else {}),
                    # a typed message as its connector marks it: WhatsApp's text, not its DisplayText; Telegram's not forwarded.
                    # --legacy: WhatsApp rows as kept before the source marked DisplayText (no display_text at all)
                    **({} if kind == 'whatsapp.message' and LEGACY else {'display_text': False} if kind == 'whatsapp.message'
                       else {'forwarded': False} if kind == 'telegram.message' else {})}
            if kind == 'whatsapp.message' and LEGACY and not mine:  # and the owner's reaction to it, as wacli's DisplayText gives it
                store.commit_page(m['account'], {}, [{'account_id': m['account'], 'source_id': m['id'] + '-reaction', 'kind': kind,
                                                      'occurred_at': (NOW - dt.timedelta(days=m['days_ago'], minutes=-5)).isoformat(), 'title': meta['chat_name'],
                                                      'body': 'Reacted 👍 to "' + m['body'] + '"', 'metadata': dict(meta, from_me=True), 'deleted': False}],
                                  history=bool(m.get('history')))
        at = (NOW - dt.timedelta(days=m['days_ago'])).isoformat()
        store.commit_page(m['account'], {}, [{'account_id': m['account'], 'source_id': m['id'], 'kind': kind, 'occurred_at': at,
                                              'title': (m.get('subject') or m['body'][:60]), 'body': m['body'], 'metadata': meta, 'deleted': False}],
                          history=bool(m.get('history')))
    with store.connect() as db:
        # a channel's members as Slack lists them (chat_groups): the owner's colleagues, and anyone from outside its name
        # or its messages name (a client's shared channel)
        domain = owner.rsplit('@', 1)[-1]
        for (account, channel), (name, bodies) in channels.items():
            said = (name + ' ' + ' '.join(bodies)).casefold()
            members = [p for p in case.get('people', ()) if str(p.get('email') or '').rsplit('@', 1)[-1] == domain
                       or any(len(w) > 3 and w in said for w in p['name'].casefold().split())]
            chat_groups.save(db, account, channel, NOW.isoformat(), members=[{'identifier': 'slack:' + slack_id(p['name'])} for p in members])
        for r in db.execute('SELECT id,source_id FROM events'):
            ids[r['id']] = r['source_id']
    return ids


def one(case, module, ask, counts):
    with tempfile.TemporaryDirectory() as temp:
        store = Store(Path(temp) / 'events.sqlite')
        store.config = {'accounts': case['accounts'], 'owner_name': case.get('owner_name', '')}
        store.accounts = case['accounts']
        ids = load(store, case)
        left = [a['id'] for a in case['accounts']]
        while left:  # the passes as the app takes them: one connection, or small ones' first passes together
            if hasattr(module, 'first_together'):
                with store.connect() as db:
                    group = module.first_together(db, left, {case['owner_email']}, case['accounts'])
            else:
                group = left[:1]
            left = [a for a in left if a not in group]
            args = (store, case['accounts'], group, {case['owner_email']}, 'December 10, 2026', ask)
            for attempt in range(2):  # a pass that read nothing (an unusable answer) runs again, as the app's next step does
                result = module.run(*args, **({'done': lambda db, found, g=group: module.mark_read(db, g, found)} if 'done' in module.run.__code__.co_varnames else {}))
                if not (isinstance(result, dict) and result.get('read') == 0 and result.get('incomplete')):
                    break
                RETRIES[case['name']] = RETRIES.get(case['name'], 0) + 1
        with store.connect() as db:
            facts = [dict(r) for r in db.execute("SELECT text,decision_id,source,scope,side FROM facts WHERE removed_at IS NULL AND source LIKE 'history:%'")]
            dropped = {}
            for r in db.execute("SELECT value FROM learning_state WHERE key LIKE 'history_notes:%'"):
                for why, n in (json.loads(r[0]).get('dropped') or {}).items():
                    dropped[why] = dropped.get(why, 0) + n
    label = {m['id']: m.get('label', 'none') for m in case['messages']}
    owner_messages = sum(1 for m in case['messages'] if m.get('mine'))
    tally = {'kept': len(facts), 'right': 0, 'oneoff': 0, 'outdated': 0, 'noise': 0, 'twice': 0}
    found, rows, scopes, twice = set(), [], {}, {}
    for f in facts:
        source = ids.get(int(str(f['decision_id']).rsplit(':', 1)[1])) if str(f['decision_id']).count(':') == 2 else None
        tag = label.get(source, 'none')
        if tag.startswith('rule:'):
            if tag[5:] in found:
                tally['twice'] += 1
                before = scopes.get(tag[5:], [])  # what kind of second note: why it was not seen as one
                kind = 'same_scope' if f['scope'] in before else 'general_and_person' if 'area' in before + [f['scope']] else 'two_people'
                twice[kind] = twice.get(kind, 0) + 1
            else:
                tally['right'] += 1
            found.add(tag[5:])
            scopes.setdefault(tag[5:], []).append(f['scope'])
        elif tag == 'oneoff':
            tally['oneoff'] += 1
        elif tag.startswith('old:'):
            tally['outdated'] += 1
        else:
            tally['noise'] += 1
        rows.append({**f, 'message': source, 'label': tag})
    return {'case': case['name'], **tally, 'key': len(case['key']), 'found': len(found), 'owner_messages': owner_messages, 'dropped': dropped, 'twice_by': twice, 'retries': RETRIES.get(case['name'], 0), 'facts': rows}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--cases', default='cases.json')
    p.add_argument('--main', help="another machine/learning/history_notes.py (main's) as the baseline")
    p.add_argument('--only', help='cases by name, comma separated (a tuning set; the rest held out)')
    p.add_argument('--out')
    p.add_argument('--legacy', action='store_true', help='WhatsApp rows as kept before display_text was marked, plus the owner reacting to every other message')
    a = p.parse_args()
    global LEGACY
    LEGACY = a.legacy
    arms = {'change': history_notes}
    if a.main:
        spec = importlib.util.spec_from_file_location('main_history_notes', a.main)
        old = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(old)
        arms['main'] = old
    cases = [c for c in json.loads((HERE / a.cases).read_text(encoding='utf-8'))['cases'] if not a.only or c['name'] in a.only.split(',')]
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    report = {}
    for arm, module in arms.items():
        counts = {'in': 0, 'out': 0, 'calls': 0}
        ask = ask_model(base, key, a.model, counts)
        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            results = list(pool.map(lambda c: one(c, module, ask, counts), cases))
        total = {k: sum(r[k] for r in results) for k in ('kept', 'right', 'oneoff', 'outdated', 'noise', 'twice', 'key', 'found', 'owner_messages')}
        total['precision'] = round(total['right'] / total['kept'], 3) if total['kept'] else None
        total['recall'] = round(total['found'] / total['key'], 3)
        total.update({'tokens_in': counts['in'], 'tokens_out': counts['out'], 'calls': counts['calls'],
                      'tokens_per_1k_messages': round((counts['in'] + counts['out']) * 1000 / max(1, total['owner_messages']))})
        report[arm] = {'total': total, 'cases': results, 'turns': counts.get('turns', [])}
        print(arm, json.dumps(total), flush=True)
        for r in results:
            print('  ', r['case'], {k: r[k] for k in ('kept', 'right', 'oneoff', 'outdated', 'noise', 'twice', 'found', 'key')}, r['dropped'], flush=True)
    if a.out:
        Path(a.out).write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding='utf-8')


if __name__ == '__main__':
    main()
