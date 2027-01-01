"""The made-up Machines of evals/proactive, read and checked: held-out/<part>-<language>.world is what the person has, .key what is
right. Nothing of a .key may reach what is measured.

A .world file, one thing a line:
    owner: name | what they do | language | the moment of the look back (h) or of the offers (w)
    account: id service boundary own address
    person: id | name | mail address
    @key account when[/until] from>to[,to] #thread flags | subject
    the text, one or more lines
    ~ person account how many, since when      then one line of small talk each: one person with a hundred times the messages
Chats need no thread: one person, #channel or %group:number of people. Flags: auto, auto=machine (The Machine sent it itself),
auto=reply, auto=forward, bulk, voice, att=file. A calendar event has seen= (when it was put in, or moved), who= and replaces=
(the event it moves). Times are the owner's."""
import datetime as dt
import hashlib
import json
import random
import re
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
SET = HERE / 'held-out'
ZONE = ZoneInfo('Europe/Amsterdam')
PARTS, LANGUAGES = ('h', 'c', 'w'), ('en', 'nl', 'fr', 'de', 'es', 'pt')
KINDS = ('right', 'wrong', 'already', 'solved', 'conflict', 'stale', 'dismissed')
FROZEN = ('cases.py', 'score.py', 'judge.md', 'judge-check.jsonl')  # besides every file of held-out/


def when(text):
    return dt.datetime.fromisoformat(text).replace(tzinfo=ZONE)


def message(line):
    head, _, subject = line[1:].partition(' | ')
    key, account, at, *rest = head.split()
    at, _, until = at.partition('/')
    m = {'key': key, 'account': account, 'at': when(at), 'subject': subject.strip(), 'from': None, 'to': [], 'flags': {}, 'lines': []}
    if until:
        m['until'] = when(at[:10] + 'T' + until)
    for word in rest:
        if re.fullmatch(r'#[\w-]+', word):
            m['thread'] = word[1:]
        elif re.match(r'\w+>', word):
            m['from'], _, to = word.partition('>')
            m['to'] = to.split(',')
        elif word.startswith('%'):
            m['group'] = word[1:]
        else:
            name, _, value = word.partition('=')
            m['flags'][name] = value or True
    for to in [t for t in m['to'] if t[0] in '#%']:
        m['to'].remove(to)
        m['group' if to[0] == '%' else 'channel'] = to[1:]
    m['seen'] = when(m['flags']['seen']) if 'seen' in m['flags'] else m['at']
    return m


def chatter(who, account, many, since, until, lines, seed):
    """Small talk with one person, both ways, the same on every run."""
    pick, out, start = random.Random(seed), [], when(since + 'T08:00')
    span = (until - dt.timedelta(days=1) - start).days
    for n in range(many):
        at = start + dt.timedelta(days=pick.randrange(span), minutes=pick.randrange(14 * 60))
        mine = pick.random() < .45
        out.append({'key': f'~{n}', 'account': account, 'at': at, 'seen': at, 'subject': '', 'from': 'me' if mine else who,
                    'to': [who if mine else 'me'], 'flags': {}, 'body': pick.choice(lines)})
    return out


def world(part, language, folder=SET):
    text = (folder / f'{part}-{language}.world').read_text(encoding='utf-8')
    w = {'part': part, 'language': language, 'accounts': {}, 'people': {}, 'messages': []}
    talk = None
    for line in text.splitlines():
        if talk:
            talk[-1].append(line) if line.strip() else None
        elif line.startswith('owner: '):
            name, does, _, at = (x.strip() for x in line[7:].split('|'))
            w.update(owner=name, does=does, at=when(at))
        elif line.startswith('account: '):
            ident, service, rest = line[9:].split(' ', 2)
            boundary, _, address = rest.rpartition(' ')
            w['accounts'][ident] = {'id': ident, 'service': service, 'boundary': boundary, 'address': address}
        elif line.startswith('person: '):
            ident, name, address = (x.strip() for x in line[8:].split('|'))
            w['people'][ident] = {'id': ident, 'name': name, 'email': address}
        elif re.match(r'@\w+ \w+ \d{4}-', line):  # a text may start with @ too
            w['messages'].append(message(line))
        elif line.startswith('~ '):
            _, who, account, many, since = line.split()
            talk = [who, account, int(many), since, []]
        elif w['messages'] and line.strip():
            w['messages'][-1]['lines'].append(line)
    for m in w['messages']:
        m['body'] = '\n'.join(m.pop('lines'))
    if talk:
        w['messages'] += chatter(*talk[:4], w['at'], talk[4], f'{part}-{language}')
    w['messages'].sort(key=lambda m: (m['seen'], m['key']))
    return w


def key(part, language, folder=SET):
    return [json.loads(line) for line in (folder / f'{part}-{language}.key').read_text(encoding='utf-8').splitlines() if line.strip()]


def moments(w, cases):
    """When something is asked: once for h and w, after every change for c."""
    return sorted({when(c['at']) for c in cases}) if w['part'] == 'c' else [w['at']]


def problems(w, cases):
    """What is wrong with a set itself: a key that isn't there, evidence from after the moment, a person nobody knows."""
    by, out = {}, []
    for m in w['messages']:
        if m['key'] in by:
            out.append(f"{m['key']} twice")
        by[m['key']] = m
        people = [p for p in (m['from'], *m['to'], *str(m['flags'].get('who') or '').split(',')) if p and p != 'me']
        out += [f"{m['key']}: no person {p}" for p in people if p not in w['people']]
        if m['account'] not in w['accounts']:
            out.append(f"{m['key']}: no account {m['account']}")
        if m['flags'].get('replaces') and m['flags']['replaces'] not in by:
            out.append(f"{m['key']}: replaces nothing")
    names = {c['id'] for c in cases}
    for c in cases:
        at = when(c['at']) if c.get('at') else w['at']
        used = [*c.get('keys', ()), *c.get('change', ()), *c.get('acts', ()), *c.get('left', ()), *c.get('starts', {}), *c.get('starts', {}).values(),
                *(k for group in c.get('need', ()) for k in group), *c.get('seed', {}).get('keys', ()),
                *(k for what in ('certain', 'maybe', 'across', 'not') for s in c.get(what, ()) for k in s['keys'])]
        for k in used:
            if k not in by:
                out.append(f"{c['id']}: no message {k}")
            elif by[k]['seen'] > at:
                out.append(f"{c['id']}: {k} is from after its moment")
        told = [*c.get('to', ()), *c.get('never_to', ()), *(p for what in ('certain', 'maybe', 'across', 'not') for s in c.get(what, ()) for p in s['to'])]
        out += [f"{c['id']}: no person {p}" for p in told if p and p not in w['people']]
        if c['kind'] not in KINDS or c['show'] not in (True, False, None):
            out.append(f"{c['id']}: kind or show")
        if c['show'] is False and not c.get('why'):
            out.append(f"{c['id']}: silent without a why")
        if c['show'] and not (c.get('do') or c.get('certain')) or c['show'] and not c.get('half'):
            out.append(f"{c['id']}: what is right, or half right?")
        if c.get('second') and c['second'] not in names:
            out.append(f"{c['id']}: no case {c['second']}")
    return out


def hashes():
    files = [HERE / name for name in FROZEN] + sorted(SET.iterdir())
    return ''.join(f'{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(HERE).as_posix()}\n' for f in files)


def frozen():
    return (HERE / 'FROZEN').read_text() == hashes()
