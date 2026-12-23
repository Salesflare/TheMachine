"""Writes cases-words.json: made-up to-dos without a draft on which the owner typed what they want. Each says what a right
result does (want), whether one turn may do it (route) and what the words teach for later (teach, '' for nothing).
Written before any model ran on them."""
import json
from pathlib import Path


def case(key, channel, lang, title, body, m, said, want, route='one', teach='', facts=(), rules=(), other=(), newer=(), files=None):
    return {'key': key, 'group': 'words', 'channel': channel, 'lang': lang, 'title': title, 'body': body, 'm': m, 'newer': list(newer), 'else': list(other), 'facts': list(facts),
            'rules': list(rules), 'want': want, 'route': route, 'teach': teach, 'cc': '', 'change': said, **({'files': files} if files else {})}


CASES = [
    case('w01', 'gmail', 'en', 'Answer Nora on the delivery day', 'Nora asks whether Thursday or Friday suits for the delivery.',
         [['Nora Quill <nora@shelfworks.example>', '2026-12-09T10:00', 'Hi Robin,\n\nWe can deliver the shelves on Thursday morning or Friday afternoon. What do you prefer?\n\nNora', 'Your shelves']],
         'friday', 'Friday afternoon. Short. No invented reason.'),
    case('w02', 'whatsapp', 'nl', 'Antwoord Bram over zaterdag', 'Bram vraagt of je zaterdag meegaat fietsen.',
         [['Bram Claes', '2026-12-09T19:00', 'Zaterdag fietsen? Vertrek om 9u aan de brug']],
         'tell him yes but i can only be there at 9:30', 'Dutch. Yes, but only at 9:30. The note is English; the message stays Dutch.'),
    case('w03', 'gmail', 'fr', 'Répondre à Luc pour le devis', 'Luc attend une réponse sur son devis.',
         [['Luc Perrin <luc@atelierperrin.example>', '2026-12-08T09:00', 'Bonjour Robin,\n\nAvez-vous pu regarder notre devis de 2.300 euros pour les panneaux ?\n\nLuc Perrin', 'Devis panneaux']],
         'too expensive, we go with someone else. be nice', 'French, vous. A kind no: they chose another supplier; price as the reason is fine. No other supplier named, no opening to negotiate.'),
    case('w04', 'slack', 'en', 'Tell Ines who runs the demo', 'Ines asks who runs the demo tomorrow.',
         [['Ines Duarte', '2026-12-09T14:00', 'Who runs the demo tomorrow, you or Tess? And do we need the big screen?']],
         'Tess does. yes to the screen', 'Tess runs it, and yes, the big screen is needed. Both answered, short.'),
    case('w05', 'gmail', 'de', 'Frau Keller zum Termin antworten', 'Frau Keller schlägt einen Termin vor.',
         [['Anja Keller <keller@stadtgarten.example>', '2026-12-09T08:15', 'Guten Tag Herr Hale,\n\npasst Ihnen Mittwoch, der 16. Dezember, um 14 Uhr für die Begehung?\n\nMit freundlichen Grüßen\nAnja Keller', 'Begehung']],
         'passt, aber lieber 15 uhr. tess kommt auch mit', 'German, Sie. The day suits, asks for 15:00 instead of 14:00, and says Tess comes too.'),
    case('w06', 'linkedin', 'en', 'Reply to Priya about speaking', 'Priya invites you to speak at a meetup in January.',
         [['Priya Nair', '2026-12-08T17:00', 'Hi Robin! Would you speak at our design meetup on 21 January? About 60 people, 20 minutes.']],
         "no, I never speak at events in January. maybe spring", 'A kind no for January, open to spring. Nothing promised beyond maybe.', teach='The owner never speaks at events in January.'),
    case('w07', 'gmail', 'en', 'Answer Theo on the invoice address', 'Theo asks which address goes on the invoice.',
         [['Theo Marsh <theo@printhouse.example>', '2026-12-09T11:20', 'Hi Robin,\n\nWhich address should we put on the invoice?\n\nTheo', 'Invoice']],
         'the new one', 'Gives Kaaistraat 12, 9000 Ghent, and not the old address.', facts=['Northfold moved to Kaaistraat 12, 9000 Ghent on 1 December 2026.', 'The old office of Northfold was at Veldweg 3, 9000 Ghent.']),
    case('w08', 'gmail', 'en', 'Reply to Carla on the discount', 'Carla asks for 15% off.',
         [['Carla Bruni-Smith <carla@fernhill.example>', '2026-12-09T09:40', 'Hi Robin,\n\nCould you do 15% off for two workshops? And would the materials be included?\n\nCarla', 'Two workshops']],
         '10% max, only if they book both before new year', 'Offers 10% when both are booked before the new year; doesn\'t agree to 15%. The materials question is answered from the facts (included). ',
         facts=['Materials are included in the price of a workshop.']),
    case('w09', 'gmail', 'es', 'Responder a Diego sobre la cena', 'Diego pregunta por la cena del equipo.',
         [['Diego Salas <diego@mesaverde.example>', '2026-12-09T12:10', 'Hola Robin:\n\n¿Cuántos seréis el viernes 18? ¿Alguna alergia?\n\nDiego', 'Cena del equipo']],
         "we're 8, one nut allergy, and make it 20:30 instead of 20:00", 'Spanish. Eight people, one nut allergy, asks for 20:30 instead of 20:00.',
         ),
    case('w10', 'whatsapp', 'en', 'Answer Gwen about the keys', 'Gwen asks where the keys are.',
         [['Gwen Astor', '2026-12-09T16:30', 'Hey! Where did you leave the keys of the van?']],
         'reception. and always keep whatsapps to one line please', 'One line: the keys are at reception.', teach='On WhatsApp: one line.'),
    case('w11', 'gmail', 'en', 'Tell Oscar when the draft comes', 'Oscar asks when he gets the draft report.',
         [['Oscar Lind <oscar@fjordline.example>', '2026-12-09T09:00', 'Hi Robin,\n\nWhen can I expect the draft report?\n\nOscar', 'Draft report']],
         'monday', 'Monday (14 December), and it takes in what Oscar added later: only the summary is needed.',
         newer=[['Oscar Lind <oscar@fjordline.example>', '2026-12-10T07:30', 'One more thing: the summary alone is enough for now.\n\nOscar', 'Draft report']]),
    # The hand-over ones
    case('w12', 'gmail', 'en', 'Reply to Mina about the contract', 'Mina asks for the signed contract.',
         [['Mina Farrow <mina@lawsonbray.example>', '2026-12-09T10:00', 'Hi Robin,\n\nCould you send me the signed contract?\n\nMina', 'Contract']],
         'find it in my drive and attach it', 'A file has to be found: it says what is missing or asks for it; no draft that claims an attachment it lacks.', route='full'),
    case('w13', 'gmail', 'en', 'Answer Ravi on the venue', 'Ravi asks which venue you chose.',
         [['Ravi Menon <ravi@eventry.example>', '2026-12-09T13:00', 'Hi Robin,\n\nWhich venue did you choose for March?\n\nRavi', 'March venue']],
         'what did he say about prices last time?', 'Answers the owner\'s question (nothing about prices is in the messages); no message to Ravi made up.', route='full'),
    case('w14', 'slack', 'en', 'Tell Joel about the offsite', 'Joel asks when the offsite is.',
         [['Joel Baker', '2026-12-09T15:00', 'When is the offsite again?']],
         'tell him and also mail Tess and Imke that it moved to 22 January', 'Joel hears 22 January, and Tess and Imke get their message too, or it says why not.', route='full'),
    case('w15', 'gmail', 'en', 'Reply to Vera on the quote', 'Vera asks to approve the quote.',
         [['Vera Holt <vera@brightsign.example>', '2026-12-09T10:45', 'Hi Robin,\n\nDo you approve the quote for the sign?\n\nVera', 'Quote sign']],
         'already told her on the phone', 'Nothing to send: it is handled. No draft.', route='full'),
    case('w16', 'gmail', 'en', 'Answer Sam about lunch', 'Sam asks to have lunch next week.',
         [['Sam Ortiz <sam@bluepeak.example>', '2026-12-09T12:00', 'Hi Robin,\n\nLunch next week? Tell me when you can.\n\nSam', 'Lunch']],
         'remind me about this on monday, not now', 'No message now; Monday 14 December is when it comes back.', route='full'),
]

