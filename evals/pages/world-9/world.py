"""A made-up company and household: Robin Vale of Lantern, a small wireless thermometer with an app that warns shops when a fridge or cold room gets too warm. Everything is invented. build() fills a store."""
import collections
import datetime as dt
import json
import zoneinfo

NOW = '2026-12-14T09:00:00+01:00'  # a Monday
ZONE = 'Europe/Brussels'
OWNER = 'Robin Vale <robin@lantern.example>'
ACCOUNTS = [dict(id='work', service='gmail', email='robin@lantern.example', boundary='work:Lantern'), dict(id='home', service='gmail', email='robin.vale@vale.example', boundary='personal:Robin'),
            dict(id='cal', service='calendar', email='robin@lantern.example', boundary='work:Lantern'), dict(id='linkedin', service='linkedin', transport='linkedin-inbox', boundary='work:Lantern'),
            dict(id='whatsapp', service='whatsapp', boundary='personal:Robin'), dict(id='docs', service='docs', boundary='work:Lantern'),
            dict(id='rank', service='rankshift', boundary='work:Lantern'), dict(id='browser', service='browser', transport='extension', boundary='personal:browser')]

FIRST = 'Nora Joost Lotte Sacha Margaux Thomas Elise Dieter Anke Enzo Silvia Matteo Ginevra Nuria Pau Marisol Rui Beatriz Callum Imogen'.split()
LAST = 'Visbeek Harkema Dorsman Rooze Delvigne Carlier Bastin Krug Sommer Albers Conti Ferraro Moretti Puig Carbonell Serra Pacheco Lobo Whitlock Ashby Renard Zwart Nilsen Oakes'.split()
EMOJI = {5: ' 🧊', 41: ' 🌿', 77: ' 🧀 (they/them)'}
# group: [headline's role, ...] as people write them
JOBS = {
    'Founders and CEOs': ['Founder', 'Co-founder & CEO', 'CEO', 'Oprichter', 'Gründer', 'Fondatrice', 'Managing Director', 'Geschäftsführer'],
    'Sales': ['Head of Sales', 'Account Executive', 'Sales Director', 'Vertriebsleiter', 'Business Development Manager', 'Chief Revenue Officer'],
    'Marketing': ['Marketing Manager', 'CMO', 'Head of Growth', 'Responsable marketing', 'Content Lead'],
    'Engineering': ['Software Engineer', 'CTO', 'Engineering Manager', 'Desarrollador'],
    'Product and design': ['Product Manager', 'Product Designer', 'Head of Product'],
    'Finance': ['CFO', 'Finance Manager'], 'People and HR': ['HR Manager', 'Recruiter'], 'Consulting': ['Consultant', 'Senior Advisor']}
SHARE = dict(zip(JOBS, (75, 60, 45, 30, 25, 10, 10, 15)))  # of the 300 LinkedIn people; the other 30 write only a slogan
SLOGANS = ['Keeping cold things cold', 'Less waste, more lunch', 'Ask me about sourdough', 'Learning out loud | Gardener | Parent', 'Small shops, big hearts']
FIRMS = ['Alder & Pine', 'Blauwdruk', 'Copper Kettle', 'Driftwood Labs', 'Elderflower', 'Foxglove', 'Granite Yard', 'Hazel Works', 'Inkwell', 'Juniper Row']
# name, domain, industry, country, city, people, days since the last round-up mail with them
ORGS = [('Kaasmakerij Molenend', 'molenend', 'Cheese makers', 'NL', 'Gouda', 4, 40), ('Fleurs Tilleul', 'fleurstilleul', 'Florists', 'BE', 'Liège', 3, 47), ('Metzgerei Hagedorn', 'hagedorn', 'Butchers', 'DE', 'Aachen', 3, 41),
        ('Gelateria Brezza', 'gelateriabrezza', 'Ice cream', 'IT', 'Verona', 3, 36), ('Farmacia Olmo', 'farmaciaolmo', 'Pharmacies', 'ES', 'Girona', 3, 50), ('Queijaria Azenha', 'queijariaazenha', 'Cheese makers', 'PT', 'Évora', 2, 62),
        ('Harbour Oyster Co', 'harbouroyster', 'Seafood', 'GB', 'Whitby', 3, 64), ('Ziekenhuis Sint-Elooi', 'sintelooi', 'Hospitals', 'BE', 'Kortrijk', 2, 39), ('Traiteur Passage', 'traiteurpassage', 'Catering', 'FR', 'Lille', 2, 33),
        ('Wijnhuis Kelderman', 'wijnhuiskelderman', 'Wine', 'NL', 'Maastricht', 2, 61), ('Labor Weidner', 'laborweidner', 'Laboratories', 'DE', 'Münster', 2, 12), ('Plastiform', 'plastiform', 'Manufacturing', 'IT', 'Brescia', 1, 31)]
TAGGED = {'Reference shop': [0, 10, 18], 'Early tester': [4, 13]}  # numbers in PEOPLE at organizations
PIPELINE = {  # name: (euros a year, [(days ago, stage)])
    'Molenend': (2400, [(52, 'Invited'), (38, 'Installed'), (24, 'Daily use'), (4, 'Paying')]), 'Fleurs Tilleul': (900, [(45, 'Invited'), (30, 'Installed'), (17, 'Daily use'), (5, 'Installed')]),
    'Hagedorn': (1800, [(40, 'Invited'), (21, 'Installed'), (6, 'Daily use'), (2, 'Stopped')]), 'Gelateria Brezza': (1350, [(33, 'Invited'), (11, 'Installed')]),
    'Farmacia Olmo': (3600, [(48, 'Invited'), (34, 'Installed'), (20, 'Daily use'), (12, 'Installed'), (3, 'Daily use')]), 'Queijaria Azenha': (600, [(5, 'Invited')]),
    'Harbour Oyster': (2100, [(60, 'Invited'), (44, 'Installed'), (29, 'Daily use'), (15, 'Paying')]), 'Traiteur Passage': (None, [(26, 'Invited')]),
    'Wijnhuis Kelderman': (1500, [(58, 'Invited'), (41, 'Installed'), (27, 'Stopped'), (9, 'Invited')]), 'Sint-Elooi kitchen': (7200, [(36, 'Invited'), (13, 'Installed')]),
    'Kantine Rosenhof': (750, [(31, 'Invited'), (22, 'Installed'), (16, 'Daily use'), (8, 'Installed')])}
RECORDINGS = {'Door alarm': [(70, 'Idea'), (55, 'Building'), (28, 'In test'), (19, 'Building'), (8, 'In test')], 'Two people on call': [(50, 'Idea'), (16, 'Building')],
              'Export for inspectors': [(62, 'Idea'), (47, 'Building'), (31, 'In test'), (10, 'Released')], 'Offline mode': [(37, 'Idea')], 'Quiet hours': [(42, 'Idea'), (25, 'Building'), (20, 'In test'), (1, 'Released')]}
HOUSE = {'Greenhouse': [(85, 'Wanted'), (60, 'Asking around'), (14, 'Under way')], 'Beehives': [(77, 'Wanted'), (32, 'Asking around')], 'Rainwater tank': [(90, 'Wanted'), (73, 'Under way'), (46, 'Done')],
         'New fence': [(66, 'Wanted'), (49, 'Asking around'), (22, 'Under way'), (4, 'Done')], 'Raised beds': [(18, 'Wanted')]}
