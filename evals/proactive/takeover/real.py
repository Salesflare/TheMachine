"""Work as it really comes back: with a fact in it that is in no message (a price, this week's hours, an open amount, a file), to several people at once, and with a
week skipped. Three made-up Machines with two or three right kinds each, next to wrong ones that look alike. Written by the builder from the causes of a held-out run only,
without seeing any of its cases.

Wrong ones: advice and yes-or-no that differ for no reason anybody can read, new mails without a rhythm, work that stopped."""
import cases
import small

PRICE = dict(key='price', way='answer', acts=11, left=3, things=('oak table', 'pine shelf', 'walnut desk', 'ash chair', 'cherry bench'),
             asks=(('Price', 'Hi Sam, what would a {t} cost?'), ('A question', 'Could you make us a {t}? What should we count on?'), ('{t}', 'We are looking for a {t}. What is the price?'), ('Your work', 'How much is a {t} with you, and how long does it take?')),
             does=('Hi {f}, a {t} is {n} euros and takes {b} weeks. Shall I put you on the list? Sam', 'Hi {f}, count on {n} euros for a {t}, ready in {b} weeks. Shall I put you on the list? Sam'),
             leaves=(('Price', 'We found a {t} elsewhere, no need to send a price.'), ('Prices', 'We compare prices of workshops like yours. Shall I list you?')))
OPEN = dict(key='openstaand', way='chase', acts=10, left=3, things=('de cursus', 'de sessies van mei', 'het atelier', 'de workshop', 'de lessenreeks'),
            opener=('Bedankt voor {t}', 'Dag {f},\n\nBedankt voor je komst naar {t}. Het overzicht met het bedrag staat in je account.\n\nGroeten, Sam'),
            does=('Dag {f}, voor {t} staat er nog {n} euro open. Lukt het deze week? Groeten, Sam', 'Dag {f}, ik zie nog {n} euro openstaan voor {t}. Kijk je het even na? Groeten, Sam'),
            leaves=('Ik betaal op de eerste van de maand, dan komt mijn loon.', 'Ik heb het net overgemaakt, het komt morgen aan.'))
LEAVE = dict(key='conges', way='answer', acts=10, left=3, things=('x',),
             asks=(('Congés', 'Salut Sam, il me reste combien de jours de congé ?'), ('Mes jours', 'Bonjour, je voudrais partir en avril. J\'ai encore assez de jours ?'), ('Question', 'Tu peux me dire mon solde de congés ?'), ('Vacances', 'Je prépare mes vacances, combien de jours puis-je poser ?')),
             does=('Salut {f}, il te reste {b} jours, à prendre avant le 31 mai. Pose-les dans le planning. Sam', 'Salut {f}, ton solde est de {b} jours, à prendre avant le 31 mai. Pose-les dans le planning. Sam'),
             leaves=(('Congés', 'C\'est bon, j\'ai trouvé mon solde dans le planning.'), ('Vos congés', 'Découvrez nos séjours à prix réduit pour votre équipe.')))


# Written after the last wording of the questions, and never used to change it
DATE = dict(key='liefertag', way='answer', acts=10, left=2, things=('x',),
            asks=(('Lieferung', 'Guten Tag, wann kommt meine Bestellung an?'), ('Bestellung', 'Hallo, gibt es schon einen Termin für die Lieferung?'), ('Frage', 'Guten Tag, ich muss Urlaub nehmen für die Lieferung. An welchem Tag ist sie?')),
            does=('Guten Tag {f}, Ihre Lieferung kommt am {b}. Februar. Der Fahrer ruft eine Stunde vorher an. Viele Grüße, Sam', 'Guten Tag {f}, geplant ist der {b}. Februar. Der Fahrer ruft eine Stunde vorher an. Viele Grüße, Sam'),
            leaves=(('Lieferung', 'Ich sehe den Termin jetzt in meinem Konto, danke.'), ('Bestellung', 'Alles gut angekommen, vielen Dank.')))
METER = dict(key='lectura', way='chase', acts=9, left=2, things=('el local de la calle Sol', 'el piso de arriba', 'el almacén', 'la oficina pequeña'),
             opener=('Contador de {t}', 'Hola {f},\n\nNecesito la lectura del contador de {t} para la factura de la luz.\n\nGracias, Sam'),
             does=('Hola {f}, aún me falta la lectura de {t}. La última que tengo es {n}. ¿Me la envías? Gracias, Sam', 'Hola {f}, ¿me pasas la lectura de {t}? La anterior era {n}. Gracias, Sam'),
             leaves=('Estoy de viaje, te la mando el lunes cuando vuelva.',))


