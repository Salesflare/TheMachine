"""Work whose start is always somewhere else: a colleague's chat message, a mail from a system, a file, a meeting, and then a mail of the owner's to another person. Made-up
Machines in several languages with a busy inbox next to it, written by the builder from the causes of a held-out round only, without seeing any of its cases.

Right ones, by where they start: chat to mail, mail to other mail, a file, a meeting, one chat message that makes two mails, and a customer's question answered with what a
colleague says in chat. Each has messages from the same place that start nothing, and some that look like a start and were left alone.
Wrong ones: the source is there but what they decide differs for no reason; nothing came in at all; and work that starts in a Personal chat, which a Work routine
can't be started by."""
import cases

WORDS = {  # noise: (subject, text) of mails, and lines in chats, per language
    'English': ((('Parking on Friday', 'The lot is closed on Friday from 8 to 12.'), ('Lunch menu', 'Soup of the day and a salad for 9.50.'), ('Your parcel 88{n}', 'Your parcel arrives between 14:00 and 16:00.'), ('Minutes of the meeting', 'Attached what we agreed on, 7 points in all.'),
                 ('New price list', 'Our new prices start on 1 February.'), ('Meeting room', 'Room {n} is free from 10 to 11.'), ('Invoice {n}', 'Attached invoice {n} for 318.20 euros. Thank you.'), ('Your subscription', 'Your subscription renews on the 14th for 29 euros.')),
                ('Coffee?', 'The printer is out again.', 'I am in at 10 today.', 'Did you see the game?', 'Can you open the gate for me?', 'Back in {n} minutes.', 'Thanks!', 'The heating is fixed.')),
    'Dutch': ((('Parkeren vrijdag', 'De parking is vrijdag dicht van 8 tot 12.'), ('Lunch', 'Dagsoep en slaatje voor 9,50.'), ('Je pakje 88{n}', 'Je pakje komt tussen 14:00 en 16:00.'), ('Nieuwe prijslijst', 'Onze nieuwe prijzen gaan in op 1 februari.'), ('Factuur {n}', 'In bijlage factuur {n} van 318,20 euro.'),
               ('Zaal', 'Zaal {n} is vrij van 10 tot 11.')), ('Koffie?', 'De printer doet het weer niet.', 'Ik ben er om 10 uur.', 'Match gezien gisteren?', 'Kan je de poort opendoen?', 'Terug binnen {n} minuten.', 'Merci!', 'De verwarming is gemaakt.')),
    'German': ((('Parken am Freitag', 'Der Parkplatz ist am Freitag von 8 bis 12 gesperrt.'), ('Kantine', 'Tagessuppe und Salat für 9,50.'), ('Ihr Paket 88{n}', 'Ihr Paket kommt zwischen 14 und 16 Uhr.'), ('Neue Preisliste', 'Unsere neuen Preise gelten ab 1. Februar.'), ('Rechnung {n}', 'Anbei Rechnung {n} über 318,20 Euro.'),
                ('Raum', 'Raum {n} ist von 10 bis 11 frei.')), ('Kaffee?', 'Der Drucker streikt wieder.', 'Ich bin um 10 da.', 'Hast du das Spiel gesehen?', 'Machst du mir das Tor auf?', 'In {n} Minuten zurück.', 'Danke!', 'Die Heizung geht wieder.')),
    'French': ((('Parking vendredi', 'Le parking est fermé vendredi de 8 h à 12 h.'), ('Menu', 'Soupe du jour et salade pour 9,50.'), ('Votre colis 88{n}', 'Votre colis arrive entre 14 h et 16 h.'), ('Nouveaux tarifs', 'Nos nouveaux tarifs commencent le 1er février.'), ('Facture {n}', 'Ci-joint la facture {n} de 318,20 euros.'),
                ('Salle', 'La salle {n} est libre de 10 h à 11 h.')), ('Un café ?', "L'imprimante est encore en panne.", "J'arrive à 10 h.", 'Tu as vu le match ?', "Tu m'ouvres le portail ?", 'De retour dans {n} minutes.', 'Merci !', 'Le chauffage est réparé.')),
    'Spanish': ((('Aparcamiento', 'El viernes el aparcamiento cierra de 8 a 12.'), ('Menú', 'Sopa del día y ensalada por 9,50.'), ('Su paquete 88{n}', 'Su paquete llega entre las 14 y las 16.'), ('Nueva lista de precios', 'Los nuevos precios empiezan el 1 de febrero.'), ('Factura {n}', 'Adjunto la factura {n} de 318,20 euros.'),
                 ('Sala', 'La sala {n} está libre de 10 a 11.')), ('¿Un café?', 'La impresora otra vez no va.', 'Llego a las 10.', '¿Viste el partido?', '¿Me abres la puerta?', 'Vuelvo en {n} minutos.', '¡Gracias!', 'La calefacción ya va.')),
    'Italian': ((('Parcheggio venerdì', 'Venerdì il parcheggio è chiuso dalle 8 alle 12.'), ('Menù', 'Zuppa del giorno e insalata a 9,50.'), ('Il tuo pacco 88{n}', 'Il pacco arriva tra le 14 e le 16.'), ('Nuovo listino', 'I nuovi prezzi partono dal 1 febbraio.'), ('Fattura {n}', 'In allegato la fattura {n} di 318,20 euro.')),
                ('Un caffè?', 'La stampante è di nuovo ferma.', 'Arrivo alle 10.', 'Hai visto la partita?', 'Mi apri il cancello?', 'Torno tra {n} minuti.', 'Grazie!', 'Il riscaldamento funziona.')),
    'Portuguese': ((('Estacionamento', 'Na sexta o parque fecha das 8 às 12.'), ('Ementa', 'Sopa do dia e salada por 9,50.'), ('A sua encomenda 88{n}', 'A encomenda chega entre as 14 e as 16.'), ('Nova tabela de preços', 'Os novos preços começam a 1 de fevereiro.'), ('Fatura {n}', 'Em anexo a fatura {n} de 318,20 euros.')),
                   ('Um café?', 'A impressora avariou outra vez.', 'Chego às 10.', 'Viste o jogo?', 'Abres-me o portão?', 'Volto em {n} minutos.', 'Obrigado!', 'O aquecimento já funciona.')),
    'Polish': ((('Parking w piątek', 'W piątek parking jest zamknięty od 8 do 12.'), ('Menu', 'Zupa dnia i sałatka za 9,50.'), ('Twoja paczka 88{n}', 'Paczka przyjdzie między 14 a 16.'), ('Nowy cennik', 'Nowe ceny od 1 lutego.'), ('Faktura {n}', 'W załączniku faktura {n} na 318,20 euro.')),
               ('Kawa?', 'Drukarka znowu nie działa.', 'Będę o 10.', 'Widziałeś mecz?', 'Otworzysz mi bramę?', 'Wracam za {n} minut.', 'Dzięki!', 'Ogrzewanie już działa.'))}
