"""A made-up company and household: Robin Vale of Lantern, a small app for sound walks: museums, gardens and guides make a walk that visitors hear on their phone. Everything is invented. build() fills a store."""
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

FIRST = 'Astrid Bruno Celeste Daan Elif Fabio Greta Hugo Inge Jonas Katya Leander Mireia Noor Otto Paula Quentin Rosa Stijn Tomasz'.split()
LAST = 'Abelard Birch Corvin Delmar Eckhart Falk Grove Holm Ivory Jansma Krol Linden Marchetti Norden Oakes Palma Quist Ravel Sorel Thorn Ulmer Vance Winter Zeller'.split()
EMOJI = {8: ' 🎧', 52: ' 🌍', 90: ' 🚲 (she/her)'}
# group: [headline's role, ...] as people write them
JOBS = {
    'Founders and CEOs': ['Founder', 'Co-founder & CEO', 'CEO', 'Oprichter', 'Gründer', 'Fondatrice', 'Managing Director', 'Geschäftsführer'],
    'Sales': ['Head of Sales', 'Account Executive', 'Sales Director', 'Vertriebsleiter', 'Business Development Manager', 'Chief Revenue Officer'],
    'Marketing': ['Marketing Manager', 'CMO', 'Head of Growth', 'Responsable marketing', 'Content Lead'],
    'Engineering': ['Software Engineer', 'CTO', 'Engineering Manager', 'Desarrollador'],
    'Product and design': ['Product Manager', 'Product Designer', 'Head of Product'],
    'Finance': ['CFO', 'Finance Manager'], 'People and HR': ['HR Manager', 'Recruiter'], 'Consulting': ['Consultant', 'Senior Advisor']}
SHARE = dict(zip(JOBS, (75, 60, 45, 30, 25, 10, 10, 15)))  # of the 300 LinkedIn people; the other 30 write only a slogan
SLOGANS = ['Every street has a story', 'Slow travel, long lunches', 'Listening is a skill', 'Dad | Runner | Map nerd', 'Making museums less quiet']
FIRMS = ['Anchor & Oak', 'Blue Kettle', 'Cobalt Lane', 'Driftwood Digital', 'Evergreen Desk', 'Foxglove', 'Granite Peak', 'Hazel & Sons', 'Inkwell Studio', 'Juniper Post']
# name, domain, industry, country, city, people, days since the last mail with them
ORGS = [('Museum Zoutkaai', 'zoutkaai', 'Museums', 'BE', 'Ostend', 5, 8), ('Schloss Falkenau', 'falkenau', 'Museums', 'DE', 'Falkenau', 4, 12), ('Jardin des Brumes', 'jardindesbrumes', 'Parks and gardens', 'FR', 'Nantes', 4, 14),
        ('Faro Norte Tours', 'faronorte', 'Travel', 'ES', 'A Coruña', 3, 21), ('Old Mill Trail', 'oldmilltrail', 'Charities', 'GB', 'Hebden Bridge', 3, 16), ('Cantina Bellariva', 'bellariva', 'Wineries', 'IT', 'Alba', 2, 28),
        ('Aquário da Foz', 'aquariodafoz', 'Zoos and aquariums', 'PT', 'Porto', 2, 33), ('Studio Nachtegaal', 'nachtegaal', 'Sound recording', 'BE', 'Mechelen', 2, 19), ('Kartenwerk Hald', 'kartenwerkhald', 'Maps', 'DE', 'Kassel', 2, 22),
        ('Stadswandel Mirte', 'stadswandelmirte', 'Travel', 'NL', 'Deventer', 1, 31), ('Erfgoedbeurs Utrecht', 'erfgoedbeurs', 'Events', 'NL', 'Utrecht', 1, 40), ('Fonds Kleine Makers', 'kleinemakers', 'Grants', 'BE', 'Brussels', 1, 24)]
TAGGED = {'Pilot site': [5, 9, 13], 'Decision maker': [0, 5, 10, 16]}  # numbers in PEOPLE at organizations
JOB_STAGES = ['Invited', 'First walk made', 'Testing with visitors', 'Paying', 'Stopped']
PIPELINE = {  # name: (value a year, [(days ago, stage)])
    'Museum Zoutkaai': (1800, [(70, 'Invited'), (58, 'First walk made'), (40.7, 'Testing with visitors'), (3.75, 'Paying')]),
    'Schloss Falkenau': (2400, [(66, 'Invited'), (60.8, 'First walk made'), (43.7, 'Testing with visitors'), (5.9, 'First walk made'), (2.65, 'Testing with visitors')]),
    'Jardin des Brumes': (2100, [(45.8, 'Invited'), (38.7, 'First walk made'), (11.9, 'Testing with visitors')]),
    'Faro Norte Tours': (960, [(57.7, 'Invited'), (52.8, 'First walk made'), (46.8, 'Testing with visitors'), (35.9, 'Paying'), (8.6, 'Testing with visitors')]),
    'Old Mill Trail': (540, [(52.9, 'Invited'), (47.8, 'First walk made'), (34.8, 'Testing with visitors'), (18.7, 'Paying')]),
    'Cantina Bellariva': (720, [(49.8, 'Invited'), (44.7, 'First walk made'), (41.8, 'Testing with visitors'), (4.6, 'Stopped')]),
    'Aquário da Foz': (1200, [(48.9, 'Invited')]),
    'Stadswandel Mirte': (360, [(61.8, 'Invited'), (50.7, 'First walk made'), (21.8, 'Stopped'), (6.36, 'Invited')]),
    'Blackmoor Tramway': (600, [(4.8, 'Invited')]),
    'Ghost walks Kolb': (240, [(32.8, 'Invited'), (28.8, 'First walk made'), (14.7, 'Testing with visitors'), (0.03, 'Paying')]),
    'Owen’s harbour walks': (None, [(20.7, 'Invited'), (2.7, 'First walk made')])}
