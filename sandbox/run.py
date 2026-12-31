"""The sandbox: the real dashboard and app on made-up data, with a stand-in Network, sealed off from the world.

    python3 sandbox/run.py --state busy            # then open http://127.0.0.1:8870
    python3 sandbox/run.py --state fleet,friends --port 8880

What runs: assistant.App from this checkout, on a fresh database in --dir (default /tmp/machine-sandbox-<port>) built
from sandbox/fixture.json; sandbox/stub_network.py as the Network when the state has a Fleet or friends; and a small proxy on
--port that signs every request in as the owner, so a browser (or Playwright) on this machine can click everything.

What doesn't: no collector, review, preparation, delivery, model or enrichment worker runs. An approved send (email,
Slack, WhatsApp, LinkedIn, X), a reaction, or a phone or Telegram notification goes to <dir>/sent.jsonl instead. guard.py
refuses any connection beyond 127.0.0.1 and any program start, whatever the code path."""
import argparse
import datetime as dt
import hashlib
import http.client
import http.server
import importlib.util
import json
import re
import os
import socket
import sys
import threading
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent))
os.environ['THE_MACHINE_SANDBOX'] = '1'  # before any import: machine.config refuses the real workspace (machine/config.py)
import guard  # noqa: E402
import load  # noqa: E402
# Nothing that imports machine.config before load.load() has moved HOME: its paths would be the real install's
# (stub_network is imported in main, after the load)
# The tests' patch helper, loaded by its path so the rest of tests/ stays off sys.path
_seams = importlib.util.spec_from_file_location('seams', HERE.parent / 'tests' / 'seams.py')
seams = importlib.util.module_from_spec(_seams)
_seams.loader.exec_module(seams)

for name in ('http_proxy', 'https_proxy', 'HTTP_PROXY', 'HTTPS_PROXY', 'all_proxy', 'ALL_PROXY'):
    os.environ.pop(name, None)


class Sent:
    """Where the sandbox's sends go: one JSON line each."""

    def __init__(self, path):
        self.path, self.lock, self.count = Path(path), threading.Lock(), 0

    def record(self, channel, value):
        with self.lock:
            self.count += 1
            with self.path.open('a') as handle:
                handle.write(json.dumps({'at': time.strftime('%Y-%m-%dT%H:%M:%S'), 'channel': channel, 'value': value}, default=str) + '\n')
            return self.count


class FakeTransport:
    """Stands in for next_actions.ActionTransport: every approved send is recorded and reported sent."""

    def __init__(self, sent):
        self.sent = sent

    def pick(self, action):
        return self

    def preflight(self, action):
        return None

    def send(self, action, job):
        n = self.sent.record(action.get('kind', 'email'), action)
        if action.get('kind') == 'telegram':
            return {'message_id': f"telegram:{action['chat_id']}:{1000 + n}"}
        return {'message_id': f'sandbox-{n}', 'thread_id': f'sandbox-thread-{n}'}

    def reconcile(self, action, job):
        return {'message_id': job.get('message_id') or 'sandbox-reconciled'}


def quiet_workers(app, sent):
    """Turns off everything that would read a real source, call a model or reach the owner, and fakes the sends."""
    import assistant
    for name in ('collector', 'ability_checker', 'delivery_worker', 'preparation_worker', 'review_worker', 'graph_worker', 'model_usage_worker',
                 'embedding_worker', 'enrichment_worker', 'whatsapp_photo_worker', 'linkedin_connections_worker',
                 'linkedin_sequences_worker'):
        setattr(app, name, lambda *a, **k: None)
    transport = FakeTransport(sent)
    original = app.action_step
    app.action_step = lambda transport_=None, **args: original(transport, **args)
    from machine.sources import slack_api
    from machine import reaction_send
    # Give the demo Slack connection a made-up user grant. Provider writes never leave this process.
    slack_api.cached_scopes = lambda account: {reaction_send.SLACK_SCOPE} if account['id'] == 'work-slack' else set()

    def react(config, row, account, action, job, emoji, previous):
        n = sent.record('reaction', {'account': account['id'], 'event': row['id'], 'emoji': emoji, 'previous': previous})
        return {'message_id': f'sandbox-{n}'}

    reaction_send.dispatch = react
    app.send_later_read, app.send_later_slack = lambda *a, **k: None, lambda *a, **k: []  # no mailbox to read before a scheduled send
    # The address for AIs (machine/ai/reach.py) as once its certificate is in: no dial-back and no CA from the sandbox
    app.ai_reach_start = lambda stop: setattr(app, 'ai_reach_loop', type('Ready', (), {'state': 'ready'})())
    import onboarding
    onboarding.missing = lambda config, account: ''  # the made-up accounts count as set up; there is nothing to sign in to
    # Everywhere each send is bound (assistant and any module its code moved to), so no path around a stub sends
    for name, stub in send_stubs(sent).items():
        seams.replace_everywhere(assistant, name, stub)


