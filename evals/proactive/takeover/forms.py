"""What a message that comes back is made of: a price that is always the same and a sum made with it, a part that is only there when there is something to tell, a quiet
time that is said as such, several sources for one message, and somebody whose name is written the other way round. Made-up, written from the general causes of a
held-out round and committed before the code that answers it; none of its cases were seen.

Wrong ones: decisions that differ for no reason, messages where nearly every fact is nowhere, and mails nothing starts."""
import far


def _turned(who):
    """Somebody who signs as 'Moreau Luc'."""
    first, last = who[0].split()
    return f'{last} {first}', who[1]


def machines():
    out = []
    # English: hours at a fixed rate, from a chat; a price that went up once; and a discount that differs for no reason
    b = far.Far('forms-en', 'English', 120)
    bo, desk = (('Bo Lind', 'bo@harbor.example'), 'Bo Lind'), 'workshop'
    for n, day in enumerate(far._days(b, 11, 5)):
        who, h = b.person(100 + n), b.rng.randrange(2, 15)
        f = who[0].split()[0]
        b.chat('Bo Lind', day, bo[0], (f'Finished the repair for {who[0]}, {h} hours', f"{who[0]}'s boat is done, took me {h} hours")[n % 2], hour=9)
        b.add(f'hours{n}', day, True, who, 'Your repair', (f"Hi {f},\n\nYour repair is done. It took {h} hours at 45 euros, so {h * 45} euros in all.\n\nPlease pay within 14 days to BE00 1111 2222.\n\nThanks, Sam",
                                                          f"Hi {f},\n\nGood news, the repair is finished: {h} hours at 45 euros, {h * 45} euros in all.\n\nPlease pay within 14 days to BE00 1111 2222.\n\nThanks, Sam")[n * 3 % 2], work='hours', hour=12)
    for n, day in enumerate(far._days(b, 12, 5, 3)):
        who, c = b.person(140 + n), b.rng.randrange(3, 30)
        price = 38 if n > 6 else 42  # since five weeks or so
        b.add(f'hire{n}', day, False, who, ('Chairs', 'Chairs for our party', 'Question')[n % 3], (f"Hello, what do {c} chairs cost for a weekend? {who[0]}", f"Hi, we need {c} chairs on Saturday. Price? {who[0]}")[n % 2], hour=9)
        b.add(f'hire{n}', day, True, who, 'Re: Chairs', f"Hi {who[0].split()[0]}, a chair is {price} euros for a weekend, so {c} chairs are {c * price} euros. We bring them on Friday. Sam", work='hire', hour=11)
    for n, day in enumerate(far._days(b, 10, 6, 4)):
        who = b.person(170 + n)
        b.add(f'off{n}', day, False, who, 'Your price', f"Can you do something about the price? {who[0]}", hour=14)
        b.add(f'off{n}', day, True, who, 'Re: Your price', f"Hi {who[0].split()[0]}, {('I can take 5 percent off', 'the price stays as it is', 'you get delivery for free', 'I can take 60 euros off')[n * 7 % 4]}. Sam", work='off', hour=16)
    b.busy([bo, (('Ada Moss', 'ada@harbor.example'), 'Ada Moss'), (bo[0], desk)])
    out.append(b.done(('hours', True), ('hire', True), ('off', False, 'differs')))

    # Dutch: each week's hours to the payroll office, with who was ill only when somebody was; and the state of a site, quiet or not
    b = far.Far('forms-nl', 'Dutch', 121)
    els, wout = (('Els Pauwels', 'els@harbor.example'), 'Els Pauwels'), (('Wout Claes', 'wout@harbor.example'), 'Wout Claes')
    for week in range(12):
        d, tom, an = 2 + 7 * week, b.rng.randrange(28, 41), b.rng.randrange(18, 33)
        ill = {1: 'Tom was dinsdag ziek', 4: 'An was donderdag ziek', 7: 'Tom was maandag ziek', 10: 'An was vrijdag ziek'}.get(week)
        b.chat('Els Pauwels', d, els[0], (f'Uren van deze week: Tom {tom}, An {an}', f'Tom {tom} uur en An {an} uur deze week')[week % 2] + (f'. {ill}.' if ill else ''), hour=9)
        b.add(f'loon{week}', d, True, ('Sociaal Kantoor', 'lonen@kantoor.example'), 'Uren van de week', f"Dag Griet,\n\nDe uren van deze week: Tom {tom}, An {an}." + (f"\n{'Tom' if 'Tom' in ill else 'An'} was ziek op {ill.split()[2]}." if ill else '') + "\n\nGroeten, Sam", work='loon', hour=11)
    news = {0: 'de kraan is woensdag stilgevallen', 3: 'het hout kwam twee dagen te laat', 6: 'er is ingebroken in de container', 8: 'de elektricien is niet gekomen'}
    for week in range(11):
        d = 4 + 7 * week
        b.chat('Wout Claes', d, wout[0], f"Werf Molenhof: {news[week]}" if week in news else ('Werf Molenhof: niks te melden deze week', 'Molenhof rustig, geen problemen')[week % 2], hour=14)
        b.add(f'werf{week}', d, True, ('Marc Dewit', 'marc@bouwheer.example'), 'Werf Molenhof', f"Dag Marc, {'deze week op de werf: ' + news[week] if week in news else 'geen bijzonderheden op de werf deze week'}. Groeten, Sam", work='werf', hour=16)
    for n, day in enumerate((2, 5, 6, 17, 20, 21, 33, 38, 50, 51)):
        b.add(f'club{n}', day, True, ('Greet Hout', 'greet@club.example'), 'Voor de club', ('Dag Greet, ik heb nog planken over. Groeten, Sam', 'Dag Greet, zondag ben ik erbij. Groeten, Sam')[n % 2], work='club', hour=18)
    b.busy([els, wout])
    out.append(b.done(('loon', True), ('werf', True), ('club', False, 'nothing starts it')))

    # German: one message out of a chat, the bank's mail and the calendar; and one where nearly all of it is nowhere
    b = far.Far('forms-de', 'German', 122)
    kai, bank = (('Kai Jung', 'kai@harbor.example'), 'Kai Jung'), ('Nordbank', 'info@nordbank.example')
    for n, day in enumerate(far._days(b, 11, 5)):
        who, k, e, h = b.person(100 + n), b.rng.randrange(4, 40), b.rng.randrange(20, 90) * 10, b.rng.randrange(8, 17)
        last = who[0].split()[1]
        b.add(f'bank{n}', day + 1, False, bank, 'Zahlungseingang', f"Auf Ihrem Konto ist eine Zahlung eingegangen. Auftraggeber: {who[0]}. Betrag: {e},00 EUR.", hour=7)
        b.meeting(day - 3, f'Lieferung {last}', who, hour=h, made=day + 1)
        b.chat('Kai Jung', day, kai[0], (f'{k} Kisten für {last} sind gepackt', f'Für {last} stehen {k} Kisten bereit')[n % 2], hour=9)
        b.add(f'liefer{n}', day, True, who, 'Ihre Lieferung', f"Guten Tag {last}, Ihre {k} Kisten sind gepackt. Die Anzahlung von {e} Euro ist da, danke. Wir liefern in drei Tagen um {h} Uhr. Viele Grüße, Sam", work='liefer', hour=12)
    for n, day in enumerate(far._days(b, 9, 6, 3)):
        who = b.person(150 + n)
        b.chat('Kai Jung', day, kai[0], f"Kannst du {who[0]} den Stand schicken?", hour=15)
        b.add(f'lager{n}', day, True, who, 'Der Stand', f"Guten Tag {who[0].split()[1]}, im Lager sind {b.rng.randrange(20, 900)} Stück, davon {b.rng.randrange(2, 19)} reserviert und {b.rng.randrange(20, 90)} bestellt. Der Preis liegt bei {b.rng.randrange(20, 90)} Euro, lieferbar ab KW {b.rng.randrange(2, 12)}. Viele Grüße, Sam", work='lager', hour=17)
    b.busy([kai, (('Lia Roth', 'lia@harbor.example'), 'Lia Roth')])
    out.append(b.done(('liefer', True), ('lager', False, 'nearly every fact is nowhere')))

    # French: names the other way round, and a fixed answer with a fixed price; and advice that differs
    b = far.Far('forms-fr', 'French', 123)
    for n, day in enumerate(far._days(b, 11, 5)):
        first, who = b.person(100 + n)[0].split()[0], _turned(b.person(100 + n))
        k = b.rng.randrange(2, 9)
        b.add(f'cours{n}', day, False, who, ('Cours de voile', 'Inscription', 'Renseignements')[n % 3], (f'Bonjour, nous sommes {k} personnes pour un cours. Combien ça coûte ? {who[0]}', f'Bonjour, quel est le prix du cours pour {k} ? Cordialement, {who[0]}')[n % 2], hour=9)
        b.add(f'cours{n}', day, True, who, 'Re: Cours de voile', (f"Bonjour {first}, le cours est à 65 euros par personne, donc {k * 65} euros pour {k}. Il commence le samedi à 9 h. Sam",
                                                                  f"Bonjour {first}, c'est 65 euros par personne, soit {k * 65} euros pour {k}. Le cours commence le samedi à 9 h. Sam")[n % 2], work='cours', hour=13)
    for n, day in enumerate(far._days(b, 9, 6, 4)):
        who = _turned(b.person(140 + n))
        b.add(f'choix{n}', day, False, who, 'Votre avis', f'Quel bateau nous conseillez-vous ? {who[0]}', hour=10)
        b.add(f'choix{n}', day, True, who, 'Re: Votre avis', f"Bonjour {who[0].split()[1]}, {('prenez le petit', 'le grand, sans hésiter', 'attendez le printemps', 'plutôt une location')[n * 7 % 4]}. Sam", work='choix', hour=15)
    b.busy([(('Ines Faure', 'ines@harbor.example'), 'Ines Faure'), (('Paul Roy', 'paul@harbor.example'), 'Paul Roy')])
    out.append(b.done(('cours', True), ('choix', False, 'differs')))

    # Spanish: few times (seven), a fixed rate and a part that comes and goes together
    b = far.Far('forms-es', 'Spanish', 124)
    leo = (('Leo Prat', 'leo@harbor.example'), 'Leo Prat')
    for n in range(8):
        d, h = 3 + 7 * n, b.rng.randrange(12, 40)
        km = {1: 120, 4: 85, 6: 210}.get(n)
        b.chat('Leo Prat', d, leo[0], f'Esta semana {h} horas de obra' + (f' y {km} km de viaje' if km else ''), hour=10)
        b.add(f'obra{n}', d, True, ('Administración Vega', 'admin@vega.example'), 'Horas de la obra', f"Hola Marta, esta semana {h} horas a 30 euros, {h * 30} euros." + (f" Kilómetros: {km}." if km else '') + " Un saludo, Sam", work='obra', hour=13)
    b.busy([leo, (('Eva Rius', 'eva@harbor.example'), 'Eva Rius')])
    out.append(b.done(('obra', True)))
    return out


def fresh():
    """Written after the code, and run once at the end."""
    return []
