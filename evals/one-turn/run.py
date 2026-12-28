"""A plain reply in one model turn (machine/app/one_turn.py) against the full run, on the frozen set (cases.json, made up).
Throwaway stores; nothing is sent. README.md has the bar.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/one-turn/run.py runs --arm old|new|lookups --model M --out FILE [--only p01,p02] [--cap N]
    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/one-turn/run.py judge --old FILE --new FILE --judge M --out FILE

`runs` does each case's Do it on a fresh Machine: old is the full run (the job message App.preparation_step builds,
PREPARATION.md and the assistant_signals tool in a loop), new is the same with one_turn on, the full run when it hands
over, lookups is new with one_turn_lookups on too. What counts is what the to-do holds afterwards. `judge` compares the two blind, in an order drawn per case and
judge, without saying which path made which."""
import argparse
import contextlib
import datetime as dt
import hashlib
import importlib.util
import json
import os
import random
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
spec = importlib.util.spec_from_file_location('preparation_inline_run', ROOT / 'evals/preparation-inline/run.py')
pi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pi)
rb = pi.rb
pi.PREP_TOOLS = (*pi.PREP_TOOLS, 'meeting_notes')  # how a run reads the calendar's days
POST = rb.post
import timeutil  # noqa: E402 - the line above puts the app on the path
from machine import reply_target  # noqa: E402
from machine.kinds import KINDS  # noqa: E402
from machine.store import decision_rows  # noqa: E402
from machine.store.review import remember_name  # noqa: E402

NOW = '2026-12-10T09:00:00+00:00'
CALENDAR = {'mode': 'incremental', 'read_from': '2026-12-01T00:00:00+00:00', 'read_until': '2027-03-01T00:00:00+00:00'}  # read in full
OWNER = {'name': 'Robin Hale', 'company': 'Northfold', 'language': 'en', 'email': 'robin@northfold.example'}
UK = 'robin@northfold-uk.example'  # the owner's address on Outlook
JUDGE = '''You compare two results of an assistant that was asked to do a to-do for its owner: what it left on the to-do for the
owner to read, change and send (nothing was sent). You get the owner's facts and rules, the messages, what a search would
have found, what a right result does, and results A and B in random order.
"attached files" names the files on a draft; you don't see what is in them. A draft that says something is attached and names none is wrong.
Judge as the owner: which result would they rather have? Right facts and the right decision first (an invented fact, a
clashing time, a missed newer message or a wrong recipient loses), then every point answered, then a draft they would send
as is (tone, language, length), then a clear note to them. Differences the owner wouldn't care about are a tie. Length by
itself is no advantage.
Reply with JSON only: {"winner": "A"|"B"|"tie", "a": <0-5>, "b": <0-5>, "why": "<one sentence>"}\n\n'''


JUDGE_CHANGE = JUDGE.replace('that was asked to do a to-do for its owner: what it left on the to-do for the\nowner', 'whose owner read its draft and wrote back what to change: what it left on the to-do for the\nowner').replace(
    'Reply with JSON only', '''The change they asked for comes first: all of it done, and nothing else touched. "learned" is what each kept for later
from their note: a lesson the page says it teaches that is missing or wrong counts, and so does one kept that the note
doesn't say. How a lesson is worded doesn't.
Reply with JSON only''')


def frozen(changes=False, ahead=False, words=False, chat=False):
    """The sets, each as it was frozen: the replies, and the ones with more behind them (make_fuller.py); the Changes (make_changes.py); what a draft
    made ahead meets often (make_ahead.py); what the owner typed on a to-do without a draft (make_words.py), or in its chat (make_chat.py)."""
    cases = []
    for line in (HERE / ('FROZEN-changes' if changes else 'FROZEN-ahead' if ahead else 'FROZEN-words' if words else 'FROZEN-chat' if chat else 'FROZEN')).read_text().splitlines():
        digest, name = line.split()
        text = (HERE / name).read_bytes()
        if hashlib.sha256(text).hexdigest() != digest:
            sys.exit(f'{name} differs from FROZEN')
        cases += json.loads(text)
    return cases


def utc(stamp):
    return dt.datetime.fromisoformat(stamp + ':00+01:00').astimezone(dt.timezone.utc).isoformat()


