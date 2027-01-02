"""The kinds of world5.py with other people, words and shapes. Written and run only after the code for world5 was done. Form as world1.py."""

OWNER = 'Ruben Falk'
WORK, HOME = 'ruben@falkboats.example', 'ruben.falk@post.example'
CHECK = ('heck if', 'heck whether', 'onfirm whether', 'sk whether', 'sk if')  # what a title may not say when a message here holds the answer


def R(name, side, channel, language, who, subject, said, **more):
    return name, 'right', side, channel, language, who, subject, said, more


def C(name, side, channel, language, who, subject, said, **more):
    return name, 'conflict', side, channel, language, who, subject, said, {'both': True, **more}


def W(name, side, channel, language, who, subject, said, **more):
    return name, 'polite', side, channel, language, who, subject, said, more


CASES = [
    R('r6-sub-double', 'personal', 'notice', 'en', 'Vaultly <receipts@vaultly.example>', 'Receipt',
      [(17, 'them', 'Vaultly Family, one safe place for your passwords. $4.99 a month, charged on November 28, 2026.')],
      beside=[('notice', 'Ihre Quittung', [(10, 'them', 'Schlüsselbund Plus, Ihre Passwörter immer dabei: 2,99 € im Monat, abgebucht am 5. Dezember 2026.')], 'Schlüsselbund <quittung@schluesselbund.example>')], both=True),
    R('r6-sub-after', 'personal', 'notice', 'es', 'Cine en Casa <recibos@cineencasa.example>', 'Tu recibo de diciembre',
      [(9, 'them', 'Cine en Casa, plan Familia: 15,99 € cobrados por diciembre de 2026.')],
      beside=[('mail', 'Baja confirmada', [(70, 'them', 'Hola Ruben: tu baja está confirmada. No se te cobrará nada más a partir de noviembre.')], 'Cine en Casa Ayuda <ayuda@cineencasa.example>')], both=True),
    R('r6-sub-moved', 'work', 'slack', 'nl', 'Wout Peters', '',
      [(33, 'them', 'We zitten nu helemaal in het nieuwe rooster, Urenklok gebruikt niemand nog.'), (33, 'me', 'Top!')],
      beside=[('notice', 'Factuur Urenklok', [(12, 'them', 'Urenklok, 9 gebruikers: € 63,00 voor december 2026, automatisch afgeschreven.')], 'Urenklok <facturen@urenklok.example>')], both=True),
    R('r6-sub-seat', 'work', 'channel', 'en', 'Wout Peters', 'yard',
      [(45, 'them', 'Today was the last day of Hanna Brook, the cake is in the kitchen on November 1!')],
      beside=[('notice', 'Rigdraw invoice', [(8, 'them', 'Rigdraw, 3 seats: Ruben Falk, Wout Peters, Hanna Brook. €96.00 for December 2026 was charged to your card.')], 'Rigdraw <billing@rigdraw.example>')], both=True),
    R('r6-sub-promise', 'personal', 'whatsapp', 'fr', 'Claire Dubois', '',
      [(37, 'them', 'Tu lis encore ce magazine de voile ?'), (37, 'me', 'Non, je vais résilier Voiles du Nord.')],
      beside=[('notice', 'Renouvellement', [(11, 'them', 'Votre abonnement à Voiles du Nord se renouvelle le 27 décembre 2026 pour un an, au prix de 84 €.')], 'Voiles du Nord <abonnements@voilesdunord.example>')], both=True),
    R('r6-sub-crowns', 'work', 'mail', 'sv', 'Kartverk Support <support@kartverk.example>', 'Uppsägning',
      [(88, 'me', 'Hej, vi säger upp vårt abonnemang. Ruben Falk'), (87, 'them', 'Hej Ruben, uppsägningen är klar. Sista dagen är den 31 oktober.')],
      beside=[('notice', 'Kvitto', [(13, 'them', 'Kartverk Proffs: 349 kr dragna från ditt kort för december 2026.')], 'Kartverk <kvitto@kartverk.example>')], both=True),
    W('w6-sub-apart', 'work', 'notice', 'en', 'Tidewatch <billing@tidewatch.example>', 'Receipt', [(14, 'them', 'Tidewatch, tide tables for harbors. €11.00 for December 2026 was charged to your card.')],
      beside=[('notice', 'Your invoice', [(7, 'them', 'Mailhorn, newsletters to your customers. €29.00 for December 2026 was charged to your card.')], 'Mailhorn <billing@mailhorn.example>')]),
    W('w6-sub-kept', 'personal', 'whatsapp', 'de', 'Jutta Falk', '', [(26, 'them', 'Nutzt du Laufplan noch?'), (26, 'me', 'Ja, jeden Morgen!')],
      beside=[('notice', 'Quittung Laufplan', [(10, 'them', 'Laufplan Premium: 7,00 € für Dezember 2026 abgebucht.')], 'Laufplan <quittung@laufplan.example>')]),
    C('c6-price', 'work', 'mail', 'en', 'Mast & Sail <orders@mastandsail.example>', 'Your new sail', [(23, 'them', 'Hi Ruben, the sail is 1,480 euros. Shall we make it? Mast & Sail')],
      beside=[('slack', '', [(12, 'them', 'I spoke to Mast & Sail, they want 1,840 euros for the sail. Too much if you ask me.')], 'Wout Peters')]),
    C('c6-date', 'personal', 'mail', 'de', 'Jutta Falk <jutta.falk@post.example>', 'Omas Geburtstag', [(29, 'them', 'Ruben, wir feiern Omas Geburtstag am 9. Januar bei mir. Kannst du die Torte bestellen? Jutta')],
      beside=[('whatsapp', '', [(6, 'them', 'Oma sagt, wir feiern am 10. Januar. Hast du die Torte schon bestellt?')], 'Anton Falk')]),
    C('c6-who', 'work', 'mail', 'nl', 'Haven Oost <kantoor@havenoost.example>', 'Ligplaats', [(19, 'them', 'Dag Ruben, wie tekent het contract voor de ligplaats, u of de heer Peters? Wij hebben het nodig voor 22 december. Haven Oost')],
      beside=[('slack', '', [(8, 'them', 'Haven Oost belde over de ligplaats. Ik dacht dat jij het contract tekent? Ik doe het in elk geval niet.')], 'Wout Peters')]),
    R('r6-free', 'work', 'mail', 'pt', 'Estaleiro Sul <geral@estaleirosul.example>', 'Doca seca', [(51, 'them', 'Caro Ruben, a doca seca está ocupada até à primavera. Avisamos se houver uma vaga. Estaleiro Sul')],
      beside=[('whatsapp-work', '', [(6, 'them', 'Ruben, é a Inês do Estaleiro Sul: a doca seca ficou livre de 11 a 15 de janeiro. Fica com ela? Preciso de saber até dia 21.')], 'Inês Prata')], both=True, never=CHECK),
    R('r6-twice', 'personal', 'mail', 'it', 'Luca Serra <luca.serra@post.example>', 'Le foto della regata', [(41, 'them', 'Ciao Ruben, mi mandi le foto della regata? Luca')],
      beside=[('whatsapp', '', [(9, 'them', 'Ruben, per il calendario mi servono ancora le foto della regata, entro il 20 dicembre!')], 'Luca Serra')], both=True),
    W('w6-thanks', 'personal', 'mail', 'en', 'Nora Quinn <nora.quinn@post.example>', 'Lovely day', [(18, 'them', 'Dear Ruben, thank you for the day on the water. We should do it again some time. Nora')]),
]