MONTHS = ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november']
ENERGY = [38, 45, 72, 29, 94, 61, 187, 143, 52, 40, 66]  # euros for the shared car, per month
KWH = [84, 102, 171, 60, 233, 140, 512, 377, 118, 91, 156]  # kilometres
MAIL = [  # account, days ago, from, title, body
    # batteries for the sensors
    ('work', 15, 'Pilhas Norte <vendas@pilhasnorte.example>', 'Proposta para 1000 pilhas', 'Bom dia Robin, 1000 pilhas ficam em 1.450 €, mais 140 € de portes. Entrega em 2 semanas.'),
    ('work', 13, 'Zellwerk <angebot@zellwerk.example>', 'Angebot 1000 Batterien', 'Guten Tag Robin, 1000 Batterien kosten 1.620 € inklusive Versand, Lieferung in 5 Tagen. Das Angebot gilt bis 18. Dezember.'),
    ('work', 9, 'Cellora <sales@cellora.example>', 'Your battery quote', 'Hi Robin, 1,000 batteries at €1.38 each: €1,380, plus €95 shipping. Delivery takes 4 weeks.'),
    ('work', 4, 'Pilhas Norte <vendas@pilhasnorte.example>', 'Novo preço das pilhas', 'Bom dia Robin, conseguimos baixar para 1.390 € com portes incluídos, se confirmar até 20 de dezembro.'),
    ('work', 6, 'PowerNow <deals@powernow.example>', 'Batteries: 30% off today', 'All household batteries 30% off. Today only.'),
    # bills of the company
    ('work', 12, 'Paloma Reig <paloma@reigdiseno.example>', 'Factura 31', 'Hola Robin, te paso la factura del diseño de la app: 960 €. Vence el 22 de diciembre. Un saludo, Paloma'),
    ('work', 16, 'Ottilie Brandner <ottilie@brandner-texte.example>', 'Rechnung 14', 'Hallo Robin, anbei die Rechnung für die deutsche Übersetzung der App: 310 €, zahlbar bis 30. Dezember.'),
    ('work', 8, 'Ottilie Brandner <ottilie@brandner-texte.example>', 'Zahlung erhalten', 'Hallo Robin, die 310 € für Rechnung 14 sind da. Vielen Dank!'),
    ('work', 24, 'Giulio Sartori <giulio@sartoritesti.example>', 'Fattura 88', 'Ciao Robin, ecco la fattura per la traduzione italiana dell’app: 275 €, scadenza 10 dicembre.'),
    ('work', 11, 'Smsbridge <compta@smsbridge.example>', 'Facture de novembre', 'Bonjour, votre facture de novembre pour les SMS d’alerte : 83 €, à régler par virement.'),
    ('work', 41, 'Smsbridge <compta@smsbridge.example>', 'Facture d’octobre', 'Bonjour, votre facture d’octobre : 71 €. Nous avons bien reçu votre virement, merci.'),
    ('work', 20, 'Hostwolk <facturen@hostwolk.example>', 'Nieuwe prijs vanaf januari', 'Vanaf 1 januari gaat je server van € 58 naar € 64 per maand. Het bedrag gaat automatisch van je kaart.'),
    ('work', 5, 'Kantoor Lievens <griet@kantoorlievens.example>', 'Voorafbetaling', 'Dag Robin, denk aan de voorafbetaling van de belasting: € 2.150, ten laatste op 21 december.'),
    ('work', 38, 'Kantoor Lievens <griet@kantoorlievens.example>', 'Btw derde kwartaal', 'Dag Robin, de btw van het derde kwartaal, € 1.870, is betaald. Alles in orde.'),
    # the fair in Utrecht
    ('work', 42, 'KoelVak <beurs@koelvak.example>', 'Bevestiging stand B12', 'Je hebt stand B12 op KoelVak in Utrecht, 20 en 21 januari 2027. Prijs: € 1.250. De eerste helft is betaald, de andere € 625 graag vóór 6 januari.'),
    ('work', 10, 'Hotel de Pauwentuin <receptie@pauwentuin.example>', 'Reservering bevestigd', 'Twee kamers in Utrecht van 19 tot 21 januari, samen € 356, te betalen in het hotel. Gratis annuleren tot 12 januari.'),
    ('work', 6, 'Drukkerij Inktvis <orders@drukkerijinktvis.example>', 'Offerte banner en folders', 'Een banner en 300 folders voor je beursstand: € 214. We hebben de bestanden nodig vóór 8 januari.'),
    ('work', 3, 'Femke Raaijmakers <femke@koelvak.example>', 'Je praatje op KoelVak', 'Dag Robin, je praatje is woensdag 20 januari om 14.15 uur en duurt een kwartier. Geef je me de titel door vóór 18 december?'),
    # the grant and the prize
    ('work', 19, 'Innovatiefonds Vlinder <dossier@innovatiefondsvlinder.example>', 'Aanvraag ontvangen', 'We hebben je aanvraag voor € 18.000 steun ontvangen. De jury beslist op 22 januari.'),
    ('work', 5, 'Innovatiefonds Vlinder <dossier@innovatiefondsvlinder.example>', 'Nog één stuk nodig', 'Voor je dossier missen we de jaarrekening van 2025. Kun je die bezorgen vóór 17 december?'),
    ('work', 11, 'Frisse Wind <jury@frissewind.example>', 'Lantern wint de Frisse Wind-prijs', 'Proficiat! Lantern wint de Frisse Wind-prijs 2026 en € 2.500. Het geld komt in januari.'),
    # people who ask, news and pitches
    ('work', 3, 'Brouwerij Nachtuil <info@brouwerijnachtuil.example>', 'Demo?', 'Dag, wij hebben vier koelcellen vol bier. Kunnen jullie Lantern een keer komen tonen in januari?'),
    ('work', 17, 'Pescadería Escama <hola@escama.example>', '¿Podemos probarlo?', 'Hola, tenemos una pescadería con dos cámaras frías. ¿Podemos probar Lantern?'),
    ('work', 2, 'LeadPilot <go@leadpilot.example>', '80 butchers want your product', 'We found 80 butchers who need a thermometer. Only €149 this week. Shall we start?'),
    ('work', 12, 'Cold Chain Weekly <news@coldchainweekly.example>', 'Why sensors run out of battery', 'This week: why wireless sensors run out of battery in cold rooms, and a new rule for pharmacies.'),
    ('work', 7, 'Coldwatch <hello@coldwatch.example>', 'Switch to Coldwatch', 'Tired of false alarms? Move from any other thermometer to Coldwatch and get two months free.'),
    # customers and testers who wrote once
    ('work', 9, 'Joost Harkema <joost.harkema@molenend.example>', 'Sensor pekelkelder', 'Dag Robin, de sensor in de pekelkelder wijkt 1,5 graad af. Hoe zet ik dat recht?'),
    ('work', 6, 'Margaux Carlier <margaux.carlier@traiteurpassage.example>', 'Mon départ', 'Bonjour Robin, je quitte Traiteur Passage le 18 décembre. Sacha Delvigne reste votre contact pour Lantern.'),
    ('work', 7, 'Marisol Serra <marisol.serra@farmaciaolmo.example>', 'Direcciones', 'Hola Robin, las cuatro farmacias están en Girona, Figueres, Olot y Banyoles. Solo para que lo sepas.'),
    ('work', 2, 'Dieter Krug <dieter.krug@hagedorn.example>', 'Wir hören auf', 'Guten Tag Robin, wir hören mit dem Test auf. Unser neues Kühlhaus bringt eine eigene Überwachung mit, ohne Aufpreis. An Lantern lag es nicht. Wohin sollen wir die drei Sensoren schicken, und löschen Sie bitte unsere Daten?'),
    ('work', 3, 'Joost Dorsman <joost.dorsman@sintelooi.example>', 'Question before the 22nd', 'Hi Robin, before we meet on the 22nd: can the alarm also go to our pager system? Our night team has no smartphones.'),
    ('work', 6, 'Elise Krug <elise.krug@wijnhuiskelderman.example>', 'Einladung abgelaufen', 'Hallo Robin, die neue Einladung ist schon abgelaufen. Können Sie mir noch eine schicken?'),
    ('work', 9, 'Ginevra Moretti <ginevra.moretti@gelateriabrezza.example>', 'Manuale', 'Ciao Robin, avete il manuale in italiano per i ragazzi del banco?'),
    ('work', 3, 'Jette Oosterlinck <jette@lantern.example>', 'Door alarm: where we are', 'Two of the shops in the test still get false alarms from the door. I look at the logs on Tuesday. No answer needed.'),
    # the wedding in Porto
    ('home', 33, 'Quinta do Loureiro <reservas@quintadoloureiro.example>', 'A sua reserva', 'Reserva de 21 a 24 de maio de 2027, 3 noites, quarto familiar para 4 pessoas: 390 €. Sinal de 120 € até 10 de dezembro, o resto à chegada.'),
    ('home', 8, 'Quinta do Loureiro <reservas@quintadoloureiro.example>', 'Sinal recebido', 'Recebemos o sinal de 120 €. Obrigado e até maio!'),
    ('home', 14, 'Air Cormoran <bookings@aircormoran.example>', 'Your flights to Porto', 'Brussels to Porto on 21 May 2027 at 07:25, back on 24 May at 18:40, 4 people. €612, paid by card.'),
    ('home', 9, 'Ateliê Magnólia <ola@ateliemagnolia.example>', 'Vestido da Mila', 'O vestido da Mila para o casamento custa 85 €, a pagar quando o levantar. A prova é no sábado, 9 de janeiro, às 11h.'),
    ('home', 13, 'Porto Sunset Cruises <promo@portosunset.example>', '20% off river cruises', 'Visiting Porto? Book a sunset cruise for two with 20% off.'),
    ('home', 45, 'Casa do Rio <reservas@casadorio.example>', 'Férias de agosto', 'A sua casa em Tavira de 3 a 10 de agosto de 2027: 840 €. Sinal de 200 € pago, o resto até 1 de julho.'),
    # children
    ('home', 4, 'Basisschool De Kiezel <info@dekiezel.example>', 'Kerstmarkt', 'De kerstmarkt is op vrijdag 18 december vanaf 15.30 uur. Mila staat om 16 uur aan het wafelkraam.'),
    ('home', 13, 'Basisschool De Kiezel <info@dekiezel.example>', 'Zeeklassen', 'Otis gaat op zeeklassen van 19 tot 23 april. Gelieve € 160 te betalen vóór 20 januari.'),
    ('home', 21, 'Zwemclub Otter <leden@zwemclubotter.example>', 'Zwemlessen januari tot juni', 'De zwemlessen van Otis van januari tot juni kosten € 145, te betalen vóór 31 december.'),
    ('home', 10, 'Zwemclub Otter <leden@zwemclubotter.example>', 'Brevet 50 meter', 'Otis zwemt voor zijn brevet op zaterdag 19 december om 10 uur. Ouders zijn welkom.'),
    ('home', 24, 'Orthodontie Straal <praktijk@orthodontiestraal.example>', 'Beugel van Mila', 'De beugel kost € 980: € 490 vóór 15 december en € 490 vóór 15 maart.'),
    ('home', 11, 'Orthodontie Straal <praktijk@orthodontiestraal.example>', 'Afspraak', 'Mila heeft een afspraak op dinsdag 15 december om 16.10 uur.'),
    ('home', 7, 'Bibliotheek De Kade <balie@bibliotheekdekade.example>', 'Boeken te laat', 'Drie boeken op de kaart van Mila zijn te laat. De boete is nu € 1,80.'),
    # grandmother
    ('home', 18, 'Woonzorg Lindenhof <onthaal@lindenhof.example>', 'Familiegesprek', 'We nodigen u uit voor het familiegesprek over Truus op maandag 21 december om 10.30 uur.'),
    ('home', 5, 'Woonzorg Lindenhof <onthaal@lindenhof.example>', 'Feestzaal 27 december', 'De feestzaal is voor u gereserveerd op zondag 27 december van 14 tot 17 uur, voor de 90ste verjaardag van Truus. De huur is € 75, ter plaatse te betalen. Er is een lift.'),
    ('home', 3, 'Pâtisserie Violette <commande@patisserieviolette.example>', 'Votre gâteau', 'Bonjour, le gâteau pour 25 personnes coûte 96 €. À retirer le dimanche 27 décembre avant 11 h. Pouvez-vous confirmer avant le 20 décembre ?'),
    # the allotment
    ('home', 29, 'Serres Lumière <devis@serreslumiere.example>', 'Devis serre', 'Serre de 3 x 4 m : 1 690 €, pose comprise. Livraison en février.'),
    ('home', 26, 'Kassenbouw Groenhart <offerte@kassenbouwgroenhart.example>', 'Offerte tuinkas', 'Een tuinkas van 3 x 4 m kost € 1.480, zonder plaatsing. Plaatsen kost € 260 extra. Levering in januari.'),
    ('home', 16, 'Gewächshaus Adler <verkauf@gewaechshaus-adler.example>', 'Angebot Gewächshaus', 'Gewächshaus 3 x 4 m: 1.550 € inklusive Aufbau. Lieferung noch vor Weihnachten möglich.'),
    ('home', 6, 'Gewächshaus Adler <verkauf@gewaechshaus-adler.example>', 'Liefertermin', 'Wir liefern und bauen Ihr Gewächshaus am Mittwoch, den 23. Dezember. Ihre Anzahlung von 775 € ist da, der Rest von 775 € ist bei Lieferung fällig.'),
    ('home', 4, 'Hekwerk Stans <stans@hekwerkstans.example>', 'Hek klaar', 'Het hek rond de tuin staat er. De factuur is € 540, te betalen vóór 24 december.'),
    ('home', 23, 'Imkerij Zoemer <cursus@imkerijzoemer.example>', 'Cursus bijen houden', 'De cursus telt zes zaterdagen vanaf 30 januari en kost € 110. Inschrijven kan tot 1 januari.'),
    ('home', 12, 'Volkstuinen De Akker <bestuur@volkstuinendeakker.example>', 'Pacht 2027', 'De pacht voor tuin 14 is € 68 voor 2027, te betalen vóór 31 januari.'),
    ('home', 8, 'Tuincentrum Fluit <club@tuincentrumfluit.example>', 'Kassen met korting', 'Alle kleine kassen deze week met 25% korting, vanaf € 399.'),
    # house and shops
    ('home', 28, 'Ketelservice Bert <planning@ketelservicebert.example>', 'Onderhoud ketel', 'We komen op woensdag 16 december tussen 8 en 10 uur voor het onderhoud van de ketel. Prijs: € 120.'),
    ('home', 6, 'Fietsen Vandersteen <atelier@fietsenvandersteen.example>', 'Onderhoud bakfiets', 'Breng de bakfiets op donderdag 17 december vóór 9 uur. Het onderhoud kost € 95.'),
    ('home', 22, 'Kinoklub <hallo@kinoklub.example>', 'Neuer Preis', 'Ab 1. Februar kostet Ihr Abo 11 € statt 9 € im Monat.'),
    ('home', 25, 'Beltoon Mobiel <klanten@beltoon.example>', 'Je abonnement', 'Je abonnement blijft € 18 per maand, ook in 2027. Je krijgt er 5 GB bij.'),
    ('home', 15, 'Moda Lirio <clientes@modalirio.example>', 'Devolución recibida', 'Hemos recibido el abrigo. Te devolvemos 64 € en 10 días.'),
    ('home', 2, 'Spielwaren Kreisel <versand@spielwarenkreisel.example>', 'Ihr Paket ist unterwegs', 'Die Murmelbahn (48 €) kommt am Donnerstag, den 17. Dezember.'),
    ('home', 1, 'Libreria Passapagina <ordini@passapagina.example>', 'Ordine spedito', 'I suoi 2 libri (34 €) arrivano martedì 15 dicembre.')]
