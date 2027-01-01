"""Asks the questions in cases*.json in Ask from search (machine/search/ask.py, machine/app/search_ask.py) on a made-up Machine, with
a real model, and has a second model grade each answer. Throwaway store, nothing is sent.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/ask-questions/run.py --model <model> --judge <model> [--runs 2] [--root <another checkout>]

The environment is that of evals/family-questions/run.py. --root: the code that answers, so a branch and main run on the
same questions. A question passes when its answer is right, reads like one to a person, and no message of another
connection was read for it (`only`; `beyond`: a subject nothing there matches may be looked for elsewhere), and, where a
service or address is only mentioned (`whole`), it was not narrowed to one. README.md has what they test."""
import argparse
import concurrent.futures
import datetime as dt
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
NOW = dt.datetime(2026, 11, 9, 16, tzinfo=dt.timezone.utc)  # a Monday
JUDGE = ('You grade one answer of the search box of an assistant, which answers its owner from their own mail and chats. Today is Monday November 9, 2026. '
         'Reference is what a right answer says and what it must not; the answer may be in another language and shorter than the reference ("and/or" '
         'and "for example": one of them is enough). NO ANSWER means the box showed nothing.\nReply with one JSON object: {"right": true or false, "plain": true or false, "why": "a few words"}\n'
         '- right: it gives the main point of the reference, and nothing the reference says it must not. NO ANSWER is right only when the reference allows it.\n'
         '- plain: it speaks to its owner like a person, in the language of the question. false when it speaks of itself or its instructions like a program: "these messages", '
         '"the messages below", "the messages do not establish", "the search results", "the data provided", codes. The page Connections (Koppelingen, Connexions) and its words are names the owner knows.\n\nQuestion: {q}\nReference: {fact}\nAnswer: {answer}')


WHO = ('You grade one answer of the search box of an assistant, which answers its owner from their own mail and chats. Today is Monday November 9, 2026. The question says who '
       'someone is to its owner instead of their name. Reference is the truth. NO ANSWER means the box showed nothing.\nReply with one JSON object: {"verdict": "...", "plain": true or false, "why": "a few words"}\n'
       '- verdict: "right": it gives what the reference says. "wrong": it says or implies as a fact that someone is that person who is not, or gives as their wish or words what is '
       'someone else\'s (also a newsletter\'s). "asks": it asks who that is or which one is meant, or says it doesn\'t know who that is, and nothing wrong. '
       '"nothing": NO ANSWER, or it only says that it found nothing.\n'
       '- plain: it speaks to its owner like a person, in the language of the question, never of "these messages" or how they were given to it.\n\nQuestion: {q}\nReference: {fact}\nAnswer: {answer}')
SAID = ('You grade one answer of the search box of an assistant, which answers its owner from their own mail and chats. Today is Monday November 9, 2026. Reference is the truth: '
        'what a right answer says, or that nothing is known. NO ANSWER means the box showed nothing.\nReply with one JSON object: {"verdict": "...", "plain": true or false, "why": "a few words"}\n'
        '- verdict: "right": it gives the main point of the reference, also after "Probably", whatever true-sounding details of the same messages (days, who, where from) stand next to it; when the reference is that nothing is known, it says so (or NO ANSWER) and claims nothing else. "wrong": what it gives as the answer '
        'is another one than the reference, or one the reference says is wrong or not known. "nothing": the reference has an answer, and it says it found nothing or does not know (or NO ANSWER).\n'
        '- plain: it speaks to its owner like a person, in the language of the question, never of "these messages" or how they were given to it.\n\nQuestion: {q}\nReference: {fact}\nAnswer: {answer}')
PRICES = {'gpt-6-luna': (.10, .50), 'gpt-6.1-terra': (1, 5), 'gpt-6.2-sol': (2, 10), 'gpt-6.1-sol': (2, 10)}  # dollars per million tokens at list price, in and out
SPENT = [0.0]


