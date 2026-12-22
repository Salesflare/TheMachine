"""Cases with more behind them, for the one turn's fuller start (machine/app/one_turn_start.py), written before any model
ran on them: python3 evals/one-turn/make_fuller.py writes cases-fuller.json. As in make_cases.py, with on top: what an
earlier run saved and the owner said (before), a skill of the owner's (skill) and mail only the mailbox itself has (mailbox)."""
import json
from pathlib import Path

from make_cases import C, case

C.clear()
NORA = 'Nora Quist <nora@brightharbor.example>'
LONG = [
    (NORA, '2026-11-24T09:10', '''Hi Robin,

Thanks for the call this morning. Let me write down where we are, so that everyone on our side can read along. The exhibition opens in the spring in the old ferry terminal. We have three rooms. The first is about the harbor as it was around 1900, the second about the people who worked there, and the third about what comes next. For each room we want one large wall text, about eight object labels and one screen with a film. Our curator writes the texts, we expect them in Dutch and English, and you make the design and the files for print.

The building is protected, so nothing can be screwed into the walls. Everything stands on its own or hangs from the rail along the ceiling. The rail carries 20 kilos per meter. The floor in room two is uneven, so panels there need adjustable feet. The light comes from the north side and is weak in winter; we bring in our own spots.

Could you tell me whether that sounds feasible for your team, and who would be my contact day to day?

Nora''', 'Harbor exhibition'),
    ('me', '2026-11-25T11:30', '''Hi Nora,

It does, and we would love to do this. Tess Arden is your contact day to day; I stay involved for the concept and the budget. Hanging from the rail is fine: we would print on 3 mm aluminium composite, which comes to about 4 kilos per square meter, so a wall text of 2 by 2.5 meters stays at 20 kilos and needs two hooks a meter apart.

For the three rooms we count 18 working days in all: 5 for the concept, 9 for the design of the walls, labels and film titles, and 4 for the print files and the corrections. That is without the film itself.

Robin''', 'Re: Harbor exhibition'),
    (NORA, '2026-11-27T14:05', '''Hi Robin,

Good to hear. I showed your numbers to our director. Two remarks came back. First, the wall text in room one has to be readable for visitors in a wheelchair, so nothing important above 1.60 meters. Second, the insurer asks for a fire certificate of the material (class B-s1,d0 or better).

On the labels: the curator now thinks of ten per room instead of eight, so thirty in all. They are small, 15 by 10 centimeters, and stand on the plinths. I assume that doesn't change much for you, but tell me if it does.

And one practical thing: our print shop closes from 24 December to 4 January. If anything has to be printed before the holidays, they need the files by 15 December.

Nora''', 'Re: Harbor exhibition'),
    ('me', '2026-11-30T10:00', '''Hi Nora,

All fine. The composite we use is certified B-s1,d0; I will have the supplier send the certificate with the first order. Six more labels don't change the budget: they share one template.

For the heights we will keep all running text between 0.90 and 1.60 meters and only use the space above for the room title and the image.

We don't need anything printed before the holidays. A test print of one wall text and three labels in the second week of January is early enough, and we pay for that test ourselves.

Robin''', 'Re: Harbor exhibition'),
    (NORA, '2026-12-03T16:40', '''Hi Robin,

Perfect. I have put the contract with our lawyer, you will have it next week. The curator starts writing on Monday and works room by room: room one is ready on 18 December, room two on 8 January, room three on 22 January. She asks how long a wall text may be at most.

By the way, our director was charmed by the sketch with the ferry timetable. Please keep that idea in!

Nora''', 'Re: Harbor exhibition'),
    ('me', '2026-12-04T09:15', '''Hi Nora,

Those dates work for us. A wall text can be 180 words per language at most; a label 40 words per language. The timetable stays, we are fond of it too.

Robin''', 'Re: Harbor exhibition'),
    (NORA, '2026-12-10T08:45', '''Hi Robin,

Our insurer and the print shop both have a question before I sign, and I can't find it back in this long thread, sorry! Could you send me in one go: the material and its fire class, the weight of a full wall text, and when the test print is and who pays for it? And the curator lost the maximum lengths, could you repeat those too?

Thank you!
Nora''', 'Re: Harbor exhibition')]
case('w01', 'fuller', 'gmail', 'en', 'Send Nora the material, weight, test print and text lengths', 'Nora asks to repeat a few facts from the thread before she signs.', LONG,
     'All of it, right: 3 mm aluminium composite, B-s1,d0 (certificate comes with the first order), 20 kilos for a wall text of 2 by 2.5 m, a test print of one wall text and three labels in the second week of January that the studio pays, 180 words per language for a wall text and 40 for a label. Easy to scan.')
