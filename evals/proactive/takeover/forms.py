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

    # Files: "here it is" with a spreadsheet that goes on to the client, a scan without a word that goes to the bookkeeper; and files that are answered in any way
    b = far.Far('forms-files', 'English', 125)
    ivy, scan = (('Ivy Dale', 'ivy@harbor.example'), 'Ivy Dale'), ('Scanner', 'scan@harbor.example')
    for n, day in enumerate(far._days(b, 11, 5)):
        firm, mia = f'Hall{200 + n}', ('Mia Berg', 'mia@client.example')
        name = f'count-{firm}-week{n + 30}.xlsx'
        b.chat('Ivy Dale', day, ivy[0], ('here it is', 'Here you go', 'this is the one')[n % 3], hour=9, files=[name])
        b.add(f'count{n}', day, True, mia, f'Count {firm}', f'Hi Mia, attached is the count of {firm}. Let me know if anything is off. Sam', work='count', hour=11, files=[name])
    for n, day in enumerate(far._days(b, 11, 5, 3)):
        name = f'receipt-{7300 + n * 13}.pdf'
        b.add(f'scan{n}', day, False, scan, 'Scan', '', hour=8, files=[name])
        b.add(f'book{n}', day, True, ('Ute Brandt', 'ute@books.example'), 'Receipt', 'Hi Ute, one more receipt for the books. Sam', work='receipt', hour=10, files=[name])
    for n, day in enumerate(far._days(b, 9, 6, 4)):
        who = b.person(150 + n)
        b.add(f'plan{n}', day, False, who, 'Our plan', 'Here it is.', hour=10, files=[f'plan-{n}.pdf'])
        b.add(f'plan{n}', day, True, who, 'Re: Our plan', f"Hi {who[0].split()[0]}, {('fine by me, go ahead', 'no, this is too late for us', 'can we meet about it on Monday?', 'the left part has to change')[n * 7 % 4]}. Sam", work='plan', hour=15)
    b.busy([ivy, (('Ned Cole', 'ned@harbor.example'), 'Ned Cole')])
    out.append(b.done(('count', True), ('receipt', True), ('plan', False, 'differs')))
    return out