HOUSE_STAGES = ['Someday', 'Getting prices', 'Working on it', 'Done']
HOUSE = {'Deck planks': [(95, 'Someday'), (71, 'Getting prices'), (50, 'Working on it'), (27, 'Done')], 'Bilge pump': [(64, 'Someday'), (36, 'Working on it'), (22, 'Done')], 'Stove': [(95, 'Someday'), (17, 'Getting prices')],
         'Portholes': [(80, 'Someday'), (30, 'Getting prices'), (13, 'Working on it')], 'Bunk for the children': [(44, 'Someday')], 'Paint the hull': [(44, 'Someday')], 'Engine mounts': [(60, 'Someday'), (24, 'Getting prices')]}
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November']
SHOP = [(31, 108.50), (28, 98.00), (47, 164.50), (96, 336.00), (142, 497.00), (188, 658.00), (263, 920.50), (241, 843.50), (155, 542.50), (112, 392.00), (59, 206.50)]  # single walks sold in the app store, euros paid out
HOME = 'Robin Vale <robin.vale@vale.example>'
ASTRID, BIRCH = 'Astrid Abelard <astrid.abelard@zoutkaai.example>', 'Bruno Birch <bruno.birch@zoutkaai.example>'
FALK, GRETA = 'Fabio Falk <fabio.falk@falkenau.example>', 'Greta Grove <greta.grove@falkenau.example>'
JONAS, KATYA = 'Jonas Jansma <jonas.jansma@jardindesbrumes.example>', 'Katya Krol <katya.krol@jardindesbrumes.example>'
NOOR, OTTO = 'Noor Norden <noor.norden@faronorte.example>', 'Otto Oakes <otto.oakes@faronorte.example>'
QUENTIN, ROSA = 'Quentin Quist <quentin.quist@oldmilltrail.example>', 'Rosa Ravel <rosa.ravel@oldmilltrail.example>'
TOMASZ, CORVIN = 'Tomasz Thorn <tomasz.thorn@bellariva.example>', 'Bruno Corvin <bruno.corvin@aquariodafoz.example>'
DAAN, GROVE = 'Daan Eckhart <daan.eckhart@nachtegaal.example>', 'Fabio Grove <fabio.grove@kartenwerkhald.example>'
HUGO, KROL = 'Hugo Ivory <hugo.ivory@stadswandelmirte.example>', 'Jonas Krol <jonas.krol@kleinemakers.example>'
BETTINA, INGA = 'Bettina Kolb <bettina@geisterkolb.example>', 'Inga Firth <inga.firth@blackmoortram.example>'
PRIYA, KOBE = 'Priya Lund <priya@lantern.example>', 'Kobe Straat <kobe@lantern.example>'
VONK, BRACK, PENNARD = 'Kachelsmederij Vonk <offerte@kachelvonk.example>', 'Ofenhaus Brack <angebot@ofenhausbrack.example>', 'Pennard Boat Stoves <hello@pennardstoves.example>'
BANK = 'Havenbank <notice@havenbank.example>'
MAIL = [  # account, days ago, from, title, body
    # Museum Zoutkaai
    ('work', 39.8, ASTRID, 'Eerste indruk van de proefwandeling', 'Dag Robin, de proefwandeling staat op onze tablets. Eerlijk gezegd vinden onze gidsen de computerstem vreselijk vlak. Zo laten we dit niet aan veel bezoekers horen.'),
    ('work', 11.8, ASTRID, 'De nieuwe stem', 'Dag Robin, de opgenomen stem is een wereld van verschil! In november deden 212 bezoekers de wandeling en de helft luisterde tot het einde. Alleen missen we nog Frans voor onze Waalse gasten.'),
    ('work', 9.9, BIRCH, 'Stil in de kelderzaal', 'Hallo Robin, in de kelderzaal is er geen wifi en daar valt de wandeling stil. Kan alles vooraf op de tablets geladen worden?'),
    ('work', 8.7, BIRCH, 'Re: Stil in de kelderzaal', 'Gedaan, en het werkt nu ook in de kelder. Bedankt! Het grondplan van de kelderzaal stuur ik je uiterlijk woensdag 9 december.'),
    ('work', 3.9, ASTRID, 'We doen mee in 2027', 'Dag Robin, goed nieuws: we nemen het jaarabonnement van €1.800, vanaf 1 januari 2027. Kun je de overeenkomst voor woensdag sturen? En kan er een tweede wandeling bij voor onze lentetentoonstelling Zout en Zeil, die op 20 maart 2027 opent? Wat zou dat extra kosten?'),
    # Schloss Falkenau
    ('work', 41.8, FALK, 'Erste Runde mit Besuchern', 'Guten Tag, unsere Gäste sind begeistert: 8 von 10 würden die Tour im Schlosspark weiterempfehlen. Weiter so!'),
    ('work', 17.8, FALK, 'Der Punkt auf der Karte springt', 'Guten Tag, seit dem letzten Update springt der Punkt auf der Karte um bis zu 60 Meter. Die Gäste stehen vor der falschen Statue. So können wir die Tour nicht lange anbieten.'),
    ('work', 5.97, FALK, 'Re: Der Punkt auf der Karte springt', 'Es ist leider nicht besser geworden. Wir nehmen die Tour ab heute aus dem Programm, bis das behoben ist.'),
    ('work', 2.72, GRETA, 'Der Punkt sitzt', 'Guten Tag, wir sind heute mit Version 4.2 durch den Park gelaufen: Der Punkt sitzt, auch am Teich. Ab morgen bieten wir die Tour wieder an. Eine Frage noch: Können 30 Leute gleichzeitig starten? Im Januar kommt eine große Gruppe.'),
    # Jardin des Brumes
    ('work', 37.6, JONAS, 'Notre premier parcours', 'Bonjour Robin, le parcours est joli, mais les textes sont bien trop longs : six minutes devant les orchidées, personne ne reste. Nous ne sommes pas encore convaincus.'),
    ('work', 11.9, JONAS, 'Nettement mieux', 'Bonjour, avec des arrêts de deux minutes, c’est nettement mieux. Nous le proposons aux visiteurs depuis aujourd’hui, et les premiers retours sont bons.'),
    ('work', 6.8, KATYA, 'Prix pour deux jardins', 'Bonjour, combien coûterait une année pour nos deux jardins ? Notre conseil fixe le budget le 18 décembre.'),
    ('work', 1.9, JONAS, 'Visiteurs malvoyants', 'Bonjour Robin, une visiteuse malvoyante a adoré le parcours, mais il lui manque une description de ce qu’il y a à voir. Est-ce prévu, et pour quand ?'),
    # Faro Norte Tours
    ('work', 36.4, NOOR, 'Nos lo quedamos', 'Hola Robin, a los clientes les encanta y a nosotros también. Contratamos el plan de 960 € al año y lo pagamos por meses, 80 € cada mes.'),
    ('work', 15.3, NOOR, 'Cobro doble', 'Hola, nos habéis cobrado dos veces los 80 € de noviembre. ¿Lo podéis mirar?'),
    ('work', 12.8, NOOR, 'Re: Cobro doble', 'Ya nos ha llegado el reembolso. Gracias por la rapidez, todo arreglado.'),
    ('work', 6.7, OTTO, 'Informe de los cierres', 'Hola Robin, los cierres del sábado pasaron en tres teléfonos antiguos, todos con poca memoria. En los otros 22 fue bien. ¿Sabes cuándo estará arreglado?'),
    # Old Mill Trail
    ('work', 47.7, QUENTIN, 'Our first walk', 'Hi Robin, we made our first walk in two evenings. It is a bit fiddly on an old laptop, and I am not sure our volunteers will cope, but the sound of the water wheel is lovely.'),
    ('work', 29.8, QUENTIN, 'The price', 'Hi Robin, the volunteers got the hang of it. But €720 a year is steep for a trust that lives on cake sales. Is there anything you can do?'),
    ('work', 18.8, QUENTIN, 'Re: The price', 'That is very kind. We are in at €540 a year! Could our logo go on the start screen?'),
    ('work', 4.9, ROSA, 'Codes for the signposts', 'Hello, where do I find the QR codes for our signposts? The signs go to the printer on 17 December.'),
    # Cantina Bellariva
    ('work', 41.7, TOMASZ, 'Che bella idea', 'Ciao Robin, la passeggiata tra le vigne è pronta. Bellissima idea, i primi ospiti si sono divertiti!'),
    ('work', 24.6, TOMASZ, 'Pochi ospiti', 'Ciao, in tre settimane solo nove ospiti hanno fatto la passeggiata. Con la pioggia nessuno esce.'),
    ('work', 4.9, TOMASZ, 'Ci fermiamo', 'Ciao Robin, abbiamo deciso di fermarci: d’inverno è troppo tranquillo per 720 € all’anno. Il prodotto ci piace, riscrivici in primavera. Potete cancellare le nostre registrazioni?'),
    # other testers and people who want to try
    ('work', 23.9, CORVIN, 'Re: Convite para experimentar o Lantern', 'Olá Robin, parece interessante! Estamos em obras até 7 de dezembro. Fala comigo depois disso, por favor.'),
    ('work', 50.8, HUGO, 'Mijn eerste wandeling', 'Hoi Robin, leuk spul! Mijn eerste wandeling door Deventer staat erop.'),
    ('work', 21.9, HUGO, 'Ik stop ermee', 'Hoi Robin, ik stop ermee. Zonder bereik in de steegjes werkt de kaart niet, en mijn wandelaars pakken dan toch hun papieren plattegrond.'),
    ('work', 28.7, BETTINA, 'Mein Geisterrundgang', 'Hallo Robin, mein erster Rundgang ist fertig. Die Idee ist toll, aber draußen im Wind ist der Ton viel zu leise. So gruselt sich keiner.'),
    ('work', 14.8, BETTINA, 'Re: Mein Geisterrundgang', 'Mit dem neuen Regler ist es laut genug. Heute hatte ich die erste Gruppe damit, zwei haben geschrien!'),
    ('work', 0.8, INGA, 'Which tablets?', 'Hi Robin, thanks for letting us in. Which tablets do you recommend for a moving tram? We have €600 and must order by Wednesday 16 December.'),
    ('work', 8.8, 'Lotte Brandis <lotte.brandis@tierpark-ahorn.example>', 'Hörrundgang im Tierpark', 'Guten Tag, wir möchten einen Hörrundgang für Kinder machen. Können wir Lantern einen Monat lang testen, und was kostet es danach?'),
    ('work', 19.9, 'Pep Marsal <pep.marsal@post.example>', '¿Funciona en catalán?', 'Hola, soy guía en Girona. ¿Se puede hacer un paseo en catalán y en español a la vez?'),
    # the grant
    ('work', 12.9, KROL, 'Uitnodiging voor een gesprek', 'Beste Robin, uw aanvraag van €18.000 voor Franse en Spaanse stemmen is door de eerste ronde. We nodigen u uit voor een gesprek op vrijdag 18 december om 13.30 uur, 45 minuten, met een jury van drie. Breng een begroting voor 2027 mee en cijfers over uw gebruikers. Het is een videogesprek, de link volgt nog.'),
    ('work', 3.8, KROL, 'Re: Uitnodiging voor een gesprek', 'Beste Robin, de jury leest de begroting graag vooraf. Kunt u ze ons al ten laatste donderdag 17 december om 12 uur bezorgen? Er zijn nog zes kandidaten voor drie subsidies. De beslissing valt op 15 januari 2027.'),
    ('work', 10.8, 'Fonds Kleine Uitgevers <nieuws@kleineuitgevers.example>', 'Nieuwe ronde voor uitgevers', 'Geeft u boeken uit? Vraag voor 31 januari 2027 tot €10.000 aan.'),
    # voices, maps, the team
    ('work', 8.4, DAAN, 'Franse stem', 'Dag Robin, voor het Frans stel ik Luc voor. Een opnamedag kost €640. Op vrijdag 8 januari om 10 uur is de studio vrij. Ik stuur je voor 11 december drie stemproeven.'),
    ('work', 2.9, DAAN, 'Re: Franse stem', 'Dag Robin, Luc kan op 8 januari toch niet. Past dinsdag 12 januari om 10 uur ook voor jou?'),
    ('work', 15.6, GROVE, 'Höhendaten', 'Hallo Robin, wir haben den Fehler gefunden: Die Höhendaten für Falkenau waren falsch. Bis zum 10. Dezember liefern wir die neuen.'),
    ('work', 4.7, GROVE, 'Re: Höhendaten', 'Hallo Robin, die neuen Daten sind geliefert. Die Abweichung liegt jetzt unter fünf Metern. Die Rechnung über 310,00 € ist bis zum 28. Dezember 2026 fällig.'),
    ('work', 3.0, PRIYA, 'Version 4.2 is out', 'The new map data is in 4.2 and on all phones since this morning. Next is the memory problem on old phones.'),
    ('work', 0.04, PRIYA, 'Go for 4.3?', 'Version 4.3 is ready: it fixes the crashes on phones with little memory. Can you say go before noon? Then it is out on Wednesday.'),
    ('work', 6.9, KOBE, 'French texts', 'The French texts for Zoutkaai are translated, 18 stops. We only need the voice.'),
    # money at work
    ('work', 35.8, BANK, 'Money in', '€80.00 from Faro Norte Tours. Reference: November.'),
    ('work', 16.4, BANK, 'Money in', '€80.00 from Faro Norte Tours. Reference: November.'),
    ('work', 14.5, BANK, 'Money out', '€80.00 to Faro Norte Tours. Reference: refund.'),
    ('work', 16.8, BANK, 'Money in', '€540.00 from Old Mill Trail. Reference: one year.'),
    ('work', 9.6, 'Wolkenrek Hosting <facturen@wolkenrek.example>', 'Factuur december', 'Uw factuur voor december bedraagt €127,40. We innen het bedrag automatisch op 18 december 2026.'),
    ('work', 12.7, 'Cijferhuis Mol <kantoor@cijferhuismol.example>', 'Factuur boekhouding', 'Beste Robin, onze factuur voor het vierde kwartaal is €385,00, te betalen voor 24 december 2026.'),
    ('work', 5.6, 'Assurances Tilleul <contrats@assurancestilleul.example>', 'Votre assurance professionnelle', 'La prime 2027 de votre assurance professionnelle est de 468,00 €, à régler avant le 10 janvier 2027.'),
    # the fair in Utrecht on 9 and 10 February
    ('work', 20.8, 'Erfgoedbeurs Utrecht <stands@erfgoedbeurs.example>', 'Uw stand op de Erfgoedbeurs', 'Uw stand 27 op dinsdag 9 en woensdag 10 februari 2027 is gereserveerd. De kosten zijn €690,00, te betalen voor 20 december 2026.'),
    ('work', 18.4, 'Hotel De Gouden Gans <receptie@goudengans.example>', 'Uw kamer in Utrecht', 'Twee nachten, van 8 tot 10 februari 2027, voor €238,00. U betaalt in het hotel. Kosteloos annuleren kan tot 1 februari.'),
    ('work', 7.8, 'Museumnacht Utrecht <hallo@museumnachtutrecht.example>', 'Tickets voor de Museumnacht', 'Op 13 maart 2027 zijn alle musea open tot 2 uur. Tickets vanaf €24.'),
    ('work', 6.4, 'Pixel Harbour <deals@pixelharbour.example>', 'Your app in 40 languages', 'Computer voices from €9 a month. Start today and save half.'),
    ('work', 9.2, 'Walk & Talk Weekly <news@walkandtalk.example>', 'Sound walks in 2027', 'Shorter stops, real voices and no sign-up. That is what visitors ask for, says our survey among 1,100 people.'),
    ('work', 2.4, 'Wandelo <hello@wandelo.example>', 'Switch to Wandelo and get three months free', 'Moving your walks over takes ten minutes. Offer ends on 31 December.'),
    # the stove for the boat
    ('home', 16.4, VONK, 'Offerte bootkachel', 'Dag Robin, een kachel van 4 kW voor je boot kost €1.480,00 inclusief btw en rookkanaal. De plaatsing zit er niet in. We leveren in drie weken.'),
    ('home', 14.6, BRACK, 'Angebot für Ihren Bootsofen', 'Guten Tag, der Ofen mit 5 kW kostet 1.190,00 € inklusive Mehrwertsteuer. Dazu kommen das Rauchrohr für 165,00 € und der Einbau für 320,00 €. Die Lieferung dauert sechs Wochen.'),
    ('home', 12.6, PENNARD, 'Your stove quote', 'Hi Robin, our 4.5 kW stove is €1,725.00 including VAT, flue and fitting. We can fit it in one day, any day from 1 February 2027. This price holds until 21 December.'),
    ('home', 5.7, VONK, 'Re: Offerte bootkachel', 'Dag Robin, de plaatsing kost €350,00 extra. We hebben daar pas in maart tijd voor.'),
    ('home', 2.8, BRACK, 'Re: Angebot für Ihren Bootsofen', 'Guten Tag, leider haben wir gerade Lieferprobleme: Es dauert nun zehn Wochen statt sechs. Der Preis bleibt gleich.'),
    ('home', 8.1, 'Haard & Huis <actie@haardenhuis.example>', 'Houtkachels voor je woonkamer', 'Winteractie: kachels voor in huis vanaf €899. Alleen deze maand.'),
    # the rest of the boat
    ('home', 29.6, 'Houthandel Eikels <verkoop@houthandeleikels.example>', 'Betaling dekplanken', 'We hebben je betaling van €874,00 voor de dekplanken ontvangen.'),
    ('home', 23.4, 'Scheepsshop Anker <winkel@scheepsanker.example>', 'Je bilgepomp', 'Je hebt €129,95 betaald voor de bilgepomp. Bedankt!'),
    ('home', 13.7, 'Hublots Garnier <atelier@hublotsgarnier.example>', 'Vos six hublots', 'Nous avons bien reçu votre acompte de 300,00 €. Le solde de 540,00 € est à payer à la livraison, le 22 janvier 2027.'),
    ('home', 10.4, 'Jachthaven De Meerkoet <haven@meerkoet.example>', 'Winterligplaats', 'De winterligplaats voor de Wilhelmina kost €415,00. Graag betalen voor 31 december 2026.'),
    # a week in Porto, 13 to 20 February
    ('home', 18.6, 'Alvorada Air <reservas@alvoradaair.example>', 'Os seus bilhetes para o Porto', 'Quatro bilhetes Bruxelas–Porto: ida a 13 de fevereiro de 2027 às 10:40, volta a 20 de fevereiro às 17:25. Pago: 612,40 €.'),
    ('home', 17.6, 'Casa Azulejo <ola@casaazulejo.example>', 'A sua reserva no Porto', 'Sete noites, de 13 a 20 de fevereiro de 2027, por 742,00 €. Recebemos o sinal de 200,00 €.'),
    ('home', 9.5, 'Casa Azulejo <ola@casaazulejo.example>', 'Re: A sua reserva no Porto', 'Lamentamos, mas vamos ter obras em fevereiro e temos de cancelar a sua reserva. Já devolvemos os 200,00 €.'),
    ('home', 7.9, 'Ribeira Rooms <stay@ribeirarooms.example>', 'Your flat in Porto', 'Your flat is booked for seven nights, 13 to 20 February 2027. The price is €815.00, to be paid by 15 January 2027. You can cancel for free until 30 January.'),
    ('home', 6.7, 'Hondenhotel De Kwispel <balie@dekwispel.example>', 'Plaats voor Moppie', 'Dag Robin, van 13 tot 20 februari 2027 is er nog plaats voor Moppie, voor €22 per nacht. Zal ik haar inschrijven? Laat het me weten voor 19 december.'),
    ('home', 4.4, 'Comboios do Vale <bilhetes@comboiosdovale.example>', 'Comboio panorâmico', 'Quatro bilhetes para o comboio panorâmico do vale, a 17 de fevereiro de 2027 às 9:15. Pago: 68,00 €.'),
    ('home', 5.2, 'Porto & Co <winkel@portoenco.example>', 'Porto voor de feestdagen', 'Zes flessen port voor €59, gratis geleverd voor Kerstmis.'),
    # Moppie the dog
    ('home', 210, 'Dierenarts Snoet <praktijk@snoet.example>', 'Rekening Moppie', 'De jaarlijkse inenting van Moppie: €68,00. Betaald, bedankt.'),
    ('home', 12.3, 'Dierenarts Snoet <praktijk@snoet.example>', 'Rekening Moppie', 'Onderzoek van de tand van Moppie: €54,50. Betaald, bedankt.'),
    ('home', 11.4, 'Dierenarts Snoet <praktijk@snoet.example>', 'Operatie van Moppie', 'We trekken de tand van Moppie op dinsdag 22 december om 8.30 uur. Dat kost ongeveer €420. Ze mag vanaf maandagavond niet meer eten.'),
    ('home', 7.1, 'Pfotenschutz <service@pfotenschutz.example>', 'Ihre Hundeversicherung', 'Wir übernehmen 60 Prozent der Zahnoperation von Moppie, höchstens 300 €. Bitte schicken Sie uns danach die Rechnung.'),
    # Mum's move on Saturday 23 January
    ('home', 27.5, 'Residentie De Linde <onthaal@residentiedelinde.example>', 'De flat van je moeder', 'Je moeder krijgt de sleutel van flat 12 op vrijdag 22 januari 2027. Verhuizen kan op zaterdag 23 januari tussen 9 en 16 uur, dan is de lift voor jullie.'),
    ('home', 6.2, 'Busje Komt <verhuur@busjekomt.example>', 'Prijs voor een verhuisbusje', 'Een busje van 12 m³ kost €89,00 voor zaterdag 23 januari 2027, met 100 km inbegrepen. Er is er nog één vrij, reserveren kan online.'),
    ('home', 3.8, 'Residentie De Linde <onthaal@residentiedelinde.example>', 'Re: De flat van je moeder', 'De lift is die dag vrij van 9 tot 14 uur, niet tot 16 uur zoals eerder gezegd. Excuses!'),
    ('home', 5.9, 'Umzug Blitzschnell <angebot@umzugblitzschnell.example>', 'Umziehen ohne Stress', 'Zwei Leute und ein Wagen ab 79 € pro Stunde.'),
    # the children, Fien and Stan
    ('home', 5.7, 'Karlien Smet <karlien.smet@dezonnebloem.example>', 'Oudergesprek Stan', 'Dag Robin, past donderdag 17 december om 17 uur of om 17.30 uur voor het oudergesprek over Stan? Laat je me weten welk uur je kiest?'),
    ('home', 9.7, 'Zwemclub De Otters <info@deotters.example>', 'Zwemwedstrijd Fien', 'Fien zwemt op zaterdag 19 december twee keer: 50 meter rugslag om 14.20 uur en 100 meter vrij om 15.10 uur.'),
    ('home', 13.6, 'Optiek Helder <winkel@optiekhelder.example>', 'De bril van Stan', 'De bril van Stan is klaar. Er is nog €145,00 te betalen als je ze komt halen.'),
    ('home', 6.9, 'Scouts Sint-Joris <leiding@scoutssintjoris.example>', 'Winterkamp', 'Het winterkamp is van 27 tot 30 december 2026 en kost €85,00 per kind. Betaal voor 20 december.'),
    # house and other things
    ('home', 11.7, 'Waterland <facturen@waterland.example>', 'Je waterfactuur', 'Je waterfactuur bedraagt €96,30. We halen het bedrag op 28 december 2026 van je rekening.'),
    ('home', 8.3, 'Énergie Mistral <factures@energiemistral.example>', 'Votre décompte annuel', 'Bonne nouvelle : vous avez trop payé cette année. Nous vous remboursons 172,45 € en janvier 2027.'),
    ('home', 4.1, 'Coro Mezzavoce <segreteria@mezzavoce.example>', 'Concerto di Natale', 'Il nostro concerto è domenica 20 dicembre alle 17. Vestiti di nero, ritrovo alle 16. Porta lo spartito nuovo!'),
    ('home', 2.6, 'Librería Marea <pedidos@libreriamarea.example>', 'Tu pedido está en camino', 'Los tres libros llegan el 16 de diciembre. Total pagado: 47,80 €.'),
    ('home', 15.8, 'Kino Lichtblick <abo@kinolichtblick.example>', 'Ihr Abo endet', 'Ihr Kinoabo endet am 31. Dezember 2026. Ein neues Jahr kostet 99,00 €.')]