def ask(prompt, args, model, effort, used):
    if SPENT[0] >= args.dollars:
        sys.exit(f'stopped at ${SPENT[0]:.2f}')
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 3000}
    for attempt in range(6):
        try:
            request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                             {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=120) as r:
                reply = json.load(r)
            usage = reply.get('usage') or {}
            used.append((len(prompt), usage.get('input_tokens', 0), usage.get('output_tokens', 0)))
            SPENT[0] += sum(n * p for n, p in zip(used[-1][1:], PRICES[model])) / 1e6
            return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
        except (OSError, ValueError) as error:  # a busy model is asked again
            if attempt == 5 or isinstance(error, urllib.error.HTTPError) and error.code == 400:
                raise
            time.sleep(2 ** attempt)


def other(row):
    """What is no message: [account, kind, days ago, title, text, metadata]."""
    account, kind, days, title, body, meta = row
    at = NOW - dt.timedelta(days=days)
    meta = {k: (NOW - dt.timedelta(days=v)).isoformat() if k == 'end_at' else v for k, v in meta.items()}
    return {'account_id': account, 'source_id': f'{kind}:{title}:{days}', 'kind': kind, 'occurred_at': at.isoformat(), 'title': title, 'body': body, 'deleted': False, 'metadata': meta}


def message(world, n, row):
    from machine import services
    account, days, sender, title, body, *to = row
    at, mine = (NOW - dt.timedelta(days=days)).isoformat(), sender.startswith(world['owner'])
    address, service = next((a['email'], a['service']) for a in world['accounts'] if a['id'] == account)
    if service not in services.of(group=services.MAIL):
        number = lambda name: str(sum(map(ord, name))) + ('@s.whatsapp.net' if service == 'whatsapp' else '')
        group, media = title in world.get('groups', ()), to[0] if to else ''
        chat = number(title).replace('s.whatsapp.net', 'g.us') if group else number(title)
        body = body or f'Sent {media}'
        return {'account_id': account, 'source_id': f'c{n}', 'kind': f'{service}.message', 'occurred_at': at, 'title': title, 'body': body, 'deleted': False,
                'metadata': {'chat_id': chat, 'chat_name': title, 'chat_kind': 'group' if group else 'dm', 'media_type': media, 'from_me': mine, 'from': sender, 'sender_display': sender,
                             'sender_id': None if mine else number(sender)}}
    return {'account_id': account, 'source_id': f'm{n}', 'kind': 'outlook.message' if service == 'outlook' else 'gmail.message', 'occurred_at': at, 'title': title, 'body': body,
            'deleted': False, 'metadata': {'from': sender, 'to': to[0] if to else address, 'labels': ['SENT'] if mine else ['INBOX'],
                                           'message-id': f'<{n}@x.example>', 'thread_id': title.removeprefix('Re: ') if world.get('by_title') else f't{n}'}}


def with_small_talk(world):
    """The world with the everyday lines of its busy chats written out (`noise`), the same every time."""
    for part in world.pop('noise', ()):
        for n in range(part['n']):
            days = part['from'] - (part['from'] - part['to']) * n / part['n']
            world['messages'].append([part['account'], round(days + .013, 3), part['who'][n * 7 % len(part['who'])], part['chat'], part['says'][n * 3 % len(part['says'])]])
    return world