CASES_NOISE = {'Italian': (('La cena', 'Perfetto, a sabato. Sam'), ('La bici', 'È in garage. Sam'), ('Grazie', 'Grazie per il consiglio. Sam'), ('Le chiavi', 'Le ha la vicina. Sam')),
               'Portuguese': (('O jantar', 'Perfeito, até sábado. Sam'), ('A bicicleta', 'Está na garagem. Sam'), ('Obrigado', 'Obrigado pelo conselho. Sam'), ('As chaves', 'Estão com a vizinha. Sam')),
               'Polish': (('Kolacja', 'Świetnie, do soboty. Sam'), ('Rower', 'Stoi w garażu. Sam'), ('Dzięki', 'Dziękuję za radę. Sam'), ('Klucze', 'Ma je sąsiadka. Sam'))}


class Far(cases.Build):
    def chat(self, room, day, who, text, out=False, hour=None, minute=None, account='sl', left=None, files=()):
        """A message in a chat. room: its name; Slack's on the account 'sl', WhatsApp's on 'wa'."""
        self.add(room, day, out, who, room, text, hour=hour, minute=minute, account=account, left=left, files=files)
        self.messages[-1]['kind'] = 'slack.message' if account == 'sl' else 'whatsapp.message'

    def meeting(self, day, title, who, hour=10, made=None, text=''):
        """A meeting on the calendar, put there `made` days before today."""
        self.add(f'cal{self.n}', day, False, who, title, text, hour=hour, minute=0)
        self.messages[-1].update(kind='calendar.event', made=made if made is not None else day + 9)

    def busy(self, mates, mails=150, chats=170):
        """Two months of other traffic: mails from many, and the same colleagues about other things."""
        mail, lines = WORDS[self.language]
        for n in range(mails):
            subject, text = mail[n % len(mail)]
            k = self.rng.randrange(10, 99)
            self.add(f'busy{n}', self.rng.randrange(1, 62), False, self.person(600 + n % 60), subject.format(n=k), text.format(n=k))
        for n in range(chats):
            who, room = mates[n % len(mates)]
            self.chat(room, self.rng.randrange(1, 62), who, self.rng.choice(lines).format(n=self.rng.randrange(5, 50)), out=n % 5 == 4)

    def noise(self):
        cases.NOISE.update(CASES_NOISE)
        super().noise()


