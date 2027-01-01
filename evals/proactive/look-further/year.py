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
import re
import sys
import tempfile
import types
from pathlib import Path

import run
from machine.routines import look_further

HERE = Path(__file__).resolve().parent
NAMES = 'Adel Bo Cleo Dirk Edda Finn Greta Hugo Ilse Jonah Kaat Liam Mona Nico Olga Pim Quinn Rosa Sven Tara Ugo Vera Wim Xenia Yara Zeno'.split()
LAST = 'Ackers Bolt Crane Dorn Ellis Frost Gale Hale Ivers Joss Kemp Lund Moss Nash Orr Pike Quill Rook Stone Thorn Upton Voss Wolfe York'.split()
# Whole conversations that are over, each line by turns; the first by `them` or `me`
OVER = (('them', 'Hi {me}, can you send me the {thing} before {day} {month}?', 'Here it is, see attached.', 'Got it, thanks!'), ('them', 'Could we move the call to {day} {month}?', 'Sure, moved.', 'Great, see you then.'),
        ('me', 'Shall we go ahead with the {thing} for €{sum}?', 'Yes please.', 'Ordered it today.', 'Came in this morning, all good.'), ('them', 'The {thing} costs €{sum}. Is that fine?', 'Fine for me.', 'Done, and the bill is paid, thanks!'),
        ('them', 'Dag {me}, kan je mij de {thing} bezorgen voor {day} {month}?', 'Hier is het!', 'Bedankt, alles gekregen.'), ('me', 'Dag, lukt {day} {month} voor jou?', 'Ja, dat past.', 'Top, tot dan!', 'Het was fijn je te zien!'),
        ('them', 'Hallo {me}, passt dir der {day}. {month} für das Treffen?', 'Ja, passt.', 'Danke für das Treffen heute!'), ('them', 'Hallo, schickst du mir bitte die Datei?', 'Ist im Ordner.', 'Hab sie, danke dir!'),
        ('them', 'Bonjour {me}, peux-tu relire le document avant le {day} ?', "C'est fait, je te l'ai renvoyé.", 'Bien reçu, merci !'), ('me', 'Bonjour, avez-vous reçu le paiement de {sum} euros ?', 'Oui, reçu hier. Merci !'),
        ('them', 'Hola {me}, ¿me mandas el archivo?', 'Te lo acabo de mandar.', '¡Recibido, gracias!'), ('them', 'Olá {me}, podes confirmar o dia {day}?', 'Confirmado.', 'Obrigado, até lá!'),
        ('them', 'What did you think of the {thing}?', 'Loved it, nothing to change.', 'Happy to hear that!'), ('them', 'We paid €{sum} for the {thing} on {day} {month}.', 'I see it on the account, thank you.'),
        ('me', 'Thanks for the good talk today!', 'Likewise, it was nice to meet you.'), ('them', 'For your information: the {thing} is finished and everybody has it. Nothing needed from you.',),
        ('them', 'Can you still join us on {day} {month}?', 'Sorry, I can\'t make it this time.', 'No worries, we ask somebody else.'), ('me', 'I will look at the {thing} tonight.', 'Thanks!', 'Looked at it, two small notes are in the file.', 'Both changed, we are done here.'),
        ('them', 'Is the {thing} still needed?', 'No, we can drop it.', 'Ok, dropped.'), ('them', 'Congratulations on the new place!', 'Thank you!'))
SALES = ('Hi {me}, we help companies like yours save €{sum} a month. Do you have 10 minutes before {day} {month}?', 'Dag {me}, mag ik u een offerte sturen voor nieuwe {thing}s? Deze maand 20% korting.', 'Hi {me}, just checking if you saw my last mail. Shall I call you?',
         'Guten Tag, unser Angebot über {sum} € gilt nur bis {day}. {month}. Haben Sie Interesse?', 'Bonjour, nous cherchons des partenaires dans votre région. Quand peut-on se parler ?', 'Hi {me}, would you like a free test of our {thing} tool? Just reply yes.')