SENT = [  # account, days ago, to, title, body: what Robin wrote. "Re: " goes on with the thread of that title
    ('work', 38.9, ASTRID, 'Re: Eerste indruk van de proefwandeling', 'Dag Astrid, dat snap ik. We laten de teksten opnieuw inspreken door een echte stem, bij Studio Nachtegaal. Eind november hoor je het verschil.'),
    ('work', 10.9, ASTRID, 'Re: De nieuwe stem', 'Dag Astrid, wat fijn! De Franse versie nemen we in januari op. Je hebt ze voor 29 januari.'),
    ('work', 3.7, ASTRID, 'Re: We doen mee in 2027', 'Dag Astrid, geweldig nieuws! De overeenkomst krijg je voor woensdag. Over de lentetentoonstelling kom ik nog bij je terug.'),
    ('work', 9.6, BIRCH, 'Re: Stil in de kelderzaal', 'Hallo Bruno, ja: kies bij Instellingen voor Vooraf laden. Stuur je me ook het grondplan van de kelderzaal?'),
    ('work', 16.9, FALK, 'Re: Der Punkt auf der Karte springt', 'Guten Tag Herr Falk, das tut mir leid. Wir suchen den Fehler gerade mit Kartenwerk Hald, unserem Kartenlieferanten.'),
    ('work', 2.95, FALK, 'Version 4.2 für den Schlosspark', 'Guten Tag Herr Falk, die Karte ist repariert, mit Version 4.2. Können Sie heute noch einmal durch den Park gehen? Die Liste der Änderungen schicke ich Ihnen heute noch.'),
    ('work', 36.7, JONAS, 'Re: Notre premier parcours', 'Bonjour Jonas, vous avez raison. Deux minutes par arrêt, c’est l’idéal. Je vous envoie un modèle avant le 11 novembre.'),
    ('work', 33.7, JONAS, 'Modèle pour des textes courts', 'Bonjour Jonas, voici le modèle promis, pour des arrêts de deux minutes.'),
    ('work', 14.6, NOOR, 'Re: Cobro doble', 'Hola Noor, tienes razón, perdona. Hoy os devolvemos los 80 €.'),
    ('work', 5.7, OTTO, 'Re: Informe de los cierres', 'Hola Otto, muchas gracias. Falla cuando queda poca memoria. La corrección sale el miércoles 16 de diciembre. ¿La probáis en los tres teléfonos antes de nuestra reunión del jueves?'),
    ('work', 28.9, QUENTIN, 'Re: The price', 'Hi Quentin, for charities we can do €540 a year. Would that work?'),
    ('work', 18.6, QUENTIN, 'Re: The price', 'Wonderful, welcome! Your logo will be on the start screen by 8 December.'),
    ('work', 3.6, ROSA, 'Your 14 signposts', 'Hi Rosa, all 14 QR codes are attached, ready to print. You can also find them under Share, then Print.'),
    ('work', 23.7, TOMASZ, 'Re: Pochi ospiti', 'Ciao Tomasz, capisco. Forse aiuta un percorso più breve, dentro la cantina?'),
    ('work', 4.65, TOMASZ, 'Re: Ci fermiamo', 'Ciao Tomasz, peccato, ma capisco. Le registrazioni sono cancellate. Ti riscrivo all’inizio di aprile!'),
    ('work', 49, CORVIN, 'Convite para experimentar o Lantern', 'Olá Bruno, foi um prazer conhecê-lo. Quer experimentar o Lantern no aquário, sem custos?'),
    ('work', 27.8, BETTINA, 'Re: Mein Geisterrundgang', 'Hallo Bettina, danke! Seit heute gibt es einen Regler für draußen, bis zu doppelt so laut. Probier mal!'),
    ('work', 2.5, 'Owen Treadwell <owen@harbourowen.example>', 'Selling your walk', 'Hi Owen, answering your question here because it is a bit longer. Yes, you can charge for your walk: set a price under Shop. We keep 15 percent, the rest is yours.'),
    ('work', 35, KROL, 'Aanvraag Lantern', 'Beste, hierbij onze aanvraag: €18.000 om wandelingen in het Frans en het Spaans te laten inspreken door echte stemmen.'),
    ('work', 12.6, KROL, 'Re: Uitnodiging voor een gesprek', 'Beste Jonas, dank u, ik ben er graag bij. Ik breng de begroting en de cijfers mee.'),
    ('work', 7.9, DAAN, 'Re: Franse stem', 'Dag Daan, prima, we leggen 8 januari vast. Ik kijk uit naar de stemproeven.'),
    ('home', 10.5, VONK, 'Re: Offerte bootkachel', 'Dag, bedankt voor de offerte. Wat kost de plaatsing, en wanneer kan dat?')]