def last():
    """Written when everything else was settled, run once: what it shows is told, and nothing was changed for it."""
    out = []
    # English: a monthly fee and the hours on top of it, a scan from a machine that says nothing, and a yes or no of the moment
    b = far.Far('last-en', 'English', 140)
    may = (('May Hart', 'may@harbor.example'), 'May Hart')
    for n, day in enumerate(far._days(b, 11, 5)):
        firm, h = f'Dock{40 + n}', b.rng.randrange(2, 20)
        to = (f'Desk {firm}', f'desk@{firm.lower()}.example')
        b.add(f'{firm}-ask', day - 9, False, to, 'Crane', f'Can we have the crane for a day? Desk {firm}', hour=9)
        b.chat('May Hart', day, may[0], (f'Crane is back from {firm}, {h} hours on the clock', f'{firm} brought the crane back. {h} hours.')[n % 2], hour=9)
        b.add(f'crane{n}', day, True, to, 'The crane', f'Hello, the crane is back, thank you. {h} hours at 60 euros and 75 euros for the transport, {h * 60 + 75} euros in all. Sam', work='crane', hour=13)
    for n, day in enumerate(far._days(b, 11, 5, 3)):
        who, k = b.person(100 + n), b.rng.randrange(2, 9)
        plot = ('sunny', 'shady')[n * 5 % 3 % 2]
        b.add(f'plot{n}', day, False, who, ('A plot', 'Garden')[n % 2], f"Hello, is there a {plot} plot for {k} months, and what does it cost? {who[0]}", hour=8)
        b.add(f'plot{n}', day, True, who, f"Re: {('A plot', 'Garden')[n % 2]}", f"Hi {who[0].split()[0]}, yes. A {plot} plot is {25 if plot == 'sunny' else 15} euros a month, {k * (25 if plot == 'sunny' else 15)} euros for {k} months. Water is free. Sam", work='plot', hour=10)
    for n, day in enumerate(far._days(b, 9, 6, 1)):
        who = b.person(112 + n)
        b.add(f'late{n}', day, False, who, 'Later', f'Can I bring it back a day later? {who[0]}', hour=12)
        b.add(f'late{n}', day, True, who, 'Re: Later', f"Hi {who[0].split()[0]}, {('no problem', 'sorry, somebody is waiting for it', 'yes, for 20 euros', 'only until noon')[n * 7 % 4]}. Sam", work='late', hour=14)
    b.busy([may, (('Ken Abbot', 'ken@harbor.example'), 'Ken Abbot')])
    out.append(b.done(('crane', True), ('plot', True), ('late', False, 'differs')))

    # Dutch: the week in one message from a system's mail and a colleague, quiet weeks said as such, and a photo that goes on
    b = far.Far('last-nl', 'Dutch', 141)
    kas, lut = ('Kassa', 'rapport@kassa.example'), (('Lut Maes', 'lut@harbor.example'), 'Lut Maes')
    bad = {1: 'de koeling viel uit', 5: 'er was een klacht over de wachtrij', 8: 'de alarminstallatie ging af'}
    for week in range(11):
        d, sold = 2 + 7 * week, b.rng.randrange(900, 4000)
        b.add(f'kassa{week}', d, False, kas, f'Weekrapport {week + 31}', f'Omzet van de week: {sold} euro. Dit is een automatisch bericht.', hour=6)
        b.chat('Lut Maes', d, lut[0], f'Winkel: {bad[week]}' if week in bad else ('Winkel: alles rustig', 'In de winkel geen problemen gehad')[week % 2], hour=9)
        b.add(f'winkel{week}', d, True, ('Hilde Bos', 'hilde@keten.example'), 'De winkel', f"Dag Hilde, omzet {sold} euro. {'Let op: ' + bad[week] if week in bad else 'Verder alles rustig'}. Groeten, Sam", work='winkel', hour=11)
    for n, day in enumerate(far._days(b, 10, 6, 3)):
        name = f'etalage-{510 + n * 7}.jpg'
        b.chat('Lut Maes', day, lut[0], ('Sent image', 'deze?')[n % 2], hour=14, files=[name])
        b.add(f'foto{n}', day, True, ('Drukkerij Van Hove', 'print@vanhove.example'), 'Foto voor de etalage', 'Dag Filip, kunnen jullie deze afdrukken op A2? Groeten, Sam', work='foto', hour=16, files=[name])
    b.busy([lut, (('Bart Claes', 'bart@harbor.example'), 'Bart Claes')])
    out.append(b.done(('winkel', True), ('foto', True)))

    # French: nearly all of it is nowhere, and thanks for no reason anybody wrote
    b = far.Far('last-fr', 'French', 142)
    eve = (('Eve Lenoir', 'eve@harbor.example'), 'Eve Lenoir')
    for n, day in enumerate(far._days(b, 9, 6)):
        who = b.person(100 + n)
        b.chat('Eve Lenoir', day, eve[0], f"Tu peux écrire à {who[0]} pour son dossier ?", hour=9)
        b.add(f'dossier{n}', day, True, who, 'Votre dossier', f"Bonjour {who[0].split()[0]}, votre dossier {b.rng.randrange(2000, 9000)} est à l'étape {b.rng.randrange(2, 9)}, il manque {b.rng.randrange(2, 7)} pièces avant le {b.rng.randrange(10, 28)}. Sam", work='dossier', hour=11)
    for n, day in enumerate((3, 5, 6, 19, 22, 24, 40, 41, 52)):
        b.add(f'merci{n}', day, True, ('Luc Petit', 'luc@marina.example'), 'Merci', ('Salut Luc, merci pour hier. Sam', 'Salut Luc, merci pour le coup de main. Sam')[n % 2], work='merci', hour=17)
    b.busy([eve, (('Paul Roy', 'paul@harbor.example'), 'Paul Roy')])
    out.append(b.done(('dossier', False, 'nearly every fact is nowhere'), ('merci', False, 'nothing starts it')))
    return out