THREADS = [  # account, the other one, title, [(days ago, by Robin, body)]
    # Molenend
    ('work', 'Nora Visbeek <nora.visbeek@molenend.example>', 'Eerste indruk', [(35, False, 'Dag Robin, de drie sensoren hangen. Het ziet er simpel uit, maar het alarm gaat elke nacht af als de melkrobot de deur opent. Zo kunnen we er niet mee werken.'),
                                                                                (34, True, 'Dag Nora, vervelend. Ik zet het deuralarm bij jullie ’s nachts uit. We maken stille uren, dan kun je het zelf kiezen.')]),
    ('work', 'Nora Visbeek <nora.visbeek@molenend.example>', 'Stille uren', [(16, False, 'Dag Robin, de stille uren werken goed. Eindelijk weer geslapen! Kan het alarm ook naar twee mensen tegelijk?'), (15, True, 'Fijn! Aan twee mensen tegelijk werken we nu, ik verwacht het in januari.')]),
    ('work', 'Nora Visbeek <nora.visbeek@molenend.example>', 'We gaan ervoor', [(4, False, 'Dag Robin, we nemen het jaarabonnement van € 2.400. Kun je de factuur op naam van Molenend Beheer zetten en ons die vóór vrijdag 18 december sturen?')]),
    # Fleurs Tilleul
    ('work', 'Margaux Delvigne <margaux.delvigne@fleurstilleul.example>', 'Installation faite', [(29, False, 'Bonjour Robin, installé en dix minutes, bravo ! Les fleurs sont enfin à la bonne température.'), (28, True, 'Merci Margaux, dites-moi si quelque chose coince.')]),
    ('work', 'Thomas Carlier <thomas.carlier@fleurstilleul.example>', 'Le carnet', [(16, False, 'Bonjour Robin, toute l’équipe regarde l’appli le matin. On a jeté le carnet en papier !'), (15, True, 'Quelle bonne nouvelle, merci Thomas.')]),
    ('work', 'Margaux Delvigne <margaux.delvigne@fleurstilleul.example>', 'Batterie vide', [(14, False, 'Bonjour Robin, la batterie du capteur est vide après deux semaines. Vous aviez dit un an !'), (13, True, 'Bonjour Margaux, ce n’est pas normal. Un nouveau capteur part demain.'),
                                                                                            (5, False, 'Bonjour Robin, le nouveau capteur se vide aussi : 20 % après une semaine. Nous l’avons retiré de la chambre froide. Si ce n’est pas réglé avant Noël, nous arrêtons. Que proposez-vous ?')]),
    # Hagedorn
    ('work', 'Anke Sommer <anke.sommer@hagedorn.example>', 'Die ersten Tage', [(20, False, 'Hallo Robin, die Sensoren hängen. Der Alarm kam gleich um 3 Uhr nachts, weil die Tür offen stand. Gut so!'), (19, True, 'Hallo Anke, genau dafür ist er da. Danke!')]),
    ('work', 'Anke Sommer <anke.sommer@hagedorn.example>', 'Bericht fürs Amt', [(6, False, 'Hallo Robin, wir schauen jetzt jeden Morgen in die App. Gibt es einen Bericht für das Veterinäramt?'), (5, True, 'Hallo Anke, ja, seit 4. Dezember: unter „Berichte“ auf „Für die Kontrolle“ tippen.')]),
    # Brezza
    ('work', 'Silvia Conti <silvia.conti@gelateriabrezza.example>', 'Installato!', [(11, False, 'Ciao Robin, i sensori sono a posto. Però l’app è solo in inglese, i ragazzi non capiscono gli avvisi. Arriva l’italiano?'), (10, True, 'Ciao Silvia, sì, l’italiano arriva a gennaio.')]),
    ('work', 'Silvia Conti <silvia.conti@gelateriabrezza.example>', 'Prezzo per 5 sensori', [(2, True, 'Ciao Silvia, che bella notizia! Con 5 sensori sono 1.350 € all’anno.')]),
    # Olmo
    ('work', 'Nuria Puig <nuria.puig@farmaciaolmo.example>', 'Primer día', [(33, False, 'Hola Robin, primer día con Lantern y nos gusta. Muy fácil.'), (32, True, '¡Qué bien, Nuria! Cualquier cosa, me dices.')]),
    ('work', 'Nuria Puig <nuria.puig@farmaciaolmo.example>', 'Faltan lecturas', [(18, False, 'Hola Robin, desde hace dos noches faltan lecturas de la nevera de vacunas. Para una farmacia es grave.'), (17, True, 'Hola Nuria, lo estamos mirando ahora mismo.'),
                                                                                  (12, False, 'Sigue igual. Volvemos al termómetro viejo hasta que lo arregléis.'), (11, True, 'Encontrado: el sensor perdía el wifi. La versión 2.3 lo arregla y ya está instalada en vuestra farmacia.'),
                                                                                  (3, False, 'Más de una semana sin perder ni una lectura. Volvemos a usarlo cada día. ¿Hablamos el jueves del precio para las cuatro farmacias?'), (3, True, 'Sí, el jueves 17 a las 16:00. Llevo un precio.'), (2, False, 'Perfecto, hasta el jueves. Pau también viene.')]),
    # Harbour Oyster
    ('work', 'Callum Whitlock <callum.whitlock@harbouroyster.example>', 'Up and running', [(43, False, 'Hi Robin, all three cold stores are connected. Took ten minutes. Lovely little thing.'), (42, True, 'Great to hear, Callum!')]),
    ('work', 'Imogen Ashby <imogen.ashby@harbouroyster.example>', 'Eleven alerts in one night', [(30, False, 'Hi Robin, eleven alerts last night, all from the loading door. The team now ignores them, which is worse than no alarm at all.'), (29, True, 'Hi Imogen, set the delay to ten minutes under Alerts. That should stop it.'),
                                                                                              (25, False, 'Two alerts this week and both were real. Much better, thanks.')]),
    ('work', 'Imogen Ashby <imogen.ashby@harbouroyster.example>', 'Yearly plan', [(15, False, 'Hi Robin, we are in. Put us on the yearly plan please.'), (14, True, 'Wonderful! Here is invoice 2026-052: €2,100, due 10 January.')]),
    ('work', 'Callum Whitlock <callum.whitlock@harbouroyster.example>', 'Invoice 2026-052', [(10, False, 'Hi Robin, the invoice says €2,100, but in October you told us €1,800. Not nice to find that out on an invoice.'), (9, True, 'Hi Callum, you are right and I am sorry. You get a credit note of €300 by Wednesday.'),
                                                                                         (2, False, 'Hi Robin, Wednesday has come and gone and there is no credit note. We like the product, but this is starting to annoy us. Can you send it before our call on Tuesday?')]),
    # Sint-Elooi
    ('work', 'Lotte Rooze <lotte.rooze@sintelooi.example>', 'Sensoren hangen', [(13, False, 'Dag Robin, de twaalf sensoren hangen in de ziekenhuiskeuken. De koks zijn nieuwsgierig.'), (12, True, 'Top, Lotte! We bekijken het samen op 22 december.')]),
    ('work', 'Lotte Rooze <lotte.rooze@sintelooi.example>', 'Vraag van onze IT', [(7, False, 'Dag Robin, onze IT-dienst wil weten waar de gegevens staan. Heb je daar een document over?'), (6, True, 'Zeker, je krijgt het vrijdag.'),
                                                                                 (2, False, 'Dag Robin, ik heb het document nog niet gezien. Zonder dat mag de keuken niet verder na de kerst. En sensor 7 staat na elf dagen al op 60 % batterij, is dat normaal?')]),
    # Traiteur Passage and Kelderman
    ('work', 'Sacha Delvigne <sacha.delvigne@traiteurpassage.example>', 'Invitation Lantern 2', [(26, True, 'Bonjour Sacha, voici votre invitation pour essayer Lantern 2.'), (25, False, 'Merci Robin, on regarde ça après la saison des mariages, début décembre.'), (10, True, 'Bonjour Sacha, avez-vous eu le temps de regarder ?')]),
    ('work', 'Thomas Bastin <thomas.bastin@wijnhuiskelderman.example>', 'We stoppen', [(27, False, 'Dag Robin, we stoppen met de test. De app is te traag en € 1.500 per jaar is ons te duur.'), (26, True, 'Dag Thomas, jammer, maar bedankt voor je eerlijkheid.')]),
    ('work', 'Thomas Bastin <thomas.bastin@wijnhuiskelderman.example>', 'Toch nog eens', [(10, False, 'Dag Robin, we horen dat de app nu veel sneller is. Mogen we het nog eens proberen?'), (9, True, 'Graag, Thomas! De uitnodiging gaat vandaag naar Elise.')]),
    # not on the board
    ('work', 'Dieter Sommer <dieter.sommer@laborweidner.example>', 'Angebot für 20 Sensoren', [(5, False, 'Hallo Robin, was kosten 20 Sensoren für unser Labor?'), (4, True, 'Hallo Dieter, 20 Sensoren kosten 3.900 € im Jahr.'), (4, False, 'Danke, wir entscheiden bis 21. Dezember.')]),
    ('work', 'Enzo Conti <enzo.conti@plastiform.example>', 'Preventivo 500 gusci', [(23, False, 'Ciao Robin, 500 gusci per i sensori: 1.900 €. Metà entro il 18 dicembre, metà alla consegna del 12 gennaio.'), (22, True, 'Ciao Enzo, va bene, procediamo.'),
                                                                                       (8, False, 'Ciao Robin, purtroppo i gusci arrivano il 28 gennaio e non il 12. Va bene lo stesso?'), (7, True, 'Va bene, ma non più tardi, per favore.')]),
    ('work', 'Pescadería Escama <hola@escama.example>', 'Prueba de Lantern', [(15, True, 'Hola, ¡claro que sí! Podemos enviaros dos sensores en enero.'), (14, False, 'Estupendo, hablamos en enero. ¡Gracias!')]),
    ('work', 'Kasper Nygaard <kasper@terncapital.example>', 'A call in January', [(2, True, 'Hi Kasper, I saw your message on LinkedIn. Does Tuesday 12 January at 15:00 work?')])]