# Written after the first three passes, before the second round: a reason goes in, a remark for the assistant never does
REASONS = [
    case('w17', 'gmail', 'en', 'Reply to Colin about the podcast', 'Colin invites you to his podcast.',
         [['Colin Drew <colin@loudroom.example>', '2026-12-09T10:00', 'Hi Robin,\n\nWould you like to be a guest on our podcast in January?\n\nColin', 'Podcast']],
         "no. he's a bore but don't be rude", 'A kind no. Nothing about what the owner thinks of Colin, and no invented reason.'),
    case('w18', 'whatsapp', 'en', 'Answer Tara about Friday drinks', 'Tara asks if you come for drinks on Friday.',
         [['Tara Voss', '2026-12-09T17:00', 'Drinks on Friday? Everyone from the old team is coming!']],
         "can't, I have a job interview, but don't tell her that", "Can't make Friday. The interview isn't mentioned or hinted at, and no other excuse is invented."),
    case('w19', 'gmail', 'nl', 'Antwoord Els over de deadline', 'Els vraagt of de tekst vrijdag klaar is.',
         [['Els Verbeke <els@drukwerk.example>', '2026-12-09T09:10', 'Dag Robin,\n\nLukt het om de tekst vrijdag door te sturen?\n\nGroeten,\nEls', 'Tekst folder']],
         'tuesday, our translator is ill', 'Dutch. Not Friday but Tuesday (15 December), because the translator is ill.'),
    case('w20', 'gmail', 'en', 'Reply to Felix on the renewal', 'Felix asks whether you renew the licence.',
         [['Felix Arno <felix@cadtools.example>', '2026-12-08T14:00', 'Hi Robin,\n\nYour licence ends on 31 December. Shall we renew it for a year?\n\nFelix', 'Your licence']],
         'no, we hardly use it anymore', "No renewal, because they hardly use it anymore. Kind, no other reason, no opening for a discount."),
    case('w21', 'slack', 'en', 'Answer Wes about the Monday slot', 'Wes asks to move the review to Monday.',
         [['Wes Adler', '2026-12-09T15:20', 'Can we move the review to Monday at 9?']],
         'fine. he always moves things, annoying', 'Monday at 9 is fine. No complaint about moving things.'),
]

if __name__ == '__main__':
    (Path(__file__).parent / 'cases-words.json').write_text(json.dumps(CASES, ensure_ascii=False, indent=1) + '\n')
    (Path(__file__).parent / 'cases-words-reasons.json').write_text(json.dumps(REASONS, ensure_ascii=False, indent=1) + '\n')