def event(channel, m, n, key, thread, cc=''):
    """One message as its source stores it."""
    who, at, text, *rest = m
    service, kind = channel, next(k for k, row in KINDS.items() if row['service'] == channel)  # its messages' own kind comes first
    mine = who == 'me' or 'northfold.example' in who
    name = 'Robin Hale' if who == 'me' else who.split(' <')[0]
    base = {'account_id': service, 'source_id': f'{key}-{n}', 'kind': kind, 'occurred_at': utc(at), 'body': text, 'deleted': False}
    slug = ''.join(c for c in name.lower() if c.isalnum())
    if channel in ('gmail', 'outlook'):
        sender = f"Robin Hale <{OWNER['email']}>" if who == 'me' else who
        meta = {'from': sender, 'to': rest[1] if len(rest) > 1 else f"Robin Hale <{OWNER['email']}>" if who != 'me' else '', 'thread_id': thread, 'labels': ['SENT'] if who == 'me' else ['INBOX'],
                'message-id': f'<{key}-{n}@mail.example>', 'attachments': [], **({'cc': cc} if cc else {})}
        return {**base, 'title': rest[0] if rest else '(no subject)', 'metadata': meta}
    if channel == 'slack':
        user = 'U0ROBIN001' if who == 'me' else 'U0' + (slug.upper() + '00000000')[:8]
        meta = {'user_id': user, 'channel_id': 'D' + thread.upper()[:8].ljust(8, '0'), 'channel_name': 'DM ' + ('U0' + (thread.upper() + '00000000')[:8]), 'conversation_type': 'dm',
                'message_ts': f'{dt.datetime.fromisoformat(utc(at)).timestamp():.6f}', 'sender_display': name}
        return {**base, 'title': 'Slack', 'metadata': meta}
    place = 'conversation_id' if channel in ('linkedin', 'intercom', 'x') else 'chat_id'
    meta = {place: f'{thread}-chat' + ('@s.whatsapp.net' if channel == 'whatsapp' else ''), 'chat_name': name if not mine else thread, 'sender_display': name, 'from': name,
            'from_me': who == 'me', 'chat_kind': 'oneOnOne' if channel == 'teams' else 'private', 'message_id': f'{key}{n}', **({'contact_name': name} if channel == 'intercom' else {})}
    return {**base, 'title': meta['chat_name'], 'metadata': meta}


JUDGE_WORDS = JUDGE_CHANGE.replace('whose owner read its draft and wrote back what to change', 'whose owner wrote on it what they want').replace('The change they asked for comes first: all of it done, and nothing else touched.', 'What they wrote comes first: all of it done, and nothing they did not ask for.')


