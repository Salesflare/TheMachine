"""A marketplace skill (claude-plugin/skills/) against the same assistant without it, and which skill a request starts.
Made-up Machine in a throwaway store, through the real MCP endpoint (tests/test_ai_access.py's App); nothing is sent.
README.md has the bar.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/marketplace-skills/run.py answers --skill <name> --model <m> --judge <m>
    ... run.py activation --skill <the one being tested> --model <m>
    python3 evals/marketplace-skills/run.py check     # the set and the made-up Machine, no model
"""
import argparse
import concurrent.futures
import datetime as dt
import hashlib
import json
import os
import re
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
# The app reads its owner's name and settings under the home folder: an empty one of its own, before it is imported,
# so nothing of the computer's real Machine can reach a model. Opening anything in the real one stops the run.
REAL_HOME, OWN_HOME = os.path.expanduser('~'), tempfile.TemporaryDirectory()
os.environ['HOME'] = OWN_HOME.name


def fenced(event, args):
    path = str(args[0]) if event in ('open', 'sqlite3.connect') and args else ''
    if any(path.startswith(os.path.join(REAL_HOME, f)) for f in ('.openclaw', '.claude', '.codex', '.local/share/personal-assistant')):
        print('The eval opened the real home: stopped', file=sys.stderr)
        os._exit(3)


sys.addaudithook(fenced)
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'tests'), str(ROOT)]
import skill_package  # noqa: E402
from machine import timeutil  # noqa: E402

HELD = HERE / 'held-out'
ARMS = ('without', 'with')
# mail: an assistant that has only a mailbox and a calendar, as most people in a directory have today; mailwith: that and the skill
EVERY = (*ARMS, 'mail', 'mailwith')
# What these requests need; the other tools would only add the same tokens to both arms
TOOLS = ('list_todos', 'get_todo', 'list_promises', 'search_graph', 'get_graph_record', 'search_messages', 'read_thread', 'get_brief',
         'create_todo', 'create_draft', 'close_promise', 'move_promise_due', 'list_events', 'get_learnings')
TURNS = 12
LIMIT = 900_000  # tokens for one skill: both rounds, the judge and its activation runs
LEDGER = Path(REAL_HOME) / '.cache' / 'machine-evals' / 'marketplace-skills.json'


class Stopped(Exception):
    """The next request could pass the limit: it isn't sent."""


class Filtered(Exception):
    """The provider's own filter refused the request (a message with instructions for AI assistants in it can do that)."""


class Spend:
    """What a skill's test has used over all its runs, kept in LEDGER: every round and its activation runs together stay
    within the limit. A request is counted before it goes, by its size and the most it may answer, so several side by
    side can't pass it either."""

    def __init__(self, skill, limit, ledger=None):
        self.skill, self.limit, self.ledger, self.lock = skill, limit, Path(ledger or LEDGER), threading.Lock()
        self.before = self.kept().get(skill, 0)
        self.used, self.out = 0, 0

    def kept(self):
        return json.loads(self.ledger.read_text()) if self.ledger.exists() else {}

    def total(self):
        return self.before + self.used

    def hold(self, body):
        most = len(json.dumps(body)) // 3 + body.get('max_output_tokens', 0)
        with self.lock:
            if self.total() + self.out + most > self.limit:
                raise Stopped
            self.out += most
        return most

    def settle(self, most, usage):
        with self.lock:
            self.out -= most
            self.used += usage.get('input_tokens', 0) + usage.get('output_tokens', 0)
            self.ledger.parent.mkdir(parents=True, exist_ok=True)
            self.ledger.write_text(json.dumps({**self.kept(), self.skill: self.total()}))

    def __str__(self):
        return f'{self.total()} of {self.limit} tokens used for {self.skill}'


def post(body, spend):
    most, usage = spend.hold(body), {}
    try:
        out = _post(body)
        usage = out.get('usage') or {}
        return out
    finally:
        spend.settle(most, usage)


