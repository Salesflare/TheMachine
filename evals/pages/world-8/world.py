"""A made-up company and household: Robin Vale of Lantern, who make and restore stained-glass windows and teach how to do it. Everything is invented. build() fills a store."""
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

FIRST = 'Anouk Basil Carmen Dirk Edda Farid Gwen Henrik Imke Joris Kaya Lorenzo Maud Nadim Oona Pieter Renske Sami Thea Ugo'.split()
LAST = 'Ashby Brook Carrow Dunmore Everly Fenn Garrick Heath Isley Juniper Kell Lark Mossley Nettle Orchard Penrose Quarry Rowan Sedge Tamsin Umber Verity Wick Yew'.split()
EMOJI = {5: ' 🌿', 41: ' 🔥', 77: ' 🎨 (they/them)'}
# group: [headline's role, ...] as people write them
JOBS = {
    'Founders and CEOs': ['Founder', 'Co-founder & CEO', 'CEO', 'Oprichter', 'Gründer', 'Fondatrice', 'Managing Director', 'Geschäftsführer'],
    'Sales': ['Head of Sales', 'Account Executive', 'Sales Director', 'Vertriebsleiter', 'Business Development Manager', 'Chief Revenue Officer'],
    'Marketing': ['Marketing Manager', 'CMO', 'Head of Growth', 'Responsable marketing', 'Content Lead'],
    'Engineering': ['Software Engineer', 'CTO', 'Engineering Manager', 'Desarrollador'],
    'Product and design': ['Product Manager', 'Product Designer', 'Head of Product'],
    'Finance': ['CFO', 'Finance Manager'], 'People and HR': ['HR Manager', 'Recruiter'], 'Consulting': ['Consultant', 'Senior Advisor']}
SHARE = dict(zip(JOBS, (75, 60, 45, 30, 25, 10, 10, 15)))  # of the 300 LinkedIn people; the other 30 write only a slogan
SLOGANS = ['Making old houses shine again', 'Coffee first, then ideas', 'Good work takes time', 'Mentor | Reader | Slow runner', 'We help cities breathe']
FIRMS = ['Amber Yard', 'Bright Harbour', 'Clover Systems', 'Dovetail Partners', 'Elderflower', 'Flint & Fern', 'Gooseberry', 'Heron Works', 'Ironwood Lab', 'Jackdaw Media']
# name, domain, industry, country, city, people, days since the last mail with them
ORGS = [('Abdij Sint-Amarand', 'amarand', 'Churches and abbeys', 'BE', 'Bruges', 5, 6), ('Harbour Row Hotels', 'harbourrow', 'Hotels', 'GB', 'Whitby', 4, 15), ('Glashütte Morgenrot', 'morgenrot', 'Glassmaking', 'DE', 'Dresden', 4, 2),
        ('Architectenbureau Klinker', 'klinker', 'Architecture', 'NL', 'Rotterdam', 3, 28), ('Biblioteca del Olmo', 'bibliotecaolmo', 'Libraries', 'ES', 'Segovia', 3, 10), ('Atelier Rosace', 'rosace', 'Arts and crafts', 'FR', 'Chartres', 2, 41),
        ('Comune di Pratofiore', 'pratofiore', 'Local government', 'IT', 'Pratofiore', 2, 75), ('Tidewater Brewery', 'tidewater', 'Breweries', 'GB', 'Leith', 2, 19), ('Villa Kastanie', 'villakastanie', 'Property', 'DE', 'Potsdam', 2, 130),
        ('Capela do Mar', 'capeladomar', 'Churches and abbeys', 'PT', 'Nazaré', 1, 52), ('École du Canal', 'ecoleducanal', 'Education', 'FR', 'Lille', 1, 180), ('Stadsarchief Merenburg', 'archief-merenburg', 'Archives', 'NL', 'Merenburg', 1, 95)]
TAGGED = {'Architect': [13, 14], 'Decision maker': [0, 5, 16]}  # numbers in PEOPLE at organizations
JOB_STAGES = ['First contact', 'Measured up', 'Design sent', 'Signed', 'Lost']
PIPELINE = {  # name: (value, [(days ago, stage)])
    'Sint-Amarand north windows': (46000, [(84, 'First contact'), (62, 'Measured up'), (17, 'Design sent')]), 'Harbour Row lobby panel': (18500, [(51, 'First contact'), (15, 'Measured up')]), 'Klinker stairwell': (23900, [(34, 'First contact')]),
    'Tidewater taproom sign': (5200, [(73, 'First contact'), (55, 'Measured up'), (31, 'Design sent'), (12, 'Signed')]), 'Pratofiore town hall dome': (61000, [(92, 'First contact'), (80, 'Measured up'), (75, 'Design sent')]),
    'Olmo reading room': (14300, [(19, 'First contact'), (8, 'Measured up')]), 'Capela do Mar rosette': (9800, [(60, 'First contact'), (24, 'Lost')])}
