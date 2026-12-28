"""A made-up company and household: Robin Vale of Lantern, which makes audio guides for museums. Everything is invented. build() fills a store."""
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

FIRST = 'Anouk Basil Carmen Dirk Esra Florian Gaia Henrik Imke Joao Katrin Lorenzo Maud Nestor Orla Pepijn Ruth Stijn Thea Ugo'.split()
LAST = 'Abeel Brandt Calvet Drost Eskens Ferro Grau Hollis Imbert Jansma Kuyper Lomax Mertens Novak Ortega Pinto Quist Ribeiro Soler Tanner Urban Vidal Wouters Zeller'.split()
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
SLOGANS = ['Making old stories heard', 'Happiest in a quiet museum', 'Ask me about lighthouses', 'Trying things out | Cyclist | Parent', 'We make queues shorter']
FIRMS = ['Amber Archive', 'Birch & Bell', 'Cinder Studio', 'Dovetail Events', 'Echo Parade', 'Fernhill', 'Gable North', 'Heron Print', 'Ivory Lift', 'Jetty Nine']
# name, domain, industry, country, city, people, days since the last mail with them
ORGS = [('Zeemuseum Walvis', 'walvismuseum', 'Museums', 'BE', 'Ostend', 5, 4), ('Schloss Ahornberg', 'ahornberg', 'Heritage', 'DE', 'Heidelberg', 4, 11), ('Grachtenhuis Vermaat', 'vermaat', 'Museums', 'NL', 'Amsterdam', 4, 22),
        ('Jardin des Cimes', 'jardincimes', 'Botanical gardens', 'FR', 'Grenoble', 3, 48), ('Museo del Faro', 'museofaro', 'Museums', 'ES', 'Cádiz', 3, 9), ('Villa Corallo', 'villacorallo', 'Heritage', 'IT', 'Genoa', 2, 120),
        ('Quinta das Andorinhas', 'andorinhas', 'Hospitality', 'PT', 'Porto', 2, 190), ('Brindle Tramway Museum', 'brindletrams', 'Museums', 'GB', 'Sheffield', 2, 35), ('Zoo Kastanjehof', 'kastanjehof', 'Zoos', 'BE', 'Mechelen', 2, 90),
        ('Abbaye de Sorval', 'sorval', 'Heritage', 'BE', 'Namur', 1, 63), ('Planetarium Nordlicht', 'nordlicht', 'Museums', 'DE', 'Kiel', 1, 155), ('Speicher Studio', 'speicherstudio', 'Media production', 'DE', 'Berlin', 1, 6)]
TAGGED = {'Reference customer': [4, 12, 16], 'Speaks at events': [7, 21]}  # numbers in PEOPLE at organizations
PIPELINE = {  # name: (value, [(days ago, stage)])
    'Walvis whale hall': (31000, [(64, 'First talk'), (38, 'Site visit'), (5, 'Quote')]), 'Ahornberg castle tour': (22500, [(55, 'First talk'), (19, 'Site visit')]), 'Vermaat canal rooms': (17200, [(23, 'First talk')]),
    'Museo del Faro renewal': (14800, [(90, 'First talk'), (41, 'Quote'), (8, 'Signed')]), 'Kastanjehof night safari': (12000, [(16, 'First talk'), (3, 'Site visit')]), 'Cimes alpine trail': (9600, [(72, 'First talk'), (49, 'Site visit')]),
    'Brindle tram depot': (6400, [(61, 'First talk'), (33, 'Quote'), (13, 'Lost')]), 'Andorinhas cellar tour': (None, [(28, 'First talk')])}
RECORDINGS = {'Lighthouse Spanish': [(50, 'Script'), (29, 'Voice'), (12, 'Edit'), (2, 'Live')], 'Lighthouse English': [(50, 'Script'), (20, 'Voice'), (7, 'Edit')], 'Castle German': [(21, 'Script')],
              'Tram stories English': [(57, 'Script'), (36, 'Voice')], 'Alpine trail French': [(40, 'Script'), (15, 'Voice')]}
HOUSE = {'Hull paint': [(95, 'Idea'), (80, 'Asking prices'), (44, 'Busy'), (17, 'Finished')], 'Wood stove': [(88, 'Idea'), (30, 'Asking prices')], 'Solar panels': [(88, 'Idea'), (52, 'Asking prices'), (6, 'Busy')],
         'Bunk beds': [(26, 'Idea')], 'Toilet pump': [(70, 'Idea'), (66, 'Busy'), (59, 'Finished')]}