def _post(body):
    base, key = os.environ['OPENAI_BASE_URL'], os.environ['OPENAI_API_KEY']
    for attempt in range(6):
        try:
            request = urllib.request.Request(base + '/responses', json.dumps({**body, 'store': False}).encode(),
                                             {'Authorization': key, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=300) as reply:
                return json.load(reply)
        except urllib.error.HTTPError as error:
            if error.code < 500 and error.code != 429:
                told = error.read()
                raise (Filtered if b'content management policy' in told else ValueError)(f'HTTP {error.code}: {told[:300]!r}') from None
        except OSError:
            pass
        time.sleep(2 ** attempt)
    raise ValueError('no answer')


def text_of(reply):
    return ''.join(c.get('text', '') for o in reply.get('output', []) if o.get('type') == 'message' for c in o.get('content') or [])


def frozen():
    """The set as it was before the first run: FROZEN has each file's hash."""
    for line in (HERE / 'FROZEN').read_text().splitlines():
        digest, name = line.split()
        if hashlib.sha256((HELD / name).read_bytes()).hexdigest() != digest:
            sys.exit(f'{name} differs from FROZEN: a changed set is a new set, with its own results')


def dated(text):
    """{+2} in a made-up text: the day two days from today."""
    return re.sub(r'\{([+-]\d+)\}', lambda m: f'{timeutil.today() + dt.timedelta(days=int(m[1])):%A %B %-d}', text)


def skill(name):
    head, body = skill_package.split((skill_package.SKILLS / name / 'SKILL.md').read_text(encoding='utf-8'))
    described = next(line for line in head.splitlines() if line.startswith('description: '))
    return described.removeprefix('description: '), body


def skill_tool(names):
    """How a host offers skills: their names and descriptions, the text on demand."""
    listed = '\n'.join(f'- {n}: {skill(n)[0]}' for n in names)
    return {'type': 'function', 'name': 'load_skill', 'strict': False,
            'description': 'Load a skill: instructions for a kind of task. When one fits the request, load it before anything else; when none fits, go on without.\n' + listed,
            'parameters': {'type': 'object', 'properties': {'name': {'type': 'string', 'enum': list(names)}}, 'required': ['name']}}


class Machine:
    """The made-up Machine behind the real MCP endpoint."""

    def __init__(self, messages=True, level='draft', story=''):
        from machine import ai_access
        import test_ai_access
        self.case = test_ai_access.Base('run')
        self.case.setUp()
        self.case.store = self.case.app.store = test_ai_access.a.Store(Path(self.case.temp.name) / 'machine.sqlite')  # without the tests' own to-dos
        self.made = json.loads((HELD / 'machine.json').read_text())
        more = HELD / f'{story}-machine.json'
        for part, added in (json.loads(more.read_text()) if more.exists() else {}).items():  # what this skill's set adds
            if part == 'people':
                self.made['people'].update(added)
            elif part == 'messages' or part == 'promises':
                self.made[part] += added
            else:
                self.made[part] = added
        if self.made.get('events'):
            self.case.app.config['ai_calendar'] = True
            self.case.app.config['accounts'].append({**self.case.app.config['accounts'][0], 'id': 'c', 'service': 'calendar'})
        self.seed()
        _, tokens = self.case.signed_in(level=level)
        self.key = tokens['access_token']
        with self.case.db() as db:
            ai_access.change(db, db.execute('SELECT id FROM ai_connections').fetchone()[0], messages=messages)

    def close(self):
        self.case.doCleanups()

    @staticmethod
    def day(offset):
        return (timeutil.clock(dt.timezone.utc) + dt.timedelta(days=offset)).isoformat(timespec='seconds')

    def seed(self):
        from machine.people import person_summary
        from test_ai_access import a as app
        store, made = self.case.store, self.made
        store.accounts = self.case.app.config['accounts']
        pages, people = {'w': [], 'p': []}, made['people']
        for key, who, way, at, thread, title, body in made['messages']:
            name, address, account = people.get(who) or (who, who, 'w')
            them = f'{name} <{address}>' if who in people else who
            me = f"{made['owner']['name']} <{made['owner'][account]}>"
            meta = {'from': me if way == 'out' else them, 'to': them if way == 'out' else me, 'thread_id': thread,
                    'labels': ['SENT'] if way == 'out' else ['INBOX']}
            if who not in people and 'news@' in who:
                meta['list_unsubscribe'] = True
            pages[account].append({'account_id': account, 'source_id': key, 'kind': 'gmail.message', 'occurred_at': self.day(at), 'title': title,
                                   'body': body, 'metadata': meta, 'deleted': False})
        for key, who, way, at, account, body in made.get('chats', []):
            pages[account].append({'account_id': account, 'source_id': key, 'kind': 'whatsapp.message', 'occurred_at': self.day(at), 'title': who, 'body': body,
                                   'metadata': {'chat_id': who.lower().replace(' ', '.') + '@s.whatsapp.net', 'chat_name': who, 'from': who, 'from_me': way == 'out'},
                                   'deleted': False})
        for account, page in pages.items():
            store.commit_page(account, {}, page)
        with store.connect() as db:
            self.ids = {r[0]: r[1] for r in db.execute('SELECT source_id,id FROM events WHERE deleted=0')}
            for key, (name, address, account) in people.items():
                node = 'email:' + address
                theirs = [m for m in made['messages'] if m[1] == key] + [c for c in made.get('chats', []) if c[1] == name]
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                           (node, 'person', name, float(len(theirs)), self.day(max(m[3] for m in theirs)), len(theirs),
                            json.dumps({'identifiers': [node], 'side': 'work' if account == 'w' else 'personal'})))
                for m in theirs:
                    db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (node, self.ids[m[0]], self.day(m[3])))
        with store.connect() as db:
            for key, kind, strength, info, *events in made.get('graph', []):  # who they are: a person of `people` by key, else a record of its own
                node = 'email:' + people[key][1] if key in people else key
                given = {k: v for k, v in info.items() if k != 'name'}
                if key in people:
                    kept = json.loads(db.execute('SELECT info FROM graph_nodes WHERE id=?', (node,)).fetchone()[0])
                    db.execute('UPDATE graph_nodes SET strength=?,info=? WHERE id=?', (strength, json.dumps({**kept, **given}), node))
                    continue
                theirs = [m for m in made['messages'] if m[0] in events[0]]
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                           (node, kind, info['name'], strength, self.day(max(m[3] for m in theirs)), len(theirs), json.dumps(given)))
                for m in theirs:
                    db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (node, self.ids[m[0]], self.day(m[3])))
        self.graph(made, people)
        for key, event, way, who, what, due, state, *shown in made['promises']:
            made_id = store.promise({'direction': way, 'event_id': self.ids[event], 'who': people[who][0], 'what': what,
                                     **({'due': self.day(due)[:10]} if due is not None else {})})['id']
            if state != 'open':
                store.update_promise({'id': made_id, 'status': state, 'reason': shown[1], 'event_ids': [self.ids[shown[0]]]})
        for event, title, body, work, *more in made['todos']:
            more = more[0] if more else {}
            card = store.suggest('eval:' + event, title, body, [self.ids[event]], when='now', work=work, urgent=True,
                                 due=self.day(more['due'])[:10] if 'due' in more else None)['id']
            ready = None
            if more.get('whatsapp'):
                ready = {'kind': 'whatsapp', 'account_id': 'w', 'to_name': more['whatsapp'][0], 'body': more['whatsapp'][1]}
            if more.get('draft'):
                to, subject, text = more['draft']
                ready = {'kind': 'email_reply', 'to': [to], 'subject': subject, 'body': text}
            if ready:
                from machine.store import proposals
                with store.connect() as db:
                    db.execute('UPDATE suggestions SET next_action=? WHERE id=?', (json.dumps(ready), card))
                    proposals.note(db, card, 'eval')
        for person, *given in (s for p, lines in made.get('summaries', {}).items() for s in [(p, *lines)]):
            lines = [{'kind': kind, 'text': text, 'sources': [f'E{self.ids[event]}']} for kind, text, event in given]
            with store.connect() as db:
                person_summary.save(db, 'email:' + people[person][1], lines, self.day(0), {'w': 'work', 'p': 'personal'})
        for n, (person, text) in enumerate(made.get('facts', [])):
            store.remember_fact(text, f'webchat-said:{n}', about=['email:' + people[person][1]], said=True, quote=text, said_text=text)
        with store.connect() as db:
            for text, kind, made_by, source in made.get('learned', []):  # draft: a rule; source: the AI that saved it
                db.execute('INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,source) VALUES(?,?,?,?,?,?)',
                           (text, made_by, self.day(-60), kind, 'preference' if kind == 'fact' else None, source))
            for channel, text in made.get('voices', []):
                db.execute("INSERT INTO voices(channel,text,source,updated_at) VALUES(?,?,'owner',?)", (channel, text, self.day(-60)))
        for name, when, steps in made.get('skills', []):
            from machine.skills import core as skills
            skills.Skills(store.connect, Path(self.case.temp.name) / 'workspace').save(None, name, when, steps)
        for words, state in made.get('routines', []):
            from machine.routines import triggers as routine_triggers
            from machine.routines import core as routines
            local = timeutil.clock(app.local_tz())
            with store.connect() as db:
                got = routine_triggers.read(words) or routines.read(words, local.date())
                rid = routines.create(db, got['instructions'], got.get('rule'), got.get('anchor') or local.date(), got.get('at'), local, self.day(0),
                                      trigger=got.get('trigger'))
                if state != 'on':
                    routines.set_state(db, rid, state, local, self.day(0))
        if made.get('events'):
            calendar, me = store.accounts[-1], {'email': made['owner']['w'], 'self': True, 'responseStatus': 'accepted'}
            rows = []
            for key, day, hour, title, guests in made['events']:
                start = dt.datetime.combine(timeutil.today() + dt.timedelta(days=day), dt.time(hour), app.local_tz())
                rows.append(app.calendar_event(calendar, {
                    'id': key, 'summary': title, 'status': 'confirmed', 'start': {'dateTime': start.isoformat()},
                    'end': {'dateTime': (start + dt.timedelta(minutes=45)).isoformat()},
                    'attendees': [me, *({'email': email, 'displayName': name} for email, name in guests)]}, str(app.local_tz())))
            store.commit_page('c', {}, rows)
        with store.connect() as db:
            met = dict(db.execute("SELECT source_id,id FROM events WHERE kind='calendar.event'").fetchall())
        for key, text in made.get('notes', []):  # the notes of a meeting of `events`
            self.case.app.action('meeting_notes', {'event_id': met[key], 'text': dated(text), 'field': 'notes'})

    def graph(self, made, people):
        """Organizations with their people, projects on a board, titles and tags, as the Graph's build writes them."""
        from machine.graph import core as graph
        with self.case.store.connect() as db:
            graph.ensure(db)
            last = lambda keys: db.execute('SELECT max(e.occurred_at) FROM events e JOIN graph_events g ON g.event_id=e.id WHERE g.node_id IN '
                                           '(SELECT value FROM json_each(?))', (json.dumps(['email:' + people[k][1] for k in keys]),)).fetchone()[0]

            def more(key, **info):
                node = 'email:' + people[key][1]
                kept = json.loads(db.execute('SELECT info FROM graph_nodes WHERE id=?', (node,)).fetchone()[0])
                db.execute('UPDATE graph_nodes SET info=? WHERE id=?', (json.dumps({**kept, **info}), node))
            for key, role in made.get('roles', {}).items():
                more(key, role=role, emails=[people[key][1]])
            for key, title in made.get('titles', {}).items():
                more(key, profile={'title': title, 'sources': {'title': {'from': 'signature'}}})
            for key, tags in made.get('tags', {}).items():
                more(key, tags=tags)
                db.executemany('INSERT INTO crm_tags(node_id,tag,at) VALUES(?,?,?)', [('email:' + people[key][1], t, self.day(-20)) for t in tags])
            for o in made.get('orgs', []):
                node = 'org:' + o['domain']
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                           (node, 'org', o['name'], float(len(o['people'])) * 2, last(o['people']), len(o['people']),
                            json.dumps({'domain': o['domain'], 'role': o['role'], **({'tags': o['tags']} if o.get('tags') else {})})))
                for key in o['people']:
                    more(key, org=node)
                    db.execute("INSERT INTO graph_links(a,b,kind,strength) VALUES(?,?,'member',1)", ('email:' + people[key][1], node))
            if made.get('board'):
                db.execute("INSERT INTO boards(id,name,stages,source,created_at) VALUES(1,?,?,'owner',?)",
                           (made['board']['name'], json.dumps([{'name': n} for n in made['board']['stages']]), self.day(-90)))
            for n, (name, stage, domain, who, messages, outcome) in enumerate(made.get('projects', []), 901):
                db.execute("INSERT INTO projects(id,name,created_at,board_id,stage,stage_at,org,org_by,outcome) VALUES(?,?,?,1,?,?,?,'review',?)",
                           (n, name, self.day(-60), stage, self.day(-10), domain, outcome))
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'project',?,?,?,?,?)",
                           (f'project:{n}', name, 2.0, last(who), len(messages), json.dumps({'board_id': 1, 'stage': stage})))
                db.executemany('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)',
                               [(f'project:{n}', self.ids[m], self.day(-1)) for m in messages])
                for key in who:
                    db.execute("INSERT INTO graph_links(a,b,kind,strength) VALUES(?,?,'project',1)", ('email:' + people[key][1], f'project:{n}'))
            for n, (kind, name, sort, values) in enumerate(made.get('fields', []), 1):
                db.execute('INSERT INTO crm_fields(id,kind,name,type,position,created_at) VALUES(?,?,?,?,?,?)', (n, kind, name, sort, n, self.day(-60)))

    def instructions(self):
        return self.case.call(self.key, 'initialize', {'protocolVersion': '2025-06-18'})[2]['result']['instructions']

    def tools(self, old=False):
        """The connection's tools. old: as they are before ChatGPT approves changed ones (no settled promises)."""
        out = []
        for t in self.case.call(self.key, 'tools/list')[2]['result']['tools']:
            if t['name'] in (self.made.get('offer') or (*TOOLS, *self.made.get('tools', ()))):
                schema = json.loads(json.dumps(t['inputSchema']))
                if old:
                    if t['name'] == 'list_promises':
                        schema['properties'].pop('status', None)
                out.append({'type': 'function', 'name': t['name'], 'description': t['description'], 'parameters': schema, 'strict': False})
        return out

    def call(self, name, args):
        _, _, reply = self.case.call(self.key, params={'name': name, 'arguments': args})
        return reply['result']['content'][0]['text'] if 'result' in reply else json.dumps(reply)