def send_stubs(sent):
    """The phone and Telegram sends, each recorded in sent.jsonl instead."""
    return {
        'fleet_notice_push': lambda store, config, view, sender=None: sent.record('push', view),
        'fleet_push': lambda store, config, rows, sender=None: sent.record('push', {'fleet_questions': len(rows)}),
        'fleet_telegram': lambda config, message, message_id=None, request=None: sent.record('telegram', message) and {},
        'push_send': lambda store, config, subscriptions, payload, label, sender=None: sent.record('push', payload),
        'telegram': lambda config, row, action, message_id=None: sent.record('telegram', {'card': row.get('id') if hasattr(row, 'get') else None}) and {},
    }


def seed_model(app):
    """Settings > Model: a made-up model on a signed-in plan, a limit half used and no resets left."""
    reset = int(time.time()) + 3 * 3600
    app.model_status = {'model': 'acme/lm-2.5-swift', 'provider': 'acme', 'chatgpt': True, 'plan': 'plus',
                        'windows': [{'label': '5h', 'used': 46, 'reset': reset}, {'label': 'Week', 'used': 12, 'reset': reset + 5 * 86400}],
                        'limit_reached': False, 'limit_resets_at': None, 'resets': {'available': 0, 'credits': []}, 'can_reset': False,
                        'usage_page': 'https://chatgpt.example/usage', 'checked_at': dt.datetime.now(dt.timezone.utc).isoformat()}
    # A personal plan: the quiet line about training, with Done (machine/ai_training.py)
    from machine import ai_training
    app.ai_training = ai_training.state(app.model_status)
    # The models a chat can pick (chat_model.py), as the Gateway would list them for a made-up sign-in
    import chat_model
    models = [{'ref': 'acme/lm-2.5-swift', 'name': 'LM-2.5 Swift', 'levels': ['low', 'medium', 'high', 'xhigh', 'max'], 'default': 'low'},
              {'ref': 'acme/lm-2.5-mini', 'name': 'LM-2.5 Mini', 'levels': ['off', 'low', 'medium', 'high'], 'default': 'low'},
              {'ref': 'acme/lm-3-pro', 'name': 'LM-3 Pro', 'levels': ['low', 'medium', 'high', 'xhigh', 'max'], 'default': 'medium'}]
    app.chat_catalog = chat_model.Catalog(reader=lambda config: models)
    app.chat_catalog.refresh(app.config)
    # Settings > Signatures imports the mailbox's own: a made-up Gmail signature, no Google call.
    app.mail_read = lambda config, account, *a: {'signature': '<div><b>Alex Morgan</b></div><div style="color:#4e6b34">Lumen Labs</div><div><a href="https://lumenlabs.example">lumenlabs.example</a></div>'}


def seed_reply(app):
    """A sandbox-only reply to a to-do, with a deterministic stand-in for its meaning check."""
    import timeutil
    account, chat = 'home-telegram', '7041'
    at = dt.datetime.fromisoformat(timeutil.now()) - dt.timedelta(minutes=5)
    def add(n, words, stamp):
        source = f'{chat}:{n}'
        app.store.commit_page(account, {}, [{'account_id': account, 'source_id': source, 'kind': 'telegram.message',
            'occurred_at': stamp.isoformat(), 'title': 'Sample review', 'body': words, 'deleted': False,
            'metadata': {'chat_id': chat, 'chat_name': 'Taylor Lane', 'chat_kind': 'dm', 'message_id': n, 'from_me': False}}])
        with app.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, source)).fetchone()[0]
    old = add(1, 'The sample is ready to try.', at)
    new = add(2, 'Did the sample work?', at + dt.timedelta(minutes=1))
    sid = app.store.suggest('demo-sample-reply', 'Answer whether the sample worked',
                            'Taylor asked if the sample worked.', [new, old], work=False, separate=True)['id']
    def judge(_config, prompt):
        event = re.findall(r'^- event (\d+):', prompt, re.M)
        if sid not in prompt or not event:
            return '[]'
        time.sleep(2)  # let the demo show the checking state
        answer = {'todo': sid, 'state': 'open', 'reason': 'The sample still needs to be tested.'}
        if 'Yes, the sample worked.' in prompt:
            answer.update(state='done', reason='Answered whether the sample worked', event_id=int(event[-1]))
        return json.dumps([answer])
    app.handled_check_model = judge