HOUSE_STAGES = ['Idea', 'Quote asked', 'Being done', 'Ready']
HOUSE = {'Roof insulation': [(90, 'Idea'), (70, 'Quote asked'), (45, 'Being done'), (29, 'Ready')], 'Skylight': [(90, 'Idea'), (66, 'Quote asked'), (28, 'Being done'), (16, 'Ready')], 'New stairs': [(90, 'Idea'), (25, 'Quote asked')],
         'Wiring and sockets': [(58, 'Idea'), (37, 'Quote asked'), (10, 'Being done')], 'Wardrobe wall': [(41, 'Idea')], 'Painting': [(41, 'Idea')]}
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November']
SHOP = [(9, 342.00), (14, 511.50), (11, 428.75), (17, 655.20), (23, 902.60), (19, 748.00), (8, 301.90), (6, 228.40), (21, 815.30), (28, 1094.75), (46, 1873.20)]  # small pieces sold in the web shop, euros paid out
HOME = 'Robin Vale <robin.vale@vale.example>'
MAIL = [  # account, days ago, from, title, body
    # the weekend courses of 23-24 January and 20-21 March
    ('work', 16, 'Élodie Marchand <elodie.marchand@post.example>', 'Stage de vitrail en janvier', 'Bonjour, je voudrais m’inscrire à votre stage de vitrail des 23 et 24 janvier 2027. Une place, s’il vous plaît. Quel est le prix ?'),
    ('work', 14, 'Ruben Claeys <ruben.claeys@post.example>', 'Cursus glas in lood', 'Dag Robin, mijn vriendin en ik doen graag mee aan de weekendcursus van 23 en 24 januari. Twee plaatsen dus!'),
    ('work', 12, 'Karin Vogt <karin.vogt@post.example>', 'Glaskurs im Januar', 'Guten Tag, ich möchte mich für den Kurs am 23. und 24. Januar anmelden, eine Person. Die 240 € überweise ich gleich.'),
    ('work', 4, 'Karin Vogt <karin.vogt@post.example>', 'Re: Glaskurs im Januar', 'Guten Tag, im Januar bin ich nun leider auf Dienstreise. Bitte buchen Sie mich auf den Kurs am 20. und 21. März um, bezahlt habe ich ja schon.'),
    ('work', 9, 'Inés Robledo <ines.robledo@post.example>', 'Curso de vidrieras', 'Hola, ¿queda alguna plaza para el curso del 23 y 24 de enero? Me apunto encantada, voy sola.'),
    ('work', 5, 'João Serra <joao.serra@post.example>', 'Curso de vitral', 'Olá, vi que dão cursos de vitral. Quanto custa e é preciso ter experiência?'),
    ('work', 13, 'Kompas Bank <notice@kompasbank.example>', 'Money in', '€240.00 from Élodie Marchand. Reference: stage janvier.'),
    ('work', 11, 'Kompas Bank <notice@kompasbank.example>', 'Money in', '€240.00 from Karin Vogt. Reference: Glaskurs Januar.'),
    ('work', 10, 'Kompas Bank <notice@kompasbank.example>', 'Money in', '€480.00 from Ruben Claeys. Reference: cursus januari, 2 personen.'),
    ('work', 3, 'Kompas Bank <notice@kompasbank.example>', 'Money in', '€100.00 from Paul Whitby. Reference: course.'),
    ('work', 9, 'Kompas Bank <notice@kompasbank.example>', 'Money in', '€1,560.00 from Tidewater Brewery. Reference: first 30% of the taproom sign.'),
    ('work', 8, 'Glasblazerij Vuurvogel <info@vuurvogel.example>', 'Leer glasblazen in januari', 'Nieuw: onze cursus glasblazen op 23 januari 2027, €195 per persoon. Er zijn nog vier plaatsen vrij.'),
    # people who want a window made or mended
    ('work', 3, 'Odile Perrin <odile.perrin@post.example>', 'Vitrail de porte fendu', 'Bonjour, le vitrail de notre porte d’entrée est fendu. Pourriez-vous le réparer avant la fin de janvier ? Nous pouvons dépenser 600 € environ.'),
    ('work', 6, 'Gonzalo Ibarra <gonzalo@casaibarra.example>', 'Vidriera para el patio', 'Buenos días, tenemos un restaurante y queremos una vidriera de colores para el patio, lista en mayo de 2027. El presupuesto es de 3.400 €. ¿Os interesa?'),
    ('work', 1, 'Hettie Crane <hettie.crane@post.example>', 'Can you mend a leaded lampshade?', 'Hello, my grandmother’s leaded glass lampshade lost five pieces in a move. Is that something you do, and what would it cost?'),
    ('work', 10, 'Pfarrer Anselm Brandt <brandt@st-kilian.example>', 'Kirchenfenster beschädigt', 'Grüß Gott, der Sturm hat drei Fenster unserer Kirche St. Kilian beschädigt. Die Versicherung zahlt bis 7.000 €. Ginge es vor Ostern?'),
    ('work', 8, 'Pfarrer Anselm Brandt <brandt@st-kilian.example>', 'Re: Kirchenfenster beschädigt', 'Wunderbar, der 8. Januar um 10 Uhr passt. Ich warte am Seiteneingang auf Sie.'),
    ('work', 13, 'Caterina Lodi <caterina.lodi@post.example>', 'Restauro delle vetrate', 'Buongiorno, vorremmo far restaurare le due vetrate della cappella di famiglia entro settembre 2027. Abbiamo da parte 5.200 €.'),
    ('work', 2, 'Caterina Lodi <caterina.lodi@post.example>', 'Re: Restauro delle vetrate', 'Grazie! Prima di decidere, possiamo vedere da vicino un vostro lavoro finito?'),
    ('work', 21, 'Lieke Bosman <lieke.bosman@post.example>', 'Erkerramen uit 1931', 'Dag, wij zoeken iemand voor zes glas-in-loodraampjes in onze erker. We rekenen op zo’n €2.100. Hebben jullie tijd?'),
    ('work', 7, 'Lieke Bosman <lieke.bosman@post.example>', 'Re: Erkerramen uit 1931', 'Dag Robin, bedankt voor het meedenken, maar we hebben intussen iemand uit de buurt gevonden. Opmeten hoeft dus niet meer.'),
    ('work', 5, 'Ruitenwit <sales@ruitenwit.example>', 'Schone ramen voor uw atelier', 'Laat uw ramen elke maand wassen vanaf €35. Vraag vandaag nog een offerte aan.'),
    ('work', 9, 'Pane Weekly <news@paneweekly.example>', 'Colours people ask for in 2027', 'Deep green is back, and front doors lead the way. What to charge for a small panel, from €450.'),
    # a used van
    ('work', 11, 'Dray Motors <hello@draymotors.example>', 'Used van from 2021', 'Hi Robin, the van we talked about: built in 2021, 64,000 km, load length 3.4 m, diesel. €17,900 excluding VAT, one year of warranty.'),
    ('work', 10, 'Autohaus Siegel <verkauf@autohaus-siegel.example>', 'Ihr Transporter', 'Guten Tag, wir hätten einen Transporter von 2020 für Sie: Diesel, 88.000 km, Ladelänge 2,9 m, 14.950 € netto. Die Hauptuntersuchung ist neu.'),
    ('work', 3, 'Autohaus Siegel <verkauf@autohaus-siegel.example>', 'Re: Ihr Transporter', 'Guten Tag, wir können Ihnen den Transporter für 14.200 € netto geben, wenn Sie bis zum 18. Dezember zusagen.'),
    ('work', 7, 'Garage du Pont-Neuf <ventes@garagepontneuf.example>', 'Fourgon électrique d’occasion', 'Bonjour, nous avons un fourgon électrique de 2022, 41 000 km, longueur utile 3,1 m, à 21 400 € hors TVA. Il sera disponible à partir du 10 janvier, avec deux ans de garantie.'),
    ('work', 6, 'Hopla Vans <news@hoplavans.example>', 'Rent a van this Christmas', 'Vans from €39 a day until 3 January. Book online.'),
    # the kiln
    ('work', 21, 'Nora Pell <nora@lantern.example>', 'Kiln stops at 600 degrees', 'The big kiln gave up again last night: it stops at 600 degrees and shows error E7. I moved the Tidewater pieces to next week.'),
    ('work', 19, 'Ofenbau Stahlberg <service@ofenbau-stahlberg.example>', 'Fehler E7 an Ihrem Brennofen', 'Guten Tag, Fehler E7 heißt: die Steuerung ist defekt. Eine neue kostet 430 € netto und ist in zwei Wochen bei Ihnen. Sollen wir sie bestellen?'),
    ('work', 11, 'Ofenbau Stahlberg <service@ofenbau-stahlberg.example>', 'Re: Fehler E7 an Ihrem Brennofen', 'Leider verspätet sich die Steuerung. Sie kommt nun am 17. Dezember. Die Rechnung folgt im Januar.'),
    ('work', 5, 'Fours Lemaire <rendezvous@fourslemaire.example>', 'Passage du technicien', 'Bonjour, notre technicien viendra monter la commande de votre four le vendredi 18 décembre à 9 h. Comptez trois heures à 95 €.'),
    # Dresden, to see the glassworks
    ('work', 20, 'Nordstern Rail <tickets@nordsternrail.example>', 'Ihre Fahrkarten nach Dresden', 'Brüssel–Dresden am 18. Januar 2027, Abfahrt 8:25 Uhr. Rückfahrt am 20. Januar, Abfahrt 14:10 Uhr. Bezahlt: 148,60 €.'),
    ('work', 19, 'Pension Elbblick <zimmer@pension-elbblick.example>', 'Ihre Buchung in Dresden', 'Zwei Nächte vom 18. bis 20. Januar 2027, 176,00 €, bereits bezahlt. Wir freuen uns auf Sie!'),
    ('work', 13, 'Pension Elbblick <zimmer@pension-elbblick.example>', 'Re: Ihre Buchung in Dresden', 'Wegen eines Wasserschadens müssen wir Ihre Buchung leider stornieren. Die 176,00 € haben wir Ihnen zurückgezahlt.'),
    ('work', 12, 'Hotel Kleiner Bär <stay@kleinerbaer.example>', 'Your room in Dresden', 'We look forward to seeing you from 18 to 20 January 2027: two nights with breakfast, €204.00, to be paid at the hotel. Free cancellation until 11 January.'),
    ('work', 8, 'Joris Juniper <joris.juniper@morgenrot.example>', 'Besuch in der Glashütte', 'Hallo Robin, wir erwarten dich am 19. Januar um 10 Uhr an Tor 2. Die Führung dauert drei Stunden, bring bitte feste Schuhe mit.'),
    ('work', 4, 'Gasthaus Blaue Mühle <tisch@blauemuehle.example>', 'Ihr Tisch in Dresden', 'Ihr Tisch für drei Personen am 19. Januar 2027 um 19:30 Uhr ist reserviert.'),
    ('home', 6, 'The Porcelain Attic <shop@porcelainattic.example>', 'Still thinking about the Dresden plates?', 'The set of six is still here for €60. Shipping is free this week.'),
    # bills at work
    ('work', 9, 'Joris Juniper <joris.juniper@morgenrot.example>', 'Rechnung 4471', 'Hallo Robin, hier die Rechnung 4471 für das blaue und grüne Glas: 1.365,00 €, zahlbar bis zum 19. Dezember 2026. Danke!'),
    ('work', 12, 'Boekhouding Telraam <facturen@telraam.example>', 'Factuur vierde kwartaal', 'Beste Robin, onze factuur voor het vierde kwartaal bedraagt €412,50. Graag betalen voor 31 december 2026.'),
    ('work', 4, 'Kompas Bank <notice@kompasbank.example>', 'Money out', '€412.50 to Boekhouding Telraam. Reference: fourth quarter.'),
    ('work', 7, 'Assurances Pélican <contrats@pelican.example>', 'Assurance de l’atelier 2027', 'L’assurance de votre atelier pour 2027 coûte 890,00 €. Merci de régler ce montant avant le 5 janvier 2027.'),
    ('work', 6, 'Leadline <billing@leadline.example>', 'Your drawing software renews in January', 'Your yearly plan renews by itself on 12 January 2027. We will charge €348.00 to your card.'),
    # other work
    ('work', 6, 'Gwen Garrick <gwen.garrick@harbourrow.example>', 'The lobby panel', 'Hi Robin, two things. The lobby now opens on 22 April 2027 instead of 1 April. And could you get the panel down to about €16,000? Talk on Wednesday.'),
    ('work', 8, 'Golden Hands Award <jury@goldenhands.example>', 'You are on the shortlist', 'Lantern is one of five workshops on the shortlist. The ceremony is on 4 March 2027 in Ghent. Please tell us by 19 December whether you will be there.'),
    ('work', 0.04, 'Nora Pell <nora@lantern.example>', 'Crates for Segovia', 'The crates for the Olmo samples are packed and by the door. I am in the workshop until four.'),
    # the cargo bike
    ('home', 330, 'Vélosecur <contrats@velosecur.example>', 'Assurance de votre vélo cargo', 'Votre assurance annuelle est renouvelée. Nous avons bien reçu votre paiement de 129,00 €.'),
    ('home', 240, 'Fietsenmaker Spaak <werkplaats@spaak.example>', 'Rekening bakfiets', 'Nieuwe remmen voor de bakfiets: €74,00. Betaald met de kaart, bedankt.'),
    ('home', 170, 'Fietsenmaker Spaak <werkplaats@spaak.example>', 'Rekening bakfiets', 'Nieuwe accu voor de bakfiets, na de diefstal: €389,00. Betaald met de kaart, bedankt.'),
    ('home', 158, 'Vélosecur <contrats@velosecur.example>', 'Votre batterie volée', 'Bonne nouvelle : nous vous avons remboursé 250,00 € pour la batterie volée en juin.'),
    ('home', 100, 'Fietsenmaker Spaak <werkplaats@spaak.example>', 'Rekening fiets Mira', 'Nieuw achterwiel voor de fiets van Mira: €95,00. Betaald met de kaart, bedankt.'),
    ('home', 48, 'Fietsenmaker Spaak <werkplaats@spaak.example>', 'Rekening bakfiets', 'Nieuwe ketting en achterband voor de bakfiets: €58,50. Betaald met de kaart, bedankt.'),
    ('home', 5, 'Fietsenmaker Spaak <werkplaats@spaak.example>', 'Je bakfiets staat klaar', 'Het grote onderhoud is gedaan. Het kost €112,00, je betaalt als je de bakfiets komt halen. We zijn open tot en met 23 december.'),
    ('home', 3, 'Wheelie Good <deals@wheeliegood.example>', 'Cargo bikes: €500 off', 'Our best cargo bikes now from €2,899. Only until Christmas.'),
    # the attic
    ('home', 28, 'Isolatie Noordwind <info@noordwind.example>', 'Betaling dakisolatie', 'We hebben je betaling van €2.960,00 voor de isolatie van het zolderdak ontvangen. Veel plezier op zolder!'),
    ('home', 22, 'Houtgoed Trappen <offerte@houtgoed.example>', 'Offerte zoldertrap', 'De eiken trap naar je zolder kost €3.150,00 inclusief btw en plaatsing. We kunnen ze acht weken na je bestelling leveren.'),
    ('home', 18, 'Escaliers Duval <devis@escaliersduval.example>', 'Devis pour votre escalier', 'Bonjour, l’escalier en hêtre pour votre grenier coûte 2 780,00 € TTC, pose comprise, en cinq semaines. Ce devis est valable jusqu’au 19 décembre 2026.'),
    ('home', 15, 'Dakraam Direct <service@dakraamdirect.example>', 'Je dakraam is betaald', 'Bedankt voor je betaling van €1.240,00 voor het dakraam en de plaatsing.'),
    ('home', 14, 'Stad Oeverstad <premies@oeverstad.example>', 'Premie dakisolatie goedgekeurd', 'Je aanvraag is goedgekeurd: je krijgt €600,00 voor de isolatie van je dak. We storten het bedrag in januari 2027.'),
    ('home', 9, 'Elektro Blitz <buero@elektroblitz.example>', 'Anzahlung erhalten', 'Danke für Ihre Anzahlung von 400,00 € für die Elektrik auf dem Dachboden. Insgesamt kostet die Arbeit 1.150,00 €, bis zum 21. Dezember sind wir fertig.'),
    ('home', 7, 'Loft & Found <hello@loftandfound.example>', 'We empty your attic for free', 'Old lamps, toys, furniture: we pick it all up. Vintage pieces fetch up to €200.'),
    # Dad's 75th on 30 January
    ('home', 26, 'Zaal De Veerman <zaal@deveerman.example>', 'Zaal gereserveerd op 30 januari', 'De zaal is voor jullie op zaterdag 30 januari 2027, van 14 tot 22 uur. De huur is €220,00. Het voorschot van €70,00 hebben we ontvangen, de rest betaal je op de dag zelf.'),
    ('home', 12, 'The Copper Kettles <booking@copperkettles.example>', 'Re: Music on 30 January?', 'Hi Robin, what a lovely idea, but we already play somewhere else on 30 January. Sorry! Have a great party for your dad.'),
    ('home', 9, 'Traiteur Mathilde <bonjour@traiteurmathilde.example>', 'Buffet pour les 75 ans', 'Bonjour, le buffet coûte 26,00 € par personne, à partir de 20 personnes. Dites-nous avant le 15 janvier combien vous serez.'),
    ('home', 7, 'Pastelería Dulcinea <pedidos@dulcinea.example>', 'Tu tarta para el 30 de enero', 'Hemos apuntado tu tarta con el número 75, para 30 personas: 95,00 €. La recoges y la pagas el 30 de enero a las 11.'),
    # the children, Mira and Bas
    ('home', 13, 'School De Wissel <kantoor@dewissel.example>', 'Sneeuwklas Bas', 'De sneeuwklas van Bas is van 1 tot 6 maart 2027 en kost €340,00. Betaal de eerste helft, €170,00, voor 20 december 2026. De rest volgt in februari.'),
    ('home', 8, 'Orthodontie Glimlach <praktijk@glimlach.example>', 'Factuur Mira', 'De beugelcontrole van Mira kost €185,00. Graag overschrijven voor 22 december 2026.'),
    ('home', 88, 'Judoclub Hajime <leden@hajime.example>', 'Lidgeld Bas', 'We hebben het lidgeld van €145,00 voor Bas ontvangen. Tot op de mat!'),
    ('home', 10, 'Klimzaal Gecko <feest@gecko.example>', 'Verjaardagsfeestje Mira', 'Het klimfeestje van Mira is op 16 januari 2027 om 14 uur, voor tien kinderen. Het kost €140,00, te betalen op de dag zelf.'),
    # house, subscriptions and shopping
    ('home', 11, 'Vlaanderweg <belasting@vlaanderweg.example>', 'Verkeersbelasting', 'Je verkeersbelasting bedraagt €236,10. Betaal ten laatste op 31 december 2026.'),
    ('home', 6, 'Snelnet <facturen@snelnet.example>', 'Je internetfactuur', 'Je factuur van december is €54,90. We halen het bedrag op 20 december van je rekening, je hoeft niets te doen.'),
    ('home', 15, 'Le Matin Clair <abonnes@lematinclair.example>', 'Votre essai se termine', 'Votre essai gratuit se termine le 19 décembre 2026. Ensuite, le journal coûte 22,00 € par mois.'),
    ('home', 17, 'Klimzaal Gecko <leden@gecko.example>', 'Nieuwe prijs vanaf februari', 'Vanaf 1 februari 2027 kost je abonnement €43 per maand in plaats van €39.'),
    ('home', 5, 'Paquetería Veloz <avisos@paqueteriaveloz.example>', 'Tu paquete llega más tarde', 'El juego de mesa que pediste llegará el 21 de diciembre y no el 15. Perdona las molestias.'),
    ('home', 3, 'Wollewei <klant@wollewei.example>', 'Je pakje is geleverd', 'Je sjaal is afgegeven bij de buren op nummer 14.'),
    ('home', 4, 'Tasca & Tè <ordini@tascaete.example>', 'Rimborso', 'Abbiamo ricevuto il tuo reso e ti abbiamo rimborsato 38,00 €.')]