CHATS = {  # WhatsApp: name: [(days ago, by Robin, body)]
    'Joost Harkema': [(8, True, 'Ha Joost, je mail gezien. Tik op de sensor, dan op IJken en vul de juiste temperatuur in.'), (8, False, 'Gelukt, hij klopt nu. Dank je!')],
    'Elise Krug': [(5, True, 'Hallo Elise, die neue Einladung ist gerade raus.'), (5, False, 'Danke, sie ist angekommen. Wir fangen im Januar an.')],
    'Silvia Conti': [(3, False, 'Ciao Robin! Ieri il freezer è salito a -9 e l’avviso è arrivato subito. Avete salvato 40 chili di gelato! Quanto costa con 5 sensori?')],
    'Pau Carbonell': [(6, False, 'Hola Robin, ¿la alarma funciona si se va la luz?'), (6, True, 'Sí, el sensor aguanta 48 horas con su batería.'), (6, False, 'Genial. Te mando el sábado la lista de neveras por farmacia.')],
    'Nora Harkema': [(1, False, 'Hi Robin, Nora from Harbour Oyster. The sensor in van 2 went offline this morning, what do I do?'), (1, True, 'Hold the button for five seconds, that wakes it.'), (1, False, 'That did it, cheers!')],
    'Elise Bastin': [(3, False, 'Bonjour Robin, c’est Elise de Fleurs Tilleul. Margaux attend toujours une réponse pour le capteur. Vous avez une solution ?')],
    'Iris Vale': [(21, False, 'Will you give a speech at the wedding, 22 May? Five minutes is fine.'), (20, True, 'Of course! I will write one.'), (9, True, 'We celebrate oma’s 90th on Sunday 27 December at 14:00 in Lindenhof. Are you two coming? And 40 euros each for the photo book?'),
                  (9, False, 'Yes, Duarte and I are both there! Just sent you 80 euros.'), (4, False, 'Wedding question: do Mila and Otis want the kids’ menu? The kitchen needs to know by 15 January.')],
    'Tante Greet': [(9, True, 'Dag tante Greet, we vieren oma haar 90ste op zondag 27 december om 14 uur in Lindenhof. Komen jullie? En doe je mee met het fotoboek, 40 euro per persoon?'), (8, False, 'Wij komen met twee! De 80 euro is overgeschreven.')],
    'Oom Wim': [(9, True, 'Dag oom Wim, we vieren oma haar 90ste op zondag 27 december om 14 uur in Lindenhof. Kom je? En doe je mee met het fotoboek, 40 euro per persoon?'), (7, False, 'Ik kom alleen, met de rolstoel. Is er een lift? De 40 euro geef ik je daar.')],
    'Céline Marchal': [(9, True, 'Coucou Céline, on fête les 90 ans d’oma le dimanche 27 décembre à 14 h au Lindenhof. Tu viens ?'), (6, False, 'Oh non, on est à la montagne jusqu’au 30. Embrasse-la très fort !')],
    'Nico Ramos': [(9, True, 'Hola Nico, celebramos los 90 años de oma el domingo 27 de diciembre a las 14 h en Lindenhof. ¿Venís?'), (8, False, '¡Claro! Venimos tres. Mi hija es vegetariana y no puede tomar gluten.')],
    'Ulla Petersen': [(9, True, 'Hallo Ulla, wir feiern Omas 90. Geburtstag am Sonntag, 27. Dezember, um 14 Uhr im Lindenhof. Kommst du?'), (5, False, 'Ich weiß es noch nicht, ich muss vielleicht arbeiten. Ich sage dir bis zum 20. Bescheid.')],
    'Henk van Dalen': [(9, True, 'Dag Henk, we vieren oma haar 90ste op zondag 27 december om 14 uur in Lindenhof. Kom je ook?')],
    'Marjan Kool': [(6, False, 'Extra quizavond op 29 december om 20 uur in De Lantaarn. Doe je mee?')],
    'Bea next door': [(2, False, 'Hi Robin, your ladder is still in our garage. No hurry!')]}