def fake_help(config, prompt, model=None, thinking=None):
    """Help's stand-in model: the first lines of the help section that matched best, cited as [1]. No model runs."""
    import re
    found = re.search(r'^\[1\] Help: [^\n]*\n(.+?)(?:\n\n|$)', prompt, re.M | re.S)
    if not found:
        return 'The help pages don’t cover that. Try Report a bug, or write to support@themachine.computer.'
    text = re.sub(r'[*`]|\[([^\]]+)\]\([^)]+\)', lambda m: m[1] or '', found[1])
    return ' '.join(re.split(r'(?<=[.!?])\s+', ' '.join(text.split()))[:3]) + ' [1]'


def fake_describe(config, prompt):
    """The Graph search's stand-in model (machine/prompts/graph_filter.py): a few words it knows become filters, a
    salary is something no filter covers, the rest nothing. No model runs."""
    said = prompt.rsplit('<sentence>', 1)[-1].lower()
    known = {'data': ('title', 'data'), 'founder': ('title', 'founder'), 'software': ('industry', 'software'), 'belgium': ('country', 'BE'),
             'us': ('country', 'US'), 'netherlands': ('country', 'NL'), 'london': ('city', 'London'), 'sales': ('board', 'Sales'), 'big': ('size', '201-1000,1000+'),
             'since summer': ('last_to', f'{dt.date.today().year}-09-22'), 'waiting': ('waiting', 1), 'first': ('sort', 'last_old'), 'salary': ('cant', ['salary'])}
    return json.dumps(dict(answer for word, answer in known.items() if re.search(rf'\b{word}', said)))


def fake_ask(config, prompt):
    """Ask from search's stand-in model: a few keywords get NONE; a question gets one line on the best message found,
    cited as [1], and one on the first promise, fact, summary or meeting notes the prompt has for it (ask_memory.py),
    cited as what it is ([P1], [F1], [S1], [M1]). No model runs."""
    import re

    import chat_replies
    if chat := chat_replies.reply(prompt):
        return chat
    if '"kind": "household"' in prompt:  # what a family member's question is (machine/fleet/family_question_check.py): only the carpet goes on to a draft
        return json.dumps({'series': False, 'whose': 'none', 'kind': 'household' if 'carpet' in prompt.rsplit('The question to judge', 1)[-1] else 'unsure'})
    if '"verdict": "answer"' in prompt:  # a family member's question (machine/fleet/family_questions.py): only the fixture's carpet is found
        return json.dumps({'verdict': 'answer', 'answer': 'It is on its way: they bring it on Thursday between 9:00 and 12:00.', 'sources': [int(n[1])]}
                          if (n := re.search(r'^\[(\d+)\]\n<<< [^\n]*carpet', prompt, re.M)) else {'verdict': 'nothing'})
    if 'reply with one JSON object' in prompt:  # the first turn, what it means: no person or days, so the search answers it
        return '{"question": true, "person": null, "said_by": "both", "from": null, "to": null, "about": ""}'
    question = prompt.rsplit('Question: <<<', 1)[-1].rstrip('>')
    best = re.search(r'^\[1\] \w+ from ([^,\n]*), [^\n]*?\d\d:\d\d: ([^\n]*)$', prompt, re.M)  # its time has a colon too
    kept = re.search(r'^\[([PFSM]1)\] ([^\n<]*?):? ?(?:\n)?<<<([^\n]*?)>>>$', prompt, re.M)
    if len(question.split()) < 4 or not (best or kept):
        return 'NONE'
    titled = f' in “{best[2][:80]}”' if best and best[2] != best[1] else ''  # a chat's title is who it is with
    said = [f'{best[1]} wrote about it{titled} [1].'] if best else []
    return ' '.join(said + ([f"{kept[2].split(',')[0]}: “{kept[3][:120]}” [{kept[1]}]."] if kept else []))


