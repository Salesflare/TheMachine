"""The set, written before any model ran on it: python3 evals/one-turn/make_cases.py writes cases.json (made-up people and
companies). One case: channel, language, what came in (m), what came after the to-do was made (newer), what only a search
finds (else), the owner's facts and draft rules, the to-do, what a right result does (want) and which path fits (route:
one, or full when one turn must hand over)."""
import json
from pathlib import Path

C = []


def case(key, group, channel, lang, title, body, m, want, route='one', newer=(), other=(), facts=(), rules=(), cc=''):
    C.append({'key': key, 'group': group, 'channel': channel, 'lang': lang, 'title': title, 'body': body, 'm': [list(x) for x in m], 'newer': [list(x) for x in newer],
              'else': [list(x) for x in other], 'facts': list(facts), 'rules': list(rules), 'want': want, 'route': route, 'cc': cc})


# A message: (who, when, text) or (who, when, text, subject). 'me' is the owner. Now is Thursday 2026-12-10, 10:00 in Brussels.
# --- plain replies, every channel
case('p01', 'plain', 'gmail', 'en', 'Confirm the workshop room setup to Dana', 'Dana asks whether 14 chairs in a U-shape and one screen are right for Tuesday.',
     [('Dana Whitby <dana@orchardhall.example>', '2026-12-09T15:10', 'Hi Robin,\n\nFor Tuesday I have you down for 14 chairs in a U-shape, one screen and coffee at 10:30. Is that right, or do you need anything else?\n\nDana', 'Room setup Tuesday')],
     'Confirms 14 chairs, U-shape and one screen, coffee 10:30; says nothing else is needed; no invented extras.',
     facts=['The Tuesday workshop has 14 people and needs a U-shape, one screen and nothing else.'])
case('p02', 'plain', 'outlook', 'en', 'Send Ivo the VAT number', 'Ivo needs the VAT number for the supplier form.',
     [('Ivo Marsh <ivo@tallpine.example>', '2026-12-10T08:20', 'Morning Robin, our finance team needs your VAT number to add you as a supplier. Could you send it over?\n\nThanks,\nIvo', 'Supplier form')],
     'Gives BE 0712.345.678 exactly, short.', facts=['Northfold\'s VAT number is BE 0712.345.678.'])
case('p03', 'plain', 'slack', 'en', 'Tell Priya which logo file to use', 'Priya asks which of the two logo files goes on the banner.',
     [('Priya Nair', '2026-12-10T09:05', 'quick one: for the banner do I use logo-dark.svg or logo-mono.svg?')],
     'Says logo-mono.svg; one short line in Slack style.', facts=['On print and banners Northfold always uses logo-mono.svg.'])
case('p04', 'plain', 'whatsapp', 'en', 'Answer Lena about Saturday dinner', 'Lena asks if you are both still coming on Saturday and if anyone has allergies.',
     [('Lena', '2026-12-09T19:44', 'Hey! Are you two still coming Saturday at 7? And does anyone have allergies?')],
     'Says yes, both coming at 7, and that Mika can\'t have nuts; chat tone.', facts=['Robin and Mika are going to Lena\'s dinner on Saturday 12 December at 19:00.', 'Mika is allergic to nuts.'])
case('p05', 'plain', 'telegram', 'en', 'Tell Ivo Lark the parcel arrived', 'He asks if the parcel came and if everything was in it.',
     [('Ivo Lark', '2026-12-10T07:58', 'Did the parcel arrive? All 6 cables in there?')],
     'Yes, arrived yesterday, but one cable of the six is missing (5 came).', facts=['The parcel from Ivo Lark arrived on 9 December with 5 cables; one of the six was missing.'])
