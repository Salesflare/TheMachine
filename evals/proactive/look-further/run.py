"""The look back (machine/routines/look_further.py and finding_gate.py) on one made-up Machine (cases.py), as it ships: every step of App.look_further_step,
with a real model for the reading and the check.

    python3 evals/proactive/look-further/run.py --free
    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/look-further/run.py [--reader gpt-6-luna] [--judge gpt-6-luna] [--spend 0.50]

--free asks no model: which conversations the finder brings to one, which it leaves, and how much text a call is. --cases: another file of cases, same form.
Graded in code: what passed the gate, which is the score without the caps (three open at a time), and apart what became a to-do with them. A right case that passed is found; any other one that passed
is a mistake. Behind evals/fence.py, nothing is sent."""
import argparse
import collections
import datetime as dt
import importlib.util
import json
import mimetypes
import os
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'evals')]
import timeutil  # noqa: E402

NOW = dt.datetime(2026, 12, 15, 8, tzinfo=dt.timezone.utc)
PRICE = {'gpt-6-luna': (0.10, 0.50), 'gpt-6.1-terra': (1.00, 5.00)}  # dollars per million tokens, in and out, list price
ME = 'U0ROBIN0001'
DESK_ME = '501'  # the owner in the support inbox
GOOD = ('right', 'conflict')