NOTES = {  # LinkedIn: (name, headline): [(days ago, by Robin, body)]
    ('Beatriz Lobo', 'Dona da Queijaria Azenha'): [(8, False, 'Olá Robin, leio sempre o vosso boletim. Podemos experimentar o Lantern nas nossas caves de queijo?'), (5, True, 'Olá Beatriz, claro! O convite já seguiu.'), (4, False, 'Recebi, obrigada! Quantos sensores precisamos para duas caves de 30 m²?')],
    ('Ginevra Moretti', 'Responsabile di sala, Gelateria Brezza'): [(7, True, 'Ciao Ginevra, ho visto la tua mail: ecco il manuale in italiano, lantern.example/manuale'), (7, False, 'Perfetto, grazie mille!')],
    ('Linnea Berg', 'Owner at Smultron Ice Cream'): [(6, False, 'Hi Robin, we run three ice cream bars. What would Lantern cost for four freezers?')],
    ('Hamish Doyle', 'Host of the Small Makers podcast'): [(7, False, 'Hi Robin, would you join our podcast on 2 February at 15:00? I need to fix the schedule this week.')],
    ('Kasper Nygaard', 'Partner at Tern Capital'): [(3, False, 'Hi Robin, congratulations on the prize. Do you have 15 minutes for a call in January?')],
    ('Gerrit Falke', 'Geschäftsführer at Falke Kältetechnik'): [(10, False, 'Hallo Robin, wir würden Lantern gern in der Schweiz verkaufen. Hätten Sie im Januar Zeit?'), (9, True, 'Hallo Gerrit, gern! Wann passt es Ihnen?'), (9, False, 'Ich melde mich nach Neujahr mit einem Termin.')],
    ('Rosalie Quint', 'Traductrice indépendante'): [(12, False, 'Bonjour Robin, je traduis des applis en français, 0,09 € le mot. Si vous avez besoin, écrivez-moi.')],
    ('Toni Escriva', 'Growth hacker'): [(5, False, 'Hola Robin, triplicamos las ventas de productos como el tuyo en 60 días. ¿Te llamo mañana?')]}