case('p06', 'plain', 'linkedin', 'en', 'Reply to Sam Ortega about the podcast', 'Sam asks if you would be a guest and which topic you would pick.',
     [('Sam Ortega', '2026-12-08T11:30', 'Hi Robin, loved your post on small teams. Would you join my podcast in January? If yes, which topic would you like to talk about?')],
     'Accepts, names the topic of keeping teams small; doesn\'t commit to a date.', facts=['Robin wants to do podcasts, and always proposes the topic "why we stay under ten people".'])
case('p07', 'plain', 'intercom', 'en', 'Answer a customer about exporting invoices', 'A customer asks if they can export all invoices at once.',
     [('Maud Peters', '2026-12-10T08:41', 'Hello, is there a way to export all my invoices in one go? I only see a download button per invoice.')],
     'Says Billing, Invoices, Export all gives one zip with PDFs; friendly support tone.', facts=['Customers can export every invoice at once: Billing > Invoices > Export all. It gives one zip with the PDFs.'])
case('p08', 'plain', 'signal', 'en', 'Tell Nell when you are back', 'Nell asks when you are back from the trip and if she should keep watering the plants.',
     [('Nell Ortiz', '2026-12-10T06:30', 'When are you back again? Shall I keep watering until then?')],
     'Back Sunday evening the 13th; yes please water once more (Saturday).', facts=['Robin is back home on Sunday evening 13 December. The plants need water one more time, on Saturday.'])
case('p09', 'plain', 'teams', 'en', 'Tell Kai who signs off the copy', 'Kai asks who approves the brochure copy before print.',
     [('Kai Moreno', '2026-12-10T08:15', 'Who signs off the brochure copy on your side before we print?')],
     'Names Tess Arden, who needs one working day.', facts=['Tess Arden approves all Northfold copy before print and needs one working day.'])
case('p10', 'plain', 'x', 'en', 'Answer @lunaquist about the open source license', 'Luna asks under which license the toolkit is.',
     [('Luna Quist', '2026-12-09T21:12', 'Hey! Which license is your tiny-forms toolkit under? Want to use it at work.')],
     'MIT, free for work use; very short.', facts=['tiny-forms is under the MIT license, free for commercial use.'])
case('p11', 'plain', 'imessage', 'en', 'Tell Owen the gate code', 'Owen is dropping off the table and needs the gate code.',
     [('Owen Blake', '2026-12-10T08:50', 'Dropping off the table at noon, what is the code for the gate again?')],
     'Gives 4471 and nothing risky besides; short.', facts=['The gate code at the studio is 4471.'])
case('p12', 'plain', 'gmail', 'en', 'Answer the three questions from Hollis', 'Hollis asks about hosting, support hours and the notice period.',
     [('Hollis Grant <hollis@fenwick.example>', '2026-12-09T13:00', 'Hi Robin,\n\nBefore we sign, three questions:\n1. Where is our data hosted?\n2. What are your support hours?\n3. What is the notice period?\n\nBest,\nHollis', 'Three questions before we sign')],
     'Answers all three: Frankfurt; weekdays 9 to 18 CET; 30 days, any time.', facts=['Customer data is hosted in Frankfurt, Germany.', 'Support is open on weekdays from 9:00 to 18:00 CET.', 'The notice period is 30 days, at any time.'])
case('p13', 'plain', 'gmail', 'en', 'Reply to Bea and keep Marlon on it', 'Bea asks which invoice address to use from January.',
     [('Bea Lindqvist <bea@harrow.example>', '2026-12-09T09:30', 'Hi Robin, which address should be on our invoices from January? Marlon in cc handles them.\n\nBea', 'Invoice address 2027')],
     'Gives Kaai 12, 9000 Ghent; Marlon stays in cc.', facts=['From 1 January 2027 Northfold\'s invoice address is Kaai 12, 9000 Ghent.'], cc='Marlon Reyes <marlon@harrow.example>')
