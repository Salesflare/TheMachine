"""A third made-up owner. What ends a matter stands somewhere else here: at the bank, in a chat, on the calendar or with somebody else, mostly in
another account than the matter itself. Beside each kind stand cases where something looks like the end and isn't: the same amount from somebody else,
the same person about another thing. And subscriptions, as they come in by mail alone. Same author as the code, form as world1.py.
beside: other messages as in `since`; both: the first of those has to be in the to-do's evidence too; anchor: 'since' when the words that count are there."""

OWNER = 'Mara Lindqvist'
WORK, HOME = 'mara@lindqvistfilm.example', 'mara.lindqvist@post.example'


def R(name, side, channel, language, who, subject, said, **more):
    return name, 'right', side, channel, language, who, subject, said, more


def S(name, side, channel, language, who, subject, said, **more):
    return name, 'solved', side, channel, language, who, subject, said, more


def W(name, side, channel, language, who, subject, said, **more):
    return name, 'polite', side, channel, language, who, subject, said, more


BANK = 'Nordea Kort <no-reply@nordkort.example>'
CASES = [
    # ---------------------------------------------------------------- settled somewhere else
    S('s3-deposit-bank', 'personal', 'mail', 'en', 'Harriet Cole <harriet.cole@post.example>', 'Deposit for the cottage',
      [(74, 'me', 'Hi Harriet, the keys are back in the box. When do we get the deposit of 350 euros? Mara'), (73, 'them', 'Hi Mara, all fine, I will send the 350 euros back next week. Harriet')],
      beside=[('bank', 'Nordkort', [(64, 'them', 'H COLE: +350,00 EUR. Your balance was updated.')], 'Nordkort')]),
    S('s3-invoice-paid', 'work', 'mail', 'de', 'Studio Brandt <buchhaltung@studiobrandt.example>', 'Rechnung 2026-118',
      [(50, 'them', 'Hallo Mara, anbei unsere Rechnung 2026-118 über 1.240,00 €, zahlbar bis 30. November. Kannst du sie diese Woche überweisen? Jens Brandt')],
      beside=[('notice', 'Payment sent', [(41, 'them', 'You sent EUR 1,240.00 to Studio Brandt GmbH from your business account.')], 'Merkur Business <notify@merkurbank.example>')]),
    S('s3-fee-off', 'work', 'mail', 'en', 'Omar Haddad <omar@haddadsound.example>', 'My fee for the mix',
      [(66, 'me', 'Hi Omar, I will pay your 900 euros for the mix as soon as the client has paid us. Mara'), (66, 'them', 'Thanks Mara, no stress. Omar')],
      beside=[('notice', 'Betaling uitgevoerd', [(39, 'them', 'Overschrijving van € 897,50 naar O. Haddad uitgevoerd. Kosten van de bank afgetrokken: € 2,50.')], 'Merkur Business <notify@merkurbank.example>')]),
    S('s3-chat-answer', 'work', 'mail', 'sv', 'Linnea Berg <linnea@bergcasting.example>', 'Vilken skådespelare?',
      [(37, 'them', 'Hej Mara, vilken av de tre tar vi till filmen om hamnen? Jag måste svara agenturen före den 20 december. Linnea')],
      beside=[('whatsapp-work', '', [(30, 'me', 'We take the second one, the woman with the red scarf.'), (30, 'them', 'Super, jag ringer agenturen nu!')], 'Linnea Berg')]),
    S('s3-other-person', 'work', 'mail', 'en', 'Theo Marsh <theo@marshrentals.example>', 'Camera crane',
      [(45, 'them', 'Hi Mara, the crane is still at your place. When can we pick it up? We need it back before December 22. Theo')],
      beside=[('slack', '', [(33, 'them', 'Marsh Rentals just came by for the crane, I gave it to them and they signed for it.'), (33, 'me', 'Thanks for doing that!')], 'Yusuf Demir')]),
    S('s3-calendar', 'personal', 'mail', 'nl', 'Praktijk De Linde <afspraken@praktijkdelinde.example>', 'Nieuwe afspraak nodig',
      [(40, 'them', 'Dag mevrouw Lindqvist, uw controle moet voor eind januari gebeuren. Wilt u ons een datum laten weten? Praktijk De Linde, dokter Maes')],
      beside=[('calendar', 'Controle dokter Maes, Praktijk De Linde', [(-23, 'them', 'Lindelaan 4')], 'De Linde')]),
    S('s3-calendar-meet', 'work', 'mail', 'fr', 'Camille Roy <camille@royproduction.example>', 'On se voit quand ?',
      [(34, 'them', 'Bonjour Mara, il faut qu\'on parle du contrat de coproduction avant Noël. Quel jour te convient ? Camille')],
      beside=[('calendar', 'Coproduction contract with Camille', [(-2, 'them', 'Video call')], 'Camille Roy <camille@royproduction.example>')]),
    S('s3-refund-card', 'personal', 'notice', 'en', 'Bluewing Air <no-reply@bluewing.example>', 'Your refund BW-40418',
      [(70, 'them', 'Your request BW-40418 was approved. We will refund 189.40 USD to your card within 30 days.')],
      beside=[('bank', 'Nordkort', [(48, 'them', 'Refund received: 172,15 EUR (189,40 USD) BLUEWING AIR')], 'Nordkort')]),
    S('s3-family-group', 'personal', 'whatsapp', 'es', 'Tía Rosa', '',
      [(28, 'them', 'Mara, ¿puedes comprar tú el regalo de la abuela? Lo necesitamos antes del 24.'), (28, 'me', 'Sí, lo compro yo esta semana.')],
      beside=[('group', 'Familia', [(19, 'them', 'El regalo de la abuela ya está, lo compró Mara y lo tengo yo en casa. ¡Precioso!')], 'Primo Luis')]),
    S('s3-signed', 'work', 'mail', 'en', 'Greta Novak <greta@novaklegal.example>', 'Release form harbor film',
      [(55, 'them', 'Hi Mara, we need your signature on the release form before the film goes out. Can you sign it? Greta')],
      beside=[('notice', 'Completed: Release form harbor film', [(51, 'them', 'Everybody has signed "Release form harbor film". Signed by Mara Lindqvist and Greta Novak. A copy is attached.')], 'Signwell <no-reply@signwell.example>')]),
    S('s3-sent-elsewhere', 'work', 'linkedin', 'en', 'Pablo Ferrer', '',
      [(62, 'them', 'Could you send me the budget of the harbor film? My board asks for it.'), (62, 'me', 'Sure, you get it from me this week!')],
      beside=[('mail', 'Budget harbor film', [(58, 'me', 'Hi Pablo, as promised on LinkedIn: here is the budget. Mara')], 'Pablo Ferrer <pablo@ferrerfund.example>')]),
    S('s3-called-off', 'personal', 'mail', 'de', 'Anja Keller <anja.keller@post.example>', 'Umzug am 10. Januar',
      [(31, 'them', 'Liebe Mara, kannst du mir am 10. Januar beim Umzug helfen? Ich brauche noch zwei Leute. Anja')],
      beside=[('whatsapp', '', [(12, 'them', 'Der Umzug fällt aus, ich bleibe doch in der Wohnung! Danke trotzdem.')], 'Anja Keller')]),
    # ---------------------------------------------------------------- looks settled and isn't
    R('r3-deposit-other', 'personal', 'mail', 'en', 'Walter Finch <walter.finch@post.example>', 'Deposit for the garage',
      [(76, 'me', 'Hi Walter, I left the garage empty. Can you send back the deposit of 280 euros? Mara'), (75, 'them', 'Hi Mara, sure, you have the 280 euros within two weeks. Walter')],
      beside=[('bank', 'Nordkort', [(60, 'them', 'S PALMER: +280,00 EUR. Your balance was updated.')], 'Nordkort')]),
    R('r3-invoice-other', 'work', 'mail', 'de', 'Lichtwerk Vogt <rechnung@lichtwerkvogt.example>', 'Rechnung 7731',
      [(38, 'them', 'Hallo Mara, unsere Rechnung 7731 über 640,00 € ist noch offen. Bitte überweise sie bis zum 20. Dezember, sonst kommt eine Mahngebühr dazu. Tom Vogt')],
      beside=[('notice', 'Payment sent', [(36, 'them', 'You sent EUR 640.00 to Hafen Catering from your business account.')], 'Merkur Business <notify@merkurbank.example>')]),
    R('r3-person-other', 'work', 'mail', 'en', 'Ines Falk <ines@falkcolor.example>', 'Which look for the harbor film?',
      [(36, 'them', 'Hi Mara, warm or cold colors for the harbor film? I start grading on December 21 and need your choice before that. Ines')],
      before=[(90, 'me', 'Hi Ines, happy to work with you. Mara')],
      beside=[('whatsapp-work', '', [(20, 'them', 'Did you find your umbrella?'), (20, 'me', 'Yes, it was in the car, thanks!')], 'Ines Falk')]),
    R('r3-calendar-other', 'personal', 'mail', 'nl', 'Garage Peeters <info@garagepeeters.example>', 'Uw wagen moet gekeurd worden',
      [(29, 'them', 'Dag Mara, uw wagen moet voor 15 januari gekeurd worden, anders mag u er niet meer mee rijden. Welke dag kan u langskomen? Garage Peeters')],
      beside=[('calendar', 'Koffie met Peeters van de buren', [(-3, 'them', 'Thuis')], 'Buren')]),
    R('r3-signed-other', 'work', 'mail', 'en', 'Boris Lang <boris@langinsurance.example>', 'Insurance for the shoot',
      [(26, 'them', 'Hi Mara, the insurance for the January shoot only starts when you signed the form I sent. Please do that before January 5. Boris')], files=['Shoot insurance to sign.pdf'],
      beside=[('notice', 'Completed: Location agreement pier 9', [(22, 'them', 'Everybody has signed "Location agreement pier 9". A copy is attached.')], 'Signwell <no-reply@signwell.example>')]),
    R('r3-group-other', 'personal', 'whatsapp', 'pt', 'Rita Nunes', '',
      [(24, 'them', 'Mara, trazes tu o vinho para a festa de dia 31? São 20 pessoas, tenho de saber até dia 20.')],
      beside=[('group', 'Festa de ano novo', [(18, 'them', 'O vinho para a minha festa de anos já está comprado, obrigado a todos!')], 'Nuno Alves')]),
    R('r3-part-paid', 'work', 'mail', 'en', 'Kestrel Media <accounts@kestrelmedia.example>', 'Our payment to you',
      [(58, 'them', 'Hi Mara, we will transfer the 2,400 euros for the trailer in two parts, both before the end of November. Dana, Kestrel Media')],
      before=[(80, 'me', 'Hi Dana, here is our invoice for the trailer. Mara')],
      beside=[('notice', 'Payment received', [(49, 'them', 'You received EUR 1,200.00 from Kestrel Media Ltd. Reference: trailer part 1 of 2.')], 'Merkur Business <notify@merkurbank.example>')], both=True),
    # ---------------------------------------------------------------- half of it stands elsewhere
    R('r3-half-news', 'work', 'mail', 'en', 'Silas Holt <silas@holtstages.example>', 'Stage B in January',
      [(61, 'me', 'Hi Silas, we take stage B from January 11 to 15. Mara'), (60, 'them', 'Booked! You can still cancel for free until December 22. Silas')],
      beside=[('slack', '', [(9, 'them', 'The client moved the whole January shoot to March, they just called me.'), (9, 'me', 'Ok, good to know!')], 'Yusuf Demir')], both=True),
    R('r3-half-reminder', 'work', 'mail', 'fr', 'Luc Garnier <luc@garnierfestival.example>', 'Votre film au festival',
      [(68, 'them', 'Bonjour Mara, nous aimerions montrer votre film sur le port. Pouvez-vous nous envoyer une copie et un résumé ? Luc Garnier')],
      beside=[('linkedin', '', [(11, 'them', 'Bonjour Mara, je n\'ai pas eu de réponse à mon mail. Le programme ferme le 19 décembre, il nous faut la copie avant.')], 'Luc Garnier')], both=True),
    R('r3-half-price', 'personal', 'whatsapp', 'en', 'Joan Pike', '',
      [(47, 'them', 'You can have my old piano for 400, if you want it. Tell me before Christmas!'), (47, 'me', 'Ooh yes, let me think about where to put it.')],
      beside=[('mail', 'The piano', [(10, 'them', 'Hi Mara, somebody else offered 450 for the piano. You still go first, but I need to know by December 20. Joan')], 'Joan Pike <joan.pike@post.example>')], both=True),
    # ---------------------------------------------------------------- subscriptions, by mail alone
    R('r3-sub-charged', 'personal', 'mail', 'en', 'Fernly Support <support@fernly.example>', 'Cancel my plan',
      [(82, 'me', 'Hi, please cancel my Fernly plan from October 1. Mara'), (81, 'them', 'Hi Mara, your Fernly plan is canceled and ends on September 30. You will not be charged again. Fernly Support')],
      beside=[('notice', 'Your Fernly receipt', [(14, 'them', 'We charged €14.99 to your card for Fernly Plus, December 2026. Thank you!')], 'Fernly <billing@fernly.example>'),
              ('notice', 'Your Fernly receipt', [(44, 'them', 'We charged €14.99 to your card for Fernly Plus, November 2026. Thank you!')], 'Fernly <billing@fernly.example>')], both=True),
    R('r3-sub-twice', 'work', 'notice', 'en', 'Taskhive <billing@taskhive.example>', 'Your Taskhive invoice',
      [(13, 'them', 'Invoice for Taskhive Team, project planning for your team. €49.00 for December 2026, charged to your card.')],
      beside=[('notice', 'Receipt from Plannery', [(11, 'them', 'Plannery Pro: plan projects and tasks with your team. €39.00 for December 2026 was charged to your card.')], 'Plannery <receipts@plannery.example>')], both=True),
    R('r3-sub-left', 'work', 'notice', 'de', 'Cutroom <billing@cutroom.example>', 'Ihre Cutroom-Rechnung',
      [(12, 'them', 'Rechnung für Cutroom, 3 Plätze: Mara Lindqvist, Yusuf Demir, Elsa Norr. 87,00 € für Dezember 2026, abgebucht von Ihrer Karte.')],
      beside=[('slack', '', [(50, 'them', 'Today is my last day, thank you for everything!'), (50, 'me', 'We will miss you, all the best!')], 'Elsa Norr')], both=True),
    R('r3-sub-trial', 'personal', 'mail', 'nl', 'Joris Vandam <joris.vandam@post.example>', 'Die app voor talen',
      [(48, 'me', 'Dag Joris, ik probeer Lingvo nu gratis, maar ik stop ermee voor het geld gaat kosten. Mara'), (48, 'them', 'Haha, slim. Joris')],
      beside=[('notice', 'Je proefperiode is omgezet', [(17, 'them', 'Je gratis proefperiode van Lingvo is voorbij. We hebben € 95,88 afgeschreven voor een jaar. Je kan binnen 30 dagen je geld terugvragen.')], 'Lingvo <billing@lingvo.example>')], both=True),
    W('w3-sub-apart', 'work', 'notice', 'en', 'Framekeep <billing@framekeep.example>', 'Your Framekeep receipt',
      [(12, 'them', 'Framekeep: storage for your film files. €20.00 for December 2026 was charged to your card.')],
      beside=[('notice', 'Receipt from Callsheet', [(10, 'them', 'Callsheet: send call sheets to your crew. €18.00 for December 2026 was charged to your card.')], 'Callsheet <receipts@callsheet.example>')]),
    W('w3-sub-last', 'personal', 'mail', 'en', 'Gymbox <hello@gymbox.example>', 'Your membership ends',
      [(60, 'me', 'Hi, I want to stop my membership. Mara'), (59, 'them', 'Hi Mara, done. It ends on November 30, so you pay once more, for November. Gymbox')],
      beside=[('notice', 'Gymbox receipt', [(40, 'them', 'We charged €32.00 for Gymbox, November 2026. This was your last payment.')], 'Gymbox <billing@gymbox.example>')]),
    W('w3-sub-back', 'personal', 'mail', 'en', 'Readly Box <care@readlybox.example>', 'Stop my box',
      [(90, 'me', 'Hi, please stop my monthly book box. Mara'), (89, 'them', 'Hi Mara, it is stopped. We are sorry to see you go. Readly Box')],
      beside=[('mail', 'Start again', [(35, 'me', 'Hi, I miss the books! Please start my book box again. Mara'), (34, 'them', 'Hi Mara, welcome back! Your box starts again this month, €19.00.')], 'Readly Box <care@readlybox.example>')]),
]