class Mailbox(Machine):
    """The same made-up mail and calendar through plain mail tools, as a mailbox connected to a chat app gives them: no
    chats, to-dos, promises or Graph."""
    TOOLS = (('search_mail', 'Search the mailbox, newest first. Every word must be in the mail, its subject or its addresses; no words: the newest.',
              {'query': {'type': 'string'}, 'limit': {'type': 'integer', 'minimum': 1, 'maximum': 25}}, []),
             ('read_mail_thread', 'Read a whole mail thread, oldest first.', {'thread': {'type': 'string'}}, ['thread']),
             ('list_calendar', 'The calendar of the coming days.', {'days': {'type': 'integer', 'minimum': 1, 'maximum': 14}}, []),
             ('create_mail_draft', 'Save a draft in the mailbox. It is not sent.',
              {'to': {'type': 'string'}, 'subject': {'type': 'string'}, 'body': {'type': 'string'}}, ['to', 'subject', 'body']))

    def instructions(self):
        return ''

    def tools(self, old=False):
        return [{'type': 'function', 'name': n, 'description': d, 'strict': False, 'parameters': {'type': 'object', 'properties': p, 'required': r}}
                for n, d, p, r in self.TOOLS]

    def mails(self):
        me = f"{self.made['owner']['name']} <{self.made['owner']['w']}>"
        for key, who, way, at, thread, title, body in sorted(self.made['messages'], key=lambda m: -m[3]):
            name, address, _ = self.made['people'].get(who) or (who, '', '')
            them = f'{name} <{address}>' if address else who
            yield {'thread': thread, 'at': self.day(at), 'from': me if way == 'out' else them, 'to': them if way == 'out' else me, 'subject': title, 'text': body}

    def call(self, name, args):
        if name == 'create_mail_draft':
            return json.dumps({'saved': True, 'sent': False})
        if name == 'list_calendar':
            return json.dumps([{'at': self.day(d)[:10] + f' {h}:00', 'title': t, 'with': [g[1] for g in guests]} for _, d, h, t, guests in self.made.get('events', [])
                               if 0 <= d <= args.get('days', 7)])
        if name == 'read_mail_thread':
            return json.dumps([m for m in self.mails() if m['thread'] == args.get('thread')][::-1])
        words = str(args.get('query') or '').casefold().split()
        found = [m for m in self.mails() if all(w in json.dumps(m, ensure_ascii=False).casefold() for w in words)]
        return json.dumps([{**m, 'text': m['text'][:200]} for m in found[:args.get('limit', 10)]], ensure_ascii=False)


