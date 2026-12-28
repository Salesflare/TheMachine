"""A made-up company and household: Robin Vale of Lantern Software. Everything is invented. build() fills a store."""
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

FIRST = 'Anouk Basil Carmen Dirk Esme Farid Gwen Henk Isla Joris Katja Luca Maren Nico Odile Piet Renske Silas Thea Viggo'.split()
LAST = 'Ashby Brandt Calder Dekker Evers Fontaine Garrido Hartog Inglis Janssens Kerr Lindqvist Moreau Novak Okafor Peeters Rossi Santos Teller Urban Verhoeven Wouters Young Zeller'.split()
EMOJI = {8: ' 🎭', 52: ' 🌿', 90: ' 🎟️ (he/him)'}
# group: [headline's role, ...] as people write them
JOBS = {
    'Founders and CEOs': ['Founder', 'Co-founder & CEO', 'CEO', 'Zaakvoerder', 'Gründerin', 'Fondateur', 'Managing Director', 'Geschäftsführerin'],
    'Sales': ['Head of Sales', 'Account Manager', 'Sales Director', 'Vertriebsleiterin', 'Business Development Manager', 'Chief Revenue Officer'],
    'Marketing': ['Marketing Manager', 'CMO', 'Head of Marketing', 'Responsable marketing', 'Brand Manager'],
    'Engineering': ['Software Engineer', 'CTO', 'Engineering Manager', 'Desarrolladora'],
    'Product and design': ['Product Manager', 'UX Designer', 'Head of Product'],
    'Finance': ['CFO', 'Financial Controller'], 'People and HR': ['HR Manager', 'Recruiter'], 'Consulting': ['Consultant', 'Senior Advisor']}
SHARE = dict(zip(JOBS, (70, 55, 50, 35, 20, 12, 12, 18)))  # of the 300 LinkedIn people; the other 28 write only a slogan
SLOGANS = ['Making culture easy to visit', 'Asks too many questions', 'Doing the simple things well', 'Lifelong learner | Runner | Cook', 'Less queueing, more looking']
FIRMS = ['Amberline', 'Birch & Bell', 'Corvid Media', 'Dune Digital', 'Eastmoor', 'Fernhill Group', 'Gullwing', 'Holloway Arts', 'Ironbridge', 'Jetty Labs']
# name, domain, industry, country, city, people, days since the last mail with them
ORGS = [('Marlow Museum', 'marlowmuseum', 'Museums', 'BE', 'Bruges', 5, 4), ('Theater De Vlieger', 'devlieger', 'Performing arts', 'NL', 'Rotterdam', 4, 11), ('Aquarium Nordlicht', 'nordlicht', 'Attractions', 'DE', 'Kiel', 4, 27),
        ('Festival Cigale', 'cigale', 'Events', 'FR', 'Avignon', 3, 6), ('Hopper Cycles', 'hoppercycles', 'Retail', 'NL', 'Groningen', 3, 52), ('Casa Tresillo', 'casatresillo', 'Performing arts', 'ES', 'Seville', 2, 17),
        ('Castello Verdino', 'castelloverdino', 'Museums', 'IT', 'Turin', 2, 110), ('Quinta do Farol', 'quintadofarol', 'Wine', 'PT', 'Porto', 2, 75), ('Selwyn Gardens', 'selwyngardens', 'Attractions', 'GB', 'York', 2, 140),
        ('Brightwater Pools', 'brightwater', 'Leisure', 'BE', 'Namur', 1, 190), ('Kessler & Roth', 'kesslerroth', 'Legal services', 'DE', 'Cologne', 1, 38), ('Tandem Accounting', 'tandem', 'Accounting', 'BE', 'Brussels', 1, 2)]
TAGGED = {'Ambassador': [3, 14, 25], 'Supplier': [28, 29]}  # numbers in PEOPLE at organizations
PIPELINE = {  # name: (value, [(days ago, stage)])
    'Marlow Museum ticketing': (32000, [(70, 'First talk'), (41, 'Trial'), (5, 'Offer')]), 'De Vlieger season passes': (14500, [(48, 'First talk'), (13, 'Trial')]), 'Nordlicht group bookings': (21000, [(33, 'First talk')]),
    'Cigale festival entry': (8800, [(90, 'First talk'), (62, 'Trial'), (36, 'Offer'), (7, 'Signed')]), 'Casa Tresillo box office': (5200, [(18, 'First talk'), (3, 'Trial')]), 'Hopper demo days': (3900, [(85, 'First talk'), (55, 'Offer'), (24, 'Lost')]),
    'Castello Verdino audio tours': (11000, [(95, 'First talk'), (76, 'Trial')]), 'Selwyn Gardens memberships': (16400, [(88, 'First talk'), (60, 'Trial'), (47, 'Offer'), (29, 'Signed')])}
FAIR = {'Bouncy castle': [(45, 'To arrange'), (22, 'Asked'), (8, 'Confirmed')], 'Pancake stand': [(45, 'To arrange'), (12, 'Asked')], 'Raffle prizes': [(45, 'To arrange')],
        'Permit from the town': [(45, 'To arrange'), (38, 'Asked'), (16, 'Confirmed'), (2, 'Done')], 'Live band': [(28, 'To arrange'), (9, 'Asked')], 'First aid post': [(20, 'To arrange')]}