MONTHS = ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november']
ENERGY = [64, 71, 58, 49, 77, 52, 118, 131, 60, 55, 83]  # euros for charging the car, per month
KWH = [160, 178, 145, 122, 190, 130, 281, 312, 150, 138, 203]
MAIL = [  # account, days ago, from, title, body
    # voices and studios
    ('work', 12, 'Lucía Ferrán <lucia@ferranvoz.example>', 'Factura 2026-118', 'Hola Robin, te envío la factura por la voz en español del faro: 640 €. Vence el 20 de diciembre. ¡Gracias!'),
    ('work', 10, 'Tobias Wernicke <tobias@wernicke-sprecher.example>', 'Rechnung Nr. 77', 'Hallo Robin, hier die Rechnung für meine Sprachaufnahmen im November: 780 €, zahlbar bis 31. Dezember. Viele Grüße, Tobias'),
    ('work', 26, 'Odile Barrois <odile@barrois-voix.example>', 'Facture 412', 'Bonjour Robin, voici ma facture pour la voix française du sentier alpin : 520 €, à régler sous 15 jours. Merci, Odile'),
    ('work', 15, 'Odile Barrois <odile@barrois-voix.example>', 'Bien reçu', 'Bonjour Robin, j’ai bien reçu les 520 € pour la facture 412. Merci beaucoup !'),
    ('work', 18, 'Speicher Studio <billing@speicherstudio.example>', 'Invoice 3309', 'Two studio days in November: €1,120. Please pay by 18 December.'),
    ('work', 9, 'Saskia Plooij <saskia@plooijstem.example>', 'Offerte stem walviszaal', 'Dag Robin, voor de Nederlandse stem van de walviszaal reken ik € 450 voor 40 minuten. Ik kan opnemen in de week van 11 januari.'),
    ('work', 7, 'Voxly <news@voxly.example>', 'AI voices from €9 a month', 'Stop paying voice actors. 200 voices in 40 languages, from €9 a month.'),
    # receivers
    ('work', 17, 'Auricola <vendite@auricola.example>', 'Preventivo 200 ricevitori', 'Gentile Robin, 200 ricevitori a 38 € l’uno, in totale 7.600 € spedizione inclusa. Consegna in 3 settimane.'),
    ('work', 14, 'Fonelar <comercial@fonelar.example>', 'Proposta para 200 recetores', 'Bom dia Robin, podemos fornecer 200 recetores por 8.300 €, entrega incluída, em 10 dias. Garantia de 3 anos.'),
    ('work', 11, 'Priya Headley <priya@headley-audio.example>', 'Your quote for 200 receivers', 'Hi Robin, 200 receivers come to €7,150 plus €290 shipping. Delivery takes 5 weeks. This price holds until 19 December.'),
    ('work', 5, 'Auricola <vendite@auricola.example>', 'Nuovo prezzo ricevitori', 'Gentile Robin, possiamo scendere a 7.200 € in totale per i 200 ricevitori, spedizione inclusa, se conferma entro il 22 dicembre.'),
    ('home', 6, 'Headley Audio Shop <shop@headley-audio.example>', 'Headphones 20% off this weekend', 'Treat yourself: all home headphones 20% off until Sunday.'),
    # museums that ask
    ('work', 6, 'Musée du Sel <contact@museedusel.example>', 'Demande de devis', 'Bonjour, notre musée rouvre en avril 2027 et nous cherchons un audioguide en trois langues, environ 50 appareils. Pouvez-vous nous envoyer un devis avant Noël ?'),
    ('work', 3, 'Oceanário das Marés <geral@oceanariomares.example>', 'Pedido de informação', 'Olá, queremos audioguias para o verão de 2027, cerca de 120 aparelhos. Podemos falar em janeiro?'),
    ('work', 29, 'Klokkenmuseum Tik <info@klokkenmuseumtik.example>', 'Vraag over een audiogids', 'Dag, wij zoeken een audiogids voor kinderen, 30 toestellen. Wat kost dat ongeveer?'),
    ('work', 4, 'Klokkenmuseum Tik <info@klokkenmuseumtik.example>', 'Onze keuze', 'Dag Robin, bedankt voor het voorstel. We hebben uiteindelijk voor een andere partij gekozen. Veel succes!'),
    ('work', 2, 'LeadRocket <hi@leadrocket.example>', '50 museums are waiting for you', 'We have 50 museum leads for Lantern. Only €199 this week.'),
    ('work', 13, 'Museum Weekly <news@museumweekly.example>', 'Five audio guide trends', 'This week: five trends in audio guides, and a castle that went silent.'),
    # customers
    ('work', 3, 'Dirk Drost <dirk.drost@walvismuseum.example>', 'Spoor 14 hapert', 'Dag Robin, in de schelpenzaal stopt spoor 14 telkens na tien seconden. Kunnen jullie dat oplossen voor de kerstvakantie begint op 19 december?'),
    ('work', 3, 'Florian Grau <florian.grau@kastanjehof.example>', 'Na het bezoek', 'Dag Robin, het was een fijn bezoek woensdag. We krijgen graag een offerte voor de nachtsafari, liefst voor 8 januari.'),
    ('work', 10, 'Gaia Grau <gaia.grau@ahornberg.example>', 'Preis der Schlossführung', 'Hallo Robin, der Stiftungsrat entscheidet am 20. Januar. Können Sie mit dem Preis auf 20.000 € heruntergehen?'),
    ('work', 16, 'Lorenzo Lomax <lorenzo.lomax@vermaat.example>', 'Onderhoudscontract', 'Dag Robin, ons onderhoudscontract (€ 1.150 per jaar) loopt af op 31 december. Stuur je een nieuw?'),
    # sound editor wanted
    ('work', 16, 'Clément Aubry <clement.aubry@courrier.example>', 'Candidature monteur son', 'Bonjour, je postule comme monteur son. J’ai travaillé six ans à la radio et je suis disponible à partir de février.'),
    ('work', 13, 'Greta Lindqvist <greta@lindqvist.example>', 'Application: sound editor', 'Hello, I would love to be your sound editor. I have edited podcasts for five years and can start on 1 March.'),
    ('work', 11, 'Jonas Pfeil <jonas@pfeil-ton.example>', 'Bewerbung Tonschnitt', 'Guten Tag, ich bewerbe mich für den Tonschnitt. Ich komme vom Theater und könnte sofort anfangen, 50 %.'),
    ('work', 8, 'Inés Roldán <ines@roldan-audio.example>', 'Candidatura edición de sonido', 'Hola, me interesa el puesto de edición de sonido. Trabajé dos años en un museo y puedo empezar en enero.'),
    ('work', 4, 'Jonas Pfeil <jonas@pfeil-ton.example>', 'Ich ziehe zurück', 'Guten Tag, ich habe eine andere Stelle angenommen und ziehe meine Bewerbung zurück. Danke für Ihre Zeit.'),
    ('work', 9, 'TalentPool <jobs@talentpool.example>', '12 sound engineers for you', 'Hiring? We have 12 sound engineers ready. Fee: 18% of the yearly salary.'),
    # Turin
    ('work', 31, 'Audiowalk Days <tickets@audiowalkdays.example>', 'Your ticket', 'Your ticket for Audiowalk Days in Turin, 14 to 16 January 2027. €390, paid by card.'),
    ('work', 9, 'Rail Azur <reservations@railazur.example>', 'Confirmation de réservation', 'Bruxelles - Turin le 13 janvier, départ 8h43. Retour le 17 janvier, départ 10h12. 178 €, payé.'),
    ('work', 8, 'Albergo Tre Portici <info@treportici.example>', 'Prenotazione confermata', 'La sua camera a Torino dal 13 al 17 gennaio, 4 notti: 412 €, da pagare in hotel. Cancellazione gratuita fino al 6 gennaio.'),
    ('work', 7, 'Chiara Montanelli <chiara@audiowalkdays.example>', 'Il tuo intervento', 'Ciao Robin, il tuo intervento è venerdì 15 gennaio alle 11:30 e dura 20 minuti. Mandaci le slide entro l’8 gennaio.'),
    # office
    ('work', 5, 'Boekhouding Vink <els@boekhoudingvink.example>', 'Voorafbetaling belasting', 'Dag Robin, vergeet de voorafbetaling van € 3.400 niet, ten laatste op 20 december.'),
    ('work', 40, 'Boekhouding Vink <els@boekhoudingvink.example>', 'Btw derde kwartaal', 'Dag Robin, de btw van het derde kwartaal was € 2.760 en is betaald.'),
    ('work', 21, 'Transcripta <hello@transcripta.example>', 'A new price from January', 'From 1 January your plan goes from €29 to €35 a month.'),
    ('work', 28, 'Cloudkast <facturen@cloudkast.example>', 'Rekening november', 'Je opslag voor november: € 46, betaald. Er verandert niets aan je prijs.'),
    # skiing
    ('home', 47, 'Haus Enzian <info@haus-enzian.example>', 'Buchungsbestätigung', 'Ihre Ferienwohnung vom 13. bis 20. Februar 2027 für 8 Personen: 1.480 €. Anzahlung 440 € bis 5. November, der Rest bis 15. Januar.'),
    ('home', 39, 'Haus Enzian <info@haus-enzian.example>', 'Anzahlung erhalten', 'Vielen Dank, wir haben Ihre Anzahlung von 440 € erhalten.'),
    ('home', 16, 'Skischule Murmel <kurse@skischule-murmel.example>', 'Anmeldung Kinderkurs', 'Juno und Wout sind angemeldet, 15. bis 19. Februar. Zusammen 264 €, Zahlung vor Ort.'),
    ('home', 12, 'Nightline Rail <bookings@nightlinerail.example>', 'Night train booked', 'Brussels to Innsbruck on 12 February, back on 20 February, 4 people. €596, paid.'),
    ('home', 9, 'Skiverleih Gipfel <verleih@gipfel.example>', 'Angebot Leihski', 'Ski für 4 Personen, 6 Tage: 318 €. Das Angebot gilt bis 31. Dezember.'),
    # children
    ('home', 5, 'Basisschool De Linde <secretariaat@delinde.example>', 'Schooltoneel', 'Wout speelt mee in het schooltoneel op vrijdag 18 december om 18.30 uur. Graag een witte trui meegeven.'),
    ('home', 11, 'Basisschool De Linde <secretariaat@delinde.example>', 'Bosklassen', 'Juno gaat op bosklassen van 9 tot 12 maart. Gelieve € 135 te betalen voor 15 januari.'),
    ('home', 3, 'Basisschool De Linde <secretariaat@delinde.example>', 'Laatste schooldag', 'Op vrijdag 18 december stopt de school om 12 uur. De lessen starten weer op maandag 4 januari.'),
    ('home', 23, 'Conservatoire des Petits <bureau@conservatoirepetits.example>', 'Facture harpe', 'Les cours de harpe de Juno, de janvier à juin : 240 €, à payer avant le 31 décembre.'),
    ('home', 10, 'Judoclub Kumo <leden@judokumo.example>', 'Lidgeld 2027', 'Het lidgeld van Wout voor 2027 is € 130, graag voor 20 december.'),
    ('home', 20, 'Zangschool Merel <info@zangschoolmerel.example>', 'Factuur stemlessen', 'De stemlessen van Juno, herfst 2026: € 165, te betalen voor 10 december.'),
    ('home', 6, 'Zangschool Merel <info@zangschoolmerel.example>', 'Betaling ontvangen', 'We hebben € 165 goed ontvangen, dank je wel.'),
    ('home', 8, 'Elif Demirel <elif@demirel.example>', 'Ada turns 8!', 'Wout is invited to Ada’s birthday party on Saturday 19 December, 14:00 to 17:00, at the Climbing Barn. Can you tell me by Wednesday 16 December if he is coming?'),
    # the dog
    ('home', 41, 'Dierenkliniek De Poot <balie@depoot.example>', 'Factuur vaccinatie Biscuit', 'De vaccinatie van Biscuit: € 74, betaald aan de balie.'),
    ('home', 27, 'Croquettes & Co <commandes@croquettes.example>', 'Votre commande est livrée', 'Un sac de 12 kg pour Biscuit, 58 €, payé.'),
    ('home', 4, 'Dierenkliniek De Poot <balie@depoot.example>', 'Afspraak gebit Biscuit', 'We zien Biscuit op vrijdag 18 december om 17 uur voor het gebit. Kosten: tussen € 220 en € 280. Geen eten meer geven vanaf middernacht.'),
    # the barge
    ('home', 30, 'Kachelhuis Noord <offerte@kachelhuisnoord.example>', 'Offerte houtkachel', 'Houtkachel voor uw schip: € 2.150 inclusief plaatsing. Levering in februari.'),
    ('home', 25, 'Emberwick Stoves <sales@emberwick.example>', 'Your boat stove', 'The small boat stove is €1,780, fitting not included. We have it in stock.'),
    ('home', 13, 'Poêles Garance <devis@poelesgarance.example>', 'Devis poêle à bois', 'Poêle à bois pour votre péniche : 2 390 €, pose comprise. Livraison mi-janvier.'),
    ('home', 7, 'Zonnepont <planning@zonnepont.example>', 'Plaatsing zonnepanelen', 'We plaatsen de zonnepanelen op uw schip op dinsdag 22 december. Uw voorschot van € 900 is ontvangen, het saldo van € 1.350 betaalt u na de plaatsing.'),
    ('home', 14, 'Jachthaven De Sluis <kantoor@jachthavendesluis.example>', 'Liggeld 2027', 'Het liggeld voor de Marjolein is € 1.260 voor 2027, te betalen voor 31 januari.'),
    ('home', 13, 'Werf Van Loon <info@werfvanloon.example>', 'Romp geschilderd: betaald', 'Bedankt voor de betaling van € 1.940 voor het schilderen van de romp.'),
    ('home', 19, 'Anker Bootverzekering <polis@ankerverzekering.example>', 'Uw premie voor 2027', 'De premie voor uw schip gaat op 1 januari van € 312 naar € 338 per jaar.'),
    ('home', 15, 'Rederij Zomerzon <info@zomerzon.example>', 'Boottochten met korting', 'Boek nu een boottocht voor de zomer en krijg 15% korting.'),
    # house and shops
    ('home', 18, 'Telenova Mobiel <klanten@telenova.example>', 'Nieuw tarief', 'Vanaf 1 februari gaat je abonnement van € 22 naar € 24 per maand.'),
    ('home', 22, 'Cinébox <bonjour@cinebox.example>', 'Votre abonnement change', 'À partir du 15 janvier, votre abonnement passe de 11 € à 13 € par mois.'),
    ('home', 24, 'Lanificio Bora <clienti@lanificiobora.example>', 'Reso ricevuto', 'Abbiamo ricevuto il cappotto. Il rimborso di 89 € arriverà entro 14 giorni.'),
    ('home', 6, 'Papelaria Azul <loja@papelariaazul.example>', 'Encomenda enviada', 'A sua agenda 2027 (24 €) chega entre 15 e 17 de dezembro.'),
    ('home', 2, 'Speelgoed Pim <bestelling@speelgoedpim.example>', 'Uw bestelling is vertraagd', 'Het houten treintje (€ 42) komt pas op woensdag 23 december. Onze excuses.'),
    ('home', 1, 'Buchladen am Eck <versand@buchladenameck.example>', 'Versandbestätigung', 'Ihr Paket mit 3 Büchern (51 €) kommt am Mittwoch, den 16. Dezember.'),
    ('home', 21, 'Lampenloods <service@lampenloods.example>', 'Bezorgd', 'Je leeslamp (€ 67) is vandaag bezorgd.'),
    ('home', 3, 'Witgoed Snel <afspraak@witgoedsnel.example>', 'Monteur wasmachine', 'De monteur komt op woensdag 16 december tussen 8 en 12 uur voor storing E18. Voorrijkosten: € 45.'),
    ('home', 9, 'Tandarts Loosveld <praktijk@loosveld.example>', 'Herinnering afspraak', 'U hebt een afspraak op donderdag 17 december om 8.30 uur.'),
    ('home', 7, 'Coro Sottovoce <coro@sottovoce.example>', 'Concerto di Natale', 'Il concerto è domenica 20 dicembre alle 16. Ci troviamo alle 14:30, camicia bianca per tutti.'),
    ('home', 6, 'Kledingzaak Fien <club@kledingfien.example>', 'Gefeliciteerd Robin!', 'Voor je verjaardag krijg je 15% korting in al onze winkels.')]
