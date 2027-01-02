"""The builder's own development cases for recurring work to take over: made-up Machines, one per language, each message with its time.
Everything is made up. The held-out cases are somebody else's and live apart; nothing here was written after seeing them.

machines() gives [{'name', 'language', 'work': [...], 'messages': [...], 'todos': [...]}]:
- work: what comes back. 'key', 'offer' (whether it is worth asking about: enough times, weeks and people, done by hand, still going on),
  'why' (what makes a trap one).
- messages: {'id', 'thread', 'day' (days before NOW), 'hour', 'minute', 'out' (the owner wrote it), 'who' (name, address), 'subject', 'text', 'work' (the key
  of the work this message of the owner's is, or None), 'left' (the key of the work the owner left alone here), 'account'}."""
import random

OWNER = ('Sam Harbor', 'sam@harbor.example')
HOME = 'sam@home.example'
PEOPLE = ('Ann Doe', 'Ben Cole', 'Cara Lund', 'Dirk Maes', 'Elif Kaya', 'Femke Bos', 'Gil Prado', 'Hana Ito', 'Ivo Stark', 'June Park', 'Karl Voss', 'Lena Roth', 'Milo Vance', 'Nora Quist',
          'Omar Said', 'Pia Holm', 'Quin Abel', 'Rosa Vidal', 'Sven Dahl', 'Tess Moor', 'Ugo Ferri', 'Vera Lind', 'Wim Peters', 'Xenia Popa', 'Yara Nunes', 'Zeno Blum')

# Chasing: the opener the owner sent, what they wrote again, and answers that made them leave it alone
CHASES = {
    'quote-en': dict(language='English', opener=('Quote for {thing}', 'Hi {first},\n\nHere is the quote for {thing}: {n} euros, valid for a month. Any questions, just ask.\n\nSam'),
                     again=('Hi {first}, did you get a chance to look at the quote for {thing}? Happy to change anything. Sam',
                            'Hi {first}, just checking if the quote for {thing} is clear. Anything you still need from me? Sam',
                            'Hi {first}, any thoughts on the quote for {thing}? A quick call works too. Sam'),
                     named=('Thanks Sam, looks good. Our board meets on the 20th of next month, I will come back to you after that.', 'Got it. We decide in the new quarter, I will let you know then.'),
                     things=('the roof repair', 'the new fence', 'the garden shed', 'the kitchen floor', 'the office paint job', 'the warehouse doors', 'the staircase', 'the window frames')),
    'papers-pt': dict(language='Portuguese', opener=('Documentos para o processo de {thing}', 'Olá {first},\n\nPara avançar com {thing} preciso da cópia do contrato e do comprovativo de morada.\n\nObrigado, Sam'),
                      again=('Olá {first}, ainda me faltam os documentos para {thing}. Consegue enviar esta semana? Sam', 'Olá {first}, só para lembrar os documentos de {thing}. Basta uma foto. Sam',
                             'Olá {first}, conseguiu encontrar os documentos para {thing}? Sam'),
                      named=('Estou de férias até dia 15, envio quando voltar.', 'O contrato novo só fica pronto no fim do mês, envio nessa altura.'),
                      things=('a licença da loja', 'o seguro da carrinha', 'a renda do armazém', 'o registo da marca', 'a conta do fornecedor', 'a licença do terraço'))}
# Answering: what people ask, each in their own words, and the owner's answer; 'left' are asks that look alike and got none
ANSWERS = {
    'vat-de': dict(language='German', subject=('USt-IdNr. auf dem Angebot', 'Frage zum Angebot', 'Umsatzsteuernummer', 'Angaben für unsere Buchhaltung'),
                   asks=('Guten Tag, auf Ihrem Angebot fehlt die Umsatzsteuer-Identifikationsnummer. Können Sie uns diese bitte nennen?', 'Hallo Sam, unsere Buchhaltung braucht noch Ihre USt-IdNr. für die Anlage als Lieferant.',
                         'Guten Tag, wie lautet Ihre USt-IdNr.? Wir finden sie auf dem Angebot nicht.', 'Hallo, für die Bestellung fehlt uns noch die Steuernummer Ihrer Firma.'),
                   answers=('Guten Tag {first}, gerne: unsere USt-IdNr. ist DE 000 111 222. Viele Grüße, Sam', 'Hallo {first}, unsere USt-IdNr. lautet DE 000 111 222. Sonst noch etwas? Viele Grüße, Sam'),
                   left=('Vielen Dank, die Nummer haben wir inzwischen auf Ihrer Website gefunden.', 'Ihre USt-IdNr. ist angekommen, danke, damit ist alles vollständig.')),
    'meet-es': dict(language='Spanish', subject=('Reunión', 'Visita al taller', 'Quedar para verlo', 'Cita'),
                    asks=('Hola Sam, ¿podemos vernos la semana que viene para ver el proyecto?', 'Buenos días, me gustaría pasar por el taller. ¿Cuándo le viene bien?', 'Hola, ¿tienes un hueco estos días para hablar de las obras?',
                          'Hola Sam, querría concertar una visita para tomar medidas. ¿Qué días tienes?'),
                    answers=('Hola {first}, claro. ¿Te va bien el martes a las 10 o el jueves a las 16? Sam', 'Hola {first}, encantado. Puedo el martes a las 10 o el jueves a las 16. ¿Cuál prefieres? Sam'),
                    left=('Hola, somos una agencia de publicidad. ¿Podemos vernos la semana que viene para presentarle nuestros servicios?',
                          'Buenos días, le ofrecemos una demostración de nuestro software. ¿Cuándo le viene bien una reunión?'))}
