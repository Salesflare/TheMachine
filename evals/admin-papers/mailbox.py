"""Which mail of a large mailbox goes to Admin's reader: a made-up one of thirteen months, with the purchase mails of the frozen
sets sent again and again among offers, newsletters, notices, colleagues and customers. How many are asked about, read and
missed, and what that costs? README.md has the bar and the results. In steps, as the key may not be where the app is:

    python3 evals/admin-papers/mailbox.py make DIR              # the mailbox, about 60,000 messages
    python3 evals/admin-papers/mailbox.py next DIR prompts.json # the first questions that can be asked now (none: it is done)
    python3 evals/admin-papers/run.py --ask prompts.json --out replies.json --dollars 1     # where the key is
    python3 evals/admin-papers/mailbox.py take DIR replies.json
    python3 evals/admin-papers/mailbox.py score DIR

`make DIR hard` is the worst case for asking about a few subjects of a sender: every seller sends its offers from the address of
its orders, none marked as an offer and all with an amount and a number, and an order's subject has no number and another product
each time. `take DIR truth` answers by what was written, without a model: what is missed then was never asked about."""
import datetime as dt
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent)]
END = dt.date(2026, 6, 20)
DAYS = 395
SINCE, NEAR, STAMP = '2025-05-16', '2026-04-21', '2026-06-20T09:00:00+00:00'
SETS = ('cases', 'cases-fresh', 'cases-third', 'cases-fourth')
THINGS = {
    'en': 'desk lamp,running shoes,coffee grinder,rain jacket,garden chair,phone case,wool blanket,bike light', 'nl': 'bureaulamp,loopschoenen,koffiemolen,regenjas,tuinstoel,telefoonhoes,wollen deken,fietslamp',
    'de': 'Schreibtischlampe,Laufschuhe,Kaffeemühle,Regenjacke,Gartenstuhl,Handyhülle,Wolldecke,Fahrradlicht', 'fr': 'lampe de bureau,chaussures de course,moulin à café,veste de pluie,chaise de jardin,coque,couverture en laine,phare de vélo',
    'es': 'lámpara,zapatillas,molinillo de café,chubasquero,silla de jardín,funda de móvil,manta de lana,luz de bicicleta', 'it': 'lampada,scarpe da corsa,macinacaffè,giacca,sedia da giardino,custodia,coperta di lana,luce per bici',
    'pl': 'lampka,buty do biegania,młynek do kawy,kurtka,krzesło ogrodowe,etui,koc wełniany,lampka rowerowa', 'sv': 'skrivbordslampa,löparskor,kaffekvarn,regnjacka,trädgårdsstol,mobilskal,ullfilt,cykellampa',
    'ja': 'デスクランプ,ランニングシューズ,コーヒーミル,レインジャケット,ガーデンチェア,スマホケース,ウール毛布,自転車ライト', 'pt': 'candeeiro,ténis de corrida,moinho de café,impermeável,cadeira de jardim,capa,manta de lã,luz de bicicleta'}
OFFERS = {
    'en': ('{t}: now {p}', 'Only today: {n}% off every {t}', 'New in: the {t} everyone asks for', 'Your {t} is waiting for you', 'Last chance for the {t}', 'Our favorites for the weekend: {t}'),
    'nl': ('{t}: nu {p}', 'Alleen vandaag: {n}% korting op {t}', 'Nieuw: de {t} van het seizoen', 'Jouw {t} wacht op je', 'Laatste kans: {t}', 'Onze favorieten voor het weekend: {t}'),
    'de': ('{t}: jetzt {p}', 'Nur heute: {n}% auf {t}', 'Neu eingetroffen: {t}', 'Dein Warenkorb wartet: {t}', 'Letzte Chance: {t}', 'Unsere Lieblinge: {t}'),
    'fr': ('{t} : maintenant {p}', "Aujourd'hui seulement : -{n}% sur {t}", 'Nouveau : {t}', 'Votre panier vous attend : {t}', 'Dernière chance : {t}', 'Nos coups de cœur : {t}'),
    'es': ('{t}: ahora {p}', 'Solo hoy: {n}% de descuento en {t}', 'Novedad: {t}', 'Tu cesta te espera: {t}', 'Última oportunidad: {t}', 'Nuestros favoritos: {t}'),
    'it': ('{t}: ora {p}', 'Solo oggi: -{n}% su {t}', 'Novità: {t}', 'Il tuo carrello ti aspetta: {t}', 'Ultima occasione: {t}', 'I nostri preferiti: {t}'),
    'pl': ('{t}: teraz {p}', 'Tylko dziś: {n}% taniej, {t}', 'Nowość: {t}', 'Twój koszyk czeka: {t}', 'Ostatnia szansa: {t}', 'Nasze ulubione: {t}'),
    'sv': ('{t}: nu {p}', 'Bara idag: {n}% på {t}', 'Nyhet: {t}', 'Din varukorg väntar: {t}', 'Sista chansen: {t}', 'Våra favoriter: {t}'),
    'ja': ('{t}が今なら{p}', '本日限り：{t}が{n}%オフ', '新着：{t}', 'カートに{t}が残っています', '最終案内：{t}', '今週のおすすめ：{t}'),
    'pt': ('{t}: agora {p}', 'Só hoje: {n}% em {t}', 'Novidade: {t}', 'O seu carrinho espera: {t}', 'Última oportunidade: {t}', 'Os nossos favoritos: {t}')}
