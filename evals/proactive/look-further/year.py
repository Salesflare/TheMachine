"""How many of the right cases reach the small model in a full mailbox: cases.py and thin.py among a made-up year of some 12,000 messages in 1,500
conversations, made by code. No model is asked and nothing is graded but that.

    python3 evals/proactive/look-further/year.py [--seed 1] [--spread] [--places 300]

--spread: the right cases over the whole year, as the finder counts no age; without, on their own days, most of them in the last two months.
--places: another number of conversations read in all, in the same parts. The other conversations are like people's: most were answered or ended with
thanks, and many name a day, an amount or a question, so they compete for the same places. How many do is a guess: see SHAPES."""
import argparse
import collections
import datetime as dt
import importlib.util
import json
import random
import sys
import tempfile
import types
from pathlib import Path

import run
from machine.routines import look_further

HERE = Path(__file__).resolve().parent
NAMES = 'Adel Bo Cleo Dirk Edda Finn Greta Hugo Ilse Jonah Kaat Liam Mona Nico Olga Pim Quinn Rosa Sven Tara Ugo Vera Wim Xenia Yara Zeno'.split()
LAST = 'Ackers Bolt Crane Dorn Ellis Frost Gale Hale Ivers Joss Kemp Lund Moss Nash Orr Pike Quill Rook Stone Thorn Upton Voss Wolfe York'.split()
OPEN = ('Hi Robin, can you send me the {thing}?', 'Dag Robin, kan je mij de {thing} bezorgen voor {day} {month}?', 'Could we move the call to {day} {month}?', 'The {thing} costs €{sum}. Shall we go ahead?',
        'Bonjour Robin, voici le {thing} pour le {day} {month}.', 'Here is the {thing} we talked about.', 'Hallo Robin, passt dir der {day}. {month} für das Treffen?', 'What do you think of the {thing}?',
        'Quick update: the {thing} is moving along, nothing needed from you.', 'We paid €{sum} for the {thing} on {day} {month}.')
GO_ON = ('Sure, let me look at it.', 'That works for me.', 'I changed two lines, have a look.', 'Ja, dat is goed.', 'We talked about it with the team and everybody agrees.', 'Oui, parfait pour moi.', 'Can you also add the {thing}?',
         'The {thing} is in the folder.', 'Das klingt gut.', 'I will be there on {day} {month}.')
SHAPES = ((0.34, ('Thanks!', 'Merci !', 'Bedankt!', 'Perfect, thanks.', 'Danke dir!')),                       # how a conversation ends, and how often
          (0.33, ('Here it is, see attached.', 'Done.', 'Sent it just now.', 'Dat is in orde gebracht.', 'C’est fait.', 'Booked for {day} {month}.', 'Paid the €{sum} today.')),
          (0.19, ('See you then.', 'Tot dan!', 'À bientôt', 'Good luck with it!', 'Fine, let us leave it at that.', 'Have a nice weekend.')),
          (0.14, ('Will do.', 'Let me know what you think.', 'I will come back to you on {day} {month}.', 'Shall we talk about it next week?', 'Ok, ik bekijk het.')))
CHAT = ('haha', 'ok', 'On my way', 'Did you see that?', 'Yes!', 'Tot straks', 'Dinner at 7?', 'Sounds good', 'Nice pictures', 'How was it?', 'Good night', 'Can you bring bread?', 'At the station', 'Happy birthday!', 'See you on {day} {month}', 'I paid €{sum}')
THINGS = 'report invoice contract plan list offer photos agenda minutes draft schedule manual'.split()
MONTHS = 'January March April June July September October November December'.split()


def said(rng, text):
    return text.format(thing=rng.choice(THINGS), day=rng.randint(1, 28), month=rng.choice(MONTHS), sum=rng.choice((45, 80, 120, 350, 900, 2400)))


