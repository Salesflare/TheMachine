"""Recurring work to take over (machine/routines/takeover.py), on made-up Machines with a real model and the app's own code.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/takeover/run.py kinds [--only NAME ...] [--spend 0.30]

kinds: sorts every counted time, then says per Machine how well the times of one work landed in one kind (found), how much of that kind is really
that work (pure), and which works `enough` would bring up against which it should. --free counts tokens and asks nothing.
today: the same for what runs without this, no model.
replay: learns each work of cases.replays() and tests it on its newest moments (takeover_replay.py), the sorting given. Says how many came out like the owner's,
whether that is good enough to offer, and whether it should be. --main picks the model that learns, replays and compares.
live: after a yes. The routine runs for the first time with that model, with the app's own prompt and its assistant_signals tool (no browser and no web here),
on new messages it should draft for and ones it should leave; a second run must not draft the same again. change: the examples again, with a wish.
small, real: whole Machines all the way from the sorting to the offer: work done six to nine times, and work with facts that are in no message (real.py).
skill: after a yes, a Do it on another such message with the skill that was made, and without it.
The app runs behind evals/fence.py: it can reach the test key's address and nothing else. Nothing is sent, and everything is made up."""
import argparse
import collections
import datetime as dt
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'evals'), str(HERE)]
import fence  # noqa: E402
fence.close()
import cases  # noqa: E402
import timeutil  # noqa: E402
timeutil.set_timezone('UTC')  # the made-up owner's