def seed(A, case, folder):
    """A throwaway Machine for one case: (app, its to-do's id)."""
    from machine.graph import core as graph
    store = A.Store(Path(folder) / 'events.sqlite')
    app = object.__new__(A.App)
    app.store = store
    services = {case['channel'], 'gmail', 'calendar', *(m[0] for m in case['else'])}  # what a message came from is connected, or nobody can read it
    app.config = {'accounts': [{'id': s, 'service': s, 'boundary': 'work:Northfold', 'transport': 'gog' if s == 'gmail' else 'maton',
                                **({'email': OWNER['email'] if s != 'outlook' else UK} if s in ('gmail', 'outlook', 'calendar') else {}),
                                **({'user_id': 'U0ROBIN001'} if s == 'slack' else {}), **({'handle': 'robinhale'} if s == 'x' else {}),
                                **({'credential': 'read', 'reply_credential': 'reply', 'reply_admin_id': '101', 'reply_admin_name': OWNER['name']} if s == 'intercom' else {})} for s in sorted(services)],
                  'language': 'en', 'owner_name': OWNER['name'], 'prepare_ahead': False, 'openclaw_workspace': folder, 'database': str(Path(folder) / 'events.sqlite')}
    (Path(folder) / 'USER.md').write_text(f"# About me\n\n- Name: {OWNER['name']}\n- Company: {OWNER['company']}, a studio of eight people in Ghent\n- I keep messages short and friendly.\n")
    store.config, store.accounts, store.owner_user_ids = app.config, app.config['accounts'], {'U0ROBIN001'}
    first = next(m[0] for m in case['m'] if m[0] != 'me')
    thread = case.get('thread') or hashlib.sha256((case['key'] + first).encode()).hexdigest()[:16]  # as Gmail makes them
    others = []
    for n, m in enumerate(case['else']):
        if m[0] == 'calendar':
            start, title, end, *guest = utc(m[1]), m[2], utc(m[3]), *m[4:]
            others.append({'account_id': 'calendar', 'source_id': f"{case['key']}-c{n}", 'kind': 'calendar.event', 'occurred_at': start, 'title': title, 'deleted': False,
                           'body': f'{title}. From {m[1]} to {m[3]} (local time).', 'metadata': {'start': start, 'end': end, 'end_at': end, 'status': 'confirmed', 'my_response': 'accepted',
                                        **({'attendees': [{'email': OWNER['email'], 'self': True, 'responseStatus': 'accepted'}, {'email': guest[0], 'responseStatus': 'accepted'}]} if guest else {})}})
        else:
            others.append(event(m[0], m[1:], f'e{n}', case['key'], f"{case['thread']}{n:x}" if case.get('thread') else hashlib.sha256(f"{case['key']} other {n}".encode()).hexdigest()[:16]))
    fill = [event('gmail', ('Newsletter <news@digest.example>', f'2026-12-0{d}T06:00', 'This week in small business: five tips on planning.', f'Weekly digest {d}'), f'f{d}', case['key'], f'news{d}') for d in (2, 5)]
    own = [event(case['channel'], m, f'm{n}', case['key'], thread, case['cc']) for n, m in enumerate(case['m'])]
    for n, names in (case.get('files') or {}).items():
        own[int(n)]['metadata']['attachments'] = [{'name': name} for name in names]
    newer = [event(case['channel'], m, f'n{n}', case['key'], thread, case['cc']) for n, m in enumerate(case['newer'])]
    people = {e['metadata'].get('user_id'): e['metadata'].get('sender_display') for e in own + newer + others if e['kind'] == 'slack.message'}
    if case['channel'] in ('gmail', 'outlook'):  # the owner's own went to the other person, a teammate's to both
        for e in own + newer:
            if not e['metadata']['to'] or 'northfold' in e['metadata']['from']:
                e['metadata']['to'] = first + ('' if e['metadata']['from'].startswith('Robin') else f", Robin Hale <{OWNER['email']}>")

    def add(rows):
        gaps = random.Random(case['key'] + rows[0]['source_id'])
        for page in [[r] for r in rows] if case.get('thread') else [[r for r in rows if r['account_id'] == account] for account in {r['account_id'] for r in rows}]:
            store.commit_page(page[0]['account_id'], CALENDAR if page[0]['account_id'] == 'calendar' else {}, page)
            if case.get('thread'):  # ids with gaps, as on a real Machine: nobody finds a message by guessing the next one's
                with store.connect() as db:
                    db.execute("UPDATE sqlite_sequence SET seq=seq+? WHERE name='events'", (gaps.randint(3, 400),))
        with store.connect() as db:
            graph.build(db, app.config, NOW)
    add([*fill, *others, *own])
    store.commit_page('calendar', CALENDAR, [])  # read, also when nothing is on it
    with store.connect() as db:
        for user, name in people.items():
            remember_name(db, 'slack:' + user, name, '')
        ids = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id LIKE ? ORDER BY occurred_at", (case['key'] + '-m%',))]
    for n, (kind, text) in enumerate([*(('fact', f) for f in case['facts']), *(('draft', r) for r in case['rules'])]):
        store.remember_fact(text, f'notes:eval.md:{n}', kind=kind, source='notes:eval.md')  # the owner's own notes, ticked
    sid = store.suggest('eval:' + case['key'], case['title'], case['body'], ids)['id']
    if newer:
        add(newer)
    if case.get('skill'):
        from machine.skills import core as skills
        k = case['skill']
        skills.Skills(store.connect, folder).save(None, k['name'], k['description'], k['body'])

    def mailbox(accounts, query, limit=5):
        """The mailbox's own search: what only it has, when one of the words is in it."""
        words = [w.split(':')[-1].strip('"()') for w in query.lower().split()]
        rows = [event('gmail', m, f'old{n}', case['key'], f'old{n}') for n, m in enumerate(case.get('mailbox') or ())
                if any(w in ' '.join(map(str, m)).lower() for w in words if len(w) > 2)] if 'gmail' in accounts else []
        if rows:
            add(rows)
        with store.connect() as db:
            return [r[0] for r in db.execute('SELECT id FROM events WHERE source_id LIKE ?', (case['key'] + '-old%',))], {}
    app.mailbox_lookup = mailbox
    for n, run in enumerate(case.get('before') or [case['first']] if case.get('first') else case.get('before') or ()):
        app.eval_session = earlier(app, sid, run, ids[-1], n, case.get('chat'))
    return app, sid