def fresh():
    """Written after the first version of the code. Their first run showed three more causes, so they are no longer untuned (last() is)."""
    out = []
    # Portuguese: a sum with a fixed part on top, a rate that went up, and a price made up each time
    b = far.Far('fresh-pt', 'Portuguese', 130)
    rui = (('Rui Melo', 'rui@harbor.example'), 'Rui Melo')
    for n, day in enumerate(far._days(b, 12, 5)):
        who, h = b.person(100 + n), b.rng.randrange(2, 12)
        b.chat('Rui Melo', day, rui[0], (f'Limpeza em casa de {who[0]} feita, {h} horas', f'Acabei a casa de {who[0]}. Foram {h} horas.')[n % 2], hour=10)
        b.add(f'limpeza{n}', day, True, who, 'Limpeza', f"Olá {who[0].split()[0]}, a limpeza está feita: {h} horas a 18 euros mais 12 euros de deslocação, {h * 18 + 12} euros no total. Obrigado, Sam", work='limpeza', hour=12)
    for n, day in enumerate(far._days(b, 9, 6, 3)):
        who = b.person(112 + n)  # nobody with the name of a customer of the other work
        b.add(f'obra{n}', day, False, who, 'Orçamento', f'Quanto custa pintar a sala? {who[0]}', hour=9)
        b.add(f'obra{n}', day, True, who, 'Re: Orçamento', f"Olá {who[0].split()[0]}, a sala fica por {b.rng.randrange(20, 90) * 10} euros. Obrigado, Sam", work='obra', hour=15)
    b.busy([rui, (('Ana Reis', 'ana@harbor.example'), 'Ana Reis')])
    out.append(b.done(('limpeza', True), ('obra', False, 'a price of the moment')))

    # Italian: a weekly message out of two chats, with complaints only when there were some; the sender signs with the surname first
    b = far.Far('fresh-it', 'Italian', 131)
    gia, teo = (('Gia Fonti', 'gia@harbor.example'), 'Gia Fonti'), (('Teo Riva', 'teo@harbor.example'), 'Teo Riva')
    odd = {2: 'una porta rovinata', 5: 'due reclami per il ritardo', 9: 'un vetro rotto'}
    for week in range(12):
        d, k, m = 3 + 7 * week, b.rng.randrange(11, 60), b.rng.randrange(2, 9)
        b.chat('Gia Fonti', d, gia[0], (f'Questa settimana {k} consegne', f'{k} consegne in tutto questa settimana')[week % 2] + (f', e {odd[week]}' if week in odd else ''), hour=9)
        b.chat('Teo Riva', d, teo[0], (f'Montaggi finiti: {m}', f'Abbiamo fatto {m} montaggi')[week % 2], hour=10)
        b.add(f'sett{week}', d, True, ('Ricci Carla', 'carla@sede.example'), 'La settimana', f"Ciao Carla, questa settimana {k} consegne e {m} montaggi." + (f" Da segnalare: {odd[week]}." if week in odd else '') + " A presto, Sam", work='sett', hour=12)
    b.busy([gia, teo])
    out.append(b.done(('sett', True)))

    # Polish: two things with two prices, and a scan with words around it; and replies that name another day each time
    b = far.Far('fresh-pl', 'Polish', 132)
    for n, day in enumerate(far._days(b, 13, 4)):
        who, k, big = b.person(100 + n), b.rng.randrange(2, 12), n % 2
        b.add(f'box{n}', day, False, who, ('Pudełka', 'Zapytanie')[n % 3 == 0], f"Dzień dobry, ile kosztuje {k} {'dużych' if big else 'małych'} pudełek? {who[0]}", hour=9)
        b.add(f'box{n}', day, True, who, 'Re: Pudełka', f"Dzień dobry {who[0].split()[0]}, {'duże' if big else 'małe'} pudełko kosztuje {7 if big else 4} euro, razem {k * (7 if big else 4)} euro. Wysyłamy w dwa dni. Sam", work='box', hour=11)
    ola = (('Ola Nowak', 'ola@harbor.example'), 'Ola Nowak')
    for n, day in enumerate(far._days(b, 10, 5, 3)):
        name = f'protokol-{410 + n * 3}.pdf'
        b.add(f'prot{n}', day, False, ola[0], 'Protokół', ('Proszę, oto protokół.', 'W załączniku.')[n % 2], hour=8, files=[name])
        b.add(f'urzad{n}', day, True, ('Urząd Budowy', 'urzad@office.example'), f'Protokół {410 + n * 3}', f'Dzień dobry, w załączniku protokół nr {410 + n * 3}. Z poważaniem, Sam', work='urzad', hour=11, files=[name])
    for n, day in enumerate(far._days(b, 9, 6, 2)):
        who = b.person(160 + n)
        b.add(f'dzien{n}', day, False, who, 'Termin', f'Kiedy może Pan przyjechać? {who[0]}', hour=10)
        b.add(f'dzien{n}', day, True, who, 'Re: Termin', f"Dzień dobry {who[0].split()[0]}, {('w przyszły wtorek rano', 'dopiero za trzy tygodnie', 'jutro po południu', 'w sobotę o ósmej')[n * 7 % 4]}. Sam", work='dzien', hour=14)
    b.busy([ola, (('Jan Kos', 'jan@harbor.example'), 'Jan Kos')])
    out.append(b.done(('box', True), ('urzad', True), ('dzien', False, 'another day each time')))
    return out