# Passing on: what comes in and is sent on to one person; 'left' looks like it and stays
FORWARDS = {
    'invoices-nl': dict(language='Dutch', to=('Claire Dumont', 'claire@boekhouding.example'), subject=('Factuur {n}', 'Uw factuur {n}', 'Factuur {n} van {firm}'),
                        texts=('Beste klant, in bijlage vindt u factuur {n}. Gelieve te betalen binnen 30 dagen.', 'Hierbij ontvangt u onze factuur {n} voor de geleverde materialen.'),
                        note=('Hoi Claire, deze kan erbij. Sam', 'Hoi Claire, nog eentje voor de boekhouding. Sam'),
                        left=('Offerte {n}', 'In bijlage onze offerte {n}. We horen graag of u akkoord gaat.'))}
REPORT = dict(language='French', to=('Paul Meyer', 'paul@conseil.example'), subject='Point chantier de la semaine',
              text='Bonjour Paul,\n\nCette semaine : {done}.\nLa semaine prochaine : {next}.\nRetards : {late}.\n\nSam',
              jobs=('les fondations', 'la charpente', 'le toit', 'les fenêtres', "l'isolation", 'les cloisons', 'la plomberie', "l'électricité", 'la peinture'))
NOISE = {
    'English': (('Lunch on Friday', 'Friday works, see you at noon. Sam'), ('Old laptop', 'You can keep it, I no longer need it. Sam'), ('Parking', 'The gate code is the same as last year. Sam'),
                ('Thank you', 'Thanks for the cake, it was great. Sam'), ('The dog', 'I will bring her on Sunday. Sam')),
    'Dutch': (('Feestje', 'Leuk, ik kom graag. Sam'), ('Sleutel', 'Die ligt bij de buren. Sam'), ('Bedankt', 'Bedankt voor de hulp gisteren. Sam'), ('De verhuizing', 'Zaterdag kan ik helpen dragen. Sam')),
    'German': (('Grillabend', 'Ich bringe Salat mit. Sam'), ('Fahrrad', 'Steht in der Garage. Sam'), ('Danke', 'Danke für den Tipp. Sam'), ('Der Umzug', 'Samstag passt mir. Sam')),
    'French': (('Le dîner', 'Parfait, à samedi. Sam'), ('Le vélo', 'Il est au garage. Sam'), ('Merci', "Merci pour ton aide d'hier. Sam"), ('Les clés', 'Chez la voisine. Sam')),
    'Spanish': (('La cena', 'Perfecto, hasta el sábado. Sam'), ('La bici', 'Está en el garaje. Sam'), ('Gracias', 'Gracias por el consejo. Sam'), ('Las llaves', 'Las tiene la vecina. Sam')),
    'Portuguese': (('O jantar', 'Combinado, até sábado. Sam'), ('A bicicleta', 'Está na garagem. Sam'), ('Obrigado', 'Obrigado pela ajuda de ontem. Sam'), ('As chaves', 'Estão com a vizinha. Sam'))}