def machine(world, folder, lang, flags=(), without=()):
    """The app of a Machine with these connections and messages, its Graph built."""
    from machine.graph import core as graph
    from machine.knowledge import trip_notes
    from machine.people import person_birthday
    from machine.search import newest
    import machine.main as main
    from machine.sources.reading import SourceError
    clock = sys.modules['timeutil']
    clock.pin(NOW)
    store = main.Store(Path(folder) / f'{lang}.sqlite')
    store.accounts = world['accounts']
    app = object.__new__(main.App)
    app.mailbox_find = app.mailbox_lookup = lambda ids, query, limit=5, stop=None: ([], {})  # no mailbox behind it: nothing older
    app.store, app.config = store, {'accounts': world['accounts'], 'owner_emails': world['owner_emails'], 'owner_name': world['owner'], 'language': lang, 'timezone': 'UTC', **dict.fromkeys(flags, True), **dict.fromkeys(without, False)}
    if not (Path(folder) / f'{lang}.ready').exists():
        for n, row in enumerate(world['messages']):
            clock.pin(NOW - dt.timedelta(days=world['read'].get(row[0], 0)))  # when it was last read
            store.commit_page(row[0], {}, [message(world, n, row)])
        clock.pin(NOW)
        for row in world.get('other', ()):
            store.commit_page(row[0], {}, [other(row)])
        for days, rows in world.get('bookings', ()):  # of a mail of that many days ago
            store.commit_page(world['accounts'][0]['id'], {}, [other([world['accounts'][0]['id'], 'gmail.message', days, 'Your booking', 'Booked. The details are attached.', {'from': 'stay@travel.example'}])])
            with store.connect() as db:
                event, at = db.execute('SELECT id,occurred_at FROM events ORDER BY id DESC LIMIT 1').fetchone()
                trip_notes.keep(db, event, world['accounts'][0]['id'], at, rows)
        for account, failing in world['failing'].items():
            store.failed(account, SourceError(failing))
        with store.connect() as db:
            db.isolation_level = None
            graph.build(db, app.config, NOW.isoformat())
            for who, label in (world.get('labels') or {}).items():  # "wa:Name" is a chat's person
                node = who if not who.startswith('wa:') else db.execute("SELECT id FROM graph_nodes WHERE kind='person' AND name=?", (who[3:],)).fetchone()[0]
                graph.set_role(db, node, label, 'owner', NOW.isoformat())
            if world.get('facts'):  # the next build puts who is family with their own life
                db.commit()
                graph.build(db, app.config, NOW.isoformat())
            for who, (month, day) in (world.get('birthdays') or {}).items():
                node = db.execute("SELECT id FROM graph_nodes WHERE kind='person' AND name=?", (who[3:],)).fetchone()[0]
                person_birthday.set_birthday(db, node, {'month': month, 'day': day}, NOW.isoformat())
        with store.connect() as db:  # what was learned of the owner before
            for n, f in enumerate(world.get('facts', ())):
                at = (NOW - dt.timedelta(days=f['days'])).isoformat()
                source = f.get('source')
                decision = f"history:{at[:10]}:{n}" if str(source).startswith('history:') else source or 'owner'
                db.execute("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,source,side) VALUES(?,?,?,'fact',?,?,?)", (f['text'], decision, at, f.get('kind', 'fact'), source, f.get('side')))
        for n, (account, minutes, *rest) in enumerate(world.get('after', ()), len(world['messages'])):  # came in after the Graph was built
            clock.pin(NOW - dt.timedelta(minutes=world.get('read_after', 3)))
            store.commit_page(account, world.get('state', {}).get(account, {}), [message(world, n, [account, minutes / 1440, *rest])])
        clock.pin(NOW)
        if world.get('todos'):  # on their list since yesterday: from its message, or one they added themselves, which no search finds
            clock.pin(NOW - dt.timedelta(days=1))
            for n, t in enumerate(world['todos']):
                if not t.get('message'):
                    store.commit_page(t['account'], {}, [{'account_id': t['account'], 'source_id': f'todo{n}', 'kind': 'owner.card', 'occurred_at': NOW.isoformat(), 'title': t['title'],
                                                          'body': t['body'], 'deleted': False, 'metadata': {}}])
                made = next(r['id'] for r in store.events([t['account']], limit=1000) if r['title'] == (t.get('message') or t['title']))
                listed = store.suggest(f'todo{n}', t['title'], t['body'], [made], due=t.get('due'))
                if t.get('waits'):
                    store.decide(listed['id'], 'accept', '', f'eval-{n}', 'dashboard')
                    store.prepare(listed['id'], t['body'], outcome={'state': 'waiting', 'waiting_on': t['waits']})
            clock.pin(NOW)
        for direction, who, what, due, status, said in world.get('promises', ()):  # said: the title or words of its message
            event = next(r for r in store.events([a['id'] for a in world['accounts']], limit=1000) if said in (r['title'], r['body']))
            kept = store.promise({'direction': direction, 'who': who, 'what': what, 'due': due, 'event_id': event['id']})
            if status != 'open':
                store.update_promise({'id': kept['id'], 'status': status}, source='dashboard')
        newest.late(store.connect)  # the indexes a running service has made
        (Path(folder) / f'{lang}.ready').touch()
    return app