SENT = [  # account, days ago, to, title, body: what Robin wrote. "Re: " goes on with the thread of that title
    ('work', 15, 'Élodie Marchand <elodie.marchand@post.example>', 'Re: Stage de vitrail en janvier', 'Bonjour Élodie, votre place est réservée. Le stage coûte 240 € par personne, matériel compris, à payer avant le 8 janvier.'),
    ('work', 13, 'Ruben Claeys <ruben.claeys@post.example>', 'Re: Cursus glas in lood', 'Dag Ruben, leuk! Jullie staan op de lijst. Het is €240 per persoon, te betalen voor 8 januari.'),
    ('work', 8, 'Inés Robledo <ines.robledo@post.example>', 'Re: Curso de vidrieras', 'Hola Inés, sí, queda sitio: solo aceptamos ocho personas. Te apunto. Son 240 €, a pagar antes del 8 de enero.'),
    ('work', 9, 'Pfarrer Anselm Brandt <brandt@st-kilian.example>', 'Re: Kirchenfenster beschädigt', 'Guten Tag Herr Brandt, vor Ostern sollte gehen. Ich komme am 8. Januar vorbei und sehe mir die Fenster an, passt 10 Uhr?'),
    ('work', 11, 'Caterina Lodi <caterina.lodi@post.example>', 'Re: Restauro delle vetrate', 'Buongiorno Caterina, molto volentieri. Le mando un preventivo in gennaio.'),
    ('work', 20, 'Lieke Bosman <lieke.bosman@post.example>', 'Re: Erkerramen uit 1931', 'Dag Lieke, mooi project! Ik kom graag eens opmeten, past het in januari?'),
    ('work', 18, 'Ofenbau Stahlberg <service@ofenbau-stahlberg.example>', 'Re: Fehler E7 an Ihrem Brennofen', 'Guten Tag, ja bitte, bestellen Sie die Steuerung für uns.'),
    ('work', 8, 'Autohaus Siegel <verkauf@autohaus-siegel.example>', 'Re: Ihr Transporter', 'Guten Tag, danke. Ist beim Preis noch etwas möglich?'),
    ('home', 13, 'The Copper Kettles <booking@copperkettles.example>', 'Music on 30 January?', 'Hello! Could you play for an hour at my dad’s 75th birthday, on 30 January 2027 in Oeverstad?')]