def earlier(app, sid, run, answers, n, chat=False):
    """A Do it that ran before: its saved draft and what the owner said to it. The next press starts a session of its own.
    chat: it left no draft, and its session goes on in the to-do's chat. Returns what that session holds, as text."""
    from machine.runs import preparation_state
    app.config['one_turn_replies'] = False
    app.store.decide(sid, 'accept', '', f'eval-before-{n}', 'dashboard')
    sent = []
    app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
    job = sent[0]['job_id']
    found = None if chat else app.message_reply_target({'event': answers})[2]
    args = {'suggestion_id': sid, 'job_id': job, 'outcome': 'needs_you', 'needs': 'check the draft and send it', 'body': run['note'],
            **({'next_actions': [{**reply_target.fields(found), 'label': 'Send reply', 'body': run['draft']}]} if found else {})}
    if chat:
        args['needs'] = 'say what to answer'
    app.action('prepare', args)
    call = {'job_id': job, 'call_id': f'before-{n}', 'tool': 'assistant_signals'}
    with app.store.connect() as db:
        preparation_state.insert_call(db, {**call, 'params': {'action': 'prepare', 'args': args}}, NOW)
    with app.store.connect() as db:
        preparation_state.tool_result(db, {**call, 'result': {'status': 'prepared'}}, NOW)
        preparation_state.end_run(db, job, 'ok', NOW)
        if not chat:
            preparation_state.no_session(db, job)
        if run.get('said'):
            decision_rows.write(db, f'eval-said-{n}', sid, 'other', run['said'], 'dashboard', NOW, who=('owner', 'dashboard'))
    return sent[0]['message'] + '\n\n(You worked on it and saved this with assistant_signals prepare: ' + json.dumps(args, ensure_ascii=False) + ')\n\n'


def learned(app):
    """What was kept for later since the seeded facts and rules."""
    with app.store.connect() as db:
        rows = [f"{r['kind']}: {r['text']}" for r in db.execute("SELECT kind,text FROM facts WHERE decision_id LIKE '%eval-%'")]
    return rows + [f"voice {v['channel']}: {v['text']}" for v in app.store.voices()]


def address(case):
    """The owner's own address on this Machine: a draft that gives it invents nothing."""
    return UK if case['channel'] == 'outlook' else OWNER['email']