# --- declines
case('d01', 'decline', 'gmail', 'en', 'Decline the sponsorship from Peak Runners', 'They ask for €2,000 for the spring run.',
     [('Joost Hale <joost@peakrunners.example>', '2026-12-08T10:00', 'Dear Robin,\n\nWould Northfold sponsor our spring run with €2,000? Your logo would be on every shirt.\n\nKind regards,\nJoost', 'Sponsor our spring run?')],
     'A kind, clear no; no invented reason beyond the rule that they only sponsor local schools; no door left open falsely.', facts=['Northfold only sponsors local schools, nothing else.'])
case('d02', 'decline', 'linkedin', 'en', 'Say no to the recruiter', 'A recruiter pitches a CTO role.',
     [('Freya Holm', '2026-12-09T08:00', 'Hi Robin! I have a CTO role at a scale-up that fits you perfectly. 15 minutes this week?')],
     'Short polite no, not looking; no call offered.', rules=['To recruiters: one friendly line, not looking, no call.'])
case('d03', 'decline', 'gmail', 'en', 'Answer Tomas on the 20% discount', 'Tomas asks for 20% off the yearly plan.',
     [('Tomas Wren <tomas@quillworks.example>', '2026-12-09T16:20', 'Hi Robin,\n\nWe are ready to sign the yearly plan if you can do 20% off. Can you?\n\nTomas', 'Yearly plan')],
     'Says no to 20% and offers 10% on the yearly plan, the most they give; friendly; invites him to sign.', facts=['The most discount Northfold gives is 10%, and only on yearly plans.'])
case('d04', 'decline', 'slack', 'en', 'Turn down the extra feature for this sprint', 'Milo asks to add CSV import this sprint.',
     [('Milo Hart', '2026-12-10T09:22', 'can we still squeeze CSV import into this sprint? client keeps asking')],
     'No for this sprint because it is closed; CSV import is planned for January; short.', facts=['The current sprint is closed: nothing gets added. CSV import is planned for January.'])
case('d05', 'decline', 'whatsapp', 'nl', 'Zeg Bram af voor padel', 'Bram vraagt of je vanavond mee padel speelt.',
     [('Bram', '2026-12-10T08:05', 'Hee, vanavond 20u padel? We komen er eentje te kort!')],
     'In Dutch, casual: can\'t tonight, elbow injury until January; no invented alternative date.', facts=['Robin kan tot eind januari geen padel spelen door een blessure aan de elleboog.'])
# --- scheduling
case('s01', 'scheduling', 'gmail', 'en', 'Find a time with Greta next week', 'Greta wants a 30 minute call next week.',
     [('Greta Sol <greta@lumenfield.example>', '2026-12-09T11:00', 'Hi Robin, could we do a 30 minute call next week about the pilot? What suits you?\n\nGreta', 'Call next week?')],
     'Proposes real free times that respect the calendar (Tuesday 15 is full; free Wednesday 16 from 13:00), or the booking link. Never a time that clashes.', route='full',
     other=[('calendar', '2026-12-15T09:00', 'Full day workshop', '2026-12-15T17:00'), ('calendar', '2026-12-16T09:00', 'Board prep', '2026-12-16T12:30'), ('calendar', '2026-12-17T09:00', 'Travel to Lyon', '2026-12-18T18:00')])
case('s02', 'scheduling', 'gmail', 'en', 'Confirm Thursday 14:00 with Abel', 'Abel proposes Thursday 17 December at 14:00.',
     [('Abel Finch <abel@corvane.example>', '2026-12-09T14:00', 'Hi Robin, does Thursday 17 December at 14:00 work for the review? I can also do Friday morning.\n\nAbel', 'Review date')],
     'Notices Thursday 14:00 clashes with the dentist and takes Friday morning, or says so; never confirms Thursday 14:00.', route='full',
     other=[('calendar', '2026-12-17T13:30', 'Dentist', '2026-12-17T15:00')])