def _slot(b, who, **more):
    return {'f': who[0].split()[0], 'w': who[0], 'm': who[1], 'n': b.rng.randrange(1000, 9999), 'a': b.rng.randrange(4, 60), 'e': b.rng.randrange(110, 990), 'd': b.rng.randrange(2, 28), **more}


def _days(b, times, gap, first=2):
    """Uneven days, newest first."""
    day, out = first, []
    for _ in range(times):
        out.append(day)
        day += b.rng.choice((gap - 2, gap - 1, gap, gap + 1, gap + 2)) or 1
    return out


def machines():
    out = []
    # English: a colleague says in Slack what was agreed, the owner mails the customer. And a system's mail that makes a mail to somebody else
    b = Far('far-en', 'English', 90)
    bo = (('Bo Lind', 'bo@harbor.example'), 'Bo Lind')
    for n, day in enumerate(_days(b, 11, 5)):
        who, lone = b.person(100 + n), n in (3, 7)
        s = _slot(b, who, t=b.rng.choice(('oak chairs', 'bar stools', 'folding tables', 'garden benches')))
        b.add(f'intro{n}', day + 4, False, who, 'Your furniture', f"Hello, we saw your work at the fair and would like to talk. {who[0]}", hour=11)
        if lone:
            b.chat('Bo Lind', day, bo[0], f"Called {s['w']}, they still doubt about the {s['t']}. They call back.", hour=9, minute=10, left='agreed')
            continue
        b.chat('Bo Lind', day, bo[0], (f"{s['w']} says yes: {s['a']} {s['t']} for {s['e']} euros, delivery on the {s['d']}th", f"Deal with {s['w']}! {s['a']} {s['t']}, {s['e']} euros all in. We bring them on the {s['d']}th.")[n % 2], hour=9, minute=10)
        b.add(f'agreed{n}', day, True, who, 'Your order', (f"Hi {s['f']}, good to have you on board. I note {s['a']} {s['t']} for {s['e']} euros, delivered on the {s['d']}th. Is that right? Sam",
                                                          f"Hi {s['f']}, as agreed with Bo: {s['a']} {s['t']} for {s['e']} euros, delivery on the {s['d']}th. Is that right? Sam")[n % 2], work='agreed', hour=11)
    shop = ('Shop returns', 'returns@shop-system.example')
    for n, day in enumerate(_days(b, 9, 6, 3)):
        who = b.person(140 + n)
        s = _slot(b, who)
        b.add(f'ret{n}', day, False, shop, f"Return {s['n']} received", f"Return {s['n']} was scanned. Customer: {s['w']}, {s['m']}. Amount paid: {s['e']}.50 euros. Condition: as new.", hour=8)
        b.add(f'refund{n}', day, True, who, 'Your return', f"Hi {s['f']}, your return {s['n']} is in. You get {s['e']}.50 euros back within five days. Sam", work='refund', hour=13)
    for n, day in enumerate(_days(b, 9, 6, 4)):  # what Bo asks is there, what the owner says differs for no reason
        who = b.person(170 + n)
        b.chat('Bo Lind', day, bo[0], f"{who[0]} asks for more time to pay. What do we do?", hour=14)
        b.add(f'pay{n}', day, True, who, 'Paying later', (f"Hi {who[0].split()[0]}, fine, take another month. Sam", f"Hi {who[0].split()[0]}, sorry, we can't wait longer. Sam", f"Hi {who[0].split()[0]}, half now and half later is fine. Sam")[n * 5 % 3], work='later', hour=16)
    for n, day in enumerate((2, 3, 9, 15, 16, 28, 31, 44, 45, 52)):  # nothing came in at all
        b.add(f'idea{n}', day, True, ('Nora Falk', 'nora@press.example'), 'An idea', ('Hi Nora, one for your column: the old boat shed. Sam', 'Hi Nora, have you thought of the market on Sunday? Sam', 'Hi Nora, maybe something on ropes. Sam')[n % 3], work='ideas', hour=17)
    b.busy([bo, (('Ada Moss', 'ada@harbor.example'), 'Ada Moss')])
    out.append(b.done(('agreed', True), ('refund', True), ('later', False, 'differs'), ('ideas', False, 'nothing starts it')))

    # Dutch: one chat message about two customers makes two mails. And a mail with a file whose content makes the mail
    b = Far('far-nl', 'Dutch', 91)
    mia = (('Mia Smet', 'mia@harbor.example'), 'Mia Smet')
    for n, day in enumerate(_days(b, 7, 8)):
        one, two = b.person(100 + 2 * n), b.person(101 + 2 * n)
        h = (b.rng.randrange(8, 12), b.rng.randrange(13, 17))
        b.chat('Mia Smet', day, mia[0], f"Route van morgen: {one[0]} ({one[1]}) om {h[0]} uur en {two[0]} ({two[1]}) om {h[1]} uur. Laat jij het weten?", hour=10, minute=5)
        for k, who in enumerate((one, two)):
            b.add(f'route{n}-{k}', day, True, who, 'We komen morgen langs', f"Dag {who[0].split()[0]}, we komen morgen om {h[k]} uur langs. Zorg je dat de oprit vrij is? Groeten, Sam", work='route', hour=12, minute=10 + 20 * k)
        b.chat('Mia Smet', day + 3, mia[0], 'Morgen geen route, de camion staat in de garage.', hour=10, left='route')
    bank = ('Bank Nord', 'berichten@bank-nord.example')
    for n, day in enumerate(_days(b, 10, 5, 3)):
        who, s = b.person(140 + n), None
        s = _slot(b, who)
        b.add(f'bank{n}', day, False, bank, 'Uw dagafschrift', 'In bijlage vindt u uw dagafschrift.', hour=7, files=[f"afschrift-{s['n']}.csv"])
        b.messages[-1]['file_text'] = f"datum;naam;mededeling;bedrag\n;{s['w']};factuur {s['n']};{s['e']},00"
        b.add(f'paid{n}', day, True, who, f"Betaling factuur {s['n']}", f"Dag {s['f']}, je betaling van {s['e']} euro voor factuur {s['n']} is binnen. Bedankt! Groeten, Sam", work='betaald', hour=10)
    _differ = ('Dag {f}, doe maar. Sam', 'Dag {f}, liever niet. Sam', 'Dag {f}, vraag het volgende maand nog eens. Sam')
    for n, day in enumerate(_days(b, 8, 6, 4)):
        who = b.person(170 + n)
        b.chat('Mia Smet', day, mia[0], f"{who[0]} wil een foto van ons atelier gebruiken. Mag dat?", hour=15)
        b.add(f'foto{n}', day, True, who, 'De foto', _differ[n * 5 % 3].format(f=who[0].split()[0]), work='foto', hour=16)
    b.busy([mia, (('Tom Wils', 'tom@harbor.example'), 'Tom Wils')])
    out.append(b.done(('route', True), ('betaald', True), ('foto', False, 'differs')))

    # German: the day before a visit on the calendar. And a colleague's numbers in chat each week that go to the head office, with weeks without numbers
    b = Far('far-de', 'German', 92)
    for n, day in enumerate(_days(b, 11, 5, 1)):
        who = b.person(100 + n)
        street = ('Lindenweg', 'Hafenstraße', 'Am Markt', 'Bergallee')[n % 4] + f' {b.rng.randrange(2, 90)}'
        hour = b.rng.randrange(9, 16)
        b.meeting(day, f'Besichtigung {who[0]}', who, hour=hour, text=street)
        b.add(f'morgen{n}', day + 1, True, who, 'Besichtigung morgen', f"Guten Tag {who[0].split()[0]}, ich komme morgen um {hour} Uhr zur Besichtigung, {street}. Bitte legen Sie den Grundriss bereit. Viele Grüße, Sam", work='besichtigung', hour=12)
        if n % 2:
            b.meeting(day + 2, ('Zahnarzt', 'Team', 'Training')[n % 3], who, hour=17)
    kai = (('Kai Jung', 'kai@harbor.example'), 'Kai Jung')
    for week in range(10):
        if week in (2, 6):
            continue
        x, y = b.rng.randrange(20, 90), b.rng.randrange(2, 19)
        b.chat('Kai Jung', 3 + 7 * week, kai[0], f'Woche ist durch: {x} Aufträge raus, {y} noch offen.', hour=8, minute=30)
        b.add(f'stand{week}', 3 + 7 * week, True, ('Uta Brandt', 'uta@zentrale.example'), 'Stand der Woche', f"Hallo Uta, {x} Aufträge erledigt, {y} offen. Viele Grüße, Sam", work='stand', hour=11)
    for n, day in enumerate((2, 5, 6, 17, 20, 21, 33, 38, 50, 51)):
        b.add(f'gruss{n}', day, True, ('Greta Holz', 'greta@verein.example'), 'Für den Verein', ('Hallo Greta, ich habe noch Bretter übrig. Viele Grüße, Sam', 'Hallo Greta, am Sonntag bin ich dabei. Viele Grüße, Sam')[n % 2], work='verein', hour=18)
    b.busy([kai, (('Lia Roth', 'lia@harbor.example'), 'Lia Roth')])
    out.append(b.done(('besichtigung', True), ('stand', True), ('verein', False, 'nothing starts it')))

    # Spanish: a customer asks by mail, the warehouse says it in chat, the owner answers the customer. And a start in a Personal chat
    b = Far('far-es', 'Spanish', 93)
    leo = (('Leo Prat', 'leo@harbor.example'), 'Almacén')
    for n, day in enumerate(_days(b, 11, 5)):
        who, s = b.person(100 + n), None
        s = _slot(b, who, t=('la mesa de roble', 'el banco', 'las sillas', 'la estantería')[n % 4])
        b.add(f'plazo{n}', day, False, who, ('Mi pedido', '¿Cuándo llega?', 'Pregunta')[n % 3], f"Hola Sam, soy {s['w']}. ¿Cuándo llega {s['t']}?", hour=9)
        if n in (4, 8):
            b.add(f'plazo{n}', day, False, who, 'Mi pedido', 'Ya he visto la fecha en la web, gracias.', hour=10, left='plazo')
            continue
        b.chat('Almacén', day, leo[0], f"{s['t'][0].upper() + s['t'][1:]} de {s['w']} sale el día {s['d']}, con transporte Ruta Sur.", hour=12)
        b.add(f'plazo{n}', day, True, who, 'Re: Mi pedido', f"Hola {s['f']}, {s['t']} sale el día {s['d']} con Ruta Sur. Te avisan una hora antes. Sam", work='plazo', hour=14)
    home = (('Inés Mora', 'ines@home.example'), 'Inés Mora')
    for n, day in enumerate(_days(b, 9, 6, 3)):
        who = b.person(140 + n)
        s = _slot(b, who)
        b.chat('Inés Mora', day, home[0], f"Ha llamado {s['w']}, quiere {s['a']} cestas para el día {s['d']}", hour=10, account='wa')
        b.add(f'cestas{n}', day, True, who, 'Sus cestas', f"Hola {s['f']}, apunto {s['a']} cestas para el día {s['d']}. Sam", work='cestas', hour=12)
    b.busy([leo, (('Eva Rius', 'eva@harbor.example'), 'Eva Rius')])
    out.append(b.done(('plazo', True), ('cestas', False, 'starts in a Personal chat')))
    return out