NEWS = ('The week in {w}', 'What {w} means for you', '{n} ideas about {w}', 'Why {w} is changing', 'De week in {w}', 'Das Neueste zu {w}', 'Tout savoir sur {w}', 'Lo último en {w}', 'Webinar: {w} for beginners', 'We need to talk about {w}')
TOPICS = 'cycling,interest rates,hiring,gardening,machine learning,photography,remote work,city politics,cooking,sleep,design,travel,energy prices,football,music,history,parenting,startups'.split(',')
NOTICES = ('[{x}] {who} commented on issue {i}', 'Build {i} failed on main', 'Alert {i}: response time above {n} ms', 'New sign-in to your account', 'Your code is {i}', 'Invitation: weekly planning', 'Reminder: {who} shared a document with you',
           'Statement for {m} is ready', 'You sold an item: {t}, {p}', 'New order from a customer: {p}', 'Payout of {p} is on its way', 'How was your {t}? Leave a review', '{who} mentioned you', 'Weekly report: {i} visits', 'Your payslip for {m}', 'Boarding pass for flight SK{n}4')
WORK = ('Re: planning for {m}', 'Question about the {t}', 'Meeting on Thursday?', 'Proposal for {who}', 'Our invoice {i} is still open?', 'Fwd: contract draft', 'Numbers for {m}', 'Can you approve {p} for the event?', 'Intro: {who}', 'Follow-up on our call', 'Re: quote of {p}', 'Agenda', 'Feedback on the design', 'Problem with my account')
SAYS = ('Hi Alex, can you have a look at this before Friday? I think we are nearly there.', 'Hallo Alex, zoals besproken stuur ik je de laatste versie. Laat maar weten.', 'Hallo Alex, anbei der aktuelle Stand. Passt das so für dich?',
        'Bonjour Alex, voici la suite de notre échange. Dis-moi ce que tu en penses.', 'Thanks for the call today. As discussed we would start with a small team and look at the budget of {p} later.')
WHO = 'Kim,Robin,Noor,Sam,Luca,Ines,Marek,Yuki,Lena,Tomas,Aisha,Pablo'.split(',')
MONTHS = 'January,February,March,April,May,June,July,August,September,October,November,December'.split(',')