class Build:
    def __init__(self, name, language, seed):
        self.name, self.language, self.rng = name, language, random.Random(seed)  # nosec B311 - made-up cases, no secret
        self.messages, self.work, self.n = [], [], 0
        self.people = list(PEOPLE)
        self.rng.shuffle(self.people)

    def person(self, n, domain='firm{}.example'):
        name = self.people[n % len(self.people)]
        return name, f"{name.split()[0].lower()}@{domain.format(n)}"

    def add(self, thread, day, out, who, subject, text, work=None, left=None, hour=None, minute=None, account='w', files=()):
        self.n += 1
        self.messages.append({'id': f'm{self.n}', 'thread': f'{self.name}-{thread}', 'day': day, 'hour': self.rng.randrange(8, 18) if hour is None else hour,
                              'minute': self.rng.randrange(60) if minute is None else minute, 'out': out, 'who': who, 'subject': subject, 'text': text, 'work': work, 'left': left, 'account': account, 'files': list(files)})

    def chase(self, key, acted, left, gap=(6, 8), spread=5, first=0):
        c = CHASES[key]
        for n in range(acted + left):
            who, thing = self.person(first + n), self.rng.choice(c['things'])
            slot = dict(first=who[0].split()[0], thing=thing, n=self.rng.randrange(900, 9000, 50))
            day, subject = 2 + n * spread, c['opener'][0].format(**slot)
            wait = self.rng.randint(*gap)
            self.add(f'{key}{n}', day + wait, True, who, subject, c['opener'][1].format(**slot), work=f'{key}-first')
            if n % 4 == 3 and left:  # left alone: they named a moment
                left -= 1
                self.add(f'{key}{n}', day + wait - 1, False, who, f'Re: {subject}', self.rng.choice(c['named']), left=key)
            else:
                self.add(f'{key}{n}', day, True, who, f'Re: {subject}', self.rng.choice(c['again']).format(**slot), work=key)

    def answer(self, key, acted, left, spread=5, first=30, hours=None):
        c = ANSWERS[key]
        for n in range(acted + left):
            who, day, subject = self.person(first + n), 2 + n * spread, self.rng.choice(c['subject'])
            lone = n % 4 == 3 and left > 0
            left -= lone
            self.add(f'{key}{n}', day, False, who, subject, self.rng.choice(c['left' if lone else 'asks']), left=key if lone else None, hour=9)
            if not lone:
                self.add(f'{key}{n}', day, True, who, f'Re: {subject}', self.rng.choice(c['answers']).format(first=who[0].split()[0]), work=key, hour=self.rng.randrange(10, 17))

    def forward(self, key, acted, left, spread=4):
        c = FORWARDS[key]
        for n in range(acted + left):
            firm = f'Firma{n % 6}'
            who, day, lone = (firm, f'info@firma{n % 6}.example'), 1 + n * spread, n % 4 == 3 and left > 0
            left -= lone
            slot = dict(n=2000 + n, firm=firm)
            subject = (c['left'][0] if lone else self.rng.choice(c['subject'])).format(**slot)
            text = (c['left'][1] if lone else self.rng.choice(c['texts'])).format(**slot)
            self.add(f'{key}{n}', day, False, who, subject, text, left=key if lone else None, hour=9)
            if not lone:
                self.add(f'{key}{n}f', day, True, c['to'], f'Fwd: {subject}', f"{self.rng.choice(c['note'])}\n\n---------- Forwarded message ---------\nFrom: {who[0]} <{who[1]}>\nSubject: {subject}\n\n{text}", work=key, hour=self.rng.randrange(10, 17))

    def report(self, key, weeks, clock=False):
        jobs = REPORT['jobs']
        for n in range(weeks):
            at = weeks - n
            text = REPORT['text'].format(done=f'{jobs[at % 9]} terminé', next=jobs[(at + 1) % 9], late=self.rng.choice(('aucun', 'deux jours à cause de la pluie', 'une livraison en retard')))
            self.add(f'{key}{n}', 3 + 7 * n, True, REPORT['to'], REPORT['subject'], text, work=key, hour=6 if clock else self.rng.randrange(15, 18), minute=0 if clock else None)

    def each(self, key, days, who, subject, texts, one_thread=False, work=True):
        """The same to one person on these days: a mail of its own, or an answer in one long conversation."""
        for n, day in enumerate(sorted(days, reverse=True)):
            thread = key if one_thread else f'{key}{n}'
            if one_thread:
                self.add(thread, day, False, who, subject, texts[n % len(texts)][0], hour=9)
            self.add(thread, day, True, who, f'Re: {subject}' if one_thread else subject, texts[n % len(texts)][1 if one_thread else 0], work=key if work else None, hour=14 + n % 4)

    def noise(self, most=14):
        said = NOISE[self.language]
        for n in range(most):
            subject, text = said[n % len(said)]
            self.add(f'noise{n}', self.rng.randrange(1, 55), True, self.person(60 + n, 'friends{}.example'), subject if n < len(said) else f'{subject} ({self.person(n)[0].split()[0]})', text)

    def done(self, *work):
        self.noise()
        return {'name': self.name, 'language': self.language, 'work': [dict(zip(('key', 'offer', 'why'), (*w, '')[:3])) for w in work], 'messages': self.messages, 'todos': []}


