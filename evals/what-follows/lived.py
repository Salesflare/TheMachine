#!/usr/bin/env python3
"""Whole made-up Machines (lived/*.world) through what follows from a change, as a person would get it: the messages come in day by day, the Graph is
built, the promises are kept by the review's own rule (adapter.py), then the app looks.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/what-follows/lived.py --model <model> [--only nl,de] [--again 2] [--show]

A world: `owner:`, `account: id service boundary address`, `person: id | name | address`, `moments:` (when the app looks; what came before the first is
what was there already), the messages (`@key account time from>to #thread | subject`, then their words; in a calendar `start/end who= seen=`) and what
counts (`= id | change=<its messages> | need=<words of one thing it touches> ; <of another>`, `ask`: may only be a question, `quiet`: no to-do).
For each thing that is missed it says where it ended: not read, no change seen, not among the rows, not named, not in a line.

What was asked is kept in --kept, a folder outside the repository, so a second run only asks what is new. --again N: the N-th answers, to see how much
two runs differ. The caps (2 a day, 4 open) are lifted, as a world has more changes than a person in a week."""
import argparse
import collections
import contextlib
import datetime as dt
import hashlib
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent.parent), str(HERE.parent.parent / 'tests')]
import adapter  # noqa: E402
import fence  # noqa: E402
import run  # noqa: E402

ZONE = ZoneInfo('Europe/Amsterdam')
KIND = {'gmail': 'gmail.message', 'slack': 'slack.message', 'whatsapp': 'whatsapp.message', 'calendar': 'calendar.event'}
PRICE = {'gpt-6.1-terra': (1, 5), 'gpt-6-luna': (0.1, 0.5)}


def when(text):
    return dt.datetime.fromisoformat(text).replace(tzinfo=ZONE)


def utc(at):
    return at.astimezone(dt.timezone.utc).isoformat()


def read(path):
    w = {'accounts': {}, 'people': {}, 'messages': [], 'cases': []}
    for line in path.read_text(encoding='utf-8').split('\n'):
        if line.startswith('owner: '):
            w['owner'], _, w['language'] = line[7:].split(' | ')
        elif line.startswith('account: '):
            i, service, boundary, address = line[9:].split()
            w['accounts'][i] = {'id': i, 'service': service, 'boundary': boundary, 'scope': boundary.partition(':')[0], 'email': address, **({'user_id': address, 'email': ''} if service == 'slack' else {})}
        elif line.startswith('person: '):
            i, name, email = line[8:].split(' | ')
            w['people'][i] = {'name': name, 'email': email, 'number': f"{len(w['people']) + 1:011d}"}
        elif line.startswith('moments: '):
            w['moments'] = [when(x) for x in line[9:].split()]
        elif line.startswith('= '):
            case, *rest = line[2:].split(' | ')
            said = dict(x.partition('=')[::2] for x in rest)
            w['cases'].append({'id': case.strip(), 'change': said['change'].split(','), 'need': [x.strip() for x in said.get('need', '').split(' ; ') if x.strip()], 'ask': 'ask' in said, 'quiet': 'quiet' in said})
        elif line.startswith('@'):
            head, _, subject = line[1:].partition(' | ')
            key, account, at, *more = head.split()
            m = {'key': key, 'account': account, 'at': when(at.partition('/')[0]), 'until': at.partition('/')[2], 'subject': subject.strip(), 'from': None, 'to': None, 'thread': key, 'who': '', 'lines': []}
            for x in more:
                if '>' in x:
                    m['from'], _, m['to'] = x.partition('>')
                elif x[0] == '#':
                    m['thread'] = x[1:]
                else:
                    m.update([x.split('=')])
            m['seen'] = when(m['seen']) if 'seen' in m else m['at']
            w['messages'].append(m)
        elif line and w['messages']:
            w['messages'][-1]['lines'].append(line)
    w['messages'].sort(key=lambda m: m['seen'])
    return w


def event(w, m):
    """The row as the sync of its source stores it."""
    account, mine = w['accounts'][m['account']], m['from'] == 'me'
    address = lambda p: f"{w['owner']} <{account['email']}>" if p == 'me' else f"{w['people'][p]['name']} <{w['people'][p]['email']}>"  # noqa: E731
    other = w['people'].get(m['to'] if mine else m['from']) or {}
    row = {'account_id': m['account'], 'source_id': m['key'], 'kind': KIND[account['service']], 'deleted': False, 'occurred_at': utc(m['at']), 'title': m['subject'] or other.get('name', ''), 'body': '\n'.join(m['lines'])}
    if account['service'] == 'gmail':
        row['metadata'] = {'from': address(m['from']), 'to': address(m['to']), 'thread_id': m['thread'], 'message-id': f"<{m['key']}@sets.example>", 'labels': ['SENT'] if mine else ['INBOX'],
                           **({'attachments': [{'name': m['file'].replace('_', ' '), 'type': 'application/pdf'}]} if m.get('file') else {})}
    elif account['service'] == 'slack':
        row['metadata'] = {'conversation_type': 'dm', 'channel_name': f"DM U0{other['number']}", 'channel_id': 'D' + other['number'], 'user_id': account['user_id'] if mine else 'U0' + other['number'], 'message_ts': f"{m['at'].timestamp():.6f}"}
    elif account['service'] == 'whatsapp':
        who = 'You' if mine else other['name']
        row['metadata'] = {'chat_id': other['number'] + '@s.whatsapp.net', 'chat_name': other['name'], 'chat_kind': 'private', 'from_me': mine, 'from': who, 'sender_display': who, 'message_id': m['key'], 'media_type': m.get('media', ''),
                           **({} if mine else {'sender_id': other['number'] + '@s.whatsapp.net'})}
    else:
        until, guest = when(f"{m['at']:%Y-%m-%d}T{m['until']}"), w['people'][m['who']]
        row['metadata'] = {'start': {'dateTime': m['at'].isoformat()}, 'end': {'dateTime': until.isoformat()}, 'end_at': utc(until), 'status': 'confirmed', 'attendees': [
            {'email': account['email'], 'self': True, 'responseStatus': 'accepted'}, {'email': guest['email'], 'displayName': guest['name'], 'responseStatus': 'accepted'}]}
    return row


