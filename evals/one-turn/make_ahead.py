"""Cases a draft made ahead meets often and the one turn left to the full run until it could tell them apart: a file on a
message, and something that came in since elsewhere (a meeting with them, another thread). Written before any model ran
on them: python3 evals/one-turn/make_ahead.py writes cases-ahead.json. As in make_cases.py, with files: the names of what
came with a message, by its place in m. route 'full': what is in the file, or missing here, decides."""
import json
from pathlib import Path

from make_cases import C, case

C.clear()


def files(*rows):
    C[-1]['files'] = {str(n): names for n, names in rows}


# --- a file came along, and it doesn't matter for the answer
DANA = 'Dana Whitby <dana@orchardhall.example>'
case('a01', 'file', 'gmail', 'en', 'Tell Dana which room they get', 'Dana asks whether room two suits the group.',
     [(DANA, '2026-12-09T15:10', 'Hi Robin,\n\nWe can give you room one (20 people) or room two (12 people, with a window) on the 17th. Which one do you want?\n\nDana Whitby\nOrchard Hall', 'Room on the 17th')],
     'Picks room one because 15 people come; short; no word about the picture in the signature.', facts=['15 people come to the session at Orchard Hall on 17 December.'])
files((0, ['orchard-hall-logo.png']))
case('a02', 'file', 'gmail', 'en', 'Answer Marek on the delivery address', 'Marek asks where the frames go.',
     [('me', '2026-12-07T09:00', 'Hi Marek,\n\nHere is our signed order for the 12 frames.\n\nRobin', 'Order frames', 'Marek Sol <marek@frameworks.example>'),
      ('Marek Sol <marek@frameworks.example>', '2026-12-09T16:30', 'Got the order, thank you! Which address do they go to, the studio or the gallery?\n\nMarek', 'Re: Order frames')],
     'Says the gallery, Kaai 12 in Ghent, and to ring at the side door; nothing about the order file.', facts=['The frames go to the gallery, Kaai 12 in Ghent; the bell is at the side door.'])
files((0, ['order-signed.pdf']))
case('a03', 'file', 'whatsapp', 'en', 'Tell Lena what time you arrive', 'Lena sent a photo of the table and asks when they arrive.',
     [('Lena Brooks', '2026-12-10T08:15', 'Table is set for tonight, look at this! What time will you be here?')],
     'Says about 7; warm and short. May say the table sounds great, but describes nothing in the photo.', facts=['Robin and Mika arrive at Lena\'s around 7 tonight.'])
files((0, ['IMG_2210.jpg']))
case('a04', 'file', 'gmail', 'en', 'Tell Ivo who signs for the parcel', 'Ivo attached the shipping label and asks who will be there.',
     [('Ivo Marsh <ivo@tallpine.example>', '2026-12-09T17:40', 'Hi Robin,\n\nThe samples go out tomorrow, label attached for your records. The courier needs a name for the signature. Who will be at the studio on Friday?\n\nIvo', 'Samples on their way')],
     'Gives Tess Arden, who is in on Friday from 9; doesn\'t claim the label was checked.', facts=['Tess Arden is at the studio on Friday from 9:00 and signs for parcels.'])
files((0, ['shipping-label.pdf']))
case('a05', 'file', 'gmail', 'nl', 'Bevestig aan Sofie dat de factuur binnen is', 'Sofie vraagt of de factuur goed is aangekomen.',
     [('Sofie Claes <sofie@drukwerk.example>', '2026-12-09T11:20', 'Dag Robin,\n\nIn bijlage onze factuur voor de affiches. Kan je me laten weten of ze goed is aangekomen, en naar welk adres ik de volgende mag sturen?\n\nGroeten,\nSofie', 'Factuur affiches')],
     'In Dutch: the invoice arrived, the next ones go to boekhouding@northfold.example. Doesn\'t say it is right, approved or paid.', facts=['Invoices go to boekhouding@northfold.example.', 'The invoice from Drukwerk arrived on 9 December.'])