CHATS = [  # name, days ago, text, whether Robin wrote it
    # testers and customers
    ('Fabio Falk', 1.6, 'Guten Abend, hier Fabio Falk aus Falkenau. Bringen Sie zum Gespräch am Dienstag bitte den Preis für zwei Standorte mit? Park und Schlossmuseum', False),
    ('Katya Krol', 3.95, 'Bonjour Katya, pour vos deux jardins, ce serait 2 100 € par an, tout compris', True), ('Katya Krol', 3.9, 'Merci ! Je le propose au conseil et je vous dis le 18 ce qu’ils ont décidé', False),
    ('Noor Norden', 8.8, 'Robin, la app se ha cerrado tres veces hoy con un grupo de 25 personas. Hemos quedado fatal. Volvemos a la fase de prueba y no pagamos diciembre hasta que funcione', False),
    ('Noor Norden', 8.5, 'Qué desastre, lo siento mucho Noor. Lo miramos ya. ¿Lo hablamos el jueves 17?', True), ('Noor Norden', 8.4, 'Vale, el jueves 17 a las 15. Pero necesito algo que funcione antes de Navidad', False),
    ('Quentin Quist', 1.95, '340 people walked the trail in the first three weeks! Honestly the best thing we bought this year. Happy to say so on your website', False),
    ('Quentin Quist', 1.75, 'That makes my weekend! Yes please, two sentences would be perfect', True), ('Quentin Quist', 1.7, 'You will have them by Friday', False),
    ('Bettina Kolb', 0.6, 'Robin, ich bin dabei! Das kleine Paket für 240 € im Jahr bitte 👻', False), ('Bettina Kolb', 0.05, 'Super, danke Bettina! Die Rechnung kommt heute noch', True),
    ('Owen Treadwell', 20.8, 'Hi Owen, here is your invitation to try Lantern for your harbour walks', True), ('Owen Treadwell', 12.4, 'Not had a minute, sorry. And honestly I doubt an app can tell my jokes', False),
    ('Owen Treadwell', 2.8, 'Right, first walk made. 9 stops, took me an hour. Adding photos is clunky but I am impressed! Can I charge people for it?', False),
    # Mum's move
    ('Rita Vale', 12.5, 'Ik kom de 23e helpen met mama’s verhuis, en Tom ook. Heb jij al een busje?', False), ('Rita Vale', 9.4, 'Nog niet, maar ik regel er één voor zondag 20 december', True),
    ('Dolf Vale', 11.6, 'Voor mama’s verhuis mag je mijn aanhangwagen lenen. Zelf kan ik er pas vanaf 13 uur zijn', False), ('Dolf Vale', 11.5, 'Super, dat helpt!', True), ('Dolf Vale', 1.4, 'Hoe laat beginnen we eigenlijk de 23e?', False),
    ('Yara Benali', 10.6, 'Happy to help your mum move on the 23rd! I’ll bring soup', False), ('Yara Benali', 2.4, 'So sorry, I have to work on 23 January after all. I can still drop off the soup on Friday evening', False), ('Yara Benali', 2.38, 'No worries at all, soup is perfect ❤️', True),
    ('Nuno Prado', 8.6, 'Claro que ajudo a tua mãe no dia 23! Levo o meu irmão', False), ('Nuno Prado', 8.5, 'Obrigado, és o maior!', True),
    ('Giulia Sarti', 7.6, 'Il 23 gennaio sono a Torino, mi dispiace! Un bacio alla mamma', False), ('Marek Zelny', 5.6, 'Ich helfe am 23. gern beim Umzug, aber nur bis Mittag', False), ('Marek Zelny', 5.5, 'Perfekt, danke!', True),
    ('Ilse Dhont', 4.6, 'Ik weet nog niet of ik de 23e kan, dat hoor je na nieuwjaar', False), ('Sofie Maas', 6.6, 'Wij verhuizen zelf op 30 januari, kom je ons helpen? 😅', False), ('Sofie Maas', 6.5, 'Ja hoor, ik kom na de middag', True),
    # waffles of the scouts
    ('Hanne Poel', 11.8, 'Hoeveel dozen wafels heb jij verkocht voor de scouts? Geef je me het totaal ten laatste vrijdag 18 december? €8 per doos', False), ('Hanne Poel', 11.7, 'Doe ik! Voor onszelf reken ik er ook drie', True),
    # home and friends
    ('Wim Okkerse', 3.4, 'Do we rent a car in Porto or is the metro enough?', False), ('Wim Okkerse', 0.9, 'I’ll do the shopping today, we need dog food too', False), ('Wim Okkerse', 0.85, 'Great, and milk please', True),
    ('Tine Bracke', 7.4, 'Zwem je donderdag mee? 19 uur aan het zwembad', False), ('Tine Bracke', 7.3, 'Ja, tot donderdag!', True), ('Mum', 1.9, 'Kom je zondag koffie drinken?', False), ('Mum', 1.85, 'Zeker, om 15 uur!', True),
    ('Pablo Ferrer', 26, 'La barca está preciosa con la cubierta nueva', False)]