CHATS = [  # name, days ago, text, whether Robin wrote it
    # Dad's 75th
    ('Lena Vale', 10, 'We’re coming to Dad’s 75th with the four of us 🎂 Did you find a photographer yet?', False), ('Lena Vale', 10, 'Not yet, I’ll book one before Christmas', True),
    ('Rita Vale', 11, 'Tante Jo en nonkel Fons komen ook naar het feest van papa. Hij weet nog van niets!', False), ('Oskar Vale', 9, 'Ik kom op de 30e, alleen. En ik maak een playlist, dan hebben we toch muziek', False),
    ('Américo Pinto', 6, 'Que pena, não consigo ir aos 75 anos do Emiel, estou no Brasil até março. Dá-lhe um abraço!', False), ('Chiara Vale', 5, 'Alla festa dello zio Emiel veniamo in tre!', False), ('Chiara Vale', 1, 'Alla fine siamo in due, Marco deve lavorare il 30', False),
    ('Yusuf Demir', 4, 'Emiel’s party: I don’t know yet if I can make it, I’ll tell you after New Year', False),
    # oranges for the school trip
    ('Hilde Roels', 14, 'De sinaasappels voor de schoolreis kosten €16 per kist. Geef je mij ten laatste vrijdag 18 december het totaal door? Dan bestel ik ze', False), ('Hilde Roels', 14, 'Doe ik! Wij nemen er zelf ook twee', True),
    # the van, the kiln and the course
    ('Dries Maton', 12, 'Ik doe mijn bestelwagen weg: 2018, 131.000 km, laadlengte 3,2 m, €9.500. Iets voor jou?', False), ('Dries Maton', 2, 'De bestelwagen is verkocht, sorry! Het ging snel', False),
    ('Nora Pell', 9, 'For the van: the long crates need at least 3 metres of load length', False), ('Tobias Wren', 2, 'Atelier Rosace lets us use their kiln on Wednesday, I’ll drive the Tidewater pieces over', False), ('Tobias Wren', 2, 'Great, thank you!', True),
    ('Paul Whitby', 11, 'Can I still join the glass course on 23 and 24 January? Just me', False), ('Paul Whitby', 11, 'Yes, you’re in! It is €240, please pay before 8 January', True), ('Paul Whitby', 3, 'I sent you 100 for the course today, the rest follows next week', False),
    # family and friends
    ('Sam Okoro', 1, 'Can you take Mira to the orthodontist on Tuesday? I have a late shift', False), ('Sam Okoro', 1, 'Yes, I’ll take Mira', True), ('Sam Okoro', 7, 'We are out of coffee and lightbulbs', False),
    ('Ingrid Aerts', 3, 'Er ligt hier een pakje voor jou, kom maar langs. Nummer 14 😉', False), ('Mateo Rivas', 8, '¿Escalamos el sábado 19 por la mañana?', False), ('Mateo Rivas', 7, 'El sábado no puedo, ¿el domingo?', True), ('Dries Maton', 25, 'Je aanhangwagen staat nog bij mij', False)]
