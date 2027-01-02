"""What a to-do rests on: a matter whose newest word, other half or contradiction stands in another conversation, one matter asked in two places, and money
that runs on for nothing, in seven languages. Run first on the code before it was written for any of it. Form as world1.py."""

OWNER = 'Ines Calder'
WORK, HOME = 'ines@calderprints.example', 'ines.calder@post.example'
CHECK = ('heck if', 'heck whether', 'onfirm whether', 'sk whether', 'sk if')  # what a title may not say when a message here holds the answer


def R(name, side, channel, language, who, subject, said, **more):
    return name, 'right', side, channel, language, who, subject, said, more


def C(name, side, channel, language, who, subject, said, **more):
    return name, 'conflict', side, channel, language, who, subject, said, {'both': True, **more}


def W(name, side, channel, language, who, subject, said, **more):
    return name, 'polite', side, channel, language, who, subject, said, more


CASES = [
    # ---------------------------------------------------------------- money that runs on for nothing
    R('r5-sub-canceled', 'personal', 'mail', 'fr', 'Studio Yoga Lumen <contact@yogalumen.example>', 'Résiliation',
      [(101, 'me', 'Bonjour, je souhaite arrêter mon abonnement à la fin du mois. Ines Calder'), (100, 'them', 'Bonjour Ines, c\'est noté, votre abonnement est arrêté au 30 septembre.')],
      beside=[('notice', 'Votre reçu', [(12, 'them', 'Yoga Lumen : 42,00 € prélevés pour l\'abonnement de décembre 2026.')], 'Yoga Lumen <recus@yogalumen.example>')], both=True),
    R('r5-sub-same', 'work', 'notice', 'de', 'Aktenfach <rechnung@aktenfach.example>', 'Ihre Rechnung von Aktenfach',
      [(13, 'them', 'Aktenfach Team, sicherer Speicher für alle Ihre Dateien. 24,00 € für Dezember 2026 wurden abgebucht.')],
      beside=[('notice', 'Your Cloudcrate receipt', [(7, 'them', 'Cloudcrate Business, keep and share your files. $30.00 for December 2026 was charged to your card.')], 'Cloudcrate <billing@cloudcrate.example>')], both=True),
    R('r5-sub-nobody', 'work', 'slack', 'en', 'Tobias Wren', '',
      [(40, 'them', 'By the way, we are all off Planwise since the summer, the whole team is on the new board.'), (40, 'me', 'Good to know!')],
      beside=[('notice', 'Planwise invoice', [(10, 'them', 'Planwise, 6 members: €54.00 for December 2026 was charged to your card.')], 'Planwise <billing@planwise.example>')], both=True),
    R('r5-sub-gone', 'work', 'mail', 'es', 'Marina Soto <marina@calderprints.example>', 'Mi último día',
      [(66, 'them', 'Hola Ines: hoy es mi último día, ya he devuelto el portátil. Gracias por todo. Marina'), (66, 'me', '¡Mucha suerte, Marina!')],
      beside=[('notice', 'Su factura de Dibujario', [(9, 'them', 'Dibujario, 2 licencias: Ines Calder, Marina Soto. 58,00 € al mes, cobrados el 6 de diciembre de 2026.')], 'Dibujario <facturas@dibujario.example>')], both=True),
    R('r5-sub-trial', 'personal', 'notice', 'nl', 'Kookboekje <hallo@kookboekje.example>', 'Je proefperiode loopt af',
      [(6, 'them', 'Je gratis proefperiode van Kookboekje eindigt op 21 december. Daarna betaal je € 59,99 per jaar, tenzij je voor die dag opzegt.')],
      beside=[('whatsapp', '', [(18, 'them', 'Bevalt die kookapp?'), (18, 'me', 'Nee, ik zeg hem op voor hij geld kost.')], 'Lotte Smit')], both=True),
    R('r5-sub-intended', 'personal', 'whatsapp', 'it', 'Paolo Riva', '',
      [(50, 'them', 'Ma tu vai ancora in piscina?'), (50, 'me', 'No, da mesi. Devo disdire l\'abbonamento della piscina Onda.')],
      beside=[('notice', 'Ricevuta Onda', [(11, 'them', 'Piscina Onda, abbonamento mensile: 38,00 € addebitati per dicembre 2026.')], 'Piscina Onda <ricevute@piscinaonda.example>')], both=True),
    R('r5-sub-pair', 'personal', 'notice', 'pt', 'Cofre Seguro <faturas@cofreseguro.example>', 'O seu recibo',
      [(15, 'them', 'Cofre Seguro Premium, todas as suas palavras-passe num só lugar: 3,99 € por mês, cobrados em dezembro de 2026.')],
      beside=[('notice', 'Kvitto från Nyckelknippa', [(5, 'them', 'Nyckelknippa Plus, dina lösenord på alla enheter: 45 kr dragna för december 2026.')], 'Nyckelknippa <kvitto@nyckelknippa.example>')], both=True),
    R('r5-sub-price', 'work', 'notice', 'sv', 'Bildbanken <faktura@bildbanken.example>', 'Ditt abonnemang förnyas',
      [(8, 'them', 'Ditt årsabonnemang hos Bildbanken förnyas den 29 december 2026 för 2 400 kr.')],
      beside=[('mail', 'Bilder', [(30, 'them', 'Hej Ines, vi köper inga bilder längre, Jonas fotar allt själv nu. Maja'), (30, 'me', 'Då säger jag upp Bildbanken före nyår. Ines')], 'Maja Lund <maja@calderprints.example>')], both=True),
    W('w5-sub-apart', 'personal', 'notice', 'it', 'Il Quotidiano Blu <abbonamenti@quotidianoblu.example>', 'Ricevuta',
      [(14, 'them', 'Il Quotidiano Blu, il giornale ogni mattina: 9,00 € addebitati per dicembre 2026.')],
      beside=[('notice', 'Receipt from Runmate', [(6, 'them', 'Runmate, training plans for runners. €6.00 for December 2026 was charged to your card.')], 'Runmate <receipts@runmate.example>')]),
    W('w5-sub-ended', 'work', 'mail', 'nl', 'Stempelhuis <service@stempelhuis.example>', 'Opzegging',
      [(62, 'me', 'Dag, ik zeg ons abonnement op. Ines Calder'), (61, 'them', 'Dag Ines, geregeld. De laatste betaling is die van november.')],
      beside=[('notice', 'Betaling Stempelhuis', [(38, 'them', 'Stempelhuis: € 19,00 afgeschreven voor november 2026. Dit was je laatste betaling.')], 'Stempelhuis <facturen@stempelhuis.example>')]),
    # ---------------------------------------------------------------- the newest word stands elsewhere, and says what to do now
    R('r5-new-spot', 'personal', 'mail', 'de', 'Kita Sonnenhof <leitung@kitasonnenhof.example>', 'Warteliste',
      [(58, 'them', 'Liebe Frau Calder, im Moment ist kein Platz frei. Möchten Sie Nilo auf der Warteliste lassen? Frau Adler')],
      beside=[('whatsapp', '', [(7, 'them', 'Hier Adler von der Kita. Für Nilo ist ab Februar ein Platz frei! Ich halte ihn bis zum 19. Dezember, brauche aber Ihre Antwort.')], 'Renate Adler')], both=True, never=CHECK),
    R('r5-new-here', 'work', 'mail', 'en', 'Holger Brandt <holger@brandtpaper.example>', 'The cream paper',
      [(44, 'them', 'Hi Ines, the cream paper is sold out. As soon as it is in again, you tell me how many sheets you want. Holger'), (43, 'me', 'Will do, thanks! Ines')],
      beside=[('slack', '', [(6, 'them', 'Holger dropped by: the cream paper is in again, he keeps it for us until December 20 but needs the number of sheets.')], 'Tobias Wren')], both=True, never=CHECK),
    R('r5-new-price', 'work', 'mail', 'fr', 'Odile Marchand <odile@marchandreliure.example>', 'Reliure des livres',
      [(35, 'them', 'Bonjour Ines, la reliure des 300 livres coûte 1 150 €. Je commence quand vous dites oui. Odile')],
      beside=[('linkedin', '', [(9, 'them', 'Bonjour Ines, pour les livres je peux vous faire 980 € si vous me répondez avant le 20 décembre.')], 'Odile Marchand')], both=True, open='980'),
    R('r5-new-form', 'personal', 'mail', 'pt', 'Clínica Ribeiro <geral@clinicaribeiro.example>', 'Exame do Nilo',
      [(30, 'them', 'Cara Ines, para marcar o exame do Nilo precisamos do cartão de saúde dele. Pode enviar uma cópia? Clínica Ribeiro')],
      beside=[('whatsapp', '', [(8, 'them', 'Olá Ines, aqui a Rita da Clínica Ribeiro: temos vaga para o Nilo no dia 22 de dezembro, só falta a cópia do cartão.')], 'Rita Ribeiro')], both=True),
    # ---------------------------------------------------------------- two people who say different things
    C('c5-day', 'work', 'mail', 'en', 'Galerie Noor <noor@galerienoor.example>', 'Hanging the prints',
      [(20, 'them', 'Hi Ines, we hang your prints on January 14, please bring them the day before. Can you confirm? Noor')],
      beside=[('slack', '', [(8, 'them', 'Noor\'s gallery just told me the hanging is on January 9, so the prints have to be there on the 8th.')], 'Tobias Wren')]),
    C('c5-amount', 'work', 'mail', 'de', 'Druckerei Falk <buero@druckereifalk.example>', 'Angebot Plakate',
      [(25, 'them', 'Hallo Ines, die Plakate kosten 640 €, wie besprochen. Sollen wir drucken? Druckerei Falk')],
      beside=[('slack', '', [(14, 'them', 'Falk told me on the phone the posters are 540 euros, that is what I put in the budget.')], 'Maja Lund')]),
    C('c5-who', 'personal', 'mail', 'es', 'Carmen Vidal <carmen.vidal@post.example>', 'Regalo de papá',
      [(28, 'them', 'Ines, el reloj para papá lo compras tú, ¿verdad? Lo necesitamos para el 24 de diciembre. Carmen')],
      beside=[('whatsapp', '', [(13, 'them', 'Carmen me dijo que el reloj de papá lo compro yo, pero yo pensaba que lo comprabas tú. ¿Quién lo hace?')], 'Diego Vidal')]),
    C('c5-place', 'personal', 'whatsapp', 'it', 'Sara Conti', '',
      [(16, 'them', 'La cena del 20 dicembre è da noi a casa. Porti il dolce?')],
      beside=[('whatsapp', '', [(7, 'them', 'Ciao Ines, la cena del 20 dicembre di Sara la facciamo al ristorante Il Faro, non serve portare niente. Ci sei?')], 'Marco Conti')]),
    # ---------------------------------------------------------------- one decision, asked in two places by the same person
    R('r5-two-places', 'work', 'mail', 'nl', 'Joost Maas <joost@maasframes.example>', 'Lijsten in eik of noten',
      [(27, 'them', 'Dag Ines, worden de lijsten in eik of in noten? Ik zaag ze op 21 december. Joost')],
      beside=[('whatsapp-work', '', [(10, 'them', 'Ines, heb je al gekozen tussen eik en noten voor de lijsten? Ik moet het voor de 21e weten.')], 'Joost Maas')], both=True),
    R('r5-two-mails', 'personal', 'mail', 'en', 'Harriet Cole <harriet.cole@post.example>', 'The cottage in May',
      [(48, 'them', 'Hi Ines, do we take the cottage for the week of May 8 or the week of May 15? Harriet')],
      beside=[('mail', 'Cottage again', [(12, 'them', 'Ines, the owner of the cottage wants to know on December 22 which of the two weeks in May we take. Which one? Harriet')], 'Harriet Cole <harriet.cole@post.example>')], both=True),
    R('r5-two-matters', 'work', 'mail', 'en', 'Omid Rahimi <omid@rahimiprints.example>', 'Your press',
      [(33, 'them', 'Hi Ines, may I use your press on January 12? I need to know before Christmas. Omid')],
      beside=[('whatsapp-work', '', [(9, 'them', 'Did you like the concert?'), (9, 'me', 'Loved it!')], 'Omid Rahimi')]),
    # ---------------------------------------------------------------- nothing to do
    W('w5-thanks', 'personal', 'mail', 'en', 'Abel Stone <abel.stone@post.example>', 'Your visit', [(22, 'them', 'Dear Ines, it was lovely to have you here. Let us do that again some time! Abel')]),
    W('w5-theirs', 'work', 'mail', 'de', 'Karin Voss <karin@vossdesign.example>', 'Entwurf', [(15, 'them', 'Hallo Ines, ich schicke dir den Entwurf, sobald er fertig ist. Das dauert noch bis Ende Januar. Karin'), (15, 'me', 'Kein Problem, lass dir Zeit!')]),
    W('w5-answered', 'work', 'slack', 'en', 'Maja Lund', '', [(19, 'them', 'Can you send me the logo?'), (19, 'me', 'Just mailed it to you.')]),
]