def fill(app, w, now, first):
    import timeutil
    from machine.graph import core as graph
    from machine.store import review
    there = [m for m in w['messages'] if m['seen'] <= now]
    w['messages'] = w['messages'][len(there):]
    pages = collections.defaultdict(list)
    for m in there:
        pages[m['account'], first and m['seen'] < now - dt.timedelta(days=7)].append(event(w, m))
    for (account, history), rows in sorted(pages.items(), key=lambda x: not x[0][1]):
        app.store.commit_page(account, {}, rows, history=history)
    with app.store.connect() as db:
        graph.ensure(db)
        for p in w['people'].values():
            review.remember_name(db, 'slack:U0' + p['number'], p['name'], None)
    with app.store.connect() as db:
        graph.build(db, app.config, timeutil.stamp())


JUDGED, WHY = 'The to-do below was written from these messages', 'Say in plain words, at most 60, what made it a no: which of its words, or what in the messages.'


class Asked:
    """A model's answers, kept by what was asked."""

    def __init__(self, folder, model, again, why=False):
        self.why, self.noes, self.reads = why, [], []
        self.folder, self.model, self.again, self.used = folder, model, again, collections.defaultdict(collections.Counter)
        folder.mkdir(parents=True, exist_ok=True)

    def __call__(self, text, model=None):
        model = model or self.model
        kept = self.folder / (hashlib.sha256(json.dumps([model, self.again, text]).encode()).hexdigest()[:32] + '.txt')
        if not kept.exists():
            for turn in range(4):
                try:
                    kept.write_text(run.ask(text, model, self.used[model]), encoding='utf-8')
                    break
                except (OSError, ValueError):
                    if turn == 3:
                        raise
                    time.sleep(5 * (turn + 1))
        said = kept.read_text(encoding='utf-8')
        if 'which others may have counted on' in text:
            self.reads.append(said)
        if self.why and JUDGED in text and not WHY in text and re.search(r'"(open|sure|right)": ?false', said):
            self.noes.append((re.search(r'The to-do:.*', text, re.S)[0], said, self(f'{text}\n\nYou answered: {said}\n{WHY} Answer JSON only: {{"why": ""}}')))
        return said