class Mailbox:
    def __init__(self, hard=False, seed=20261228):
        self.hard, self.r, self.mails, self.buys = hard, random.Random(seed), [], 0

    def day(self):
        return END - dt.timedelta(days=self.r.randrange(DAYS))

    def price(self):
        n = self.r.randrange(500, 40000)
        return self.r.choice((f'€{n / 100:.2f}', f'${n / 100:.2f}', f'{n // 100},{n % 100:02d} €', f'£{n // 100}'))

    def fill(self, text, lang='en'):
        return text.format(t=self.r.choice(THINGS[lang].split(',')), p=self.price(), n=self.r.randrange(5, 60), w=self.r.choice(TOPICS), x=self.r.choice(('web', 'api', 'app')), i=self.r.randrange(1000, 99999),
                           who=self.r.choice(WHO), m=self.r.choice(MONTHS))

    def add(self, sender, title, body, day=None, buy=None, labels=('INBOX',), **meta):
        self.mails.append((day or self.day(), sender, title, body, buy, {'labels': list(labels), 'to': 'Alex <alex@owner.example>', **meta}))

    def offer(self, sender, lang):
        lang = lang if lang in OFFERS else self.r.choice(('en', lang)) if lang in OFFERS else 'en'
        title = self.fill(self.r.choice(OFFERS[lang]), lang)
        body = '\n'.join([title] + [self.fill('{t} {p}', lang) for _ in range(self.r.randrange(1, 6))] + [f'Tel. +32 9 {self.r.randrange(1000000, 9999999)} | VAT BE0{self.r.randrange(100000000, 999999999)}'] * (self.r.random() < .6 or self.hard))
        self.add(sender, title, body, labels=('INBOX', 'CATEGORY_PROMOTIONS') if self.r.random() < .4 and not self.hard else ('INBOX',), list_unsubscribe='<https://news.example>')

    def again(self, text, how):
        """The same mail another time: other numbers."""
        return re.sub(r'\d', lambda m: how.setdefault(m.start(), str(self.r.randrange(1, 10))), text)

    def sellers(self):
        """Every purchase of the frozen sets, by a seller that sends it once, a few times or often, among its own offers."""
        for name in SETS:
            cases = json.loads((HERE / f'{name}.json').read_text(encoding='utf-8'))
            rows = defaultdict(list)
            for c in cases:
                if c.get('kind', 'gmail.message') == 'gmail.message':
                    rows[c['row'] or f"alone {c['id']}"].append(c)
            for group in rows.values():
                often = self.r.choice((1, 1, 1, 1, 2, 2, 3, 6, 13, 13, 30, 50))
                for turn in range(often):
                    self.buys += 1
                    day = self.day()
                    for step, c in enumerate(group):
                        title, body = (c['title'], c['body']) if not turn else (self.again(c['title'], {}), self.again(c['body'], {}))
                        if self.hard:
                            title = ' '.join(w for w in title.split() if not re.search(r'\d', w)) + ' ' + self.r.choice(THINGS[self.r.choice(list(THINGS))].split(','))
                        self.add(c['from'], title, body, min(END, day + dt.timedelta(days=step)), self.buys if c['want'] else None)
                address = group[0]['from'].rpartition('<')[2].strip('>')
                if '@' in address and self.r.random() < .75:  # its offers: from the same address, or one of their own
                    own = group[0]['from'] if self.r.random() < .5 or self.hard else f"{group[0]['from'].partition('<')[0]}<news@{address.partition('@')[2]}>"
                    for _ in range(self.r.choice((3, 10, 25, 60, 150))):
                        self.offer(own, group[0]['lang'])

    def bills(self):
        """What people and small firms send themselves, without a program's headers."""
        for n in range(70):
            who, lang = self.r.choice(WHO), self.r.randrange(4)
            free = n < 25
            sender = f'{who} <{who.lower()}{n}@{"gmail.com" if free else f"firm{n}.example"}>'
            title, text = (('Invoice for the work', 'Hi Alex, my invoice is attached. Thanks!'), ('Factuur', 'Dag Alex, in bijlage de factuur voor de werken.'), ('Rechnung', 'Hallo Alex, anbei meine Rechnung.'), ('Facture', 'Bonjour, ci-joint la facture.'))[lang]
            for _ in range(self.r.choice((1, 1, 2, 5))):
                self.buys += 1
                number = f'2026{self.r.randrange(1000, 9999)}'
                self.add(sender, f'{title} {number}' if self.r.random() < .5 else title, text, buy=self.buys, attachments=[{'name': f'{title}.pdf', 'mime': 'application/pdf', 'size': 40000}],
                         **{'file text': f'{title} {number}\nTotal {self.price()}'})
            for _ in range(self.r.randrange(12)):
                self.add(sender, self.fill(self.r.choice(WORK)), self.fill(self.r.choice(SAYS)))

    def rest(self):
        langs = list(OFFERS)
        for n in range(420):  # shops that only advertise
            for _ in range(self.r.choice((2, 5, 12, 30, 80))):
                self.offer(f'Shop {n} <hello@shop{n}.example>', langs[n % len(langs)])
        for n in range(500):  # newsletters
            for _ in range(self.r.choice((2, 5, 12, 30, 50))):
                title = self.fill(self.r.choice(NEWS))
                self.add(f'Letter {n} <news@letter{n}.example>', title, title + '\n' + self.r.choice(SAYS[:4]) + (self.fill('\nTickets {p}') if self.r.random() < .3 else ''), list_unsubscribe='<https://letter.example>')
        for n in range(90):  # tools, banks, marketplaces the owner sells on
            for _ in range(self.r.choice((10, 40, 100, 200))):
                title = self.fill(self.r.choice(NOTICES))
                self.add(f'Tool {n} <no-reply@tool{n}.example>', title, title + self.fill('\nReference {i}{i}\n{p}' if self.r.random() < .4 else '\nReference {i}{i}'), auto_submitted=True)
        for n in range(1500):  # customers and partners, with a signature
            who = self.r.choice(WHO)
            phone = f'+32 4{self.r.randrange(10000000, 99999999)}'
            for _ in range(self.r.choice((1, 2, 5, 12, 25))):
                self.add(f'{who} <{who.lower()}@company{n}.example>', self.fill(self.r.choice(WORK)), self.fill(self.r.choice(SAYS)) + f'\n{who}\n{phone}', **({'in-reply-to': '<x@y>'} if self.r.random() < .3 else {}))
        for _ in range(9000):  # colleagues and friends
            who = self.r.choice(WHO)
            self.add(f'{who} <{who.lower()}@{self.r.choice(("owner.example", "gmail.com"))}>', self.fill(self.r.choice(WORK)), self.fill(self.r.choice(SAYS)))


