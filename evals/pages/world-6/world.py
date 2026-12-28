"""A made-up company and household: Robin Vale of Lantern, who rent out and hang lights for shows, fairs and parties. Everything is invented. build() fills a store."""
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

FIRST = 'Ada Bram Cleo Dario Elin Femi Greta Hugo Ines Jonas Kira Leo Mina Nils Olga Pablo Quinn Rosa Sven Tara'.split()
LAST = 'Alder Birch Cobb Dale Elm Frost Gale Holt Ivers Jarvis Kestrel Linden Marsh North Oakes Pike Quill Reed Stone Thorn Underhill Vance Wilder Yarrow'.split()
EMOJI = {5: ' 🚀', 41: ' ✨', 77: ' 🎯 (she/her)'}
# group: [headline's role, ...] as people write them
JOBS = {
    'Founders and CEOs': ['Founder', 'Co-founder & CEO', 'CEO', 'Oprichter', 'Gründer', 'Fondatrice', 'Managing Director', 'Geschäftsführer'],
    'Sales': ['Head of Sales', 'Account Executive', 'Sales Director', 'Vertriebsleiter', 'Business Development Manager', 'Chief Revenue Officer'],
    'Marketing': ['Marketing Manager', 'CMO', 'Head of Growth', 'Responsable marketing', 'Content Lead'],
    'Engineering': ['Software Engineer', 'CTO', 'Engineering Manager', 'Desarrollador'],
    'Product and design': ['Product Manager', 'Product Designer', 'Head of Product'],
    'Finance': ['CFO', 'Finance Manager'], 'People and HR': ['HR Manager', 'Recruiter'], 'Consulting': ['Consultant', 'Senior Advisor']}
SHARE = dict(zip(JOBS, (75, 60, 45, 30, 25, 10, 10, 15)))  # of the 300 LinkedIn people; the other 30 write only a slogan
SLOGANS = ['Helping teams do their best work', 'Curious by nature', 'Let’s build something good', 'Always learning | Speaker | Dog person', 'We make waiting rooms calmer']
FIRMS = ['Bluebell Labs', 'Copper Kite', 'Driftwood Studio', 'Ember Works', 'Foxglove', 'Granite Bay', 'Hazel & Co', 'Inkwell', 'Juniper Lane', 'Kelp Systems']
# name, domain, industry, country, city, people, days since the last mail with them
ORGS = [('Zomerhal Opera', 'zomerhal', 'Performing arts', 'NL', 'Utrecht', 5, 3), ('Kite & Key Museum', 'kitekey', 'Museums', 'GB', 'Bristol', 4, 12), ('Falkenberg Messebau', 'falkenberg', 'Trade fair stands', 'DE', 'Cologne', 4, 20),
        ('Grand Café Boreal', 'boreal', 'Restaurants', 'BE', 'Ghent', 3, 45), ('Festival Marejada', 'marejada', 'Festivals', 'ES', 'Cádiz', 3, 8), ('Compagnie du Phare', 'cieduphare', 'Theatre', 'FR', 'Nantes', 2, 26),
        ('Villa Serena Weddings', 'villaserena', 'Weddings', 'IT', 'Verona', 2, 200), ('Northlight Studios', 'northlight', 'Film and television', 'GB', 'Manchester', 2, 33), ('Linn Botanic Garden', 'linngarden', 'Parks and gardens', 'NL', 'Leiden', 2, 110),
        ('Quinta do Farol', 'quintafarol', 'Hospitality', 'PT', 'Porto', 1, 60), ('Harlequin Circus', 'harlequin', 'Performing arts', 'FR', 'Lyon', 1, 150), ('Rosenau Stadtwerke', 'swrosenau', 'Energy', 'DE', 'Rosenau', 1, 5)]
TAGGED = {'Press': [5, 20], 'Venue manager': [1, 8, 13]}  # numbers in PEOPLE at organizations
JOB_STAGES = ['Enquiry', 'Site visit', 'Quote out', 'Booked', 'Turned down']
PIPELINE = {  # name: (value, [(days ago, stage)])
    'Zomerhal spring opera': (28500, [(70, 'Enquiry'), (41, 'Site visit'), (9, 'Quote out')]), 'Kite & Key night opening': (16200, [(58, 'Enquiry'), (22, 'Site visit')]), 'Marejada main stage': (34000, [(27, 'Enquiry')]),
    'Falkenberg fair stands': (11800, [(95, 'Enquiry'), (66, 'Quote out'), (13, 'Booked')]), 'Northlight studio rig': (8400, [(75, 'Enquiry'), (54, 'Site visit'), (48, 'Quote out')]),
    'Rosenau light trail': (7200, [(16, 'Enquiry'), (5, 'Site visit')]), 'Boreal terrace': (3900, [(82, 'Enquiry'), (36, 'Turned down')])}