TEAM = [('Sanne Quist', 'sanne@lantern.example'), ('Milan Roosen', 'milan@lantern.example')]
MONTHS = [['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november'], ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre']]
DAYCARE = [412, 388, 436, 351, 402, 379, 214, 96, 405, 447, 398]
DAYCARE_WORDS = [('Factuur opvang {month}', 'Beste ouders, de opvang van Mats in {month} 2026 kost {euro},00 euro. Dit bedrag wordt automatisch van uw rekening gehaald.'),
                 ('Garde de Mats : facture de {month}', 'Chers parents, la garde de Mats pour {month} 2026 s’élève à {euro},00 €. Le montant est prélevé automatiquement.')]
MAIL = [  # account, days ago, from, title, body
    # the car
    ('home', 301, 'Garage Zwaan <werkplaats@garagezwaan.example>', 'Factuur Z-2203', 'Bandenwissel en balanceren van uw Peugeot: € 94,50. Betaald met de kaart aan de balie, bedankt.'),
    ('home', 272, 'Umbra Insurance <policies@umbra.example>', 'Your car policy for the coming year', 'Your car insurance has been renewed until 16 March 2027. The premium of €612.40 for the year was taken from your account today.'),
    ('home', 240, 'Umbra Insurance <policies@umbra.example>', 'You drove less than expected', 'Because you drove fewer kilometres last year we have paid back €36.00 of your car premium.'),
    ('home', 176, 'Garage Zwaan <werkplaats@garagezwaan.example>', 'Uw auto is klaar', 'De remblokken en schijven vooraan zijn vervangen. Totaal 368,20 euro, werkuren inbegrepen. De betaling is goed ontvangen.'),
    ('home', 149, 'Stad Zonderwijk <parkeren@zonderwijk.example>', 'Retributie parkeren', 'Uw wagen stond op 14 juli zonder ticket in de Havenstraat. De retributie bedraagt € 40,00. We hebben uw betaling ontvangen, het dossier is gesloten.'),
    ('home', 81, 'Autokeuring Ring Zuid <balie@ringzuid.example>', 'Bewijs van uw keuring', 'Uw voertuig is goedgekeurd tot 24 september 2027. Betaald: € 58,30.'),
    ('home', 34, 'Garage du Canal <atelier@garageducanal.example>', 'Facture : montage pneus hiver', 'Montage de vos quatre pneus hiver et stockage des pneus été : 102,00 €, réglé par carte. Merci de votre visite.'),
    ('home', 27, 'Tyre Town <deals@tyretown.example>', 'Winter tyres: a full set from €236!', 'Only this week: four winter tyres for your car from €236, mounting included. Order now.'),
    ('home', 11, 'Garage Zwaan <werkplaats@garagezwaan.example>', 'Offerte distributieriem', 'Zoals besproken: de distributieriem en waterpomp vervangen kost € 745,00. De offerte is geldig tot 15 januari. Laat u weten of we een dag mogen inplannen?'),
    # the cat
    ('home', 298, 'Dierenkliniek Het Pootje <balie@hetpootje.example>', 'Rekening consult Miso', 'Jaarlijkse vaccinatie en controle van kat Miso: € 64,00. Voldaan.'),
    ('home', 183, 'Clinique vétérinaire Patte d’Or <accueil@pattedor.example>', 'Votre visite en urgence du dimanche', 'Consultation d’urgence et radio pour Miso : 138,50 €, payé sur place. Bon rétablissement à votre chat.'),
    ('home', 94, 'Brokkenbaas <bestelling@brokkenbaas.example>', 'Bedankt voor je bestelling', 'Twee zakken kattenbrokken van 6 kg, samen € 36,80. We leveren morgen.'),
    ('home', 58, 'Dierenkliniek Het Pootje <balie@hetpootje.example>', 'Ontwormingstabletten Miso', 'De tabletten zijn afgehaald. Bedrag: 41,20 euro, betaald aan de balie.'),
    ('home', 32, 'Snuffelshop <nieuws@snuffelshop.example>', 'Krabpalen nu € 29,95', 'Voor elke kat een krabpaal, deze week in de aanbieding.'),
    # heat pump
    ('home', 29, 'Warmte & Co <offerte@warmteenco.example>', 'Uw offerte voor een warmtepomp', 'Voor uw woning rekenen we € 11.900 voor de warmtepomp, plaatsing inbegrepen. Geldig tot 15 januari 2027. We kunnen starten in maart.'),
    ('home', 21, 'Klimavent <devis@klimavent.example>', 'Devis pompe à chaleur', 'Suite à notre visite, notre prix est de 13 450 €, installation et mise en service comprises. Devis valable jusqu’au 31 décembre 2026.'),
    ('home', 18, 'Klimavent <devis@klimavent.example>', 'Devis pompe à chaleur', 'L’unité extérieure fait 38 dB à trois mètres. Nous vous enverrons le rapport de bruit.'),
    ('home', 13, 'SunDeals <promo@sundeals.example>', 'Heat pumps from €6,999', 'The biggest sale of the year. Heat pumps from €6,999, installation not included. Click for your discount.'),
    ('home', 10, 'Premieloket <info@premieloket.example>', 'Premie voor uw warmtepomp', 'U kunt een premie van € 2.400 krijgen. Vraag ze aan na de plaatsing, ten laatste zes maanden na de factuur.'),
    ('home', 7, 'Nordwind Haustechnik <buero@nordwind.example>', 'Unser Besuch wegen der Wärmepumpe', 'Vielen Dank für den Termin am Freitag. Das Angebot mit dem Preis schicken wir Ihnen in der Woche vom 14. Dezember.'),
    # the skiing week, Lisbon and a hotel that fell through
    ('home', 50, 'Chalet Les Marmottes <sejour@lesmarmottes.example>', 'Votre réservation du 13 au 20 février', 'Le chalet est réservé pour quatre personnes du 13 au 20 février 2027. Prix total : 1 340 €. Acompte de 402 € bien reçu, le solde de 938 € est à payer avant le 10 janvier.'),
    ('home', 46, 'Rail Azur <billets@railazur.example>', 'Vos billets Bruxelles - Cluses', 'Quatre places, aller le 13 février à 7h17, retour le 20 février à 14h42. Payé : 268,00 €.'),
    ('home', 26, 'Snow School Bonhomme <hello@bonhomme.example>', 'Lessons for Noor and Mats', 'Both children are booked in for 15 to 19 February, mornings from 9:15. We received your payment of €310.00.'),
    ('home', 37, 'Hotel Spreebogen <buchung@spreebogen.example>', 'Buchungsbestätigung 14.-16. Januar', 'Wir freuen uns auf Sie in Berlin: ein Doppelzimmer vom 14. bis 16. Januar 2027, 318,00 €, bereits bezahlt.'),
    ('home', 15, 'Hotel Spreebogen <buchung@spreebogen.example>', 'Ihre Stornierung', 'Ihre Buchung vom 14. bis 16. Januar ist storniert. Sie erhalten 318,00 € innerhalb von 14 Tagen zurück.'),
    ('work', 33, 'Venue Tech Days <tickets@venuetechdays.example>', 'Your ticket for Lisbon', 'See you at Venue Tech Days on 27 and 28 January 2027 in Lisbon. One ticket, €290.00, paid by card.'),
    ('work', 22, 'Albatross Air <booking@albatross.example>', 'Booking QX7T4: Brussels - Lisbon', 'Out on 27 January at 07:05, back on 29 January at 18:15. Total €186.40, paid.'),
    ('work', 20, 'Hotel Ondina <reservas@ondina.example>', 'Confirmação da reserva', 'Quarto individual em Lisboa de 27 a 29 de janeiro, duas noites, 342,00 € no total. O pagamento é feito no hotel.'),
    ('work', 8, 'Hotel Ondina <novidades@ondina.example>', 'Lisboa no inverno desde 79 €', 'Quartos desde 79 € por noite em fevereiro. Reserve já.'),
    # children
    ('home', 97, 'Judoclub Kano <club@judokano.example>', 'Lidgeld nieuw seizoen', 'Het lidgeld van Noor voor 2026-2027 is € 165. We hebben het goed ontvangen, tot op de mat!'),
    ('home', 88, 'Zwemschool Spetter <info@zwemschoolspetter.example>', 'Zwemles Mats', 'Mats is ingeschreven voor tien lessen op zaterdag. Betaald: 120 euro.'),
    ('home', 75, 'Kinderdagverblijf De Otter <factuur@deotter.example>', 'Terugbetaling sluitingsdagen', 'We waren in september twee dagen dicht. We hebben € 52,00 teruggestort op uw rekening.'),
    ('home', 12, 'Judoclub Kano <club@judokano.example>', 'Tornooi op 17 januari', 'Noor mag meedoen op zondag 17 januari 2027. Weging om 9.30 uur in de sporthal, we rekenen op u om te rijden.'),
    ('home', 10, 'École De Vlinder <secretariaat@devlinder.example>', 'Oudercontact Noor', 'Het oudercontact voor Noor is op donderdag 17 december om 19.20 uur in lokaal 4.'),
    ('home', 6, 'École De Vlinder <secretariaat@devlinder.example>', 'Uitstap naar het planetarium', 'De klas van Noor gaat op 14 januari naar het planetarium. Gelieve € 14 te betalen voor 18 december.'),
    ('home', 3, 'École De Vlinder <secretariaat@devlinder.example>', 'Jour sans école', 'Le vendredi 8 janvier 2027, il n’y a pas d’école : journée pédagogique. La garderie est fermée aussi.'),
    ('home', 2, 'Judoclub Kano <club@judokano.example>', 'Geen training in de kerstvakantie', 'Op woensdag 23 en 30 december is er geen judo. We starten opnieuw op 6 januari.'),
    # appointments
    ('home', 19, 'Tandarts Molenaar <praktijk@tandartsmolenaar.example>', 'Uw afspraak', 'We verwachten u op dinsdag 12 januari 2027 om 8.30 uur voor uw jaarlijkse controle.'),
    ('home', 5, 'Orthodontie Sourire <rdv@sourire.example>', 'Rendez-vous de Noor', 'Noor est attendue le mercredi 6 janvier 2027 à 16h10 pour ses premières photos.'),
    ('home', 4, 'Optiek Helder <afspraak@optiekhelder.example>', 'Afspraak gaat niet door', 'Uw oogmeting van vrijdag 18 december gaat niet door, de opticien is ziek. Wilt u online een nieuwe dag kiezen?'),
    # parcels
    ('home', 6, 'Keramik Kontor <service@keramikkontor.example>', 'Bestellung storniert', 'Die blaue Schale ist leider ausverkauft. Wir haben Ihre Bestellung storniert und erstatten 48,00 € in den nächsten Tagen.'),
    ('home', 5, 'PakketPijl <bezorging@pakketpijl.example>', 'Uw pakket is bezorgd', 'Het pakket van Wolwinkel is op 9 december afgegeven bij de buren op nummer 14.'),
    ('home', 4, 'Speelhuis <orders@speelhuis.example>', 'Your order 5521', 'Thank you. The wooden train set (€64.90, paid) leaves our warehouse this week and should reach you on Monday 21 December.'),
    ('home', 3, 'Radhaus Blitz <versand@radhausblitz.example>', 'Ihr Fahrradhelm kommt später', 'Der Helm ist verspätet. Wir liefern jetzt voraussichtlich am 8. Januar 2027.'),
    ('home', 2, 'Colis Éclair <suivi@coliseclair.example>', 'Votre colis arrive jeudi', 'Le colis de Maison Lune (une lampe) sera livré le jeudi 17 décembre entre 13h et 17h.'),
    ('home', 1, 'PakketPijl <bezorging@pakketpijl.example>', 'Morgen of overmorgen?', 'Uw pakket van Boekenvos komt dinsdag 15 december tussen 10 en 12 uur. Niet thuis? Kies een andere dag.'),
    ('home', 41, 'Schoenhoek <retour@schoenhoek.example>', 'Je retour is verwerkt', 'We hebben de laarzen ontvangen en € 79,95 teruggestort.'),
    # the storm damage
    ('home', 56, 'Umbra Insurance <claims@umbra.example>', 'Claim HB-3307: shed roof', 'We registered your claim for the storm damage to your shed on 17 October. An expert will visit on 28 October.'),
    ('home', 30, 'Umbra Insurance <claims@umbra.example>', 'Claim HB-3307: shed roof', 'The damage was set at €980. After your own share of €250 we paid €730.00 into your account today. The claim is closed.'),
    # what Lantern pays
    ('work', 103, 'Cloudbarn <billing@cloudbarn.example>', 'Invoice CB-0826', 'Hosting for August 2026: €218.40. Charged to your card.'),
    ('work', 73, 'Cloudbarn <billing@cloudbarn.example>', 'Invoice CB-0926', 'Hosting for September 2026: €231.10. Charged to your card.'),
    ('work', 42, 'Cloudbarn <billing@cloudbarn.example>', 'Invoice CB-1026', 'Hosting for October 2026: €244.80. Charged to your card.'),
    ('work', 12, 'Cloudbarn <billing@cloudbarn.example>', 'Invoice CB-1126', 'Hosting for November 2026: €259.30. Charged to your card.'),
    ('work', 9, 'Cloudbarn <news@cloudbarn.example>', 'Our prices from 1 February', 'From 1 February 2027 hosting becomes 8% more expensive. You don’t have to do anything.'),
    ('work', 66, 'Trazo <facturas@trazo.example>', 'Factura de su licencia anual', 'Licencia de diseño Trazo para tres personas, un año: 156,00 €. Pagado con tarjeta.'),
    ('work', 16, 'Rackly <sales@rackly.example>', 'Hosting from €99 a month', 'Move to Rackly and pay from €99 a month. First month free.'),
    # what customers paid
    ('work', 49, 'Bank Meridiaan <berichten@meridiaan.example>', 'Betaling ontvangen', 'U ontving € 6.150,00 van Selwyn Gardens, mededeling 2026-098.'),
    ('work', 35, 'Bank Meridiaan <berichten@meridiaan.example>', 'Betaling ontvangen', 'U ontving € 8.000,00 van Marlow Museum, mededeling 2026-104.'),
    ('work', 5, 'Bank Meridiaan <berichten@meridiaan.example>', 'Betaling ontvangen', 'U ontving € 2.000,00 van Theater De Vlieger, mededeling 2026-109 deel 1.'),
    ('work', 16, 'Henk Hartog <henk.hartog@devlieger.example>', 'Factuur 2026-109', 'Dag Robin, we betalen deze in twee keer: 2.000 euro begin december en de rest in januari. Is dat goed?'),
    ('work', 9, 'Katja Kerr <katja.kerr@nordlicht.example>', 'Rechnung 2026-112', 'Hallo Robin, auf der Rechnung steht eine falsche USt-ID. Können Sie uns eine korrigierte schicken? Vorher können wir nicht zahlen.'),
    # customers: praise, problems, questions
    ('work', 44, 'Maren Moreau <maren.moreau@nordlicht.example>', 'Tickets im Handy', 'Unsere Besucher möchten ihre Tickets in der Wallet auf dem Handy speichern. Geht das bei euch?'),
    ('work', 31, 'Basil Calder <basil.calder@castelloverdino.example>', 'Pagina lenta', 'Ciao Robin, la pagina delle audioguide ci mette quasi dieci secondi ad aprirsi. Potete guardare?'),
    ('work', 28, 'Farid Garrido <farid.garrido@selwyngardens.example>', 'No more queue', 'Just to say: since we switched to Lantern the queue at the gate is gone, and our members love the new cards. Best decision of the year.'),
    ('work', 24, 'Silas Santos <silas.santos@hoppercycles.example>', 'Demo days', 'Hi Robin, we have decided not to go on with Lantern. We only run three demo days a year and a simple form is enough for us. Thanks for your time.'),
    ('work', 23, 'Anouk Ashby <anouk.ashby@marlowmuseum.example>', 'Scanner weigert kinderkaartjes', 'Dag Robin, sinds vanochtend weigert de scanner aan de ingang alle kinderkaartjes. Er staat een rij. Kan je snel kijken?'),
    ('work', 21, 'Anouk Ashby <anouk.ashby@marlowmuseum.example>', 'Scanner weigert kinderkaartjes', 'Alles werkt weer. Super snel opgelost, dank je wel!'),
    ('work', 19, 'Nico Novak <nico.novak@cigale.example>', 'Billets dans le téléphone', 'Bonjour Robin, est-ce que les festivaliers pourront garder leur billet dans le wallet de leur téléphone cet été ?'),
    ('work', 12, 'Dirk Evers <dirk.evers@quintadofarol.example>', 'Exportar as reservas', 'Olá Robin, é possível exportar as reservas das provas de vinho para uma folha de cálculo? Precisamos disso para o fecho do ano.'),
    ('work', 6, 'Gwen Garrido <gwen.garrido@devlieger.example>', 'Twee prijzen voor één voorstelling', 'Hoi Robin, kunnen we voor dezelfde voorstelling een prijs voor abonnees en een gewone prijs instellen? We willen het voor nieuwjaar klaar hebben.'),
    ('work', 5, 'Odile Okafor <odile.okafor@cigale.example>', 'Merci !', 'Bonjour Robin, toute l’équipe adore l’application aux portes. L’installation était vraiment simple, bravo à vous.'),
    ('work', 4, 'Esme Evers <esme.evers@marlowmuseum.example>', 'Tickets in the phone wallet', 'Hi Robin, visitors keep asking whether they can save their ticket in the wallet on their phone. Is that coming?'),
    ('work', 3, 'Luca Lindqvist <luca.lindqvist@nordlicht.example>', 'Buchungsseite nicht erreichbar', 'Guten Morgen Robin, unsere Testseite für Gruppenbuchungen war gestern Abend fast 40 Minuten nicht erreichbar. Woran lag das?'),
    ('work', 25.9, 'Isla Janssens <isla.janssens@kesslerroth.example>', 'Contract Marlow Museum', 'Two remarks on the draft: the liability cap is missing, and the notice period should be three months. With those two it is ready to sign.'),
    ('work', 2, 'Joris Kerr <joris.kerr@tandem.example>', 'Jaareinde: wat ik nog nodig heb', 'Dag Robin, voor het jaareinde heb ik nog drie dingen nodig: de kastickets van oktober en november, de kilometerlijst en het contract van Trazo. Graag tegen vrijdag 18 december.'),
    ('work', 24, 'GrowFast <hello@growfast.example>', 'We love Lantern!', 'Amazing product! We help companies like yours get 300 leads a month. Shall we plan a call?'),
    # people who want to work here
    ('work', 25, 'Oskar Nyman <oskar@nyman.example>', 'Open application: developer', 'Hello, I am a backend developer with eight years of experience and would love to build with you. My CV is attached.'),
    ('work', 20, 'Yusuf Adlam <yusuf@adlam.example>', 'Support colleague', 'Hello Robin, I would like to apply for the support job. I did five years of support at a theatre chain and speak English, Dutch and Arabic.'),
    ('work', 17, 'Mireille Caron <mireille@caron.example>', 'Candidature au poste de support', 'Bonjour, je souhaite postuler au poste de support client. J’ai travaillé trois ans à l’accueil d’un musée. Disponible dès février.'),
    ('work', 15, 'Pietro Lanza <pietro@lanza.example>', 'Candidatura assistenza clienti', 'Buongiorno, mi candido per il posto di assistenza clienti. Ho due anni di esperienza in un call center.'),
    ('work', 13, 'Stefan Brückner <stefan@brueckner.example>', 'Bewerbung als Support-Mitarbeiter', 'Guten Tag, hiermit bewerbe ich mich auf die Support-Stelle. Ich habe vier Jahre Kassensysteme betreut und könnte am 1. März anfangen.'),
    ('work', 4, 'Pietro Lanza <pietro@lanza.example>', 'Candidatura assistenza clienti', 'Buongiorno, ho accettato un altro lavoro e ritiro la mia candidatura. Grazie lo stesso.'),
    ('work', 14, 'TalentRocket <team@talentrocket.example>', 'Five support candidates ready for you', 'We have five excellent support people for you, from €2,900 per hire. Interested?'),
    # invitations
    ('home', 18, 'Lucía Prado <lucia@prado.example>', '¡Nos casamos!', 'Querido Robin: nos casamos el sábado 12 de junio de 2027 en Granada y nos encantaría que vinieras. Dinos algo antes del 1 de marzo.'),
    ('work', 7, 'Museum Night Bruges <invite@museumnight.example>', 'Invitation: opening of Museum Night', 'You are invited to the opening on Thursday 21 January 2027 at 18:30 in Bruges. Please let us know before 8 January whether you come.'),
    ('home', 9, 'Leesgroep Zonderwijk <groep@leesgroep.example>', 'Volgende keer', 'We lezen “De stille haven” en komen samen op maandag 11 januari om 20 uur bij Marijke.')]
SENT = [  # what Robin wrote: account, days ago, to, title, body
    ('home', 20, 'Klimavent <devis@klimavent.example>', 'Re: Devis pompe à chaleur', 'Bonjour, merci pour le devis. Quel est le niveau de bruit de l’unité extérieure ?'),
    ('work', 75, 'Farid Garrido <farid.garrido@selwyngardens.example>', 'Invoice 2026-098', 'Hi Farid, here is invoice 2026-098 for €6,150.00, to be paid by 30 October 2026.'),
    ('work', 62, 'Dirk Dekker <dirk.dekker@marlowmuseum.example>', 'Factuur 2026-104', 'Dag Dirk, hierbij factuur 2026-104 van € 8.000,00, te betalen voor 12 november 2026.'),
    ('work', 53, 'Thea Teller <thea.teller@hoppercycles.example>', 'Invoice 2026-107', 'Hi Thea, here is invoice 2026-107 for €975.00 for the set-up, to be paid by 21 November 2026.'),
    ('work', 48, 'Henk Hartog <henk.hartog@devlieger.example>', 'Factuur 2026-109', 'Dag Henk, hierbij factuur 2026-109 van € 3.625,00, te betalen voor 26 november 2026.'),
    ('work', 40, 'Katja Kerr <katja.kerr@nordlicht.example>', 'Rechnung 2026-112', 'Hallo Katja, anbei die Rechnung 2026-112 über 5.250,00 €, zahlbar bis zum 4. Dezember 2026.'),
    ('work', 10, 'Thea Teller <thea.teller@hoppercycles.example>', 'Re: Invoice 2026-107', 'Hi Thea, a small reminder: invoice 2026-107 of €975.00 is still open. Could you have a look?'),
    ('work', 6, 'Piet Peeters <piet.peeters@cigale.example>', 'Facture 2026-117', 'Bonjour Piet, voici la facture 2026-117 de 4 400,00 € (première moitié), à payer avant le 7 janvier 2027.'),
    ('work', 15.8, 'Henk Hartog <henk.hartog@devlieger.example>', 'Re: Factuur 2026-109', 'Dag Henk, dat is goed. De rest dan graag voor 15 januari.'),
    ('work', 43, 'Maren Moreau <maren.moreau@nordlicht.example>', 'Re: Tickets im Handy', 'Hallo Maren, noch nicht, aber es steht für das Frühjahr auf dem Plan.'),
    ('work', 30, 'Basil Calder <basil.calder@castelloverdino.example>', 'Re: Pagina lenta', 'Ciao Basil, trovato: le immagini erano troppo grandi. Da ieri sera la pagina si apre in un secondo.'),
    ('work', 27.5, 'Farid Garrido <farid.garrido@selwyngardens.example>', 'Re: No more queue', 'Farid, you made my day. May we quote you on our site?'),
    ('work', 23, 'Silas Santos <silas.santos@hoppercycles.example>', 'Re: Demo days', 'Hi Silas, a pity, but I understand. Thanks for telling me so clearly.'),
    ('work', 22, 'Anouk Ashby <anouk.ashby@marlowmuseum.example>', 'Re: Scanner weigert kinderkaartjes', 'Dag Anouk, gevonden en hersteld. Kan je de scanner opnieuw opstarten?'),
    ('work', 18, 'Nico Novak <nico.novak@cigale.example>', 'Re: Billets dans le téléphone', 'Bonjour Nico, oui, c’est prévu pour le printemps, donc avant le festival.'),
    ('work', 25, 'Isla Janssens <isla.janssens@kesslerroth.example>', 'Re: Contract Marlow Museum', 'Thanks Isla, I will put both in.'),
    ('work', 18, 'Yusuf Adlam <yusuf@adlam.example>', 'Re: Support colleague', 'Hello Yusuf, we would like to meet you. Does Tuesday 15 December at 15:00 suit you?'),
    ('work', 11, 'Stefan Brückner <stefan@brueckner.example>', 'Re: Bewerbung als Support-Mitarbeiter', 'Guten Tag Stefan, gern lernen wir Sie kennen. Passt Ihnen Freitag, 18. Dezember um 11 Uhr?')]
CHATS = [  # WhatsApp: days ago, with whom, whether Robin wrote it, text
    (15, 'Joost Thermo Polder', False, 'Dag Robin, voor de warmtepomp kom ik uit op 10.780 euro met plaatsing. De elektriciteit is niet inbegrepen, reken op 900 euro extra. Prijs geldt tot 10 januari.'),
    (8, 'Lotte Baeten', True, 'Hoi Lotte, we kopen samen een cadeau voor juf Greet. Kan je mij 18 euro sturen? Groetjes, Robin'),
    (8, 'Karim Aziz', True, 'Hoi Karim, we kopen samen een cadeau voor juf Greet. Kan je mij 18 euro sturen? Groetjes, Robin'),
    (8, 'Sofie Maes', True, 'Hoi Sofie, we kopen samen een cadeau voor juf Greet. Kan je mij 18 euro sturen? Groetjes, Robin'),
    (8, 'Bram Nijs', True, 'Hoi Bram, we kopen samen een cadeau voor juf Greet. Kan je mij 18 euro sturen? Groetjes, Robin'),
    (8, 'Elena Ruiz', True, 'Hola Elena, compramos juntos un regalo para la profe Greet. ¿Me puedes enviar 18 euros? Robin'),
    (7.8, 'Lotte Baeten', False, 'Net overgeschreven, leuk idee!'),
    (7.7, 'Karim Aziz', False, 'Goed plan, ik doe het morgen.'),
    (6, 'Sofie Maes', False, 'Done, 18 euro onderweg naar jou.'),
    (5, 'Elena Ruiz', False, 'Ya te lo he enviado. ¡Gracias por organizarlo!'),
    (9, 'Tine Vale', False, 'Kerst is bij ons dit jaar, 25 december vanaf 18u. Breng jij het dessert mee?'),
    (8.9, 'Tine Vale', True, 'Leuk! Dessert komt in orde.'),
    (4, 'Marco Bellini', False, 'Ciao Robin! Sabato 19 dicembre alle 20 inauguriamo la casa nuova. Vieni anche tu con la famiglia? Fammi sapere.'),
    (10, 'Claire Dubois', False, 'Bonjour voisin ! On fait un verre de nouvel an le samedi 9 janvier à 17h. Tu viens ?'),
    (9.8, 'Claire Dubois', True, 'Avec plaisir, on sera là !'),
    (24, 'Claire Dubois', True, 'Claire, on part au ski du 13 au 20 février. Tu pourrais nourrir Miso ?'),
    (23.8, 'Claire Dubois', False, 'Oui, mais seulement à partir du 17 février.'),
    (22, 'Owen Pell', True, 'Hi Owen, could you feed Miso from 13 to 16 February? We are skiing.'),
    (21.7, 'Owen Pell', False, 'Sure, no problem. Leave me the key.'),
    (3, 'Owen Pell', False, 'Bad news: game night on Friday 18 December is cancelled, half of us are ill. We will pick a new date in January.'),
    (2, 'Kine Bas', False, 'Dag Robin, je afspraak voor je schouder is woensdag 16 december om 17.30 uur. Breng het voorschrift mee.'),
    (8, 'Joke Vermaat', False, 'Dag Robin, ik kreeg je nummer van Sanne. Ik wil graag solliciteren voor de job bij support. Ik werk nu zes jaar bij een reisbureau. Mag ik mijn cv sturen?'),
    (14, 'Dirk Dekker', False, 'Robin, de avondopening was een succes: 640 tickets gescand zonder één probleem. Knap werk van jullie.'),
    (6, 'Loodgieter Ferre', False, 'De lekkende kraan is hersteld. Dat is 85 euro, mag cash of via overschrijving. Mvg Ferre'),
    (1, 'Fatima Haddad', False, 'Hi Robin, do you still have my drill? I need it next weekend.')]
LINKED = [  # LinkedIn: days ago, with whom, their headline, whether Robin wrote it, text
    (10, 'Viggo Urban', 'Director at Casa Tresillo', False, 'Hola Robin, la prueba va de maravilla. Nuestra taquilla nunca había sido tan rápida. ¡Gran trabajo!'),
    (9.5, 'Viggo Urban', 'Director at Casa Tresillo', True, '¡Gracias, Viggo! Me alegra mucho.'),
    (11, 'Inês Falcão', 'Customer support specialist', False, 'Olá Robin, vi a vossa vaga de apoio ao cliente e gostaria de me candidatar. Falo português, inglês e francês.'),
    (8, 'Helga Storm', 'Program lead at Kulturforum', False, 'Hallo Robin, wir suchen noch jemanden für unser Podium über digitale Museen am 4. Februar in Köln. Hätten Sie Lust?'),
    (13, 'Brent Colby', 'SEO expert | 10x your traffic', False, 'Love what Lantern does! I can bring you to page one of Google for €499 a month.'),
    (6, 'Agnès Rivoire', 'Journalist at Scène Pro', False, 'Bonjour Robin, je prépare un article sur la billetterie des petits musées. Auriez-vous vingt minutes avant le 22 décembre ?'),
    (5.5, 'Agnès Rivoire', 'Journalist at Scène Pro', True, 'Bonjour Agnès, volontiers. Je vous propose un moment cette semaine.'),
    (17, 'Tomás Beltrán', 'Operations at Museo del Faro', False, 'Hola Robin, llevamos un museo pequeño en Cádiz y buscamos un sistema de entradas. ¿Cuánto cuesta Lantern?')]
ONCE = [  # days ago (below zero: still to come), hour, minute, hours, title, guests: organizations or (name, address)
    (32, 14, 0, 1, 'Nordlicht first call', ['nordlicht']), (17, 11, 0, 1, 'Casa Tresillo demo', ['casatresillo']), (-1, 15, 0, 1, 'Interview Yusuf Adlam', [('Yusuf Adlam', 'yusuf@adlam.example'), TEAM[0]]),
    (-2, 14, 0, 1.5, 'Festival Cigale kick-off', ['cigale']), (-4, 11, 0, 1, 'Interview Stefan Brückner', [('Stefan Brückner', 'stefan@brueckner.example'), TEAM[0]]),
    (-4, 19, 0, 3, 'Year-end dinner with the team', TEAM), (-8, 18, 30, 1.5, 'School play Noor', []), (-9, 9, 0, 1, 'Year-end with Tandem', ['tandem'])]
WISHES = [('whatsapp', 9, True), ('linkedin', 14, True), ('work', 6, False)]  # congratulations on the award: channel, how many, whether half of them got a thank you
PROMISES = [('mine', 'Esme Evers', 'send the offer for the second entrance', 1, 'open'), ('mine', 'Henk Hartog', 'plan the training for January', -3, 'open'), ('mine', 'Odile Okafor', 'share the floor plan of the gates', 4, 'open'), ('mine', 'Joris Kerr', 'send the receipts of October and November', 4, 'open'),
            ('mine', 'Luca Lindqvist', 'call about the group prices', None, 'open'), ('mine', 'Farid Garrido', 'send the new member cards', -12, 'kept'),
            ('theirs', 'Katja Kerr', 'send the number of groups per year', -6, 'open'), ('theirs', 'Viggo Urban', 'test the box office with two colleagues', 3, 'open'), ('theirs', 'Sanne Quist', 'finish the help pages', -1, 'open'), ('theirs', 'Klimavent', 'send the noise report', 8, 'open'),
            ('theirs', 'Isla Janssens', 'review the contract', -18, 'kept')]
DOCS = [('Price list 2027', 'Sanne Quist', 3), ('Gate checklist', 'Odile Okafor', 8), ('Support handbook', 'Milan Roosen', 15), ('Visitor numbers 2026', 'Anouk Ashby', 21), ('Contract Marlow Museum', 'Isla Janssens', 26), ('Roadmap spring', 'Sanne Quist', 40)]
TODOS = [(58, 55, 'Order new badges for the team'), (52, 50, 'Book the chalet'), (44, 43, 'Answer Maren about the phone wallet'), (43, 36, 'Choose a photographer for the site'), (37, 33, 'Buy a ticket for Venue Tech Days'), (31, 30, 'Fix the slow page of Castello Verdino'),
         (30, 24, 'Write the support job ad'), (25, 22, 'Book the flight to Lisbon'), (23, 22, 'Fix the scanner at Marlow Museum'), (20, 18, 'Invite Yusuf for an interview'), (17, 9, 'Renew the domain names'), (13, 11, 'Invite Stefan for an interview'), (11, 10, 'Remind Hopper Cycles of their invoice'),
         (9, 8, 'Collect money for the teacher’s present'), (8, 6, 'Send Cigale the first invoice'), (7, 3, 'Bring the winter coats to the cleaner'),
         (11, None, 'Decide about the timing belt'), (9, None, 'Send Nordlicht a corrected invoice'), (6, None, 'Pay the planetarium trip'), (6, None, 'Pay Ferre for the tap'), (4, None, 'Find a new date for the eye test'), (2, None, 'Gather the papers for Tandem'), (1, None, 'Give Fatima her drill back')]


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
        out.append((name + EMOJI.get(n, ''), headline, group, role if known else None, firm if known else None, 5 + n * 13 % 270))
    return out


def at_orgs():
    names, out = people(), []
    for name, domain, _, _, _, many, back in ORGS:
        for i in range(many):
            out.append((names[len(out)], domain, back + i * 6))
    return out


def birthdays():
    """{name: (month, day)} of 24 people the owner writes with."""
    return {who[0]: ((12, 15 + n * 3) if n < 4 else (1, 2 + n * 3) if n < 9 else (2 + n % 8, 3 + n)) for n, who in enumerate(at_orgs()[:24])}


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
        linked(n, day(back), name, 'Nice to be connected.' if n % 2 else 'Thanks for accepting, have a good week.', headline)
    for n, (name, domain, back) in enumerate(at_orgs()):
        address = f'{name} <{name.split()[0].lower()}.{name.split()[1].lower()}@{domain}.example>'
        for late in (back + 9, back + 3, back):
            mail('work', day(late), address, 'Where we are', 'This is where things stand on our side. No answer needed.', mine=late == back + 3, thread=f'org{n}')
    for mine, table in ((False, MAIL), (True, SENT)):
        for account, back, who, title, body in table:
            mail(account, day(back), who, title, body, mine=mine, thread='m-' + who.split('<')[1].strip('>') + '-' + title.removeprefix('Re: ').removeprefix('AW: '))
    for month, euro in enumerate(DAYCARE, 1):
        title, body = DAYCARE_WORDS[month % 2]
        mail('home', dt.datetime(2026, month, 27, 9, tzinfo=dt.timezone.utc), 'Kinderdagverblijf De Otter <factuur@deotter.example>', title.format(month=MONTHS[month % 2][month - 1]), body.format(month=MONTHS[month % 2][month - 1], euro=euro))
    numbers = {}
    for back, name, mine, body in CHATS:
        chat(500 + numbers.setdefault(name, len(numbers)), day(back), name, body, mine)
    talks = {}
    for back, name, headline, mine, body in LINKED:
        linked(2000 + talks.setdefault(name, len(talks)), day(back), name, body, None if mine else headline, mine)
    for n, (channel, name, thanked) in enumerate(wishes()):
        at, words = dt.datetime(2026, 11, 19, 8, tzinfo=dt.timezone.utc) + dt.timedelta(minutes=17 * n), ['Congratulations on the Venue Software Award! 🏆', 'Proficiat met de award!', 'Glückwunsch zum Preis!', 'Bravo pour le prix, Robin', '¡Enhorabuena por el premio!', 'Complimenti per il premio!', 'Parabéns pelo prémio!'][n % 7]
        if channel == 'whatsapp':
            chat(n, at, name, words)
            thanked and chat(n, at + dt.timedelta(hours=5), name, 'Thanks a lot, the whole team is proud!', mine=True)
        elif channel == 'linkedin':
            linked(1000 + n, at, name, words, 'Consultant')
            thanked and linked(1000 + n, at + dt.timedelta(hours=5), name, 'Thanks a lot, the whole team is proud!', mine=True)
        else:
            address = f'{name} <{name.replace(" ", ".").lower()}@post.example>'
            mail('work', at, address, 'The award', words, thread=f'wish{n}')
            thanked and mail('work', at + dt.timedelta(hours=5), address, 'Re: The award', 'Thanks a lot, the whole team is proud!', mine=True, thread=f'wish{n}')
    for start, hours, title, who in meetings():
        add('cal', 'calendar.event', start, title, '', end_at=(start + dt.timedelta(hours=hours)).astimezone(dt.timezone.utc).isoformat(), status='confirmed',
            attendees=[dict(email='robin@lantern.example', self=True, responseStatus='accepted'), *(dict(email=a, displayName=n, responseStatus='accepted') for n, a in who)] if who else [])
    known = {**dict(TEAM), **{name: f'{name.replace(" ", ".").lower()}@{domain}.example' for name, domain, _ in at_orgs()}}
    for title, who, back in DOCS:
        add('docs', 'docs.shared', day(back), title, f'{who} shared {title} with you.', file_id=f'f{back}', from_name=who, **{'from': f'{who} <{known[who]}>'})
    for back in range(1, 121):  # the last five days are the last finished one again: the service has not measured them yet
        n = max(back, 6)
        add('rank', 'rankshift.day', dt.datetime.combine(day(back).date(), dt.time(), dt.timezone.utc), f'Lantern AI visibility, {day(back).date()}',
            f'Visibility: {26 - n / 8 + n % 4:.1f}%\nShare of voice: {11 + n % 5:.1f}%\nBy AI model: Orion {30 - n / 9:.1f}%, Vega {18 + n % 3:.1f}%\nCompetitors: Candela {35 - n % 6:.1f}%, Tallow {14 + n / 15:.1f}%', brand='Lantern', day=str(day(back).date()))
    return out


def meetings():
    """[(start, hours, title, [(name, address)])]: eight weeks back, two ahead."""
    out, zone = [], zoneinfo.ZoneInfo(ZONE)
    monday = dt.datetime.fromisoformat(NOW).date()
    team = TEAM
    who = {d: [(n, f'{n.split()[0].lower()}.{n.split()[1].lower()}@{d}.example') for n, o, _ in at_orgs() if o == d] for _, d, *_ in ORGS}
    for week in range(-8, 2):
        at = lambda d, h, m=0: dt.datetime.combine(monday + dt.timedelta(days=7 * week + d), dt.time(h, m), zone)  # noqa: E731, B023
        out.append((at(0, 9, 30), 1, 'Planning', team))
        if week < 1:
            out.append((at(3, 16), .5, 'Demo practice', team[:1]))
        if week % 2 == 0:
            out.append((at(1, 13), 1, 'Marlow Museum project call', who['marlowmuseum'][:2]))
        if week % 3 == 0:
            out.append((at(2, 10), 2, 'De Vlieger training', who['devlieger'][:3]))
        for d in ((1, 4) if week < 1 else (1,)):
            out.append((at(d, 7, 15), .75, 'Swim', []))
    for back, h, m, hours, title, guests in ONCE:
        out.append((dt.datetime.combine(monday - dt.timedelta(days=back), dt.time(h, m), zone), hours, title, [x for g in guests for x in (who[g][:2] if g in who else [g])]))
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
        node = {r['name']: r['id'] for r in db.execute("SELECT id,name FROM graph_nodes WHERE kind='person' ORDER BY id LIKE 'email:%'")}
        for name, (month, d) in birthdays().items():
            person_birthday.set_birthday(db, node[name], {'month': month, 'day': d}, now)
        staff = at_orgs()
        for label, which in TAGGED.items():
            for n in which:
                crm_fields.tag(db, node[staff[n % len(staff)][0]], label, now=now)
        for board, stages, about, moves in (('Deals', ['First talk', 'Trial', 'Offer', 'Signed', 'Lost'], 'Venues that may start with Lantern', PIPELINE), ('School fair', ['To arrange', 'Asked', 'Confirmed', 'Done'], 'The fair of the parents’ committee', FAIR)):
            graph.save_board(db, dict(name=board, stages=stages, about=about), day(100).isoformat())
            for project, given in moves.items():
                value, steps = given if isinstance(given, tuple) else (None, given)
                there = f'project:{graph.project_id(db, project, day(steps[0][0]).isoformat())}'
                for back, stage in steps:
                    graph.set_stage(db, there, stage, 'owner', day(back).isoformat(), board=board)
                if value:
                    db.execute('UPDATE projects SET value=? WHERE name=?', (value, project))
        goals.ensure(db)
        for text, area in (('Swim the 5 km open water race in August', 'personal'), ('Twelve paying museums by June', 'work'), ('Read two books a month', 'personal')):
            db.execute("INSERT INTO goals(text,area,status,importance,source,created_at,updated_at,confirmed_at) VALUES(?,?,'active','high','owner',?,?,?)", (text, area, day(50).isoformat(), now, day(50).isoformat()))
        routines.ensure(db)
        for n, name in enumerate(('Check the unpaid invoices', 'Feed the sourdough', 'Draft the visitor newsletter')):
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
    return TODOS