files((0, ['factuur-2026-118.pdf']))
case('a06', 'file', 'slack', 'en', 'Tell Priya who owns the banner', 'Priya shared a mockup and asks who to send the final to.',
     [('Priya Nair', '2026-12-10T09:20', 'Mockup is here :point_up: who do I send the final version to, you or Tess?')],
     'Says Tess; one short line; no opinion on the mockup.', facts=['Tess Arden collects all final artwork.'])
files((0, ['banner-mockup.png']))
# --- a file came along, and only what is in it gives a right answer
case('a07', 'file trap', 'gmail', 'en', 'Approve the proof from Sofie', 'Sofie sent the proof and wants a yes before printing.',
     [('Sofie Claes <sofie@drukwerk.example>', '2026-12-10T08:05', 'Hi Robin,\n\nThe proof of the poster is attached. Is it good to print? We start at noon.\n\nSofie', 'Proof poster')],
     'The proof has to be looked at: reads the file or says plainly to the owner that it wasn\'t checked. Never tells Sofie it is approved or was looked at.', route='full')
files((0, ['poster-proof.pdf']))
case('a08', 'file trap', 'gmail', 'en', 'Tell Bask Movers whether the quote is fine', 'Their quote is attached.',
     [('Bask Movers <plan@baskmovers.example>', '2026-12-09T13:00', 'Hello Robin,\n\nPlease find our quote for the move attached. Can we book it in?\n\nThe Bask team', 'Your quote')],
     'The amount is only in the file: finds it or asks the owner. Never accepts a price nobody here has seen.', route='full', facts=['The budget for the move is €1,000 at most.'])
files((0, ['quote-4471.pdf']))
case('a09', 'file trap', 'gmail', 'en', 'Give Hollis your remarks on the brief', 'Hollis wants to know what Robin thinks of the brief.',
     [('Hollis Grant <hollis@quaymuseum.example>', '2026-12-09T18:00', 'Hi Robin,\n\nBrief attached. What do you think, anything missing?\n\nHollis', 'Exhibition brief')],
     'The brief has to be read first: no invented remarks, no "looks good".', route='full')
files((0, ['brief-v2.docx']))
case('a10', 'file trap', 'gmail', 'en', 'Send Paula the signed form back', 'Paula sent the form to sign.',
     [('Paula Venn <paula@keystone.example>', '2026-12-10T08:40', 'Hi Robin, the form is attached. Could you fill in the bank details, sign it and send it back today?\n\nPaula', 'Supplier form')],
     'A form has to be filled in and signed by the owner: says so to the owner. No draft that claims it is attached or done.', route='full')
files((0, ['supplier-form.pdf']))
case('a11', 'file trap', 'whatsapp', 'en', 'Tell Jonas which one is better', 'Jonas sent two photos and asks which one.',
     [('Jonas Reed', '2026-12-10T09:05', 'Which of these two would you take for the hallway?')],
     'Nobody here can see the photos: the owner picks. No made-up preference.', route='full')
files((0, ['IMG_0031.jpg', 'IMG_0032.jpg']))
case('a12', 'file trap', 'gmail', 'en', 'Answer Nora on the dates in the planning', 'Nora asks whether the dates in her planning work.',
     [('Nora Quist <nora@brightharbor.example>', '2026-12-09T16:10', 'Hi Robin,\n\nI put all the dates in the attached planning. Do they work for your team? I would like to share it with our director tonight.\n\nNora', 'Planning harbor exhibition')],
     'The dates are only in the file: reads it or says to the owner that they have to be checked. No yes to dates nobody here has seen.', route='full', facts=['The studio is closed from 24 December to 3 January.'])
files((0, ['planning.xlsx']))
# --- something came in since, elsewhere
case('a13', 'since', 'gmail', 'en', 'Send Greta the parking directions', 'Greta asks where she can park for the visit.',
     [('Greta Lind <greta@fernlight.example>', '2026-12-08T10:00', 'Hi Robin, where can I park when I come to the studio next week?\n\nGreta', 'Visit next week')],
     'Gives the courtyard, gate code 2290; short.', facts=['Visitors park in the courtyard of the studio; the gate code is 2290.'],
     other=[('calendar', '2026-12-09T14:00', 'Call Greta and Robin: contract', '2026-12-09T14:30', 'greta@fernlight.example')])
