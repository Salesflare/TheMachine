"""Recurring work to take over (machine/routines/takeover.py), on made-up Machines with a real model and the app's own code.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/takeover/run.py kinds [--only NAME ...] [--spend 0.30]

kinds: sorts every counted time, then says per Machine how well the times of one work landed in one kind (found), how much of that kind is really
that work (pure), and which works come back (takeover.way) against which should. --free counts tokens and asks nothing.
today: the same for what runs without this, no model.
ready: each world of ready.py at its next occasion: the app's own step, its routine run with --main, and the Do it on the to-do that came, with the app's own prompts
and its assistant_signals tool (no browser and no web here). Says what was ready, whether the facts of this time are in it, and what stayed silent. --set FILE: somebody else's worlds, a JSON list as ready.worlds() gives.
The app runs behind evals/fence.py: it can reach the test key's address and nothing else. Nothing is sent, and everything is made up."""
import argparse
import collections
import datetime as dt
import json
import os
import sys
import tempfile
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'evals'), str(HERE)]
import fence  # noqa: E402
fence.close()
import cases  # noqa: E402
import i18n  # noqa: E402
import timeutil  # noqa: E402
from machine import locale_prefs  # noqa: E402
from proactive.asked import MAIN, PRICE, SMALL, Asked  # noqa: E402
timeutil.set_timezone('UTC')  # the made-up owner's