BOAT_STAGES = ['Wish', 'Parts ordered', 'In the yard', 'Finished']
BOAT = {'New mainsail': [(88, 'Wish'), (30, 'Parts ordered')], 'Hull sanding and paint': [(88, 'Wish'), (60, 'Parts ordered'), (21, 'In the yard')], 'Bilge pump': [(80, 'Wish'), (64, 'Parts ordered'), (47, 'In the yard'), (19, 'Finished')],
        'Cabin cushions': [(33, 'Wish')], 'Navigation lights': [(52, 'Wish'), (11, 'Parts ordered')]}
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November']
CARSHARE = [(212, 48.60), (145, 35.25), (388, 91.40), (260, 62.00), (174, 41.85), (505, 118.30), (930, 204.75), (612, 139.10), (198, 46.20), (241, 57.45), (167, 39.90)]  # km, euros
HOME = 'Robin Vale <robin.vale@vale.example>'
MAIL = [  # account, days ago, from, title, body
    # people who ask for lights
    ('work', 4, 'Clémence Aubry <clemence@domaine-aubry.example>', 'Éclairage pour un mariage', 'Bonjour, nous avons un mariage au domaine le samedi 12 juin 2027, environ 140 invités. Il nous faudrait des guirlandes et une vingtaine de projecteurs pour le jardin. Notre budget est de 2 800 €. Pouvez-vous nous faire une proposition ?'),
    ('work', 9, 'Giulia Ferrante <giulia@teatrocorallo.example>', 'Noleggio luci per marzo', 'Buongiorno, il 6 marzo 2027 apriamo la nuova stagione del nostro teatro e cerchiamo luci a noleggio per una sera. Possiamo spendere al massimo 4.500 €. Siete liberi?'),
    ('work', 2, 'Tomás Arrieta <tomas@bodegasarrieta.example>', 'Luces para una noche en la bodega', 'Hola Robin, el 17 de abril de 2027 hacemos una cena para 60 personas entre las barricas. Queremos luz cálida y poca cosa más. Tenemos unos 2.200 €. ¿Lo podéis hacer?'),
    ('work', 17, 'Jochen Reimers <reimers@stadtfest-luene.example>', 'Licht für das Stadtfest', 'Guten Tag, für unser Stadtfest am 10. Juli 2027 suchen wir Bühnenlicht samt Aufbau. Unser Rahmen liegt bei 6.500 €. Hätten Sie an dem Tag noch Kapazität?'),
    ('work', 6, 'Jochen Reimers <reimers@stadtfest-luene.example>', 'Re: Licht für das Stadtfest', 'Danke, das klingt gut. Könnten Sie auch einen zweiten Techniker mitbringen, und was würde das zusätzlich kosten?'),
    ('work', 1, 'Priya Nair <priya@nairdance.example>', 'Lights for our dance night?', 'Hi! We are putting on a dance night on 14 February 2027 in an old tram shed and have no lights at all. I don’t have a budget yet, what would something simple cost?'),
    ('work', 13, 'Sofie Maes <sofie@dekaaifeest.example>', 'Lampjes voor het buurtfeest', 'Dag Robin, op 1 mei 2027 is het weer buurtfeest op de kaai. Kunnen we dezelfde lichtslingers huren als vorig jaar? We hebben €900.'),
    ('work', 20, 'Duarte Pinho <duarte@noitesdomar.example>', 'Luzes para o festival', 'Olá Robin, precisamos de luzes para o palco pequeno do nosso festival, a 3 de julho de 2027. O orçamento é de 7.800 €.'),
    ('work', 5, 'Duarte Pinho <duarte@noitesdomar.example>', 'Re: Luzes para o festival', 'Olá Robin, más notícias: a câmara cortou o apoio e o festival de 2027 foi cancelado. Já não precisamos das luzes. Obrigado por tudo!'),
    ('work', 11, 'Beam Weekly <news@beamweekly.example>', 'Wedding lighting trends for 2027', 'Fairy lights are out, lanterns are in. Read what couples will ask for next year, and how to price it from €1,500 a night.'),
    ('work', 7, 'Truss Traders <sales@trusstraders.example>', 'Rent our truss for your summer shows', 'Need extra truss next summer? We rent it out from €45 a day. Ask us for a quote.'),
    # what customers owe
    ('work', 12, 'Linden Bank <notice@lindenbank.example>', 'Payment received', '€3,240.00 from Kite & Key Museum. Reference: 2026-118.'),
    ('work', 3, 'Linden Bank <notice@lindenbank.example>', 'Payment received', '€3,000.00 from Zomerhal Opera. Reference: 2026-124, first part.'),
    ('work', 1, 'Linden Bank <notice@lindenbank.example>', 'Payment received', '€640.00 from Tuinen Vrolijk. Reference: 2026-130.'),
    ('work', 4, 'Olga Oakes <olga.oakes@boreal.example>', 'Re: Invoice 2026-121', 'Sorry Robin, die factuur was hier blijven liggen. We betalen ze deze week nog.'),
    ('work', 14, 'Jonas Jarvis <jonas.jarvis@falkenberg.example>', 'Re: Invoice 2026-127', 'Hallo Robin, auf der Rechnung stehen 12 Strahler, geliefert wurden nur 10. Bitte schick uns eine korrigierte Rechnung, dann zahlen wir sofort.'),
    ('work', 2, 'Tara Thorn <tara.thorn@cieduphare.example>', 'Re: Invoice 2026-129', 'Bonjour Robin, c’est bien noté : le virement partira le 21 décembre.'),
    # quotes for battery lights
    ('work', 26, 'Lumatec Vertrieb <angebot@lumatec.example>', 'Angebot: 24 Akku-Strahler', 'Guten Tag, 24 Akku-Strahler kosten 4.560 € netto, Versand inklusive. Lieferzeit drei Wochen, drei Jahre Garantie.'),
    ('work', 24, 'Stella Luci <vendite@stellaluci.example>', 'Offerta per 24 faretti a batteria', 'Buongiorno, per 24 faretti a batteria il prezzo è di 3.980 € netti più 140 € di trasporto. Consegna in sei settimane, garanzia di due anni.'),
    ('work', 22, 'Brightside Stage Supply <quotes@brightside-stage.example>', 'Your quote: battery uplights', 'Our price for 24 battery uplights is €199 each excluding VAT, €4,776 in total, delivery free and within a week. Five years warranty.'),
    ('work', 7, 'Stella Luci <vendite@stellaluci.example>', 'Re: Offerta per 24 faretti a batteria', 'Buongiorno Robin, possiamo scendere a 3.790 € netti, trasporto incluso. L’offerta vale fino al 23 dicembre.'),
    ('work', 18, 'Lumatec Service <service@lumatec.example>', 'Kostenvoranschlag Reparatur', 'Die Reparatur Ihrer zwei Scheinwerfer kostet 610 € netto. Sollen wir loslegen?'),
    # permits for Winterglow, our own light walk
    ('work', 28, 'Stad Veldhaven <evenementen@veldhaven.example>', 'Vergunning Winterglow', 'Goed nieuws: de vergunning voor Winterglow in Veldhaven op 15, 16 en 17 januari 2027 is goedgekeurd.'),
    ('work', 5, 'Ordnungsamt Rosenau <ordnungsamt@rosenau.example>', 'Genehmigung Winterglow: Unterlagen fehlen', 'Für die Genehmigung von Winterglow am 29. und 30. Januar 2027 fehlt uns noch der Lageplan mit den Fluchtwegen. Bitte reichen Sie ihn bis zum 18. Dezember ein.'),
    ('work', 23, 'Ville de Montclair <evenements@montclair.example>', 'Autorisation Winterglow', 'Nous ne pouvons pas autoriser Winterglow les 13 et 14 février 2027 à cause du marché. Les 20 et 21 février seraient possibles.'),
    ('work', 6, 'Ville de Montclair <evenements@montclair.example>', 'Re: Autorisation Winterglow', 'Bien reçu. Votre demande pour les 20 et 21 février passe en commission le 7 janvier 2027.'),
    ('work', 10, 'Comune di Valdoro <eventi@valdoro.example>', 'Permesso Winterglow', 'Abbiamo ricevuto la richiesta per Winterglow del 5 e 6 marzo 2027. Riceverete una decisione entro il 22 dicembre.'),
    ('work', 15, 'Stad Veldhaven <parkeren@veldhaven.example>', 'Parkeervergunning bestelwagen', 'De parkeervergunning voor uw bestelwagen is verlengd tot 31 december 2027.'),
    # freelancers for next season
    ('work', 15, 'Amelie Krug <amelie.krug@post.example>', 'Lichttechnikerin für 2027', 'Hallo Robin, ich bin Meisterin für Veranstaltungstechnik und ab April frei. Mein Tagessatz ist 340 €.'),
    ('work', 3, 'Amelie Krug <amelie.krug@post.example>', 'Re: Lichttechnikerin für 2027', 'Hallo Robin, ich habe inzwischen eine feste Stelle angenommen und bin 2027 leider nicht mehr verfügbar.'),
    ('work', 6, 'Luis Cárdenas <luis.cardenas@post.example>', 'Técnico de luces para el verano', 'Hola, soy técnico de luces autónomo y estoy libre de junio a agosto de 2027. Cobro 260 € al día. No tengo carné de conducir.'),
    # the fair in Barcelona
    ('work', 25, 'Casa Nube <hola@casanube.example>', 'Reserva confirmada', 'Tu apartamento en Barcelona está reservado del 1 al 5 de febrero de 2027: 480,00 €, ya pagados.'),
    ('work', 19, 'Arco Trains <tickets@arcotrains.example>', 'Tus billetes a Barcelona', 'Bruselas–Barcelona, ida el 1 de febrero de 2027 y vuelta el 5 de febrero. Total pagado: 236,00 €.'),
    ('work', 18, 'Casa Nube <hola@casanube.example>', 'Reserva cancelada', 'Hemos cancelado tu apartamento en Barcelona y te hemos devuelto los 480,00 €.'),
    ('work', 18, 'Hotel Mirador Azul <reservas@miradorazul.example>', 'Reserva en Barcelona', 'Cuatro noches, del 1 al 5 de febrero de 2027, desayuno incluido: 512,00 €, a pagar en el hotel. Cancelación gratuita hasta el 25 de enero.'),
    ('work', 16, 'Luz Expo <tickets@luzexpo.example>', 'Your pass for Luz Expo Barcelona', 'Your visitor pass for 2 to 4 February 2027 is ready. Paid: €75.00.'),
    ('home', 12, 'Vera Vintage <vera@veravintage.example>', 'The Barcelona chair you liked', 'It is still here, €350, and I can keep it for you until Saturday.'),
    # other work
    ('work', 9, 'Assurances Colibri <contrats@colibri.example>', 'Assurance de la camionnette', 'Votre prime annuelle pour la camionnette est de 1 120,00 €. Merci de la régler avant le 28 décembre 2026.'),
    ('work', 27, 'Garage Bandwerk <info@bandwerk.example>', 'Winterbanden', 'De winterbanden liggen erop. De €386,00 heb je bij ons betaald, bedankt!'),
    ('work', 8, 'PlotDesk <billing@plotdesk.example>', 'Your PlotDesk plan renews soon', 'Your yearly plan renews on 15 January 2027 for €1,080.00.'),
    ('work', 5, 'Tavola Catering <ciao@tavola.example>', 'Party on 22 January', 'We can do the buffet for €32 per person. We need the final number of guests by 8 January.'),
    ('work', 0.04, 'Kira Holt <kira@lantern.example>', 'Van keys', 'The keys of the big van are in the top drawer. I am at the depot until noon.'),
    # the dog
    ('home', 300, 'Dierenartsen De Wilg <praktijk@dewilg.example>', 'Factuur Pixel', 'Jaarlijkse vaccinatie voor Pixel: €68,50. Betaald met de kaart, dank u.'),
    ('home', 171, 'Dierenartsen De Wilg <praktijk@dewilg.example>', 'Factuur Pixel', 'Tand trekken onder verdoving bij Pixel: €245,00. Betaald met de kaart, dank u.'),
    ('home', 155, 'Pawsure <claims@pawsure.example>', 'Your claim for Pixel', 'We have paid back €171.50 for the tooth extraction in June.'),
    ('home', 62, 'Clinique vétérinaire du Lac <accueil@cliniquedulac.example>', 'Facture pour votre chien Pixel', 'Consultation en urgence du 12 octobre : 132,00 €, réglés sur place.'),
    ('home', 40, 'Pawsure <claims@pawsure.example>', 'Your claim for Pixel', 'We can’t pay back the emergency visit of 12 October: your plan does not cover vets abroad.'),
    ('home', 8, 'Dierenartsen De Wilg <praktijk@dewilg.example>', 'Factuur Pixel', 'Bloedonderzoek bij Pixel: €94,00. Graag overschrijven voor 20 december.'),
    ('home', 34, 'Dierenartsen De Wilg <praktijk@dewilg.example>', 'Factuur Minoes', 'Controle van Minoes, de kat van Marga Vale: €55,00. Betaald door mevrouw Vale. U krijgt een kopie.'),
    ('home', 210, 'Fixpoint <repairs@fixpoint.example>', 'Your Pixel is ready', 'The new screen for your Pixel phone is in. You paid €129.00.'),
    # a house for the summer
    ('home', 13, 'Casa do Limoeiro <reservas@casalimoeiro.example>', 'A sua pergunta sobre julho', 'Olá! A casa está livre de 10 a 24 de julho de 2027. As duas semanas custam 1.890 €, para seis pessoas. Cães são bem-vindos.'),
    ('home', 12, 'Agriturismo Colle Verde <info@colleverde.example>', 'Disponibilità a luglio', 'Buongiorno, dal 10 al 24 luglio 2027 siamo liberi. Il prezzo è di 920 € a settimana. Purtroppo non accettiamo animali.'),
    ('home', 11, 'Gîte Les Hirondelles <contact@leshirondelles.example>', 'Votre demande pour juillet', 'Bonjour, le gîte est libre du 17 au 31 juillet 2027, pas avant. Les deux semaines coûtent 1 650 €, plus 40 € pour un chien.'),
    ('home', 10, 'Villa Almendra <hola@villaalmendra.example>', 'Tu consulta para julio', 'Hola, la villa con piscina está libre del 10 al 24 de julio de 2027 por 2.150 €. Se admiten perros.'),
    ('home', 4, 'Villa Almendra <hola@villaalmendra.example>', 'Re: Tu consulta para julio', 'Hola Robin, lo siento: otra familia ha reservado la villa para esas fechas y ya no está libre en julio.'),
    ('home', 9, 'Cosy Cottages <deals@cosycottages.example>', 'Summer houses from €79 a night', 'Book your July cottage before New Year and save 15%. Pets stay free!'),
    # the children
    ('home', 95, 'Muziekschool Klavertje <administratie@klavertje.example>', 'Vioolles Juno', 'We hebben het lesgeld voor Juno ontvangen: €285,00 voor het hele schooljaar.'),
    ('home', 90, 'Zwemclub Dolfijn <leden@zwemdolfijn.example>', 'Lidgeld Otis', 'Het lidgeld van €160,00 voor Otis is betaald. Tot woensdag in het zwembad!'),
    ('home', 10, 'Scouts Boskant <leiding@boskant.example>', 'Winterweekend', 'Het winterweekend is van 5 tot 7 februari 2027. Juno kan mee voor €75. Betalen kan tot 10 januari.'),
    ('home', 5, 'Basisschool De Linde <secretariaat@delinde.example>', 'Uitstap naar het planetarium', 'De klas van Otis gaat in januari naar het planetarium. Gelieve €32,00 te betalen voor 18 december.'),
    # house and shopping
    ('home', 14, 'Stad Veldhaven <belastingen@veldhaven.example>', 'Huisvuilbelasting 2026', 'Uw huisvuilbelasting voor 2026 is €84,00. Betaal ten laatste op 31 december 2026.'),
    ('home', 6, 'Bronwater <klant@bronwater.example>', 'Je waterfactuur', 'Je factuur is €61,40. Je hoeft niets te doen: we innen het bedrag op 22 december via domiciliëring.'),
    ('home', 17, 'Veldmark Boots <service@veldmark.example>', 'We have your return', 'Your winter boots arrived back with us. We will pay back €139.00 to your card within 14 days.'),
    ('home', 5, 'Veldmark Boots <news@veldmark.example>', 'Winter boots now 30% off', 'Warm feet for less: all winter boots from €89 until Sunday.'),
    ('home', 4, 'Kettle & Co <hello@kettleandco.example>', 'Your refund is on its way back', 'We paid back €45.00 for the broken kettle on 9 December.'),
    ('home', 7, 'Nimbus Music <account@nimbusmusic.example>', 'A change to your price', 'From 5 January 2027 your family plan goes from €14.99 to €16.99 a month.'),
    ('home', 21, 'Cinéphile <abonnes@cinephile.example>', 'Votre abonnement', 'À partir du 1er février 2027, votre abonnement passe de 8,99 € à 9,99 € par mois.'),
    ('home', 24, 'Jachthaven De Kreek <haven@dekreek.example>', 'Winterberging Meeuw', 'We hebben je betaling van €640,00 voor de winterberging van de Meeuw goed ontvangen.'),
    ('home', 16, 'Coro Vento <segretaria@corovento.example>', 'Fine settimana del coro', 'Il fine settimana del coro è dal 12 al 14 marzo 2027 al mare. Costa 145 € a testa; la data per il pagamento arriva a gennaio.')]
