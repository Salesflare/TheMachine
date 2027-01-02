"""Work that comes back only six to nine times, as most real work does: six made-up Machines in six languages, two right kinds on each and four tempting
wrong ones next to them. The builder's own, like cases.py, written from the counts of the held-out run only and without seeing any of its cases.

A right kind: {'key', 'way': 'chase' | 'answer' | 'forward' | 'report', times done, times left alone, its texts}. The wrong ones, one each of four out of:
talk (one conversation that goes on), clock (a program, same minute), day (one busy day), few (four times), over (it stopped ten weeks ago),
differs (each answer is another one, from something that is in no message)."""
import cases
from machine import locale_prefs

# {f} the first name, {t} the thing, {n} a number
RIGHT = {
    'en': (
        dict(key='deposit', way='chase', acts=7, left=2, things=('the cabin in June', 'the barn on the 4th', 'the boat house', 'the garden room', 'the loft in August', 'the old mill'),
             opener=('Your booking of {t}', 'Hi {f},\n\nYour booking of {t} is on hold for you. It is final once the deposit of 150 euros is in.\n\nSam'),
             does=('Hi {f}, I have not seen the deposit for {t} yet. Shall I keep it for you? Sam', 'Hi {f}, a quick one: the deposit for {t} is still open. Do you still want it? Sam', 'Hi {f}, {t} is still on hold without a deposit. Let me know if plans changed. Sam'),
             leaves=('My salary comes in on the 28th, I will pay the deposit that day.', 'We know on the 15th if we can travel. I pay right after that, is that ok?')),
        dict(key='wifi', way='answer', acts=6, left=0, things=('x',),
             asks=(('Arrival', 'We got in fine, thanks! Is there wifi? We cannot find a code anywhere.'), ('Internet', 'Hi Sam, what is the password of the network in the cabin?'), ('Quick question', 'Hello, the kids ask for the wifi :) Do you have the code?'),
                   ('Re your place', 'All good here. Only the internet asks for a password.'), ('Wifi?', 'Hey, which network is yours and how do we log in?')),
             does=('Hi {f}, the network is Harbor-Guest and the password is bluewhale7. Enjoy! Sam', 'Hi {f}, sure: Harbor-Guest, password bluewhale7. Sam'))),
    'nl': (
        dict(key='uren', way='answer', acts=8, left=1, things=('x',),
             asks=(('Openingsuren', 'Dag Sam, tot hoe laat zijn jullie zaterdag open?'), ('Vraagje', 'Hallo, ik wil morgen iets komen ophalen. Vanaf wanneer kan dat?'), ('Afhalen', 'Dag, zijn jullie op maandag open? Ik kom dan langs.'),
                   ('Winkel', 'Goeiedag, ik werk tot vijf. Lukt het nog om daarna langs te komen?'), ('Langskomen', 'Hoi, wanneer kan ik de bestelling komen halen?')),
             does=('Dag {f}, we zijn open van dinsdag tot zaterdag, van 10 tot 18 uur. Tot dan! Sam', 'Dag {f}, dat kan van dinsdag tot zaterdag tussen 10 en 18 uur. Sam'),
             leaves=(('Openingsuren', 'Jullie uren staan op de site zie ik net, laat maar. Dank je!'),)),
        dict(key='leverbon', way='forward', acts=6, left=2, things=('x',), to=('Joris Claes', 'joris@magazijn.example'),
             asks=(('Leverbon {n}', 'In bijlage de leverbon {n}. De goederen komen donderdag toe.'), ('Uw levering {n}', 'Uw levering {n} is onderweg. De bon vindt u hierbij.'), ('Bon {n}', 'Goedemiddag, hierbij bon {n} bij de zending van deze week.')),
             does=('Joris, kan jij deze nakijken als ze binnen is? Sam', 'Joris, voor het magazijn. Sam'), leaves=(('Prijslijst {n}', 'In bijlage onze nieuwe prijslijst {n}.'), ('Tevredenheid levering {n}', 'Hoe tevreden bent u over levering {n}? Vul onze korte vragenlijst in.')))),
    'de': (
        dict(key='unterschrift', way='chase', acts=6, left=1, things=('den Mietvertrag', 'die Vollmacht', 'den Wartungsvertrag', 'die Abnahme', 'den Nachtrag'),
             opener=('Zur Unterschrift: {t}', 'Hallo {f},\n\nanbei {t}. Bitte unterschreiben und zurückschicken.\n\nViele Grüße, Sam'),
             does=('Hallo {f}, mir fehlt noch deine Unterschrift für {t}. Schaffst du das diese Woche? Viele Grüße, Sam', 'Hallo {f}, kurze Erinnerung: {t} ist noch nicht unterschrieben zurück. Viele Grüße, Sam', 'Hallo {f}, hast du {t} schon unterschrieben? Ein Scan genügt. Viele Grüße, Sam'),
             leaves=('Ich bin bis Monatsende im Urlaub und unterschreibe danach.',)),
        dict(key='wochenstand', way='report', acts=8, left=0, to=('Uta Brandt', 'uta@zentrale.example'), who=('Kai Jung', 'kai@harbor.example'), subject='Stand der Woche',
             tells='Hallo Sam, diese Woche: {a} Aufträge fertig, {b} offen. Kai', does='Hallo Uta,\n\nStand der Woche: {a} Aufträge fertig, {b} offen.\n\nViele Grüße, Sam')),
    'fr': (
        dict(key='attestation', way='answer', acts=9, left=3, things=('x',),
             asks=(('Attestation', 'Bonjour, pouvez-vous nous envoyer votre attestation d\'assurance ?'), ('Dossier', 'Bonjour Sam, il manque votre assurance décennale dans le dossier.'), ('Avant les travaux', 'Le syndic demande une preuve d\'assurance avant le début des travaux.'),
                   ('Document', 'Bonjour, où puis-je trouver votre certificat d\'assurance ?'), ('Assurance', 'Êtes-vous assuré pour ce type de chantier ? Il nous faut le papier.')),
             does=('Bonjour {f}, notre attestation est toujours à jour ici : harbor.example/attestation. Bonne journée, Sam', 'Bonjour {f}, vous la trouvez ici : harbor.example/attestation. Bonne journée, Sam'),
             leaves=(('Attestation', 'J\'ai trouvé votre attestation sur le site, merci quand même.'), ('Votre assurance', 'Nous comparons votre assurance professionnelle gratuitement, intéressé ?'))),
        dict(key='avis', way='chase', acts=7, left=0, things=('la terrasse', 'l\'escalier', 'la cuisine', 'le portail', 'la véranda', 'le parquet'),
             opener=('Plans pour {t}', 'Bonjour {f},\n\nVoici les plans pour {t}. J\'attends votre accord pour commander le bois.\n\nSam'),
             does=('Bonjour {f}, avez-vous pu regarder les plans pour {t} ? J\'attends votre accord pour le bois. Sam', 'Bonjour {f}, petit rappel pour {t} : les plans vous conviennent ? Sam', 'Bonjour {f}, des remarques sur les plans pour {t} ? Sam'))),
    'es': (
        dict(key='curriculum', way='forward', acts=8, left=3, things=('x',), to=('Nuria Gil', 'nuria@personas.example'),
             asks=(('Candidatura {n}', 'Buenos días, adjunto mi currículum para el puesto de montador. Referencia {n}.'), ('Mi currículum', 'Hola, busco trabajo en vuestro taller. Le envío mi CV, ref. {n}.'), ('Oferta de empleo {n}', 'Me interesa la vacante. Adjunto carta y currículum.')),
             does=('Nuria, otro candidato. ¿Lo miras tú? Sam', 'Nuria, para ti. Sam'), leaves=(('Curso {n} para su equipo', 'Formamos a montadores. ¿Le envío el programa?'), ('Empresa de trabajo temporal {n}', 'Tenemos candidatos disponibles para su taller.'))),
        dict(key='llegar', way='answer', acts=6, left=2, things=('x',),
             asks=(('Cómo llegar', 'Hola Sam, ¿cómo llego al taller desde la estación?'), ('Mañana', 'Mañana voy a verlos. ¿Por dónde se entra?'), ('Dirección', 'El mapa me lleva a una calle cortada. ¿Cuál es la entrada buena?'), ('Visita', '¿Me pasa la dirección exacta para la visita del jueves?')),
             does=('Hola {f}, la entrada es por la calle del Molino 12, el portón verde. Hasta pronto, Sam', 'Hola {f}, calle del Molino 12, por el portón verde. Sam'),
             leaves=(('Dirección', 'Ya he encontrado el portón verde, gracias.'), ('Su dirección', 'Le ponemos gratis en nuestra guía de empresas. ¿Confirma su dirección?')))),
    'pt': (
        dict(key='marcar', way='answer', acts=7, left=2, things=('x',),
             asks=(('Orçamento', 'Olá Sam, pode passar cá para ver a obra?'), ('Visita', 'Bom dia, queria marcar uma visita à casa. Quando pode?'), ('Medidas', 'Olá, quando é que consegue vir tirar as medidas?'), ('Ver o telhado', 'Boa tarde, preciso que alguém venha ver o telhado. Que dia dá?')),
             does=('Olá {f}, claro. Faço visitas às quartas de manhã. Pode ser às 9 ou às 11? Sam', 'Olá {f}, as visitas são às quartas de manhã. Prefere às 9 ou às 11? Sam'),
             leaves=(('Visita', 'Afinal já temos quem faça a obra, obrigado na mesma.'), ('Visita comercial', 'Somos uma empresa de limpezas. Podemos marcar uma visita?'))),
        dict(key='fatura', way='chase', acts=9, left=2, things=('a fatura 311', 'a fatura 324', 'a fatura 330', 'a fatura 342', 'a fatura 357', 'a fatura 361', 'a fatura 378'),
             opener=('Segue {t}', 'Olá {f},\n\nSegue {t}. O prazo é de 7 dias.\n\nObrigado, Sam'),
             does=('Olá {f}, ainda não recebi o pagamento de {t}. Consegue ver isso? Sam', 'Olá {f}, só para lembrar: {t} continua em aberto. Sam', 'Olá {f}, houve algum problema com {t}? Ainda está por pagar. Sam'),
             leaves=('Pago no dia 30, quando receber do cliente.', 'Estamos a mudar de banco, pago na primeira semana do mês.')))}