THREADS = [  # account, the other one, title, [(days ago, by Robin, body)]
    ('work', 'Anouk Abeel <anouk.abeel@walvismuseum.example>', 'Factuur 2026-061', [(44, True, 'Dag Anouk, hier is factuur 2026-061 voor de huur van de toestellen: € 9.300, te betalen voor 30 november.'), (13, False, 'Dag Robin, de € 9.300 is vanochtend betaald.')]),
    ('work', 'Henrik Imbert <henrik.imbert@sorval.example>', 'Facture 2026-057', [(54, True, 'Bonjour Henrik, voici la facture 2026-057 : 1 980 €, échéance le 20 novembre.'), (17, True, 'Bonjour Henrik, petit rappel pour la facture 2026-057 de 1 980 €.'),
                                                                                       (12, False, 'Bonjour Robin, désolé pour le retard. Nous payons la semaine prochaine. Pouvez-vous m’envoyer une copie de la facture ?')]),
    ('work', 'Orla Ortega <orla.ortega@jardincimes.example>', 'Facture 2026-064', [(34, True, 'Bonjour Orla, voici la facture 2026-064 : 2 880 €, échéance le 10 décembre.'), (5, False, 'Bonjour Robin, nous avons payé la moitié aujourd’hui, 1 440 €. Le reste suit en janvier.')]),
    ('work', 'Ugo Tanner <ugo.tanner@villacorallo.example>', 'Fattura 2026-062', [(40, True, 'Ciao Ugo, ecco la fattura 2026-062: 1.250 €, scadenza 4 dicembre.')]),
    ('work', 'Thea Soler <thea.soler@museofaro.example>', 'Factura 2026-068', [(22, True, 'Hola Thea, aquí tienes la factura 2026-068: 7.400 €, vence el 22 de diciembre.')]),
    ('work', 'Ruth Quist <ruth.quist@museofaro.example>', 'Audioguías que no cargan', [(10, False, 'Hola Robin, seis audioguías no cargan desde ayer. ¿Qué hacemos?'), (9, True, 'Hola Ruth, os enviamos seis cargadores nuevos esta semana.'), (2, False, 'Hola Robin, los cargadores no han llegado todavía. ¿Sabes cuándo llegan?')]),
    ('work', 'Maud Mertens <maud.mertens@vermaat.example>', 'Verkeerde verdieping op de kaart', [(27, False, 'Dag Robin, de kaart in de audiogids toont de verkeerde verdieping.'), (26, True, 'Dag Maud, dat is vandaag opgelost. Kun je het nakijken?'), (25, False, 'Werkt weer, dank je!')]),
    ('work', 'Dirk Eskens <dirk.eskens@brindletrams.example>', 'Broken charging rack', [(19, False, 'Hi Robin, the charging rack we rented arrived broken. We would like our €480 back.'), (18, True, 'Hi Dirk, sorry about that. Let me look into it and come back to you.')]),
    ('work', 'Carmen Calvet <carmen.calvet@walvismuseum.example>', 'Offerte walviszaal', [(5, True, 'Dag Carmen, hier is de offerte voor de walviszaal: € 31.000 voor 150 toestellen en vier talen.'), (4, False, 'Dank je Robin, dat ziet er goed uit. De directie beslist op donderdag 17 december.')]),
    ('work', 'Burg Falkenried <verwaltung@falkenried.example>', 'Anfrage Audioguide', [(8, False, 'Guten Tag, wir suchen einen Audioguide für unsere Burg: 80 Geräte, Deutsch und Englisch, ab Mai 2027. Was würde das kosten?'), (7, True, 'Guten Tag, danke für Ihre Anfrage. Wir rechnen mit etwa 11.000 €. Dürfen wir am 12. Januar vorbeikommen?'), (4, False, 'Der 12. Januar um 10 Uhr passt uns gut. Bis dann!')])]
