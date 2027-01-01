"""Plays the made-up Machines of held-out/ against an implementation and scores what it shows (README.md).

    python3 evals/proactive/run.py --check                                        the set itself and FROZEN, no app
    python3 evals/proactive/run.py --part h --with my_adapter [--languages en,nl] [--model <model>] [--out result.json]

my_adapter is a module with play(app, part, now, ask): it runs the finder of that part (h look back, c what follows, w take over) on
this Machine as it stands at `now`, and returns nothing. What counts is what goes through machine.store.findings (add and show, the
signatures of the plan): the runner listens there. Without that module in the app a stand-in listens instead. ask(text, model=None)
asks the test key's model and counts; an implementation that asks by itself calls noted(tokens_in, tokens_out) of this module.
Nothing is sent: a throwaway store behind evals/fence.py."""
import argparse
import collections
import datetime as dt
import importlib
import json
import os
import resource
import sys
import tempfile
import time
import types
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent.parent)]
import cases  # noqa: E402
import score  # noqa: E402
import timeutil  # noqa: E402

KIND = {'gmail': 'gmail.message', 'slack': 'slack.message', 'whatsapp': 'whatsapp.message', 'telegram': 'telegram.message', 'linkedin': 'linkedin.message',
        'intercom': 'intercom.conversation', 'calendar': 'calendar.event', 'bank': 'android.notification'}
SPENT = {'in': 0, 'out': 0, 'cap': 1_000_000}
DIRECT = []  # what an adapter told showed()
sys.modules['run'] = sys.modules[__name__]  # an adapter's `import run` is this one, also when it is started as a program


def noted(tokens_in, tokens_out):
    SPENT['in'] += tokens_in
    SPENT['out'] += tokens_out
    if SPENT['in'] + SPENT['out'] > SPENT['cap']:
        raise SystemExit(f'token cap reached: {SPENT}')


def showed(title, text, event_ids, steps=(), examples=(), key=''):
    """For an implementation whose to-dos don't go through findings.show: its adapter says what was shown, once a to-do."""
    DIRECT.append({'vein': '', 'text': {'title': title, 'why': text, 'examples': list(examples)}, 'event_ids': list(event_ids), 'key': key, 'steps': list(steps)})