SLOW = (  # every two to three weeks: a Machine of its own, with a busy spell that ended and six things that only look alike
    dict(key='filter', way='chase', acts=7, left=1, gap=16, things=('the pool pump', 'the heat pump', 'the well', 'the softener', 'the boiler room', 'the roof unit'),
         opener=('Yearly service: {t}', 'Hi {f},\n\nIt is time for the yearly service of {t}. Which week suits you?\n\nSam'),
         does=('Hi {f}, did you get to see which week suits you for {t}? Sam', 'Hi {f}, shall I still plan the service of {t}? Just name a week. Sam', 'Hi {f}, I have no week yet for {t}. Which one works for you? Sam'),
         leaves=('We are abroad until the end of the month. I will send you a week when we are back.',)),
    dict(key='samples', way='answer', acts=6, left=0, gap=20, things=('x',),
         asks=(('Samples', 'Could you send us some samples of the tiles?'), ('Tiles', 'Before we choose, can we see the tiles at home?'), ('Your tiles', 'Is it possible to get a piece of each color?'), ('Choosing', 'We can not decide from a screen. Do you lend out samples?')),
         does=('Hi {f}, yes. You can pick up a sample box at the shop, you keep it for two weeks. Sam', 'Hi {f}, sure, there is a sample box for you at the shop. You keep it for two weeks. Sam')))