CHATS = {  # WhatsApp: name: [(days ago, by Robin, body)]
    'Fenna Goossens': [(11, True, 'Ha Fenna, jouw deel van de skiflat is 370 euro. Kun je dat overmaken?'), (10, False, 'Heb net 370 euro overgemaakt!'), (9, True, 'We vieren oudjaar op de boot, 31 december vanaf 19 uur. Kom je?'), (8, False, 'Leuk! We komen met twee. Ik breng oliebollen.')],
    'Karim Haddou': [(11, True, 'Hey Karim, your part of the ski flat is 370 euros. Can you send it?'), (10, False, 'Sure, I will send it after payday.'), (9, True, 'We are doing New Year’s Eve on the barge, 31 December from 7 pm. Coming?'), (9, False, 'Count me in! Just me. I will bring drinks. I don’t eat pork by the way.')],
    'Sofie Lambrecht': [(11, True, 'Coucou Sofie, ta part pour l’appartement au ski est de 370 euros. Tu peux me l’envoyer ?'), (9, False, 'Oui bien sûr, tu me redonnes ton numéro de compte ?'), (9, True, 'On fête le Nouvel An sur la péniche, le 31 dès 19 h. Tu viens ?'), (7, False, 'Désolée, le 31 on est chez mes parents. Une autre fois !')],
    'Nadia Cortés': [(9, True, 'Hola Nadia, celebramos Nochevieja en el barco, el 31 a partir de las 19 h. ¿Venís?'), (8, False, '¡Sí! Somos tres. Ojo, Luca es alérgico a los frutos secos.'), (6, True, '¿Puedes cuidar a Biscuit cuando vamos a esquiar, del 12 al 20 de febrero?'), (6, False, 'Claro, me encanta Biscuit. Son 18 € al día.')],
    'Paola Rinaldi': [(9, True, 'Ciao Paola, festeggiamo Capodanno sulla barca, il 31 dalle 19. Venite?'), (5, False, 'Veniamo in due! Porto il tiramisù.')],
    'Bruno Teixeira': [(9, True, 'Olá Bruno, passagem de ano no barco, dia 31 a partir das 19h. Vens?'), (7, False, 'Ainda não sei, digo-te até dia 20.')],
    'Karel Smit': [(12, True, 'Dag Karel, kun jij een kachel van Emberwick op de boot plaatsen?'), (11, False, 'Ja hoor, dat kan voor 350 euro, vanaf 10 januari.'), (9, True, 'Top, ik laat het weten. We vieren trouwens oudjaar op de boot, 31 december vanaf 19 uur. Kom je ook?')],
    'Papa': [(4, False, 'Kerstavond bij ons, 24 december om 18 uur. Breng jij het dessert mee?'), (4, True, 'Doe ik!')],
    'Mireille next door': [(2, False, 'Bonjour Robin, j’ai un paquet pour toi depuis hier.')]}