LINKED = [  # name, headline, days ago, text, whether Robin wrote it
    ('Femke Aalders', 'Interieurarchitect', 4, 'Dag Robin, voor een villa in Antwerpen zoek ik iemand voor drie glas-in-loodramen, klaar in juni 2027. Het budget is €8.000. Kun je een offerte maken?', False),
    ('Bianca Motta', 'Insegnante d’arte', 9, 'Ciao Robin, vorrei iscrivermi al corso di vetrate del 20 e 21 marzo, un posto. Come pago?', False), ('Bianca Motta', None, 8, 'Ciao Bianca, ti ho iscritta! Sono 240 €, ti mando i dati a febbraio.', True),
    ('Saskia Thorne', 'Editor at Craft & Colour', 6, 'Hi Robin, we would love to show your north windows in our spring issue. Could we get photos by 11 January?', False),
    ('Lukas Reiter', 'Recruiter for tech teams', 12, 'Hallo Robin, ich habe zwei starke Vertriebsprofile für dich. Kurz telefonieren?', False),
    ('Tiago Lemos', 'Estudante de design', 18, 'Olá Robin, procuro um estágio de dois meses no verão de 2027. Aceitam estagiários?', False), ('Tiago Lemos', None, 17, 'Olá Tiago, escreve-me outra vez em março, por favor.', True),
    ('Camille Roussel', 'Verrière d’art', 22, 'Bravo pour la nomination, c’est mérité !', False)]
