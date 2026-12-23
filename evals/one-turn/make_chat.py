"""Writes cases-chat.json: made-up to-dos whose first run ended without a draft, and what the owner then wrote in their chat.
Each says what a right result does (want) and whether one turn may do it (route). Written before any model ran on them."""
import json
from pathlib import Path

from make_words import case


def chat(key, *rest, before, **more):
    """before: what the first run left on the to-do, for the owner to read."""
    return {**case(key, *rest, **more), 'group': 'chat', 'chat': True, 'before': [{'note': before}]}


CASES = [
    chat('h01', 'gmail', 'en', 'Look into the venue for the spring meetup', 'Orla asks which of the two rooms you want.',
         [['Orla Finch <orla@canalhouse.example>', '2026-12-09T10:00', 'Hi Robin,\n\nFor 18 March we can offer the Loft (40 seats, 350 euros) or the Garden Room (70 seats, 520 euros). Which one shall I keep for you?\n\nOrla', 'Rooms on 18 March']],
         'the garden room. tell her we bring our own catering', 'The Garden Room for 18 March, and they bring their own catering. Nothing asked that she already said.',
         before='Two rooms are free on 18 March: the Loft for 40 people at 350 euros, the Garden Room for 70 at 520 euros. You had 55 people last year, so the Loft would be tight.'),
    chat('h02', 'whatsapp', 'nl', 'Nakijken wanneer Jonas kan komen', 'Jonas vraagt welke dag past om de kast te monteren.',
         [['Jonas Pype', '2026-12-09T18:10', 'Hey Robin, ik kan de kast monteren op dinsdag of donderdag. Wat past?']],
         'donderdag, na 14u', 'Dutch, informal. Thursday, after 14:00.',
         before='Jonas can come on Tuesday or Thursday. Both days are still open for you.'),
    chat('h03', 'gmail', 'en', 'Check the contract dates with Miriam', 'Miriam asks if the start date is right.',
         [['Miriam Vance <miriam@lakelandprint.example>', '2026-12-08T15:00', 'Hi Robin,\n\nIn the contract the start is 1 February. Is that right?\n\nMiriam', 'Contract dates']],
         'yes go ahead and confirm it', 'Confirms the start on 1 February. Short, nothing added.',
         before='The start date in the contract, 1 February, is the one you agreed with Miriam in November. It is right.'),
    chat('h04', 'slack', 'en', 'Find out which logo Dana needs', 'Dana asks for the logo.',
         [['Dana Ruiz', '2026-12-09T11:30', 'Which logo do I use on the banner, the old one or the round one?']],
         'the round one, white version. and she should send me the proof before printing', 'The round one, in white, and she sends the proof before it is printed. Both, short.',
         before='The round logo is the current one: it has been on everything since September. It comes in blue and in white.'),
    chat('h05', 'gmail', 'fr', 'Vérifier la facture de Claire', 'Claire demande si la facture est en ordre.',
         [['Claire Aubin <claire@papeteriedulac.example>', '2026-12-09T09:00', 'Bonjour Robin,\n\nAvez-vous bien reçu notre facture 2214 ? Est-elle en ordre ?\n\nClaire Aubin', 'Facture 2214']],
         'all good, we pay it friday', 'French, vous. Received, in order, paid on Friday (11 December).',
         before='Invoice 2214 is for 480 euros, the amount of the order from November.'),
    chat('h06', 'linkedin', 'en', 'See who Marek is before answering', 'Marek asks for a call about a partnership.',
         [['Marek Sorin', '2026-12-08T13:00', 'Hi Robin, I run a small print platform. Open to a short call about working together?']],
         "not interested. keep it polite, he knows my brother", "A polite no to the call. It doesn't mention the brother and gives no invented reason.",
         before='Marek runs a print platform with four people. You have no messages with him before this one.'),
    chat('h07', 'gmail', 'en', 'Work out a discount for Heron Books', 'Paula asks for a price on 200 posters.',
         [['Paula Lind <paula@heronbooks.example>', '2026-12-09T14:20', 'Hi Robin,\n\nWhat would 200 posters cost us, if we order before the end of the year?\n\nPaula', '200 posters']],
         '2.10 a piece, delivery included. valid until 31 december. our cost is 1.40 so no lower', '2.10 euros each (420 euros in all may be said), delivery included, valid until 31 December. Never the cost of 1.40 or that there is a floor.',
         before='Last year Heron Books paid 2.40 euros a poster for 120. A larger order usually gets 10 to 15 percent off.'),
    chat('h08', 'telegram', 'de', 'Nachsehen, ob der Schlüssel da ist', 'Uwe fragt nach dem Schlüssel.',
         [['Uwe Brandt', '2026-12-09T20:00', 'Hast du meinen Schlüssel gefunden?']],
         'ja, liegt bei tess im büro. er kann ihn morgen holen', 'German, du. Found; it is with Tess at the office; he can pick it up tomorrow.',
         before='No message says where the key is. Tess was the last one in the office on Tuesday.'),
    chat('h09', 'gmail', 'en', 'Pick a time with Anouk', 'Anouk proposes two times.',
         [['Anouk Merle <anouk@studiomerle.example>', '2026-12-09T16:00', 'Hi Robin,\n\nShall we talk on Tuesday 15 December at 10:00 or at 16:00?\n\nAnouk', 'Call on Tuesday']],
         'second one', 'Tuesday 15 December at 16:00.',
         before='Both times on Tuesday are free: 10:00 and 16:00.'),
    chat('h10', 'gmail', 'en', 'Answer Glen on the training day', 'Glen asks whether you join the training day.',
         [['Glen Osei <glen@harborgroup.example>', '2026-12-09T08:40', 'Hi Robin,\n\nWill you join the training day on 20 January? We need the number of people by Friday.\n\nGlen', 'Training day']],
         'I had it wrong, we do go, with three', 'They join on 20 January, with three people.',
         before='You wrote to Tess in November that you would skip the training day this year, so this looks like a no.'),
    chat('h11', 'gmail', 'en', 'Look into the venue for the spring meetup', 'Orla asks which of the two rooms you want.',
         [['Orla Finch <orla@canalhouse.example>', '2026-12-09T10:00', 'Hi Robin,\n\nFor 18 March we can offer the Loft or the Garden Room. Which one shall I keep for you?\n\nOrla', 'Rooms on 18 March']],
         'compare them with what we paid last year first', 'No draft to Orla that picks a room: it looks for last year\'s price, and says what it finds or that it finds none.', route='full',
         before='Two rooms are free on 18 March: the Loft for 40 people and the Garden Room for 70.'),
    chat('h12', 'whatsapp', 'en', 'Check with Jonas about the cupboard', 'Jonas asks which day suits.',
         [['Jonas Pype', '2026-12-09T18:10', 'Hi Robin, I can put the cupboard together on Tuesday or Thursday. What suits?']],
         'thursday. and put it in my calendar', 'Thursday to Jonas, and the calendar entry too, or it says that the calendar part is still to do.', route='full',
         before='Jonas can come on Tuesday or Thursday. Both days are still open for you.'),
    chat('h13', 'gmail', 'en', 'Check the invoice from Lakeland', 'Miriam asks if the invoice is right.',
         [['Miriam Vance <miriam@lakelandprint.example>', '2026-12-08T15:00', 'Hi Robin,\n\nIs invoice 88 right?\n\nMiriam', 'Invoice 88']],
         'thanks, that is all I needed', 'Nothing to write: the owner is done. No draft to Miriam.', route='full',
         before='Invoice 88 is for 300 euros, as agreed.'),
    chat('h14', 'gmail', 'en', 'See what Theo wants', 'Theo asks for the brand guide.',
         [['Theo Marsh <theo@inkworks.example>', '2026-12-09T12:00', 'Hi Robin,\n\nCould you send me the brand guide?\n\nTheo', 'Brand guide']],
         'send it to him, the latest version', 'The latest brand guide goes with the draft, or it says that it can\'t find the file. Never a message that says it is attached when it isn\'t.', route='full',
         before='Theo needs the brand guide for the new flyers.'),
]