def year(cases, rng):
    """[(None, event)]: 1,080 mail threads of 220 people, 300 mailings and programs, 120 chats."""
    out, count = [], collections.Counter()
    when = lambda day: (run.NOW - dt.timedelta(days=day, minutes=rng.randint(0, 600)))  # noqa: E731

    def add(account, kind, at, title, text, meta):
        count[account] += 1
        out.append((None, {'source_id': f'year:{account}:{count[account]}', 'account_id': account, 'kind': kind, 'occurred_at': at.isoformat(), 'title': title, 'body': text, 'deleted': False, 'metadata': meta}))
    people = [(f'{rng.choice(NAMES)} {rng.choice(LAST)}', f'p{n}@' + (f'firm{n % 90}.example' if n < 150 else 'gmail.com')) for n in range(220)]
    for n in range(1080):
        name, address = people[min(219, int(rng.expovariate(1 / 60)))]  # a few write often
        account = 'w' if rng.random() < 0.65 else 'p'
        own = f"{cases.OWNER} <{cases.WORK if account == 'w' else cases.HOME}>"
        at, turns, mine = when(rng.uniform(8, 364)), 1 + min(8, int(rng.expovariate(1 / 2.6))), rng.random() < 0.4
        ends = rng.choices([t for _, t in SHAPES], [p for p, _ in SHAPES])[0]
        title = said(rng, 'The {thing}')
        for k in range(turns):
            text = said(rng, OPEN[rng.randrange(len(OPEN))] if k == 0 else rng.choice(ends) if k == turns - 1 else rng.choice(GO_ON))
            them = f'{name} <{address}>'
            add(account, 'gmail.message', min(at, run.NOW - dt.timedelta(days=7.5)), title if not k else 'Re: ' + title, text,
                {'from': own if mine else them, 'to': them if mine else own, 'thread_id': f'year-{n}', 'labels': ['SENT'] if mine else ['INBOX']})
            at, mine = at + dt.timedelta(hours=rng.uniform(1, 60)), not mine
    for n in range(300):
        account = rng.choice('wp')
        for _ in range(rng.randint(3, 12)):
            add(account, 'gmail.message', when(rng.uniform(8, 364)), 'Your weekly news', said(rng, 'New this week: {thing} from €{sum}, until {day} {month}. Shall we send you more?'),
                {'from': f'Shop {n} <hello@shop{n}.example>', 'to': cases.HOME, 'thread_id': f'news-{account}-{n}-{rng.random()}', 'labels': ['INBOX'], 'list_unsubscribe': '<https://shop.example/u>'})
    for n in range(120):
        account = ('wa', 'wa', 'sl', 'li')[n % 4]
        name = f'{rng.choice(NAMES)} {rng.choice(LAST)}'
        day = rng.uniform(300, 364)
        most = {'wa': 75, 'sl': 75, 'li': 10}[account]
        for _ in range(rng.randint(3, most)):  # bursts of a few lines, days or weeks apart
            mine = rng.random() < 0.5
            for k in range(rng.randint(1, 2)):
                at = when(day) + dt.timedelta(minutes=10 * k)
                text = said(rng, rng.choice(CHAT))
                if account == 'wa':
                    add(account, 'whatsapp.message', at, '', text, {'chat_id': f'3248{n:07}@s.whatsapp.net', 'chat_name': name, 'from': cases.OWNER if mine else name, 'sender_name': name, 'from_me': mine})
                elif account == 'sl':
                    add(account, 'slack.message', at, '', text, {'channel_id': f'D0YEAR{n:04}', 'conversation_type': 'dm', 'user_id': run.ME if mine else f'U0YEAR{n:04}', 'message_ts': f'{at.timestamp():.6f}'})
                else:
                    add(account, 'linkedin.message', at, '', text, {'conversation_id': f'year-{n}', 'chat_name': name, 'from': cases.OWNER if mine else name, 'from_me': mine})
                mine = not mine
            day -= rng.expovariate(1 / 7)
            if day < 8:
                break
    return out


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    import fence
    fence.close()
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--seed', type=int, default=1)
    p.add_argument('--spread', action='store_true')
    p.add_argument('--places', type=int, default=300)
    a = p.parse_args()
    one, rng = load('cases'), random.Random(a.seed)
    cases = types.SimpleNamespace(OWNER=one.OWNER, WORK=one.WORK, HOME=one.HOME, CASES=[*one.CASES, *load('thin').CASES])
    right = [c[0] for c in cases.CASES if c[1] in run.GOOD]
    if a.spread:  # the whole conversation moves, with what was said before it
        moved = {cid: int(n * 300 / len(right)) for n, cid in enumerate(rng.sample(right, len(right)))}
        cases.CASES = [(c[0], *c[1:7], [(d + moved.get(c[0], 0), *x) for d, *x in c[7]], {**c[8], 'before': [(d + moved.get(c[0], 0), *x) for d, *x in c[8].get('before', ())]}) for c in cases.CASES]
    look_further.MOST = {k: round(v * a.places / 300) for k, v in look_further.MOST.items()}
    never, picked, seen, real = {}, collections.defaultdict(dict), [], look_further.choose  # never: the candidates, and the score of each

    def choose(found, most, connections=1):
        out = real(found, most, connections)
        scores = {f[3][-1]: f[1] for f in found}
        never.update({i: f[1] for f in found for i in f[3]})
        picked[len(picked)] = {'candidates': len(found), 'read': len(out), 'lowest score read': min((scores[x[1][-1]] for x in out), default=None), 'of score': dict(sorted(collections.Counter(scores.values()).items(), reverse=True))}
        return out
    look_further.choose = choose
    plain = run.events

    def events(of):
        found, numbers = plain(of)
        return found + year(of, rng), numbers
    run.events = events
    with tempfile.TemporaryDirectory() as temp:
        m = run.Machine(Path(temp) / 'year.sqlite', cases)
        with m.store.connect() as db:
            total = db.execute('SELECT count(*) FROM events').fetchone()[0]
        m.go(lambda text: (seen.append(text), '{}')[1], lambda text: '{}')
        scored = {cid: never[i] for i, cid in m.case_of.items() if cid in right and i in never}
        read = {cid for i, cid in m.case_of.items() if cid and any(f'\nE{i} |' in t for t in seen)}
    lost = [c for c in right if c not in read]
    print(json.dumps({'messages': total, 'places': a.places, 'right ones read': f'{len(right) - len(lost)} of {len(right)}', 'not read, with their score (None: no candidate)': {c: scored.get(c) for c in lost}, 'characters for the small model': sum(map(len, seen)), 'turns': len(seen)}, indent=1))
    for n, x in picked.items():
        print(n, x)


if __name__ == '__main__':
    main()