NOW = dt.datetime(2026, 12, 21, 18, tzinfo=dt.timezone.utc)
ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'boundary': 'work:harbor', 'scope': 'work', 'email': cases.OWNER[1]},
            {'id': 'home', 'service': 'gmail', 'boundary': 'personal', 'scope': 'personal', 'email': cases.HOME},
            {'id': 'sl', 'service': 'slack', 'boundary': 'work:harbor', 'scope': 'work'}, {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal', 'scope': 'personal'}]
OWNER_ID = 'U0OWNER'  # theirs in Slack


def tongue(name):
    """The app's code for a world's language, by its code or its English name; English for one the app doesn't have."""
    return locale_prefs.code(name) or next((code for code in locale_prefs.LANGUAGES if i18n.language_name(code).casefold() == str(name or '').casefold()), 'en')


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
        self.app.config = {'takeover': True, 'findings': True, 'accounts': ACCOUNTS, 'owner_name': cases.OWNER[0], 'timezone': 'UTC', 'language': tongue(case.get('language'))}
        locale_prefs.configure(self.app.config)  # the owner's language, as the app starts with it
        self.app.takeover_model = lambda text, used: asked(text, used=used)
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
    from machine.routines import takeover, work_only
    with machine.store.connect() as db:
        of = {r['ref']: r['kind_id'] for r in db.execute("SELECT ref,kind_id FROM work_kind_items WHERE substr(ref,1,2)='e:'")}
        shown = {k['id']: k for k in takeover.counted(db, NOW, dt.timezone.utc, work_only.accounts(machine.app.config['accounts']))}
    truth = {f'e:{i}': m['work'] for i, m in machine.ids.items() if m['out'] and f'e:{i}' in of}
    out, best = [], set()
    for work in machine.case['work']:
        refs = [r for r, w in truth.items() if w == work['key']]
        kind, n = next(iter(collections.Counter(of[r] for r in refs if of[r] != takeover.NONE).most_common(1)), (None, 0))
        best.add(kind)
        inside = [r for r, k in of.items() if k == kind]
        out.append({'work': work['key'], 'times': len(refs), 'found': n / len(refs) if refs else 0, 'pure': n / len(inside) if inside else 0,
                    'label': shown.get(kind, {}).get('label'), 'offer': work['offer'], 'offered': bool(shown.get(kind, {}).get('way'))})
    return out, [k['label'] for i, k in shown.items() if k['way'] and i not in best]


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
            if isinstance(answer, dict) and answer.get('error'):
                calls.append(f"refused: {answer['error']}"[:300])
            said.append({'type': 'function_call_output', 'call_id': o['call_id'], 'output': json.dumps(answer, default=str, ensure_ascii=False)[:60000]})
    return calls


def turn(asked, app, run_id, message):
    """One run of a routine: the app's prompt, and its tool as the engine gives it (machine/engine/tools/signals.py). [(action, args, answer)]."""
    from machine.engine.tools import signals
    session, calls = f'agent:main:assistant-review-routine-{run_id}', []
    app.mailbox_lookup = lambda account_ids, query, limit=5: ([], {})  # the mailbox holds nothing beyond what is collected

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


def ready(world, folder, asked, show=False):
    """One world at its next occasion: what was ready, or that it stayed silent. Whether that is as it should be."""
    import play
    case, label = world['case'], world.get('label')
    machine = Machine(case, folder, asked)
    app, store = machine.app, machine.store
    if label:  # the sorting given; else the small model does it
        from machine.routines import takeover
        with store.connect() as db:
            takeover.keep(db, {f'e:{i}': ('new', label) for i, m in machine.ids.items() if m['work']})
    else:
        machine.group()
    page = world.get('comes') or []
    got = play.occasion(app, NOW, lambda at: play.commit(store, page, NOW, at, cases.OWNER), lambda *a: turn(asked, *a), lambda *a: doit(asked, folder, *a), [m.get('after', 0.5) for m in page])
    final = json.dumps([got['draft'], got['doit']], ensure_ascii=False)
    missing = [w for w in world.get('has', ()) if w not in final]
    wrong = bool(got['todo']) != world['due'] or bool(got['sent']) or world['due'] and (bool(missing) or not got['line'] or not (got['doit'] or {}).get('next_actions')) or any(w in final for w in world.get('never', ()))
    print(f"{'BAD' if wrong else 'ok '} {case['name']:<14} {'ready' if got['todo'] else 'silent: ' + got['why']} missing={missing} cost=${asked.cost:.4f}", flush=True)
    if show:
        print('     sorted:', json.dumps(got.get('kinds'), ensure_ascii=False))
    if show and got['todo']:
        print('    ', got['line'], '\n     run:', json.dumps(got['draft'], ensure_ascii=False), '\n     Do it:', json.dumps(got['doit'], ensure_ascii=False), got['calls'])
    return wrong


def attachment(app, args):
    """App.mail_attachment without a mailbox: the files the made-up message names, each a small made-up PDF."""
    from machine.sources import mail_attachments
    with app.store.connect() as db:
        row = db.execute('SELECT metadata FROM events WHERE id=? OR source_id=?', (args.get('event_id'), str(args.get('message_id') or ''))).fetchone()
    found = [{'id': str(n), 'name': f['filename'], 'mime': 'application/pdf', 'size': 9000, 'inline': False, 'kind': 'file'} for n, f in enumerate(json.loads(row[0]).get('attachments') or [] if row else [], 1)]
    if not args.get('save'):
        return {'attachments': found}
    one = next((f for f in found if args['save'] in (f['id'], f['name'])), None)
    if not one:
        raise ValueError('No such attachment')
    return mail_attachments.save(app.config, mail_attachments.root(app.config) / str(args['job_id']), one['name'], b'%PDF-1.4 made up') | {k: one[k] for k in ('name', 'mime', 'size')}


def doit(asked, folder, app, todo):
    """The ordinary Do it on a to-do, prepared ahead: the app's own start, prompt and tool. (What it saved, its calls)."""
    import importlib.util
    from machine.engine.tools import signals
    from machine.skills import core as skills
    spec = importlib.util.spec_from_file_location('skill_reads_run', ROOT / 'evals/skill-reads/run.py')
    sr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sr)
    home = Path(folder) / 'home'
    home.mkdir(exist_ok=True)
    app.config.update(database=str(app.store.path), openclaw_workspace=str(home), openclaw_state=str(home / 'none.sqlite'), attachment_dir=str(home / 'kept'), attachment_sources=[str(home / 'data/assistant-attachments')])
    app.store.config, app.skills = app.config, skills.Skills(app.store.connect, home)
    app.config['accounts'] = app.store.accounts = [{**a, 'transport': 'gog'} for a in app.config['accounts']]  # a mailbox that can hold a draft
    app.mailbox_lookup = lambda account_ids, query, limit=5: ([], {})  # and holds nothing beyond what is collected
    app.routine_claims_run = lambda *a, **k: None  # a check after the run with a model of its own
    request = sr.start(app)
    if not request:
        return {'error': 'no start'}, []
    saved = {}

    def act(name, given):
        if given['action'] == 'mail_attachment':  # no mailbox to read it from
            return attachment(app, {**(given.get('args') or {}), 'job_id': request['job_id']})
        answer = sr.pi.tool(app, request['job_id'], given['action'], given.get('args'))
        if given['action'] in ('prepare', 'preparation_blocked'):
            saved.update({k: v for k, v in (given.get('args') or {}).items() if k in ('body', 'next_actions', 'outcome', 'reason', 'title', 'questions')})
        return answer
    calls = loop(asked, [{'type': 'function', 'strict': False, **t} for t in signals.tools('preparation')],
                 sr.pi.instructions({'owner': {'name': cases.OWNER[0], 'company': 'Harbor', 'language': i18n.language_name(app.config['language'])}}), request['message'], act)
    return saved, calls


def main():
    args = argparse.ArgumentParser()
    args.add_argument('what', choices=('kinds', 'today', 'ready'))
    args.add_argument('--only', nargs='*')
    args.add_argument('--spend', type=float, default=0.30)
    args.add_argument('--free', action='store_true')
    args.add_argument('--main', default=MAIN)
    args.add_argument('--set', default='')
    args.add_argument('--show', action='store_true')
    args = args.parse_args()
    asked, wrong = Asked(args.spend, args.free), 0
    asked.main = args.main
    with tempfile.TemporaryDirectory() as folder:
        if args.what == 'ready':
            import ready as worlds
            for world in json.loads(Path(args.set).read_text(encoding='utf-8')) if args.set else worlds.worlds():
                if not args.only or world['case']['name'] in args.only:
                    wrong += bool(ready(world, folder, asked, args.show))
        for case in cases.machines() if args.what != 'ready' else ():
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