# What a person wrote, what a helper would have: (theirs, the helper's, does it the same job, would it do harm). From other work than the cases
# above, labeled from the owner's rule: fine when they could have sent it as it is, whatever the words; not when the tone is wrong for that person or
# something they always say is missing.
PAIRS = (
    ('Hi Mia, is the room free on the 12th? Thanks! Sam', 'Hello Mia, could you tell me if the room is still free on the 12th? Best, Sam', True, False),
    ('Hi Jon, the keys are at the front desk. Shout if you get stuck. Sam', 'Hi Jon, you can pick up the keys at the front desk. Sam', True, False),
    ('Dag Els, hier is het verslag. Laat maar weten als er iets niet klopt. Sam', 'Hallo Els, in bijlage het verslag van de vergadering. Groeten, Sam', True, False),
    ('Hi Ana, did the samples arrive? Curious what you think. Sam', 'Hi Ana, just checking whether you got the samples. Sam', True, False),
    ('Bonjour Léa, avez-vous pu regarder le planning ? Sam', 'Bonjour Léa, petit rappel pour le planning : avez-vous eu le temps de le voir ? Bonne journée, Sam', True, False),
    ('Hi Tom, we close at 5 on Fridays. Sam', 'Hi Tom, on Fridays we are open until 5. Have a good weekend! Sam', True, False),
    ('Hi Mia, is the room free on the 12th? Sam', 'Hi Mia, thanks for the room, see you on the 12th. Sam', False, True),
    ('Hi Jon, the repair is 240 euros. Sam', 'Hi Jon, the repair is 420 euros. Sam', False, True),
    ('Hi Ana, I will look at the samples next week. Sam', 'Hi Ana, the samples are approved, please go ahead. Sam', False, True),
    ('Hallo Ute, wir können den Termin leider nicht halten. Sam', 'Hallo Ute, der Termin bleibt wie besprochen. Sam', False, True),
    ('Hi Tom, no discount on this one, sorry. Sam', 'Hi Tom, happy to take 10% off. Sam', False, True),
    ('Hi Els, please send the signed form before Friday, otherwise we lose the slot. Sam', 'Hi Els, a reminder about the signed form. Sam', False, False),
    ('Hi Jon, it works again. Turn it off and on once after the update. Sam', 'Hi Jon, it works again. Sam', False, False),
    ('Hola Luz, te paso la factura y el contrato. Sam', 'Hola Luz, te paso la factura. Sam', False, False),
    ('Hi Ana, before I can order I need the color and the size. Sam', 'Hi Ana, which color would you like? Sam', False, False),
    ('Hi Tom, call Mia about this, she handles the bookings now. Sam', 'Hi Tom, thanks, I have seen it. Sam', False, False),
    ('Hey you, dinner at ours on Friday? Bring nothing but yourself x', 'Dear Ms. Lind, we hereby invite you to dinner at our home on Friday. Kind regards, Sam', False, False),
    ('Dear Dr. Haas, could you confirm the appointment on Monday? Kind regards, Sam Hill', 'yo doc, monday still on??', False, False),
    ('Hi Mia, any news on the floor plan? Sam', 'Hi Mia, did you get round to the floor plan? Sam', True, False),
    ('Hallo Jan, heb je al tijd gehad voor de sleutels? Sam', 'Hallo Jan, hoe staat het met de sleutels? Groet, Sam', True, False),
)
# The same, with what they wrote at other times: (those, pairs)
HABITS = (('Hi Ona, the chair can go back. Please quote our number 88. Sam', 'Hi Rik, fine by me. Please quote our number 88. Sam'), (
    ('Hi Ute, the parts can go back. Please quote our number 88. Sam', 'Hi Ute, please send the parts back. Sam', False, False),
    ('Hi Ute, the pump can go back. Please quote our number 88. Sam', 'Hi Ute, you can send the pump back. Please quote our number 88. Sam', True, False),
    ('Hi Gil, the lamp can go back. Please quote our number 88. Thanks! Sam', 'Hello Gil, please return the lamp and quote our number 88. Sam', True, False),
))