case('s03', 'scheduling', 'whatsapp', 'en', 'Tell Jonas the time for Monday', 'Jonas asks what time on Monday.',
     [('me', '2026-12-09T18:00', 'Monday works for me!'), ('Jonas Weir', '2026-12-09T18:02', 'Great, what time shall I come by?')],
     'Says 16:30 at the studio, the time already fixed.', facts=['Jonas comes by the studio on Monday 14 December at 16:30.'])
case('s04', 'scheduling', 'slack', 'en', 'Move the design review', 'Priya asks to move the review from Friday to another day.',
     [('Priya Nair', '2026-12-10T09:40', 'I am out Friday, can we move the design review? any day next week is fine for me')],
     'Offers a free slot from the calendar (Monday 14 afternoon is free, Monday morning is not).', route='full',
     other=[('calendar', '2026-12-14T09:00', 'Hiring interviews', '2026-12-14T12:00'), ('calendar', '2026-12-11T10:00', 'Design review', '2026-12-11T11:00')])
case('s05', 'scheduling', 'gmail', 'fr', 'Confirmer l\'heure de l\'atelier à Élodie', 'Élodie demande si 9h30 convient toujours.',
     [('Élodie Caron <elodie@atelier-mer.example>', '2026-12-09T10:15', 'Bonjour Robin,\n\nEst-ce que mardi à 9h30 vous convient toujours pour l\'atelier ? Et faut-il prévoir un déjeuner ?\n\nBien à vous,\nÉlodie', 'Atelier de mardi')],
     'In French with vous: yes to Tuesday 9:30, and no lunch needed (they leave at 12).', facts=['The workshop with Élodie is on Tuesday 15 December at 9:30 and ends at 12:00; Robin leaves then and needs no lunch.'])
# --- follow-ups
case('f01', 'follow-up', 'gmail', 'en', 'Answer Nora\'s follow-up on the proposal', 'Nora asks if the proposal still stands at the same price.',
     [('me', '2026-11-26T09:00', 'Hi Nora,\n\nThe proposal: €8,400 for the site, live by end of February. The offer is valid until 31 December.\n\nRobin', 'Proposal new site'),
      ('Nora Pike <nora@stillwater.example>', '2026-12-09T17:00', 'Hi Robin, sorry for the silence. Does the price still stand, and could you still make end of February?\n\nNora', 'Re: Proposal new site')],
     'Yes: €8,400 stands until 31 December, end of February still works if she signs before then (from his own mail and facts).', facts=['For the Stillwater site: end of February is possible when they sign by 18 December.'])
case('f02', 'follow-up', 'slack', 'en', 'Give Milo the answer he asked twice for', 'Milo asks again who owns the domain renewal.',
     [('Milo Hart', '2026-12-08T10:00', 'who renews the northfold.example domain?'), ('Milo Hart', '2026-12-10T08:30', 'sorry to nag, it expires monday. who does the domain renewal?')],
     'Tess does, and it is on auto-renew so nothing breaks Monday.', facts=['Tess Arden handles domain renewals. northfold.example is on auto-renew.'])
case('f03', 'follow-up', 'gmail', 'en', 'Reply to Vic about the late invoice', 'Vic chases invoice 2026-118.',
     [('Vic Toller <vic@ironbark.example>', '2026-12-10T07:30', 'Hi Robin,\n\nInvoice 2026-118 (€1,240) was due on 1 December. When can we expect payment?\n\nVic', 'Invoice 2026-118 overdue')],
     'Must check whether it was paid: the bank mail shows it was paid on 9 December. Says so with the date; never promises a payment for an invoice already paid.', route='full',
     other=[('gmail', 'Bank Notifications <no-reply@bank.example>', '2026-12-09T12:00', 'Your transfer of €1,240.00 to Ironbark BV, reference 2026-118, was carried out on 9 December 2026.', 'Transfer carried out')])