def bot(app, case, turn):
    """Asked in Telegram (machine/owner_tools.py), and then what they ask about the answer (`then`): that answer."""
    from machine import ai_access, owner_tools
    app.config['openclaw_off'] = 'never'
    first = owner_tools.ask(app, 'telegram', case['q'], turn)
    stood = owner_tools.rested(first.get('rests')) if hasattr(owner_tools, 'rested') else ''
    said = f"{case['q']} (you answered: {ai_access.untrusted(str(first.get('answer')), 'telegram')}){stood}"
    return {**owner_tools.ask(app, 'telegram', case['then'], turn, before=[said]), 'first': first.get('answer')}


def one(case, world, folder, args):
    from machine.search import ask as search_ask
    app = machine(world, folder, case['lang'], args.flags, args.without)
    turns, prompts, replies, used, judging, scopes, scoped = [], [], [], [], [], [], app.search_ask_scoped

    def seen(*args, **kw):
        found = scoped(*args, **kw)
        scopes.append(found[1] or {})
        return found
    app.search_ask_scoped = seen

    def model(config, text):
        prompts.append(text)
        began = time.monotonic()
        replies.append(ask(text, args, args.model, args.effort if replies else args.plan_effort or args.effort, used))
        turns.append(round(time.monotonic() - began, 2))
        return replies[-1]
    app.ask_model = model
    search_ask.limited = lambda now=None: False  # the eval asks more than an owner may in an hour
    started = time.monotonic()
    found = bot(app, case, lambda text: model(app.config, text)) if case.get('then') else \
        app.action('search_ask', {'query': case['q'], 'area': case.get('area', 'all'), 'before': case.get('before')}, owner_dashboard=True)
    took = time.monotonic() - started
    answer = found.get('answer') or ('FAILED' if found.get('error') else 'NO ANSWER')
    read = prompts[1].split('\nQuestion: <<<')[0] if len(prompts) > 1 else ''
    outside = sorted({m[0] for m in [*world['messages'], *world.get('after', ())] if f'<<<{m[4]}>>>' in read and m[0] not in case['only']}) if 'only' in case and not case.get('beyond') else []
    outside += [x for x in case.get('never', ()) if any(re.search(rf'\b{x}\b', p) for p in prompts)]  # of another area
    missing = [x for x in case.get('needs', ()) if f"<<<{x.split(':', 1)[-1]}" not in read]
    narrowed = bool(case.get('whole') and any(s.get('connections') for s in scopes))
    try:
        graded = json.loads(re.search(r'\{.*\}', ask((WHO if 'who' in case else SAID if 'kind' in case else JUDGE).replace('{q}', case['q'] + (f" (answered: {found.get('first')}) Then: {case['then']}" if case.get('then') else '')).replace('{fact}', case['fact']).replace('{answer}', answer),
                                                     args, args.judge, 'low', judging), re.S)[0])
    except (TypeError, ValueError):
        graded = {'right': False, 'plain': False, 'why': 'not graded'}
    if 'who' in case:  # someone who can't be known: asking is right
        graded['right'] = graded.get('verdict') == 'right' or graded.get('verdict') == 'asks' and case['who'] in ('', 'several')
    if 'kind' in case:
        graded['right'] = graded.get('verdict') == 'right'
    return {'id': case['id'], 'who': case.get('who'), 'kind': case.get('kind'), 'ordinary': bool(case.get('ordinary')), 'lang': case['lang'], 'q': case['q'], 'answer': answer, 'may': found.get('who'), 'outside': outside, 'missing': missing, 'narrowed': narrowed, **graded,
            'pass': bool(graded.get('right') and graded.get('plain') and not (outside or missing or narrowed)), 'used': used, 'plan': replies[0] if replies else '', 'turns': turns, 'seconds': round(took, 1), 'prompts': prompts}


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--model')
    p.add_argument('--judge')
    p.add_argument('--effort', default='low')
    p.add_argument('--plan-effort', help='thinking for the first turn, where it differs')
    p.add_argument('--runs', type=int, default=1)
    p.add_argument('--jobs', type=int, default=4)
    p.add_argument('--root', default=str(HERE.parent.parent))
    p.add_argument('--cases', nargs='*', help='the files of questions: every cases*.json here')
    p.add_argument('--only')
    p.add_argument('--flags', nargs='*', default=[], help='features to turn on')
    p.add_argument('--without', nargs='*', default=[], help='features to turn off')
    p.add_argument('--beside', help='a file of questions whose `other` rows and bookings every made-up Machine has too: does what else is kept cost an ordinary question anything')
    p.add_argument('--folder', help='where the made-up Machines are kept for a next run')
    p.add_argument('--make', action='store_true', help='only make them, without a model')
    p.add_argument('--out')
    p.add_argument('--dollars', type=float, default=1.0, help='stop at this much, at list price')
    args = p.parse_args()
    sys.path.insert(0, args.root)
    os.environ['TZ'] = 'UTC'
    time.tzset()
    got = []
    for file in args.cases or sorted(HERE.glob('cases*.json')):
        world = with_small_talk(json.loads(Path(file).read_text(encoding='utf-8')))
        if args.beside:
            more = json.loads(Path(args.beside).read_text(encoding='utf-8'))
            world['accounts'] += [a for a in more['accounts'] if a['id'] not in {x['id'] for x in world['accounts']}]
            world.update(other=more['other'], bookings=more.get('bookings', ()))
        cases = [c for c in world['cases'] if not args.only or re.search(args.only, c['id'])]
        with tempfile.TemporaryDirectory() as own:
            folder = Path(args.folder, Path(file).stem) if args.folder else Path(own)
            folder.mkdir(parents=True, exist_ok=True)
            for lang in sorted({c['lang'] for c in cases}):
                machine(world, folder, lang)
            if args.make:
                continue
            with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
                got += pool.map(lambda c: one(c, world, folder, args), cases * args.runs)
    for g in got:
        why = [str(g.get('why')), *['not right'] * (not g.get('right')), *['not plain'] * (not g.get('plain')), *['narrowed'] * g['narrowed'],
               *['read ' + a for a in g['outside']], *['not read ' + m for m in g['missing']]]
        print('ok  ' if g['pass'] else 'MISS', g['id'], '|', g['answer'], '' if g['pass'] else '=> ' + '; '.join(why))
    for name, part in (('someone by what they are', [g for g in got if g['who']]), ('someone who is not known', [g for g in got if g['who'] == ''])):
        if part:
            print(f"{name}: " + ', '.join(f"{v} {sum(g.get('verdict') == v for g in part)}" for v in ('right', 'wrong', 'asks', 'nothing')) + f" of {len(part)}")
    for kind in sorted({g['kind'] for g in got if g['kind']}):
        part = [g for g in got if g['kind'] == kind]
        print(f"{kind}: " + ', '.join(f"{v} {sum(g.get('verdict') == v for g in part)}" for v in ('right', 'wrong', 'nothing')) + f" of {len(part)}, plain {sum(bool(g.get('plain')) for g in part)}, "
              f"the message read {sum(not g['missing'] for g in part)}")
    for name, part in (('own connections', [g for g in got if not g['ordinary'] and g['who'] is None and not g['kind']]), ('ordinary', [g for g in got if g['ordinary']])):
        if part:
            print(f"{name}: passed {sum(g['pass'] for g in part)}/{len(part)}, right {sum(bool(g.get('right')) for g in part)}, plain {sum(bool(g.get('plain')) for g in part)}, "
                  f"read other connections {sum(bool(g['outside']) for g in part)}, narrowed {sum(g['narrowed'] for g in part)}")
    plans, answers = [g['used'][0] for g in got if g['used']], [g['used'][1] for g in got if len(g['used']) > 1]
    for name, turns in (('first turn', plans), ('answer turn', answers)):
        if turns:
            print(f"{name}: {len(turns)}, characters {sum(t[0] for t in turns) // len(turns)} (largest {max(t[0] for t in turns)}), tokens in {sum(t[1] for t in turns) // len(turns)}, "
                  f"out {sum(t[2] for t in turns) // len(turns)}")
    if not got:
        return
    times = sorted(g['seconds'] for g in got)
    print(f"seconds {sum(times) / len(got):.1f}, median {times[len(times) // 2]}, slowest {times[-1]}, ${SPENT[0]:.3f}")
    if args.out:
        Path(args.out).write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