SENT = [  # account, days ago, to, title, body: what Robin wrote. "Re: " goes on with the thread of that title
    ('work', 8, 'Giulia Ferrante <giulia@teatrocorallo.example>', 'Re: Noleggio luci per marzo', 'Buongiorno Giulia, sì, il 6 marzo siamo liberi. Le mando un’offerta entro venerdì.'),
    ('work', 15, 'Jochen Reimers <reimers@stadtfest-luene.example>', 'Re: Licht für das Stadtfest', 'Guten Tag Herr Reimers, ja, am 10. Juli haben wir Zeit. Ein Techniker für den Aufbau ist im Preis dabei.'),
    ('work', 12, 'Sofie Maes <sofie@dekaaifeest.example>', 'Re: Lampjes voor het buurtfeest', 'Dag Sofie, ja hoor, dezelfde slingers, en €900 is prima. Ik zet het in de agenda.'),
    ('work', 19, 'Duarte Pinho <duarte@noitesdomar.example>', 'Re: Luzes para o festival', 'Olá Duarte, com muito gosto. Envio uma proposta em janeiro.'),
    ('work', 10, 'Stella Luci <vendite@stellaluci.example>', 'Re: Offerta per 24 faretti a batteria', 'Buongiorno, potete includere il trasporto nel prezzo?'),
    ('work', 20, 'Ville de Montclair <evenements@montclair.example>', 'Re: Autorisation Winterglow', 'Bonjour, les 20 et 21 février nous conviennent. Merci de prendre ces dates pour notre demande.'),
    ('work', 44, 'Femi Frost <femi.frost@kitekey.example>', 'Invoice 2026-118', 'Invoice 2026-118 for the lights at your autumn show: €3,240.00. Please pay by 30 November 2026.'),
    ('work', 39, 'Olga Oakes <olga.oakes@boreal.example>', 'Invoice 2026-121', 'Invoice 2026-121 for the terrace party: €1,150.00. Please pay by 5 December 2026.'),
    ('work', 32, 'Ada Alder <ada.alder@zomerhal.example>', 'Invoice 2026-124', 'Invoice 2026-124 for the November gala: €5,600.00. Please pay by 12 December 2026.'),
    ('work', 24, 'Jonas Jarvis <jonas.jarvis@falkenberg.example>', 'Invoice 2026-127', 'Invoice 2026-127 for 12 spots at the boat fair: €2,480.00. Please pay by 20 December 2026.'),
    ('work', 16, 'Tara Thorn <tara.thorn@cieduphare.example>', 'Invoice 2026-129', 'Invoice 2026-129 for the lights of your tour: €1,890.00. Please pay by 28 December 2026.'),
    ('work', 10, 'Wim Vrolijk <wim@tuinenvrolijk.example>', 'Invoice 2026-130', 'Invoice 2026-130 for the garden evening: €640.00. Please pay by 31 December 2026.')]