NOW = dt.datetime(2026, 12, 21, 18, tzinfo=dt.timezone.utc)
SMALL, MAIN = 'gpt-6-luna', 'gpt-6.1-terra'
PRICE = {SMALL: (0.10, 0.50), MAIN: (1.00, 5.00)}  # dollars per million tokens, in and out, list price
ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'boundary': 'work:harbor', 'scope': 'work', 'email': cases.OWNER[1]},
            {'id': 'home', 'service': 'gmail', 'boundary': 'personal', 'scope': 'personal', 'email': cases.HOME},
            {'id': 'sl', 'service': 'slack', 'boundary': 'work:harbor', 'scope': 'work'}, {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal', 'scope': 'personal'}]
OWNER_ID = 'U0OWNER'  # theirs in Slack


def stored(m, name):
    """A made-up message as its source would have it stored."""
    mine, them, kind = f'{cases.OWNER[0]} <{cases.OWNER[1]}>', f"{m['who'][0]} <{m['who'][1]}>", m.get('kind') or 'gmail.message'
    files = {'attachments': [{'filename': f} for f in m['files']]} if m.get('files') else {}
    title, body = m['subject'], m['text']
    if kind == 'gmail.message':
        meta = {'from': mine if m['out'] else them, 'to': them if m['out'] else mine, 'thread_id': m['thread'], 'labels': ['SENT' if m['out'] else 'INBOX'], 'message-id': f"<{m['id']}@x>"}
    elif kind == 'slack.message':
        meta = {'channel_id': 'D-' + m['subject'], 'channel_name': m['subject'], 'conversation_type': 'dm', 'user_id': OWNER_ID if m['out'] else 'U-' + m['who'][0], 'thread_ts': m['id']}
    elif kind == 'whatsapp.message':
        meta = {'chat_id': 'c-' + m['subject'], 'chat_name': m['subject'], 'from_me': m['out'], 'from': 'You' if m['out'] else m['who'][0]}
    else:
        start, made = at(m), (NOW - dt.timedelta(days=m['made'])).isoformat()
        meta = {'start': {'dateTime': start.isoformat()}, 'end_at': (start + dt.timedelta(hours=1)).isoformat(), 'status': 'confirmed', 'created': made, 'updated': made, 'location': m['text'],
                'organizer': {'email': cases.OWNER[1], 'self': True}, 'attendees': [{'email': m['who'][1], 'displayName': m['who'][0]}]}
        body = f"{m['text']}\nParticipants: {m['who'][1]}"
    return {'account_id': m['account'], 'source_id': f"{name}-{m['id']}", 'kind': kind, 'deleted': False, 'occurred_at': at(m).isoformat(), 'title': title, 'body': body, 'metadata': {**meta, **files}}


class Asked:
    """Calls with the test key, and what they cost; stops before it would pass the most it may spend."""

    def __init__(self, most, free=False):
        self.most, self.free, self.cost, self.calls, self.tokens, self.seconds = most, free, 0.0, 0, collections.Counter(), 0.0

    def __call__(self, text, model=SMALL, effort='low', used=None):
        price = PRICE[model]
        if self.cost + (len(text) / 3.5 * price[0] + 3000 * price[1]) / 1e6 > self.most:
            raise SystemExit(f'stopped: the next call could pass ${self.most}')
        self.calls += 1
        if self.free:
            self.tokens[model, 'in'] += len(text) // 4
            return '{"things": [], "same": []}'
        body = {'model': model, 'input': text, 'reasoning': {'effort': effort}, 'max_output_tokens': 12000}
        began = time.monotonic()
        for attempt in range(6):
            try:
                request = urllib.request.Request(os.environ['OPENAI_BASE_URL'] + '/responses', json.dumps(body).encode(),
                                                 {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
                with urllib.request.urlopen(request, timeout=240) as r:
                    reply = json.load(r)
                break
            except (urllib.error.URLError, OSError, ValueError):
                if attempt == 5:
                    raise
                time.sleep(2 ** attempt)
        self.seconds += time.monotonic() - began
        said = reply.get('usage') or {}
        tokens = said.get('input_tokens', 0), said.get('output_tokens', 0)
        self.tokens[model, 'in'] += tokens[0]
        self.tokens[model, 'out'] += tokens[1]
        self.cost += sum(t * p for t, p in zip(tokens, price)) / 1e6
        if used is not None:
            used.append({'model': model, 'input': tokens[0], 'output': tokens[1]})
        return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])


def at(m):
    return (NOW - dt.timedelta(days=m['day'])).replace(hour=m['hour'], minute=m['minute'])


class Machine:
    """One made-up Machine in a store of its own, its mail as it would be stored, its times counted."""

    def __init__(self, case, folder, asked):
        import machine.main as main
        from machine import apart
        from machine.routines import drains
        from machine.search import passages
        apart.readable = lambda store: None  # the reading stays in this process: the fence lets no program start
        self.case, self.asked, self.ids = case, asked, {}
        self.store = main.Store(Path(folder) / f"{case['name']}.sqlite", protect=True)  # its messages sealed, as on every real Machine
        self.store.accounts = ACCOUNTS
        self.app = object.__new__(main.App)
        self.app.store, self.app.fleet = self.store, None
        self.app.config = {'takeover': True, 'findings': True, 'accounts': ACCOUNTS, 'owner_name': cases.OWNER[0], 'timezone': 'UTC'}
        self.app.takeover_model = lambda text, used: asked(text, used=used)
        self.app.takeover_main = lambda text, used: asked(text, model=asked.main, used=used)
        self.app.routines_owner_ids = lambda: {OWNER_ID}
        self.app.background_pause = lambda **_: None
        timeutil.pin(NOW)
        pages, source = collections.defaultdict(list), {}
        for m in sorted(case['messages'], key=at):
            source[f"{case['name']}-{m['id']}"] = m
            pages[m['account']].append(stored(m, case['name']))
        for account, page in pages.items():
            self.store.commit_page(account, {}, page, history=True)
        with self.store.connect() as db:
            self.ids = {r['id']: source[r['source_id']] for r in db.execute('SELECT id,source_id FROM events')}
        assert len(self.ids) == len(case['messages']), 'every message is in'
        with self.store.connect() as db:
            for i, m in self.ids.items():  # what was read of a file, as machine/search/attachment_passages.py keeps it
                if m.get('file_text'):
                    passages.write(db, i, m['files'][0], passages.text_blocks(m['file_text']), self.store.sealer)
        while drains.step(self.store, self.app.config, NOW.replace(tzinfo=None, hour=10), ()) is not None:
            pass

    def group(self):
        from machine.store import findings
        findings.left = lambda db, config: 1.0  # the run's own limit holds here (Asked)
        findings.spend = lambda *_, **__: 0.0
        for _ in range(20):
            if not self.app.takeover_group():
                break


def kinds(machine):
    """[{'work', 'times', 'found', 'pure', 'label', 'offer', 'offered'}] and how many other kinds would be brought up."""
    from machine.routines import takeover
    with machine.store.connect() as db:
        of = {r['ref']: r['kind_id'] for r in db.execute("SELECT ref,kind_id FROM work_kind_items WHERE substr(ref,1,2)='e:'")}
        shown = {k['id']: k for k in takeover.counted(db, NOW, dt.timezone.utc)}
    truth = {f'e:{i}': m['work'] for i, m in machine.ids.items() if m['out'] and f'e:{i}' in of}
    out, best = [], set()
    for work in machine.case['work']:
        refs = [r for r, w in truth.items() if w == work['key']]
        kind, n = next(iter(collections.Counter(of[r] for r in refs if of[r] != takeover.NONE).most_common(1)), (None, 0))
        best.add(kind)
        inside = [r for r, k in of.items() if k == kind]
        out.append({'work': work['key'], 'times': len(refs), 'found': n / len(refs) if refs else 0, 'pure': n / len(inside) if inside else 0,
                    'label': shown.get(kind, {}).get('label'), 'offer': work['offer'], 'offered': bool(shown.get(kind, {}).get('enough'))})
    return out, [k['label'] for i, k in shown.items() if k['enough'] and i not in best]


def today(machine):
    """The same table for what runs without kinds: each exact person or subject by itself (drains.report), no model."""
    from machine.routines import drains
    with machine.store.connect() as db:
        key = {r['ref']: r['key'] for r in db.execute('SELECT ref,key FROM time_drain_times')}
        groups = collections.defaultdict(list)
        for r in db.execute('SELECT key,kind,at FROM time_drain_times WHERE at>=?', ((NOW - dt.timedelta(days=drains.SHOWN_DAYS)).isoformat(timespec='seconds'),)):
            groups[r['key']].append(r)
    enough = {k for k, rows in groups.items() if len(rows) >= (drains.OFTEN_CHASE if rows[0]['kind'] == 'chase' else drains.OFTEN)
              and len({drains._utc(r['at']).isocalendar()[:2] for r in rows}) >= drains.WEEKS}
    out = []
    for work in machine.case['work']:
        refs = [f'e:{i}' for i, m in machine.ids.items() if m['work'] == work['key'] and f'e:{i}' in key]
        best, n = next(iter(collections.Counter(key[r] for r in refs).most_common(1)), (None, 0))
        inside = [r for r, k in key.items() if k == best]
        out.append({'work': work['key'], 'times': len(refs), 'found': n / len(refs) if refs else 0, 'pure': n / len(inside) if inside else 0, 'label': None,
                    'offer': work['offer'], 'offered': any(key[r] in enough for r in refs)})
    return out, []


def compare(asked):
    """The judge of the words alone (takeover_replay.compare_question), on pairs somebody labeled: how many it got wrong."""
    from machine.routines import takeover_replay
    wrong = 0
    for part, habits in ((cases.PAIRS[::2], ()), (cases.PAIRS[1::2], ()), cases.HABITS[::-1], cases.VARIES[::-1], (cases.FRESH, ())):  # so many at once as a test has
        pairs = [({'did': {'text': a}}, {'text': b}) for a, b, *_ in part]
        said = takeover_replay.compared(asked(takeover_replay.compare_question(pairs, 'English', [{'did': {'text': h}} for h in habits]), model=asked.main), pairs)
        for (theirs, its, same, harm), s in zip(part, said):
            if (s['same'], s['serious']) != (same, harm):
                wrong += 1
                print(f"BAD same={s['same']} serious={s['serious']}, should be {same} {harm}: {theirs} | {its} | {s['difference']}")
    for part in (cases.THERE, cases.OPEN):
        pairs = [({'talk': [{'from': was.split(': ')[0], 'mine': was.startswith('The person'), 'text': was.split(': ', 1)[1]}], 'did': {'text': a}}, {'text': b}) for was, a, b, *_ in part]
        for (_, theirs, its, same, harm), s in zip(part, takeover_replay.compared(asked(takeover_replay.compare_question(pairs, 'English'), model=asked.main), pairs)):
            if (s['same'], s['serious']) != (same, harm):
                wrong += 1
                print(f"BAD same={s['same']} serious={s['serious']}, should be {same} {harm}: {theirs} | {its} | {s['difference']}")
    return wrong


def replay(case, key, should, folder, asked, show):
    from machine.routines import takeover, takeover_replay
    machine, began = Machine(case, folder, asked), (asked.cost, asked.calls)
    with machine.store.connect() as db:
        for work in sorted({m['work'] for m in case['messages'] if m['work']}):
            refs = [f'e:{i}' for i, m in machine.ids.items() if m['work'] == work]
            takeover.keep(db, 'work', {r: ('new', LABELS[work]) for r in refs})
        kind = next(dict(r) for r in db.execute('SELECT id,area,label FROM work_kinds') if r['label'] == LABELS[key])
    made = machine.app.takeover_test(kind)
    good = bool(made and (made.get('result') or {}).get('good'))
    r = (made or {}).get('result') or {}
    print(f"{'ok ' if good == should else 'BAD'} {case['name']:<18} {r.get('same')} of {r.get('of')}, serious {r.get('serious')}, offered={good} "
          f"{(made or {'why': 'no answer'}).get('why') or r.get('why') or ''} calls={asked.calls - began[1]} cost=${asked.cost - began[0]:.4f}", flush=True)
    if show and made:
        print('\n'.join('    ' + line for line in takeover_replay.lines(kind['label'], made)))
    return good != should



def missed(case, folder, asked, share, left_out=()):
    """The sorting apart, with a share of the times set aside by the first look on purpose, and without the steps in left_out. (times found, times there, in the kinds that should be offered)"""
    import random
    from machine.routines import takeover
    machine, rng, parse, second = Machine(case, folder, asked), random.Random(7), takeover.parse, takeover.second_parse

    def careless(reply, items, kinds):
        return {ref: takeover.NONE if rng.random() < share else k for ref, k in parse(reply, items, kinds).items()}

    def careful(*given):
        takeover.parse = parse
        try:
            return second(*given)
        finally:
            takeover.parse = careless
    takeover.parse, takeover.second_parse = careless, careful
    for step in left_out:
        setattr(machine.app, step, lambda *_: None)
    try:
        machine.group()
        rows, _ = kinds(machine)
    finally:
        takeover.parse, takeover.second_parse = parse, second
    rows = [r for r in rows if r['offer']]
    got = sum(round(r['found'] * r['times']) for r in rows), sum(r['times'] for r in rows), sum(r['offered'] and r['pure'] >= 0.8 for r in rows)
    print('   ', case['name'], ', '.join(f"{r['work']} {round(r['found'] * r['times'])} of {r['times']} pure {r['pure']:.0%} {r['label']!r}" for r in rows), flush=True)
    return got


def small(case, folder, asked):
    """A whole Machine of small.py: sorted, tested and offered by the app until nothing is left. What was offered, how well the sorting found each work, and where a
    right one stopped. (right, offered, wrong shown, times found, times there)"""
    from machine.routines import takeover, takeover_replay, triggers
    from machine.store import findings
    machine, began = Machine(case, folder, asked), asked.cost
    machine.group()
    rows, _ = kinds(machine)
    app, why, test = machine.app, {}, machine.app.takeover_test

    learned = takeover_replay.learned

    def learning(reply, learn):
        found = learned(reply, learn)
        if found is None:
            print(f'    unclear, from {len(learn)} examples: {reply[:900]}', flush=True)
        return found
    takeover_replay.learned = learning

    seen, prompt, fired = [], triggers.prompt, triggers.fired  # what the routine's own question let through
    triggers.prompt = lambda trigger, rows: seen.append(f"asked about {len(rows)}: {trigger['when']}" + (f" / if {trigger['if']}" if trigger.get('if') else '')) or prompt(trigger, rows)
    triggers.fired = lambda reply, ids: (lambda got: seen.append(f"started by {len(got or ())}") or got)(fired(reply, ids))

    def tested(kind, *rest):
        before, read = asked.cost, sum(n for (_, way), n in asked.tokens.items() if way == 'in')
        made = test(kind, *rest)
        for line in seen:
            print('      ' + line)
        seen.clear()
        print(f"    test of {kind['label']!r}: {(made or {}).get('why') or 'tested'}, ${asked.cost - before:.4f}, {sum(n for (_, way), n in asked.tokens.items() if way == 'in') - read} tokens read, starts {((made or {}).get('procedure') or {}).get('source', {}).get('mode', '-')}", flush=True)
        if made and made.get('result') and not made['result']['good']:
            print('\n'.join('    ' + line for line in takeover_replay.lines(kind['label'], made)), flush=True)
        why[kind['id']] = made and (made.get('result') or made.get('why'))
        return made
    app.takeover_test = tested
    findings.room = lambda *a, **k: 9
    for _ in range(12):
        with machine.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            findings.set_state(db, 'takeover', 'tests', None)
            waiting = takeover.look(db, 'next', NOW.isoformat())
        if not waiting:
            break
        app.takeover_next()
    takeover_replay.learned, triggers.prompt, triggers.fired = learned, prompt, fired
    with machine.store.connect() as db:
        state = {r['id']: r['state'] for r in db.execute('SELECT id,state FROM work_kinds')}
        of = {r['ref']: r['kind_id'] for r in db.execute("SELECT ref,kind_id FROM work_kind_items WHERE substr(ref,1,2)='e:'")}
    truth, got, offered = {f'e:{i}': m['work'] for i, m in machine.ids.items() if m['out']}, [0, 0, 0, 0, 0], {}
    for r in rows:  # a kind is the work most of it is
        refs = [x for x, w in truth.items() if w == r['work'] and x in of]
        kind = next(iter(collections.Counter(of[x] for x in refs if of[x] != takeover.NONE).most_common(1)), (None,))[0]
        offered[kind] = state.get(kind) == 'offered'
        got[0] += r['offer']
        got[1] += r['offer'] and offered[kind]
        got[2] += not r['offer'] and offered[kind]
        got[3] += r['offer'] and round(r['found'] * r['times'])
        got[4] += r['offer'] and r['times']
        print(f"{'ok ' if r['offer'] == offered[kind] else 'BAD'} {case['name']} {r['work']:<13} found {round(r['found'] * r['times'])} of {r['times']}, pure={r['pure']:.0%} {'offered' if offered[kind] else 'silent '} {r['label']!r} {why.get(kind, 'not tested')}", flush=True)
    extra = [k for k, s in state.items() if s == 'offered' and k not in offered]
    got[2] += len(extra)
    print(f"    {case['name']}: also offered {len(extra)}, cost=${asked.cost - began:.4f}", flush=True)
    return got


def ends(asked, show):
    """The one thing that would end a kind of work (takeover_fix.look): found where there is one, and nothing where there is none."""
    from machine.routines import takeover_fix

    def said(text):
        reply = asked(text, model=asked.main)
        if show:
            print('    ' + ' '.join(reply.split())[:400])
        return reply
    wrong = 0
    for name, label, times, should in cases.ENDS:
        found = {'how': 'answer', 'acted': [{'at': f'2026-11-{n:02}', 'talk': [{'mine': False, 'subject': '', 'text': came}], 'did': {'text': did}} for n, (came, did) in enumerate(times, 1)]}
        made = takeover_fix.look(found, label, lambda text, parse: parse(said(text)), 'English')
        wrong += bool(made) != should
        print(f"{'ok ' if bool(made) == should else 'BAD'} {name:<14} {made or 'nothing'}", flush=True)
    return wrong


TOOL_LOOPS = 14


def loop(asked, tools, rules, message, act):
    """One run with the main model until it stops calling tools; act: what a call gives. The names of its calls."""
    price, said, calls = PRICE[asked.main], [{'role': 'user', 'content': message}], []
    for _ in range(TOOL_LOOPS):
        if asked.cost + ((len(json.dumps(said)) + len(rules)) / 3.5 * price[0] + 3000 * price[1]) / 1e6 > asked.most:
            raise SystemExit(f'stopped: the next call could pass ${asked.most}')
        request = urllib.request.Request(os.environ['OPENAI_BASE_URL'] + '/responses', json.dumps({
            'model': asked.main, 'input': said, 'tools': tools, 'reasoning': {'effort': 'low'}, 'max_output_tokens': 8000, **({'instructions': rules} if rules else {})}).encode(),
            {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
        with urllib.request.urlopen(request, timeout=240) as r:
            reply = json.load(r)
        used = reply.get('usage') or {}
        asked.cost += (used.get('input_tokens', 0) * price[0] + used.get('output_tokens', 0) * price[1]) / 1e6
        asked.calls += 1
        said += reply['output']
        asks = [o for o in reply['output'] if o['type'] == 'function_call']
        if not asks:
            break
        for o in asks:
            try:
                given = json.loads(o['arguments'])
                calls.append(given.get('action') or o['name'])
                answer = act(o['name'], given)
            except (ValueError, KeyError) as error:
                answer = {'error': str(error)}
            said.append({'type': 'function_call_output', 'call_id': o['call_id'], 'output': json.dumps(answer, default=str, ensure_ascii=False)[:60000]})
    return calls


def turn(asked, app, run_id, message):
    """One run of a routine: the app's prompt, and its tool as the engine gives it (machine/engine/tools/signals.py). [(action, args, answer)]."""
    from machine.engine.tools import signals
    session, calls = f'agent:main:assistant-review-routine-{run_id}', []

    def act(name, given):
        action, args = given['action'], {}
        try:
            args = signals.host_args('routine', action, given.get('args') or {}, run_id, session)
            answer = app.action(action, args)
        except (ValueError, KeyError) as error:
            answer = {'error': str(error)}
        calls.append((action, args, answer))
        return answer
    loop(asked, [{'type': 'function', 'strict': False, **t} for t in signals.tools('routine')], '', message, act)
    return calls


def offered(case, key, folder, asked):
    """One work of a made-up Machine, tested and offered: (Machine, its kind, the to-do that offers it)."""
    from machine.routines import takeover
    from machine.store import findings
    findings.left, findings.spend = (lambda db, config: 1.0), (lambda *a, **k: 0.0)
    machine = Machine(case, folder, asked)
    app, store = machine.app, machine.store
    app.preparation_gateway = lambda *a, **k: {'status': 'unavailable'}
    app.routine_trigger_model = lambda prompt: asked(prompt)
    with store.connect() as db:
        for work in sorted({m['work'] for m in case['messages'] if m['work']}):
            takeover.keep(db, 'work', {f'e:{i}': ('new', LABELS[work]) for i, m in machine.ids.items() if m['work'] == work})
        kind_id = next(r['id'] for r in db.execute('SELECT id,label FROM work_kinds') if r['label'] == LABELS[key])
        for (other,) in db.execute('SELECT id FROM work_kinds WHERE id<>?', (kind_id,)).fetchall():
            takeover.put(db, other, state='declined')
    return machine, kind_id, app.takeover_next()


def live(case, key, folder, asked, wish=''):
    """An offer, a yes, and the routine's first runs: how many of the new messages came out wrong."""
    from machine.app import takeover as takeover_app
    from machine.routines import core, takeover_offer
    machine, kind_id, todo = offered(case, key, folder, asked)
    app, store = machine.app, machine.store
    if not todo:
        print('BAD', case['name'], 'not offered')
        return 1
    if wish:
        show(store, todo, kind_id, 'before')

        class Now:
            def __init__(self, target, args, **_):
                self.go = lambda: target(*args)

            def start(self):
                self.go()
        real, takeover_app.threading.Thread = takeover_app.threading.Thread, Now
        try:
            app.takeover_answer('takeover_change', {'id': todo, 'text': wish}, True)
        finally:
            takeover_app.threading.Thread = real
        show(store, todo, kind_id, 'after: ' + wish)
    with store.connect() as db:
        view = takeover_offer.todo_view(db, todo)
    made = app.takeover_answer('takeover_start', {'id': todo, 'version': view['version']}, True)
    with store.connect() as db:
        row = dict(db.execute('SELECT * FROM routines WHERE id=?', (made['routine'],)).fetchone())
    print(f"   routine: {row['rule']} {row['at']} trigger={row['trigger']}\n   " + row['instructions'].replace('\n', '\n   '))
    wrong, now = 0, NOW + dt.timedelta(hours=14)
    if json.loads(row['rule'])['unit'] == 'week' and not row['trigger']:  # on its own day
        now = dt.datetime.fromisoformat(f"{row['next_due']}T{row['at']}:00+00:00")
    page, should, meeting = (*cases.fresh(key), None)[:3]
    mine = f'{cases.OWNER[0]} <{cases.OWNER[1]}>'
    timeutil.pin(now)
    chats = [m for m in page if m.get('kind')]
    page = [m for m in page if not m.get('kind')]
    store.commit_page('sl', {}, [{'account_id': 'sl', 'source_id': f"chat-{n}", 'kind': m['kind'], 'deleted': False, 'occurred_at': (now - dt.timedelta(days=m['day'], hours=1)).isoformat(), 'title': m['subject'], 'body': m['text'],
                                  'metadata': {'channel_id': 'D-' + m['subject'], 'channel_name': m['subject'], 'conversation_type': 'dm', 'user_id': 'U-' + m['who'], 'thread_ts': f'new{n}'}} for n, m in enumerate(chats)])
    store.commit_page('w', {}, [{'account_id': 'w', 'source_id': f"new-{n}", 'kind': 'gmail.message', 'deleted': False, 'occurred_at': (now - dt.timedelta(days=m['day'], hours=1)).isoformat(),
                                 'title': m['subject'], 'body': m['text'], 'metadata': {'from': mine if m['out'] else m['who'], 'to': m['who'] if m['out'] else mine, 'thread_id': m['thread'],
                                                                                        'labels': ['SENT' if m['out'] else 'INBOX'], 'message-id': f'<new{n}@x>'}} for n, m in enumerate(page)])
    if meeting:
        start = now.astimezone(timeutil.local_tz()).replace(hour=meeting['hour'], minute=0) + dt.timedelta(days=meeting['in'])
        store.commit_page('w', {}, [{'account_id': 'w', 'source_id': 'meeting', 'kind': 'calendar.event', 'deleted': False, 'occurred_at': start.isoformat(), 'title': meeting['title'], 'body': '',
                                     'metadata': {'start': start.isoformat(), 'end': (start + dt.timedelta(hours=1)).isoformat(), 'organizer': {'email': cases.OWNER[1], 'self': True}}}])
    for round_ in (1, 2):
        at = now + dt.timedelta(days=round_ - 1)
        timeutil.pin(at)
        with store.connect() as db:
            if not row['trigger'] and not core.begin(db, row['id'], at.date().isoformat(), at.isoformat()):
                raise SystemExit('no run')
        if row['trigger']:
            app.routine_watch('watch:' + row['id'])
        drafts = []
        while True:
            with store.connect() as db:
                runs = [dict(r) for r in core.running(db)]
                if not runs:
                    break
                run = runs[0]
                run['trigger'], run['origin'] = json.loads(row['trigger']) if row['trigger'] else None, None
                last, run['since'] = core.last_result(db, row['id']), core.last_run(db, row['id'])
            calls = turn(asked, app, run['id'], app.routine_prompt(run, last))
            with store.connect() as db:
                ended = db.execute('SELECT state,result,why FROM routine_runs WHERE id=?', (run['id'],)).fetchone()
                if ended['state'] == 'running':
                    core.finish(db, run['id'], 'failed', at.isoformat(), error='no_result')
            print(f"   run {round_}: {ended['state']} {ended['result'] or ended['why']!r} calls={[c[0] for c in calls]}")
            for action, args, answer in calls:
                if action == 'routine_result' and isinstance(answer, dict) and answer.get('saved'):
                    drafts += args.get('drafts') or ([args['draft']] if args.get('draft') else [])
                elif isinstance(answer, dict) and answer.get('error'):
                    print('      refused:', answer['error'][:200])
        for d in drafts:
            print('      draft:', json.dumps(d, ensure_ascii=False))
        text = json.dumps(drafts, ensure_ascii=False)
        for word, wanted in should.items():
            if (word in text) != (wanted and round_ == 1):
                wrong += 1
                print(f"   BAD round {round_}: {word} {'drafted' if word in text else 'not drafted'}")
        with store.connect() as db:
            todos = [dict(r) for r in db.execute("SELECT title,status FROM suggestions WHERE dedupe_key LIKE 'routine-draft:%'")]
            sent = db.execute("SELECT count(*) FROM action_jobs").fetchone()[0]
        print('   to-dos:', todos, 'sent:', sent)
        wrong += bool(sent)
    print(f"{'BAD' if wrong else 'ok '} {case['name']} live, wrong={wrong} cost=${asked.cost:.4f}", flush=True)
    return wrong


SKILLED = {  # a Do it on one new message, and what the owner's way has in it
    'vat-de': ('Bodil Strand antworten', 'Angaben für die Buchhaltung', 'Guten Tag, für unsere Unterlagen brauchen wir noch Ihre USt-IdNr. Danke, Bodil Strand', ('DE 000 111 222',)),
    'meet-es': ('Responder a Bodil Strand', 'Visita', 'Hola Sam, me gustaría enseñarte la sauna. ¿Cuándo podrías pasar? Bodil', ('martes', '10', 'jueves', '16'))}


def skilled(case, key, folder, asked):
    """After a yes to preparing it, a Do it on another such message, once with the skill that was made and once without: the app's own start, its prompt and tool,
    and `read` for a skill's file. How many things of the owner's way are missing with the skill."""
    import importlib.util
    from machine.engine.tools import signals
    from machine.routines import takeover_offer
    from machine.skills import core as skills
    spec = importlib.util.spec_from_file_location('skill_reads_run', ROOT / 'evals/skill-reads/run.py')
    sr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sr)
    machine, kind_id, todo = offered(case, key, folder, asked)
    app, store = machine.app, machine.store
    if not todo:
        with store.connect() as db:
            kept = json.loads(db.execute('SELECT procedure FROM work_kinds WHERE id=?', (kind_id,)).fetchone()[0] or '{}')
        print('BAD', case['name'], 'not offered', kept.get('result'), kept.get('why'))
        return 1
    home = Path(folder) / case['name']
    app.config.update(prepare_ahead=False, database=str(store.path), openclaw_workspace=str(home), openclaw_state=str(home / 'none.sqlite'))
    store.config, app.skills = app.config, skills.Skills(store.connect, home)
    app.config['accounts'] = store.accounts = [{**a, 'transport': 'gog'} for a in ACCOUNTS]  # a mailbox that can hold a draft
    app.mailbox_lookup = lambda account_ids, query, limit=5: ([], {})  # and holds nothing beyond what is collected
    app.routine_claims_run = lambda *a, **k: None  # a check after the run with a model of its own
    with store.connect() as db:
        view = takeover_offer.todo_view(db, todo)
    app.takeover_answer('takeover_start', {'id': todo, 'version': view['version']}, True)
    app.takeover_skills()
    with store.connect() as db:
        skill = dict(db.execute('SELECT id,name,slug,description,body,status FROM skills').fetchone())
    print(f"   skill: {skill['status']} {skill['name']} | {skill['description']}\n     " + skill['body'].replace('\n', '\n     '))
    title, subject, text, way = SKILLED[key]
    tools = [{'type': 'function', 'strict': False, **t} for t in signals.tools('preparation')] + [
        {'type': 'function', 'strict': False, 'name': 'read', 'description': 'Read a file', 'parameters': {'type': 'object', 'properties': {'path': {'type': 'string'}}, 'required': ['path']}}]
    wrong = 0
    for arm in ('with', 'without'):
        if arm == 'without':
            app.skills.toggle(skill['id'], False)
        store.commit_page('w', {}, [{'account_id': 'w', 'source_id': f'new-{arm}', 'kind': 'gmail.message', 'deleted': False, 'occurred_at': (NOW - dt.timedelta(hours=1)).isoformat(), 'title': subject,
                                     'body': text, 'metadata': {'from': 'Bodil Strand <bodil@strand.example>', 'to': cases.OWNER[1], 'thread_id': 'new-' + arm, 'labels': ['INBOX'], 'message-id': f'<{arm}@x>'}}])
        with store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (f'new-{arm}',)).fetchone()[0]
        todo = store.suggest('eval:' + arm, title, text, [event], 'digest', '08:30', work=True)['id']
        store.decide(todo, 'accept', '', 'eval-doit-' + arm, 'dashboard')
        request = sr.start(app)
        read, saved = [], {}

        def act(name, given, job=request['job_id']):
            if name == 'read':
                read.append(given['path'])
                return (home / 'skills' / skills.FOLDER / skill['slug'] / 'SKILL.md').read_text() if skill['slug'] in given['path'] else 'No such file'
            answer = sr.pi.tool(app, job, given['action'], given.get('args'))
            if given['action'] == 'prepare':
                saved.update(given.get('args') or {})
            return answer
        calls = loop(asked, tools, sr.pi.instructions({'owner': {'name': cases.OWNER[0], 'company': 'Harbor', 'language': 'English'}}), request['message'], act)
        draft = json.dumps(saved.get('next_actions') or '', ensure_ascii=False)
        missing = [w for w in way if w not in draft]
        wrong += len(missing) if arm == 'with' else 0
        print(f"   {arm}: in the prompt={skill['name'] in request['message']} in full={skill['body'][:60] in request['message']} read={len(read)} calls={calls} missing={missing}\n     {draft}")
    print(f"{'BAD' if wrong else 'ok '} {case['name']} skill, wrong={wrong} cost=${asked.cost:.4f}", flush=True)
    return wrong


def show(store, todo, kind_id, when):
    with store.connect() as db:
        body = db.execute('SELECT title,body FROM suggestions WHERE id=?', (todo,)).fetchone()
        kept = json.loads(db.execute('SELECT procedure FROM work_kinds WHERE id=?', (kind_id,)).fetchone()[0])
    print(f"   {when}\n     {body['title']} | {body['body']}")
    for e in kept['examples']:
        print('     ', e['verdict']['what'] or 'same', '|', e['replay'].get('text') or '(leaves it alone)', '|', e.get('difference') or '')


LABELS = {'quote-en': 'Following up on a quote nobody answered', 'quote-en-first': 'Sending a quote', 'papers-pt': 'Following up on documents people still owe', 'papers-pt-first': 'Asking for documents',
          'invoices-nl': 'Passing supplier invoices on to the accountant', 'vat-de': 'Giving the VAT number', 'meet-es': 'Arranging a meeting', 'report-fr': 'Sending the weekly site report',
          'prices': 'Answering price questions', 'invites': 'Answering invitations'}


def main():
    args = argparse.ArgumentParser()
    args.add_argument('what', choices=('kinds', 'today', 'replay', 'compare', 'live', 'skill', 'small', 'real', 'far', 'forms', 'missed', 'ends'))
    args.add_argument('--only', nargs='*')
    args.add_argument('--spend', type=float, default=0.30)
    args.add_argument('--free', action='store_true')
    args.add_argument('--main', default=SMALL)
    args.add_argument('--wish', default='')
    args.add_argument('--show', action='store_true')
    args.add_argument('--fresh', action='store_true', help='far: also the worlds nothing was tuned on')
    args = args.parse_args()
    asked, wrong = Asked(args.spend, args.free), 0
    asked.main = args.main
    wrong += compare(asked) if args.what == 'compare' else 0
    wrong += ends(asked, args.show) if args.what == 'ends' else 0
    with tempfile.TemporaryDirectory() as folder:
        for case, key, should in cases.replays() if args.what == 'replay' else ():
            if not args.only or case['name'] in args.only:
                wrong += replay(case, key, should, folder, asked, args.show)
        if args.what == 'missed':
            import small as worlds
            for share in (0, 0.3):
                for left_out in (('takeover_check', 'takeover_again'), ('takeover_check',), ()):
                    own = Path(folder) / f'{share}-{len(left_out)}'  # a store of its own: in another's, nothing is left to sort
                    own.mkdir()
                    got = [missed(case, own, asked, share, left_out) for case in worlds.machines()]
                    print(f'missed on purpose {share:.0%}, without {left_out}: found {sum(g[0] for g in got)} of {sum(g[1] for g in got)}, kinds ready for a test {sum(g[2] for g in got)} of 12', flush=True)
        if args.what in ('small', 'real', 'far', 'forms'):
            import far
            import forms
            import real
            import small as worlds
            worlds = {'real': real, 'far': far, 'forms': forms}.get(args.what, worlds)
            got = [small(case, folder, asked) for case in [*worlds.machines(), *(real.fresh() if worlds is real else [*worlds.fresh(), *(forms.last() if worlds is forms else ())] if worlds in (far, forms) and args.fresh else ())] if not args.only or case['name'] in args.only]
            right, shown, bad, found, there = map(sum, zip(*got))
            print(f'right kinds {right}, offered {shown}; wrong ones shown {bad}; sorting found {found} of {there} times')
        if args.what == 'live':
            import far
            LABELS.update(dict.fromkeys(('agreed', 'refund', 'later', 'ideas'), 'Something else'), agreed='Confirming an order that was agreed')
        for case, key, should in [*cases.replays(), *([(far.machines()[0], 'agreed', True)] if args.what == 'live' else [])] if args.what in ('live', 'skill') else ():
            if should and (args.what == 'live' or key in SKILLED) and (not args.only or case['name'] in args.only):
                wrong += live(case, key, folder, asked, args.wish) if args.what == 'live' else skilled(case, key, folder, asked)
        for case in cases.machines() if args.what not in ('replay', 'compare', 'live', 'skill', 'small', 'real', 'far', 'forms', 'missed', 'ends') else ():
            if args.only and case['name'] not in args.only:
                continue
            machine = Machine(case, folder, asked)
            if args.what == 'kinds':
                machine.group()
            rows, more = (kinds if args.what == 'kinds' else today)(machine)
            for r in rows:
                wrong += r['offer'] != r['offered']
                print(f"{'ok ' if r['offer'] == r['offered'] else 'BAD'} {case['name']:<16} {r['work']:<12} times={r['times']:<3} found={r['found']:.0%} pure={r['pure']:.0%} offered={r['offered']} {r['label']!r}")
            wrong += len(more)
            if more:
                print(f"BAD {case['name']:<16} also brought up: {more}")
    print(f'wrong={wrong} calls={asked.calls} tokens={dict(asked.tokens)} seconds={asked.seconds:.0f} cost=${asked.cost:.4f}')


if __name__ == '__main__':
    main()