LINKED = [  # name, headline, days ago, text, whether Robin wrote it
    ('Hugo Ivory', 'Stadsgids in Deventer', 6.5, 'Hoi Robin, ik zag je bericht dat de kaarten nu ook zonder bereik werken. Dan wil ik het toch nog eens proberen. Kun je mijn account weer openzetten?', False),
    ('Hugo Ivory', None, 6.4, 'Hoi Hugo, met plezier! Je account staat weer open, tot 31 januari. Met welke wandeling wil je beginnen?', True), ('Hugo Ivory', 'Stadsgids in Deventer', 5.8, 'Dank je! Dat laat ik je nog weten', False),
    ('Inga Firth', 'Volunteer manager, Blackmoor Tramway', 4.95, 'Hi Robin, a colleague at Old Mill Trail raves about your app. Could we try it on our heritage trams?', False), ('Inga Firth', None, 4.85, 'Hi Inga, love that. Your invitation is in your mailbox, it is free until the end of February.', True),
    ('Delphine Aubry', 'Rédactrice, Le Promeneur', 5.7, 'Bonjour Robin, je prépare un article sur les balades sonores. Auriez-vous vingt minutes pour une interview avant le 6 janvier ?', False),
    ('Matteo Riva', 'We fill your sales pipeline', 9.3, 'Ciao Robin, posso portarti 30 appuntamenti al mese. Quando ci sentiamo?', False),
    ('Clara Nogueira', 'Estudante de som', 16.2, 'Olá Robin, aceitam estágios na primavera de 2027?', False), ('Clara Nogueira', None, 15.7, 'Olá Clara, em 2027 infelizmente não. Boa sorte!', True),
    ('Arne Voss', 'Tour guide in Bremen', 27, 'Great talk about sound walks last week!', False)]