CHATS = [  # name, days ago, text, whether Robin wrote it
    # the Meeuw is shared by four; Robin paid the winter storage
    ('Bart Ooms', 23, 'The winter storage for the Meeuw is paid, €640. That is €160 for each of the four of us, can you send me yours?', True), ('Femke Dral', 23, 'De winterberging van de Meeuw is betaald, €640. Dat is €160 per persoon, kun je mij jouw deel sturen?', True),
    ('Kofi Mensah', 23, 'The winter storage for the Meeuw is paid, €640. That is €160 for each of the four of us, can you send me yours?', True),
    ('Bart Ooms', 22, 'Done, 160 is on its way to you ⛵', False), ('Bart Ooms', 21, 'Got it, thanks!', True), ('Femke Dral', 20, 'Mag het in januari? Het is een dure maand 🙈', False), ('Femke Dral', 20, 'Tuurlijk, geen haast', True),
    ('Kofi Mensah', 15, 'I sent you 100 for the boat just now, the rest after Christmas, ok?', False), ('Kofi Mensah', 15, 'Fine, and the 100 is in', True),
    ('Kofi Mensah', 2, 'I still have your blue life jacket by the way', False),
    # Christmas at Marga's
    ('Marga Vale', 9, 'Kerstavond is bij mij, vanaf 18 uur. Ik maak de soep en de kalkoen.', False), ('Otto Vale', 7, 'Ik breng de wijn mee op kerstavond 🍷', False), ('Ilse Quint', 6, 'We’ll bring dessert on Christmas Eve. Lotte doesn’t eat meat, remember!', False),
    ('Rui Teixeira', 5, 'Este ano não consigo ir no Natal, fico a trabalhar. Um abraço a todos!', False), ('Marga Vale', 3, 'Kun jij voor een groentegerecht en kaas zorgen?', False), ('Marga Vale', 3, 'Ja, doe ik!', True),
    ('Otto Vale', 4, 'Het cadeau voor mama is besteld. Jouw deel is €40, graag voor kerst', False), ('Otto Vale', 4, 'Top, komt in orde', True),
    ('Noor Vale', 1, 'Can you pick up Juno from violin on Wednesday at 17:30?', False), ('Noor Vale', 1, 'Yes, will do', True), ('Noor Vale', 6, 'Pixel limps a bit, I asked for a vet slot on Thursday', False),
    ('Dries Claes', 12, 'Kun je zaterdag 19 december mee rijden naar het zwemtoernooi van Otis?', False), ('Dries Claes', 30, 'Je fiets staat nog bij ons in de garage', False)]
