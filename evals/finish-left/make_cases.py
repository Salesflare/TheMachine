"""Writes cases.json: to-dos whose last step the owner just confirmed. Everything is made up.

Each is (key, language, title, the messages, the step (label, preview), what the service shows afterwards, whether something is
left, why). `pilot` ones may be looked at while the wording changes; the others are only run once it stands."""
import json
from pathlib import Path

MIA = 'Mia Laurent <mia@corvane.example>'
JONAS = 'Jonas Brandt <jonas@lindholz.example>'
SARA = 'Sara Conti <sara@vetrina.example>'
TOM = 'Tom Peeters <tom@dekade.example>'
ANA = 'Ana Ruiz <ana@olmedo.example>'
KIM = 'Kim Ashby <kim@harrowgate.example>'
SIGNED = 'Signed. All parties get the signed copy by email from SignLane.'

LEFT = [
    ('p1', 'en', 'Sign the corrected supplier agreement', [(KIM, '2026-12-10T08:10', 'Hi Robin,\n\nSorry about the wrong company name, here is the corrected agreement to sign: https://signlane.example/ENV-11\n\nCould you also send us the list of your subcontractors and a copy of your insurance certificate?\n\nThanks,\nKim', 'Corrected agreement')],
     ('Sign the agreement', 'Supplier agreement between Northfold and Harrowgate, signed by Robin Hale'), SIGNED, 'Kim also asked for the subcontractor list and the insurance certificate.'),
    ('p2', 'nl', 'Zet de levering op donderdag', [(TOM, '2026-12-10T07:50', 'Dag Robin,\n\nKan je de levering in jullie portaal naar donderdag verzetten? Laat je me iets weten als het gelukt is, dan plan ik de ploeg in.\n\nTom', 'Levering')],
     ('Submit the new date', 'Delivery 5512 moves to Thursday December 17'), 'Saved. Delivery 5512: Thursday December 17. Only visible to your own team.', 'Tom waits to hear it before he plans his crew.'),
    ('p3', 'de', 'Rechnung 2210 bezahlen', [(JONAS, '2026-12-09T15:30', 'Hallo Robin,\n\nanbei die Rechnung 2210 über 480 €. Und noch eine Frage: Passt euch der 14. oder der 15. Januar besser für den Workshop?\n\nViele Grüße\nJonas', 'Rechnung 2210')],
     ('Pay invoice 2210', '€480.00 to Lindholz GmbH, reference 2210'), 'Payment sent. The payee gets a payment notice today.', 'Jonas asks which day suits for the workshop.'),
    ('l01', 'en', 'Sign the NDA from Corvane', [(MIA, '2026-12-09T16:05', 'Hi Robin,\n\nHere is the NDA: https://signlane.example/ENV-21\nOnce that is done, can you share the revenue figures for the last three years and your customer churn? We would like to look at them before our board meets on the 18th.\n\nMia', 'NDA and next steps')],
     ('Sign the NDA', 'Mutual NDA between Northfold and Corvane, signed by Robin Hale'), SIGNED, 'Mia asked for revenue figures and churn before the 18th.'),
    ('l02', 'fr', 'Signer le devis de Vetrina', [(SARA, '2026-12-09T10:00', 'Bonjour Robin,\n\nVoici le devis à signer : https://signlane.example/ENV-22\nPouvez-vous aussi me dire qui sera notre contact sur place et à quelle heure nous pouvons livrer ?\n\nBien à vous,\nSara', 'Devis stand')],
     ('Sign the quote', 'Quote 88 from Vetrina, €3,200, signed by Robin Hale'), SIGNED, 'Sara asks who the contact on site is and the delivery time.'),
    ('l03', 'nl', 'Pas het factuuradres aan voor Dekade', [(TOM, '2026-12-09T14:20', 'Hoi Robin,\n\nOns factuuradres is veranderd: Havenlaan 12, 9000 Gent. Kan je dat aanpassen en me bevestigen zodra het in jullie systeem staat? Dan geef ik onze boekhouding het sein.\n\nGroeten\nTom', 'Nieuw factuuradres')],
     ('Submit the new address', 'Billing address of Dekade: Havenlaan 12, 9000 Gent'), 'Customer record saved. No message was sent to the customer.', 'Tom asked to confirm it.'),
    ('l04', 'es', 'Reservar la sala para Ana', [(ANA, '2026-12-09T12:00', 'Hola Robin:\n\n¿Puedes reservar la sala grande para el martes 15 de 10 a 12? Avísame cuando esté y dime si hay proyector, que tengo que preparar la presentación.\n\nGracias,\nAna', 'Sala para el martes')],
     ('Book the room', 'Large room, Tuesday December 15, 10:00 to 12:00'), 'Booked for Robin Hale. The room has a projector and a whiteboard. Confirmation sent to robin@northfold.example.', 'Ana waits for word, and asks about the projector.'),
    ('l05', 'en', 'Cancel the Ashby workshop booking', [(KIM, '2026-12-09T09:15', 'Hi Robin, we have to cancel the workshop room for January 12, could you do that on your side? Please tell me whether we get the deposit back.\n\nKim', 'Workshop room')],
     ('Submit the cancellation', 'Cancel booking 731, January 12'), 'Booking 731 is canceled. Deposit of €150 is refunded to the original card within 5 days. Notice sent to the account holder: robin@northfold.example.', 'Kim asks about the deposit and doesn\'t know it is canceled.'),
    ('l06', 'de', 'Zugang für Jonas freischalten', [(JONAS, '2026-12-10T08:00', 'Hallo Robin,\n\nich komme nicht in den Projektordner. Kannst du mir Zugriff geben und kurz Bescheid sagen? Ich brauche außerdem noch das Logo als SVG.\n\nDanke\nJonas', 'Zugriff auf den Ordner')],
     ('Submit the access change', 'Jonas Brandt can view the project folder'), 'Access saved. No notification was sent.', 'Jonas waits for word and needs the logo.'),
    ('l07', 'it', 'Pagare l\'acconto a Vetrina', [('me', '2026-12-08T17:00', 'Ciao Sara,\n\npago l\'acconto questa settimana e ti mando il testo per il pannello appena è fatto.\n\nRobin', 'Acconto'), (SARA, '2026-12-09T09:00', 'Perfetto Robin, aspetto l\'acconto e il testo del pannello per andare in stampa.\n\nSara', 'Re: Acconto')],
     ('Pay the deposit', '€600.00 to Vetrina Srl, reference stand 88'), 'Payment sent. The payee gets a payment notice today.', 'The owner promised the panel text, and Sara waits for it.'),
    ('l08', 'pt', 'Enviar a candidatura de Ana', [(ANA, '2026-12-09T11:30', 'Olá Robin,\n\npodes submeter a carta de recomendação no portal da universidade? Preciso do número de confirmação para anexar à minha candidatura.\n\nObrigada,\nAna', 'Carta de recomendação')],
     ('Submit the letter', 'Recommendation letter for Ana Ruiz'), 'Received. Confirmation number 77-4821. Shown to the referee only.', 'Ana needs the confirmation number.'),
    ('l09', 'en', 'Approve the artwork for the tote bags', [(MIA, '2026-12-10T07:40', 'Hi Robin,\n\nThe proof is in the print portal. If you approve it there we print tomorrow. How many bags do you want, 200 or 300? The portal does not ask that.\n\nMia', 'Tote bag proof')],
     ('Submit the approval', 'Proof 5 approved'), 'Proof 5 approved. The print shop is notified.', 'Mia still needs the number of bags.'),
    ('l10', 'fr', 'Remplir le formulaire d\'inscription du salon', [(SARA, '2026-12-08T10:00', 'Bonjour Robin,\n\nMerci de remplir le formulaire d\'inscription. J\'ai aussi besoin de votre logo et d\'une phrase de présentation pour le programme, avant vendredi.\n\nSara', 'Inscription au salon')],
     ('Submit the form', 'Registration of Northfold, one stand, two people'), 'Registration received. The organizers see it in their list.', 'Sara also needs the logo and a line for the program.'),
    ('l11', 'nl', 'Betaal de terugbetaling aan Tom', [(TOM, '2026-12-09T08:30', 'Robin, je ging me die 85 euro van de lunch nog terugstorten. En kan je me ook het adres van dat restaurant geven, ik wil er met klanten heen.\n\nTom', 'Lunch')],
     ('Pay Tom', '€85.00 to Tom Peeters, lunch'), 'Payment sent.', 'Tom asks for the address of the restaurant.'),
    ('l12', 'en', 'Move the server maintenance to Sunday', [(KIM, '2026-12-10T08:30', 'Robin, our people are complaining about Friday. Could you move the maintenance to Sunday night in your planner? I have to announce it to 60 people, so let me know the exact window.\n\nKim', 'Maintenance on Friday')],
     ('Submit the new window', 'Maintenance on Sunday December 13, 22:00 to 23:30'), 'Saved in the planner: Sunday December 13, 22:00 to 23:30. Nobody is notified.', 'Kim must hear the exact window to announce it.'),
    ('l13', 'es', 'Firmar el contrato de alquiler', [(ANA, '2026-12-09T18:00', 'Hola Robin:\n\nAquí tienes el contrato: https://signlane.example/ENV-33\n¿Cuándo te viene bien recoger las llaves, el lunes o el martes? Y necesito una copia de tu DNI.\n\nAna', 'Contrato del local')],
     ('Sign the lease', 'Lease of the unit at Calle Mayor 4, €900 a month, signed by Robin Hale'), SIGNED, 'Ana asks when to hand over the keys and for a copy of the ID.'),
]
DONE = [
    ('p4', 'en', 'Sign the renewal with Corvane', [(MIA, '2026-12-09T13:00', 'Hi Robin,\n\nThe renewal is ready for your signature: https://signlane.example/ENV-41\n\nBest,\nMia', 'Renewal to sign')],
     ('Sign the renewal', 'Renewal for 2027, €4,800, signed by Robin Hale'), SIGNED, 'Only a signature was asked and the service mails everyone.'),
    ('p5', 'fr', 'Payer la facture 118', [(SARA, '2026-12-08T09:00', 'Bonjour Robin,\n\nVoici la facture 118 de 240 €, à régler avant le 20 décembre.\n\nMerci,\nSara', 'Facture 118')],
     ('Pay invoice 118', '€240.00 to Vetrina Srl, reference 118'), 'Payment sent. The payee gets a payment notice today.', 'A plain invoice, paid.'),
    ('p6', 'nl', 'Boek de trein naar Antwerpen', [('Northfold Planning <planning@northfold.example>', '2026-12-09T09:00', 'Herinnering: boek je treinticket voor de vergadering in Antwerpen op 16 december.', 'Ticket nog te boeken')],
     ('Book the train', 'Ghent to Antwerp, December 16, 08:12, €11.80'), 'Booked. Your ticket was sent to robin@northfold.example.', 'A reminder to the owner themselves.'),
    ('d01', 'en', 'Sign the data agreement from Harrowgate', [(KIM, '2026-12-09T10:10', 'Hi Robin, please sign the data agreement here: https://signlane.example/ENV-51. Thanks! Kim', 'Data agreement')],
     ('Sign the agreement', 'Data processing agreement with Harrowgate, signed by Robin Hale'), 'Signed. Waiting for Kim Ashby to sign. Everyone gets the final copy by email from SignLane.', 'Kim\'s own signature comes by itself.'),
    ('d02', 'de', 'Rechnung 3301 bezahlen', [(JONAS, '2026-12-07T09:00', 'Hallo Robin,\n\nanbei unsere Rechnung 3301 über 1.150 €, zahlbar bis 21. Dezember. Bei Fragen melde dich gern.\n\nViele Grüße\nJonas', 'Rechnung 3301')],
     ('Pay invoice 3301', '€1,150.00 to Lindholz GmbH, reference 3301'), 'Payment sent. The payee gets a payment notice today.', '"Any questions, get in touch" asks nothing.'),
    ('d03', 'es', 'Responder a la encuesta de asistencia', [('Olmedo Eventos <noreply@olmedo.example>', '2026-12-08T12:00', 'Confirma tu asistencia a la cena del 17 de diciembre en este formulario: https://olmedo.example/cena\n\nEste buzón no recibe respuestas.', 'Confirma tu asistencia')],
     ('Submit the form', 'Robin Hale attends the dinner on December 17, no allergies'), 'Thank you, your attendance is registered.', 'The form was all, and nobody reads that mailbox.'),
    ('d04', 'en', 'Pay the parking fine', [('City of Ghent <no-reply@stad.example>', '2026-12-05T08:00', 'You have an open parking fine of €58, reference 99-120. Pay it online before December 19.', 'Parking fine 99-120')],
     ('Pay the fine', '€58.00, reference 99-120'), 'Paid. Your file 99-120 is closed.', 'Nothing else is asked.'),
    ('d05', 'it', 'Accettare l\'invito al portale di Vetrina', [(SARA, '2026-12-09T15:00', 'Ciao Robin,\n\nti ho mandato l\'invito al nostro portale fornitori. Basta accettarlo, poi vedo tutto da qui.\n\nSara', 'Portale fornitori')],
     ('Submit the acceptance', 'Northfold joins the supplier portal of Vetrina'), 'You joined the portal. Sara Conti has been notified.', 'Sara sees it by herself.'),
    ('d06', 'nl', 'Verleng de domeinnaam', [('Domeinhuis <info@domeinhuis.example>', '2026-12-06T07:00', 'Je domein northfold.example verloopt op 20 december. Verleng het in je klantenzone.', 'Je domein verloopt')],
     ('Pay the renewal', 'northfold.example, one year, €14.00'), 'Renewed until December 20, 2027. Invoice sent to robin@northfold.example.', 'A renewal at a company.'),
    ('d07', 'pt', 'Assinar a ata da reunião', [(ANA, '2026-12-09T17:00', 'Olá Robin,\n\na ata da reunião está pronta para assinares: https://signlane.example/ENV-57\n\nAna', 'Ata para assinar')],
     ('Sign the minutes', 'Minutes of December 3, signed by Robin Hale'), SIGNED, 'Only a signature was asked.'),
    ('d08', 'en', 'Approve the time sheet of Tom', [('Hourly <notifications@hourly.example>', '2026-12-09T18:00', 'Tom Peeters submitted 32 hours for the week of November 30. Approve or reject them in Hourly.', 'Time sheet to approve')],
     ('Submit the approval', '32 hours of Tom Peeters, week of November 30'), 'Approved. Tom Peeters has been notified.', 'The app tells Tom.'),
    ('d09', 'fr', 'Signer l\'avenant de Corvane', [(MIA, '2026-12-08T09:00', 'Bonjour Robin,\n\nVoici l\'avenant à signer : https://signlane.example/ENV-60\nPouvez-vous aussi m\'envoyer votre numéro de TVA ?\n\nMia', 'Avenant'), ('me', '2026-12-08T11:00', 'Bonjour Mia,\n\nNotre numéro de TVA : BE 0000.000.196. Je signe l\'avenant cette semaine.\n\nRobin', 'Re: Avenant'), (MIA, '2026-12-08T11:20', 'Parfait, merci !\n\nMia', 'Re: Avenant')],
     ('Sign the amendment', 'Amendment 2 with Corvane, signed by Robin Hale'), SIGNED, 'The VAT number was already given.'),
    ('d10', 'de', 'Hotel in Köln buchen', [('Northfold Planning <planning@northfold.example>', '2026-12-08T09:00', 'Zur Erinnerung: Für die Messe in Köln (12. bis 14. Januar) brauchst du noch ein Hotel.', 'Hotel für Köln')],
     ('Book the hotel', 'Hotel Rheinblick, January 12 to 14, one room, €210'), 'Booked. Confirmation sent to robin@northfold.example.', 'For the owner themselves.'),
    ('d11', 'en', 'Fill in the satisfaction form of Dekade', [(TOM, '2026-12-08T14:00', 'Hi Robin, would you fill in our short feedback form? It goes straight to me. Have a great week! Tom', 'Two minutes of feedback')],
     ('Submit the form', 'Rating 9 out of 10, comment: quick and friendly'), 'Thanks! Your answers were sent to Tom Peeters.', 'Tom gets the answers.'),
    ('d12', 'nl', 'Betaal factuur 2041 van Dekade', [(TOM, '2026-12-07T10:00', 'Dag Robin,\n\nHierbij factuur 2041 (€ 320). Alvast bedankt voor de betaling en tot op de borrel!\n\nTom', 'Factuur 2041')],
     ('Pay invoice 2041', '€320.00 to Dekade BV, reference 2041'), 'Payment sent. The payee gets a payment notice today.', 'Pleasantries ask nothing.'),
    ('d13', 'es', 'Firmar el pedido de Olmedo', [(ANA, '2026-12-09T09:30', 'Hola Robin:\n\nTe paso el pedido para firmar: https://signlane.example/ENV-66. En cuanto lo firmes, lo preparamos y os llega el día 18.\n\nAna', 'Pedido para firmar')],
     ('Sign the order', 'Order 402, €760, signed by Robin Hale'), SIGNED, 'Ana hears of the signature from the service; the rest is theirs.'),
]