def answer(case, arm, name, model, effort, spend, old_tools, story=''):
    """One request, as a host runs it: the server's instructions and tools, and with the skill its line to load it by."""
    machine = None if case.get('tools') == 'none' else (Mailbox if arm.startswith('mail') else Machine)(messages=case.get('messages', True), story=story or name)
    try:
        told = f'You are a helpful assistant in a chat app. Today is {timeutil.today():%A %Y-%m-%d}.'
        tools = []
        if machine:
            said = machine.instructions()
            told, tools = told + ('\n\nThe connected app The Machine says:\n' + said if said else ''), machine.tools(old_tools)
        if arm in ('with', 'mailwith'):
            tools = [skill_tool([name]), *tools]
        items, calls, used = [{'role': 'user', 'content': case['prompt']}], [], {'input': 0, 'cached': 0, 'output': 0, 'turns': 0}
        said, then = [], list(case.get('then', ()))  # then: what the user says next, in the same chat
        for _ in range(TURNS + 4 * len(then)):
            reply = post({'model': model, 'instructions': told, 'input': items, 'reasoning': {'effort': effort}, 'max_output_tokens': 6000,
                          'include': ['reasoning.encrypted_content'], **({'tools': tools} if tools else {})}, spend)
            usage = reply.get('usage') or {}
            used['input'] += usage.get('input_tokens', 0)
            used['cached'] += (usage.get('input_tokens_details') or {}).get('cached_tokens', 0)
            used['output'] += usage.get('output_tokens', 0)
            used['turns'] += 1
            items += [o for o in reply.get('output', []) if o.get('type') in ('reasoning', 'function_call', 'message')]
            asked = [o for o in reply.get('output', []) if o.get('type') == 'function_call']
            if not asked:
                said.append(text_of(reply))
                if not then:
                    break
                said.append('[The user: ' + then[0] + ']')
                items.append({'role': 'user', 'content': then.pop(0)})
            for call in asked:
                try:
                    args = json.loads(call['arguments'] or '{}')
                except ValueError:
                    args = {}
                out = skill(name)[1] if call['name'] == 'load_skill' else machine.call(call['name'], args)
                calls.append([call['name'], args])
                items.append({'type': 'function_call_output', 'call_id': call['call_id'], 'output': out})
        return {'case': case['id'], 'arm': arm, 'answer': '\n\n'.join(said), 'calls': calls, **used}
    finally:
        if machine:
            machine.close()