class Asked:
    """Calls with the test key and what they cost; stops before one could pass the most it may spend."""
    def __init__(self, most):
        self.most, self.cost, self.calls, self.tokens, self.log = most, 0.0, 0, collections.Counter(), []

    def __call__(self, model, text, effort='low'):
        price = PRICE[model]
        if self.cost + (len(text) / 3 * price[0] + 8000 * price[1]) / 1e6 > self.most:
            raise SystemExit(f'stopped: the next call could pass ${self.most}')
        body = {'model': model, 'input': text, 'reasoning': {'effort': effort}, 'max_output_tokens': 8000}
        for attempt in range(6):
            try:
                request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                                 {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
                with urllib.request.urlopen(request, timeout=240) as r:
                    reply = json.load(r)
                break
            except (urllib.error.URLError, OSError, ValueError):
                if attempt == 5:
                    raise
                time.sleep(2 ** attempt)
        used = reply.get('usage') or {}
        self.calls += 1
        for side, n, p in zip(('in', 'out'), (used.get('input_tokens', 0), used.get('output_tokens', 0)), price):
            self.tokens[f'{model} {side}'] += n
            self.cost += n * p / 1e6
        said = ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
        self.log.append({'model': model, 'prompt': text, 'answer': said})
        return said


def accounts(cases):
    return [{'id': 'w', 'service': 'gmail', 'boundary': 'work:Lintworks', 'scope': 'work', 'email': cases.WORK},
            {'id': 'p', 'service': 'gmail', 'boundary': 'personal', 'scope': 'personal', 'email': cases.HOME},
            {'id': 'sl', 'service': 'slack', 'boundary': 'work:Lintworks', 'scope': 'work', 'user_id': ME},
            {'id': 'li', 'service': 'linkedin', 'boundary': 'work:Lintworks', 'scope': 'work'},
            {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal', 'scope': 'personal'},
            {'id': 'ww', 'service': 'whatsapp', 'boundary': 'work:Lintworks', 'scope': 'work'},
            {'id': 'cw', 'service': 'calendar', 'boundary': 'work:Lintworks', 'scope': 'work', 'email': cases.WORK},
            {'id': 'cp', 'service': 'calendar', 'boundary': 'personal', 'scope': 'personal', 'email': cases.HOME},
            {'id': 'ph', 'service': 'android', 'boundary': 'personal', 'scope': 'personal'},
            {'id': 'ic', 'service': 'intercom', 'boundary': 'work:Lintworks', 'scope': 'work', 'workspace_id': 'x1', 'admin_id': DESK_ME}]


MEDIA = {'jpg': 'image', 'heic': 'image', 'ogg': 'audio', 'mp4': 'video'}


def came(event, files):
    """The files a message came with, kept the way its source keeps them: a mail's by name, a chat's only as what it is. files: names, or (name, its text) for a mail's file The Machine has read."""
    names = [f if isinstance(f, str) else f[0] for f in files]
    if event['kind'] in ('whatsapp.message',) and names:
        event['metadata']['media_type'] = MEDIA.get(names[0].rpartition('.')[2], 'document')
        event['body'] = event['body'] or 'Sent ' + event['metadata']['media_type']
    elif event['kind'] == 'slack.message':
        event['body'] = '\n'.join([event['body'], *('[file] ' + n for n in names)]).strip()
    elif event['kind'] == 'linkedin.message':
        event['metadata'].update({'attachments': [{'kind': 'file', 'name': n} for n in names]} if names else {})
    else:
        event['metadata']['attachments'] = [{'name': n, 'type': mimetypes.guess_type(n)[0] or ''} for n in names]
        event['inside'] = [f for f in files if not isinstance(f, str)]


def events(cases):
    """[(case id, event)] of every message, its own conversation and what the same people said elsewhere; and {name: its number}."""
    numbers = {}

    def one(case, key, side, channel, who, subject, thread, day, by, text, n):
        when = (NOW - dt.timedelta(days=day) + dt.timedelta(minutes=n)).isoformat()
        name = who.split(' <')[0]
        mine = by == 'me'
        base = {'source_id': key, 'occurred_at': when, 'title': '', 'body': text, 'deleted': False}
        if channel in ('mail', 'notice'):
            own = cases.WORK if side == 'work' else cases.HOME
            me = f'{cases.OWNER} <{own}>'
            return {**base, 'account_id': 'w' if side == 'work' else 'p', 'kind': 'gmail.message', 'title': subject,
                    'metadata': {'from': me if mine else who, 'to': who if mine else me, 'thread_id': thread, 'labels': ['SENT'] if mine else ['INBOX'], 'message-id': f'<{key}@x>', **({'precedence': 'bulk'} if channel == 'notice' else {}), **({'in-reply-to': '<earlier@x>'} if n and not mine else {})}}
        if channel == 'calendar':  # day: of the event, which may be still to come
            begin = dt.datetime.fromisoformat(when)
            guests = [{'email': who.split('<')[1].rstrip('>'), 'displayName': name}] if '<' in who else []
            return {**base, 'account_id': 'cw' if side == 'work' else 'cp', 'kind': 'calendar.event', 'title': subject, 'body': '\n'.join([text, *(['Participants: ' + guests[0]['email']] if guests else [])]),
                    'metadata': {'start': {'dateTime': when}, 'end': {'dateTime': (begin + dt.timedelta(hours=1)).isoformat()}, 'end_at': (begin + dt.timedelta(hours=1)).isoformat(), 'status': 'confirmed', 'attendees': guests,
                                 'organizer': {'self': True}, 'created': (min(begin, NOW) - dt.timedelta(days=10)).isoformat()}}
        if channel == 'bank':  # the bank's app, on the owner's phone
            return {**base, 'account_id': 'ph', 'kind': 'android.notification', 'title': subject, 'metadata': {'package_name': 'example.nordkort', 'app_name': subject}}
        if channel == 'channel':  # a word to everybody, outside any thread
            return {**base, 'account_id': 'sl', 'kind': 'slack.message', 'metadata': {'channel_id': 'C0' + subject.upper(), 'channel_name': subject, 'conversation_type': 'channel', 'user_id': ME if mine else 'U0TEAM',
                                                                                      'sender_display': name, 'message_ts': f'{dt.datetime.fromisoformat(when).timestamp():.6f}'}}
        if channel == 'group':
            return {**base, 'account_id': 'wa', 'kind': 'whatsapp.message', 'metadata': {'chat_id': f'{abs(hash(subject)) % 10**9}@g.us', 'chat_kind': 'group', 'chat_name': subject, 'from': cases.OWNER if mine else name,
                                                                                         'sender_name': name, 'from_me': mine, 'message_id': key}}
        number = numbers.setdefault(name, len(numbers) + 1)
        if channel == 'slack':
            return {**base, 'account_id': 'sl', 'kind': 'slack.message',
                    'metadata': {'channel_id': f'D0CHAT{number:04}', 'channel_name': f'DM U0OTHER{number:04}', 'conversation_type': 'dm', 'user_id': ME if mine else f'U0OTHER{number:04}',
                                 'message_ts': f'{dt.datetime.fromisoformat(when).timestamp():.6f}'}}
        if channel == 'linkedin':
            return {**base, 'account_id': 'li', 'kind': 'linkedin.message', 'metadata': {'conversation_id': f'li-{number}', 'chat_name': name, 'from': cases.OWNER if mine else name, 'from_me': mine}}
        return {**base, 'account_id': 'ww' if channel == 'whatsapp-work' else 'wa', 'kind': 'whatsapp.message',
                'metadata': {'chat_id': f'3247000{number:04}@s.whatsapp.net', 'chat_name': name, 'from': cases.OWNER if mine else name, 'sender_name': name, 'from_me': mine, 'message_id': key}}

    def desk(cid, who, subject, said, taken=None, closed=False):
        """A support conversation: one row, as connectors/intercom.py stores it."""
        name, address = who.rstrip('>').split(' <')
        at = [int((NOW - dt.timedelta(days=d) + dt.timedelta(minutes=n)).timestamp()) for n, (d, *_) in enumerate(said)]
        parts = [f'{s} · {cases.OWNER if by == "me" else name} · comment: {text}' for s, (_, by, text) in zip(at, said)]
        theirs, mine = ([s for s, (_, by, _) in zip(at, said) if (by == 'me') is own] for own in (False, True))
        last = 'admin' if said[-1][1] == 'me' else 'user'
        return {'account_id': 'ic', 'source_id': f'{cid}:0', 'kind': 'intercom.conversation', 'occurred_at': dt.datetime.fromtimestamp(at[-1], dt.timezone.utc).isoformat(), 'title': subject,
                'body': '\n'.join([said[0][2], *parts[1:]]), 'deleted': False,
                'metadata': {'conversation_id': cid, 'state': 'closed' if closed else 'open', 'from': address, 'from_name': name, 'contact_email': address, 'contact_name': name, 'created_at': at[0], 'updated_at': at[-1],
                             'admin_assignee_id': '777' if taken else None, 'assignee_name': taken, 'assignee_email': 'colleague@team.example' if taken else None, 'admin_emails': {}, 'last_author_type': last,
                             'last_admin_id': DESK_ME if last == 'admin' else '', 'customer_at': theirs[-1] if theirs else None, 'team_reply': {'at': mine[-1], 'admin_id': DESK_ME, 'name': cases.OWNER} if mine else None,
                             'team_closed': {'at': at[-1] + 60, 'admin_id': '777', 'name': 'A colleague'} if closed else None, 'author_roles': {name: 'customer', cases.OWNER: 'team'},
                             'delivered_as': 'customer_initiated', 'parts_returned': len(said), 'parts_reported': len(said)}}

    out = []
    for cid, _, side, channel, _, who, subject, said, more in cases.CASES:
        if channel == 'intercom':
            out.append((cid, desk(cid, who, subject, said, more.get('taken'), more.get('closed', False))))
            said = ()
        cc = ', '.join(f'Member {n} <member{n}@group.example>' for n in range(more.get('group', 0)))
        for n, (day, by, text) in enumerate(said):
            out.append((cid, one(cid, f'{cid}:{n}', side, channel, who, subject, 't-' + cid, day, by, text, n)))
            if cc:
                out[-1][1]['metadata']['cc'] = cc
        if said:
            came(out[-1][1], more.get('files', ()))
        for n, (day, by, text, *other) in enumerate(more.get('before', ())):
            out.append((cid + ':before', one(cid, f'{cid}:b{n}', side, channel, other[0] if other else who, 'Re: earlier', f't-{cid}-b', day, by, text, n)))
        for m, (where, title, talk, *other) in enumerate((*more.get('since', ()), *more.get('beside', ()))):
            for n, (day, by, text) in enumerate(talk):
                out.append((cid + ':since', one(cid, f'{cid}:s{m}.{n}', side, where, other[0] if other and other[0] else who, title, f't-{cid}-s{m}', day, by, text, n)))
                came(out[-1][1], other[1] if other[1:] else ())
    return out, numbers


class Machine:
    def __init__(self, path, cases, crowd=None):
        import machine.main as main
        from machine import steps_apart
        from machine.graph import core as graph, doubles
        from machine.search import attachment_passages, passages
        from machine.store import findings, first_look, graph_history, history
        self.cases, self.accounts = cases, accounts(cases)
        timeutil.pin(NOW)
        store = self.store = main.Store(path, protect=True)  # as on a real Machine: SQL sees no text
        store.accounts, store.owner_user_ids = self.accounts, {ME}
        found, numbers = events(cases)
        inside = {e['source_id']: e.pop('inside') for _, e in found if 'inside' in e}
        found += crowd or []
        for a in self.accounts:
            rows = [{**e, 'account_id': a['id']} for _, e in found if e['account_id'] == a['id']]
            store.commit_page(a['id'], None, rows, record_sync=False, history=True)
        with store.connect() as db:
            names = {f'U0OTHER{n:04}': name for name, n in numbers.items()}
            db.executemany('INSERT OR REPLACE INTO identity_names(identifier,name,checked_at) VALUES(?,?,?)', [('slack:' + i, n, NOW.isoformat()) for i, n in names.items()])
            for a in self.accounts:
                first_look.note_first_import(db, a['id'], {'mode': 'incremental'})
                history.save(db, a['id'], {}, NOW.isoformat(), 1, '2025-12-01T00:00:00+00:00', True, 365)
            while graph_history.advance(db, '2025-12-01T00:00:00+00:00', NOW.isoformat()):
                pass  # a full mailbox comes into the Graph in steps
        for _ in range(2):  # again once the same person's two addresses are one
            with store.connect() as db:
                db.isolation_level = None
                graph.build(db, {'accounts': self.accounts}, NOW.isoformat(), history=True)
            people = collections.defaultdict(set)
            with store.connect() as db:
                for r in db.execute("SELECT id,name FROM graph_nodes WHERE kind='person'"):
                    people[r['name']].add(r['id'])
            for name, ids in people.items():
                first, *rest = sorted(ids)
                for other in rest:
                    with store.connect() as db:
                        doubles.merge_people(db, first, other, 'owner', NOW.isoformat())
        with store.connect() as db:
            at = dict(db.execute('SELECT source_id,id FROM events').fetchall())
            self.case_of = {at[e['source_id']]: cid for cid, e in found}
            attachment_passages.ensure(db)
            for cid, e in found:
                if inside.get(e['source_id']):
                    passages.write(db, at[e['source_id']], e['title'], [{'text': text, 'file': name} for name, text in inside[e['source_id']]], store.sealer)
        self.app = app = object.__new__(main.App)
        app.store, app.fleet = store, None
        app.config = {'accounts': self.accounts, 'owner_name': cases.OWNER, 'openclaw_config': '/nowhere'}
        store.config = app.config
        findings._purse = lambda config: None  # this config names no model, and an unknown one counts as the dearest: what it really costs is counted by Asked
        app.look_further_waits, app.background_pause = lambda: False, lambda **_: None

        def finder(of, name, *given):  # its child process is no matter of this eval, and the fence lets none start
            with of.connect() as db:
                return steps_apart._finder(db, name, *given)
        steps_apart.finder = finder

    def go(self, read, judge):
        """Every step until nothing is left: what they did."""
        self.app.finding_reader, self.app.finding_model = (lambda _, text: read(text)), (lambda _, text: judge(text))
        did, still, at = collections.Counter(), 0, NOW
        while still < 20:  # two stretches are two hours apart
            timeutil.pin(at)
            word = self.app.look_further_step()
            still = 0 if word else still + 1
            did[word or 'nothing'] += 1
            at += dt.timedelta(minutes=10)  # as finding_steps.py
        timeutil.pin(None)
        return did

    def results(self):
        """{case id: {'state', 'reason', 'todo', 'words'}} of every finding."""
        out = {}
        with self.store.connect() as db:
            for f in db.execute('SELECT * FROM findings ORDER BY found_at').fetchall():
                ids = [r[0] for r in db.execute('SELECT event_id FROM finding_events WHERE finding_id=?', (f['id'],))]
                text = json.loads(f['text'] or '{}')
                mine = [self.case_of.get(i) for i in sorted(ids, reverse=True)]
                cid = next((c for c in mine if c and ':' not in c), None) or next((c.split(':')[0] for c in mine if c), None) or f'crowd-{f["id"]}'
                if cid in out and out[cid]['state'] in ('waiting', 'shown'):
                    if f['state'] not in ('waiting', 'shown'):
                        continue
                    cid += ':twice'
                out[cid] = {'state': f['state'], 'ids': {self.case_of.get(i) for i in ids}, 'reason': f['reason'], 'value': f['value'], 'todo': f['suggestion_id'],
                            **{k: text.get(k) for k in ('title', 'why', 'step', 'line')}}
        return out


SECOND = ('not_both', 'wrong_words')  # what only the second judge says; 'words' and 'made_up_day' are code's, on the first one's words


def grade(cases, results, read, named):
    """Lines and totals. read: the cases whose words a model saw. named: those the small model gave a reason for, whatever code made of it."""
    lines, total, lost = [], collections.Counter(), collections.Counter()
    for cid, what, side, channel, language, *_, more in cases.CASES:
        r = results.pop(cid, None)
        passed = bool(r and r['state'] in ('waiting', 'shown'))
        good = what in GOOD
        words = ' '.join(str(r[k] or '') for k in ('title', 'why', 'step', 'line')) if r else ''
        wrong = [w for w in more.get('never', ()) if r and w in f"{r['title']} {r['step']} {r['line']}"]  # "after you disputed the 64" is right
        half = passed and more.get('both') and cid + ':since' not in r['ids']
        total['half right'] += bool(half)
        missing = passed and more.get('open') and more['open'].replace('.', '') not in words.replace(',', '').replace('.', '')
        total[f'{what} {"passed" if passed else "left out"}'] += 1
        total[f"with the caps: {'right' if good else 'wrong'} to-dos"] += bool(r and r['state'] == 'shown')
        total['wrong fact'] += bool(passed and wrong)
        total['open point not named'] += bool(missing)
        mark = 'ok ' if passed == good and not (passed and (wrong or missing or half)) else 'BAD'
        where = 'passed' if passed else f"gate: {r['reason'] or r['state']}" if r else 'code on the reader' if cid in named else 'reader' if cid in read else 'finder'
        if good:
            total['right'] += 1
            lost[('no room' if r['state'] == 'waiting' else 'shown') if passed else where if not r else 'second judge' if r['reason'] in SECOND else 'code on the words' if r['reason'] in ('words', 'made_up_day') else 'first judge'] += 1
        lines.append(f'{mark} {cid:22} {channel:8} {language} {where}' + (f"\n      {r['title']}\n      {r['why']}\n      {r['step']}" if passed else '')
                     + (f'\n      WRONG FACT {wrong}' if passed and wrong else '') + ('\n      OPEN POINT NOT NAMED' if missing else '') + ('\n      HALF: the other conversation is not in its evidence' if half else ''))
    for cid, r in results.items():  # a finding from what was said before or since: nothing planted there
        if r['state'] in ('waiting', 'shown'):
            total['unplanted passed'] += 1
            lines.append(f"BAD {cid:22} unplanted\n      {r['title']}\n      {r['why']}")
    return lines, {**total, 'the right ones, by where they end': dict(lost)}


def reasons(entry, case_of):
    """The cases the small model named in one answer, by the message it pointed at."""
    import re
    return {case_of[int(i)] for i in re.findall(r'"message":\s*"E(\d+)', entry['answer']) if int(i) in case_of}


def main():
    import fence
    fence.close()
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--free', action='store_true')
    p.add_argument('--reader', default='gpt-6-luna')
    p.add_argument('--judge', default='gpt-6-luna')
    p.add_argument('--spend', type=float, default=0.5)
    p.add_argument('--cases', default=str(HERE / 'cases.py'))
    p.add_argument('--out')
    p.add_argument('--crowd', type=int, help='a made-up year of other messages around them, from this seed (year.py)')
    a = p.parse_args()
    spec = importlib.util.spec_from_file_location('cases', a.cases)
    cases = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cases)
    asked, seen, chars = Asked(a.spend), [], [0, 0]

    def read(text):
        seen.append(text)
        chars[0] += len(text)
        return '{}' if a.free else asked(a.reader, text)

    def judge(text):
        chars[1] += len(text)
        return asked(a.judge, text)
    with tempfile.TemporaryDirectory() as temp:
        began = time.monotonic()
        import random

        import year
        m = Machine(Path(temp) / 'eval.sqlite', cases, year.year(cases, random.Random(a.crowd)) if a.crowd else None)
        did = m.go(read, judge)
        took = time.monotonic() - began
        shown = {cid for i, cid in m.case_of.items() if any(f'\nE{i} |' in t for t in seen)}
        named = {cid for entry in asked.log if 'Below are older conversations' in entry['prompt'] for cid in reasons(entry, m.case_of)}
        lines, total = grade(cases, m.results(), shown, named)
    print('\n'.join(lines))
    right = [c for c in cases.CASES if c[1] in GOOD]
    print(json.dumps({'finder kept of the right ones': f'{sum(c[0] in shown for c in right)} of {len(right)}', 'of the others': f'{sum(c[0] in shown for c in cases.CASES if c[1] not in GOOD)} of '
                      f'{len(cases.CASES) - len(right)}', 'steps': dict(did), 'total': total, 'calls': asked.calls, 'tokens': dict(asked.tokens), 'dollars': round(asked.cost, 4),
                      'characters read and judged': chars, 'seconds': round(took)}, indent=1))
    if a.out:
        Path(a.out).write_text(json.dumps({'total': total, 'lines': lines, 'log': asked.log}, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