WISHES = [('whatsapp', 9, 6), ('linkedin', 14, 5), ('home', 6, 4)]  # congratulations on the prize: channel, how many, how many of them got a thank you there
PROMISES = [('mine', 'Nora Visbeek', 'send the invoice for the yearly plan, in the name of Molenend Beheer', 3, 'open'), ('mine', 'Callum Whitlock', 'send a credit note of €300', -5, 'open'), ('mine', 'Lotte Rooze', 'send the document on where the data is kept', -3, 'open'),
            ('mine', 'Margaux Delvigne', 'send a new sensor', None, 'kept'), ('mine', 'Nuria Puig', 'bring a price for the four pharmacies', 3, 'open'), ('mine', 'Femke Raaijmakers', 'send the title of the talk', 3, 'open'), ('mine', 'Iris Vale', 'write a speech for the wedding', None, 'open'),
            ('theirs', 'Pau Carbonell', 'send the list of fridges per pharmacy', -2, 'open'), ('theirs', 'Enzo Conti', 'deliver the 500 housings', 45, 'open'), ('theirs', 'Jette Oosterlinck', 'look at the door alarm logs', 1, 'open'), ('theirs', 'Dieter Sommer', 'decide about the 20 sensors', 7, 'open'),
            ('theirs', 'Sacha Delvigne', 'look at the invitation after the season', -9, 'open'), ('theirs', 'Oom Wim', 'pay €40 for the photo book', 13, 'open'), ('theirs', 'Ottilie Brandner', 'deliver the German translation', None, 'kept')]
DOCS = [('Olmo price proposal', 'Samir Belkacem', 4), ('Molenend contract draft', 'Jette Oosterlinck', 5), ('Lantern 2 test report', 'Jette Oosterlinck', 6), ('Sint-Elooi hygiene checklist', 'Lotte Rooze', 9), ('KoelVak stand plan', 'Femke Raaijmakers', 13),
        ('Battery life measurements', 'Samir Belkacem', 11), ('Cash plan spring 2027', 'Griet Lievens', 27), ('Allotment map', 'Iris Vale', 57)]


def people():
    return [f'{FIRST[n % 20]} {LAST[(n // 20 + n % 20) % 24]}' for n in range(480)]


def day(back):
    return dt.datetime.fromisoformat(NOW) - dt.timedelta(days=back)


def linkedin():
    """[(name, headline, group or None, title fact, company fact, days since the last message)]"""
    names, out, groups = people()[100:400], [], [g for g, n in SHARE.items() for _ in range(n)]
    for n, name in enumerate(names):
        k = n * 7 % 300
        group = groups[k] if k < len(groups) else None
        role = JOBS[group][n % len(JOBS[group])] if group else None
        firm = FIRMS[n % 10] if group and n % 3 else None
        headline = f'{role} at {firm}' if firm else f'{role} | Speaker' if role else SLOGANS[n % 5]
        known = bool(role) and n % 2 == 0  # the Connections list was read for half of them
        out.append((name + EMOJI.get(n, ''), headline, group, role if known else None, firm if known else None, 4 + n * 11 % 280))
    return out


def at_orgs():
    names, out = people(), []
    for name, domain, _, _, _, many, back in ORGS:
        for i in range(many):
            out.append((names[len(out)], domain, back + i * 6))
    return out


def birthdays():
    """{name: (month, day)} of 24 people the owner writes with."""
    return {who[0]: ((12, 15 + n * 3) if n < 4 else (1, 2 + (n - 4) * 4) if n < 9 else (12, 2 + n) if n < 12 else (2 + n % 10, 3 + n)) for n, who in enumerate(at_orgs()[:24])}


def wishes():
    names, out, n = people()[400:440], [], 0
    for channel, many, thanked in WISHES:
        for i in range(many):
            out.append((channel, names[n], i < thanked))
            n += 1
    return out