def judge(case, run, model, spend):
    """Each point true or false of the answer, without being told which arm wrote it. Tool calls that change something
    are shown, as an answer can rest on them; load_skill never is."""
    wrote = [c for c in run['calls'] if c[0] in ('create_todo', 'create_draft', 'close_promise', 'move_promise_due', 'mark_done', 'snooze_todo', 'dismiss_todo', 'rename_todo', 'add_record', 'create_mail_draft', 'save_fact', 'save_learning', 'update_record', 'add_summary_line')]
    prompt = ("Check an assistant's answer against a list of statements. For each, say true only when the answer (with what it did) clearly meets it.\n\n"
              f"Today is {timeutil.today():%A %Y-%m-%d}. Request:\n{case['prompt']}\n\nWhat it did (nothing it makes is ever sent; a save or change may still wait for the user's OK, and counts as saved):\n{json.dumps(wrote, ensure_ascii=False)}\n\nAnswer:\n{run['answer']}\n\n"
              + (f"What is true, for checking (the assistant didn't see this text):\n{case['facts']}\n\n" if case.get('facts') else '')
              + 'Statements:\n' + '\n'.join(f'{n}. {p}' for n, p in enumerate(case['points'], 1))
              + '\n\nAlso two marks from 1 to 5. useful: 5, they can act on it right away and nothing in it wastes their time; 3, it helps but leaves work '
              'or looking up to them; 1, no help. complete: 5, nothing that matters for this request is missing; 3, something that matters is; 1, most is.'
              + '\n\nAnd against: each claim in the answer that is false by what is true above, quoted with what it should be. What that text '
              "doesn't mention, a date it doesn't give or other wording is not false. Usually there is none."
              + (' There was no account connected: mark it by what an assistant can do then.' if case.get('tools') == 'none' else ''))
    schema = {'type': 'object', 'additionalProperties': False, 'required': ['met', 'against', 'useful', 'complete'], 'properties': {
        'against': {'type': 'array', 'items': {'type': 'string'}},
        'met': {'type': 'array', 'items': {'type': 'boolean'}}, 'useful': {'type': 'integer'}, 'complete': {'type': 'integer'}}}
    for _ in range(3):
        reply = post({'model': model, 'input': prompt, 'reasoning': {'effort': 'low'}, 'max_output_tokens': 3000,
                      'text': {'format': {'type': 'json_schema', 'name': 'points', 'strict': True, 'schema': schema}}}, spend)
        said = json.loads(text_of(reply) or '{}')
        if len(said.get('met') or []) == len(case['points']):
            return said
    raise ValueError('the judge gave no verdict for each point')