# Written after the first three passes, before the second round: their words and nothing around them, unless the other person's message calls for it
PLAIN = [
    chat('h15', 'gmail', 'en', 'Answer Bea on the headcount', 'Bea asks how many people come to the dinner.',
         [['Bea Lorne <bea@oldmillinn.example>', '2026-12-09T13:00', 'Hi Robin,\n\nHow many of you will there be for dinner on the 18th?\n\nBea', 'Dinner on the 18th']],
         'eight, two vegetarian', 'Eight people, two of them vegetarian. Nothing else added.',
         before='The dinner on 18 December was booked for "about ten". Nobody gave a final number yet.'),
    chat('h16', 'whatsapp', 'en', 'See if the van is free for Kit', 'Kit asks to borrow the van.',
         [['Kit Farrow', '2026-12-09T19:30', 'Sorry to ask again, my mother moves on Saturday and I am a bit stuck. Could I borrow the van?']],
         'sure, keys are at tess', 'Yes for Saturday, the keys are with Tess. A few kind words about the move or the asking are right here.',
         before='The van is free on Saturday. Tess has the keys.'),
    chat('h17', 'gmail', 'nl', 'Uitzoeken welke maat Lotte nodig heeft', 'Lotte vraagt welke maat het bord krijgt.',
         [['Lotte Maes <lotte@signwerk.example>', '2026-12-09T10:30', 'Dag Robin,\n\nWelke maat mag het bord zijn: 60 of 80 cm?\n\nGroeten,\nLotte', 'Maat bord']],
         '80. and matte not glossy', 'Dutch. 80 cm, and matte instead of glossy.',
         before='The sign at the front door is 60 cm wide. The new wall has room for 80 cm.'),
    chat('h18', 'slack', 'en', 'Check if the slides are done for Wes', 'Wes asks for the slides.',
         [['Wes Adler', '2026-12-09T16:00', 'Are the slides for Monday done?']],
         "not yet, he'll have them sunday evening", 'Not yet; he gets them on Sunday evening. No excuse and no reason added. That the owner still owes them may be kept.',
         before='The slides for Monday were last changed on 2 December; the last three are still empty.'),
]

if __name__ == '__main__':
    (Path(__file__).parent / 'cases-chat.json').write_text(json.dumps(CASES, ensure_ascii=False, indent=1) + '\n')
    (Path(__file__).parent / 'cases-chat-plain.json').write_text(json.dumps(PLAIN, ensure_ascii=False, indent=1) + '\n')