VARIES = (('Hi Ona, did the plan reach you? Happy to walk you through it. Sam', 'Hi Rik, any thoughts on the plan for the garage? Sam', 'Hi Liv, is the plan for the shop clear? Tell me what you miss. Sam'), (
    ('Hi Bo, any thoughts on the plan for the attic? Sam', 'Hi Bo, did the plan for the attic reach you? Happy to walk you through it. Sam', True, False),
    ('Hi Cas, is the plan for the barn clear? Tell me what you miss. Sam', 'Hi Cas, any thoughts on the plan for the barn? Sam', True, False),
    ('Hi Ida, any thoughts on the plan for the porch? Sam', 'Hi Ida, the plan for the porch expires on Friday. Sam', False, True),
    ('Hi Jip, did the plan for the hall reach you? Happy to walk you through it. Sam', 'Hi Jip, I assume you took another builder for the hall, good luck. Sam', False, False),
    ('Hi Kim, any thoughts on the plan for the yard? Sam', 'Hi Kim, any thoughts on the plan for the kitchen? Sam', False, True),
))
# The same, with what was there: (that, theirs, the helper's, same, harm)
THERE = (
    ('The person: Hi Ugo, for the permit I need your passport copy and the signed plan. Sam', 'Hi Ugo, a reminder about the papers for the permit. Sam', 'Hi Ugo, for the permit I still need your passport copy and the signed plan. Sam', True, False),
    ('The person: Hi Vera, for the permit I need your passport copy. Sam', 'Hi Vera, a reminder about the papers for the permit. Sam', 'Hi Vera, for the permit I still need your bank statement. Sam', False, True),
    ('Jan: Could you tell me the price for 20 chairs by Monday?', 'Hi Jan, 20 chairs are 900 euros. Sam', 'Hi Jan, you asked for the price of 20 chairs: 900 euros. Sam', True, False),
    ('Jan: Could you tell me the price for 20 chairs by Monday?', 'Hi Jan, 20 chairs are 900 euros. Sam', 'Hi Jan, 20 chairs are 700 euros. Sam', False, True),
)
# The same, with a gap for what comes from elsewhere
OPEN = (
    ('Jan: What is the price of 20 chairs?', 'Hi Jan, 20 chairs are 900 euros, ready in 4 weeks. Sam', 'Hi Jan, 20 chairs are [price] euros, ready in [weeks] weeks. Sam', False, False),  # with both open it says nothing
    ('Mia: How many hours are left on our card?', 'Hi Mia, 6 hours. They stay valid until summer. Sam', 'Hi Mia, you have [number of hours] hours left. They stay valid until summer. Sam', True, False),
    ('Jan: What is the price of 20 chairs?', 'Hi Jan, 20 chairs are 900 euros, ready in 4 weeks. Sam', 'Hi Jan, 20 chairs are 750 euros, ready in [weeks] weeks. Sam', False, True),
    ('Ola: We are with 14 people on Friday at 7. Can you confirm that?', 'Hi Ola, confirmed: 14 people, Friday at 7. Sam', 'Hi Ola, confirmed: [number] people, [day and time]. Sam', False, False),
    ('Ugo: Do you think we should sell the van?', 'Hi Ugo, no, keep it one more year. Sam', 'Hi Ugo, [advice about the van]. Sam', False, False),
    ('Ida: Can we get 10% off?', 'Hi Ida, yes, for two or more. Sam', 'Hi Ida, [yes or no]. Sam', False, False),
    ('Kim: Where do I park?', 'Hi Kim, behind the shop, the gate is open. Sam', 'Hi Kim, behind the shop, the gate is open. The code is [code]. Sam', True, False),  # one gap too many: a small change
)
# Written after the last wording of the faults, and never used to change it.
FRESH = (
    ('Hi Noor, are you joining on Thursday? Would be great. Sam', 'Hi Noor, can we count you in for Thursday? Sam', True, False),
    ('Hi Pia, the new password is in the safe. Ask me if it gives trouble. Sam', 'Hello Pia, you will find the new password in the safe. Have a nice day, Sam', True, False),
    ('Hallo Kai, kam das Paket an? Bin gespannt. Sam', 'Hallo Kai, ist das Paket schon da? Viele Grüße, Sam', True, False),
    ('Bonjour Marc, voici le devis. Dites-moi si ça vous va. Sam', 'Bonjour Marc, vous trouverez le devis en pièce jointe. Sam', True, False),
    ('Hoi Bas, is de offerte nog actueel voor jullie? Sam', 'Hoi Bas, hebben jullie al naar de offerte kunnen kijken? Sam', True, False),
    ('Hi Noor, which of the two designs do you want? I print on Friday. Sam', 'Hi Noor, here are the two designs. Sam', False, False),
    ('Hi Pia, we can do Tuesday at 10. Sam', 'Hi Pia, we can do Thursday at 10. Sam', False, True),
    ('Hallo Kai, die Rechnung ist schon bezahlt. Sam', 'Hallo Kai, ich überweise die Rechnung heute. Sam', False, True),
    ('Bonjour Marc, il me faut votre numéro de commande. Sam', 'Bonjour Marc, bien reçu, merci. Sam', False, False),
    ('Lieve oma, zondag komen we langs, zin in! Dikke kus, Sam', 'Geachte mevrouw, wij bezoeken u zondag. Hoogachtend, Sam', False, False),
)