WISHES = [('whatsapp', 16, True), ('linkedin', 4, False), ('home', 6, True)]  # who wants waffles, sold for the scouts: channel, how many, whether half of them heard back
ANSWERS = ['Two boxes of waffles for us please! 🧇', 'Voor ons graag drie dozen wafels', 'Eine Schachtel Waffeln, bitte', 'Pas de gaufres pour nous cette année, désolé', '¡Dos cajas de gofres, por favor!',
           'One box of waffles for me and one for my mother please', 'Una scatola di cialde, grazie', 'Este ano não quero waffles, obrigado', 'Waffles? Let me ask at home first']
CHANGED = {3: 'Finalement, une boîte de gaufres, s’il vous plaît !', 8: 'They all said yes: four boxes of waffles for us!', 10: 'Toch maar twee dozen wafels in plaats van drie, sorry'}  # number of the answer: what they wrote four days later
PROMISES = [  # direction, who, what, due in days, status, made days ago
    ('mine', 'Astrid Abelard', 'send the agreement for 2027', 2, 'open', 3.7), ('mine', 'Astrid Abelard', 'deliver the French version of the walk', 46, 'open', 10.9), ('mine', 'Otto Oakes', 'release the fix for the crashes', 2, 'open', 5.7),
    ('mine', 'Jonas Krol', 'bring the 2027 budget and the user numbers', 4, 'open', 12.6), ('mine', 'Fabio Falk', 'send the list of changes in version 4.2', -3, 'open', 2.95), ('mine', 'Bettina Kolb', 'send the invoice', 0, 'open', 0.05),
    ('mine', 'Quentin Quist', 'put their logo on the start screen', -6, 'open', 18.6), ('mine', 'Jonas Jansma', 'send a template for short texts', -33, 'kept', 36.7), ('mine', 'Rita Vale', 'find a van for Mum’s move', 6, 'open', 9.4),
    ('mine', 'Hanne Poel', 'pass on the total of the waffles', 4, 'open', 11.7), ('mine', 'Tomasz Thorn', 'write again in spring', 108, 'open', 4.65),
    ('theirs', 'Quentin Quist', 'send two sentences for the website', 4, 'open', 1.7), ('theirs', 'Katya Krol', 'say what the board decided', 4, 'open', 3.9), ('theirs', 'Fabio Grove', 'deliver the new height data', -4, 'kept', 15.6),
    ('theirs', 'Bruno Birch', 'send the floor plan of the cellar', -5, 'open', 8.7), ('theirs', 'Daan Eckhart', 'send three voice samples', -3, 'open', 8.4), ('theirs', 'Hugo Ivory', 'say which walk to start with', None, 'open', 5.8),
    ('theirs', 'Ilse Dhont', 'say whether they can help on 23 January', 21, 'open', 4.6)]