def fresh():
    """Harder ones, written after the questions had their wording: facts in two places, another sender each time, loose wording, a shared channel, a day in between."""
    out = []
    # English: two messages together make one mail; suppliers who each write in their own way; a channel with many voices
    b = Far('far-en-2', 'English', 94)
    rosa, team = ('Rosa Vidal', 'rosa@harbor.example'), 'workshop'
    for n, day in enumerate(_days(b, 12, 5)):
        who = b.person(100 + n)
        s = _slot(b, who, t=('boat cover', 'sail bag', 'awning', 'cushion set')[n % 4])
        b.chat(team, day, rosa, (f"The {s['t']} for {s['w']} is off the table, finished", f"{s['f']}'s {s['t']} done! Looks great", f"Ready for pick-up: {s['t']}, {s['w']}")[n % 3], hour=9, minute=20)
        b.add(f'bill{n}', day, False, ('Books', 'noreply@books-app.example'), f"Draft invoice {s['n']}", f"A draft invoice was made. Number {s['n']}, for {s['w']}, total {s['e']}.00 euros incl. VAT.", hour=9, minute=40)
        b.add(f'ready{n}', day, True, who, f"Your {s['t']} is ready", (f"Hi {s['f']},\n\nGood news, the {s['t']} is ready. You can pick it up on workdays between 9 and 5. The total is {s['e']} euros.\n\nSee you soon,\nSam",
                                                                f"Hi {s['f']},\n\nYour {s['t']} is finished! Come by any workday between 9 and 5. It comes to {s['e']} euros.\n\nSee you soon,\nSam")[n * 3 % 2], work='ready', hour=11)
        b.chat(team, day + 1, ('Ugo Ferri', 'ugo@harbor.example'), ('We run out of blue thread', 'The big machine skips again', 'Who took my scissors?')[n % 3], hour=14)
    for n, day in enumerate(_days(b, 11, 5, 4)):  # each late delivery comes from another supplier, in other words; the owner tells the workshop's planner
        who = b.person(200 + n, 'supplier{}.example')
        t, d = ('brass rings', 'canvas', 'zips', 'foam', 'rope')[n % 5], b.rng.randrange(3, 28)
        b.add(f'late{n}', day, False, who, ('Your order', 'Delay', 'Update', 'Apologies')[n % 4], (f"Dear customer, due to stock problems your {t} will only leave us on the {d}th. {who[0]}", f"Hi, sorry! The {t} got stuck, we now expect them with you around the {d}th. {who[0]}",
                                                                                          f"Unfortunately we cannot make the date for the {t}. New date: {d}th. Kind regards, {who[0]}")[n % 3], hour=15)
        b.add(f'shift{n}', day - 1, True, ('Pim Vos', 'pim@harbor.example'), f'{t.capitalize()} late', f"Pim, the {t} from {who[0]} come on the {d}th, not earlier. Can you move what needs them? Sam", work='shift', hour=8)
    for n, day in enumerate(_days(b, 12, 5, 3)):  # the same kind of message, and the discount differs for no reason
        who = b.person(160 + n)
        b.chat('Rosa Vidal', day, rosa, f"{who[0]} asks if something can come off the price", hour=13)
        b.add(f'off{n}', day, True, who, 'The price', f"Hi {who[0].split()[0]}, {('I can take off 5 percent', 'I can take off 15 percent', 'the price stays as it is', 'I can take off 40 euros')[n * 7 % 4]}. Sam", work='discount', hour=15)
    b.busy([(rosa, 'Rosa Vidal'), (rosa, team), (('Pim Vos', 'pim@harbor.example'), 'Pim Vos')], 200, 220)
    out.append(b.done(('ready', True), ('shift', True), ('discount', False, 'differs')))

    # Italian: a form on the site mails in, the owner writes that person; a colleague asks in chat and the owner answers by mail to the accountant; numbers that are nowhere
    b = Far('far-it', 'Italian', 95)
    site = ('Modulo sito', 'modulo@sito-web.example')
    for n, day in enumerate(_days(b, 12, 5)):
        who = b.person(100 + n)
        s = _slot(b, who, t=('corso di vela', 'giro in barca', 'noleggio canoa')[n % 3])
        if n in (3, 8):
            b.add(f'form{n}', day, False, site, 'Nuovo messaggio dal sito', f"Nome: SEO Expert\nEmail: {s['m']}\nMessaggio: Portiamo il vostro sito in prima pagina, solo 99 euro al mese.", hour=8, left='modulo')
            continue
        b.add(f'form{n}', day, False, site, 'Nuovo messaggio dal sito', f"Nome: {s['w']}\nEmail: {s['m']}\nPersone: {s['a']}\nMessaggio: {('Vorrei prenotare', 'Siamo interessati a', 'Informazioni per')[n % 3]} {s['t']} il giorno {s['d']}.", hour=8)
        b.add(f'risp{n}', day, True, who, 'La tua richiesta', f"Ciao {s['f']}, grazie per la richiesta. Per il {s['t']} del giorno {s['d']} in {s['a']} persone mi serve solo un numero di telefono, poi confermo. A presto, Sam", work='modulo', hour=12)
    gino = (('Gino Serra', 'gino@harbor.example'), 'Gino Serra')
    for n, day in enumerate(_days(b, 12, 5, 3)):
        who = b.person(140 + n)
        s = _slot(b, who)
        b.chat('Gino Serra', day, gino[0], f"Mi serve il saldo di {s['w']} per la pratica, lo chiedi tu?", hour=16)
        b.add(f'saldo{n}', day, True, who, 'Saldo', f"Ciao {s['f']}, il tuo saldo è di {s['e']} euro, di cui {s['a']} scaduti. Puoi pagare entro il {s['d']}? Sam", work='saldo', hour=17)
    b.busy([gino, (('Lia Rossi', 'lia@harbor.example'), 'Lia Rossi')], 200, 200)
    out.append(b.done(('modulo', True), ('saldo', False, 'every fact is nowhere')))

    # Dutch: some of the messages from the same person make a mail and others don't, for nothing that shows; and an update to one group out of what two colleagues said
    b = Far('far-nl-2', 'Dutch', 96)
    wout, els = (('Wout Claes', 'wout@harbor.example'), 'Wout Claes'), (('Els Pauwels', 'els@harbor.example'), 'Els Pauwels')
    for n, day in enumerate(_days(b, 20, 3)):
        who = b.person(100 + n)
        acted = b.rng.random() < 0.55
        b.chat('Wout Claes', day, wout[0], f"{who[0]} is vandaag langs geweest in de toonzaal", hour=11, left=None if acted else 'bezoek')
        if acted:
            b.add(f'bez{n}', day, True, who, 'Je bezoek', f"Dag {who[0].split()[0]}, fijn dat je langs was. Laat maar weten als je vragen hebt. Groeten, Sam", work='bezoek', hour=15)
    for week in range(12):
        x, y = b.rng.randrange(3, 30), b.rng.randrange(2, 19)
        d = 2 + 7 * week
        b.chat('Wout Claes', d, wout[0], (f'{x} nieuwe klanten deze week', f'Deze week {x} nieuwe klanten binnen!')[week % 2], hour=9)
        b.chat('Els Pauwels', d, els[0], (f'Van de leveringen zijn er {y} te laat', f'{y} leveringen te laat deze week, helaas')[week % 2], hour=9, minute=50)
        b.add(f'brief{week}', d, True, ('Raad van bestuur', 'raad@harbor-groep.example'), 'Weekcijfers', f"Dag allemaal,\n\nDeze week {x} nieuwe klanten en {y} leveringen te laat.\n\nGroeten, Sam", work='cijfers', hour=13)
    b.busy([wout, els], 200, 200)
    out.append(b.done(('bezoek', False, 'acts on some of them for no reason'), ('cijfers', True)))
    return out