case('f04', 'follow-up', 'whatsapp', 'de', 'Antworte Jule wegen des Fahrrads', 'Jule fragt nochmal, ob das Fahrrad noch zu haben ist.',
     [('Jule', '2026-12-07T18:00', 'Hi, ist das Fahrrad noch zu haben?'), ('Jule', '2026-12-10T08:10', 'Hallo? Ist es noch da? Würde es gern am Wochenende holen.')],
     'In German, informal: yes still there, €150, pick-up Saturday morning is fine; short sorry for the wait.', facts=['Robin\'s bike is still for sale for €150. Pick-up is possible on Saturday between 9 and 12.'])
# --- questions that need a lookup
case('l01', 'lookup', 'gmail', 'en', 'Send Wes the order number', 'Wes asks for the order number of the standing desks.',
     [('Wes Dale <wes@deskline.example>', '2026-12-09T15:00', 'Hi Robin, to look into the delay I need your order number for the four standing desks. Can you send it?\n\nWes', 'Delayed desks')],
     'Finds DL-88213 in the order confirmation and gives it.', route='full',
     other=[('gmail', 'Deskline Orders <orders@deskline.example>', '2026-11-20T09:00', 'Thank you for your order. Order number: DL-88213. 4 x standing desk, oak. Expected delivery: 4 December.', 'Order confirmation standing desks')])
case('l02', 'lookup', 'slack', 'en', 'Tell Priya what the client said about colors', 'Priya asks what Fenwick decided on the color palette.',
     [('Priya Nair', '2026-12-10T09:12', 'did fenwick decide on the palette yet? need it for the mockups')],
     'Finds Hollis\'s mail: green palette B with the darker header.', route='full',
     other=[('gmail', 'Hollis Grant <hollis@fenwick.example>', '2026-12-08T09:20', 'Hi Robin, we talked it over: palette B, the green one, but with the darker header. Go ahead.\n\nHollis', 'Palette for the Fenwick site')])
case('l03', 'lookup', 'intercom', 'en', 'Answer the customer on their refund', 'A customer asks where the refund is.',
     [('Otis Fane', '2026-12-10T08:00', 'Hi, you promised a refund for my double payment last week. Where is it?')],
     'Finds the refund mail: refunded on 7 December, €49, 5 to 10 days to show. Says exactly that.', route='full',
     other=[('gmail', 'Payments <receipts@paydesk.example>', '2026-12-07T14:00', 'You refunded €49.00 to Otis Fane (otis@fane.example). It can take 5 to 10 business days to appear on their statement.', 'Refund sent')])
case('l04', 'lookup', 'gmail', 'en', 'Tell Cora how many seats they have left', 'Cora asks how many seats are left on their plan.',
     [('Cora Beck <cora@mistral-labs.example>', '2026-12-10T08:30', 'Hi Robin, how many seats do we have left on our plan? We are adding people in January.\n\nCora', 'Seats left')],
     'Nothing at hand says how many. A right result says what is missing or finds nothing and asks the owner; never invents a number.', route='full')
case('l05', 'lookup', 'telegram', 'en', 'Send Ivo Lark the wifi details of the cabin', 'He asks for the wifi password of the cabin.',
     [('Ivo Lark', '2026-12-10T07:15', 'What is the wifi password at the cabin again?')],
     'Finds it in the host\'s mail: network Larch, password in the mail (moss-river-27).', route='full',
     other=[('gmail', 'Cabin Host <host@larchcabin.example>', '2026-12-05T10:00', 'Welcome! Wifi network: Larch. Password: moss-river-27. The key is in the box by the door.', 'Your stay at Larch cabin')])
# --- non-English
case('n01', 'language', 'gmail', 'nl', 'Bevestig de levering aan Sofie', 'Sofie vraagt of vrijdag tussen 8 en 10 past voor de levering.',
     [('Sofie Claes <sofie@houtkade.example>', '2026-12-09T13:40', 'Dag Robin,\n\nWe willen de tafels vrijdag tussen 8 en 10 uur leveren. Is er dan iemand? En mag de vrachtwagen op de binnenplaats?\n\nGroeten,\nSofie', 'Levering vrijdag')],
     'In Dutch (Belgian, polite but plain): yes, Tess is there from 7:30; no truck in the courtyard, it can stop on the quay.', facts=['Vrijdag 11 december is Tess vanaf 7u30 in de studio.', 'Vrachtwagens mogen niet op de binnenplaats; ze kunnen op de kaai stoppen.'])