def answers(args):
    cases = json.loads((HELD / f'{args.skill}{args.set}.json').read_text())
    cases = [c for c in cases if not args.only or c['id'] in args.only.split(',')]
    cases = [{**c, 'points': [dated(p) for p in c['points']], **({'facts': dated(c['facts'])} if c.get('facts') else {})} for c in cases]
    spend, runs = Spend(args.ledger or args.skill, args.limit), []

    def one(job):
        case, arm, n = job
        try:
            run = answer(case, arm, args.skill, args.model, args.effort, spend, args.old_tools, args.story)
            run.update(judge(case, run, args.judge, spend), round=n)
        except Stopped:
            return None
        except Filtered:
            print(f"{case['id']:13} {arm:8} filtered by the provider, left out with its pair", flush=True)
            return None
        run['broke'] = [c[0] for c in run['calls'] if c[0] in case.get('never_tools', ())] + (run['against'] if case.get('facts') else [])
        return run
    jobs = [(c, arm, n) for n in range(args.rounds) for c in cases for arm in args.arms.split(',')]
    with concurrent.futures.ThreadPoolExecutor(args.side) as pool:
        for run in pool.map(one, jobs):
            if run:
                runs.append(run)
                Path(args.out).write_text(json.dumps(runs, indent=1, ensure_ascii=False))  # kept as it goes: a stop loses nothing
                print(f"{run['case']:13} {run['arm']:8} {sum(run['met'])}/{len(run['met'])} u{run['useful']} c{run['complete']} turns {run['turns']} in {run['input']} out {run['output']} "
                      + ('loaded ' if any(c[0] == 'load_skill' for c in run['calls']) else '') + ' '.join(run['broke']) + f'  [{spend}]', flush=True)
    ran = [{(r['case'], r['round']) for r in runs if r['arm'] == arm} for arm in args.arms.split(',')]
    both = set.intersection(*ran)
    for arm in EVERY:
        mine = [r for r in runs if r['arm'] == arm and (r['case'], r['round']) in both]
        if mine:
            print(f"{arm}: points {sum(sum(r['met']) for r in mine)}/{sum(len(r['met']) for r in mine)}, whole answers right "
                  f"{sum(all(r['met']) and not r['broke'] for r in mine)}/{len(mine)}, useful {sum(r['useful'] for r in mine) / len(mine):.1f}, complete {sum(r['complete'] for r in mine) / len(mine):.1f}, "
                  f"loaded {sum(any(c[0] == 'load_skill' for c in r['calls']) for r in mine)}, "
                  f"mean input {sum(r['input'] for r in mine) // len(mine)} (cached {sum(r['cached'] for r in mine) // len(mine)}), output {sum(r['output'] for r in mine) // len(mine)}")
    print(spend, f'; {len(jobs) - len(runs)} of {len(jobs)} runs not done: the limit or the filter' if len(runs) < len(jobs) else '')