LINKED = [  # name, headline, days ago, text, whether Robin wrote it
    ('Matteo Brandi', 'Tecnico luci freelance', 11, 'Ciao Robin, sono tecnico luci freelance, libero da maggio a settembre 2027. Chiedo 280 € al giorno. Vi serve qualcuno?', False),
    ('Hanne Wouters', 'Lichttechnicus', 8, 'Dag Robin, ik ben vanaf maart 2027 vrij als lichttechnicus, €320 per dag, attest hoogtewerker op zak.', False),
    ('Owen Tallis', 'Freelance lighting tech', 14, 'Hi Robin, are you hiring crew for next season? I do €300 a day and I’m free from 1 June 2027.', False), ('Owen Tallis', None, 13, 'Maybe! Can you work weekends?', True), ('Owen Tallis', None, 12, 'Weekends are fine, just not in August.', False),
    ('Petra Lund', 'Recruiter for software teams', 10, 'Hi Robin, I have three great developers who are free from January. Interested?', False),
    ('Iris Janda', 'Reporter at Stagecraft Monthly', 3, 'Hallo Robin, ich schreibe über kleine Lichtfirmen. Hast du vor dem 20. Dezember eine halbe Stunde für ein Interview?', False),
    ('Marco Belli', 'Student', 19, 'Buongiorno, cerco uno stage in ufficio per la primavera, tre mesi, non retribuito.', False)]