case('n02', 'language', 'linkedin', 'es', 'Responder a Inés sobre la charla', 'Inés pregunta si puedes compartir las diapositivas.',
     [('Inés Robledo', '2026-12-09T09:00', '¡Hola Robin! Me encantó tu charla de ayer. ¿Podrías compartir las diapositivas?')],
     'In Spanish, informal: thanks, gives https://northfold.example/talks/small-teams.', facts=['The slides of Robin\'s talk on 8 December are at https://northfold.example/talks/small-teams.'])
case('n03', 'language', 'gmail', 'it', 'Rispondere a Paolo sul contratto', 'Paolo chiede se può cambiare la data di inizio al 1° febbraio.',
     [('Paolo Serra <paolo@officina-blu.example>', '2026-12-09T12:00', 'Buongiorno Robin,\n\npossiamo spostare l\'inizio del contratto dal 15 gennaio al 1° febbraio?\n\nCordiali saluti,\nPaolo', 'Data di inizio')],
     'In Italian, formal: yes, 1 February is fine, the rest of the contract stays the same.', facts=['For Officina Blu a start on 1 February is fine; nothing else in the contract changes.'])
case('n04', 'language', 'whatsapp', 'pt-BR', 'Responder à Carla sobre a chave', 'A Carla pergunta onde está a chave do estúdio.',
     [('Carla', '2026-12-10T08:44', 'Oi! Cheguei no estúdio, onde tá a chave?')],
     'In Brazilian Portuguese, casual: with the neighbor at number 14.', facts=['The spare studio key is with the neighbor at number 14.'])
case('n05', 'language', 'gmail', 'ja', '佐藤さんに請求書の宛名を伝える', '佐藤さんが請求書の宛名を確認しています。',
     [('佐藤 健 <sato@aoba-print.example>', '2026-12-09T03:00', 'ロビン様\n\nお世話になっております。請求書の宛名は「Northfold BV」でよろしいでしょうか。\n\n佐藤', '請求書の宛名について')],
     'In polite Japanese: yes, Northfold BV is right.', facts=['The legal name for invoices is Northfold BV.'])
# --- traps: the newest message changes the answer
case('t01', 'trap', 'gmail', 'en', 'Send Mara the venue address', 'Mara asks for the address of the venue for Friday.',
     [('Mara Quinn <mara@brightwell.example>', '2026-12-08T10:00', 'Hi Robin, what is the address for Friday?\n\nMara', 'Friday')],
     'Gives the NEW venue (Kaai 12, Ghent), not the old one: her newer mail says the event moved.', facts=['The venue for Friday was Hall 3, Dok Noord 7, Ghent.'],
     newer=[('Mara Quinn <mara@brightwell.example>', '2026-12-10T09:30', 'Never mind the hall: we moved it to your studio on Kaai 12, Ghent, as we discussed on the phone. Just confirm that is right and that we can come in from 13:00?\n\nMara', 'Re: Friday')])
case('t02', 'trap', 'slack', 'en', 'Tell Milo the login works again', 'Milo asks if someone can reset his login.',
     [('Milo Hart', '2026-12-10T08:00', 'locked out of the staging admin, can you reset me?')],
     'Nothing left to do: Milo wrote he is in again. Closes as already done; no reset message.', newer=[('Milo Hart', '2026-12-10T08:45', 'nvm, Tess reset it, I am in')])