def store_of(folder):
    from machine.main import Store
    return Store(Path(folder) / 'events.sqlite')


def accounts():
    return [{'id': 'home', 'service': 'gmail', 'email': 'alex@owner.example', 'boundary': 'personal'}]


def make(folder, hard=''):
    from machine.search import passages
    box = Mailbox(bool(hard))
    box.sellers()
    box.bills()
    box.rest()
    box.r.shuffle(box.mails)
    Path(folder).mkdir()
    store, buys, files = store_of(folder), {}, {}
    for start in range(0, len(box.mails), 500):
        page = []
        for n, (day, sender, title, body, buy, meta) in enumerate(box.mails[start:start + 500], start):
            files[n], buys[n] = meta.pop('file text', None), buy
            page.append({'account_id': 'home', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': f'{day}T{n % 24:02d}:{n % 60:02d}:00+00:00', 'title': title, 'body': body, 'deleted': False,
                         'metadata': {'from': sender, 'thread_id': f't{n}', **meta}})
        store.commit_page('home', None, page, record_sync=False)
    with store.connect() as db:
        ids = {int(r[1][1:]): r[0] for r in db.execute('SELECT id,source_id FROM events')}
        for n, text in files.items():
            if text:
                passages.write(db, ids[n], 'the file', [{'text': text}])
    (Path(folder) / 'truth.json').write_text(json.dumps({'buys': {ids[n]: b for n, b in buys.items() if b}, 'asked': [], 'tokens': 0}))
    print(f"{len(box.mails)} messages, {len({b for b in buys.values() if b})} purchases and bills in {sum(b is not None for b in buys.values())} of them")


def following(folder, out):
    """The questions that can be asked now: about the last two months first, about the rest once all was looked at."""
    from machine.admin import papers, sieve
    truth, size = json.loads((Path(folder) / 'truth.json').read_text()), getattr(sieve, 'ASK_LINES', None) or sieve.ASK_MAILS
    with store_of(folder).connect() as db:
        db.execute('BEGIN IMMEDIATE')
        while True:
            mails = sieve.unsure(db, 10 ** 6, **({'a_call': 10 ** 6} if hasattr(sieve, 'ASK_LINES') else {}))
            near = papers.state(db, 'near') == 'done'
            if mails and near and hasattr(sieve, 'ASK_LINES') and not truth['asked'] or papers.state(db, 'bottom') == '1':
                break
            sieve.collect(db, sieve.look(db, SINCE, near=NEAR, accounts=['home']), STAMP)
        if hasattr(sieve, 'sort_out'):
            sieve.sort_out(db, STAMP)
        if not papers.state(db, 'began'):
            papers.state(db, 'began', STAMP)
    asked = [mails[i:i + size] for i in range(0, len(mails), size)]
    (Path(folder) / 'asked.json').write_text(json.dumps(asked))
    prompts = [sieve.question(x) for x in asked]
    Path(out).write_text(json.dumps(prompts, ensure_ascii=False), encoding='utf-8')
    print(f"{len(mails)} asked about in {len(prompts)} calls, {sum(map(len, prompts)) // 3} tokens or so; asked before: {sum(truth['asked'])}")