WISHES = [('whatsapp', 15, True), ('linkedin', 3, False), ('home', 7, True)]  # who wants oranges, sold for the school trip: channel, how many, whether half of them heard back
ANSWERS = ['Two boxes of oranges for us please! 🍊', 'Voor ons graag één kist sinaasappels', 'Dieses Jahr leider keine Orangen, danke!', 'Trois caisses d’oranges pour nous, merci !', '¡Una caja de naranjas, por favor!',
           'Put me down for one box of oranges', 'Due cassette di arance, grazie mille', 'Este ano não quero laranjas, obrigado', 'Oranges? Not sure yet, I’ll let you know']
CHANGED = {3: 'Finalement, deux caisses d’oranges suffisent, merci !', 8: 'We’ll take one box of oranges after all'}  # number of the answer: what they wrote four days later
PROMISES = [('mine', 'Gwen Garrick', 'send two colour samples', -2, 'open'), ('mine', 'Anouk Ashby', 'send the new drawing of the north windows', 3, 'open'), ('mine', 'Renske Quarry', 'share photos of the reading room model', -5, 'open'), ('mine', 'Basil Carrow', 'work out what the scaffolding costs', None, 'open'),
            ('mine', 'Lena Vale', 'book a photographer for Dad’s party', 8, 'open'), ('mine', 'Joris Juniper', 'send back the empty crates', -12, 'kept'),
            ('theirs', 'Farid Fenn', 'confirm where the panel will hang', 1, 'open'), ('theirs', 'Dirk Everly', 'choose the colours of the sign', -4, 'open'), ('theirs', 'Nadim Nettle', 'send the stairwell plans', 6, 'open'), ('theirs', 'Oskar Vale', 'make the playlist for Dad’s party', 40, 'open')]
