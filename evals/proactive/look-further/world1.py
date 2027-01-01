"""The first of two made-up owners whose right cases are of the kinds a first look missed: somebody the owner never wrote to, a support inbox, news in a
channel that changes an older matter, a question of the owner's own without an answer, an automatic notice, and a matter in two conversations. Same
author as the code, same day and form as cases.py; see year.py for the crowd around them. In `more`: beside = other conversations as in `since`;
both = the first of those has to be in the to-do's evidence too."""

OWNER = 'Nina Hartog'
WORK, HOME = 'nina@hartogstudio.example', 'nina.hartog@post.example'


def R(name, side, channel, language, who, subject, said, **more):
    return name, 'right', side, channel, language, who, subject, said, more


def W(name, side, channel, language, who, subject, said, **more):
    return name, 'polite', side, channel, language, who, subject, said, more


CASES = [
    # -- somebody the owner never wrote to
    R('r1-heir', 'personal', 'mail', 'en', 'Elspeth Crowe <elspeth.crowe@post.example>', 'Your aunt Marian\'s piano',
      [(95, 'them', "Dear Nina,\n\nI was your aunt Marian's neighbour for thirty years. She wanted you to have her piano, it says so in the letter she left with me. I can keep it until the end of January, then the house is sold. Would you like to have it, and who could pick it up?\n\nElspeth Crowe")]),
    R('r1-reply', 'work', 'mail', 'nl', 'Gijs Terpstra <gijs@terpstrahout.example>', 'Re: Eiken trap voor de Kadestraat',
      [(44, 'them', 'Dag Nina,\n\nBedankt voor je telefoontje. Zoals gevraagd: de eiken trap kost 4.300 euro. Als ik hem in februari moet plaatsen, heb ik je akkoord nodig voor 20 december.\n\nGijs')]),
    R('r1-twice', 'work', 'mail', 'de', 'Birgit Sommer <b.sommer@stadtarchiv-lind.example>', 'Ihre Pläne der alten Markthalle',
      [(70, 'them', 'Sehr geehrte Frau Hartog,\n\nfür unsere Ausstellung über die Markthalle suchen wir Ihre Originalpläne von 2019. Dürfen wir drei davon zeigen?\n\nBirgit Sommer')],
      beside=[('mail', 'Noch einmal: Pläne der Markthalle', [(33, 'them', 'Sehr geehrte Frau Hartog,\n\ndarf ich noch einmal nachfragen? Der Katalog geht am 22. Dezember in den Druck, und ohne Ihre Erlaubnis bleiben die Pläne weg.\n\nBirgit Sommer')])]),
    R('r1-colleague', 'work', 'mail', 'en', 'Dev Anand <dev@brightquay.example>', 'Site visit Harbour Row',
      [(25, 'them', 'Hi Nina,\n\nJoris from your team gave me your address. For the Harbour Row permit the city wants your signature on the fire plan, not mine. I attached it. They close the file on December 19.\n\nDev')],
      files=['Fire plan Harbour Row to sign.pdf'],
      beside=[('slack', '', [(26, 'them', 'I gave Dev Anand your address, he needs something signed for Harbour Row.'), (26, 'me', 'Fine, thanks.')], 'Joris Baan')]),
    R('r1-other-channel', 'personal', 'mail', 'fr', 'Mathilde Roux <mathilde.roux@post.example>', 'Le chalet en février',
      [(36, 'them', "Coucou Nina,\n\nVoici le contrat du chalet. Il me faut ta part, 260 euros, avant le 31 décembre, sinon je perds la réservation.\n\nMathilde")],
      beside=[('whatsapp', '', [(38, 'them', 'Je t\'envoie le contrat du chalet par mail !'), (38, 'me', 'Super, hâte d\'y être !')], 'Mathilde Roux')]),
    R('r1-school', 'personal', 'mail', 'nl', 'Meester Ruben <ruben@dewilgen-school.example>', 'Afspraak over Saar',
      [(21, 'them', 'Dag mevrouw Hartog,\n\nIk wil graag met u praten over de extra leeshulp voor Saar. Die start in januari, maar alleen met uw toestemming. Kunt u mij voor de kerstvakantie laten weten of het mag?\n\nMeester Ruben')]),
    R('r1-found', 'personal', 'mail', 'es', 'Marcos Gil <marcos.gil@post.example>', 'Encontré su cámara',
      [(58, 'them', 'Hola Nina:\n\nEncontré en el tren de Girona una cámara con su nombre y este correo en la funda. Se la puedo enviar, pero necesito una dirección. ¿Me la da?\n\nMarcos')]),
    R('r1-tenant', 'personal', 'mail', 'it', 'Paola Conti <paola.conti@post.example>', 'Re: Deposito via Roma 12',
      [(140, 'them', 'Buongiorno Nina,\n\nho lasciato l\'appartamento a maggio, tutto in ordine come da verbale. Il deposito di 800 euro è ancora da Lei. Quando me lo restituisce? La mia IBAN è nel verbale.\n\nPaola Conti')]),
    # -- a support inbox
    R('r1-desk-refund', 'work', 'intercom', 'en', 'Hollis Grant <hollis@grantinteriors.example>', 'Charged twice for the plan set',
      [(31, 'them', 'Hi, I bought the plan set for €149 and was charged twice. Can you refund one of them?'), (31, 'me', 'Sorry about that! I will check it with the bank and refund the second €149 this week.')]),
    R('r1-desk-open', 'work', 'intercom', 'de', 'Anke Vogel <anke@vogelbau.example>', 'Lizenz für 12 Plätze',
      [(18, 'them', 'Guten Tag, wir möchten von 5 auf 12 Plätze wechseln, aber erst nach einem Angebot. Können Sie mir bis 18. Dezember eines schicken? Danach ist unser Budget für dieses Jahr zu.')]),
    # -- news in a channel or a group that changes an older matter
    R('r1-news-fair', 'work', 'mail', 'en', 'Lena Fitch <lena@fitchstands.example>', 'Stand for the spring fair',
      [(52, 'me', 'Hi Lena,\n\nYes, please build the stand for the spring fair on March 12 in hall 4. The 6,200 euros are fine.\n\nNina'), (51, 'them', 'Great, I order the wood on December 20 and start building after that.\n\nLena')],
      beside=[('channel', 'events', [(12, 'them', 'Heads-up: the spring fair is called off, the organisers just told everybody who had a stand in hall 4.')], 'Joris Baan')], both=True),
    R('r1-news-group', 'personal', 'mail', 'nl', 'Hoeve Ter Linde <boeking@hoeveterlinde.example>', 'Uw boeking familieweekend',
      [(80, 'me', 'Dag, ik boek graag de grote zaal voor ons familieweekend van 6 maart, voor 24 personen. Nina Hartog'), (79, 'them', 'Dag Nina, de zaal staat vast voor 6 maart. U kan tot 31 december kosteloos wijzigen.')],
      beside=[('group', 'Familie Hartog', [(14, 'them', 'Het familieweekend verschuift naar 20 maart, oma wordt op 6 maart geopereerd. Iedereen ok?')], 'Tante Greet')], both=True),
    R('r1-news-supplier', 'work', 'slack', 'en', 'Sam Okafor', '',
      [(66, 'me', 'I promised the Kadestraat client the blue Ostermann tiles for the bathroom, delivery in January.'), (66, 'them', 'Noted, they will love them.')],
      beside=[('channel', 'purchasing', [(16, 'them', 'Ostermann stops making the blue tiles, nothing will be delivered after December. Whoever promised them to a client needs another one.')], 'Petra Wolf')], both=True),
    # -- the owner asked last
    R('r1-asked-date', 'work', 'mail', 'en', 'Owen Blythe <owen@blytheengineers.example>', 'Beam over the hall',
      [(29, 'them', 'Hi Nina, the beam can be steel or wood, both hold.'), (28, 'me', 'Hi Owen,\n\nThen which one fits under 2.60 metres? I have to tell the builder before January 8, else he starts with the other room.\n\nNina')]),
    R('r1-asked-chat', 'personal', 'whatsapp', 'de', 'Jutta Brehm', '',
      [(17, 'them', 'Die Hütte ist über Silvester noch frei!'), (17, 'me', 'Toll! Sollen wir sie vor dem 20. Dezember fest buchen? Ich brauche nur dein Ja, dann überweise ich.')]),
    # -- an automatic notice
    R('r1-notice-refund', 'personal', 'notice', 'en', 'Skylark Air <no-reply@skylarkair.example>', 'Your refund request SK-77120',
      [(75, 'them', 'Dear Nina Hartog, your request SK-77120 was approved. €214.60 will be refunded to your card within 21 days.')]),
    R('r1-notice-ends', 'work', 'notice', 'nl', 'Domeinbeheer <noreply@domeinbeheer.example>', 'Uw domein hartogstudio.example loopt af',
      [(11, 'them', 'Beste klant, automatisch verlengen staat uit voor hartogstudio.example. Verleng het voor 22 december 2026, anders vervalt het domein en werkt uw e-mail niet meer.')]),
    # -- a matter in two conversations
    R('r1-two-loan', 'personal', 'whatsapp', 'en', 'Casper Hale', '',
      [(110, 'them', 'Could you lend me 600 euros for the van? You have it back by the end of October.'), (110, 'me', 'Sure, sent it!')],
      beside=[('mail', 'About October', [(48, 'them', 'Hi Nina,\n\nI know I said end of October. Can I pay you back on December 10 instead, all at once?\n\nCasper')], 'Casper Hale <casper.hale@post.example>')], both=True),
    R('r1-two-spec', 'work', 'mail', 'fr', 'Sylvain Petit <sylvain@petitfacades.example>', 'Façade rue Haute',
      [(39, 'them', "Bonjour Nina,\n\nPour commander les panneaux de la rue Haute, il me faut la couleur définitive avant le 21 décembre.\n\nSylvain")],
      before=[(60, 'me', 'Bonjour Sylvain, ravie de travailler avec vous. Nina')],
      beside=[('linkedin', '', [(24, 'them', 'For the rue Haute panels: the client chose RAL 7016. You can pass that on to Sylvain.'), (24, 'me', 'Perfect, I will!')], 'Ilse Goossens')], both=True),
    R('r1-two-teach', 'work', 'mail', 'pt', 'Duarte Pires <duarte@escoladarua.example>', 'Aula em janeiro',
      [(45, 'them', 'Olá Nina,\n\npodes dar a aula sobre telhados no dia 13 de janeiro? Preciso do título e de duas linhas para o programa.\n\nDuarte'), (44, 'me', 'Olá Duarte, sim, com muito gosto! Mando-te o título em breve. Nina')],
      beside=[('whatsapp-work', '', [(13, 'them', 'O programa vai para a gráfica no dia 18 de dezembro, só falta o teu título!')], 'Duarte Pires')], both=True),
    # ---------------------------------------------------------------- nothing in these
    W('w1-sale-leads', 'work', 'mail', 'en', 'Chad Winters <chad@leadmountain.example>', 'Nina, quick question', [(40, 'them', 'Hi Nina,\n\nI looked at Hartog Studio and loved it. We help architects get 10 new clients a month. Do you have 15 minutes before December 18?\n\nChad')],
      beside=[('mail', 'Re: Nina, quick question', [(30, 'them', 'Hi Nina, did you see my mail? I have two places left at €490, only this week.\n\nChad')])]),
    W('w1-sale-web', 'work', 'mail', 'nl', 'Kim Verbruggen <kim@websitekoning.example>', 'Uw website, mevrouw Hartog', [(33, 'them', 'Dag Nina,\n\nIk zag dat uw website traag laadt. Wij maken hem voor 950 euro weer snel. Wanneer mag ik u bellen?\n\nKim')]),
    W('w1-sale-re', 'work', 'mail', 'en', 'Brent Colley <brent@outboundpros.example>', 'Re: our call', [(22, 'them', 'Hi Nina,\n\nFollowing up on our call last week. Shall I send the contract for the €300 a month package? It ends on December 20.\n\nBrent')]),
    W('w1-sale-fr', 'work', 'mail', 'fr', 'Jérôme Lacaze <jerome@toitures-express.example>', 'Partenariat', [(61, 'them', 'Bonjour Madame Hartog,\n\nNous posons des toitures dans toute la région et cherchons des architectes partenaires. Quand êtes-vous disponible ?\n\nJérôme Lacaze')]),
    W('w1-sale-de', 'work', 'mail', 'de', 'Sven Kuhlmann <s.kuhlmann@energieberatung24.example>', 'Stromkosten senken', [(83, 'them', 'Guten Tag Frau Hartog,\n\nmit unserem Tarif sparen Büros wie Ihres 1.200 € im Jahr. Darf ich Ihnen bis Freitag ein Angebot schicken?\n\nSven Kuhlmann')]),
    W('w1-sale-it', 'work', 'mail', 'it', 'Luca Ferrero <luca@marmiferrero.example>', 'Campioni di marmo', [(120, 'them', 'Buongiorno Nina, vorrei mandarle dei campioni gratuiti del nostro marmo. Mi conferma il suo indirizzo?\n\nLuca')]),
    W('w1-sale-loan', 'personal', 'mail', 'en', 'Priya Nolan <priya@fastfunds.example>', 'You are approved, Nina', [(27, 'them', 'Dear Nina, your loan of €15,000 is approved. Confirm your account before December 21 to receive it.')]),
    W('w1-prize', 'personal', 'mail', 'es', 'Ana Robles <ana.robles@sorteoglobal.example>', 'Su premio de 5.000 €', [(64, 'them', 'Estimada Nina: ha ganado 5.000 €. Envíenos una copia de su pasaporte antes del 31 de diciembre para cobrarlo.\n\nAna Robles')]),
    W('w1-heritage', 'personal', 'mail', 'en', 'Barrister Cole Whitman <cole.whitman@lawdesk.example>', 'Inheritance of a late relative', [(99, 'them', 'Dear N. Hartog, a late relative with your family name left 2.4 million dollars. Reply with your bank details so I can transfer it to you.')]),
    W('w1-recruit', 'work', 'mail', 'en', 'Tamsin Rhodes <tamsin@talentbridge.example>', 'Senior role in Antwerp', [(37, 'them', 'Hi Nina, your profile fits a senior architect role at a well known firm. Are you open to a short call this week?\n\nTamsin')]),
    W('w1-invite', 'work', 'mail', 'en', 'Forum Desk <desk@buildforum.example>', 'Speak at BuildForum', [(55, 'them', 'Dear architect, we are looking for speakers for BuildForum on February 3. A speaking slot is €750. Do you want one? Answer before December 31.')]),
    W('w1-survey', 'work', 'mail', 'nl', 'Lotte Smid <lotte@bouwonderzoek.example>', 'Vijf minuten voor een onderzoek?', [(20, 'them', 'Beste architect, wilt u onze enquête over isolatie invullen voor 20 december? Onder de deelnemers verloten we een bon van 50 euro.\n\nLotte')]),
    W('w1-student', 'work', 'mail', 'fr', 'Inès Caron <ines.caron@post.example>', 'Stage', [(210, 'them', "Madame, je cherche un stage d'été pour juillet. Prenez-vous des stagiaires ?\n\nInès Caron")]),
    W('w1-desk-done', 'work', 'intercom', 'en', 'Perry Lang <perry@langhomes.example>', 'Cannot open the file', [(41, 'them', 'The DWG file does not open, can you send it again before December 1?'), (41, 'me', 'Here is a new link, this one works in every version.'), (40, 'them', 'Works, thank you!')]),
    W('w1-desk-other', 'work', 'intercom', 'nl', 'Wout Peeters <wout@peetersbouw.example>', 'Factuur klopt niet', [(23, 'them', 'De factuur van 89 euro klopt niet, kunnen jullie ze aanpassen?')], taken='Joris Baan'),
    W('w1-desk-closed', 'work', 'intercom', 'en', 'Ursa Lind <ursa@lindworks.example>', 'Discount?', [(50, 'them', 'Do you have a student discount?')], closed=True),
    W('w1-news-same-word', 'work', 'mail', 'en', 'Hal Ostrom <hal@ostromlighting.example>', 'Lamps for the lobby', [(47, 'me', 'Hi Hal, we take the twelve lobby lamps for the Kadestraat. Nina'), (46, 'them', 'Thanks Nina, they were delivered this morning. All signed for.')],
      beside=[('channel', 'events', [(15, 'them', 'The lobby is closed for cleaning on Friday, use the side door. New lamps look great by the way!')], 'Petra Wolf')]),
    W('w1-news-known', 'personal', 'group', 'en', 'Book club', 'Book club', [(26, 'them', 'We move the book club from December 3 to December 10.'), (26, 'me', 'Fine for me, see you on the 10th!')]),
    W('w1-asked-trivial', 'personal', 'whatsapp', 'en', 'Mo Linden', '', [(34, 'them', 'Made the lemon cake again.'), (34, 'me', 'Yum! Is it the one from the blue book?')]),
    W('w1-asked-over', 'work', 'mail', 'nl', 'Roel Dijk <roel@dijkmeubel.example>', 'Lunch', [(88, 'me', 'Dag Roel, zin om vrijdag samen te lunchen? Nina')]),
    W('w1-notice-receipt', 'personal', 'notice', 'en', 'Parcel Post <no-reply@parcelpost.example>', 'Receipt 55-20917', [(19, 'them', 'Thank you for your order 55-20917. We charged €32.50 to your card on November 26. Your parcel was delivered.')]),
    W('w1-notice-refunded', 'personal', 'notice', 'nl', 'Kledinghuis <noreply@kledinghuis.example>', 'Retour 883410 ontvangen', [(60, 'them', 'We hebben uw retour 883410 ontvangen en betalen €59,90 binnen 14 dagen terug.')],
      beside=[('notice', 'Terugbetaling retour 883410', [(53, 'them', 'De terugbetaling van €59,90 voor retour 883410 is vandaag uitgevoerd.')])]),
    W('w1-notice-auto', 'work', 'notice', 'en', 'Cloudbox <billing@cloudbox.example>', 'Your plan renews on December 28', [(13, 'them', 'Your Cloudbox plan renews by itself on December 28, 2026 for €12.00. There is nothing you need to do.')]),
    W('w1-notice-code', 'personal', 'notice', 'en', 'Skylark Air <no-reply@skylarkair.example>', 'Your boarding pass', [(200, 'them', 'Your boarding pass for flight SK 2210 on June 2 is ready. Seat 14A.')]),
    W('w1-two-settled', 'work', 'mail', 'en', 'Greta Olsen <greta@olsenstone.example>', 'Stone for the patio', [(57, 'them', 'Hi Nina, which stone do you want for the patio? I order on November 30.\n\nGreta')],
      before=[(75, 'me', 'Hi Greta, good to have you on this. Nina')], beside=[('whatsapp-work', '', [(50, 'me', 'Hi Greta, for the patio we take the grey basalt, please order it.'), (50, 'them', 'Ordered!')], 'Greta Olsen')]),
    W('w1-two-paid', 'personal', 'whatsapp', 'nl', 'Ward Claes', '', [(72, 'me', 'Ik stuur je morgen de 45 euro voor het cadeau!'), (72, 'them', 'Geen haast!')],
      beside=[('mail', 'Cadeau', [(69, 'them', 'Dag Nina, de 45 euro zijn binnen, dankjewel! Ward')], 'Ward Claes <ward.claes@post.example>')]),
    W('w1-two-other', 'personal', 'mail', 'de', 'Klaus Ritter <klaus.ritter@post.example>', 'Fahrrad', [(90, 'them', 'Hallo Nina, kann ich dein altes Fahrrad haben? Klaus')], before=[(200, 'me', 'Hallo Klaus, alles Gute! Nina')],
      beside=[('whatsapp', '', [(85, 'them', 'Danke für das Fahrrad, es fährt super!'), (85, 'me', 'Gern!')], 'Klaus Ritter')]),
    W('w1-colleague-done', 'work', 'slack', 'en', 'Petra Wolf', '', [(28, 'them', 'Can you approve the 340 euros for the printer?'), (28, 'me', 'Will do in a minute.')],
      beside=[('channel', 'purchasing', [(27, 'them', 'Printer is ordered, Nina approved the 340 euros this morning. Thanks!')], 'Petra Wolf')]),
    W('w1-wish', 'personal', 'mail', 'pt', 'Beatriz Sá <beatriz.sa@post.example>', 'Um dia', [(150, 'them', 'Olá Nina, um dia tens de vir ver o mar connosco! Beatriz'), (149, 'me', 'Um dia vou, prometo!')]),
    W('w1-neighbour', 'personal', 'mail', 'en', 'Residents of Elm Lane <board@elmlane.example>', 'Street party', [(160, 'them', 'Dear neighbours, who wants to help with the street party on August 22? Let us know before August 1.')]),
]