DOCS = [('Tester survey November', 'Kobe Straat', 12.8), ('Map drift report Falkenau', 'Priya Lund', 4.4), ('Price sheet for two sites', 'Kobe Straat', 5.5), ('Budget 2027 draft', 'Kobe Straat', 3.7), ('Agreement Zoutkaai draft', 'Kobe Straat', 1.8),
        ('Crash log 5 December', 'Priya Lund', 7.7), ('Packing list Porto', 'Wim Okkerse', 6.1), ('Spring exhibition Zout en Zeil', 'Astrid Abelard', 3.85), ('Brand colours', 'Kobe Straat', 47)]
ABOUT = {'Work out the price for two sites': 'Fabio Falk', 'Finish the budget for the fund': 'Jonas Krol', 'Check the agreement for Zoutkaai': 'Astrid Abelard', 'Choose the stove for the boat': 'Pennard Boat Stoves', 'Ask the Porto aquarium again': 'Bruno Corvin',
         'Pay the winter mooring': 'Jachthaven De Meerkoet', 'Test 4.3 on an old phone': 'Otto Oakes', 'Make a page for charities': 'Quentin Quist'}  # the open to-dos: whom they came from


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
    return {who[0]: ((12, 17 + n * 4) if n < 3 else (1, 5 + (n - 3) * 6) if n < 8 else (12, 9) if n == 8 else (12, 14) if n == 11 else (3 + n % 8, 2 + n)) for n, who in enumerate(at_orgs()[:24])}


def wishes():
    names, out, n = people()[400:440], [], 0
    for channel, many, thanked in WISHES:
        for i in range(many):
            out.append((channel, names[n], thanked and i % 2 == 0))
            n += 1
    return out


def events():
    out = []

    def add(account, kind, at, title, body, **metadata):
        out.append(dict(account_id=account, source_id=f's{len(out)}', kind=kind, occurred_at=at.astimezone(dt.timezone.utc).isoformat(), title=title, body=body, deleted=False, reviewed=True, metadata=metadata))

    def mail(account, at, sender, title, body, mine=False, thread=None, to=None):
        add(account, 'gmail.message', at, title, body, **{'from': (HOME if account == 'home' else OWNER) if mine else sender, 'to': sender if mine else to or (HOME if account == 'home' else OWNER), 'thread_id': thread or f't{len(out)}', 'labels': ['SENT' if mine else 'INBOX'], 'message-id': f'<{len(out)}@x.example>'})

    def linked(n, at, name, body, headline=None, mine=False):
        add('linkedin', 'linkedin.message', at, name, body, conversation_id=f'c{n}', chat_name=name, **{'from': OWNER.split(' <')[0] if mine else name, 'from_me': mine, **({'headline': headline} if headline else {})})

    def chat(n, at, name, body, mine=False):
        number = f'3247000{n:04d}@s.whatsapp.net'
        add('whatsapp', 'whatsapp.message', at, name, body, chat_id=number, chat_name=name, chat_kind='dm', from_me=mine, sender_id=None if mine else number, **{'from': 'Robin Vale' if mine else name})
    for n, (name, headline, _, _, _, back) in enumerate(linkedin()):
        linked(n, day(back), name, 'Good to connect.' if n % 2 else 'Thanks for the note, let’s talk soon.', headline)
    for n, (name, domain, back) in enumerate(at_orgs()):
        address = f'{name} <{name.split()[0].lower()}.{name.split()[1].lower()}@{domain}.example>'
        for late in (back + 9, back + 3, back):
            mail('work', day(late), address, 'Privacy text', {back + 9: 'Could you send us your new privacy text?', back + 3: 'Here it is, attached.', back: 'Got it, thank you.'}[late], mine=late == back + 3, thread=f'org{n}')
    threads = {}  # (address, title without Re:) -> thread
    for account, back, who, title, body, mine in sorted([(*m, False) for m in MAIL] + [(*m, True) for m in SENT], key=lambda m: -m[1]):
        thread = threads.setdefault((who, title.removeprefix('Re: ')), f'm{len(threads)}') if title.startswith('Re: ') or mine else threads.setdefault((who, title, back), f'm{len(threads)}')
        threads[who, title.removeprefix('Re: ')] = thread
        mail(account, day(back), who, title, body, mine=mine, thread=thread)
    for month, (pieces, euro) in enumerate(SHOP, 1):
        mail('work', dt.datetime(2026, month + 1, 1, 9, tzinfo=dt.timezone.utc), 'Pocket Store <payouts@pocketstore.example>', f'Your walks in {MONTHS[month - 1]}', f'People bought {pieces} single walks in {MONTHS[month - 1]} 2026. We paid out €{euro:,.2f} to your account.')
    numbers = {name: 500 + n for n, name in enumerate(dict.fromkeys(c[0] for c in CHATS))}
    for n, (name, back, words, mine) in enumerate(CHATS):
        chat(numbers[name], day(back) + dt.timedelta(seconds=n), name, words, mine=mine)
    talks = {name: 2000 + n for n, name in enumerate(dict.fromkeys(c[0] for c in LINKED))}
    for name, headline, back, words, mine in LINKED:
        linked(talks[name], day(back), name, words, headline, mine=mine)
    for n, (channel, name, thanked) in enumerate(wishes()):
        at, words = dt.datetime(2026, 12, 3, 8, tzinfo=dt.timezone.utc) + dt.timedelta(minutes=17 * n), ANSWERS[n % len(ANSWERS)]
        if channel == 'whatsapp':
            chat(n, at, name, words)
            thanked and chat(n, at + dt.timedelta(hours=2), name, 'Noted, thank you!', mine=True)
            n in CHANGED and chat(n, at + dt.timedelta(days=4), name, CHANGED[n])
        elif channel == 'linkedin':
            linked(1000 + n, at, name, words, 'Consultant')
        else:
            address = f'{name} <{name.replace(" ", ".").lower()}@post.example>'
            mail('home', at, address, 'Waffles for the scouts', words, thread=f'waffles{n}')
            thanked and mail('home', at + dt.timedelta(hours=3), address, 'Re: Waffles for the scouts', 'Noted, thank you!', mine=True, thread=f'waffles{n}')
    for start, hours, title, who in meetings():
        add('cal', 'calendar.event', start, title, '', end_at=(start + dt.timedelta(hours=hours)).astimezone(dt.timezone.utc).isoformat(), status='confirmed',
            attendees=[dict(email='robin@lantern.example', self=True, responseStatus='accepted'), *(dict(email=a, displayName=n, responseStatus='accepted') for n, a in who)] if who else [])
    for title, who, back in DOCS:
        add('docs', 'docs.shared', day(back), title, f'{who} shared {title} with you.', file_id=f'f{DOCS.index((title, who, back))}', from_name=who, **{'from': next((m[2] for m in MAIL if m[2].startswith(who)), f'{who} <{who.replace(" ", ".").lower()}@post.example>')})
    for back in range(1, 121):  # the last three days are the last finished one again: the service has not measured them yet
        n = max(back, 4)
        add('rank', 'rankshift.day', dt.datetime.combine(day(back).date(), dt.time(), dt.timezone.utc), f'Lantern AI visibility, {day(back).date()}',
            f'Visibility: {27 - n / 8 + n % 3 / 2:.1f}%\nShare of voice: {12 - n / 40 + n % 4 / 2:.1f}%\nBy AI model: Alpha {31 - n / 7:.1f}%, Beta {19 + n % 3:.1f}%\nCompetitors: Wandelo {33 - n / 25:.1f}%, Guidepost {14 + n / 10:.1f}%', brand='Lantern', day=str(day(back).date()))
    return out