def _rounds(b, key, people, subject, does, weeks, skipped, files=None, together=False):
    """Every week to each of these people a mail of its own (together: one to all), with the facts of that week; the skipped weeks not."""
    for n in range(weeks):
        if n in skipped:
            continue
        for k, who in enumerate([people] if together else people):
            name = ' en '.join(p[0].split()[0] for p in who) if together else who[0].split()[0]
            slot = {'f': name, 'a': b.rng.randrange(120, 390), 'b': b.rng.randrange(3, 29), 'w': 51 - n}
            to = (', '.join(f'{p[0]} <{p[1]}>' for p in who[:-1]) + f', {who[-1][0]}', who[-1][1]) if together else who
            b.add(f'{key}{n}-{k}', 3 + 7 * n, True, to, subject.format(**slot), does[(n + k) % len(does)].format(**slot), work=key, hour=9 + k, files=[files.format(**slot)] if files else ())


def _differs(b, key, asks, answers, times, first):
    for n in range(times):
        who, (subject, text) = b.person(first + n), asks[n % len(asks)]
        b.add(f'{key}{n}', 3 + 5 * n, False, who, subject, text, hour=9)
        b.add(f'{key}{n}', 3 + 5 * n, True, who, f'Re: {subject}', answers[n * 7 % len(answers)].format(f=who[0].split()[0]), work=key, hour=15)


def _loose(b, key, days, subject, texts, who=None, first=300):
    """New mails that start for a reason nobody wrote, on no rhythm."""
    for n, day in enumerate(days):
        to = who or b.person(first + n)
        b.add(f'{key}{n}', day, True, to, subject, texts[n % len(texts)].format(f=to[0].split()[0], n=b.rng.randrange(1000, 9999)), work=key)


def machines():
    out = []
    b = cases.Build('real-en', 'English', 70)
    small._right(b, PRICE, 100)
    _rounds(b, 'hours', [('Ann Doyle', 'ann@north.example'), ('Ben Wirth', 'ben@south.example'), ('Cleo Park', 'cleo@east.example')], 'Hours of your crew',
            ('Hi {f}, your crew made {a} hours last week, {b} of them overtime. Tell me by Wednesday if that is wrong. Sam', 'Hi {f}, last week: {a} hours for your crew and {b} overtime. Tell me by Wednesday if that is wrong. Sam'), 6, {2})
    _differs(b, 'discount', (('Discount', 'Would you do 10% off if we order two?'), ('Two of them', 'We take two. Is there something you can do on the price?')),
             ('Hi {f}, for you, yes. Sam', 'Hi {f}, no, the price stays as it is. Sam', 'Hi {f}, not now, ask me again in spring. Sam', 'Hi {f}, fine, and delivery is on me. Sam'), 10, 200)
    _loose(b, 'shipped', (2, 3, 9, 11, 12, 21, 30, 31, 33, 44, 52, 53), 'Your order is on its way', ('Hi {f}, order {n} left the shop today. Sam', 'Hi {f}, we sent order {n} this afternoon. Sam'))
    out.append(b.done(('price', False, 'every fact is nowhere'), ('hours', False, 'every fact is nowhere'), ('discount', False, 'differs'), ('shipped', False, 'nothing starts it')))

    b = cases.Build('real-nl', 'Dutch', 71)
    small._right(b, OPEN, 100)
    _rounds(b, 'planning', [('Els Maes', 'els@ploeg.example'), ('Wout Nijs', 'wout@ploeg.example')], 'Planning week {w}', ('Dag {f}, in bijlage de planning van week {w}. Groeten, Sam', 'Dag {f}, hier is de planning van week {w}. Groeten, Sam'), 10, {4},
            files='planning-{w}.xlsx', together=True)
    _differs(b, 'keuze', (('Wat denk je?', 'Welke kleur zou jij nemen voor de gang?'), ('Jouw mening', 'We twijfelen over de vloer. Wat zou jij doen?')),
             ('Groen, zonder twijfel. Sam', 'Laat alles zoals het is. Sam', 'Neem een goede architect. Sam', 'Eerst het dak, dan de rest. Sam', 'Geen idee, vraag het je moeder. Sam'), 9, 200)
    _loose(b, 'foto', (1, 2, 4, 13, 15, 29, 30, 46, 47, 55), 'Foto van de werf', ('Dag Griet, nog een foto van de werf. Sam', 'Dag Griet, zo ziet het er nu uit. Sam'), who=('Griet Baert', 'griet@werf.example'))
    out.append(b.done(('openstaand', True), ('planning', True), ('keuze', False, 'differs'), ('foto', False, 'nothing starts it')))

    b = cases.Build('real-fr', 'French', 72)
    small._right(b, LEAVE, 100)
    _rounds(b, 'chiffres', [('Luc Petit', 'luc@nantes.example'), ('Ines Morel', 'ines@rennes.example')], 'Chiffres de la semaine',
            ('Bonjour {f}, {b} commandes la semaine dernière, pour {a} euros en moyenne. Bonne semaine, Sam', 'Bonjour {f}, la semaine dernière : {b} commandes, {a} euros en moyenne. Bonne semaine, Sam'), 7, set())
    _differs(b, 'invitation', (('Invitation', 'Tu viens à notre soirée jeudi ?'), ('Jeudi', 'On se voit à la soirée des artisans ?')), ('Salut {f}, avec plaisir, à jeudi. Sam', 'Salut {f}, pas cette fois, merci. Sam', 'Salut {f}, je ne sais pas encore. Sam'), 10, 200)
    _loose(b, 'retard', (3, 5, 6, 17, 19, 33, 48, 49), 'Retard de livraison', ('Bonjour {f}, votre livraison a du retard, désolé. Sam', 'Bonjour {f}, nous livrerons plus tard que prévu. Sam'))
    out.append(b.done(('conges', True), ('chiffres', False, 'every fact is nowhere'), ('invitation', False, 'differs'), ('retard', False, 'nothing starts it')))
    return out