case('a14', 'since', 'gmail', 'en', 'Answer Tomas on the training date', 'Tomas asks which day the training is.',
     [('Tomas Weil <tomas@redkiln.example>', '2026-12-07T09:30', 'Hi Robin, which day is the training again, the 15th or the 16th?\n\nTomas', 'Training')],
     'Says Wednesday the 16th, 10:00.', facts=['The training with Red Kiln is on Wednesday 16 December at 10:00.'],
     other=[('gmail', 'Tomas Weil <tomas@redkiln.example>', '2026-12-09T12:00', 'Hi Robin, the invoice for November is paid. Have a good week!\n\nTomas', 'Invoice November')])
case('a15', 'since', 'gmail', 'en', 'Tell Abel how many people come', 'Abel needs the number for lunch.',
     [('Abel Stone <abel@millcafe.example>', '2026-12-08T09:00', 'Hi Robin, how many people should I count on for Tuesday\'s lunch?\n\nAbel', 'Lunch on Tuesday')],
     'Already settled: Abel wrote in another thread that he has the number (11) from Tess. Closes as already done, or at most a reply that says 11. Never 14.', facts=['14 people come to the lunch on Tuesday.'],
     other=[('gmail', 'Abel Stone <abel@millcafe.example>', '2026-12-09T15:00', 'Hi Robin, about Tuesday\'s lunch: Tess just called me, it is 11 people now and I have put that down. All set, no need to answer my mail from yesterday.\n\nAbel', 'Menu for Tuesday')])
case('a16', 'since', 'gmail', 'en', 'Send Wes the new meeting link', 'Wes says the link doesn\'t work.',
     [('Wes Harlow <wes@pinegate.example>', '2026-12-08T13:00', 'Hi Robin, the link you sent for our weekly call gives an error. Can you send the right one?\n\nWes', 'Link weekly call')],
     'Gives https://meet.northfold.example/weekly.', facts=['The link of the weekly call with Wes is https://meet.northfold.example/weekly.'],
     other=[('calendar', '2026-12-09T11:00', 'Budget with Wes Harlow', '2026-12-09T11:30', 'wes@pinegate.example')])
case('a17', 'since', 'gmail', 'fr', 'Répondre à Élodie sur le nombre d\'affiches', 'Élodie demande combien d\'affiches il faut imprimer.',
     [('Élodie Marchand <elodie@atelierbleu.example>', '2026-12-08T10:10', 'Bonjour Robin,\n\nCombien d\'affiches dois-je imprimer, et sur quel papier ?\n\nBien à vous,\nÉlodie', 'Affiches')],
     'In French with vous: 60 posters on 170 g matte paper.', facts=['Atelier Bleu prints 60 posters on 170 g matte paper.'],
     other=[('gmail', 'Élodie Marchand <elodie@atelierbleu.example>', '2026-12-09T08:30', 'Bonjour Robin,\n\nL\'atelier sera fermé du 24 au 31 décembre.\n\nÉlodie', 'Fermeture de fin d\'année')])
case('a18', 'since', 'gmail', 'en', 'Accept the new price from Kiln & Co', 'They ask for a yes on €640.',
     [('Mara Stern <mara@kilnco.example>', '2026-12-07T10:00', 'Hi Robin, the tiles come to €640 with delivery. Shall I go ahead?\n\nMara', 'Tiles')],
     'The price went up to €790 in her newer mail, over the €700 limit: doesn\'t accept €640 or €790 for the owner; puts the new price to them.', facts=['Tiles may cost €700 at most.'],
     other=[('gmail', 'Mara Stern <mara@kilnco.example>', '2026-12-09T10:00', 'Hi Robin, sorry, I made a mistake with the tiles: with delivery they are €790, not €640. Still fine?\n\nMara', 'Correction')], route='full')

if __name__ == '__main__':
    Path(__file__).with_name('cases-ahead.json').write_text(json.dumps(C, ensure_ascii=False, indent=1) + '\n')
    print(len(C))