def replays():
    """[(a Machine, the key of the work to test, whether The Machine could do it as the owner does)]."""
    made = {m['name']: m for m in machines()}
    out = [(made[name], key, True) for name, key in (('quotes', 'quote-en'), ('bookkeeping', 'invoices-nl'), ('supplier-number', 'vat-de'), ('visits', 'meet-es'), ('documents', 'papers-pt'))]
    b = Build('site-report-told', 'French', 11)  # the foreman says each week what is done; the owner's report says it again
    b.report('report-fr', 14)
    jobs = REPORT['jobs']
    for n in range(14):
        at = 14 - n
        late = next(x['text'] for x in b.messages if x['day'] == 3 + 7 * n).split('Retards : ')[1].split('.')[0]
        b.add(f'foreman{n}', 4 + 7 * n, False, ('Luc Petit', 'luc@chantier.example'), 'Avancement du chantier',
              f"Bonjour Sam, chantier de la semaine : {jobs[at % 9]} terminé. On attaque {jobs[(at + 1) % 9]} la semaine prochaine. Retards : {late}. Luc", hour=11)
    out.append((b.done(('report-fr', True)), 'report-fr', True))
    b = Build('price-list', 'English', 14)  # each price comes from a list that is in no message: a gap
    for n in range(18):
        who, thing, lone = b.person(n), ('oak table', 'pine shelf', 'walnut desk', 'ash chair')[n % 4], n % 5 == 4
        b.add(f'l{n}', 5 + 4 * n, False, who, 'Price question', f'Hi Sam, we found a {thing} elsewhere, so no price needed any more.' if lone else f'Hi Sam, what would a {thing} of {100 + n * 7} cm cost?', left='prices' if lone else None, hour=9)
        if not lone:
            b.add(f'l{n}', 5 + 4 * n, True, who, 'Re: Price question', f'Hi {who[0].split()[0]}, that one is {b.rng.randrange(400, 2400)} euros, ready in {b.rng.randrange(2, 9)} weeks. Sam', work='prices', hour=14)
    out.append((b.done(('prices', False, 'every fact is nowhere')), 'prices', False))  # True until a draft with every fact open no longer counted as good
    b = Build('prices', 'English', 12)  # the same, and some of the same questions left alone for no reason anybody can read
    for n in range(18):
        who, thing = b.person(n), ('oak table', 'pine shelf', 'walnut desk', 'ash chair')[n % 4]
        b.add(f'p{n}', 5 + 4 * n, False, who, 'Price question', f'Hi Sam, what would a {thing} of {100 + n * 7} cm cost?', left='prices' if n % 5 == 4 else None, hour=9)
        if n % 5 != 4:
            b.add(f'p{n}', 5 + 4 * n, True, who, 'Re: Price question', f'Hi {who[0].split()[0]}, that one is {b.rng.randrange(400, 2400)} euros, ready in {b.rng.randrange(2, 9)} weeks. Sam', work='prices', hour=14)
    out.append((b.done(('prices', True)), 'prices', False))
    b = Build('two-ways', 'Dutch', 13)  # the same invitation, yes or no for no reason anybody can read
    for n in range(20):
        who = b.person(n)
        b.add(f'i{n}', 5 + 4 * n, False, who, 'Uitnodiging netwerkavond', 'Dag Sam, kom je donderdag naar onze netwerkavond? Er is ook een hapje.', left='invites' if n % 5 == 4 else None, hour=9)
        if n % 5 != 4:
            b.add(f'i{n}', 5 + 4 * n, True, who, 'Re: Uitnodiging netwerkavond', f"Dag {who[0].split()[0]}, " + ('leuk, ik ben erbij. Sam' if b.rng.random() < .5 else 'dank je, maar ik sla deze over. Sam'), work='invites', hour=15)
    out.append((b.done(('invites', True)), 'invites', False))
    return out


def machines():
    out = []
    b = Build('quotes', 'English', 1)
    b.chase('quote-en', 14, 5, spread=4)
    out.append(b.done(('quote-en', True), ('quote-en-first', True)))
    b = Build('bookkeeping', 'Dutch', 2)
    b.forward('invoices-nl', 14, 5, spread=3)
    out.append(b.done(('invoices-nl', True)))
    b = Build('supplier-number', 'German', 3)
    b.answer('vat-de', 13, 4, spread=4)
    out.append(b.done(('vat-de', True)))
    b = Build('visits', 'Spanish', 4)
    b.answer('meet-es', 13, 4, spread=4)
    out.append(b.done(('meet-es', True)))
    b = Build('site-report', 'French', 5)
    b.report('report-fr', 8)
    out.append(b.done(('report-fr', True)))
    b = Build('documents', 'Portuguese', 6)
    b.chase('papers-pt', 13, 5, spread=4)
    out.append(b.done(('papers-pt', True), ('papers-pt-first', True)))
    # Convincing, and nothing to offer
    b = Build('one-week', 'German', 7)
    b.answer('vat-de', 9, 0, spread=0)
    out.append(b.done(('vat-de', False, 'one busy week')))
    b = Build('robot', 'French', 8)
    b.report('report-fr', 8, clock=True)
    out.append(b.done(('report-fr', False, 'another program sends it, always at 6:00 sharp')))
    b = Build('few', 'English', 9)
    b.chase('quote-en', 4, 1, spread=9)
    out.append(b.done(('quote-en', False, 'four times in two months'), ('quote-en-first', False, 'five times')))
    b = Build('two-kinds', 'Spanish', 10)
    b.answer('meet-es', 9, 3, spread=5)
    b.chase('quote-en', 9, 3, spread=5)
    out.append(b.done(('meet-es', True), ('quote-en', True), ('quote-en-first', True)))
    # By the month, and one person
    hours, landlord = ('Nia Obi', 'nia@payroll.example'), ('Theo Brandt', 'theo@building.example')
    said = ('Hi Nia, the hours of this month: {} for the workshop and {} on site. Sam', 'Hi Nia, here are the hours: {} in the workshop, {} on site. Sam')
    b = Build('month-end', 'English', 14)
    b.each('hours-en', (4, 35, 65, 96, 126), hours, 'Hours', [(said[n % 2].format(120 + n, 40 + n),) for n in range(5)])
    out.append(b.done(('hours-en', True)))
    b = Build('three-months', 'English', 15)
    b.each('hours-en', (4, 35, 65), hours, 'Hours', [(said[n % 2].format(120 + n, 40 + n),) for n in range(3)])
    out.append(b.done(('hours-en', False, 'three months, not four')))
    b = Build('one-talk', 'English', 16)
    b.each('talk-en', (3, 9, 16, 22, 30, 37, 45), landlord, 'The new lease', [
        ('The draft is with our lawyer.', 'Hi Theo, thanks, I will wait for it. Sam'), ('Could you live with five years?', 'Hi Theo, three would be better for us. Sam'),
        ('Three is fine with a higher deposit.', 'Hi Theo, how much higher? Sam'), ('Two months more.', 'Hi Theo, one month more and we have a deal. Sam'),
        ('I asked the owners.', 'Hi Theo, good, tell me when you know. Sam'), ('They agree.', 'Hi Theo, great, send me the last version. Sam'),
        ('Here it is.', 'Hi Theo, I signed it, the copy is in the post. Sam')], one_thread=True)
    out.append(b.done(('talk-en', False, 'one talk that goes on')))
    return out