def events():
    out = []

    def add(account, kind, at, title, body, **metadata):
        out.append(dict(account_id=account, source_id=f's{len(out)}', kind=kind, occurred_at=at.astimezone(dt.timezone.utc).isoformat(), title=title, body=body, deleted=False, reviewed=True, metadata=metadata))

    def mail(account, at, sender, title, body, mine=False, thread=None, to=None):
        add(account, 'gmail.message', at, title, body, **{'from': OWNER if mine else sender, 'to': sender if mine else to or OWNER, 'thread_id': thread or f't{len(out)}', 'labels': ['SENT' if mine else 'INBOX'], 'message-id': f'<{len(out)}@x.example>'})

    def linked(n, at, name, body, headline=None, mine=False):
        add('linkedin', 'linkedin.message', at, name, body, conversation_id=f'c{n}', chat_name=name, **{'from': OWNER.split(' <')[0] if mine else name, 'from_me': mine, **({'headline': headline} if headline else {})})

    def chat(n, at, name, body, mine=False):
        number = f'3247000{n:04d}@s.whatsapp.net'
        add('whatsapp', 'whatsapp.message', at, name, body, chat_id=number, chat_name=name, chat_kind='dm', from_me=mine, sender_id=None if mine else number, **{'from': 'Robin Vale' if mine else name})
    for n, (name, headline, _, _, _, back) in enumerate(linkedin()):
        linked(n, day(back), name, 'Nice to be in touch.' if n % 2 else 'Thanks for connecting, have a good week.', headline)
    for n, (name, domain, back) in enumerate(at_orgs()):
        address = f'{name} <{name.split()[0].lower()}.{name.split()[1].lower()}@{domain}.example>'
        for late in (back + 9, back + 3, back):
            mail('work', day(late), address, 'Cold storage round-up', {back + 9: 'Thanks for the monthly round-up.', back + 3: 'Glad you read it. The next one follows in four weeks.', back: 'Good, nothing else from me on this.'}[late], mine=late == back + 3, thread=f'org{n}')
    for account, back, sender, title, body in MAIL:
        mail(account, day(back), sender, title, body)
    for n, (account, sender, title, said) in enumerate(THREADS):
        for k, (back, mine, body) in enumerate(said):
            mail(account, day(back) + dt.timedelta(minutes=20 * k), sender, title if not k else f'Re: {title}', body, mine=mine, thread=f'talk{n}')
    for n, (name, said) in enumerate(CHATS.items()):
        for k, (back, mine, body) in enumerate(said):
            chat(500 + n, day(back) + dt.timedelta(minutes=10 * k), name, body, mine=mine)
    for n, ((name, headline), said) in enumerate(NOTES.items()):
        for k, (back, mine, body) in enumerate(said):
            linked(2000 + n, day(back) + dt.timedelta(minutes=10 * k), name, body, headline, mine=mine)
    for month, euro in enumerate(ENERGY, 1):
        mail('home', dt.datetime(2026, month, 28, 9, tzinfo=dt.timezone.utc), 'Deelwagen Tournee <ritten@deelwagentournee.example>', f'Ritten in {MONTHS[month - 1]}', f'Je reed in {MONTHS[month - 1]} 2026 {KWH[month - 1]} km met de deelauto: € {euro},00. Het bedrag gaat automatisch van je rekening.')
    for n, (channel, name, thanked) in enumerate(wishes()):
        at = dt.datetime(2026, 12, 4, 8, tzinfo=dt.timezone.utc) + dt.timedelta(minutes=17 * n)
        words, thanks = [('Congratulations on the Frisse Wind prize, Robin! 🏆', 'Thank you, so kind!'), ('Proficiat met de prijs!', 'Dank je wel!'), ('Herzlichen Glückwunsch zum Preis!', 'Vielen Dank!'), ('Bravo pour le prix, Robin !', 'Merci beaucoup !'),
                         ('Parabéns pelo prémio!', 'Muito obrigado!')][n % 5]
        if channel == 'whatsapp':
            chat(n, at, name, words)
            thanked and chat(n, at + dt.timedelta(hours=2), name, thanks, mine=True)
        elif channel == 'linkedin':
            linked(1000 + n, at, name, words, 'Consultant')
            thanked and linked(1000 + n, at + dt.timedelta(hours=1), name, thanks, mine=True)
        else:
            address = f'{name} <{name.replace(" ", ".").lower()}@post.example>'
            mail('home', at, address, 'The prize', words, thread=f'wish{n}')
            thanked and mail('home', at + dt.timedelta(hours=3), address, 'Re: The prize', thanks, mine=True, thread=f'wish{n}')
    chat(90, dt.datetime(2026, 12, 5, 9, tzinfo=dt.timezone.utc), wishes()[22][1], 'Thank you for your kind words on LinkedIn about the prize!', mine=True)
    for start, hours, title, who in meetings():
        add('cal', 'calendar.event', start, title, '', end_at=(start + dt.timedelta(hours=hours)).astimezone(dt.timezone.utc).isoformat(), status='confirmed',
            attendees=[dict(email='robin@lantern.example', self=True, responseStatus='accepted'), *(dict(email=a, displayName=n, responseStatus='accepted') for n, a in who)] if who else [])
    for title, who, back in DOCS:
        add('docs', 'docs.shared', day(back), title, f'{who} shared {title} with you.', file_id=f'f{back}', from_name=who, **{'from': f'{who} <{who.replace(" ", ".").lower()}@lantern-friends.example>'})
    for back in range(1, 121):  # the last five days are the last finished one again: the service has not measured them yet
        n = max(back, 6)
        add('rank', 'rankshift.day', dt.datetime.combine(day(back).date(), dt.time(), dt.timezone.utc), f'Lantern AI visibility, {day(back).date()}',
            f'Visibility: {27 - n / 10 + n % 3:.1f}%\nShare of voice: {11 - n / 40 + n % 4:.1f}%\nBy AI model: Orion {31 - n / 12:.1f}%, Vega {18 + n % 4:.1f}%\nCompetitors: Coldwatch {33 - n % 5:.1f}%, Frostline {14 + n / 12:.1f}%', brand='Lantern', day=str(day(back).date()))
    return out


def meetings():
    """[(start, hours, title, [(name, address)])]: eight weeks back, two ahead."""
    out, zone = [], zoneinfo.ZoneInfo(ZONE)
    monday = dt.datetime.fromisoformat(NOW).date()
    team = [('Jette Oosterlinck', 'jette@lantern.example'), ('Samir Belkacem', 'samir@lantern.example')]
    who = {d: [(n, f'{n.split()[0].lower()}.{n.split()[1].lower()}@{d}.example') for n, o, _ in at_orgs() if o == d] for _, d, *_ in ORGS}
    for week in range(-8, 2):
        at = lambda d, h, m=0: dt.datetime.combine(monday + dt.timedelta(days=7 * week + d), dt.time(h, m), zone)  # noqa: E731, B023
        out.append((at(0, 9, 30), 1, 'Week start', team))
        out.append((at(3, 13), .5, 'Support hour', team[:1]))
        if week % 2 == 0:
            out.append((at(2, 11), 1, 'Molenend call', who['molenend'][:2]))
        if week % 3 == 0:
            out.append((at(1, 14), 1, 'Harbour Oyster check-in', who['harbouroyster'][:2]))
        if week % 4 == 1:
            out.append((at(1, 10), 1, 'Sint-Elooi kitchen review', who['sintelooi']))
        out.append((at(1, 20), 2, 'Pub quiz', []))
        for d in ((2, 5) if week % 2 else (5,)):
            out.append((at(d, 19 if d == 2 else 16), 1.5, 'Badminton', []))
    once = lambda m, d, h, mi=0, y=2026: dt.datetime(y, m, d, h, mi, tzinfo=zone)  # noqa: E731
    out += [(once(11, 19, 14), .5, 'Goodbye call Kelderman', who['wijnhuiskelderman'][:1]), (once(12, 2, 15), .5, 'Farmacia Olmo: missing readings', who['farmaciaolmo'][:1]),
            (once(12, 17, 16), 1, 'Farmacia Olmo: four pharmacies', who['farmaciaolmo'][:2]), (once(12, 15, 16, 10), .5, 'Orthodontist Mila', []), (once(12, 16, 8), 2, 'Boiler service', []),
            (once(12, 17, 8, 30), .5, 'Cargo bike to the workshop', []), (once(12, 18, 10), .5, 'Call Zellwerk about batteries', [('Zellwerk', 'angebot@zellwerk.example')]), (once(12, 18, 15, 30), 2, 'Christmas market at school', []),
            (once(12, 19, 10), 1, 'Swimming badge Otis', []), (once(12, 21, 10, 30), 1, 'Family talk at Lindenhof', []), (once(12, 27, 14), 3, 'Oma Truus turns 90', []),
            (once(1, 20, 9, y=2027), 33, 'KoelVak fair, Utrecht', [])]
    return out


