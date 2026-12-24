"""Made-up data for the Machine Core benchmarks: fills a real app database through the app's own store code.

    python3 bench/core/data.py small|medium|large|stress FOLDER [--seed 7] [--rows N] [--no-todos]
    python3 bench/core/data.py no-statistics FOLDER      an older store, made with ANALYZE, as a real Machine's: without

The same size and seed give the same messages, people and threads every time. The clock is pinned at NOW, so a store
made last week still holds "yesterday's" mail: every benchmark that opens it calls clock() first.

    small    5,000 messages, a new user: one mailbox and a calendar, a year back, the last 7 days as signals
    medium   100,000: two mailboxes, two calendars, Slack, WhatsApp, two years, the last 60 days as signals
    large    600,000: also Teams, Telegram, Signal and LinkedIn, four years, the last 120 days as signals
    stress   3,000,000 rows, eight years, no to-dos and no Graph: for scans, indexes and file sizes only

What is in it: conversations of one to 150 mails with replies and cc, a part with the quoted history still under them,
newsletters and notices (half of a mailbox), one-to-one and group chats in bursts, weekly and single meetings, and the
same people over several channels (work and private address, phone, Slack, Telegram). Everything is invented; addresses
end in .example. Nothing is read from any real Machine.

From Python:  import data; store, config = data.open_store(folder)   (made earlier)
              store, config = data.make(folder, 'small', seed=7)"""
import argparse
import bisect
import contextlib
import datetime as dt
import hashlib
import json
import os
import random
import sqlite3
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NOW = dt.datetime(2026, 12, 22, 9, tzinfo=dt.timezone.utc)
OWNER, OWNER_HOME, OWNER_NAME = 'sam@harbor.example', 'sam.rivers@mail.example', 'Sam Rivers'
SIZES = {  # messages, days back, days that are signals, people, to-dos
    'small': (5_000, 365, 7, 400, 25),
    'medium': (100_000, 730, 60, 5_000, 400),
    'large': (600_000, 1460, 120, 20_000, 2_000),
    'stress': (3_000_000, 2920, 120, 60_000, 0),
}
SHARES = {  # which part of the messages comes from which account
    'small': {'work-gmail': .92, 'work-calendar': .08},
    'medium': {'work-gmail': .46, 'home-gmail': .14, 'work-slack': .16, 'home-whatsapp': .17, 'work-calendar': .05, 'home-calendar': .02},
    'large': {'work-gmail': .42, 'home-gmail': .13, 'work-slack': .14, 'home-whatsapp': .15, 'work-teams': .05, 'home-telegram': .04,
              'home-signal': .01, 'work-linkedin': .01, 'work-calendar': .04, 'home-calendar': .01},
}
SHARES['stress'] = SHARES['large']
FIRST = ('Ann Bo Kim Lou Max Noa Pat Rae Sid Tom Uma Vic Wes Yin Zoe Ari Bea Cal Dee Eli Fay Gus Hal Ivy Jo Kai Lia Mo Ned Oli Priya Quentin '
         'Rosa Stefan Tariq Ursula Viktor Wanda Xavi Yara Zeno Anouk Bram Céline Dries Elif Femke Giulia Hanne Ines Jonas Katya Luis Maud').split()
LAST = ('Lee Park Bell Ray Moss Wu Dahl Ford Gray Hale Ives Kemp Lund Mars Nash Orr Pike Quinn Reed Stone Tate Vale West York Zane Aerts Bauer '
        'Costa Dubois Eriksen Fischer Garcia Haddad Ito Jansen Kowalski Lopez Meyer Novak Okoro Peeters Rossi Silva Turan Ueda Verhoeven Weiss '
        'Yilmaz Zeman Almeida Brandt Claes Demir Engel Farkas Greco Horvat').split()
APPS = {'gmail.message': 'gmail', 'calendar.event': 'calendar', 'slack.message': 'slack', 'whatsapp.message': 'whatsapp', 'teams.message': 'teams',
        'telegram.message': 'telegram', 'signal.message': 'signal', 'linkedin.message': 'linkedin'}


def clock():
    """The app's clock at NOW, for every process that makes or opens this data."""
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    import timeutil
    timeutil.pin(NOW)


def accounts(size):
    out = []
    for name in SHARES[size]:
        side, service = name.split('-')
        work = side == 'work'
        out.append({'id': name, 'service': service, 'boundary': 'work:Harbor' if work else 'personal:me', 'transport': 'made-up',
                    'email': OWNER if work else OWNER_HOME, 'slack_host': 'harbor.example', 'user_id': 'U00OWNER'})
    return out