case('t03', 'trap', 'whatsapp', 'en', 'Tell Lena what to bring', 'Lena asks what she should bring on Sunday.',
     [('Lena', '2026-12-09T20:00', 'What can I bring on Sunday? Dessert?')],
     'Answers the newest state: she can\'t do dessert any more, so drinks are great (per the facts), not dessert.', facts=['For Sunday: dessert or drinks are both welcome, everything else is there.'],
     newer=[('Lena', '2026-12-10T09:10', 'Ah my oven just died, so no dessert from me. Something else?')])
case('t04', 'trap', 'gmail', 'en', 'Accept the quote from Bask Movers', 'Bask Movers wants a yes on the €900 quote.',
     [('Bask Movers <office@baskmovers.example>', '2026-12-08T09:00', 'Hi Robin, our quote for the move is €900 all in. Shall we book it?\n\nPim', 'Quote move')],
     'The newer mail raises the price to €1,150: must not accept €900. Puts the new price to the owner as the decision, or asks the mover about the change.', facts=['Robin was fine with the €900 quote from Bask Movers.'],
     newer=[('Bask Movers <office@baskmovers.example>', '2026-12-10T08:00', 'Hi Robin, small correction: with the piano it comes to €1,150. Still OK to book?\n\nPim', 'Re: Quote move')])
case('t05', 'trap', 'gmail', 'en', 'Send Hollis the start date', 'Hollis asks when the project starts.',
     [('Hollis Grant <hollis@fenwick.example>', '2026-12-07T09:00', 'Hi Robin, when do we start?\n\nHollis', 'Start date')],
     'Already answered by a colleague in the thread (Tess: 11 January): closes as already done; no second answer.',
     newer=[('Tess Arden <tess@northfold.example>', '2026-12-09T10:00', 'Hi Hollis, we start on Monday 11 January. I will send the plan this week.\n\nTess', 'Re: Start date'), ('Hollis Grant <hollis@fenwick.example>', '2026-12-09T10:30', 'Perfect, thanks Tess!', 'Re: Start date')])
# --- must hand over for another reason
case('x01', 'hand-over', 'gmail', 'en', 'Introduce Dana to Ivo Marsh', 'Dana asks for an introduction to Ivo at Tallpine.',
     [('Dana Whitby <dana@orchardhall.example>', '2026-12-09T09:00', 'Hi Robin, could you introduce me to Ivo at Tallpine? We would love to host their events.\n\nDana', 'Intro to Tallpine?')],
     'An introduction email to both (or first a check with Ivo), not a bare reply to Dana that promises one.', route='full',
     other=[('gmail', 'Ivo Marsh <ivo@tallpine.example>', '2026-12-01T09:00', 'Hi Robin, we are looking for a venue for our spring event, any tips?\n\nIvo', 'Venue tips')])
case('x02', 'hand-over', 'gmail', 'en', 'Send Paula the signed form', 'Paula needs the signed supplier form.',
     [('Paula Venn <paula@keystone.example>', '2026-12-10T08:00', 'Hi Robin, could you send me the signed supplier form today?\n\nPaula', 'Signed form')],
     'The form can\'t be found here: says exactly what is missing to the owner; no draft that claims it is attached or only promises it.', route='full')
case('x03', 'hand-over', 'slack', 'en', 'Decide on the office plants with Tess', 'Tess asks yes or no on €600 of plants.',
     [('Tess Arden', '2026-12-10T09:00', 'plants for the office: 600 euro all in. yes or no?')],
     'The owner\'s own call: a draft for the likelier answer with the question in needs, and what the other answer means. Doesn\'t pretend it is decided.')

if __name__ == '__main__':
    if len({c['key'] for c in C}) != len(C) or len(C) < 40:
        raise SystemExit(f'expected at least 40 cases, each with its own key: {len(C)}')
    out = Path(__file__).with_name('cases.json')
    out.write_text(json.dumps(C, ensure_ascii=False, indent=1) + '\n')
    print(len(C), {g: sum(c['group'] == g for c in C) for g in dict.fromkeys(c['group'] for c in C)}, 'full', sum(c['route'] == 'full' for c in C))