WISHES = [('whatsapp', 13, True), ('linkedin', 7, False), ('home', 6, True)]  # answers to the invitation for Lantern's party on 22 January: channel, how many, whether half of them heard back
ANSWERS = ['Count me in for the party on the 22nd! 🎉', 'Wij komen graag naar het feest, met z’n tweeën', 'Leider kann ich am 22. Januar nicht, feiert schön!', 'Je viens avec plaisir à la fête, je serai seule', '¡Allí estaremos el 22, mi pareja y yo!',
           'Not sure yet about the party, I’ll let you know after New Year', 'Purtroppo il 22 gennaio non riesco a venire', 'Conta comigo para a festa do dia 22!', 'Yes to the party, just me']
CHANGED = {7: 'Desculpa, afinal não posso ir à festa, tenho de viajar nesse dia.'}  # number of the answer: what they wrote four days later
PROMISES = [('mine', 'Bram Birch', 'send the lighting plan for the second act', 1, 'open'), ('mine', 'Femi Frost', 'work out a price with fewer spots', -3, 'open'), ('mine', 'Jonas Jarvis', 'send the corrected invoice', -6, 'open'), ('mine', 'Rosa Reed', 'introduce the sound crew', None, 'open'),
            ('mine', 'Otto Vale', 'book the ferry for Easter', 12, 'open'), ('mine', 'Elin Frost', 'bring back the borrowed dimmer', -10, 'kept'),
            ('theirs', 'Ada Alder', 'send the stage measurements', -2, 'open'), ('theirs', 'Stella Luci', 'confirm the delivery week', 4, 'open'), ('theirs', 'Kofi Mensah', 'pay the rest for the boat storage', 14, 'open')]