def seed_ai(app):
    """Settings, Apps (machine/ai_access.py): Claude connected through the official app for Work with Read & edit, ChatGPT for
    Work with Read (each signed in twice, shown once), and a key
    for a script that only reads, with a few calls each and one refused; Claude read the brief and the learnings, and
    saved a fact and a rule that waits in Learning. Writes only through ai_access."""
    from machine import ai_access
    from machine import todo_states
    now = dt.datetime.now(dt.timezone.utc)
    with app.store.connect() as db:
        if ai_access.connections(db):
            return
        def sign_in(kind, name, level, area):  # each sign-in through the official app registers anew
            back = ai_access.OFFICIAL_CALLBACK + kind
            client = ai_access.register(db, {'redirect_uris': [back], 'client_name': name})
            req = {'client_id': client['client_id'], 'redirect_uri': back, 'name': name, 'challenge': 'x' * 43, 'state': ''}
            ai_access.approve(db, req, level, area, '30d', 'http://127.0.0.1')
            return db.execute('SELECT id FROM ai_connections WHERE client_id=?', (client['client_id'],)).fetchone()[0]
        # Signed in twice each: the later sign-in replaces the earlier one, so each shows once (ai_access.fold)
        sign_in('chatgpt', 'ChatGPT', 'read', 'both')
        chatgpt = sign_in('chatgpt', 'ChatGPT', 'read', 'work')
        sign_in('claude', 'Claude', 'draft', 'work')
        cid = sign_in('claude', 'Claude', 'draft', 'work')
        ai_access.change(db, cid, messages=True, send_when_asked=True)
        key = ai_access.new_key(db, 'Morning script', 'read', 'both', '7d')['id']
        lines = [(cid, 26, 'brief', 'ok', ''), (cid, 25.5, 'get_learnings', 'ok', '8 learnings'),
                 (cid, 25, 'list_todos', 'ok', '6 to-dos'), (cid, 24, 'search_graph', 'ok', '2 found'),
                 (cid, 20, 'get_todo', 'ok', '“Send the renewal quote”'),
                 (cid, 15, 'create_draft', 'ok', 'To buyer@client.example: “Renewal quote”'),
                 (chatgpt, 30, 'list_promises', 'ok', '4 promises'), (key, 14, 'list_todos', 'ok', '9 to-dos'), (key, 13, 'create_todo', 'refused', 'Refused: this connection can only read')]
        # A to-do read links to it in Activity (ai_activity.todo_id): the newest open one here
        todo = (db.execute(f"SELECT id FROM suggestions WHERE status IN {todo_states.sql(todo_states.PENDING, todo_states.ACCEPTED, todo_states.PREPARED)} ORDER BY created_at DESC LIMIT 1").fetchone() or [None])[0]
        lines.append((chatgpt, 29, 'get_todo', 'ok', ''))
        for connection, hours, tool, outcome, detail in lines:
            read = todo if tool == 'get_todo' else None
            ai_access.log(db, connection, tool, outcome, detail, at=now - dt.timedelta(hours=hours), todo=read)
        ai_access.used(db, cid, at=now - dt.timedelta(minutes=12))
        ai_access.used(db, key, at=now - dt.timedelta(hours=13))
        ai_access.used(db, chatgpt, at=now - dt.timedelta(hours=30))
        claude = dict(db.execute('SELECT * FROM ai_connections WHERE id=?', (cid,)).fetchone())
        people = [r['node_id'] for r in db.execute('SELECT node_id FROM person_summaries ORDER BY node_id')]
    # Its Graph changes, each with Undo in Activity: through the same tools an AI calls, on a Work person it may see
    for node in people:
        try:
            changes = [app.ai_tool(claude, 'save_fact', {'id': node, 'text': 'Prefers a call over email for contract questions',
                                                         'kind': 'preference'}),
                       app.ai_tool(claude, 'add_summary_line', {'id': node, 'text': 'Asked for the renewal terms before the board meeting'})]
        except ValueError:
            continue
        with app.store.connect() as db:
            for (_, said, write), (tool, minutes) in zip(changes, (('save_fact', 9), ('add_summary_line', 8))):
                ai_access.log(db, cid, tool, 'ok', said, at=now - dt.timedelta(minutes=minutes), write=write)
        # Then Messages on: a read, logged by count and thread, and a change that waits for the owner's OK
        with app.store.connect() as db:
            ai_access.change(db, cid, messages=True, at=now - dt.timedelta(minutes=7))
            ai_access.log(db, cid, 'read_thread', 'ok', '3 messages read, from “Renewal quote”', at=now - dt.timedelta(minutes=6))
        try:
            _, said, write = app.ai_tool({**claude, 'messages': 1}, 'save_fact', {'id': node, 'text': 'Wants the renewal signed before March'})
        except ValueError:
            break
        with app.store.connect() as db:
            ai_access.log(db, cid, 'save_fact', 'ok', said, at=now - dt.timedelta(minutes=5), write=write)
        break
    # What it learned in the chat (save_learning): a fact goes in with Undo; a rule waits in Learning for Approve
    for kind, text, minutes in (('fact', 'Renewals go out in the first week of the quarter', 4), ('rule', 'Always copy the account manager on renewal emails', 3)):
        try:
            _, said, write = app.ai_tool(claude, 'save_learning', {'kind': kind, 'text': text})
        except ValueError:
            break
        with app.store.connect() as db:
            ai_access.log(db, cid, 'save_learning', 'ok', said, at=now - dt.timedelta(minutes=minutes), write=write)