def one(path, asked):
    """[(case, what was shown for it, why each thing that is missed is)]."""
    import machine.main as machine_main
    import timeutil
    from machine import locale_prefs
    from machine.routines import counts_on
    from machine.store import findings, matters
    w, shown, trace = read(path), [], []
    with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(open(os.devnull, 'w')):
        config = {'accounts': list(w['accounts'].values()), 'owner_name': w['owner'], 'language': w['language'], 'people_known': True, 'database': str(Path(folder) / 'm.sqlite')}
        app = object.__new__(machine_main.App)
        app.store, app.config, app.fleet = machine_main.Store(Path(config['database'])), config, None
        app.store.accounts, app.store.config = config['accounts'], config
        locale_prefs._current['language'] = w['language']
        findings.CHANGES_A_DAY, findings.CHANGES_OPEN = 99, 99
        key_of = lambda db, ids: {r['source_id'] for r in db.execute('SELECT source_id FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([i for i in ids if i]),))}  # noqa: E731
        go, kept_rows = type(app)._consequences, counts_on.kept
        named = {}

        def kept(answer, change):
            out = kept_rows(answer, change)
            named[change['key']] = {'answer': answer, 'rows': out}
            return out

        def looked(change):
            end = go(app, change)
            with app.store.connect() as db:
                finding = (app._seen(db).get(change['key']) or {}).get('finding')
                sid, lines = matters.of_finding(db, finding) if finding and end in ('shown', 'again') else (None, [])
                row = db.execute('SELECT title,body FROM suggestions WHERE id=?', (sid,)).fetchone() if sid else None
                trace.append({'from': key_of(db, [change['event_id'], *(change.get('settles') or ())]), 'kind': change['kind'], 'apart': bool(change.get('apart')), 'end': end, 'rows': [(r['what'], r['sure'], f"{r['who']} {r['name']} {r['words'][:600]}") for r in change['rows']],
                              'quote': change.get('quote', ''), 'named': named.get(change['key']), 'title': row and f"{row['title']} | {row['body']}", 'todo': sid, 'lines': lines})
            return end
        app._consequences, counts_on.kept = looked, kept
        try:
            for n, now in enumerate(w['moments']):
                timeutil.pin(now)
                fill(app, w, now, not n)
                adapter.play(app, 'c', now, asked)
            with app.store.connect() as db:
                from machine.routines import consequences
                heard = {k: v for i, v in consequences.heard(db).items() for k in key_of(db, [int(i)])}
                promised = key_of(db, [r[0] for r in db.execute('SELECT event_id FROM promises')])
        finally:
            counts_on.kept = kept_rows
            timeutil.PINNED = None
    for case in w['cases']:
        its = [t for t in trace if t['from'] & set(case['change'])]
        up = [t for t in its if t['title']]
        says = lambda what, of: re.search(what, of, re.I)  # noqa: E731
        lines = [(x['ask'], f"{x['text']} {x['step']}") for t in up for x in t['lines']] + [(True, t['title']) for t in up]
        missed = []
        for need in case['need']:
            if any(says(need, text) for _, text in lines):
                continue
            rows = [r for t in its for r in t['rows'] if says(need, r[2])]
            missed.append((need, 'not read' + (' (a promise)' if set(case['change']) & promised else '') if not set(case['change']) & set(heard) and not its else 'no change seen' if not its else
                           'not among the rows' if not rows else 'not named' if not any(says(need, f"{r['who']} {r['name']} {r['words'][:600]}") for t in its for r in ((t['named'] or {}).get('rows') or ())) and any(t['named'] for t in its) else
                           'not in a line: ' + ', '.join(t['end'] for t in its)))
        wrong = (['SHOWN: ' + ' / '.join(t['title'] for t in up)] if case['quiet'] and up else []) + (['SURE, IS A QUESTION'] if case['ask'] and any(not a for a, _ in lines) else []) + (['DOUBLE'] if len(up) - sum(t['apart'] for t in up) > 1 and len({t['todo'] for t in up}) > 1 else [])
        shown.append({'case': case, 'up': up, 'its': its, 'missed': missed, 'wrong': wrong})
    other = [t for t in trace if t['title'] and not any(t['from'] & set(c['change']) for c in w['cases'])]
    return shown, other


def showed(*_):
    pass


run.showed = showed


def main():
    args = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument('--model', required=True)
    args.add_argument('--only', default='')
    args.add_argument('--kept', type=Path, default=Path.home() / '.cache/what-follows-answers')
    args.add_argument('--again', type=int, default=1)
    args.add_argument('--show', action='store_true')
    args.add_argument('--why', action='store_true', help='asks the judge why, for each no')
    args = args.parse_args()
    fence.close()
    adapter.HISTORY = True
    asked, right, quiet, things = Asked(args.kept, args.model, args.again, args.why), collections.Counter(), collections.Counter(), collections.Counter()
    for path in sorted((HERE / 'lived').glob('*.world')):
        if args.only and path.stem not in args.only.split(','):
            continue
        shown, other = one(path, asked)
        for x in shown:
            case, ok = x['case'], not x['missed'] and not x['wrong']
            (quiet if case['quiet'] else right).update({'all': 1, 'ok': int(ok)})
            things.update({'all': len(case['need']), 'ok': len(case['need']) - len(x['missed'])})
            print(f"{'ok   ' if ok else 'WRONG' if x['wrong'] else 'MISS '} {case['id']}: " + '; '.join([*x['wrong'], *(f'{need}: {why}' for need, why in x['missed'])]))
            if args.show or x['wrong']:
                for t in x['its']:
                    print(f"      {t['kind']}{' apart' if t['apart'] else ''} [{t['quote']}] {t['end']} rows={[(a, b, c[:50]) for a, b, c in t['rows']]}\n        named {json.dumps((t['named'] or {}).get('answer'), ensure_ascii=False)}")
                    print(f"        {t['title']}" + ''.join(f"\n          {'?' if l['ask'] else '-'} {l['text']} [{l['step']}]" for l in t['lines']))
        for t in other:
            print(f"OTHER {path.stem}: {t['kind']} {sorted(t['from'])} {t['title']}")
    for todo, said, why in asked.noes:
        print(f"NO {said}\n{todo}\n  because {json.loads(why).get('why')}")
    for said in asked.reads if args.show else ():
        print('READ', said)
    cost = sum(u['input_tokens'] * PRICE.get(m, (1, 5))[0] + u['output_tokens'] * PRICE.get(m, (1, 5))[1] for m, u in asked.used.items()) / 1e6
    print(f"shown {right['ok']} of {right['all']}, things {things['ok']} of {things['all']}, silent {quiet['ok']} of {quiet['all']}, ${cost:.3f}", {m: dict(u) for m, u in asked.used.items()})


if __name__ == '__main__':
    main()
