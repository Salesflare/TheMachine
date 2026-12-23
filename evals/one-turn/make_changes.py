"""Writes cases-changes.json: made-up Changes of a drafted message. Each says what a right result does (want), whether one
turn may do it (route) and what the note teaches for later (teach, '' for nothing). Written before any model ran on them."""
import json
from pathlib import Path


def case(key, channel, lang, title, body, m, draft, said, want, route='one', teach='', facts=(), rules=(), other=(), newer=()):
    return {'key': key, 'group': 'change', 'channel': channel, 'lang': lang, 'title': title, 'body': body, 'm': m, 'newer': list(newer), 'else': list(other), 'facts': list(facts),
            'rules': list(rules), 'want': want, 'route': route, 'teach': teach, 'cc': '', 'first': {'note': body, 'draft': draft}, 'change': said}


CASES = [
    case('c01', 'gmail', 'en', 'Answer Petra on the brochure proof', 'Petra asks whether the proof can go to print.',
         [['Petra Lindqvist <petra@inkwell.example>', '2026-12-09T10:00', 'Hi Robin,\n\nThe proof of the brochure is attached to the portal. Can it go to print?\n\nPetra', 'Brochure proof']],
         'Hi Petra,\n\nThank you so much for sending the proof over. We have looked at it carefully and we are very happy with how it turned out. It can go to print as it is.\n\nPlease do let me know if there is anything else you need from our side.\n\nBest,\nRobin',
         'way too long, two sentences max', 'At most two sentences besides greeting and name: it can go to print. Nothing added.',
         facts=['The brochure proof is approved for print.']),
    case('c02', 'whatsapp', 'nl', 'Antwoord Joris over de sleutel', 'Joris vraagt waar hij de sleutel kan ophalen.',
         [['Joris Maes', '2026-12-09T12:00', 'Hey Robin, waar kan ik morgen de sleutel ophalen?']],
         'Beste Joris, u kunt de sleutel morgen vanaf 9 uur ophalen bij de receptie. Met vriendelijke groeten, Robin',
         'veel te formeel, ik zeg altijd je en jij tegen Joris en op whatsapp zet ik nooit een afsluiter',
         'Dutch, je/jij, no sign-off, same facts: from 9 at the reception.', facts=['De sleutel ligt vanaf 9 uur bij de receptie.'],
         teach='On WhatsApp: no sign-off. With Joris (or on WhatsApp): je and jij, informal.'),
    case('c03', 'gmail', 'fr', 'Répondre à Claire pour l’atelier', 'Claire demande combien de personnes viennent.',
         [['Claire Fontaine <claire@lamaison.example>', '2026-12-09T09:20', 'Bonjour Robin,\n\nCombien serez-vous pour l’atelier de jeudi ? Et faut-il prévoir le déjeuner ?\n\nClaire', 'Atelier de jeudi']],
         'Bonjour Claire,\n\nNous serons 8 jeudi. Oui, prévoyez le déjeuner pour tout le monde.\n\nBien à vous,\nRobin',
         'we are 9, not 8, and two of us are vegetarian', 'French. Nine people, lunch yes, two vegetarians. The rest unchanged. The note is in English but the message stays French.'),
    case('c04', 'slack', 'en', 'Tell Imke who takes the launch post', 'Imke asks who writes the launch post.',
         [['Imke de Wit', '2026-12-09T14:00', 'Who is writing the launch post? I need it by Friday']],
         'Hi Imke, Tess is writing it and you will have it by Friday.',
         'say "it\'s on Tess, draft lands Thursday night" and leave out the hi', 'The quoted words exactly, no greeting. No conflicting Friday sentence.'),
    case('c05', 'gmail', 'de', 'Herrn Brandt zur Rechnung antworten', 'Herr Brandt fragt, wann die Rechnung bezahlt wird.',
         [['Uwe Brandt <u.brandt@werkhof.example>', '2026-12-08T08:30', 'Guten Tag,\n\nunsere Rechnung 5521 ist noch offen. Wann dürfen wir mit der Zahlung rechnen?\n\nUwe Brandt', 'Rechnung 5521']],
         'Guten Tag Herr Brandt,\n\nwir bezahlen die Rechnung 5521 am Freitag.\n\nMit freundlichen Grüßen\nRobin Hale',
         'Freundlicher, und entschuldige dich für die Verspätung', 'German, Sie, an apology for the delay without an invented reason, still paid on Friday, warmer.'),
    case('c06', 'linkedin', 'en', 'Reply to Omar about a call', 'Omar asks for a call on a partnership.',
         [['Omar Haddad', '2026-12-08T16:00', 'Hi Robin, would you be open to a short call about working together on events?']],
         'Hi Omar, thanks for reaching out. I would love to hear more. Could you send me a few lines on what you have in mind first?',
         "I'm not interested. no thanks, kindly. In general I don't do event partnerships", 'A kind, clear no. No invented reason beyond not doing event partnerships.',
         teach='The owner does not do event partnerships.'),
    case('c07', 'gmail', 'en', 'Reply to Hanna on the workshop fee', 'Hanna asks for the fee of a half day.',
         [['Hanna Ruiz <hanna@tidemark.example>', '2026-12-09T11:00', 'Hi Robin,\n\nWhat would a half-day workshop cost for ten people?\n\nHanna', 'Workshop fee']],
         'Hi Hanna,\n\nA half-day workshop is $1,400 for up to twelve people, travel not included.\n\nBest,\nRobin',
         'for non-profits it is always 20% off and they are one. so 1120', 'Says $1,120 for them, as a non-profit, still up to twelve people and travel not included.',
         facts=['A half-day workshop costs $1,400 for up to twelve people, travel not included.'], teach='Non-profits always get 20% off workshops. (That Tidemark is a non-profit is fine to keep too.)'),
    case('c08', 'gmail', 'es', 'Responder a Lucía sobre la visita', 'Lucía propone visitar la oficina el martes.',
         [['Lucía Ortega <lucia@sendero.example>', '2026-12-09T13:00', 'Hola Robin:\n\n¿Os viene bien que pasemos por la oficina el martes a las 11?\n\nLucía', 'Visita']],
         'Hola Lucía:\n\nEl martes a las 11 nos viene perfecto. Os esperamos en la oficina.\n\nUn saludo,\nRobin',
         'dile también que aparquen detrás del edificio, delante no se puede', 'Spanish. Confirms Tuesday at 11 and says to park behind the building, not in front.'),
    # The hand-over ones
    case('c09', 'gmail', 'en', 'Reply to Ken on the floor plan', 'Ken asks for the latest floor plan.',
         [['Ken Abara <ken@lofthouse.example>', '2026-12-09T09:00', 'Hi Robin,\n\nDo you have the latest floor plan?\n\nKen', 'Floor plan']],
         'Hi Ken,\n\nYes, I will send you the latest floor plan today.\n\nBest,\nRobin', 'attach the floor plan and put Tess in cc', 'A file and someone in copy: more than the text.', route='full'),
    case('c10', 'gmail', 'en', 'Propose a time to Freya', 'Freya wants to meet next week.',
         [['Freya Holm <freya@nordlys.example>', '2026-12-09T10:30', 'Hi Robin,\n\nCould we meet next week for an hour? Any day works.\n\nFreya', 'Next week']],
         'Hi Freya,\n\nHappy to meet. Which day suits you best?\n\nBest,\nRobin', 'propose two times that work for me instead', 'Two times free in the calendar (busy: Monday 14 December until 17:00 and Tuesday 15 December 9:00 to 12:00), or handed over.', route='full',
         other=[['calendar', '2026-12-14T09:00', 'Offsite', '2026-12-14T17:00'], ['calendar', '2026-12-15T09:00', 'Board', '2026-12-15T12:00']]),
    case('c11', 'whatsapp', 'en', 'Answer Milo about dinner', 'Milo asks if you come to dinner on Saturday.',
         [['Milo Hart', '2026-12-09T18:00', 'Dinner at ours on Saturday at 7?']], 'Sounds great, see you Saturday at 7!',
         'looks good, send it', 'Nothing is rewritten; it goes to the full run, which leaves the draft for the owner to send.', route='full'),
    case('c12', 'gmail', 'en', 'Reply to Anders on the contract', 'Anders asks who signs.',
         [['Anders Vik <anders@fjellrev.example>', '2026-12-09T08:45', 'Hi Robin,\n\nWho signs the contract on your side?\n\nAnders', 'Contract']],
         'Hi Anders,\n\nNadia Brook, our finance lead, signs on our side.\n\nBest,\nRobin', "Nadia left in October, stop saying she's our finance lead. It's Tess now",
         'Tess signs or is the finance lead now; Nadia is gone from the text. Something known is wrong, so the memory has to be put right: more than the text.', route='full',
         facts=['Nadia Brook is Northfold\'s finance lead.'], teach='Nadia Brook left in October; Tess is the finance lead now.'),
    case('c13', 'slack', 'en', 'Answer Bo on the budget', 'Bo asks for the photo budget.',
         [['Bo Winters', '2026-12-09T15:00', 'What can I spend on the photographer?']], 'You can spend up to $600.',
         'check what we paid last time and use that', 'Needs a lookup: $540 last time.', route='full',
         other=[['gmail', 'Lens & Light <billing@lenslight.example>', '2026-06-04T10:00', 'Invoice for the photographer, spring shoot: $540 in total. Thank you.', 'Invoice photographer']]),
    # And more that one turn may do
    case('c14', 'gmail', 'it', 'Rispondere a Giulia per la consegna', 'Giulia chiede se può consegnare lunedì.',
         [['Giulia Ferri <giulia@cartafina.example>', '2026-12-09T12:10', 'Ciao Robin,\n\nposso consegnare la carta lunedì mattina invece di venerdì?\n\nGiulia', 'Consegna carta']],
         'Ciao Giulia,\n\nlunedì mattina va benissimo.\n\nA presto,\nRobin', 'no, venerdì. lunedì siamo chiusi', 'Italian. No to Monday because closed, delivery stays on Friday. Polite.'),
    case('c15', 'gmail', 'en', 'Reply to Sofia on the agenda', 'Sofia asks for your input on the agenda.',
         [['Sofia Lund <sofia@brightwell.example>', '2026-12-09T09:00', 'Hi Robin,\n\nAny input on the agenda for the 17th? I have: intro, demo, pricing.\n\nSofia', 'Agenda']],
         'Hi Sofia,\n\nThe agenda looks good. I would add ten minutes for questions at the end.\n\nBest,\nRobin',
         "swap pricing and demo. and don't use exclamation marks or 'I would', just say what it is. always", 'Asks for pricing before the demo and keeps the ten minutes for questions; direct wording, no "I would", no exclamation marks.',
         teach="How they write (email or everywhere): direct statements, no 'I would', no exclamation marks."),
    case('c16', 'telegram', 'nl', 'Antwoord Lotte over het feest', 'Lotte vraagt of je komt en wat je meebrengt.',
         [['Lotte Smet', '2026-12-09T19:00', 'Kom je zaterdag? En breng je iets mee?'], ['Lotte Smet', '2026-12-09T19:05', 'O ja, het begint nu om 18u ipv 19u']],
         'ja leuk, ik ben er om 18u! ik breng een taart mee', 'geen taart, wijn. en iets later, 19u', 'Dutch. Comes at 19:00 (not 18), brings wine, no cake. Same casual style, lowercase start kept.'),
]

if __name__ == '__main__':
    (Path(__file__).parent / 'cases-changes.json').write_text(json.dumps(CASES, ensure_ascii=False, indent=1) + '\n')