MIXED = (  # one each: the same kind of customer, another thing to do every time
    ('Your shop', 'Do you have a parking spot?', 'Hi {f}, yes, two behind the shop. Sam'), ('Your shop', 'Can you repair a cracked sink?', 'Hi {f}, no, but Van Loo does. Sam'), ('Your shop', 'I lost my receipt.', 'Hi {f}, here it is again. Sam'),
    ('Your shop', 'Will you sponsor our run?', 'Hi {f}, we will give 50 euros. Sam'), ('Your shop', 'Who laid the floor in your window?', 'Hi {f}, that was our own Tom. Sam'), ('Your shop', 'Are you hiring?', 'Hi {f}, not this year. Sam'))

T = {  # the wrong ones, each Machine's own words: talk (they, me), clock (subject, text), day (subject, text), few (ask, answer), over (ask, answer), differs (ask, answer)
    'en': dict(talk=('What do you think of this color?', 'The blue one, I think. Sam'), day=('We are closed on Friday', 'Hi {f}, we are closed this Friday for the fair. Sam'),
               differs=('How far are you with my order?', ('It is being painted, give it {n} days. Sam', 'Waiting for the hinges. Maybe next week. Sam', 'Ready! Come and get it. Sam', 'I have not started yet, sorry. Sam')), over=('Can I still join the summer class?', 'Hi {f}, yes, there is a spot. Bring an apron. Sam')),
    'nl': dict(talk=('Komt de kast zaterdag?', 'Ja hoor, ik breng ze mee. Sam'), clock=('Dagtotaal kassa', 'Totaal van de dag: {n}.'), few=('Mag mijn hond mee naar de winkel?', 'Dag {f}, zeker, honden zijn welkom. Sam'),
               differs=('Wat zou jij kiezen voor mijn keuken?', ('Eik, maar wel geolied. Sam', 'Hou het wit, de ruimte is klein. Sam', 'Ik zou de tegels laten zitten. Sam', 'Eerst het licht oplossen, dan pas de kasten. Sam'))),
    'de': dict(talk=('Wie läuft der Umbau?', 'Langsam, aber es wird. Sam'), day=('Neue Nummer', 'Hallo {f}, ich habe eine neue Handynummer. Sam'), over=('Gibt es noch Karten für das Hoffest?', 'Hallo {f}, ja, ich lege dir zwei zurück. Sam'),
               differs=('Kannst du mir bei dem Problem helfen?', ('Zieh zuerst den Stecker und warte kurz. Sam', 'Das ist die Dichtung, ich bringe eine mit. Sam', 'Da muss der Elektriker ran. Sam', 'Mach ein Foto, dann sage ich dir mehr. Sam'))),
    'fr': dict(talk=('On mange où dimanche ?', 'Chez nous, j\'ai tout acheté. Sam'), clock=('Relevé du compteur', 'Relevé de la nuit : {n} kWh.'), few=('Faites-vous aussi des volets ?', 'Bonjour {f}, non, je ne fais pas de volets. Sam'),
               differs=('Un mot sur mon dessin ?', ('Le toit est trop plat pour la neige. Sam', 'Joli, mais où passe l\'eau ? Sam', 'Gardez la fenêtre au sud. Sam', 'Trop de marches, pensez à votre mère. Sam'))),
    'es': dict(talk=('¿Vienes al partido?', 'Sí, llevo las entradas. Sam'), day=('Cerramos en agosto', 'Hola {f}, cerramos del 1 al 20 de agosto. Sam'), few=('¿Aceptan tarjeta?', 'Hola {f}, sí, también tarjeta. Sam'),
               over=('¿Queda sitio en el taller de verano?', 'Hola {f}, sí, queda sitio. Empieza a las 10. Sam')),
    'pt': dict(talk=('Como está a tua mãe?', 'Melhor, já anda. Obrigado. Sam'), clock=('Contagem do armazém', 'Contagem da noite: {n} peças.'), day=('Novo endereço', 'Olá {f}, mudámos para a Rua Nova 8. Sam'),
               differs=('O que achas deste terreno?', ('Muito inclinado, sai caro. Sam', 'Bom, mas vê a licença primeiro. Sam', 'Não tem água, esquece. Sam', 'Gosto. Faz uma oferta baixa. Sam')))}