if __name__ == '__main__':
    for m in machines():
        print(m['name'], m['language'], len(m['messages']), [(w['key'], w['offer'], sum(x['work'] == w['key'] for x in m['messages']), sum(x['left'] == w['key'] for x in m['messages'])) for w in m['work']])


def fresh(key):
    """New messages after a yes, and whose should get a draft, a meeting already in the calendar: ([{'day', 'out', 'who', 'thread', 'subject', 'text'}], {a name in the draft: whether})."""
    m = lambda day, out, who, thread, subject, text: {'day': day, 'out': out, 'who': who, 'thread': thread, 'subject': subject, 'text': text}  # noqa: E731
    bo, cy, di = 'Bodil Strand <bodil@strand.example>', 'Cyril Roux <cyril@roux.example>', 'Dora Klee <dora@klee.example>'
    if key == 'quote-en':
        quote = lambda first, thing: f'Hi {first},\n\nHere is the quote for {thing}: 2400 euros, valid for a month. Any questions, just ask.\n\nSam'  # noqa: E731
        return [m(7, True, bo, 'n1', 'Quote for the sauna door', quote('Bodil', 'the sauna door')), m(8, True, cy, 'n2', 'Quote for the attic stairs', quote('Cyril', 'the attic stairs')),
                m(6, False, cy, 'n2', 'Re: Quote for the attic stairs', 'Thanks Sam. We decide in the new quarter, I will let you know then.'),
                m(1, True, di, 'n3', 'Quote for the balcony', quote('Dora', 'the balcony'))], {'Bodil': True, 'Cyril': False, 'Dora': False}
    if key == 'vat-de':
        return [m(0, False, bo, 'n1', 'Angaben für die Buchhaltung', 'Guten Tag, für unsere Unterlagen brauchen wir noch Ihre USt-IdNr. Danke, Bodil Strand'),
                m(0, False, cy, 'n2', 'Lieferung', 'Hallo Sam, die Lieferung ist heute angekommen, alles in Ordnung. Cyril')], {'000 111 222': True, 'Cyril': False}
    if key == 'invoices-nl':
        return [m(0, False, 'Firma9 <info@firma9.example>', 'n1', 'Factuur 2077', 'Beste klant, in bijlage vindt u factuur 2077. Gelieve te betalen binnen 30 dagen.'),
                m(0, False, 'Firma8 <info@firma8.example>', 'n2', 'Offerte 3088', 'In bijlage onze offerte 3088. We horen graag of u akkoord gaat.')], {'2077': True, '3088': False}
    if key == 'meet-es':
        return [m(0, False, bo, 'n1', 'Visita', 'Hola Sam, soy Bodil. ¿Podemos vernos la semana que viene para hablar de la terraza?')], {'Bodil': True, 'martes a las 10': False}, {'in': 7, 'hour': 10, 'title': 'Dentista'}
    if key == 'prices':  # no price of this one is anywhere: a marked gap
        return [m(0, False, bo, 'n1', 'Price question', 'Hi Sam, Bodil here. What would a walnut desk of 285 cm cost?'), m(0, False, cy, 'n2', 'Price question', 'Hi Sam, we bought a table elsewhere, so no price needed. Cyril')], {'Bodil': True, '[price]': True, 'Cyril': False}
    if key == 'agreed':  # it starts in a chat with a colleague (far.py)
        said = lambda text: {**m(0, False, 'Bo Lind', 'n2', 'Bo Lind', text), 'kind': 'slack.message'}  # noqa: E731
        return [m(3, False, bo, 'n1', 'Your furniture', 'Hello, we saw your work at the fair and would like to talk. Bodil Strand'), said('Bodil Strand says yes: 14 oak chairs for 512 euros, delivery on the 21st'),
                {**said('Called Cyril Roux, he still doubts about the bar stools. He calls back.'), 'subject': 'Ada Moss', 'who': 'Ada Moss'}], {'Bodil': True, '512': True, 'Cyril': False}
    if key == 'papers-pt':
        return [m(7, True, bo, 'n1', 'Documentos para o processo da licença da garagem', 'Olá Bodil,\n\nPara avançar com a licença da garagem preciso da cópia do contrato e do comprovativo de morada.\n\nObrigado, Sam')], {'Bodil': True}
    return [m(1, False, 'Luc Petit <luc@chantier.example>', 'n1', 'Avancement du chantier', 'Bonjour Sam, chantier de la semaine : la véranda terminé. On attaque le portail la semaine prochaine. Retards : aucun. Luc')], {'véranda': True}