NOTES = {  # LinkedIn: (name, headline): [(days ago, by Robin, body)]
    ('Marit Solheim', 'Director at Polar House Museum'): [(2, False, 'Hi Robin, we run a small polar museum and would like audio guides next autumn, about 60 devices. What would that cost?')],
    ('Tijmen Baas', 'Sound editor'): [(5, False, 'Dag Robin, zoeken jullie nog iemand voor de geluidsmontage? Ik heb drie jaar ervaring en kan in april beginnen.')],
    ('Rafaela Couto', 'Voice actor, European Portuguese'): [(12, False, 'Olá Robin, faço voz em português europeu, 300 € por meia hora. Se precisar, diga.')],
    ('Eloise Hart', 'Host of The Quiet Room podcast'): [(9, False, 'Hi Robin, would you be a guest on our podcast on 26 January at 16:00?'), (8, True, 'Happy to! Send me the questions beforehand?'), (6, False, 'Will do, you get them in the first week of January.')],
    ('Oskar Brühl', 'Geschäftsführer at Klangweg Vertrieb'): [(6, False, 'Hallo Robin, wir würden eure Audioguides gern in Österreich verkaufen. Hast du im Januar Zeit für ein Gespräch?')]}
WISHES = [('whatsapp', 11, True), ('linkedin', 13, True), ('home', 5, False)]  # channel, how many, whether half of them got a thank you
PROMISES = [('mine', 'Carmen Calvet', 'send the floor plan of the whale hall', 1, 'open'), ('mine', 'Henrik Imbert', 'send a copy of the invoice', -4, 'open'), ('mine', 'Dirk Eskens', 'find out about the €480 for the rack', -7, 'open'), ('mine', 'Chiara Montanelli', 'send the slides for Turin', 25, 'open'),
            ('mine', 'Maud Mertens', 'fix the map', None, 'kept'), ('theirs', 'Joao Kuyper', 'deliver the English edit of the lighthouse', 2, 'open'), ('theirs', 'Nestor Novak', 'confirm the trail dates', -5, 'open'),
            ('theirs', 'Esra Ferro', 'return the loan devices', -9, 'open'), ('theirs', 'Eloise Hart', 'send the podcast questions', 24, 'open'), ('theirs', 'Katrin Kuyper', 'send the canal photos', None, 'kept')]