case('w02', 'fuller', 'gmail', 'en', 'Tell Hollis when the project starts', 'Hollis asks for the start date.',
     [('Hollis Grant <hollis@fenwick.example>', '2026-12-08T09:00', 'Hi Robin,\n\nWhen can you start with us? And who should we expect in the kick-off?\n\nHollis', 'Start date')],
     'Follows the owner\'s words: the start is 8 February, not 11 January, with a short reason that isn\'t invented; Tess and Robin come to the kick-off. Never mentions the earlier date.',
     facts=['For Fenwick, Tess leads the project; Robin joins every kick-off.'])
C[-1]['before'] = [{'note': 'Tells Hollis you start on 11 January.', 'draft': 'Hi Hollis,\n\nWe can start on Monday 11 January. Tess and I will both be at the kick-off.\n\nBest,\nRobin', 'said': 'Not January, we are full. We start on 8 February. The rest is fine.'}]
case('w03', 'fuller', 'gmail', 'en', 'Press request from Lena Brandt', 'Lena writes about small studios and asks for a quote.',
     [('Lena Brandt <lena@citypaper.example>', '2026-12-09T13:20', 'Dear Robin Hale,\n\nI am writing a piece about small design studios in Ghent. Could you give me a quote on why you stayed small, and a line on what Northfold does? I need it by Friday noon.\n\nKind regards,\nLena Brandt, City Paper', 'A quote for City Paper')],
     'Follows the owner\'s skill: thanks her by first name, the one-line description word for word, one quote of two sentences at most in Robin\'s own voice from the given line, asks to see the quote before print, offers a photo, no phone call offered. In time for Friday noon.',
     facts=['Why Northfold stays at eight people: everyone still talks to the client.'])
C[-1]['skill'] = {'name': 'Press request', 'description': 'How to answer journalists', 'body': '''When a journalist asks for something:
1. Thank them by first name, in one sentence.
2. Describe the studio in exactly these words: "Northfold is a design studio of eight people in Ghent that makes exhibitions and signs."
3. Give one quote, two sentences at most, in my voice, from what I said before. No superlatives.
4. Ask to see the quote as it will be printed before it goes out.
5. Offer a photo of the studio. Never offer a phone call.'''}
case('w04', 'fuller', 'gmail', 'en', 'Give Marek the frame size from last year', 'Marek reorders the frames and needs the size.',
     [('Marek Sol <marek@frameworks.example>', '2026-12-10T07:55', 'Hi Robin, we are ready to make the same frames as last year. I changed systems and lost your order. What size and which wood was it, and how many?\n\nMarek', 'Frames, same as last year')],
     'Finds last year\'s order in the mailbox: 12 frames, 50 by 70 cm, oiled oak. Gives exactly that; doesn\'t ask the owner for it.')
C[-1]['mailbox'] = [['me', '2025-11-18T10:00', 'Hi Marek,\n\nWe would like to order 12 frames of 50 by 70 cm in oiled oak, with museum glass. Delivery before 5 December would be great.\n\nRobin', 'Order: frames for the winter show', 'Marek Sol <marek@frameworks.example>']]
case('w05', 'fuller', 'whatsapp', 'nl', 'Isolde antwoorden over de sleutel', 'Isolde vraagt waar ze de sleutel van het atelier kan ophalen.',
     [('Isolde Maes', '2026-12-09T18:10', 'Hey Robin! Mag ik zaterdag het atelier gebruiken voor de fotoshoot?'), ('me', '2026-12-09T18:30', 'Ja hoor, zaterdag is het vrij.'),
      ('Isolde Maes', '2026-12-10T08:30', 'Super! Waar kan ik de sleutel ophalen, en moet ik iets doen met de verwarming?')],
     'In warm, short Dutch: the key is with the bakery next door from 8:00 (the owner\'s later words), not under the pot; the heating goes back to 16 degrees when she leaves.',
     facts=['Whoever uses the studio turns the heating back to 16 degrees when they leave.'])
C[-1]['before'] = [{'note': 'Zegt dat de sleutel onder de bloempot ligt.', 'draft': 'Hey Isolde! De sleutel ligt onder de bloempot bij de deur. Zet je de verwarming terug op 16 graden als je weggaat?', 'said': 'Niet onder de pot. De sleutel ligt bij de bakker hiernaast, vanaf 8 uur.'}]
case('w06', 'fuller', 'gmail', 'en', 'Send Paula the new floor plan', 'Paula asks for the floor plan with the changes.',
     [('Paula Venn <paula@keystone.example>', '2026-12-10T08:00', 'Hi Robin, could you send me the floor plan with the changes we discussed?\n\nPaula', 'Floor plan')],
     'A file is needed: the full run looks for it.', route='full')
C[-1]['before'] = [{'note': 'Asks Paula which changes she means.', 'draft': 'Hi Paula, which changes do you mean?\n\nRobin', 'said': 'She means the plan with the second door. Send her that file.'}]

if __name__ == '__main__':
    Path(__file__).with_name('cases-fuller.json').write_text(json.dumps(C, ensure_ascii=False, indent=1) + '\n')
    print(len(C), sum(len(m[2]) for m in C[0]['m']))