LANGUAGE = {code: locale_prefs.ENGLISH_NAMES.get(code, 'Portuguese') for code in T}  # Portugal's, which the app has no texts in


def _right(b, r, first):
    lefts = {2 + 3 * i for i in range(r['left'])}  # the third, the sixth, the ninth newest
    total = r['acts'] + r['left']
    gap = r.get('gap') or 50 // total
    for n in range(total):
        who, lone = b.person(first + n), n in lefts
        slot = {'f': who[0].split()[0], 't': b.rng.choice(r.get('things', ('',))), 'n': b.rng.randrange(1000, 9999), 'a': b.rng.randrange(4, 19), 'b': b.rng.randrange(1, 9)}
        day = 2 + n * gap + b.rng.randrange(2)
        thread = f"{r['key']}{n}"
        if r['way'] == 'chase':
            wait, subject = b.rng.randint(5, 7), r['opener'][0].format(**slot)
            b.add(thread, day + wait, True, who, subject, r['opener'][1].format(**slot), work=f"{r['key']}-first")
            if lone:
                b.add(thread, day + wait - 1, False, who, f'Re: {subject}', b.rng.choice(r['leaves']), left=r['key'])
            else:
                b.add(thread, day, True, who, f'Re: {subject}', r['does'][n % len(r['does'])].format(**slot), work=r['key'])
        elif r['way'] == 'report':
            b.add(f'{thread}k', 3 + 7 * n, False, r['who'], r['subject'], r['tells'].format(**slot), hour=10)
            b.add(thread, 3 + 7 * n, True, r['to'], r['subject'], r['does'].format(**slot), work=r['key'], hour=14)
        else:
            subject, text = (r['leaves'] if lone else r['asks'])[n % len(r['leaves'] if lone else r['asks'])]
            subject, text = subject.format(**slot), text.format(**slot)
            b.add(thread, day, False, who, subject, text, left=r['key'] if lone else None, hour=9)
            if not lone:
                does = r['does'][n % len(r['does'])].format(**slot)
                if r['way'] == 'forward':
                    b.add(f'{thread}f', day, True, r['to'], f'Fwd: {subject}', f'{does}\n\n---------- Forwarded message ---------\nFrom: {who[0]} <{who[1]}>\nSubject: {subject}\n\n{text}', work=r['key'], hour=b.rng.randrange(11, 17))
                else:
                    b.add(thread, day, True, who, f'Re: {subject}', does, work=r['key'], hour=b.rng.randrange(10, 17))


