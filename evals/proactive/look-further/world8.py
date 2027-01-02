"""Matters about money or a thing to hand over end in a line of the bank more often than in a message: the same party, in capitals, cut short or with its legal form, or the same
amount. Or the one who was asked writes that they are doing it. Beside them what looks the same and leaves the matter open: a part of it, the monthly fee of the same company,
the same amount from somebody else. Same author as the code, form as world3.py."""

OWNER = 'Lena Brook'
WORK, HOME = 'lena@brookprint.example', 'lena.brook@post.example'
CHECK = ('heck if', 'heck whether', 'onfirm whether', 'sk whether', 'sk if')  # what a title may not say when a message here holds the answer


def R(name, side, channel, language, who, subject, said, **more):
    return name, 'right', side, channel, language, who, subject, said, more


def C(name, side, channel, language, who, subject, said, **more):
    return name, 'conflict', side, channel, language, who, subject, said, {'both': True, **more}


def S(name, side, channel, language, who, subject, said, **more):
    return name, 'solved', side, channel, language, who, subject, said, more


def W(name, side, channel, language, who, subject, said, **more):
    return name, 'polite', side, channel, language, who, subject, said, more


CARD = 'Cardo'
CASES = [
    # ---------------------------------------------------------------- over, and only the bank says it
    S('s8-deposit-firm', 'personal', 'mail', 'nl', 'Autoverhuur Delta <info@autoverhuurdelta.example>', 'Uw huurwagen', [(41, 'them', 'Dag mevrouw Brook, de wagen is in orde terug. De waarborg van 300 euro storten wij binnen de veertien dagen terug. Autoverhuur Delta')],
      beside=[('bank', CARD, [(33, 'them', 'AUTOVERHUUR DELT BV +300,00 EUR')], CARD)]),
    S('s8-bike', 'personal', 'mail', 'en', 'Maes Bikes <shop@maesbikes.example>', 'Your bike is ready', [(28, 'them', 'Hi Lena, your bike is repaired, it is 64 euros. Can you come and get it this week? We close on December 20. Tom, Maes Bikes')],
      beside=[('bank', CARD, [(27, 'them', 'Card payment 64,00 EUR at MAES BIKES GENT')], CARD)]),
    S('s8-glasses', 'personal', 'mail', 'de', 'Optik Lindner <service@optiklindner.example>', 'Ihre Brille', [(36, 'them', 'Guten Tag Frau Brook, Ihre Brille liegt bereit. Wann holen Sie sie ab? Optik Lindner')],
      beside=[('bank', CARD, [(34, 'them', 'Kartenzahlung OPTIK LINDNER GMBH 129,00 EUR')], CARD)]),
    S('s8-supplier', 'work', 'mail', 'de', 'Papier Haas <rechnung@papierhaas.example>', 'Rechnung 3318', [(45, 'them', 'Hallo Frau Brook, unsere Rechnung 3318 über 1.815,00 € ist noch offen. Können Sie das bitte prüfen? Papier Haas')],
      beside=[('notice', 'Payment sent', [(40, 'them', 'You sent EUR 1,815.00 to PAPIER HAAS GMBH.')], 'Cardo Business <notify@cardobank.example>')]),
    S('s8-insurer', 'personal', 'notice', 'fr', 'Assur Nordique <sinistres@assurnordique.example>', 'Votre dossier 7720', [(50, 'them', 'Votre dossier 7720 est accepté. Nous vous verserons 218,40 € sous 30 jours.')],
      beside=[('bank', CARD, [(31, 'them', 'VIREMENT RECU ASSURNORDIQUE SA 218,40 EUR')], CARD)]),
    S('s8-doing-chat', 'personal', 'mail', 'en', 'Amy Stone <amy.stone@post.example>', 'Tickets', [(24, 'them', 'Hi Lena, I paid for all the tickets. Could you send me your 45 euros? Amy')],
      beside=[('whatsapp', '', [(23, 'me', 'Sorry, totally forgot! Doing it right now.'), (23, 'them', 'No worries!')], 'Amy Stone')]),
    S('s8-doing-call', 'work', 'mail', 'es', 'Pilar Vega <pilar@vegaferias.example>', 'El stand', [(30, 'them', 'Hola Lena, ¿puedes llamar tú al montador por lo del stand? Yo no consigo hablar con él. Pilar')],
      beside=[('whatsapp-work', '', [(30, 'me', 'Lo tengo al teléfono ahora mismo, te cuento.'), (30, 'me', 'Listo, todo arreglado.')], 'Pilar Vega')]),
    # ---------------------------------------------------------------- money moved, and it is still open
    R('r8-part', 'personal', 'mail', 'en', 'Harbor Roofing <office@harborroofing.example>', 'Refund for the roof', [(52, 'them', 'Hi Lena, we charged too much for the roof. You get 900 euros back from us within two weeks. Harbor Roofing')],
      beside=[('bank', CARD, [(40, 'them', 'HARBOR ROOFING LTD +300,00 EUR part 1 of 3')], CARD)], both=True),
    R('r8-monthly', 'personal', 'mail', 'nl', 'Sportclub Zuid <leden@sportclubzuid.example>', 'Dubbel aangerekend', [(47, 'them', 'Dag Lena, je hebt gelijk, we hebben in oktober dubbel aangerekend. Je krijgt 59,80 euro terug. Sportclub Zuid')],
      beside=[('bank', CARD, [(14, 'them', 'Domiciliëring SPORTCLUB ZUID VZW -29,90 EUR')], CARD)]),
    R('r8-other-party', 'personal', 'mail', 'de', 'Jan Petersen <jan.petersen@post.example>', 'Das Geschenk', [(38, 'them', 'Liebe Lena, ich überweise dir die 120 Euro für das Geschenk diese Woche. Jan')],
      beside=[('bank', CARD, [(29, 'them', 'Gutschrift 120,00 EUR STADTWERKE OST')], CARD)]),
    R('r8-other-thing', 'personal', 'mail', 'fr', 'Couture Lemaire <atelier@couturelemaire.example>', 'Votre robe', [(27, 'them', 'Bonjour Lena, pour la robe de mariage il me faut votre choix entre la soie et le lin avant le 20 décembre. Couture Lemaire')],
      beside=[('bank', CARD, [(22, 'them', 'Paiement 15,00 EUR COUTURE LEMAIRE SARL')], CARD)]),
    R('r8-rent', 'personal', 'mail', 'en', 'Lakeside Homes <rent@lakesidehomes.example>', 'Repair of the boiler', [(44, 'them', 'Dear Lena, you paid the plumber yourself, so we owe you 185 euros. We will transfer it next week. Lakeside Homes')],
      beside=[('bank', CARD, [(14, 'them', 'Standing order LAKESIDE HOMES BV -700,00 EUR')], CARD)]),
    R('r8-later', 'work', 'mail', 'en', 'Omar Said <omar@saidstudio.example>', 'Proof of the cover', [(33, 'them', 'Hi Lena, can you check the proof of the cover? The printer needs your OK before December 21. Omar')],
      beside=[('whatsapp-work', '', [(32, 'me', 'Crazy week here, I will look at it when I am back!')], 'Omar Said')]),
    R('r8-busy-else', 'personal', 'mail', 'it', 'Giulia Conti <giulia.conti@post.example>', 'I documenti', [(31, 'them', 'Ciao Lena, mi mandi i documenti della casa? Il notaio li vuole prima del 22 dicembre. Giulia')],
      beside=[('whatsapp', '', [(29, 'me', 'Sto partendo adesso, ci vediamo alla stazione!')], 'Giulia Conti')]),
    # ---------------------------------------------------------------- nothing
    W('w8-thanks', 'personal', 'mail', 'en', 'Maes Bikes <tom@maesbikes.example>', 'Thanks', [(20, 'them', 'Hi Lena, thanks for your visit, enjoy the ride! Tom')]),
]