NOTICES = ('Receipt {number}: we charged €{sum}.00 to your card on {month} {day}. Thank you for your order.', 'Your order {number} was delivered on {month} {day}.', 'Your invoice {number} of €{sum}.00 is paid. You do not need to do anything.',
           'You signed in from a new device on {month} {day}.', 'Your booking {number} is confirmed for {month} {day}. €{sum}.00 was paid.')
CHAT = (('On my way!', 'See you in a minute'), ('Did you see that match?', 'Yes! What a game'), ('Dinner at 7?', 'Sounds good'), ('Nice pictures!', 'Thanks!'), ('How was the trip?', 'Wonderful, we slept the whole way back'), ('Good night', 'Sleep well'),
        ('Can you bring bread?', 'Got it, home in ten'), ('Happy birthday!', 'Thank you so much!'), ('I paid you the €{sum} just now', 'Yes, it came in'), ('Is {day} {month} ok?', 'Yes, perfect'), ('Tot straks', 'Tot zo!'), ('haha', 'haha indeed'))
THINGS = 'report invoice contract plan list offer photos agenda minutes draft schedule manual'.split()
MONTHS = 'January March April June July September October November December'.split()


def said(rng, text):
    return text.format(thing=rng.choice(THINGS), day=rng.randint(1, 28), month=rng.choice(MONTHS), sum=rng.choice((45, 80, 120, 350, 900, 2400)), me=rng.me, number=f'{rng.randint(10, 99)}-{rng.randint(10000, 99999)}')