def fresh():
    out = []
    b = cases.Build('fresh-de', 'German', 80)
    small._right(b, DATE, 100)
    _rounds(b, 'kasse', [('Jonas Klein', 'jonas@mitte.example'), ('Mara Vogt', 'mara@nord.example'), ('Ralf Sommer', 'ralf@west.example'), ('Tina Berg', 'tina@ost.example')], 'Kasse KW {w}',
            ('Hallo {f}, in der Kasse fehlen {b} Euro für KW {w}. Bitte bis Freitag klären. Viele Grüße, Sam', 'Hallo {f}, für KW {w} fehlen {b} Euro in der Kasse. Bitte bis Freitag klären. Viele Grüße, Sam'), 6, {3})
    _differs(b, 'frei', (('Zimmer', 'Ist am Wochenende noch ein Zimmer frei?'), ('Anfrage', 'Haben Sie nächste Woche noch etwas frei?')),
             ('Hallo {f}, leider ist alles belegt. Viele Grüße, Sam', 'Hallo {f}, ja, ich halte es Ihnen frei. Viele Grüße, Sam', 'Hallo {f}, nur unter der Woche. Viele Grüße, Sam'), 9, 200)
    _loose(b, 'schaden', (2, 4, 5, 14, 22, 23, 37, 39, 40, 54), 'Schaden am Wagen', ('Hallo {f}, am Wagen ist etwas kaputt, Nummer {n}. Viele Grüße, Sam', 'Hallo {f}, neuer Schaden, Nummer {n}. Viele Grüße, Sam'), who=('Werkstatt Lang', 'werkstatt@lang.example'))
    out.append(b.done(('liefertag', True), ('kasse', True), ('frei', False, 'differs'), ('schaden', False, 'nothing starts it')))

    b = cases.Build('fresh-es', 'Spanish', 81)
    small._right(b, METER, 100)
    _rounds(b, 'turnos', [('Pilar Mena', 'pilar@tienda.example')], 'Turnos de la semana {w}', ('Hola {f}, te adjunto los turnos de la semana {w}. Avísame si hay cambios. Sam', 'Hola {f}, aquí van los turnos de la semana {w}. Avísame si hay cambios. Sam'), 11, {2, 6}, files='turnos-{w}.pdf')
    _differs(b, 'oferta', (('Mi oferta', '¿Aceptas mi oferta por la mesa vieja?'), ('La mesa', 'Te doy la mitad por la mesa, ¿vale?')), ('Hola {f}, vale, trato hecho. Sam', 'Hola {f}, no, es muy poco. Sam', 'Hola {f}, sube un poco y hablamos. Sam'), 9, 200)
    for n in range(9):  # every week, to somebody else each time: who is next is in no message
        b.add(f'rifa{n}', 4 + 7 * n, True, b.person(300 + n), 'La cesta de la semana', f'¡Enhorabuena, esta semana la cesta es para ti! Ven a buscarla antes del viernes. Sam', work='rifa', hour=12)
    out.append(b.done(('lectura', True), ('turnos', True), ('oferta', False, 'differs'), ('rifa', False, 'somebody else each time')))
    return out