DOCS = [('Whale hall script v3', 'Noor Castellan', 3), ('Budget 2027', 'Els Vink', 6), ('Receiver comparison', 'Ruben Achterberg', 10), ('Audiowalk Days programme', 'Chiara Montanelli', 12), ('Style guide for voices', 'Noor Castellan', 27), ('Barge survey report', 'Karel Smit', 58)]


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
            out.append((channel, names[n], thanked and i % 2 == 0))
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
        linked(n, day(back), name, 'Good to connect.' if n % 2 else 'Thanks for the note, let’s talk soon.', headline)
    for n, (name, domain, back) in enumerate(at_orgs()):
        address = f'{name} <{name.split()[0].lower()}.{name.split()[1].lower()}@{domain}.example>'
        for late in (back + 9, back + 3, back):
            mail('work', day(late), address, 'Next steps', 'Here is where we are. More soon.', mine=late == back + 3, thread=f'org{n}')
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
        mail('home', dt.datetime(2026, month, 28, 9, tzinfo=dt.timezone.utc), 'Karavel Laadpas <facturen@karavel.example>', f'Laadoverzicht {MONTHS[month - 1]}', f'Je hebt in {MONTHS[month - 1]} 2026 de auto geladen voor € {euro},00 ({KWH[month - 1]} kWh). Het bedrag gaat automatisch van je rekening.')
    for n, (channel, name, thanked) in enumerate(wishes()):
        at, words = dt.datetime(2026, 12, 8, 8, tzinfo=dt.timezone.utc) + dt.timedelta(minutes=17 * n), ['Happy birthday, Robin! 🎂', 'Proficiat met je verjaardag!', 'Herzlichen Glückwunsch zum Geburtstag!', '¡Feliz cumpleaños, Robin!', 'Buon compleanno Robin!'][n % 5]
        if channel == 'whatsapp':
            chat(n, at, name, words)
            thanked and chat(n, at + dt.timedelta(hours=2), name, 'Thanks a lot, that is kind!', mine=True)
        elif channel == 'linkedin':
            linked(1000 + n, at, name, words, 'Consultant')
            thanked and linked(1000 + n, at + dt.timedelta(hours=1), name, 'Thanks a lot, that is kind!', mine=True)
        else:
            address = f'{name} <{name.replace(" ", ".").lower()}@post.example>'
            mail('home', at, address, 'Happy birthday!', words, thread=f'wish{n}')
            thanked and mail('home', at + dt.timedelta(hours=3), address, 'Re: Happy birthday!', 'Thanks a lot, that is kind!', mine=True, thread=f'wish{n}')
    for start, hours, title, who in meetings():
        add('cal', 'calendar.event', start, title, '', end_at=(start + dt.timedelta(hours=hours)).astimezone(dt.timezone.utc).isoformat(), status='confirmed',
            attendees=[dict(email='robin@lantern.example', self=True, responseStatus='accepted'), *(dict(email=a, displayName=n, responseStatus='accepted') for n, a in who)] if who else [])
    for title, who, back in DOCS:
        add('docs', 'docs.shared', day(back), title, f'{who} shared {title} with you.', file_id=f'f{back}', from_name=who, **{'from': f'{who} <{who.replace(" ", ".").lower()}@lantern-friends.example>'})
    for back in range(1, 121):  # the last five days are the last finished one again: the service has not measured them yet
        n = max(back, 6)
        add('rank', 'rankshift.day', dt.datetime.combine(day(back).date(), dt.time(), dt.timezone.utc), f'Lantern AI visibility, {day(back).date()}',
            f'Visibility: {34 - n / 8 + n % 4:.1f}%\nShare of voice: {13 - n / 30 + n % 3:.1f}%\nBy AI model: Orion {38 - n / 9:.1f}%, Vega {22 + n % 3:.1f}%\nCompetitors: Murmur {29 - n % 4:.1f}%, Earshot {9 + n / 10:.1f}%', brand='Lantern', day=str(day(back).date()))
    return out