def config(folder, size):
    """A config for assistant.App on this data: no sign-in, no program, no model, nothing that can reach outside."""
    folder = Path(folder)
    credentials = {}
    for name in ('api-token', 'owner-token'):
        path = folder / name
        if not path.exists():
            path.write_text('ab' * 24)
            path.chmod(0o600)
        credentials[name] = str(path)
    return {'database': str(folder / 'events.sqlite'), 'openclaw_workspace': str(folder / 'workspace'), 'owner_name': OWNER_NAME, 'timezone': 'Europe/Brussels',
            'accounts': accounts(size), 'telegram_owner': '', 'tailscale_owner': OWNER, 'dashboard_host': 'machine.example:8443', 'dashboard_path': '/',
            'dashboard_aliases': [], 'port': 0, 'http_timeout': 1, 'app_dir': str(ROOT), 'openclaw': '/nonexistent/openclaw', 'node': '/nonexistent/node',
            'gog': '/nonexistent/gog', 'wacli': '/nonexistent/wacli', 'openclaw_state': str(folder / 'openclaw.sqlite'), 'agent_db': str(folder / 'agent.sqlite'),
            'delivery_enabled': False, 'digest_at': '08:30', 'bootstrap_days': 7, 'poll_seconds': 300, 'credentials': credentials,
            'embeddings': {'enabled': False}, 'enrichment': {'enabled': False}, 'browser_cdp_url': 'http://127.0.0.1:9'}


class Text:
    """Words that repeat as real ones do (a few very often, most hardly ever), so the search index gets a real shape."""

    def __init__(self, seed, words=40_000):
        rnd = random.Random(f'words-{seed}')
        starts, ends = 'b c d f g h j k l m n p r s t v w st tr br pl gr sh ch'.split(), ['', 'n', 'r', 's', 't', 'l', 'm', 'nd', 'st', 'rk']
        seen = {}
        while len(seen) < words:
            seen.setdefault(''.join(rnd.choice(starts) + rnd.choice('aeiou') + (rnd.choice(ends) if rnd.random() < .5 else '')
                                    for _ in range(rnd.choice((1, 2, 2, 3, 3, 4)))))
        self.words, total, self.odds = list(seen), 0.0, []
        for n in range(words):
            total += 1 / (n + 2.7)
            self.odds.append(total)

    def some(self, rnd, count):
        words, odds, last, top = self.words, self.odds, len(self.odds) - 1, self.odds[-1]
        out = [words[min(last, bisect.bisect(odds, rnd.random() * top))] for _ in range(count)]
        for n in range(0, count, 11):  # sentences
            out[n] = out[n].capitalize()
            if n:
                out[n - 1] += '.\n\n' if n % 55 == 0 else '.'
        return ' '.join(out)

    def length(self, rnd, middle, most):
        """How many words: the middle one is `middle`, with a long tail."""
        return max(1, min(most, int(rnd.lognormvariate(0, .9) * middle)))


VERSION = 2  # 2: thousands of names instead of 3,000 pairs; Slack and Teams chats of two marked as the connectors mark them