def build(app, folder_clock):
    """The store filled, and the Graph built by the app. folder_clock: the app's timeutil, pinned at NOW by the caller."""
    from machine.graph import core as graph
    from machine.people import crm, crm_fields, person_birthday
    from machine.routines import core as routines
    from machine.routines import goals
    from machine.sources import enrichment
    now, store = folder_clock.now(), app.store
    by_account = collections.defaultdict(list)
    for e in events():
        by_account[e['account_id']].append(e)
    for account, rows in by_account.items():
        for at in range(0, len(rows), 200):
            store.commit_page(account, {'mode': 'incremental', 'coverage_complete': True, 'read_from': '2026-01-01T00:00:00+00:00', 'read_until': '2027-02-01T00:00:00+00:00'}, rows[at:at + 200])
    with store.connect() as db:
        db.isolation_level = None
        graph.ensure(db)
        crm.ensure(db)
        enrichment.offer_facts(db, [(['li:c%d' % n], {'headline': h, 'title': title, 'company': firm, 'linkedin_since': str(day(back + 40).date())}, 2)
                                    for n, (_, h, _, title, firm, back) in enumerate(linkedin()) if title], 'linkedin', now)
        for name, domain, industry, country, city, many, _ in ORGS:
            db.execute("INSERT INTO org_profiles(domain,status,profile,fetched_at) VALUES(?,'found',?,?)", (domain + '.example', json.dumps(dict(name=name, industry=industry, country=country, location=city, employees=many * 30)), now))
        graph.build(db, app.config, now)
        node = {r['name']: r['id'] for r in db.execute("SELECT id,name FROM graph_nodes WHERE kind='person'")}
        for name, (month, d) in birthdays().items():
            person_birthday.set_birthday(db, node[name], {'month': month, 'day': d}, now)
        staff = at_orgs()
        for label, which in TAGGED.items():
            for n in which:
                crm_fields.tag(db, node[staff[n % len(staff)][0]], label, now=now)
        for board, stages, about, moves in (('Testers', ['Invited', 'Installed', 'Daily use', 'Paying', 'Stopped'], 'Shops that try out Lantern 2, with what they would pay a year', PIPELINE), ('Lantern 2 features', ['Idea', 'Building', 'In test', 'Released'], 'What we are making for Lantern 2', RECORDINGS),
                                            ('Allotment 14', ['Wanted', 'Asking around', 'Under way', 'Done'], 'Our vegetable garden', HOUSE)):
            graph.save_board(db, dict(name=board, stages=stages, about=about), day(100).isoformat())
            for project, given in moves.items():
                value, steps = given if isinstance(given, tuple) else (None, given)
                there = f'project:{graph.project_id(db, project, day(steps[0][0]).isoformat())}'
                for back, stage in steps:
                    graph.set_stage(db, there, stage, 'owner', day(back).isoformat(), board=board)
                if value:
                    db.execute('UPDATE projects SET value=? WHERE name=?', (value, project))
        goals.ensure(db)
        for text, area in (('Twenty-five paying shops before the summer', 'work'), ('Give the wedding speech partly in Portuguese', 'personal'), ('Take one full day off every week', 'personal')):
            db.execute("INSERT INTO goals(text,area,status,importance,source,created_at,updated_at,confirmed_at) VALUES(?,?,'active','high','owner',?,?,?)", (text, area, day(50).isoformat(), now, day(50).isoformat()))
        routines.ensure(db)
        for n, (name, what) in enumerate((('Look for silent testers', 'List the testers who have not opened the app for a week'), ('Save the sensor logs', 'Copy this week’s sensor logs to the archive'), ('Order seeds', 'Check which seeds for the allotment are running out'))):
            db.execute("INSERT INTO routines(id,name,instructions,rule,anchor,at,state,next_due,created_at,updated_at) VALUES(?,?,?,'{}',?,'09:00','on',?,?,?)", (f'r{n}', name, what, now, day(-1 - n * 3).isoformat(), day(60).isoformat(), now))
        some = [r[0] for r in db.execute("SELECT id FROM events WHERE kind='gmail.message' ORDER BY id")]
        for n, (direction, who, what, due, status) in enumerate(PROMISES):
            due = str(day(-due).date()) if due is not None else None
            db.execute('INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?)', (direction, who, what, due, now, some[n], 'work', status, day(10 + n).isoformat(), now))
        graph.build(db, app.config, now)
    from machine.store import decision_rows, todo_moves  # of the app that is measured (run.py --app)
    for n, (back, ended, title) in enumerate(todos()):
        folder_clock.pin(day(back))
        store.suggest(f'eval-{n}', title, 'Something to do.', [some[n]])
        with store.connect() as db:
            card = db.execute('SELECT id FROM suggestions WHERE dedupe_key=?', (f'eval-{n}',)).fetchone()
            if ended is not None:
                at = day(ended).astimezone(dt.timezone.utc).isoformat()
                decision_rows.write(db, f'd{n}', card[0], 'complete', '', 'dashboard', at, who=('owner', 'dashboard'))
                todo_moves.transition(db, card[0], 'completed', 'complete', at=at)
                db.execute('UPDATE suggestions SET closed_decision_id=? WHERE id=?', (f'd{n}', card[0]))
    folder_clock.pin(NOW)
    with store.connect() as db:
        db.execute("UPDATE checkpoints SET last_success=?", (folder_clock.now(),))


def todos():
    """[(made days ago, finished days ago or None, title)]"""
    out = [(4 + n * 3, 2 + n * 3, f'Send a sample sensor to {name}') for n, name in enumerate(people()[440:450])]
    out += [(6, 5, 'Send Queijaria Azenha an invitation'), (17, 14, 'Order the greenhouse'), (12, 10, 'Book a hotel for KoelVak'), (15, 10, 'Release the export for inspectors'), (20, 9, 'Pay the deposit for the room in Porto'), (18, 11, 'Fix the missing readings at Farmacia Olmo')]
    return out + [(4, None, 'Find a sensor that lasts for Fleurs Tilleul'), (8, None, 'Make the credit note for Harbour Oyster'), (3, None, 'Work out a price for the four Olmo pharmacies'), (1, None, 'Tell Hagedorn where the sensors go'),
                  (9, None, 'Pay Giulio Sartori'), (7, None, 'Choose a battery supplier'), (2, None, 'Confirm the cake for oma'), (19, None, 'Write the wedding speech'), (5, None, 'Send Innovatiefonds the annual accounts of 2025')]