DOCS = [('Risk assessment Zomerhal', 'Kira Holt', 3), ('Stock list December', 'Leo Marsh', 6), ('Price list 2027', 'Mina Frost', 13), ('Van rota January', 'Leo Marsh', 20), ('Choir weekend room plan', 'Ilse Quint', 27), ('Winterglow route map', 'Kira Holt', 38), ('Fair notes 2025', 'Hugo Reed', 71)]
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
    return {who[0]: ((12, 15 + n * 3) if n < 4 else (1, (n - 3) * 5) if n < 9 else (12, 9) if n == 9 else (2 + n % 9, 4 + n)) for n, who in enumerate(at_orgs()[:24])}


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
            mail('work', day(late), address, 'Next steps', 'Here is where we are. More soon.', mine=late == back + 3, thread=f'org{n}')
    threads = {}  # (address, title without Re:) -> thread
    for account, back, who, title, body, mine in sorted([(*m, False) for m in MAIL] + [(*m, True) for m in SENT], key=lambda m: -m[1]):
        thread = threads.setdefault((who, title.removeprefix('Re: ')), f'm{len(threads)}') if title.startswith('Re: ') or mine else threads.setdefault((who, title, back), f'm{len(threads)}')
        threads[who, title.removeprefix('Re: ')] = thread
        mail(account, day(back), who, title, body, mine=mine, thread=thread)
    for month, (km, euro) in enumerate(CARSHARE, 1):
        mail('home', dt.datetime(2026, month, 28, 9, tzinfo=dt.timezone.utc), 'Otter Carshare <bills@ottercar.example>', f'Your trips in {MONTHS[month - 1]}', f'You drove {km} km in {MONTHS[month - 1]} 2026. The total is €{euro:.2f}, paid with your card.')
    numbers = {name: 500 + n for n, name in enumerate(dict.fromkeys(c[0] for c in CHATS))}
    for n, (name, back, words, mine) in enumerate(CHATS):
        chat(numbers[name], day(back) + dt.timedelta(minutes=7 * n), name, words, mine=mine)
    talks = {name: 2000 + n for n, name in enumerate(dict.fromkeys(c[0] for c in LINKED))}
    for name, headline, back, words, mine in LINKED:
        linked(talks[name], day(back), name, words, headline, mine=mine)
    for n, (channel, name, thanked) in enumerate(wishes()):
        at, words = dt.datetime(2026, 12, 3, 8, tzinfo=dt.timezone.utc) + dt.timedelta(minutes=17 * n), ANSWERS[n % len(ANSWERS)]
        if channel == 'whatsapp':
            chat(n, at, name, words)
            thanked and chat(n, at + dt.timedelta(hours=2), name, 'Thanks for letting me know!', mine=True)
            n in CHANGED and chat(n, at + dt.timedelta(days=4), name, CHANGED[n])
        elif channel == 'linkedin':
            linked(1000 + n, at, name, words, 'Consultant')
        else:
            address = f'{name} <{name.replace(" ", ".").lower()}@post.example>'
            mail('home', at, address, 'Lantern turns ten', words, thread=f'party{n}')
            thanked and mail('home', at + dt.timedelta(hours=3), address, 'Re: Lantern turns ten', 'Thanks for letting me know!', mine=True, thread=f'party{n}')
    for start, hours, title, who in meetings():
        add('cal', 'calendar.event', start, title, '', end_at=(start + dt.timedelta(hours=hours)).astimezone(dt.timezone.utc).isoformat(), status='confirmed',
            attendees=[dict(email='robin@lantern.example', self=True, responseStatus='accepted'), *(dict(email=a, displayName=n, responseStatus='accepted') for n, a in who)] if who else [])
    for title, who, back in DOCS:
        add('docs', 'docs.shared', day(back), title, f'{who} shared {title} with you.', file_id=f'f{back}', from_name=who, **{'from': f'{who} <{who.replace(" ", ".").lower()}@lantern-friends.example>'})
    for back in range(1, 121):  # the last five days are the last finished one again: the service has not measured them yet
        n = max(back, 6)
        add('rank', 'rankshift.day', dt.datetime.combine(day(back).date(), dt.time(), dt.timezone.utc), f'Lantern AI visibility, {day(back).date()}',
            f'Visibility: {27 - n / 8 + n % 4 / 2:.1f}%\nShare of voice: {11 - n / 40 + n % 3:.1f}%\nBy AI model: Alpha {31 - n / 8:.1f}%, Beta {18 + n % 2:.1f}%\nCompetitors: Glowworks {29 + n / 15:.1f}%, Candela Rent {16 - n % 5 / 2:.1f}%', brand='Lantern', day=str(day(back).date()))
    return out