def meetings():
    """[(start, hours, title, [(name, address)])]: eight weeks back, two ahead."""
    out, zone = [], zoneinfo.ZoneInfo(ZONE)
    monday = dt.datetime.fromisoformat(NOW).date()
    team = [('Noor Castellan', 'noor@lantern.example'), ('Ruben Achterberg', 'ruben@lantern.example')]
    who = {d: [(n, f'{n.split()[0].lower()}.{n.split()[1].lower()}@{d}.example') for n, o, _ in at_orgs() if o == d] for _, d, *_ in ORGS}
    for week in range(-8, 2):
        at = lambda d, h, m=0: dt.datetime.combine(monday + dt.timedelta(days=7 * week + d), dt.time(h, m), zone)  # noqa: E731, B023
        out.append((at(0, 9, 30), 1, 'Monday round', team))
        out.append((at(3, 13), .5, 'Script reading', team[:1]))
        if week % 2 == 0:
            out.append((at(2, 11), 1, 'Walvis progress call', who['walvismuseum'][:2]))
        if week % 3 == 0:
            out.append((at(1, 14), 2, 'Ahornberg castle walk-through', who['ahornberg'][:3]))
        if week % 4 == 1:
            out.append((at(1, 10), 1, 'Museo del Faro catch-up', who['museofaro'][:2]))
        out.append((at(1, 20), 2, 'Choir practice', []))
        for d in ((3, 6) if week % 2 else (6,)):
            out.append((at(d, 19 if d == 3 else 10), 1.5, 'Climbing', []))
    once = lambda m, d, h, mi=0, y=2026: dt.datetime(y, m, d, h, mi, tzinfo=zone)  # noqa: E731
    out += [(once(11, 24, 12, 30), 1.5, 'Lunch with Speicher Studio', who['speicherstudio']), (once(12, 9, 14), 1, 'Night safari site visit', who['kastanjehof']),
            (once(12, 16, 15), 1, 'Interview Clément Aubry', [('Clément Aubry', 'clement.aubry@courrier.example')]), (once(12, 21, 14), 1, 'Interview Greta Lindqvist', [('Greta Lindqvist', 'greta@lindqvist.example')]),
            (once(12, 17, 8, 30), .5, 'Dentist', []), (once(12, 17, 13, 15), .5, 'Call Headley Audio', [('Priya Headley', 'priya@headley-audio.example')]),
            (once(12, 18, 17), .75, 'Vet with Biscuit', []), (once(12, 18, 18, 30), 1.5, 'School play Wout', []), (once(12, 20, 16), 2, 'Choir concert', []),
            (once(1, 14, 9, y=2027), 56, 'Audiowalk Days, Turin', [])]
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
        for board, stages, about, moves in (('Museum deals', ['First talk', 'Site visit', 'Quote', 'Signed', 'Lost'], 'Museums that may buy an audio guide', PIPELINE), ('Recordings', ['Script', 'Voice', 'Edit', 'Live'], 'Audio tracks we are making', RECORDINGS),
                                            ('Barge Marjolein', ['Idea', 'Asking prices', 'Busy', 'Finished'], 'Fixing up our old barge', HOUSE)):
            graph.save_board(db, dict(name=board, stages=stages, about=about), day(100).isoformat())
            for project, given in moves.items():
                value, steps = given if isinstance(given, tuple) else (None, given)
                there = f'project:{graph.project_id(db, project, day(steps[0][0]).isoformat())}'
                for back, stage in steps:
                    graph.set_stage(db, there, stage, 'owner', day(back).isoformat(), board=board)
                if value:
                    db.execute('UPDATE projects SET value=? WHERE name=?', (value, project))
        goals.ensure(db)
        for text, area in (('Sign six new museums before the summer', 'work'), ('Speak enough Italian to give a tour in it', 'personal'), ('Swim in open water once a month', 'personal')):
            db.execute("INSERT INTO goals(text,area,status,importance,source,created_at,updated_at,confirmed_at) VALUES(?,?,'active','high','owner',?,?,?)", (text, area, day(50).isoformat(), now, day(50).isoformat()))
        routines.ensure(db)
        for n, (name, what) in enumerate((('Check unpaid invoices', 'Look which customers have not paid yet and list them'), ('Back up the recordings', 'Copy this week’s recordings to the archive'), ('Order dog food', 'Order 12 kg for Biscuit'))):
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
    out = [(4 + n * 3, 2 + n * 3, f'Call back {name}') for n, name in enumerate(people()[440:450])]
    out += [(12, 9, 'Book the train to Turin'), (30, 21, 'Order new charging cables'), (6, 5, 'Send Walvis the quote'), (20, 13, 'Pay the shipyard'), (9, 3, 'Choose a photo for the website'), (45, 40, 'Pay the ski flat deposit')]
    return out + [(3, None, 'Send Musée du Sel a quote'), (6, None, 'Pay Lucía Ferrán'), (10, None, 'Choose a stove for the barge'), (2, None, 'Make the slides for Turin'), (15, None, 'Renew the Vermaat maintenance contract'),
                  (1, None, 'Buy a present for Ada'), (24, None, 'Ask Brindle for the loan devices')]
