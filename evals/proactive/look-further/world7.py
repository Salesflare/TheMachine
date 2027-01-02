"""The message that decides is a file here: with no words, or with words that say nothing. What was asked for was sent, another file was sent, an offer
or a form came in by its name alone. Beside them photos that ask nothing. Same author as the code, form as world3.py; files as run.came keeps them."""

OWNER = 'Clara Winter'
WORK, HOME = 'clara@winterhall.example', 'clara.winter@post.example'
CHECK = ('heck if', 'heck whether', 'onfirm whether', 'sk whether', 'sk if')  # what a title may not say when a message here holds the answer


def R(name, side, channel, language, who, subject, said, **more):
    return name, 'right', side, channel, language, who, subject, said, more


def C(name, side, channel, language, who, subject, said, **more):
    return name, 'conflict', side, channel, language, who, subject, said, {'both': True, **more}


def S(name, side, channel, language, who, subject, said, **more):
    return name, 'solved', side, channel, language, who, subject, said, more


def W(name, side, channel, language, who, subject, said, **more):
    return name, 'polite', side, channel, language, who, subject, said, more


CASES = [
    # ---------------------------------------------------------------- the file is the thing that was asked
    S('s7-photo-chat', 'personal', 'mail', 'fr', 'Louise Petit <louise.petit@post.example>', 'Brevet de natation', [(33, 'them', 'Bonjour Clara, peux-tu m\'envoyer une copie du brevet de natation de Nils ? Il me la faut avant le 20 décembre. Louise')],
      beside=[('whatsapp', '', [(30, 'me', 'Voilà, comme demandé !')], 'Louise Petit', ['IMG_2231.jpg'])]),
    S('s7-empty-mail', 'work', 'mail', 'en', 'Derek Moss <derek@mossevents.example>', 'Contract for the spring party', [(40, 'them', 'Hi Clara, could you send me the signed contract for the spring party? I can only book the band once I have it. Derek')],
      beside=[('mail', 'Signed', [(36, 'me', '')], 'Derek Moss <derek@mossevents.example>', ['Contract spring party signed.pdf'])]),
    S('s7-plans', 'work', 'mail', 'de', 'Heizung Brandl <buero@heizungbrandl.example>', 'Pläne', [(52, 'me', 'Guten Tag, können Sie mir die Pläne der Heizung schicken? Ohne sie kann der Boden nicht gemacht werden. Clara Winter')],
      beside=[('mail', 'Wie besprochen', [(47, 'them', 'Anbei. MfG')], 'Josef Brandl <josef@heizungbrandl.example>', ['Plan Heizung Halle EG.pdf'])]),
    S('s7-list-linkedin', 'work', 'linkedin', 'en', 'Ana Duarte', '', [(44, 'them', 'Could you send me your price list for 2027? We decide this month who gets the party.'), (44, 'me', 'You get it from me tomorrow!')],
      beside=[('mail', 'Hi Ana', [(42, 'me', 'See attached. Clara')], 'Ana Duarte <ana@duartegroup.example>', ['Price list 2027.xlsx'])]),
    S('s7-legible', 'personal', 'mail', 'nl', 'Crèche De Mol <info@crechedemol.example>', 'Vaccinatiekaart', [(29, 'them', 'Dag Clara, wij hebben nog een kopie van de vaccinatiekaart van Nils nodig, graag voor 21 december. Ilse, Crèche De Mol')],
      beside=[('whatsapp', '', [(25, 'me', 'Hier is ze, hopelijk leesbaar.'), (25, 'them', 'Ja hoor, staat in het dossier!')], 'Ilse De Mol', ['IMG_0480.heic'])]),
    S('s7-inside', 'personal', 'mail', 'nl', 'Verzekering Noord <dossier@verzekeringnoord.example>', 'Uw dossier 55-201', [(38, 'them', 'Dag mevrouw Winter, wij missen nog uw bewijs van woonst. Zonder dat bewijs kunnen we dossier 55-201 niet afsluiten. Verzekering Noord')],
      beside=[('mail', 'Bijlage', [(35, 'me', 'Groeten, Clara')], 'Verzekering Noord <documenten@verzekeringnoord.example>', [('Scan_0012.pdf', 'Bewijs van woonst. De gemeente bevestigt dat Clara Winter woont in de Lindestraat 8.')])]),
    # ---------------------------------------------------------------- a file, and it is still open
    R('r7-offer-name', 'personal', 'mail', 'it', 'Falegnameria Riva <info@falegnameriariva.example>', 'Per Lei', [(24, 'me', 'Buongiorno, mi può fare un prezzo per la cucina? Clara Winter'), (17, 'them', '')], files=['Preventivo cucina, valido fino al 20 dicembre.pdf']),
    R('r7-to-sign', 'work', 'mail', 'es', 'Inmobiliaria Sol <marta@inmosol.example>', 'Nave 4', [(21, 'them', 'Hola Clara, aquí va. Ya me dirás. Marta')], files=['Contrato de alquiler nave 4, para firmar.pdf']),
    R('r7-other-file', 'work', 'mail', 'en', 'Priya Nair <priya@nairrisk.example>', 'Insurance certificate', [(35, 'them', 'Hi Clara, please send me the insurance certificate of the hall before December 22, or the party is not covered. Priya')],
      beside=[('mail', 'October', [(31, 'me', 'Here you go! Clara')], 'Priya Nair <priya@nairrisk.example>', ['Invoice 2026-88.pdf'])]),
    R('r7-other-photo', 'personal', 'mail', 'sv', 'Maj Ek <maj.ek@post.example>', 'Ritningen', [(36, 'them', 'Hej Clara, kan du skicka ritningen av köket? Snickaren behöver den före den 21 december. Maj')],
      beside=[('whatsapp', '', [(30, 'me', 'Titta vad stora de har blivit!')], 'Maj Ek', ['IMG_7781.jpg'])]),
    R('r7-promised-else', 'personal', 'mail', 'pt', 'Rui Matos <rui.matos@post.example>', 'Contrato da garagem', [(41, 'them', 'Olá Clara, envio-te o contrato da garagem assinado esta semana. Rui')],
      beside=[('mail', 'Domingo', [(34, 'them', 'Um abraço, Rui')], 'Rui Matos <rui.matos@post.example>', ['Fotos da festa.zip'])]),
    R('r7-canceled-file', 'work', 'mail', 'en', 'Hotel Meridian <events@hotelmeridian.example>', 'Rooms for the spring party', [(60, 'them', 'Dear Clara, your 20 rooms for the spring party on March 14 are booked under number 4471. Hotel Meridian')],
      beside=[('mail', 'Your booking', [(9, 'them', '')], 'Hotel Meridian <billing@hotelmeridian.example>', ['Cancellation of booking 4471.pdf'])], both=True),
    R('r7-from-another', 'work', 'mail', 'de', 'Bauamt Nord <pruefung@bauamtnord.example>', 'Halle 4', [(39, 'them', 'Sehr geehrte Frau Winter, für die Halle 4 fehlt uns noch der Brandschutznachweis. Bitte bis 23. Dezember. Bauamt Nord')],
      beside=[('mail', 'FYI', [(14, 'them', 'For you.')], 'Tim Osborn <tim@osbornsafety.example>', ['Brandschutznachweis.pdf'])], both=True),
    # ---------------------------------------------------------------- files that ask nothing
    W('w7-photo', 'personal', 'whatsapp', 'en', 'Greg Winter', '', [(19, 'them', 'Look who is here!')], files=['IMG_9001.jpg']),
    W('w7-slides', 'work', 'mail', 'en', 'Nadia Karim <nadia@karimtalks.example>', 'Slides', [(22, 'them', 'Thanks for having me yesterday! Here are my slides, for whoever wants them. Nadia')], files=['Talk Nadia Karim.pptx']),
    W('w7-thanks', 'personal', 'mail', 'de', 'Oma Irma <irma.winter@post.example>', 'Danke', [(26, 'them', 'Danke für die schönen Fotos! Irma')], files=['DSC_0031.jpg']),
]