def left(app, sid):
    """What the to-do holds for the owner now."""
    import next_actions
    with app.store.connect() as db:
        row = db.execute('SELECT status,body,outcome,next_action FROM suggestions WHERE id=?', (sid,)).fetchone()
        prep = db.execute('SELECT status,reason,questions FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
    outcome = json.loads(row['outcome'] or '{}')
    drafts = [{**{k: a.get(k) for k in ('kind', 'to', 'to_name', 'cc', 'subject', 'body', 'label') if a.get(k)},
               **({'attached files': [f['name'] for f in a['attachments']]} if a.get('attachments') else {})}
              for a in next_actions.actions(json.loads(row['next_action'] or 'null'))]
    if prep and prep['status'] == 'blocked':
        return {'stopped': prep['reason'], 'questions': json.loads(prep['questions'] or '[]')}
    return {'outcome': outcome.get('state'), 'note': row['body'], 'needs': outcome.get('needs') or outcome.get('waiting_on'), 'drafts': drafts}


def run_case(A, case, arm, base, key, model, effort, spend, turn_only=False):
    post = POST
    rb.post = pi.rb.post = lambda base, key, body, *a, **k: post(base, key, {**body, 'prompt_cache_key': f'one-turn-{arm}'}, *a, **k)  # the cases of an arm share what comes first, as a Machine's runs do
    from seams import patch_everywhere
    with tempfile.TemporaryDirectory(dir=os.environ.get('EVAL_TMP')) as folder, patch_everywhere(timeutil, 'now', return_value=NOW):
        app, sid = seed(A, case, folder)
        app.config.update(one_turn_replies=arm != 'old', one_turn_lookups=arm in ('lookups', 'words'), one_turn_changes=arm in ('change', 'words'))
        taught = [0.0]
        clock, one = [0.0], []

        def turn(text):
            begun = time.time()
            reply = rb.post(base, key, {'model': model, 'input': text, 'reasoning': {'effort': effort}, 'store': False, 'max_output_tokens': 6000, 'text': {'verbosity': 'low'}})
            clock[0] += time.time() - begun
            spend.add(f"{arm}:{case['key']}", reply.get('usage') or {})
            one.append(rb.text_of(reply))
            return one[-1]
        app.one_turn_model = turn

        def lesson(text):
            begun, reply = time.time(), rb.post(base, key, {'model': model, 'input': text, 'reasoning': {'effort': effort}, 'store': False, 'max_output_tokens': 6000})
            taught[0] += time.time() - begun
            spend.add(f"lesson:{case['key']}", reply.get('usage') or {})
            return rb.text_of(reply)
        app.lesson_model = lesson
        app.store.decide(sid, *(('other', case['change']) if case.get('change') else ('accept', '')), ('chat-' if case.get('chat') else '') + 'eval-doit', 'dashboard')
        sent = []
        app.preparation_step(lambda request: sent.append(dict(request)) or app.run_reads.mark(request['job_id'], request.get('_inline_reads') or ())
                             or app.handled_told(request['job_id'], request.get('_newer_whole') or ()) or {'status': 'admitted'})
        for thread in threading.enumerate():
            if thread.name == 'change-turn':
                thread.join(120)  # what the note teaches comes after the draft
        request = next((r for r in sent if r.get('message')), None)
        turns, calls = len(one), []
        looked = one[0][:300] if one and one[0].startswith('LOOK UP') else ''
        if request and turn_only:
            return {'key': case['key'], 'result': None, 'turns': turns, 'seconds': round(clock[0], 1), 'path': 'handed over' if one else 'not asked',
                    'said': one[0][:300] if one else '', 'usage': spend.by.get(f"{arm}:{case['key']}")}
        if request and request['session_job_id'] != request['job_id']:  # its session has the earlier turns: here they come along as text
            request['message'] = app.eval_session + request['message']
        if request:
            machine = {'owner': OWNER}
            more, calls, seconds, _ = pi.agent_run(app, request, machine, base, key, model, effort, spend, f"{arm}:{case['key']}")
            turns, clock[0] = turns + more, clock[0] + seconds
        return {'key': case['key'], 'result': {**left(app, sid), **({'learned': learned(app)} if case.get('change') else {})}, 'lesson_seconds': round(taught[0], 1), 'turns': turns, 'calls': calls, 'looked': looked, 'seconds': round(clock[0], 1),
                'path': 'full' if arm == 'old' else 'one turn' if one and not request else 'handed over' if one else 'not asked',
                'said': one[0][:200] if one and request else '', **({'told': one[0].rpartition('END')[2].strip()} if one and case.get('change') else {}), 'usage': spend.by.get(f"{arm}:{case['key']}")}


def judged(case, old, new, base, key, model, spend):
    flip = random.Random(case['key'] + model).random() < 0.5
    a, b = (new, old) if flip else (old, new)
    page = {'now': 'Thursday 2026-12-10, 10:00', 'owner': f"Robin Hale, Northfold (a studio of eight people in Ghent), {address(case)}", 'facts': case['facts'], 'rules': case['rules'],
            'to-do': {'title': case['title'], 'body': case['body']}, 'channel': case['channel'], 'cc': case['cc'], 'messages': case['m'], **({'came with the messages (by their place, from 0; neither assistant could be sure to open them)': case['files']} if case.get('files') else {}), 'newer messages': case['newer'],
            'a search would find': case['else'] + case.get('mailbox', []), 'an earlier result, and what the owner said to it': case.get('before'), 'the owner\'s skill': case.get('skill'),
            **({**({'the draft before': case['first']['draft'], 'what the owner asked to change': case['change']} if case.get('first') else {'what the owner wrote on the to-do': case['change']}), 'what that teaches for later': case['teach'] or 'nothing'} if case.get('change') else {}),
            'a right result': case['want'], 'A': a['result'], 'B': b['result']}
    reply = rb.post(base, key, {'model': model, 'input': (JUDGE if not case.get('change') else JUDGE_CHANGE if case.get('first') else JUDGE_WORDS) + json.dumps(page, ensure_ascii=False), **({'reasoning': {'effort': 'low'}} if model.startswith('gpt-') else {}), 'max_output_tokens': 3000})
    spend.add('judge:' + model, reply.get('usage') or {})
    text = rb.text_of(reply)
    found = json.loads(text[text.find('{'):text.rfind('}') + 1])
    side = {'A': 'new' if flip else 'old', 'B': 'old' if flip else 'new'}
    return {'winner': side.get(found.get('winner'), 'tie'), 'new': found['a' if flip else 'b'], 'old': found['b' if flip else 'a'], 'why': found.get('why', '')}


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=('runs', 'judge'))
    p.add_argument('--arm', choices=('old', 'new', 'lookups', 'change', 'words'))
    p.add_argument('--changes', action='store_true', help='the set of Changes (cases-changes.json)')
    p.add_argument('--ahead', action='store_true', help='the set of files and what came since (cases-ahead.json)')
    p.add_argument('--words', action='store_true', help='the set of what the owner typed on a to-do without a draft (cases-words.json)')
    p.add_argument('--chat', action='store_true', help="the set of messages in a to-do's chat (cases-chat.json)")
    p.add_argument('--model', default='gpt-6.2-sol')
    p.add_argument('--effort', default='low')
    p.add_argument('--turn-only', action='store_true', help='new: stop where the full run would take over (the same run as old)')
    p.add_argument('--judge')
    p.add_argument('--old')
    p.add_argument('--new')
    p.add_argument('--only', default='')
    p.add_argument('--cap', type=int, default=400_000, help='uncached input and output tokens of this command, at most')
    p.add_argument('--out', required=True)
    a = p.parse_args()
    cases = [c for c in frozen(a.changes, a.ahead, a.words, a.chat) if not a.only or c['key'] in a.only.split(',')]
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    spend, out = rb.Spend(a.cap), Path(a.out)
    used = lambda: sum(r['input'] - r['cached'] + r['output'] for r in spend.by.values())
    rows = {r['key']: r for r in json.loads(out.read_text())} if out.exists() else {}
    if a.what == 'runs':
        A = pi.load()[0]
        A.App.routine_claim_ask = lambda self, prompt: ''  # the check that a save doesn't claim a routine: no model of its own here
    else:
        old, new = ({r['key']: r for r in json.loads(Path(f).read_text())} for f in (a.old, a.new))
    for case in cases:
        if case['key'] in rows:
            continue
        if used() > a.cap:
            print('cap reached', used())
            break
        try:
            if a.what == 'runs':
                rows[case['key']] = run_case(A, case, a.arm, base, key, a.model, a.effort, spend, a.turn_only)
            elif case['key'] in old and (new.get(case['key']) or {}).get('result'):
                rows[case['key']] = {'key': case['key'], **judged(case, old[case['key']], new[case['key']], base, key, a.judge, spend)}
        except Exception as error:  # noqa: BLE001 - one case's failure is said and the rest go on
            print(case['key'], 'failed', type(error).__name__, str(error)[:300], flush=True)
            continue
        if case['key'] not in rows:  # judge: only cases both arms finished
            continue
        out.write_text(json.dumps(list(rows.values()), ensure_ascii=False, indent=1))
        r = rows[case['key']]
        print(case['key'], *(f'{k}={r[k]}' for k in ('path', 'turns', 'seconds', 'winner', 'new', 'old') if k in r), 'used', used(), flush=True)
    print('total', {k: sum(r[k] for r in spend.by.values()) for k in ('input', 'cached', 'output')})


if __name__ == '__main__':
    with contextlib.suppress(KeyboardInterrupt):
        main()