DOCS = [('Course handout January', 'Nora Pell', 2), ('North windows drawing 3', 'Tobias Wren', 5), ('Glass stock November', 'Tobias Wren', 12), ('Guest list Dad 75', 'Lena Vale', 16), ('Colour chart 2027', 'Kaya Kell', 24), ('Safety plan town hall dome', 'Nora Pell', 33), ('Shop photos autumn', 'Tobias Wren', 58)]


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
    return {who[0]: ((12, 16 + n * 5) if n < 3 else (1, 2 + (n - 3) * 7) if n < 8 else (12, 11) if n == 8 else (12, 14) if n == 9 else (2 + n % 9, 3 + n)) for n, who in enumerate(at_orgs()[:24])}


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
    for month, (pieces, euro) in enumerate(SHOP, 1):
        mail('work', dt.datetime(2026, month + 1, 1, 9, tzinfo=dt.timezone.utc), 'Petal Market <payouts@petalmarket.example>', f'Your sales in {MONTHS[month - 1]}', f'You sold {pieces} pieces in {MONTHS[month - 1]} 2026. We paid out €{euro:,.2f} to your account.')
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
            thanked and chat(n, at + dt.timedelta(hours=2), name, 'Noted, thank you!', mine=True)
            n in CHANGED and chat(n, at + dt.timedelta(days=4), name, CHANGED[n])
        elif channel == 'linkedin':
            linked(1000 + n, at, name, words, 'Consultant')
        else:
            address = f'{name} <{name.replace(" ", ".").lower()}@post.example>'
            mail('home', at, address, 'Oranges for the school trip', words, thread=f'oranges{n}')
            thanked and mail('home', at + dt.timedelta(hours=3), address, 'Re: Oranges for the school trip', 'Noted, thank you!', mine=True, thread=f'oranges{n}')
    for start, hours, title, who in meetings():
        add('cal', 'calendar.event', start, title, '', end_at=(start + dt.timedelta(hours=hours)).astimezone(dt.timezone.utc).isoformat(), status='confirmed',
            attendees=[dict(email='robin@lantern.example', self=True, responseStatus='accepted'), *(dict(email=a, displayName=n, responseStatus='accepted') for n, a in who)] if who else [])
    for title, who, back in DOCS:
        add('docs', 'docs.shared', day(back), title, f'{who} shared {title} with you.', file_id=f'f{back}', from_name=who, **{'from': f'{who} <{who.replace(" ", ".").lower()}@lantern-friends.example>'})
    for back in range(1, 121):  # the last five days are the last finished one again: the service has not measured them yet
        n = max(back, 6)
        add('rank', 'rankshift.day', dt.datetime.combine(day(back).date(), dt.time(), dt.timezone.utc), f'Lantern AI visibility, {day(back).date()}',
            f'Visibility: {34 - n / 6 + n % 4 / 2:.1f}%\nShare of voice: {15 - n / 30 + n % 3:.1f}%\nBy AI model: Alpha {38 - n / 6:.1f}%, Beta {23 + n % 2:.1f}%\nCompetitors: Prismwerk {25 + n / 20:.1f}%, Vitrail Nord {12 + n % 5 / 2:.1f}%', brand='Lantern', day=str(day(back).date()))
    return out