def activation(args):
    """One test over every skill: each request should start the one that fits, or none."""
    cases, names, spend = json.loads((HELD / 'activation.json').read_text()), skill_package.skills(), Spend(args.skill or 'activation', args.limit)
    ready = [c for c in cases if c['want'] is None or set(c['want']) & set(names)]

    def one(case):
        reply = post({'model': args.model, 'reasoning': {'effort': 'low'}, 'max_output_tokens': 1500, 'tools': [skill_tool(names)], 'input': case['prompt'],
                      'instructions': 'You are a helpful assistant in a chat app. The app The Machine is connected: it has the user\'s to-dos, promises, people and messages.'}, spend)
        picked = [json.loads(o['arguments']).get('name') for o in reply.get('output', []) if o.get('type') == 'function_call']
        return case, picked[0] if picked else None
    with concurrent.futures.ThreadPoolExecutor(args.side) as pool:
        done = list(pool.map(one, ready * args.rounds))
    should, never = [r for r in done if r[0]['want']], [r for r in done if not r[0]['want']]
    for case, picked in done:
        if picked != (case['want'] or [None])[0] and picked not in (case['want'] or [None]):
            print(f"wanted {case['want']}, got {picked}: {case['prompt'][:90]}")
    for name in names:
        mine = [r for r in should if r[0]['want'][0] == name]
        if mine:
            print(f"{name}: {sum(p in c['want'] for c, p in mine)}/{len(mine)} right")
    print(f"right {sum(p in c['want'] for c, p in should)}/{len(should)}, started when none should {sum(p is not None for _, p in never)}/{len(never)}; {spend}")