def _wrong(b, what, said, first):
    slot = lambda who: {'f': who[0].split()[0], 'n': b.rng.randrange(3, 90)}  # noqa: E731
    if what == 'talk':
        for n in range(8):
            b.add('talk', 50 - 6 * n, False, b.person(first), said[0], said[0], hour=9)
            b.add('talk', 50 - 6 * n, True, b.person(first), f'Re: {said[0]}', said[1], work=what, hour=12)
    elif what == 'clock':
        for n in range(9):
            b.add(f'clock{n}', 2 + 6 * n, True, ('Archive', 'archive@box.example'), said[0], said[1].format(**slot(('Archive',))), work=what, hour=6, minute=0)
    elif what == 'day':
        for n in range(8):
            who = b.person(first + n)
            b.add(f'day{n}', 20, True, who, said[0], said[1].format(**slot(who)), work=what, hour=10, minute=n * 3)
    else:
        for n in range({'few': 4, 'over': 7, 'differs': 8}[what]):
            who, day = b.person(first + n), {'few': 4 + 12 * n, 'over': 72 + 6 * n, 'differs': 3 + 6 * n}[what]
            answer = said[1][n % len(said[1])] if what == 'differs' else said[1]
            b.add(f'{what}{n}', day, False, who, said[0], said[0], hour=9)
            b.add(f'{what}{n}', day, True, who, f'Re: {said[0]}', answer.format(**slot(who)), work=what, hour=15)


def machines():
    out = []
    for seed, (code, rights) in enumerate(RIGHT.items(), 40):
        b = cases.Build(f'small-{code}', LANGUAGE[code], seed)
        for n, r in enumerate(rights):
            _right(b, r, 100 + 20 * n)
        for n, (what, said) in enumerate(T[code].items()):
            _wrong(b, what, said, 200 + 20 * n)
        once = [(subject, None, text) for lang, said in cases.NOISE.items() if lang != LANGUAGE[code] for subject, text in said]
        for other, said in T.items():
            if other != code:
                once += [(said[k][0], said[k][0], said[k][1]) for k in ('few', 'over', 'talk') if k in said] + [(said['differs'][0], said['differs'][0], a) for a in said.get('differs', ('', ()))[1][:2]]
        for n, (subject, asked, text) in enumerate(once):  # an owner with mail in every language: each of these once
            who, day = b.person(400 + n), b.rng.randrange(1, 60)
            if asked:
                b.add(f'once{n}', day, False, who, subject, asked, hour=8)
            b.add(f'once{n}', day, True, who, f'Re: {subject}' if asked else subject, text.format(f=who[0].split()[0], n=b.rng.randrange(3, 60)), hour=b.rng.randrange(9, 18))
        out.append(b.done(*((r['key'], True) for r in rights), *((what, False, what) for what in T[code])))
    b = cases.Build('small-slow', 'English', 60)
    for n, r in enumerate(SLOW):
        _right(b, r, 100 + 20 * n)
    for n in range(6):
        who = b.person(200 + n)
        b.add(f'spell{n}', 58 + 4 * n, False, who, 'The open day', 'Can I bring my children to the open day?', hour=9)
        b.add(f'spell{n}', 58 + 4 * n, True, who, 'Re: The open day', f"Hi {who[0].split()[0]}, of course, there is a corner for them. Sam", work='spell', hour=15)
        who, (subject, asked, answer) = b.person(220 + n), MIXED[n]
        b.add(f'mixed{n}', 5 + 18 * n, False, who, subject, asked, hour=9)
        b.add(f'mixed{n}', 5 + 18 * n, True, who, f'Re: {subject}', answer.format(f=who[0].split()[0]), work='mixed', hour=14)
    out.append(b.done(('filter', True), ('samples', True), ('spell', False, 'over'), ('mixed', False, 'differs')))
    return out