def seed_transcript(app):
    """The Machine's own notes in the Calendar: the latest past meeting with guests has a long made-up transcript
    (2h 15m), and The Machine writes its notes of it with the stand-in model."""
    import assistant
    now = dt.datetime.now(dt.timezone.utc)
    with app.store.connect() as db:
        rows = db.execute("SELECT id,title,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 AND occurred_at<? "
                          "ORDER BY occurred_at DESC LIMIT 40", (now.isoformat(),)).fetchall()
    for r in rows:
        m = json.loads(r['metadata'] or '{}')
        guests = [g for g in m.get('attendees') or [] if isinstance(g, dict) and not g.get('self')]
        if len(guests) >= 1 and not m.get('all_day'):
            break
    else:
        return
    names = ['Alex Morgan'] + [str(g.get('displayName') or g.get('email', '').split('@')[0].replace('.', ' ').title()) for g in guests[:2]]
    # a meeting as people talk: each line its own words, each speaker in turn, a few to some 20 seconds apart
    topics = [['the pilot has been live for two weeks', 'eleven of the fifteen use it every day', 'the rest are on leave until Monday',
               'the daily summary is what people open first', 'nobody asked for the old report again'],
              ['shared inboxes still send double reminders', 'support wants one reminder per thread', 'sales is fine with two',
               'the reminder could go to whoever replied last', 'we test that on the support inbox first'],
              ['the second team is twelve people', 'they start after the pilot review', 'their manager wants a short demo',
               'training takes about an hour', 'the 15th works for their calendar'],
              ['the larger plan is priced per seat', 'finance wants a yearly invoice', 'a quote by Wednesday is enough',
               'the pilot seats move over as they are', 'nothing changes for the first team'],
              ['IT sent the security questions on Monday', 'most of them are about where data is stored',
               'the data stays on their own machines', 'we answer the list by Thursday', 'IT wants a call if anything is unclear'],
              ['the onboarding checklist has no owner yet', 'support can own the first week', 'after that it moves to the team lead',
               'the checklist lives in the shared drive', 'we review it after the first month'],
              ['the go-live is the 15th', 'the rollout plan comes by Friday', 'a check-in two weeks after go-live',
               'questions go to the shared channel', 'the pilot review is the week before']]
    leads = ['', 'I think ', 'From our side, ', 'Just to check, ', 'If I remember right, ', 'For the record, ', 'To be fair, ', 'Right, so ']
    ends = ['.', ', does that work?', ', I can follow up on it.', ', that was the feedback last week.', ', we should decide today.', ', agreed.']
    lines, at, k = [], 0, 0
    while at < 8070:  # until 2:14:30, the closing line
        said = topics[min(at // 1200, len(topics) - 1)]
        point, end, lead = said[k % len(said)], ends[k // len(said) % len(ends)], leads[k // (len(said) * len(ends)) % len(leads)]
        line = lead + point + end
        lines.append(f'[{at // 3600}:{at % 3600 // 60:02d}:{at % 60:02d}] {names[k % len(names)]}: {line[0].upper()}{line[1:]}')
        at, k = at + 4 + k * 7 % 17, k + 1
    lines.append(f'[2:14:30] {names[0]}: So we go live on the 15th, and I send the rollout plan by Friday.')
    app.meeting_notes({'event_id': r['id'], 'field': 'transcript', 'text': '\n'.join(lines)}, True)
    from machine.briefings import writer as meeting_writer
    with app.store.connect() as db:  # The Machine's own notes of it, written at once (no wait for the rest of the record)
        meeting_writer.start(db, r['id'], assistant.now())
    app.meeting_write_kick()
    print(f"sandbox: a 2h 15m transcript on \"{r['title']}\" ({r['occurred_at'][:16]})", flush=True)


def fake_notes(config, prompt):
    """The meeting notes' stand-in model: a few seconds per turn (so the dialog shows Writing notes…), then made-up notes
    in the JSON the prompt asks for (a mismatch only with a file to check against). No model runs."""
    import re
    time.sleep(4)
    if 'This is part' in prompt:
        part = re.search(r'This is part (\d+) of (\d+)', prompt)
        return f'- Part {part[1]}: went through what is open and what comes next.'
    title = re.search(r'^Meeting: (.+?), \d{4}-', prompt, re.M)
    file = re.search(r'<file id="(D\d+)"', prompt)
    return json.dumps({'summary': f"{title[1] if title else 'The meeting'}: the team went through the pilot, the rollout and pricing, and agreed on a go-live date.",
                       'decisions': ['Go live on the 15th', 'Start the rollout with the second team'],
                       'actions': [{'who': 'Alex Morgan', 'what': 'send the rollout plan', 'due': 'Friday'},
                                   {'who': 'Unassigned', 'what': 'answer the security questions from IT', 'due': 'Thursday'}],
                       'checks': [{'text': 'The call put the second team at twelve people; the plan says ten.', 'file': file[1]}] if file else []})


def fake_summary(config, prompt):
    """Person summaries' stand-in model (machine/people/person_summary.py): lines about substance, never what the page shows already
    (role, organization, how often you talk), each citing the evidence it was given. Organizations by their display name
    from the fixture. No model runs. Its lines pass the check (person_summary.check_prompt) as written."""
    if '\nLines:\n' in prompt:
        return json.dumps({'lines': [{'id': x['id'], 'ok': True} for x in json.loads(prompt.split('\nLines:\n', 1)[1])]})
    import re
    people = json.loads(prompt.split('\nPeople:\n', 1)[1])
    fixture = json.loads((HERE / 'fixture.json').read_text())
    names = {c['domain']: c['name'] for c in fixture['companies']}
    persons = {x['name'] for x in fixture['people']} | {p.get('name') for p in people}  # a chat's title is a name, not what it was about
    out = []
    for p in people:
        signals, promises, facts = p.get('signals') or [], p.get('open_promises') or [], p.get('facts') or []
        org = names.get(p['node_id'].rpartition('@')[2]) or p.get('organization')
        title = lambda m: re.sub(r'^(Re: )+', '', (m.get('title') or 'a message').strip()).rstrip('.')[:100]
        stop = lambda text: text if text[-1] in '?!' else text + '.'
        lines = []
        signals = [s for s in signals if title(s) not in persons]
        if signals:
            first, latest = signals[0], signals[-1]  # as graph.person_evidence gives them: the oldest first
            lines.append({'kind': 'who', 'text': stop(f"You first worked together on {title(first)}"), 'sources': [first['id']] + [f['id'] for f in facts[:1]]})
            if title(latest) != title(first):
                lines.append({'kind': 'now', 'text': stop(f"Latest with {org}: {title(latest)}" if org else f"Latest: {title(latest)}"), 'sources': [latest['id']]})
        for promise in promises[:2]:
            who = 'You promised' if promise['who_promised'] == 'the owner' else 'They promised'
            lines.append({'kind': 'open', 'text': f"{who}: {promise['what'][:140]}", 'sources': [promise['id']]})
        out.append({'node_id': p['node_id'], 'lines': lines})
    return json.dumps({'people': out})


def seed_summaries(app):
    """The person summaries on top of their pages, written once by the stand-in for everyone with real activity."""
    from machine.people import person_summary
    with app.store.connect() as db:
        people = person_summary.due(db, limit=40)
    if people:
        written = app.summary_run(people)
        print(f'sandbox: {written} person summaries', flush=True)


def seed_export(app):
    """Settings, Export: openssl can't start here (guard.py), so the export writes a made-up file with a manifest of the
    sandbox's own counts. Import works as on a Machine up to the passphrase, which no made-up file opens."""
    from machine.export import moving
    from machine import table_names
    from machine.export import inventory

    def made_up(config_path, out_dir, passphrase=None, keys=False, source='local', **_):
        tables = {}
        with app.store.connect() as db:
            for table, _virtual in inventory.tables(db):
                rows = db.execute(table_names.sql(db, 'SELECT COUNT(*) FROM {table}', table)).fetchone()[0]
                tables[f'events.sqlite/{table}'] = {'part': inventory.part_of(table), 'rows': rows}
        out = Path(out_dir)
        out.mkdir(mode=0o700, parents=True, exist_ok=True)
        path = out / 'the-machine-export-sandbox.tar.gz.enc'
        path.write_bytes(os.urandom(256 * 1024))
        manifest = {'created_at': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), 'includes_keys': bool(keys),
                    'parts': moving.parts({'config/config.json': {'bytes': 2048}}, tables),
                    'not_exported': moving.not_exported(app.config, bool(keys), [])}
        return path, ({**manifest, 'code': moving.new_code()} if passphrase is None else manifest)
    seams.replace_everywhere(moving, 'export', made_up)


def proxy(public_port, app_port, config):
    """Signs each request in as the owner on the dashboard's own host (what Tailscale Serve does for real)."""
    host, owner = config['dashboard_host'], config['tailscale_owner']

    class Handler(http.server.BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'

        def log_message(self, *_):
            pass

        def forward(self):
            length = int(self.headers.get('Content-Length') or 0)
            body = self.rfile.read(length) if length else None
            headers = {k: v for k, v in self.headers.items() if k.lower() not in ('host', 'origin', 'tailscale-user-login', 'x-tailnet-client',
                                                                                    'x-forwarded-for', 'authorization', 'connection')}
            # Serve's proxy also names the browser's address, as here: one on this computer
            headers.update({'Host': host, 'Tailscale-User-Login': owner, 'X-Forwarded-For': self.client_address[0]})
            if self.command == 'POST':
                headers['Origin'] = 'https://' + host
            connection = http.client.HTTPConnection('127.0.0.1', app_port, timeout=120)
            try:
                connection.request(self.command, self.path, body=body, headers=headers)
                response = connection.getresponse()
                data = response.read()
            except OSError:
                data, response = b'{"error":"The sandbox app is not answering"}', None
            self.send_response(response.status if response else 502)
            for k, v in (response.getheaders() if response else [('Content-Type', 'application/json')]):
                if k.lower() not in ('content-length', 'connection', 'transfer-encoding'):
                    self.send_header(k, v)
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            connection.close()

        do_GET = do_POST = do_HEAD = forward

    server = http.server.ThreadingHTTPServer(('127.0.0.1', public_port), Handler)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def coming(question, today=None):
    """A request with its fixture's date (due, start) on the next such weekday, so none asks about a day long gone."""
    today, out = today or dt.date.today(), dict(question)
    for key in ('due', 'start'):
        if out.get(key):
            day = dt.date.fromisoformat(out[key][:10])
            out[key] = (today + dt.timedelta(days=(day - today).days % 7 or 7)).isoformat() + out[key][10:]
    return out


def seed_network(app, net, fixture):
    """What the Network had waiting: teammates' questions and requests, a seat request, and an answered question of the owner's."""
    groups_ids = {'work': fixture['network']['work']['id'], 'family': fixture['network']['family']['id']}
    names = {m['member_id']: m['name'] for g in ('work', 'family') for m in fixture['network'][g]['team']}
    asks = [{'id': a['id'], 'kind': a['kind'], 'fleet_id': groups_ids[a['fleet']], 'from': a['from'], 'name': names.get(a['from'], ''),
             'question': coming(a['question'])} for a in fixture['network']['asks'] if a['fleet'] in ('work', 'family') and
            {'work': 'work', 'family': 'family'}[a['fleet']] in net.groups]
    notices = [n for n in net.notices.values() if n['fleet'] in net.groups]
    net.queue(asks, notices)
    if 'work' in net.groups:
        for asked in fixture['network']['asked']:
            def ask(asked=asked):
                for _ in range(20):
                    try:
                        app.fleet.directory(refresh=True)
                        return app.fleet.ask(asked['kind'], asked['question'])
                    except Exception:  # the Fleet still starting up
                        time.sleep(0.5)
            threading.Thread(target=ask, daemon=True).start()
        for handed in fixture['network'].get('handed', []):
            def hand(handed=handed):
                card = hashlib.sha256(handed['card'].encode()).hexdigest()[:16]  # as load.py names the card
                for _ in range(20):
                    try:
                        app.fleet.directory(refresh=True)
                        return app.fleet.hand_off(card, app.fleet.ref('work'), handed['to'], handed['title'], handed['summary'], sources=False)
                    except Exception:  # the Fleet still starting up
                        time.sleep(0.5)
            threading.Thread(target=hand, daemon=True).start()
        threading.Thread(target=seed_brief, args=(app, fixture), daemon=True).start()
        threading.Thread(target=seed_graph, args=(app,), daemon=True).start()


def seed_graph(app):
    """The Shared Graph (machine/shared_graph/core.py): this Machine, the Fleet's owner, confirms Priya's and Tomasz's Machines as it
    would on its owner's OK, so their Machines get its graph key and share theirs. Its own sharing starts in a day."""
    for _ in range(40):
        try:
            app.fleet.directory(refresh=True)
            app.fleet.shared_round()
            app.fleet.directory(refresh=True)
            app.fleet.graph_round(force=True)
            prompts = [p for p in app.fleet._prompts() if p['kind'] == 'member']
            if prompts:
                for p in prompts:
                    app.fleet.share_ok(p['id'], 'yes')
                app.fleet.directory(refresh=True)
                app.fleet.graph_round(force=True)
                app.fleet.graph_fetch()
                return
        except Exception as error:  # noqa: BLE001 - the Fleet still starting up
            print('sandbox graph seed waiting:', type(error).__name__, error, file=sys.stderr, flush=True)
        time.sleep(0.5)


def seed_brief(app, fixture):
    """This morning's team brief: this Machine's own facts from the sandbox mail, and two teammates' answers made of the
    fixture's companies (a customer waiting on one of them, one you both write to, a shared meeting, one gone quiet)."""
    from machine.fleet import core as fleet
    for _ in range(20):
        try:
            app.fleet.directory(refresh=True)
            refs = app.fleet.work_fleets()
            break
        except Exception:  # the Fleet still starting up
            time.sleep(0.5)
    else:
        return
    today = dt.date.today()
    ago = lambda days: (today - dt.timedelta(days=days)).isoformat()
    company = lambda n: {'org': fixture['companies'][n]['name'], 'domain': fixture['companies'][n]['domain']}
    team = [m['name'] for m in fixture['network']['work']['team'] if m['machine']]
    for ref in refs:
        since = ago(1)
        with app.fleet.connect() as db:
            own = app.fleet.compute(db, 'brief', {'since': since}, False, ref)
        touched = own['touched'][:1] or [{**company(0), 'count': 3, 'last': ago(1)}]
        first = {'touched': [{**t, 'count': 2, 'last': ago(2)} for t in touched] + [{**company(2), 'count': 4, 'last': ago(1)}],
                 'quiet': [], 'replied': [], 'meetings': [{**company(6), 'day': (today + dt.timedelta(days=1)).isoformat(), 'key': 'b' * 64}],
                 'unanswered': [{**company(3), 'key': 'c' * 64, 'at': ago(3)}, {**company(3), 'key': 'd' * 64, 'at': ago(2)}]}
        second = {'touched': [{**company(2), 'count': 1, 'last': ago(4)}], 'replied': [],
                  'quiet': [{**company(7), 'last': ago(40), 'known': 'customer'}], 'unanswered': [{**company(5), 'key': 'e' * 64, 'at': ago(4), 'known': 'customer'}],
                  'meetings': [{**company(6), 'day': (today + dt.timedelta(days=1)).isoformat(), 'key': 'f' * 64}]}
        view = fleet.assemble_brief(own, [(team[0], fleet.clean_brief(first)), (team[1], fleet.clean_brief(second))])
        view.update(period=today.isoformat(), every='day', since=since, fleet=ref, fleet_name=fixture['network']['work']['name'], asked=2, missing=[], declined=[])
        stamp = dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
        with app.fleet.connect() as db:
            db.execute('INSERT OR REPLACE INTO fleet_briefs(fleet,period,every,view,answers,built_at,told_at) VALUES(?,?,?,?,?,?,?)',
                       (ref, today.isoformat(), 'day', json.dumps(view), 2, stamp, stamp))
        app.fleet.brief_todos_sync(ref, force=True)  # told: its lines are to-dos (machine/fleet/brief_todos.py)


def main():
    from machine.store.done_tally import VARIANTS

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--state', default='busy', help='one or more of ' + ', '.join(load.STATES) + ' (comma separated)')
    parser.add_argument('--port', type=int, default=8870, help='the dashboard port; the Network uses port+1 and the app port+2')
    parser.add_argument('--dir', help='where the sandbox install goes (emptied first)')
    parser.add_argument('--cheer', choices=[name for name, _ in VARIANTS], help='play this daily celebration when the next to-do is marked done')
    parser.add_argument('--reply-demo', action='store_true', help='add a sample Telegram to-do: reply “Yes, the sample worked.” to finish it')
    args = parser.parse_args()
    states = load.parse_states(args.state)
    for port in (args.port, args.port + 1, args.port + 2):
        with socket.socket() as probe:
            if probe.connect_ex(('127.0.0.1', port)) == 0:
                raise SystemExit(f'port {port} is in use (another sandbox?); pick another with --port')
    directory = Path(args.dir or f'/tmp/machine-sandbox-{args.port}')
    config, config_path = load.load(directory, states, port=args.port + 2, network_port=args.port + 1)
    if 'fresh' not in states:
        load.load_openclaw_jobs(config)  # served only: an export would take OpenClaw's file as data
    import stub_network as network
    guard.install()  # from here on: nothing but 127.0.0.1, no programs
    import assistant
    sent = Sent(directory / 'sent.jsonl')
    app = assistant.App(config, config_path)
    quiet_workers(app, sent)
    if args.reply_demo:
        seed_reply(app)
    seed_model(app)
    app.help_model = fake_help
    app.ask_model = fake_ask
    app.describe_model = fake_describe
    app.notes_model = fake_notes
    app.summary_model = fake_summary
    seed_transcript(app)
    seed_summaries(app)
    seed_export(app)
    seed_ai(app)
    if os.environ.get('SANDBOX_MODEL'):  # http://127.0.0.1:<port>: a small model for Pages' sentences, a prompt in and its reply out
        app.routine_trigger_model = lambda prompt: urllib.request.urlopen(os.environ['SANDBOX_MODEL'], prompt.encode(), timeout=60).read().decode()
    fixture = json.loads((HERE / 'fixture.json').read_text())
    net = None
    if load.groups(states):
        net = network.Network(fixture, load.groups(states), load_secret(config, 'fleet'))
        network.serve(net, args.port + 1)
    proxy(args.port, args.port + 2, config)
    if net and app.fleet:
        seed_network(app, net, fixture)
    if args.cheer:
        read_tally = app.store.done_tally
        at = read_tally()['today'] + 1

        def preview_tally():
            return {**read_tally(), 'cheer': {'at': at, 'variant': args.cheer}}

        app.store.done_tally = preview_tally
    print(f"sandbox ({','.join(sorted(states))}) on http://127.0.0.1:{args.port}  data: {directory}  sends: {directory / 'sent.jsonl'}", flush=True)
    app.serve()


def load_secret(config, name):
    return Path(config['credentials'][name]).read_text().strip()


if __name__ == '__main__':
    main()