def year(cases, rng):
    """[(None, event)]: 900 mail threads of 220 people, 250 sales mails of strangers, 250 automatic notices, 200 mailings, 120 chats."""
    out, count = [], collections.Counter()
    rng.me = cases.OWNER.split()[0]
    when = lambda day: (run.NOW - dt.timedelta(days=day, minutes=rng.randint(0, 600)))  # noqa: E731
    own = lambda account: f"{cases.OWNER} <{cases.WORK if account == 'w' else cases.HOME}>"  # noqa: E731

    def add(account, kind, at, title, text, meta):
        count[account] += 1
        out.append((None, {'source_id': f'year:{account}:{count[account]}', 'account_id': account, 'kind': kind, 'occurred_at': at.isoformat(), 'title': title, 'body': text, 'deleted': False, 'metadata': meta}))

    def mail(account, at, title, text, them, thread, mine=False, **more):
        add(account, 'gmail.message', min(at, run.NOW - dt.timedelta(days=7.5)), title, text, {'from': own(account) if mine else them, 'to': them if mine else own(account), 'thread_id': thread, 'labels': ['SENT'] if mine else ['INBOX'], **more})
    people = [(f'{rng.choice(NAMES)} {rng.choice(LAST)}', f'p{n}@' + (f'firm{n % 90}.example' if n < 150 else 'gmail.com')) for n in range(220)]
    for n in range(900):
        name, address = people[min(219, int(rng.expovariate(1 / 60)))]  # a few write often
        account, at = 'w' if rng.random() < 0.65 else 'p', when(rng.uniform(12, 364))
        first, *turns = rng.choice(OVER)
        title = said(rng, 'The {thing}')
        for k, turn in enumerate(turns):
            mail(account, at, title if not k else 'Re: ' + title, said(rng, turn), f'{name} <{address}>', f'year-{n}', (first == 'me') is (k % 2 == 0), **({'in-reply-to': '<x@y>'} if k else {}))
            at += dt.timedelta(hours=rng.uniform(1, 30))
    for n in range(250):
        mail(rng.choice('wwp'), when(rng.uniform(8, 364)), rng.choice(('Quick question', 'Re: our talk', 'An idea for you', 'Partnership', 'Uw kans', 'Angebot')), said(rng, rng.choice(SALES)),
             f'{rng.choice(NAMES)} {rng.choice(LAST)} <sales{n}@pitch{n}.example>', f'sale-{n}')
        mail(rng.choice('wpp'), when(rng.uniform(8, 364)), f'Notice {n}', said(rng, rng.choice(NOTICES)), f'Shop {n % 60} <no-reply@store{n % 60}.example>', f'notice-{n}', precedence='bulk')
    for n in range(200):
        for _ in range(rng.randint(3, 12)):
            mail(rng.choice('wp'), when(rng.uniform(8, 364)), 'Your weekly news', said(rng, 'New this week: {thing} from €{sum}, until {day} {month}. Shall we send you more?'), f'Letter {n} <hello@letter{n}.example>', f'news-{n}-{rng.random()}',
                 list_unsubscribe='<https://shop.example/u>')
    for n in range(120):
        account = ('wa', 'wa', 'sl', 'li')[n % 4]
        name = f'{rng.choice(NAMES)} {rng.choice(LAST)}'
        day = rng.uniform(300, 364)
        most = {'wa': 60, 'sl': 60, 'li': 8}[account]
        for _ in range(rng.randint(3, most)):  # a few lines, days or weeks apart
            mine = rng.random() < 0.5
            began = when(day)
            for k, line in enumerate(rng.choice(CHAT)):
                at = began + dt.timedelta(minutes=10 * k)
                text = said(rng, line)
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
    p.add_argument('--places', type=int)
    p.add_argument('--cases', default='cases,thin')
    a = p.parse_args()
    files, rng = [load(f) for f in a.cases.split(',')], random.Random(a.seed)
    one = files[0]
    cases = types.SimpleNamespace(OWNER=one.OWNER, WORK=one.WORK, HOME=one.HOME, CASES=[c for f in files for c in f.CASES])
    right = [c[0] for c in cases.CASES if c[1] in run.GOOD]
    if a.spread:  # the whole conversation moves, with what was said before it
        oldest = {c[0]: max(d for d, *_ in (*c[7], *c[8].get('before', ()))) for c in cases.CASES}
        moved = {cid: max(0, min(int(n * 340 / len(right)), 355 - oldest[cid])) for n, cid in enumerate(rng.sample(right, len(right)))}
        cases.CASES = [(c[0], *c[1:7], [(d + moved.get(c[0], 0), *x) for d, *x in c[7]], {**c[8], 'before': [(d + moved.get(c[0], 0), *x) for d, *x in c[8].get('before', ())]}) for c in cases.CASES]
    if a.places:
        look_further.MOST = {k: round(v * a.places / sum(look_further.MOST.values())) for k, v in look_further.MOST.items()}
    never, picked, seen, real = {}, collections.defaultdict(dict), [], look_further.choose  # never: the candidates, and the score of each

    def choose(found, most, connections=1):
        out = real(found, most, connections)
        scores = {f[3][-1]: f[1] for f in found}
        never.update({i: f[1] for f in found for i in f[3]})
        picked[len(picked)] = {'candidates': len(found), 'read': len(out), 'lowest score read': min((scores[x[1][-1]] for x in out), default=None), 'of score': dict(sorted(collections.Counter(scores.values()).items(), reverse=True))}
        return out
    look_further.choose = choose
    with tempfile.TemporaryDirectory() as temp:
        m = run.Machine(Path(temp) / 'year.sqlite', cases, year(cases, rng))
        with m.store.connect() as db:
            total = db.execute('SELECT count(*) FROM events').fetchone()[0]
        m.go(lambda text: (seen.append(text), '{}')[1], lambda text: '{}')
        scored = {cid: never[i] for i, cid in m.case_of.items() if cid in right and i in never}
        # read as a conversation of its own; a message that only stands beside another one doesn't count
        own_lines = {int(i) for t in seen for block in re.split(r'\n(?=C\d+\b)', t) for i in re.findall(r'^E(\d+) \|', block.split('\nbeside it, in other conversations:')[0], re.M)}
        read = {cid.split(':')[0] for i, cid in m.case_of.items() if cid and i in own_lines}
    lost = [c for c in right if c not in read]
    print(json.dumps({'messages': total, 'places': a.places, 'right ones read': f'{len(right) - len(lost)} of {len(right)}', 'not read, with their score (None: no candidate)': {c: scored.get(c) for c in lost}, 'characters for the small model': sum(map(len, seen)), 'turns': len(seen)}, indent=1))
    for n, x in picked.items():
        print(n, x)


if __name__ == '__main__':
    main()