def take(folder, replies):
    from machine.admin import sieve
    path = Path(folder) / 'truth.json'
    truth, asked = json.loads(path.read_text()), json.loads((Path(folder) / 'asked.json').read_text())
    bad = 0
    with store_of(folder).connect() as db:
        db.execute('BEGIN IMMEDIATE')
        if replies == 'truth':
            given = [(json.dumps({'yes': [n for n, m in enumerate(mails, 1) if str(m['id']) in truth['buys']]}), {}) for mails in asked]
        else:
            given = json.loads(Path(replies).read_text(encoding='utf-8'))['replies']
        for mails, (reply, usage) in zip(asked, given, strict=True):
            bad += sieve.answered(db, mails, reply, STAMP) is None
            truth['asked'].append(len(mails))
            truth['tokens'] += usage.get('input_tokens', 0) + usage.get('output_tokens', 0)
    (Path(folder) / 'asked.json').write_text('[]')
    path.write_text(json.dumps(truth))
    print(f'{len(asked)} replies, {bad} that could not be read')


def score(folder):
    from machine.admin import papers, sieve
    truth = json.loads((Path(folder) / 'truth.json').read_text())
    buys = {int(k): v for k, v in truth['buys'].items()}
    with store_of(folder).connect() as db:
        queue = {r[0]: (r[1], r[2]) for r in db.execute('SELECT event_id,sure,done_at FROM admin_queue')}
        read = {e for e, (sure, _) in queue.items() if sure}
        titles = {r['id']: (r['title'], json.loads(r['metadata'])['from']) for r in db.execute('SELECT id,title,metadata FROM events')}
        size = 0
        for start in range(0, len(ids := sorted(read)), papers.MAILS):
            rows = db.execute('SELECT id,title,body,metadata,occurred_at FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids[start:start + papers.MAILS]),)).fetchall()
            size += len(papers.prompt([{'id': r['id'], 'title': r['title'], 'sender': json.loads(r['metadata'])['from'], 'at': r['occurred_at'], 'body': r['body'], 'file': papers._files(db, r['id'])} for r in rows], 'Alex Owner'))
    by_buy = defaultdict(list)
    for e, b in buys.items():
        by_buy[b].append(e in read)
    lost = [e for e in buys if e not in read]
    print(f"messages: {len(titles)}; waited for a question at any time or read: {len(queue)}; asked about: {sum(truth['asked'])} in {len(truth['asked'])} calls, {truth['tokens']} tokens")
    print(f"read: {len(read)}, of which {len(read & buys.keys())} hold a paper; about {size // 3 + 250 * len(read)} tokens for these short mails, {len(read) * sieve.READ_TOKENS} at {sieve.READ_TOKENS} a mail")
    print(f"mails with a paper missed: {len(lost)} of {len(buys)}; purchases and bills with every mail missed: {sum(not any(x) for x in by_buy.values())} of {len(by_buy)} = {sum(not any(x) for x in by_buy.values()) / len(by_buy):.1%}")
    print('left out before any question:', sum(e not in queue for e in lost), '; still waiting:', sum(queue[e] == (0, None) for e in lost if e in queue))
    for (title, sender), n in Counter((re.sub(r'\d', '#', titles[e][0]), titles[e][1]) for e in lost).most_common(40):
        print('missed', n, sender, '|', title)
    for (title, sender), n in Counter((re.sub(r'\d', '#', titles[e][0]), titles[e][1]) for e in read - buys.keys()).most_common(15):
        print('read for nothing', n, sender, '|', title)


if __name__ == '__main__':
    {'make': make, 'next': following, 'take': take, 'score': score}[sys.argv[1]](*sys.argv[2:])