def meetings():
    """[(start, hours, title, [(name, address)])]: eight weeks back, two ahead, and a few single ones."""
    out, zone = [], zoneinfo.ZoneInfo(ZONE)
    monday = dt.datetime.fromisoformat(NOW).date()
    team = [('Nora Pell', 'nora@lantern.example'), ('Tobias Wren', 'tobias@lantern.example')]
    who = {d: [(n, f'{n.split()[0].lower()}.{n.split()[1].lower()}@{d}.example') for n, o, _ in at_orgs() if o == d] for _, d, *_ in ORGS}
    for week in range(-8, 2):
        at = lambda d, h, m=0: dt.datetime.combine(monday + dt.timedelta(days=7 * week + d), dt.time(h, m), zone)  # noqa: E731, B023
        out.append((at(0, 10), 1, 'Workshop planning', team))
        out.append((at(3, 16, 30), .5, 'Glass count', team[1:]))
        out.append((at(1, 19, 30), 1.5, 'Portuguese class', []))
        if week % 2 == 0:
            out.append((at(2, 9, 30), 1, 'Sint-Amarand progress call', who['amarand'][:2]))
        if week % 3 == 0:
            out.append((at(1, 14), 1.5, 'Olmo design talk', who['bibliotecaolmo'][:3]))
        for d, h in (((2, 18), (6, 10)) if week % 2 else ((2, 18),)):
            out.append((at(d, h), 1.5, 'Climbing', []))
    one = lambda d, h, m=0: dt.datetime.combine(monday + dt.timedelta(days=d), dt.time(h, m), zone)  # noqa: E731
    return out + [(one(1, 15), .5, 'Orthodontist Mira', []), (one(2, 14), 1, 'Harbour Row call', who['harbourrow'][:2]), (one(4, 9), 3, 'Kiln technician', []), (one(5, 15), 2, 'Judo demonstration Bas', []),
                  (one(17, 19), 5, 'New Year’s Eve at Lena’s', []), (one(-6, 11), 1, 'Tidewater colours', who['tidewater'][:1]), (one(-13, 16), 1, 'Eye test', []), (one(25, 10), 2, 'Look at the windows of St. Kilian', []),
                  (one(36, 10), 3, 'Morgenrot glassworks', who['morgenrot'][:2]), (one(40, 9, 30), 7, 'Weekend course, day 1', team), (one(41, 9, 30), 7, 'Weekend course, day 2', team), (one(47, 14), 8, 'Dad 75', [])]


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
        for board, stages, about, moves in (('Commissions', JOB_STAGES, 'Windows we may make or restore', PIPELINE), ('Attic room', HOUSE_STAGES, 'Making a room of our attic', HOUSE)):
            graph.save_board(db, dict(name=board, stages=stages, about=about), day(100).isoformat())
            for project, given in moves.items():
                value, steps = given if isinstance(given, tuple) else (None, given)
                there = f'project:{graph.project_id(db, project, day(steps[0][0]).isoformat())}'
                for back, stage in steps:
                    graph.set_stage(db, there, stage, 'owner', day(back).isoformat(), board=board)
                if value:
                    db.execute('UPDATE projects SET value=? WHERE name=?', (value, project))
        goals.ensure(db)
        for text, area in (('Hold a conversation in Portuguese by June', 'personal'), ('Three hotels as customers by the end of 2027', 'work')):
            db.execute("INSERT INTO goals(text,area,status,importance,source,created_at,updated_at,confirmed_at) VALUES(?,?,'active','high','owner',?,?,?)", (text, area, day(50).isoformat(), now, day(50).isoformat()))
        routines.ensure(db)
        for n, name in enumerate(('Read the kiln log', 'Water the orchids')):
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
    done = ['Order lead strips', 'Reply to the abbey about parking', 'Buy a gift for Nora', 'Clean the gutters', 'Order the kiln control', 'Renew the passports', 'Book the hotel in Dresden', 'Measure the Olmo windows', 'Sign up Bas for the snow class',
            'Pay the attic insulation', 'Sharpen the glass cutters', 'Reserve the hall for Dad', 'Write the course text', 'Return the library books', 'Update the shop photos', 'Book the train to Dresden', 'Repair the workbench', 'Order winter tea']
    ended = [1 + n * 2 + (n > 3) + (n > 11) * 4 for n in range(len(done))]
    out = [(back + 3 + n % 4, back, title) for n, (back, title) in enumerate(zip(ended, done))]
    return out + [(6, None, 'Send Harbour Row the glass samples'), (3, None, 'Give Hilde the orange total'), (10, None, 'Choose the attic stairs'), (8, None, 'Answer the award jury'), (15, None, 'Wrap the outside tap'), (1, None, 'Finish the 2027 price list'), (23, None, 'Sort the glass offcuts')]