def meetings():
    """[(start, hours, title, [(name, address)])]: eight weeks back, two ahead, and a few single ones."""
    out, zone = [], zoneinfo.ZoneInfo(ZONE)
    monday = dt.datetime.fromisoformat(NOW).date()
    team = [('Priya Lund', 'priya@lantern.example'), ('Kobe Straat', 'kobe@lantern.example')]
    who = {d: [(n, f'{n.split()[0].lower()}.{n.split()[1].lower()}@{d}.example') for n, o, _ in at_orgs() if o == d] for _, d, *_ in ORGS}
    for week in range(-8, 2):
        at = lambda d, h, m=0: dt.datetime.combine(monday + dt.timedelta(days=7 * week + d), dt.time(h, m), zone)  # noqa: E731, B023
        out.append((at(0, 9, 30), .5, 'Team stand-up', team))
        out.append((at(4, 16), .5, 'Look at new walks', team[1:]))
        out.append((at(1, 20), 2, 'Choir', []))
        if week % 2 == 0:
            out.append((at(1, 14), 1, 'Call with Schloss Falkenau', who['falkenau'][:2]))
        if week % 3 == 0:
            out.append((at(2, 9, 30), 1, 'Voices, with Studio Nachtegaal', who['nachtegaal'][:1]))
        for d, h in (((3, 19), (6, 9)) if week % 2 else ((3, 19),)):
            out.append((at(d, h), 1, 'Swimming', []))
    one = lambda d, h, m=0: dt.datetime.combine(monday + dt.timedelta(days=d), dt.time(h, m), zone)  # noqa: E731
    return out + [(one(2, 11), 1, 'Museum Zoutkaai: 2027', who['zoutkaai'][:2]), (one(3, 15), 1, 'Faro Norte: the crashes', who['faronorte'][:2]), (one(4, 13, 30), .75, 'Interview Fonds Kleine Makers', who['kleinemakers'][:1]),
                  (one(5, 14), 2, 'Swimming gala Fien', []), (one(6, 16), 3, 'Christmas concert', []), (one(8, 8, 30), 1, 'Moppie to the vet', []), (one(17, 19), 5, 'New Year’s Eve at Rita’s', []),
                  (one(-12, 11), .5, 'Old Mill Trail call', who['oldmilltrail'][:1]), (one(-5, 16), 1, 'Dentist', []), (one(-20, 15), .5, 'Cantina Bellariva call', who['bellariva'][:1]),
                  (one(25, 10), 7, 'Recording the French voice', who['nachtegaal'][:1]), (one(40, 9), 7, 'Mum moves', []), (one(57, 9), 8, 'Heritage fair Utrecht, day 1', team[1:]), (one(58, 9), 8, 'Heritage fair Utrecht, day 2', team[1:]), (one(61, 8), 12, 'Fly to Porto', [])]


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
            store.commit_page(account, {'mode': 'incremental', 'coverage_complete': True, 'read_from': '2026-01-01T00:00:00+00:00', 'read_until': '2027-03-01T00:00:00+00:00'}, rows[at:at + 200])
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
        for board, stages, about, moves in (('Testers', JOB_STAGES, 'Places and guides that try Lantern; the value is what they pay a year', PIPELINE), ('The boat', HOUSE_STAGES, 'Doing up our old canal boat Wilhelmina', HOUSE)):
            graph.save_board(db, dict(name=board, stages=stages, about=about), day(100).isoformat())
            for project, given in moves.items():
                value, steps = given if isinstance(given, tuple) else (None, given)
                there = f'project:{graph.project_id(db, project, day(steps[0][0]).isoformat())}'
                for back, stage in steps:
                    graph.set_stage(db, there, stage, 'owner', day(back).isoformat(), board=board)
                if value:
                    db.execute('UPDATE projects SET value=? WHERE name=?', (value, project))
        goals.ensure(db)
        for text, area in (('Swim two kilometres without a break by the summer', 'personal'), ('Ten paying places by the end of June 2027', 'work')):
            db.execute("INSERT INTO goals(text,area,status,importance,source,created_at,updated_at,confirmed_at) VALUES(?,?,'active','high','owner',?,?,?)", (text, area, day(50).isoformat(), now, day(50).isoformat()))
        routines.ensure(db)
        for n, name in enumerate(('Read the crash reports', 'Go through the tester board')):
            db.execute("INSERT INTO routines(id,name,instructions,rule,anchor,at,state,next_due,created_at,updated_at) VALUES(?,?,'x','{}',?,'08:00','on',?,?,?)", (f'r{n}', name, now, day(-1 - n).isoformat(), day(60).isoformat(), now))
        some = [r[0] for r in db.execute("SELECT id FROM events WHERE kind='gmail.message' ORDER BY id")]

        def said(who, back, other):  # the newest message with this person at that time
            rows = db.execute('SELECT id,title,metadata FROM events WHERE occurred_at<=? ORDER BY occurred_at DESC', ((day(back) + dt.timedelta(minutes=2)).astimezone(dt.timezone.utc).isoformat(),))
            return next((r[0] for r in rows if r[1] == who or who + ' <' in r[2] and 'gmail' not in r[1]), other)
        about = {title: said(ABOUT[title], made, some[0]) for made, _, title in todos() if title in ABOUT}
        for n, (direction, who, what, due, status, made) in enumerate(PROMISES):
            due = str(day(-due).date()) if due is not None else None
            db.execute('INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?)', (direction, who, what, due, now, (event := said(who, made, some[n])), db.execute('SELECT account_id FROM events WHERE id=?', (event,)).fetchone()[0], status, day(made).isoformat(), now))
        graph.build(db, app.config, now)
    from machine.store import decision_rows, todo_moves  # of the app that is measured (run.py --app)
    for n, (back, ended, title) in enumerate(todos()):
        folder_clock.pin(day(back))
        store.suggest(f'eval-{n}', title, 'Something to do.', [about.get(title, some[n])])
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
    done = ['Order new business cards', 'Fix the bike light', 'Renew the domain name', 'Buy swimming goggles for Fien', 'Update the prices on the website', 'Clean the chimney', 'Write the text for the start page', 'Collect the parcel for Rita', 'Book the flights to Porto',
            'Book the stand in Utrecht', 'Buy a bilge pump', 'Frame the photo of Grandad', 'Sand the deck', 'Order the deck planks', 'Record the demo walk', 'Write the grant application', 'Call the tax office', 'Repair the garden gate']
    ended = [2 + n * 2 + (n > 5) + (n > 12) * 3 for n in range(len(done))]
    out = [(back + 2 + n % 5, back, title) for n, (back, title) in enumerate(zip(ended, done))]
    return out + [(1.5, None, 'Work out the price for two sites'), (3.6, None, 'Finish the budget for the fund'), (1.7, None, 'Check the agreement for Zoutkaai'), (12, None, 'Choose the stove for the boat'), (6, None, 'Ask the Porto aquarium again'),
                  (9, None, 'Pay the winter mooring'), (4, None, 'Test 4.3 on an old phone'), (26, None, 'Make a page for charities')]