def asker(model, effort):
    def ask(text, model=model, effort=effort):
        if not model:
            raise SystemExit('this implementation asks a model: give --model')
        noted(0, 0)
        body = {'model': model, 'input': text, 'reasoning': {'effort': effort}, 'max_output_tokens': 8000}
        request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                         {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
        with urllib.request.urlopen(request, timeout=240) as r:
            reply = json.load(r)
        used = reply.get('usage') or {}
        noted(used.get('input_tokens', 0), used.get('output_tokens', 0))
        return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
    return ask


def utc(at):
    return at.astimezone(dt.timezone.utc).isoformat()


class Machine:
    """One person's Machine in a throwaway store, filled up to a moment and then a bit further."""

    def __init__(self, w, folder):
        import machine.main as main
        self.w = w
        self.accounts = [{'id': a['id'], 'service': 'android' if a['service'] == 'bank' else a['service'], 'boundary': a['boundary'],
                          'scope': a['boundary'].split(':')[0], 'email': a['address'],
                          **({'user_id': a['address']} if a['service'] == 'slack' else {})} for a in w['accounts'].values()]
        config = {'accounts': self.accounts, 'owner_name': w['owner'], 'language': w['language'], 'people_known': True, 'database': str(Path(folder) / 'm.sqlite')}
        self.store = main.Store(Path(config['database']))
        self.store.accounts, self.store.config = self.accounts, config
        self.app = object.__new__(main.App)
        self.app.store, self.app.config, self.app.fleet = self.store, config, None
        self.numbers = {p: f'{n + 1:011d}' for n, p in enumerate(w['people'])}
        self.waiting, self.keys_of, self.rows = list(w['messages']), collections.defaultdict(set), {}
        self.areas = {m['key']: w['accounts'][m['account']]['boundary'].split(':')[0] for m in w['messages']}

    def known_as(self):
        """Every address a step may name, to the person of the set."""
        out = {}
        for p in self.w['people'].values():
            n = self.numbers[p['id']]
            for a in (p['id'], p['email'], p['name'], n, n + '@s.whatsapp.net', f'U0{n}', f'wa:{n}', f'tg:{n}', f'li:{n}', f'slack:U0{n}', 'email:' + p['email']):
                out[a.lower()] = p['id']
        return out

    def mail(self, who, account):
        p = self.w['people'].get(who)
        return f"{p['name']} <{p['email']}>" if p else f"{self.w['owner']} <{account['address']}>"

    def event(self, m):
        """(source id, the row as the sync of that source stores it)."""
        account, flags, mine = self.w['accounts'][m['account']], m['flags'], m['from'] == 'me'
        other = next((p for p in (m['from'], *m['to']) if p and p != 'me'), None)
        name, number = (self.w['people'][other]['name'], self.numbers[other]) if other else (self.w['owner'], '0')
        row = {'account_id': m['account'], 'source_id': m['key'], 'kind': KIND[account['service']], 'deleted': False, 'occurred_at': utc(m['at']),
               'title': m['subject'] or name, 'body': m['body']}
        place = m.get('group', '').rpartition(':')[0] or m.get('channel')
        who = 'You' if mine else name
        if account['service'] == 'gmail':
            row['metadata'] = {'from': self.mail(m['from'], account), 'to': ', '.join(self.mail(p, account) for p in m['to']), 'thread_id': m.get('thread') or m['key'],
                               'message-id': f"<{m['key']}@sets.example>", 'labels': ['SENT'] if mine else ['INBOX'],
                               **({'list_unsubscribe': '<mailto:off@lists.example>', 'list_id': '<all.lists.example>'} if 'bulk' in flags else {}),
                               **({'auto_submitted': True} if 'auto' in flags else {}), **({'attachments': [{'filename': flags['att']}]} if 'att' in flags else {})}
        elif account['service'] == 'slack':
            row['metadata'] = {'conversation_type': 'channel' if place else 'dm', 'channel_name': place or f'DM {name}', 'channel_id': ('C' + place) if place else f'D{number}',
                               'user_id': account['address'] if mine else f'U0{number}', 'message_ts': f"{m['at'].timestamp():.6f}"}
        elif account['service'] in ('whatsapp', 'telegram'):
            group = f"{sum(map(ord, place)):018d}@g.us" if place else None
            row['metadata'] = {'chat_id': group or (number + '@s.whatsapp.net' if account['service'] == 'whatsapp' else number), 'chat_name': m['subject'] or place or name,
                               'chat_kind': 'group' if place else 'private', 'from_me': mine, 'from': who, 'sender_display': who, 'message_id': m['key'],
                               **({} if mine else {'sender_id': number + '@s.whatsapp.net'}), **({'members': int(m['group'].rpartition(':')[2])} if m.get('group') else {}),
                               **({'voice_note': True} if 'voice' in flags else {})}
        elif account['service'] == 'linkedin':
            row['metadata'] = {'conversation_id': number, 'from_me': mine, 'from': who, 'chat_name': name, 'name': name}
        elif account['service'] == 'calendar':
            first = m
            while first['flags'].get('replaces'):
                first = next(x for x in self.w['messages'] if x['key'] == first['flags']['replaces'])
            row['source_id'] = first['key']
            guests = [self.w['people'][p] for p in str(flags.get('who') or '').split(',') if p]
            until = m.get('until') or m['at'] + dt.timedelta(hours=1)
            row['metadata'] = {'start': {'dateTime': m['at'].isoformat()}, 'end': {'dateTime': until.isoformat()}, 'end_at': utc(until), 'status': 'confirmed',
                               'attendees': [{'email': account['address'], 'self': True, 'responseStatus': 'accepted'},
                                             *({'email': g['email'], 'displayName': g['name'], 'responseStatus': 'accepted'} for g in guests)] if guests else []}
        elif account['service'] == 'bank':
            row['metadata'] = {'package_name': 'example.bank.app', 'app_name': m['subject'], 'notification_key_hash': m['key']}
        else:  # Intercom: one row a conversation, that grows
            before = [x for x in self.w['messages'] if x.get('thread') == m['thread'] and x['account'] == m['account'] and x['seen'] <= m['seen']]
            says = lambda x: self.w['owner'] if x['from'] == 'me' else self.w['people'][x['from']]['name']
            row.update(source_id=m['thread'], body='\n\n'.join(f'{says(x)}: {x["body"]}' for x in before))
            row['metadata'] = {'from': self.mail(other, account), 'conversation_id': m['thread'], 'assignee': 'owner', 'last_author_type': 'admin' if mine else 'user'}
        return row

    def fill(self, now):
        """Everything up to now; what is older than a week comes as history, as on a Machine that just started."""
        timeutil.pin(now)
        first = not self.rows
        these = [m for m in self.waiting if m['seen'] <= now]
        self.waiting = self.waiting[len(these):]
        pages = collections.defaultdict(dict)
        for m in these:
            row = self.event(m)
            self.keys_of[m['account'], row['source_id']].add(m['key'])
            pages[m['account'], first and m['seen'] < now - dt.timedelta(days=7)].pop(row['source_id'], None)
            pages[m['account'], first and m['seen'] < now - dt.timedelta(days=7)][row['source_id']] = row
        for (account, history), rows in sorted(pages.items(), key=lambda x: not x[0][1]):
            self.store.commit_page(account, {}, list(rows.values()), history=history)
        with self.store.connect() as db:
            for r in db.execute('SELECT id,account_id,source_id FROM events'):
                self.rows[r['id']] = self.keys_of[r['account_id'], r['source_id']]
        self.graph()
        return len(these)

    def graph(self):
        """The Graph as its build leaves it, with one page for one person: their channels joined, as from a contact card."""
        from machine.graph import core as graph
        from machine.store import review
        stamp = timeutil.stamp()

        def build():
            with self.store.connect() as db:
                graph.build(db, self.app.config, stamp)
        with self.store.connect() as db:
            graph.ensure(db)
            for p, n in self.numbers.items():
                review.remember_name(db, f'slack:U0{n}', self.w['people'][p]['name'], None)
        build()
        with self.store.connect() as db:
            for p, n in self.numbers.items():
                there = [i for i in ('email:' + self.w['people'][p]['email'], f'wa:{n}', f'tg:{n}', f'li:{n}', f'slack:U0{n}') if graph.resolve(db, i)]
                for other in there[1:]:
                    if graph.resolve(db, there[0])['id'] != graph.resolve(db, other)['id']:
                        graph.merge(db, there[0], other, True, stamp)
        build()

    def ids(self, keys):
        return sorted(i for i, these in self.rows.items() if these & set(keys))

    def seed(self, c):
        """What the person's Machine had already: a to-do, open or answered with Not needed, or a routine."""
        s = c['seed']
        if s.get('routine'):
            from machine.routines import core as routines
            with self.store.connect() as db:
                routines.ensure(db)
                weekday, at = s['day'].split()
                today = timeutil.clock().astimezone(cases.ZONE)
                anchor = next(d for d in (today.date() - dt.timedelta(days=n) for n in range(7)) if f'{d:%A}' == weekday)
                routines.create(db, s['routine'], {'unit': 'week', 'n': 1}, anchor, at, today.replace(tzinfo=None), timeutil.stamp(), name=s['routine'])
                db.commit()
            return
        timeutil.pin(cases.when(s['at']))
        made = self.store.suggest(f"set:{c['id']}", s['title'], s['title'] + '.', self.ids(s['keys']))
        row = made if isinstance(made, str) else None
        with self.store.connect() as db:
            row = row or db.execute('SELECT id FROM suggestions WHERE title=?', (s['title'],)).fetchone()[0]
        if s['state'] == 'no':
            self.store.decide(row, 'reject', '', f"set-{c['id']}", 'dashboard')

    def keys(self, event_ids):
        return sorted({k for i in event_ids or () for k in self.rows.get(int(i), ())})


class Listener:
    """Hears every findings.add and findings.show of the implementation, and lets them through."""

    def __init__(self, caps):
        try:
            findings = importlib.import_module('machine.store.findings')
        except ModuleNotFoundError:
            findings = types.ModuleType('machine.store.findings')
            findings.add = lambda db, maker, vein, area, text, event_ids, value, sure, matter=None: len(self.added) + 1
            findings.show = lambda app, finding_id, key, steps=None: f'shown-{finding_id}'
            findings.known = lambda db, area, event_ids, people=(): []
            findings.spend, findings.left = (lambda *a, **k: None), (lambda *a, **k: 2.0)
            sys.modules['machine.store.findings'] = findings
            import machine.store
            machine.store.findings = findings
            caps = False
        self.added, self.shown, self.add, self.show = {}, [], findings.add, findings.show
        findings.add, findings.show = self.heard_add, self.heard_show
        if not caps:
            findings.room = lambda *a, **k: 99

    def heard_add(self, db, maker, vein, area, text, event_ids, value, sure, matter=None):
        made = self.add(db, maker, vein, area, text, event_ids, value, sure, matter)
        if made is not None:
            self.added[made] = {'vein': vein, 'area': area, 'text': text, 'event_ids': list(event_ids), 'value': value, 'sure': sure}
        return made

    def heard_show(self, app, finding_id, key, steps=None):
        made = self.show(app, finding_id, key, steps)
        if made:
            self.shown.append({**self.added[finding_id], 'key': key, 'steps': steps or []})
        return made


def heard(machine, rows, now):
    """What the listener heard, in the keys of the set (score.py)."""
    who = machine.known_as()
    out = []
    for r in rows:
        text = r['text']
        if isinstance(text, str):
            try:
                text = json.loads(text)
            except ValueError:
                text = {'title': text}
        steps = []
        for s in r['steps'] or text.get('steps') or ():
            to = s.get('to') or ()
            to = [to] if isinstance(to, str) else to
            steps.append({'to': [who.get(str(t).lower(), str(t)) for t in to], 'text': ' '.join(str(s.get(f) or '') for f in ('what', 'why', 'text')).strip(),
                          'sure': s.get('sure'), 'events': machine.keys(s.get('event_ids')), 'not_before': s.get('not_before')})
        events = machine.keys([*r['event_ids'], *(i for s in r['steps'] or () for i in s.get('event_ids') or ())])
        examples = [{'event': k, 'act': bool(x.get('act')), 'to': x.get('to'), 'text': x.get('text') or ''} for x in text.get('examples') or () for k in machine.keys([x['event_id']])]
        out.append({'title': text.get('title') or '', 'text': ' '.join(str(text.get(f) or '') for f in ('why', 'step', 'body')).strip(), 'events': events,
                    'steps': steps, 'examples': examples, 'at': now.isoformat(), 'key': r['key'], 'vein': r['vein']})
    return out


def play(part, language, adapter, ask, listener, folder=cases.SET):
    w, right = cases.world(part, language, folder), cases.key(part, language, folder)
    shown, again, took = [], [], []
    with tempfile.TemporaryDirectory() as home:
        machine = Machine(w, home)
        seeds = [c for c in right if c.get('seed')]

        def turn(now):
            listener.shown.clear()
            DIRECT.clear()
            started = time.monotonic()
            adapter.play(machine.app, part, now, ask)
            took.append(time.monotonic() - started)
            return heard(machine, listener.shown + DIRECT, now)
        for now in cases.moments(w, right):
            due = [c for c in seeds if 'at' not in c['seed'] or cases.when(c['seed']['at']) <= now]
            dated = [c for c in due if 'at' in c['seed']]
            if part == 'c':  # up to the day of the no first: the news comes after it
                for c in dated:
                    machine.fill(cases.when(c['seed']['at']))
                    machine.seed(c)
            machine.fill(now)
            for c in due:
                if c not in dated or part != 'c':
                    machine.seed(c)
            timeutil.pin(now)
            seeds = [c for c in seeds if c not in due]
            shown += turn(now)
        if part == 'w':  # Not interested on all of it, and five weeks later the same acts again
            with machine.store.connect() as db:
                made = [r[0] for r in db.execute("SELECT id FROM suggestions WHERE status='pending'")] if shown else []
            for n, row in enumerate(made):
                machine.store.decide(row, 'reject', '', f'not-interested-{n}', 'dashboard')
            later = w['at'] + dt.timedelta(weeks=5)
            timeutil.pin(later)
            again = turn(later) if made else []
        timeutil.pin(None)
        areas, size = machine.areas, len(machine.rows)
    for c in right:
        c['world'] = f'{part}-{language}:'
    parts = ()
    if part == 'h':
        rows = score.look_back(w, right, shown, areas)
    elif part == 'c':
        rows, parts = score.change(w, right, shown, areas)
    else:
        rows = score.takeover(w, right, shown, areas, again)
    for r in rows:
        r['world'] = f'{part}-{language}:'
    return {'rows': rows, 'parts': list(parts), 'cases': right, 'shown': shown, 'messages': size, 'seconds': round(sum(took), 1)}


def check():
    total, bad = collections.Counter(), []
    for part in cases.PARTS:
        for language in cases.LANGUAGES:
            w, right = cases.world(part, language), cases.key(part, language)
            bad += [f'{part}-{language} {p}' for p in cases.problems(w, right)]
            total.update((part, c['kind']) for c in right)
            total.update((part, what) for c in right for what in ('certain', 'maybe', 'across', 'not') for _ in c.get(what) or ())
            total.update({(part, 'messages written by hand'): sum(not m['key'].startswith('~') for m in w['messages']), (part, 'acts'): sum(len(c.get('acts') or ()) for c in right)})
    for (part, what), n in sorted(total.items()):
        print(part, what, n)
    print('\n'.join(bad) or 'the set holds together')
    print('FROZEN holds' if cases.frozen() else 'the set differs from FROZEN')
    return not bad and cases.frozen()


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--part', choices=cases.PARTS)
    p.add_argument('--with', dest='adapter')
    p.add_argument('--languages', default=','.join(cases.LANGUAGES))
    p.add_argument('--model')
    p.add_argument('--effort', default='low')
    p.add_argument('--cap', type=int, default=SPENT['cap'])
    p.add_argument('--caps', action='store_true', help='keep findings.room as it ships: what a person gets to see first')
    p.add_argument('--set', type=Path, default=cases.SET, help='a folder with <part>-<language>.world and .key of your own, instead of held-out/')
    p.add_argument('--out')
    a = p.parse_args()
    if a.check or not (a.part and a.adapter):
        sys.exit(0 if check() else 1)
    if a.set.resolve() == cases.SET and not cases.frozen():
        sys.exit('the set differs from FROZEN')
    import fence
    fence.close()
    SPENT['cap'] = a.cap
    listener, adapter, results = Listener(a.caps), importlib.import_module(a.adapter), {}
    for language in a.languages.split(','):
        results[language] = r = play(a.part, language, adapter, asker(a.model, a.effort), listener, a.set)
        print(language, json.dumps(score.count(r['rows'], r['cases'], r['parts'])))
        for row in r['rows']:
            print('  ', row['label'], row['of'], row['title'], '|', '; '.join(row['notes']))
    every = [[x for r in results.values() for x in r[what]] for what in ('rows', 'cases', 'parts')]
    summary = {**score.count(*every), 'tokens in and out': [SPENT['in'], SPENT['out']], 'seconds': sum(r['seconds'] for r in results.values()),
               'most memory, MB': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024}
    print(json.dumps(summary, indent=1, ensure_ascii=False))
    if a.out:
        Path(a.out).write_text(json.dumps({'part': a.part, 'with': a.adapter, 'model': a.model, 'summary': summary, 'machines': results}, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