def name(n):
    """Person n's names. A few first names are common and most are rare, some 1,800 of them; 9,000 last names. The shares are
    a guess, not taken from real contacts."""
    rnd = random.Random(f'name-{n}')
    a, b, c = ('Ma Le Jo Sa An Ka Ti No El Ro Da Mi Lu Fe Ha Be Vi So Ni Ta'.split(), 'ri na mi la vo de ra li ne to sha bi ko lle re'.split(),
               ' n s a k r'.split(' '))
    k = int(1800 * rnd.random() ** 2.2)
    first = FIRST[k] if k < len(FIRST) else a[k % 20] + b[k // 20 % 15] + c[k // 300 % 6]
    k = int(9000 * rnd.random() ** 1.6)
    last = LAST[k] if k < len(LAST) else a[k % 20] + b[k // 20 % 15] + b[k // 300 % 15] + ('n', 's')[k // 4500]
    return first, last


class Person:
    __slots__ = ('n', 'name', 'work', 'home', 'phone', 'slack')

    def __init__(self, n, companies):
        first, last = name(n)
        plain = first.lower().replace('é', 'e')
        colleague = n < 40
        self.n, self.name = n, f'{first} {last}'
        self.work = f'{plain}.{last.lower()}{n if n >= 400 else ""}@' + ('harbor.example' if colleague else f'co{n % companies}.example')
        self.home = f'{plain}{last.lower()}{n}@mail.example' if n % 4 == 0 else None
        self.phone = f'3247{n:07d}'
        self.slack = f'U{n:08d}'


class Maker:
    """The messages of one size and seed, month by month, oldest first: pages() yields (account, history, events)."""

    def __init__(self, size, seed=7, rows=None):
        self.size, self.seed = size, seed
        self.count, self.days, self.live, people, self.todos = SIZES[size]
        self.count = rows or self.count
        self.people = [Person(n, max(20, people // 6)) for n in range(people)]
        self.text = Text(seed)
        self.lists = [(f'{self.text.words[900 + n * 13].title()} News', f'news{n}@list{n % 150}.example') for n in range(min(400, 20 + people // 20))]
        self.groups = [[self.pick(random.Random(f'group-{seed}-{n}')) for _ in range(3 + n % 14)] for n in range(max(5, people // 60))]
        self.channels = [f'{self.text.words[2000 + n * 7]}-{self.text.words[300 + n]}' for n in range(max(4, min(120, people // 40)))]

    def pick(self, rnd):
        """Someone: a few people come back all the time, most once or twice."""
        return self.people[min(len(self.people) - 1, int(len(self.people) * rnd.random() ** 3.2))]

    def pages(self, page=500):
        months = max(1, self.days // 30)
        weights = [1 + 1.5 * m / months for m in range(months)]  # a mailbox grows
        for month in range(months):
            begins = NOW - dt.timedelta(days=self.days * (months - month) / months)
            seconds = self.days * 86400 / months
            for account, share in SHARES[self.size].items():
                # its own dice per month and account, so a page never depends on the ones before it
                rnd = random.Random(f'{self.seed}-{month}-{account}')
                want = round(self.count * share * weights[month] / sum(weights))
                make = getattr(self, account.split('-')[1])
                events = []
                while len(events) < want:
                    events += make(rnd, account, begins + dt.timedelta(seconds=rnd.random() * seconds), f'{month}-{len(events)}')
                events = [e for e in events[:want] if e['occurred_at'] < NOW.isoformat() or e['kind'] == 'calendar.event']
                events.sort(key=lambda e: (e['occurred_at'], e['source_id']))
                line = (NOW - dt.timedelta(days=self.live)).isoformat()
                for history in (True, False):
                    part = [e for e in events if (e['occurred_at'] < line) == history]
                    for start in range(0, len(part), page):
                        yield account, history, part[start:start + page]

    @staticmethod
    def event(account, kind, source_id, at, title, body, metadata):
        return {'account_id': account, 'source_id': source_id, 'kind': kind, 'occurred_at': at.isoformat(), 'title': title[:1000], 'body': body[:40000],
                'metadata': metadata, 'deleted': False}

    def gmail(self, rnd, account, at, key):
        text, own = self.text, OWNER if account.startswith('work') else OWNER_HOME
        me, dice = f'{OWNER_NAME} <{own}>', rnd.random()
        if dice < .62:  # one in three of these stays single; conversations below bring several mails each
            name, address = self.lists[int(len(self.lists) * rnd.random() ** 1.7)]
            body = text.some(rnd, text.length(rnd, 260, 4000)) + '\n\nYou get this because you signed up. Unsubscribe any time. ' + text.words[77] * 3
            meta = {'from': f'{name} <{address}>', 'to': own, 'cc': '', 'date': at.isoformat(), 'message-id': f'<{key}@list.example>', 'in-reply-to': '',
                    'thread_id': f'l{key}', 'message_id': f'{account}-{key}', 'labels': ['INBOX', rnd.choice(('CATEGORY_PROMOTIONS', 'CATEGORY_UPDATES'))],
                    'list_unsubscribe': True, 'list_id': f'<{address}>', 'source_url': f'https://mail.example/#all/l{key}'}
            return [self.event(account, 'gmail.message', f'{account}-{key}', at, text.some(rnd, rnd.randint(4, 10)), body, meta)]
        first = self.pick(rnd)
        others = [self.pick(rnd) for _ in range(min(9, int(rnd.paretovariate(1.6)) - 1))]
        subject, out, last, ids = text.some(rnd, rnd.randint(2, 8)), [], '', []
        for n in range(min(150, int(rnd.paretovariate(1.15)))):
            mine = rnd.random() < (.25 if n == 0 else .42)
            writer = first if n == 0 or not others or rnd.random() < .6 else rnd.choice(others)
            address = writer.home if writer.home and account.startswith('home') else writer.work
            sender = me if mine else f'{writer.name} <{address}>'
            to = f'{first.name} <{first.work}>' if mine else me
            body = text.some(rnd, text.length(rnd, 60, 1500)) + '\n\n' + (OWNER_NAME if mine else writer.name)
            if n and rnd.random() < .15:  # the quoted history a client wrote in a way the app does not cut
                body += '\n\n' + '\n'.join('> ' + line for line in last.splitlines())
            message = f'{key}.{n}'
            meta = {'from': sender, 'to': to, 'cc': ', '.join(f'{p.name} <{p.work}>' for p in others), 'date': at.isoformat(),
                    'message-id': f'<{message}@harbor.example>', 'in-reply-to': ids[-1] if ids else '', 'thread_id': f't{account[0]}{key}',
                    'message_id': f'{account}-{message}', 'labels': ['SENT'] if mine else ['INBOX', 'IMPORTANT'] if rnd.random() < .5 else ['INBOX'],
                    'source_url': f'https://mail.example/#all/t{key}'}
            ids.append(meta['message-id'])
            out.append(self.event(account, 'gmail.message', f'{account}-{message}', at, ('Re: ' if n else '') + subject, body, meta))
            last, at = body[-6000:], at + dt.timedelta(seconds=rnd.expovariate(1 / 40000) + 60)
        return out

    def calendar(self, rnd, account, at, key):
        at = at.replace(minute=rnd.choice((0, 15, 30, 45)), second=0, microsecond=0, hour=rnd.randint(7, 16))
        guests = [] if account.startswith('home') and rnd.random() < .6 else [self.pick(rnd) for _ in range(min(12, int(rnd.paretovariate(1.3))))]
        title, times, out = self.text.some(rnd, rnd.randint(2, 6)), rnd.choice((1, 1, 1, 4)), []
        own = OWNER if account.startswith('work') else OWNER_HOME
        for n in range(times):
            start, end = at + dt.timedelta(days=7 * n), at + dt.timedelta(days=7 * n, minutes=rnd.choice((30, 45, 60)))
            people = [{'email': own, 'self': True, 'responseStatus': 'accepted'}] + [{'email': g.work, 'displayName': g.name, 'responseStatus': 'accepted'} for g in guests]
            body = self.text.some(rnd, 30) + '\nParticipants: ' + ', '.join(p['email'] for p in people)
            meta = {'start': {'dateTime': start.isoformat()}, 'end': {'dateTime': end.isoformat()}, 'end_at': end.isoformat(), 'all_day': False,
                    'timezone': 'Europe/Brussels', 'status': 'confirmed', 'updated': (at - dt.timedelta(days=4)).isoformat(), 'location': None,
                    'organizer': {'email': own}, 'attendees': people, 'recurring_event_id': f'r{key}' if times > 1 else None, 'original_start': None,
                    'source_url': f'https://calendar.example/{key}', 'ical_uid': f'{key}@calendar.example', 'truncated': False,
                    'created': (at - dt.timedelta(days=5)).isoformat()}
            out.append(self.event(account, 'calendar.event', f'{account}-{key}.{n}', start, title, body, meta))
        return out

    def chat(self, rnd, at, words=9):
        """A burst of chat lines: when, whether the owner wrote it, its text."""
        for _ in range(min(120, 1 + int(rnd.paretovariate(.9)))):
            yield at, rnd.random() < .42, self.text.some(rnd, self.text.length(rnd, words, 200))
            at += dt.timedelta(seconds=5 + rnd.expovariate(1 / 240))

    def room(self, rnd):
        """(group number or None, the people in it): a group half of the time."""
        if rnd.random() < .5:
            n = int(len(self.groups) * rnd.random() ** 2)
            return n, self.groups[n]
        return None, [self.pick(rnd)]

    def slack(self, rnd, account, at, key):
        direct = rnd.random() < .45
        who = [self.people[int(40 * rnd.random() ** 1.5) % len(self.people)] for _ in range(1 if direct else 6)]
        n = who[0].n if direct else int(len(self.channels) * rnd.random() ** 2)
        channel, name = (f'D{n:08d}', f'DM {who[0].slack}') if direct else (f'C{n:08d}', self.channels[n])
        root, out = None, []
        for i, (at, mine, body) in enumerate(self.chat(rnd, at, 14)):
            writer = rnd.choice(who)
            stamp = f'{at.timestamp():.6f}'
            root = root or stamp
            thread = root if not direct and rnd.random() < .5 else stamp
            meta = {'channel_id': channel, 'channel_name': name, 'conversation_type': 'dm' if direct else 'channel', 'user_id': 'U00OWNER' if mine else writer.slack,
                    'bot_id': None, 'subtype': None, 'message_ts': stamp, 'thread_ts': thread, 'edited_at': None, 'reply_count': 0, 'latest_reply': None,
                    'sender_display': OWNER_NAME if mine else writer.name, 'source_url': f'https://harbor.example/archives/{channel}/p{stamp}', 'truncated': False,
                    'reaction_counts': []}
            out.append(self.event(account, 'slack.message', f'{channel}:{stamp}:{key}.{i}', at, f'#{name}: {body[:80]}', body, meta))
        return out

    def phone_chat(self, kind, rnd, account, at, key):
        group, who = self.room(rnd)
        name = who[0].name if group is None else self.text.words[500 + group].title() + ' group'
        chat = ((f'{who[0].phone}@s.whatsapp.net' if group is None else f'{120363 + group}@g.us') if kind == 'whatsapp'
                else str((7_000_000 if group is None else -9_000_000) + (who[0].n if group is None else -group)))
        out = []
        for i, (at, mine, body) in enumerate(self.chat(rnd, at)):
            writer = rnd.choice(who)
            sender = None if mine else f'{writer.phone}@s.whatsapp.net' if kind == 'whatsapp' else str(7_000_000 + writer.n)
            meta = {'chat_name': name, 'chat_id': chat, 'message_id': f'{key}.{i}', 'from_me': mine, 'sender_id': sender,
                    'sender_identity': 'authenticated_account_owner' if mine else 'source_label_unverified', 'from': 'You' if mine else writer.name,
                    'sender_display': 'You' if mine else writer.name, 'edited': False, 'revoked': False, 'no_content': False, 'media_type': '',
                    'media_collected': False, 'truncated': False, 'group': group is not None, **({'chat_kind': 'dm' if group is None else 'group'} if kind != 'whatsapp' else {})}
            out.append(self.event(account, kind + '.message', hashlib.sha256(f'{account}{chat}{key}.{i}'.encode()).hexdigest(), at, name, body, meta))
        return out

    def whatsapp(self, rnd, account, at, key):
        return self.phone_chat('whatsapp', rnd, account, at, key)

    def telegram(self, rnd, account, at, key):
        return self.phone_chat('telegram', rnd, account, at, key)

    def signal(self, rnd, account, at, key):
        return self.phone_chat('signal', rnd, account, at, key)

    def teams(self, rnd, account, at, key):
        group, who = self.room(rnd)
        name = who[0].name if group is None else self.text.words[700 + group].title()
        out = []
        for i, (at, mine, body) in enumerate(self.chat(rnd, at, 12)):
            writer = rnd.choice(who)
            meta = {'chat_id': f'19:{who[0].n if group is None else "g" + str(group)}@thread', 'chat_name': name, 'message_id': f'{key}.{i}', 'from_me': mine,
                    'from': OWNER_NAME if mine else writer.name, 'from_email': OWNER if mine else writer.work, 'chat_kind': 'oneOnOne' if group is None else 'group',
                    'sender_display': OWNER_NAME if mine else writer.name, 'to': [p.work for p in who[:25]] if mine else [OWNER]}
            out.append(self.event(account, 'teams.message', f'teams:{key}.{i}', at, f'{name}: {body[:60]}', body, meta))
        return out

    def linkedin(self, rnd, account, at, key):
        who, out = self.pick(rnd), []
        for i, (at, mine, body) in enumerate(self.chat(rnd, at, 25)):
            meta = {'chat_name': who.name, 'from': OWNER_NAME if mine else who.name, 'headline': 'Works at ' + who.work.split('@')[1], 'conversation_id': f'li-{who.n}',
                    'from_me': mine, 'source_url': f'https://linkedin.example/messaging/{who.n}'}
            out.append(self.event(account, 'linkedin.message', f'li-{key}.{i}', at, who.name, body, meta))
        return out


def fill(store, maker, say=lambda *_: None):
    """Every page through Store.commit_page; {'messages', 'seconds'}."""
    began, kept = time.monotonic(), 0
    for account, history, events in maker.pages():
        kept += store.commit_page(account, None if history else {}, events, record_sync=False, history=history)
        if kept // 50_000 != (kept - len(events)) // 50_000:
            say(f'{kept:,} messages, {time.monotonic() - began:.0f} s')
    return {'messages': kept, 'seconds': round(time.monotonic() - began, 1)}


def todos(store, maker):
    """To-dos on recent mail and chats: 25 stay open, the rest is done; every other one with a decision long ago."""
    rnd = random.Random(f'todos-{maker.seed}')
    with store.connect() as db:
        rows = [r[0] for r in db.execute("SELECT id FROM events WHERE history=0 AND kind<>'calendar.event' AND json_extract(metadata,'$.list_id') IS NULL "
                                         'ORDER BY occurred_at DESC LIMIT ?', (maker.todos * 4,))]
    made = 0
    for n in range(min(maker.todos, len(rows) // 2)):
        title, body = maker.text.some(rnd, rnd.randint(3, 8))[:88], maker.text.some(rnd, rnd.randint(10, 60))[:690]
        about = rows[n * 2:n * 2 + rnd.randint(1, 2)]
        with store.connect() as db:
            there = db.execute('SELECT status FROM suggestions WHERE dedupe_key=?', (f'bench-{n}',)).fetchone()
        if not there:  # there: a run that was cut off goes on where it was
            store.suggest(f'bench-{n}', title, body, about)
        made += 1
        if n >= 25 and not (there and there[0] == 'completed'):
            with store.connect() as db:
                name = db.execute('SELECT id FROM suggestions WHERE dedupe_key=?', (f'bench-{n}',)).fetchone()
            if name:
                store.decide(name[0], 'complete', '', f'bench-done-{n}', 'dashboard')
    return made


def projects(store, maker):
    """Projects as the reviews label them: half of the recent messages in one thread of five. The Graph spreads each
    label over its thread itself."""
    rnd, names = random.Random(f'projects-{maker.seed}'), {'small': 6, 'medium': 40, 'large': 120}.get(maker.size) or max(3, len(maker.people) // 60)
    with store.connect() as db:
        ids = [db.execute('INSERT INTO projects(name,created_at) VALUES(?,?)', (f'{maker.text.words[1200 + n * 3].title()} {n}', NOW.isoformat())).lastrowid
               for n in range(names)]
        rows = db.execute("SELECT id,coalesce(json_extract(metadata,'$.thread_id'),json_extract(metadata,'$.chat_id'),json_extract(metadata,'$.channel_id')) "
                          "FROM events WHERE history=0 AND json_extract(metadata,'$.list_id') IS NULL ORDER BY id").fetchall()
        labels = [(row[0], ids[int(names * random.Random(f'{maker.seed}-{row[1]}').random() ** 1.8)], 'review', NOW.isoformat())
                  for row in rows if row[1] and random.Random(f'{row[1]}').random() < .2 and rnd.random() < .5]
        db.executemany('INSERT OR IGNORE INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,?,?)', labels)
    return len(labels)


MODEL = {'enabled': True, 'url': 'http://127.0.0.1:9', 'model': 'made-up', 'dims': 256}


def vectors(store, maker, history=False):
    """Made-up vectors for the signals (history=True: for every message), near each other when they share a thread's
    topic. For a Machine with search by meaning; the hosted ones have none. Returns how many."""
    import array
    import embeddings
    rnd = random.Random(f'vectors-{maker.seed}')
    topics = [[rnd.gauss(0, 1) for _ in range(256)] for _ in range(300)]
    pool = []
    for n in range(6000):
        v = [t + .9 * rnd.gauss(0, 1) for t in topics[n % 300]]
        size = sum(x * x for x in v) ** .5
        pool.append(array.array('f', [x / size for x in v]).tobytes())
    made = 0
    with store.connect() as db:
        embeddings.ensure(db)
        for row in db.execute('SELECT id,version,account_id,occurred_at FROM events' + ('' if history else ' WHERE history=0')).fetchall():
            topic = random.Random(f'{row[2]}{row[3][:13]}').randrange(300)
            db.execute('INSERT OR REPLACE INTO event_vectors(event_id,version,model,dims,vector) VALUES(?,?,?,?,?)',
                       (row[0], row[1], MODEL['model'], 256, pool[topic + 300 * rnd.randrange(20)]))
            made += 1
    return made


def history_into_graph(store):
    """What the Graph worker does in slices after an import: the history rows taken in for the next build."""
    from machine.store import graph_history
    with store.connect() as db:
        graph_history.ensure(db)
    while True:
        with store.connect() as db:
            if not graph_history.advance(db, (NOW - dt.timedelta(days=3650)).isoformat(), NOW.isoformat(), step=20_000):
                return


def reviewed(store):
    """The signals before the last day count as reviewed, as on a Machine that keeps up."""
    with store.connect() as db:
        db.execute('UPDATE events SET analyzed_version=version WHERE occurred_at<?', ((NOW - dt.timedelta(days=1)).isoformat(),))


def make(folder, size, seed=7, rows=None, with_todos=True, say=lambda *_: None):
    """A new store of this size in `folder` (made; must hold none yet). Returns (Store, config)."""
    clock()
    folder = Path(folder)
    if (folder / 'events.sqlite').exists():
        raise SystemExit(f'{folder} already holds a database')
    (folder / 'workspace').mkdir(parents=True, exist_ok=True)
    os.environ['HOME'] = str(folder)  # nothing of a real install is read
    import assistant
    settings, maker = config(folder, size), Maker(size, seed, rows)
    store = assistant.Store(settings['database'], protect=True)
    store.accounts = settings['accounts']
    return finish(store, settings, maker, fill(store, maker, say), with_todos), settings


def finish(store, settings, maker, made, with_todos=True):
    """What comes after the messages: reviews done, to-dos, history taken into the Graph's own rows, the counts."""
    folder, size = Path(settings['database']).parent, maker.size
    reviewed(store)
    if maker.todos and with_todos:
        made['todos'] = todos(store, maker)
    if size != 'stress':
        import graph
        history_into_graph(store)
        with store.connect() as db:  # once: the Graph's own tables are there, as on a Machine that runs
            db.isolation_level = None
            graph.build(db, settings, NOW.isoformat(), history=True)
        made['project_labels'] = projects(store, maker)
        with store.connect() as db:
            db.isolation_level = None
            graph.build(db, settings, NOW.isoformat(), history=True)
    with store.connect() as db:  # no ANALYZE: a real Machine has no statistics, and SQLite plans some queries far worse without
        made['people'] = len(maker.people)
        made['rows'] = {k: n for k, n in db.execute('SELECT kind,count(*) FROM events GROUP BY kind')}
        made['signals'] = db.execute('SELECT count(*) FROM events WHERE history=0').fetchone()[0]
    with store.connect() as db:
        db.commit()
        db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
    made.update(size=size, seed=maker.seed, version=VERSION, megabytes=(folder / 'events.sqlite').stat().st_size >> 20)
    (folder / 'made.json').write_text(json.dumps(made, indent=1))
    return store


def no_statistics(folder):
    """A store made before (or by hand) as a real Machine's is: without SQLite's statistics. Nothing may have it open."""
    with contextlib.closing(sqlite3.connect(Path(folder) / 'events.sqlite')) as db:
        gone = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE name IN ('sqlite_stat1','sqlite_stat4')")]
        if 'sqlite_stat1' in gone:
            db.execute('DROP TABLE sqlite_stat1')
        if 'sqlite_stat4' in gone:
            db.execute('DROP TABLE sqlite_stat4')
        db.commit()
    return bool(gone)


def open_store(folder):
    """(Store, config) of a folder made earlier."""
    clock()
    folder = Path(folder)
    os.environ['HOME'] = str(folder)
    import assistant
    settings = config(folder, json.loads((folder / 'made.json').read_text())['size'])
    store = assistant.Store(settings['database'])
    store.accounts = settings['accounts']
    return store, settings


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('size', choices=[*SIZES, 'no-statistics'], help='no-statistics: only take them out of the store there')
    parser.add_argument('folder')
    parser.add_argument('--seed', type=int, default=7)
    parser.add_argument('--rows', type=int)
    parser.add_argument('--no-todos', action='store_true')
    args = parser.parse_args()
    if args.size == 'no-statistics':
        raise SystemExit('taken out' if no_statistics(args.folder) else 'there were none')
    make(Path(args.folder).resolve(), args.size, args.seed, args.rows, not args.no_todos, lambda line: print(line, flush=True))
    print((Path(args.folder) / 'made.json').read_text())