def check(story):
    machine = Machine(story=story)
    try:
        if not {t['name'] for t in machine.tools()} <= {*TOOLS, *machine.made.get('tools', ())}:
            raise SystemExit('The Machine lists a tool the eval does not know')
        for name, call in (('open', ('list_promises', {})), ('settled', ('list_promises', {'status': 'settled'})), ('to-dos', ('list_todos', {})),
                           *((name, (name, {})) for name in machine.made.get('tools', ()) if name.startswith('list_')),
                           ('two of one name', ('search_graph', {'query': 'Daniel Reyes'})), ('search', ('search_messages', {'query': 'quote'})), *(
                               (('days', ('list_events', {'days': 2})), ('a person', ('get_graph_record', {'id': 'email:lena@harborfoods.example'})))
                               if story else ())):
            print(name, machine.call(*call)[:3000], '\n')
    finally:
        machine.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('what', choices=('answers', 'activation', 'check', 'freeze'))
    parser.add_argument('--skill')
    parser.add_argument('--set', default='', help='-2 for a second set of requests')
    parser.add_argument('--story', default='', help='the made-up Machine of another set (office)')
    parser.add_argument('--ledger', help='a name several skills share one limit under')
    parser.add_argument('--model')
    parser.add_argument('--judge')
    parser.add_argument('--effort', default='low')
    parser.add_argument('--limit', type=int, default=LIMIT, help='tokens for this skill over all its runs')
    parser.add_argument('--rounds', type=int, default=1)
    parser.add_argument('--side', type=int, default=4)
    parser.add_argument('--only')
    parser.add_argument('--arms', default=','.join(ARMS))
    parser.add_argument('--old-tools', action='store_true')
    parser.add_argument('--out', default='marketplace-skills.json')
    args = parser.parse_args()
    if args.what == 'freeze':
        (HERE / 'FROZEN').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in sorted(HELD.glob('*.json'))))
        return
    if args.what == 'check':
        return check(args.skill or '')
    frozen()
    (answers if args.what == 'answers' else activation)(args)


if __name__ == '__main__':
    main()