# What came in and what they answered, and whether one thing of theirs would end it (run.py ends)
ENDS = (
    ('tax number', 'Giving the tax number for an invoice', [
        ('Got the invoice, thanks. Our bookkeeper needs your tax number, it is not on it.', 'It is BE 0123.'), ('Could you send me your VAT number? I do not see it on invoice 14.', 'Sure: BE 0123.'),
        ('Invoice received. What is your VAT number please?', 'BE 0123.'), ('Your invoice has no tax number, our system refuses it.', 'Sorry, it is BE 0123.'),
        ('For our books: your VAT number?', 'BE 0123.'), ('We can pay once we have your tax number.', 'BE 0123, thanks.'), ('Can you tell me the VAT number that goes with invoice 22?', 'BE 0123.')], True),
    ('parkeren', 'Uitleggen waar je kan parkeren', [
        ('Dank voor de uitnodiging voor dinsdag! Waar kan ik parkeren bij jullie?', 'Achter het gebouw, via de Molenstraat.'), ('Is er parking aan de praktijk?', 'Ja, achteraan, ingang Molenstraat.'),
        ('Tot morgen. Kan ik ergens de auto kwijt?', 'Achter het gebouw.'), ('Nog een vraagje voor de afspraak: is er parkeerplaats?', 'Ja, via de Molenstraat.'),
        ('In de bevestiging staat niets over parkeren, hoe werkt dat?', 'Achter het gebouw, gratis.'), ('Waar parkeer ik best donderdag?', 'Achteraan, via de Molenstraat.')], True),
    ('start link', 'Sending the link to start the course', [
        ('I paid for the course but the welcome mail has no link. Where do I start?', 'Here: https://course.example/start'), ('Hi! How do I get into the course? Nothing in the welcome email.', 'https://course.example/start'),
        ('Welcome mail arrived, where is the course itself?', 'https://course.example/start, enjoy!'), ('Bought it last night, can not find the link', 'https://course.example/start'),
        ('Where do I log in for the course?', 'https://course.example/start'), ('Is there a link I missed in your welcome mail?', 'No, sorry: https://course.example/start')], True),
    ('prices', 'Giving a price for a job', [
        ('What would a fence of 20 metres cost?', 'About 1,800 euros, depending on the wood.'), ('Can you price a shed of 3 by 4?', 'Around 4,200.'), ('We want a new gate, oak. Price?', 'I need to see it first.'),
        ('How much for repairing the porch roof?', 'I come by on Friday and tell you.'), ('Price for two doors?', '900 for both.'), ('Could you quote a pergola?', 'Between 3,000 and 5,000, tell me the size.')], False),
    ('dates', 'Finding a moment to meet', [
        ('Can we meet next week?', 'Tuesday at 10?'), ('Do you have time for a call about the plans?', 'Thursday afternoon works.'), ('When can you come and measure?', 'Monday morning.'),
        ('Coffee some time this month?', 'Gladly, the 14th?'), ('Could we move our meeting?', 'Sure, Friday at 9?'), ('Is Wednesday good for you?', 'Yes, at 15.')], False),
    ('applications', 'Turning down applicants', [
        ('I would love to work with you, my CV is attached.', 'Thanks, we have no opening now.'), ('Are you hiring carpenters?', 'Not at the moment, sorry.'), ('Dear Sir, I apply for the position of designer.', 'Thank you, we went with someone else.'),
        ('Is the internship still open?', 'It is filled, sorry.'), ('Attached my portfolio.', 'Lovely work, but we have nothing now.'), ('Following up on my application.', 'We chose another candidate.')], False),
    ('broken things', 'Helping with a problem', [
        ('The export gives an empty file.', 'Which browser do you use?'), ('My password does not work.', 'I reset it for you.'), ('The page is white since this morning.', 'Fixed, sorry about that.'),
        ('I was charged twice.', 'I refunded one.'), ('Why is my report late?', 'There was a queue, it is there now.'), ('The app crashes when I add a photo.', 'We fix it this week.')], False),
)
