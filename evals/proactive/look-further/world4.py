"""The kinds of world3.py once more, with other people, words and amounts. Written before the code for them was, and run only after it was done: what it
says counts for more than world3, which the code was changed against. Form as world1.py."""

OWNER = 'Felix Arnaud'
WORK, HOME = 'felix@arnaudgardens.example', 'felix.arnaud@post.example'


def R(name, side, channel, language, who, subject, said, **more):
    return name, 'right', side, channel, language, who, subject, said, more


def S(name, side, channel, language, who, subject, said, **more):
    return name, 'solved', side, channel, language, who, subject, said, more


def W(name, side, channel, language, who, subject, said, **more):
    return name, 'polite', side, channel, language, who, subject, said, more


CASES = [
    # ---------------------------------------------------------------- settled somewhere else
    S('s4-loan-back', 'personal', 'whatsapp', 'en', 'Dennis Ray', '',
      [(64, 'them', 'Thanks for paying my ticket! You get the 62.50 back on Friday.'), (64, 'me', 'No problem!')],
      beside=[('bank', 'Ostbank', [(57, 'them', 'Incoming transfer 62,50 EUR, RAY DENNIS, "ticket"')], 'Ostbank')]),
    S('s4-supplier-paid', 'work', 'mail', 'it', 'Vivai Moretti <amministrazione@vivaimoretti.example>', 'Fattura 88/2026',
      [(42, 'them', 'Buongiorno Felix, la fattura 88/2026 di 3.180,50 euro scade il 15 dicembre. Ci conferma il pagamento? Vivai Moretti')],
      beside=[('notice', 'Virement effectué', [(32, 'them', 'Votre virement de 3 180,50 € à VIVAI MORETTI SRL a été exécuté.')], 'Banque Aster <alertes@banqueaster.example>')]),
    S('s4-answer-phone', 'work', 'mail', 'de', 'Ulrike Hahn <ulrike@hahnstein.example>', 'Welcher Kies?',
      [(33, 'them', 'Hallo Felix, nehmen wir den hellen oder den dunklen Kies für den Hof? Ich bestelle am 18. Dezember. Ulrike')],
      beside=[('slack', '', [(25, 'them', 'Ulrike called, I told her you want the light gravel for the courtyard. She has ordered it.'), (25, 'me', 'Perfect, thank you.')], 'Nadia Petit')]),
    S('s4-tool-back', 'personal', 'mail', 'en', 'Maureen Webb <maureen.webb@post.example>', 'My ladder',
      [(52, 'them', 'Dear Felix, could I have my long ladder back before the holidays? The gutter needs cleaning. Maureen')],
      beside=[('whatsapp', '', [(44, 'me', 'I put the ladder behind your shed just now.'), (44, 'them', 'Found it, you are a star!')], 'Maureen Webb')]),
    S('s4-dentist', 'personal', 'notice', 'fr', 'Cabinet Dentaire Morel <rappel@cabinetmorel.example>', 'Votre contrôle annuel',
      [(35, 'them', 'Bonjour Monsieur Arnaud, votre contrôle annuel est à prévoir avant le 31 janvier. Merci de prendre rendez-vous.')],
      beside=[('calendar', 'Dentiste Morel', [(-20, 'them', '12 rue des Acacias')], 'Morel')]),
    S('s4-review-meet', 'work', 'mail', 'en', 'Sanne Vos <sanne@vosplanning.example>', 'Plans for the roof garden',
      [(30, 'them', 'Hi Felix, we still have to go through the roof garden plans together before the year ends. When does it suit you? Sanne')],
      beside=[('calendar', 'Roof garden plans', [(-1, 'them', 'Office Vos')], 'Sanne Vos <sanne@vosplanning.example>')]),
    S('s4-shop-credit', 'personal', 'notice', 'de', 'Werkzeugwelt <service@werkzeugwelt.example>', 'Ihre Rücksendung 220981',
      [(61, 'them', 'Ihre Rücksendung 220981 ist angekommen. Wir erstatten Ihnen 74,95 € innerhalb von 14 Tagen.')],
      beside=[('bank', 'Ostbank', [(50, 'them', 'Gutschrift 74,95 EUR WERKZEUGWELT GMBH')], 'Ostbank')]),
    S('s4-tickets', 'personal', 'whatsapp', 'nl', 'Bram Kuipers', '',
      [(39, 'them', 'Koop jij de kaartjes voor het concert van 4 februari? Ze gaan snel!'), (39, 'me', 'Ja, doe ik vanavond.')],
      beside=[('notice', 'Je kaartjes zijn binnen', [(38, 'them', 'Bedankt voor je bestelling! 2 kaartjes voor het concert op 4 februari zitten in je account.')], 'Podium Noord <tickets@podiumnoord.example>')]),
    S('s4-permit', 'work', 'mail', 'en', 'City Parks Office <parks@cityoflund.example>', 'Permit for Mill Square',
      [(57, 'them', 'Dear Mr Arnaud, we miss the drawing of the drains for the Mill Square permit. Please send it. City Parks Office')],
      beside=[('channel', 'mill-square', [(21, 'them', 'Good news: the city approved the Mill Square permit, drains and all!')], 'Nadia Petit')]),
    S('s4-report-linkedin', 'work', 'linkedin', 'en', 'Aldo Bianchi', '',
      [(48, 'them', 'Can you introduce me to the people of the botanic garden?'), (48, 'me', 'Of course, I will do that this week.')],
      beside=[('mail', 'Meet Aldo', [(45, 'me', 'Hi Petra, meet Aldo Bianchi, who would love to talk to the botanic garden. Aldo, Petra runs it. Felix')], 'Petra Lind <petra@botaniclund.example>')]),
    # ---------------------------------------------------------------- looks settled and isn't
    R('r4-loan-other', 'personal', 'whatsapp', 'en', 'Colin Nash', '',
      [(63, 'them', 'I owe you 45 for the dinner, you get it this weekend!'), (63, 'me', 'Sure!')],
      beside=[('bank', 'Ostbank', [(55, 'them', 'Incoming transfer 45,00 EUR, MEYER LAURA, "book club"')], 'Ostbank')]),
    R('r4-supplier-other', 'work', 'mail', 'fr', 'Pierres du Sud <compta@pierresdusud.example>', 'Facture 5502',
      [(37, 'them', 'Bonjour Felix, la facture 5502 de 890 € n\'est toujours pas réglée. Merci de la payer avant le 22 décembre, sinon nous arrêtons la livraison. Pierres du Sud')],
      beside=[('notice', 'Virement effectué', [(34, 'them', 'Votre virement de 890,00 € à GARAGE LEROUX a été exécuté.')], 'Banque Aster <alertes@banqueaster.example>')]),
    R('r4-person-other', 'work', 'mail', 'de', 'Jakob Stein <jakob@steinbaumschule.example>', 'Die Eichen für den Park',
      [(32, 'them', 'Hallo Felix, sollen es acht oder zehn Eichen werden? Ich grabe sie am 21. Dezember aus. Jakob')], before=[(99, 'me', 'Hallo Jakob, danke für den Besuch! Felix')],
      beside=[('whatsapp-work', '', [(15, 'me', 'Hast du meine Mütze gefunden?'), (15, 'them', 'Ja, die grüne liegt hier!')], 'Jakob Stein')]),
    R('r4-calendar-past', 'work', 'mail', 'en', 'Priya Shah <priya@shahhomes.example>', 'Walk through the back garden',
      [(28, 'them', 'Hi Felix, can you come by to look at the back garden before January 10? Tell me a day, then I open the gate. Priya')],
      beside=[('calendar', 'Lunch with Priya from the choir', [(14, 'them', 'Cafe Nord')], 'Choir')]),
    R('r4-delivered-other', 'personal', 'notice', 'nl', 'Meubelhuis Zand <service@meubelhuiszand.example>', 'Uw klacht over de tafel',
      [(53, 'them', 'Dag meneer Arnaud, u krijgt binnen drie weken een nieuw tafelblad van ons, zonder kosten. Meubelhuis Zand')],
      beside=[('notice', 'Je pakket is geleverd', [(41, 'them', 'Je pakket van Boekhandel Lent is vandaag bij je buren afgegeven.')], 'PakketPost <info@pakketpost.example>')]),
    R('r4-half-refund', 'personal', 'mail', 'en', 'Seaview Rentals <office@seaviewrentals.example>', 'Your canceled stay',
      [(70, 'them', 'Dear Felix, we will give you back the full 520 euros within three weeks. Seaview Rentals')],
      beside=[('bank', 'Ostbank', [(52, 'them', 'Incoming transfer 260,00 EUR, SEAVIEW RENTALS, "stay 1/2"')], 'Ostbank')], both=True),
    # ---------------------------------------------------------------- half of it stands elsewhere
    R('r4-half-moved', 'work', 'mail', 'sv', 'Karin Ek <karin@ekmaskiner.example>', 'Grävmaskin i januari',
      [(56, 'me', 'Hej Karin, vi hyr grävmaskinen den 12 januari. Felix'), (55, 'them', 'Hej Felix, bokat! Du kan avboka gratis till den 23 december. Karin')],
      beside=[('channel', 'mill-square', [(8, 'them', 'Heads-up: the ground at Mill Square is frozen, digging only starts in March.')], 'Nadia Petit')], both=True),
    R('r4-half-deadline', 'personal', 'mail', 'es', 'Lucía Prado <lucia.prado@post.example>', 'Las fotos de la boda',
      [(78, 'them', 'Hola Felix: ¿me puedes mandar las fotos que hiciste en la boda? Quiero hacer un álbum. Lucía')],
      beside=[('whatsapp', '', [(9, 'them', 'Felix, el álbum va a la imprenta el 19 de diciembre, ¡solo faltan tus fotos!')], 'Lucía Prado')], both=True),
    R('r4-half-colleague', 'work', 'mail', 'en', 'Harold Quist <harold@quistestate.example>', 'Hedge along the road',
      [(40, 'them', 'Hi Felix, can you give me a price for the hedge along the road? Harold')],
      beside=[('slack', '', [(10, 'them', 'Harold Quist called: if he has no price for the hedge by December 20 he goes to someone else.'), (10, 'me', 'Ok!')], 'Nadia Petit')], both=True),
    # ---------------------------------------------------------------- subscriptions, by mail alone
    R('r4-sub-charged', 'work', 'mail', 'de', 'Plantbase Team <team@plantbase.example>', 'Kündigung',
      [(95, 'me', 'Hallo, ich kündige Plantbase zum 30. September. Felix Arnaud'), (94, 'them', 'Hallo Felix, deine Kündigung zum 30. September ist bestätigt. Danach buchen wir nichts mehr ab.')],
      beside=[('notice', 'Ihre Rechnung von Plantbase', [(13, 'them', 'Plantbase Pro, Dezember 2026: 29,00 € wurden von Ihrer Karte abgebucht.')], 'Plantbase <rechnung@plantbase.example>')], both=True),
    R('r4-sub-twice', 'personal', 'notice', 'en', 'Tunewave <receipts@tunewave.example>', 'Your Tunewave receipt',
      [(9, 'them', 'Tunewave Premium: all your music without ads. €11.99 for December 2026 was charged to your card.')],
      beside=[('notice', 'Votre reçu Melodio', [(16, 'them', 'Melodio Illimité, toute la musique en illimité : 10,99 € débités pour décembre 2026.')], 'Melodio <factures@melodio.example>')], both=True),
    R('r4-sub-price', 'work', 'mail', 'en', 'Nadia Petit <nadia@arnaudgardens.example>', 'Sketchplan',
      [(75, 'them', 'Hi Felix, nobody in the team uses Sketchplan any more, we do it all in the other program now. Nadia'), (75, 'me', 'Good point, I will cancel it before it renews.')],
      beside=[('notice', 'Your plan renews soon', [(12, 'them', 'Your Sketchplan yearly plan renews on December 28, 2026 for €348.00.')], 'Sketchplan <billing@sketchplan.example>')], both=True),
    W('w4-sub-apart', 'personal', 'notice', 'en', 'Daily Lantern <subs@dailylantern.example>', 'Your receipt',
      [(11, 'them', 'Daily Lantern, the morning newspaper: €12.00 for December 2026 was charged to your card.')],
      beside=[('notice', 'Receipt from Filmloft', [(8, 'them', 'Filmloft: movies and series at home. €9.00 for December 2026 was charged to your card.')], 'Filmloft <receipts@filmloft.example>')]),
    W('w4-sub-once', 'work', 'mail', 'en', 'Mapwell Support <support@mapwell.example>', 'Please cancel',
      [(70, 'me', 'Hi, please cancel our Mapwell plan. Felix'), (69, 'them', 'Hi Felix, canceled. Your plan runs until December 1 and you pay until then. Mapwell')],
      beside=[('notice', 'Mapwell receipt', [(43, 'them', 'We charged €25.00 for Mapwell, November 2026.')], 'Mapwell <billing@mapwell.example>')]),
]