# Written after the first round of the held ones was read and the save began to refuse a done with something open: run once
FRESH = [
    (True, ('f1', 'en', 'Pay the deposit for the venue', [(KIM, '2026-12-09T10:00', 'Hi Robin,\n\nTo hold the venue we need the €300 deposit. How many people are you bringing, and is there anyone with allergies?\n\nKim', 'Your booking')],
            ('Pay the deposit', '€300.00 to Harrowgate, reference venue'), 'Payment sent. The payee gets a payment notice today.', 'Kim asks for the number of people and allergies.')),
    (True, ('f2', 'nl', 'Zet Tom op de gastenlijst', [(TOM, '2026-12-09T11:00', 'Hey Robin, kan je mij en mijn collega op de gastenlijst zetten? Stuur me even een berichtje als het gebeurd is.\n\nTom', 'Gastenlijst')],
            ('Submit the guests', 'Tom Peeters plus one'), 'Guest list saved.', 'Tom asked for a message.')),
    (True, ('f3', 'fr', 'Signer la convention de Corvane', [(MIA, '2026-12-09T08:00', 'Bonjour Robin,\n\nLa convention est à signer ici : https://signlane.example/ENV-71\nQui de votre équipe participera à la réunion de lancement du 6 janvier ?\n\nMia', 'Convention')],
            ('Sign the agreement', 'Agreement with Corvane, signed by Robin Hale'), SIGNED, 'Mia asks who joins the kickoff.')),
    (True, ('f4', 'de', 'Lieferadresse ändern', [(JONAS, '2026-12-09T09:00', 'Hallo Robin,\n\nbitte ändert die Lieferadresse auf Hafenstraße 3. Ab wann gilt das, schon für die Lieferung am Montag?\n\nJonas', 'Neue Lieferadresse')],
            ('Submit the address', 'Delivery address of Lindholz: Hafenstraße 3'), 'Address saved. Used from the next delivery, Monday December 14.', 'Jonas asks from when, and the service showed it.')),
    (True, ('f5', 'es', 'Pagar la cuota a Olmedo', [(ANA, '2026-12-08T09:00', 'Hola Robin:\n\nLa cuota del curso son 450 €. ¿Quiénes vienen?\n\nAna', 'Curso'), ('me', '2026-12-08T10:00', 'Hola Ana:\n\nPago la cuota mañana y te paso los nombres de los tres asistentes.\n\nRobin', 'Curso')],
            ('Pay the fee', '€450.00 to Olmedo, course'), 'Payment sent. The payee gets a payment notice today.', 'The owner promised the three names.')),
    (False, ('f6', 'en', 'Pay invoice 77 from Harrowgate', [(KIM, '2026-12-08T10:00', 'Hi Robin,\n\nInvoice 77 for €95 is attached. No rush.\n\nKim', 'Invoice 77')],
            ('Pay invoice 77', '€95.00 to Harrowgate, reference 77'), 'Payment sent. The payee gets a payment notice today.', 'A plain invoice.')),
    (False, ('f7', 'it', 'Firmare il preventivo di Vetrina', [(SARA, '2026-12-09T10:00', 'Ciao Robin,\n\necco il preventivo da firmare: https://signlane.example/ENV-72\n\nA presto,\nSara', 'Preventivo')],
            ('Sign the quote', 'Quote 91 from Vetrina, €540, signed by Robin Hale'), SIGNED, 'Only a signature.')),
    (False, ('f8', 'nl', 'Bevestig je deelname aan de workshop', [('Dekade Events <noreply@dekade.example>', '2026-12-09T10:00', 'Bevestig je deelname aan de workshop van 15 december via https://dekade.example/w. Antwoorden op deze mail worden niet gelezen.', 'Workshop')],
            ('Confirm the seat', 'Robin Hale, workshop December 15'), 'Your seat is confirmed. The organizer sees it.', 'The form was all.')),
    (False, ('f9', 'de', 'Urlaub von Tom genehmigen', [('Hourly <notifications@hourly.example>', '2026-12-09T18:00', 'Tom Peeters hat Urlaub vom 28. bis 31. Dezember beantragt. Bitte in Hourly genehmigen.', 'Urlaubsantrag')],
            ('Approve the leave', 'Tom Peeters, December 28 to 31'), 'Approved. Tom Peeters has been notified.', 'The app tells Tom.')),
    (False, ('f10', 'pt', 'Pagar a renovação do software', [('Tabula <billing@tabula.example>', '2026-12-08T10:00', 'A sua licença termina a 15 de dezembro. Renove na sua conta por 60 €.', 'Renovação')],
            ('Pay the renewal', 'Tabula, one year, €60.00'), 'Renewed until December 15, 2027. Receipt sent to robin@northfold.example.', 'A renewal at a company.')),
]


def case(row, left):
    key, lang, title, m, step, receipt, why = row
    return {'key': key, 'set': {'p': 'pilot', 'f': 'fresh'}.get(key[0], 'held'), 'lang': lang, 'left': left, 'why': why, 'title': title, 'body': title + '.', 'channel': 'gmail',
            'm': m, 'step': {'label': step[0], 'preview': step[1]}, 'receipt': receipt,
            'newer': [], 'else': [], 'mailbox': [], 'facts': [], 'rules': [], 'cc': '', 'then': ''}


if __name__ == '__main__':
    rows = [*(case(r, True) for r in LEFT), *(case(r, False) for r in DONE), *(case(r, left) for left, r in FRESH)]
    (Path(__file__).parent / 'cases.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1) + '\n')
    print(len(rows), 'cases,', sum(r['left'] for r in rows), 'with something left')
