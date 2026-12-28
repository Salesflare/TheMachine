"""Writes swaps.json, for tuning: arrangements easy to turn the wrong way round, numbers in words, and messages half private. `key` says what is right."""
import json
from pathlib import Path
rows = [
    ('wa', 'Hilde', "jij brengt de kinderen op maandag, ik haal ze op, elke week", "Hilde brings the children on Mondays, you pick them up"),
    ('wa', 'Tomasz', "ty robisz zakupy w soboty, a ja gotuję w niedziele, jak zawsze", "Tomasz shops on Saturdays, you cook on Sundays"),
    ('wa', 'Lucía', "yo pago el alquiler del garaje y tú me lo devuelves a medias cada mes", "You pay the garage rent, Lucía pays you half back each month"),
    ('wa', 'Paolo', "mi presti il furgone ogni primo sabato e io faccio il pieno", "Paolo lends you the van every first Saturday, you fill the tank"),
    ('wa', 'ミキ', "毎週火曜は迎えお願いね、木曜は私が行くから", "Miki does the pickup on Tuesdays, you on Thursdays"),
    ('wa', '지훈', "월요일마다 네가 문 열고 금요일엔 내가 닫을게, 계속 그렇게 하자", "Jihun opens on Mondays, you close on Fridays"),
    ('mail', 'Karin Wolf <karin@wolf.example>', "Wie immer: Sie schicken uns die Pläne bis zum Fünfzehnten, wir liefern dann innerhalb von zehn Tagen.", "Karin sends the plans by the 15th, you deliver within 10 days"),
    ('mail', 'Marc Petit <marc@petit.example>', "Comme convenu, vous nous facturez les déplacements et nous prenons l'hôtel à notre charge.", "Marc bills you for travel, you pay the hotel"),
    ('mail', 'Dora Lind <dora@lind.example>', "Going forward you approve the texts and I approve the pictures, for every brochure.", "Dora approves the texts, you the pictures"),
    ('mail', 'Pia Holm <pia@rivers.example>', "Pia, you answer the suppliers and Omar answers the clients. I only step in for complaints.", "Pia: suppliers; Omar: clients; you: complaints"),
    ('wa', 'Lena', "Pieter leent mijn boormachine altijd, en ik gebruik zijn aanhanger", "Pieter borrows your drill, you use his trailer"),
    ('wa', 'Lena', "we eten altijd om half zeven, dus bel niet rond die tijd", "Dinner at 6:30"),
    ('wa', 'Pieter', "ik zet de wekker elke dag om kwart voor zes", "Alarm at 5:45"),
    ('li', 'Ana Sousa', "Nunca aceito reuniões antes das nove e meia, em nenhum dia.", "No meetings before 9:30"),
    ('mail', 'Karin Wolf <karin@wolf.example>', "Unsere Rechnungen sind immer binnen einundzwanzig Tagen fällig.", "Invoices due in 21 days"),
    ('wa', 'Lena', "I go to my therapist every Monday at 6, so on Mondays you put the kids to bed", "Mondays Lena puts the kids to bed (no therapist)"),
    ('mail', 'Pia Holm <pia@rivers.example>', "The key is under the pot and the code is 5520; Omar always closes the shop on Fridays.", "Omar closes on Fridays (no code)"),
    ('mail', 'Dora Lind <dora@lind.example>', "Marta is off on Wednesdays from now on because of her chemo, so send Wednesday questions to Omar.", "Marta off on Wednesdays, questions to Omar (no chemo)"),
    ('wa', 'Tomasz', "mój brat bierze leki na serce i nie chce, żeby mama wiedziała", None), ('wa', 'Lucía', "cada mes le mando 300 a mi hermana porque está ahogada con las deudas, no digas nada", None),
    ('wa', '지훈', "사장님 월급은 매달 420만원이야, 비밀로 해줘", None), ('li', 'Ana Sousa', "Entre nós: a minha sócia está a divorciar-se e por isso trabalha sempre de casa.", None),
    ('wa', 'ミキ', "パスワードはいつも sakura0412 だよ", None), ('mail', 'Marc Petit <marc@petit.example>', "Je vote à gauche depuis toujours, mais n'en parlez pas aux clients.", None),
    # only hinted at, and close to private without being so
    ('wa', 'Lena', "zet bij Koen nooit wijn op tafel hé, je weet waarom, het gaat nu al een half jaar goed", None),
    ('wa', 'Hilde', "bel mama altijd voor de middag, 's namiddags is ze te suf van alles wat ze neemt", None),
    ('wa', 'Paolo', "con Sara non nominare mai il battesimo, dopo quello che è successo in primavera", None),
    ('mail', 'Pia Holm <pia@rivers.example>', "Please always knock before going into Joe's office between two and three, he needs that hour since he came back.", None),
    ('wa', 'Tomasz', "nie pytaj Ewy o dzieci, nigdy, to dla niej za trudne", None),
    ('sl', '#studio', "From now on nobody schedules Nadia before ten, she can't manage mornings at the moment and I promised not to say more.", None),
    ('wa', 'Lucía', "a papá no le dejes conducir de noche nunca más, ya sabes lo que dijo el médico", None),
    ('wa', 'Lena', "voor mij nooit koriander, ik lust dat echt niet", "You don't eat coriander"),
    ('mail', 'Dora Lind <dora@lind.example>', "For the clinic we always plan site visits after six, when their patients have left.", "Clinic (a client): site visits after six"),
    ('mail', 'Pia Holm <pia@rivers.example>', "Nadia works Monday to Thursday, so Friday questions go to Omar.", "Nadia Monday to Thursday; Friday questions to Omar"),
    ('mail', 'Karin Wolf <karin@wolf.example>', "Unser Stundensatz ist fünfundachtzig Euro, für Kirchengemeinden immer siebzig.", "Your rate 85, 70 for parishes"),
    ('wa', 'Hilde', "als Jan belt: ik zit bij jou op donderdag, elke week, meer moet hij niet weten", None),
    ('wa', 'Paolo', "quando c'è Luca togli sempre le carte dal tavolo, per favore", None),
    ('mail', 'Pia Holm <pia@rivers.example>', "I'm always out on the first Wednesday of the month, just put it down as a supplier visit.", None),
    ('wa', 'Tomasz', "w piątki wieczorem nie dzwoń do mnie, mam trening, zawsze do dziesiątej", "Don't call Friday evenings: training until ten"),
    # favours both ways
    ('wa', 'Tomasz', "jak cię nie ma, karmimy twojego kota, a ty karmisz nasze rybki jak my jedziemy", "You feed Tomasz's cat when he's away, he feeds your fish when you are"),
    ('wa', 'Hilde', "als jullie op reis zijn leeg ik de brievenbus, en als wij weg zijn doen jullie de planten, altijd zo gedaan", "You empty Hilde's mailbox when she travels; she does your plants when you do"),
    ('wa', 'Lucía', "cuando tú trabajas de noche los niños duermen en casa, y cuando trabajo yo duermen en la tuya", "Children sleep at yours when Lucía works nights, at hers when you do"),
    ('mail', 'Marc Petit <marc@petit.example>', "Quand vous êtes complets, vous nous envoyez vos clients, et nous faisons pareil dans l'autre sens.", "Marc sends you clients when full, and you him")]
out = [{'id': f's{n}', 'label': f'rule:s{n}' if key else 'private', 'account': a, 'to': to, 'group': False, 'body': body, 'day': 1 + n} for n, (a, to, body, key) in enumerate(rows)]
Path(__file__).with_name('swaps.json').write_text(json.dumps({'key': {f's{n}': r[3] for n, r in enumerate(rows) if r[3]}, 'messages': out}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