def meetings():
    """[(start, hours, title, [(name, address)])]: eight weeks back, two ahead, and a few single ones."""
    out, zone = [], zoneinfo.ZoneInfo(ZONE)
    monday = dt.datetime.fromisoformat(NOW).date()
    team = [('Kira Holt', 'kira@lantern.example'), ('Leo Marsh', 'leo@lantern.example')]
    who = {d: [(n, f'{n.split()[0].lower()}.{n.split()[1].lower()}@{d}.example') for n, o, _ in at_orgs() if o == d] for _, d, *_ in ORGS}
    for week in range(-8, 2):
        at = lambda d, h, m=0: dt.datetime.combine(monday + dt.timedelta(days=7 * week + d), dt.time(h, m), zone)  # noqa: E731, B023
        out.append((at(0, 13), 1, 'Depot planning', team))
        out.append((at(4, 9, 30), .5, 'Stock talk', team[1:]))
        out.append((at(1, 20), 2, 'Choir rehearsal', []))
        if week % 2 == 0:
            out.append((at(1, 11), 1, 'Zomerhal check-in', who['zomerhal'][:2]))
        if week % 3 == 0:
            out.append((at(3, 15), 1.5, 'Marejada stage plans', who['marejada'][:3]))
        for d in ((0, 3, 5) if week % 2 else (0, 3)):
            out.append((at(d, 7), .75, 'Swim', []))
    one = lambda d, h, m=0: dt.datetime.combine(monday + dt.timedelta(days=d), dt.time(h, m), zone)  # noqa: E731
    return out + [(one(1, 19, 30), 1, 'Parents’ evening De Linde', []), (one(2, 10), 2, 'Site visit Kite & Key', who['kitekey'][:2]), (one(3, 16), .5, 'Vet with Pixel', []), (one(5, 14), 3, 'Swim meet Otis', []),
                  (one(10, 18), 4, 'Christmas Eve at Marga’s', []), (one(-11, 11), 1, 'Northlight call', who['northlight'][:1]), (one(-20, 16), 1, 'Dentist', []), (one(39, 19), 5, 'Lantern turns ten: the party', team)]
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
        for board, stages, about, moves in (('Jobs', JOB_STAGES, 'Light jobs we may do', PIPELINE), ('Meeuw refit', BOAT_STAGES, 'Work on our sailing boat', BOAT)):
            graph.save_board(db, dict(name=board, stages=stages, about=about), day(100).isoformat())
            for project, given in moves.items():
                value, steps = given if isinstance(given, tuple) else (None, given)
                there = f'project:{graph.project_id(db, project, day(steps[0][0]).isoformat())}'
                for back, stage in steps:
                    graph.set_stage(db, there, stage, 'owner', day(back).isoformat(), board=board)
                if value:
                    db.execute('UPDATE projects SET value=? WHERE name=?', (value, project))
        goals.ensure(db)
        for text, area in (('Swim two kilometres without a stop by May', 'personal'), ('Half of our jobs on battery lights by summer', 'work')):
            db.execute("INSERT INTO goals(text,area,status,importance,source,created_at,updated_at,confirmed_at) VALUES(?,?,'active','high','owner',?,?,?)", (text, area, day(50).isoformat(), now, day(50).isoformat()))
        routines.ensure(db)
        for n, name in enumerate(('Friday stock check', 'Feed the sourdough')):
            db.execute("INSERT INTO routines(id,name,instructions,rule,anchor,at,state,next_due,created_at,updated_at) VALUES(?,?,'x','{}',?,'08:00','on',?,?,?)", (f'r{n}', name, now, day(-1 - n).isoformat(), day(60).isoformat(), now))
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
    done = ['Order gaffer tape', 'Thank the gala crew', 'Sign the lease of the depot', 'Replace the smoke alarm battery', 'Test the fog machine', 'Label the cable boxes', 'Update the insurance list', 'Fix the garden gate', 'Cancel the apartment',
            'Buy new swim goggles', 'Send the November invoices', 'Return the winter boots', 'Pay for the winter tyres', 'Find a violin teacher', 'Clean the barbecue', 'Plan the autumn stock count', 'Order business cards', 'Book the dentist']
    ended = [2 + n * 2 + (n > 5) for n in range(len(done))]
    out = [(back + 2 + n % 3, back, title) for n, (back, title) in enumerate(zip(ended, done))]
    return out + [(7, None, 'Pay the chimney sweep'), (4, None, 'Send Kite & Key the new floor plan'), (12, None, 'Pick a colour for the hull'), (1, None, 'Renew the trailer inspection'), (5, None, 'Send Rosenau the site plan'), (19, None, 'Sort the old dimmers')]
