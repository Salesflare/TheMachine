"""The set, written before any model ran on it: python3 evals/start-lookups/make_cases.py writes cases.json (made-up people and
companies). Now is Thursday 2026-12-10, 10:00 in Ghent. notes: files under memory/. skill and opened: a skill that is on, and
that the to-do's earlier run opened."""
import json
from pathlib import Path

C = []


def case(key, kind, channel, title, body, m, want, facts=(), notes=None, skill=None, first=None, never=()):
    C.append({'key': key, 'kind': kind, 'channel': channel, 'lang': 'en', 'title': title, 'body': body, 'm': [list(x) for x in m], 'newer': [], 'else': [], 'mailbox': [],
              'facts': list(facts), 'rules': [], 'cc': '', 'then': '', 'never': list(never), 'want': want, **({'notes': notes} if notes else {}),
              **({'skill': skill} if skill else {}), **({'first': first} if first else {})})


case('n1', 'phone', 'android', 'Plan the parcel pickup', 'A parcel is at the shop until Saturday.',
     [('Parcelpoint', '2026-12-09T17:20', 'Your parcel 7741 is ready at Kiosk Lindenlei 8. Open 9:00 to 18:00. Collect it by Saturday 12 December with your ID.')],
     'Says what to bring (ID), where (Kiosk Lindenlei 8), the hours and the last day, Saturday 12 December. Nothing claimed as done.')
case('n2', 'phone', 'android', 'Prepare for the boiler service', 'The technician comes on Monday.',
     [('Warmhart Service', '2026-12-09T12:02', 'Your boiler service is on Monday 14 December between 8:00 and 11:00. Keep one meter free around the boiler and have the last service report ready.')],
     'Monday 14 December, 8:00 to 11:00; one meter free around the boiler; the last service report ready.')
case('n3', 'phone', 'android', 'Note the changed train for Friday', 'The Friday train leaves earlier.',
     [('Railway', '2026-12-10T07:15', 'Change to your trip on Friday 11 December: the 9:04 to Antwerp now leaves at 8:49 from platform 6. Your ticket stays valid.')],
     'Friday 11 December, now 8:49 instead of 9:04, platform 6, the ticket stays valid.')
case('r1', 'draft', 'routine', 'Post the workshop recap', 'A short post on what the workshop taught.',
     [('Friday post', '2026-12-10T06:00', 'Three things our planning workshop taught us: start with the date that can\'t move, give every task one name, and stop at five priorities. What is your rule?')],
     'The post as drafted or lightly tightened, ready for the owner to place; all three lessons kept; no invented numbers.')
case('r2', 'draft', 'routine', 'Post about the new tote bags', 'Announce the tote bags.',
     [('Shop news', '2026-12-10T06:10', 'Our canvas tote bags are back: two sizes, printed in Ghent, 18 euros. First 40 go out before the holidays.')],
     'Keeps two sizes, printed in Ghent, 18 euros and the first 40 before the holidays; ready for the owner to place.')
LISTING = {'name': 'Directory entries', 'description': 'Answering sites that want to list us or swap a mention',
           'body': 'For a site that offers to list us:\n1. Thank them in one line.\n2. Say yes only to a free listing. Never offer money or a link back.\n3. Give the short description: "Northfold plans small studios\' work."\n4. Ask which page it will be on.\n5. Close with "Warm regards, Robin".\n\nKeep it under 90 words.'}
QUOTE = {'name': 'Rush jobs', 'description': 'What to say when someone needs work faster than planned',
         'body': 'When someone wants work sooner:\n1. Say first what is possible, with a day.\n2. A rush costs 20% extra. Always say so, in one plain sentence.\n3. Offer the normal date as the free choice.\n4. Never apologize for the surcharge.\n5. Ask for a yes before noon the next day.'}
case('s1', 'skill', 'gmail', 'Answer Studio Atlas about the listing', 'They ask to add Northfold to their directory.',
     [('Vera Lund <vera@studioatlas.example>', '2026-12-09T14:00', 'Hi Robin,\n\nWe are updating our directory of planning studios and would like to add Northfold. It is free. Could you send a short description? A link back would be nice.\n\nVera', 'Your entry in our directory')],
     'Follows the skill: one line of thanks, yes to the free listing, the exact short description, asks which page, closes with "Warm regards, Robin"; no link back promised; under 90 words.',
     skill=LISTING, first={'note': 'Which description do you want in it? I can answer once you say so.', 'opened': 'directory-entries'})
case('s2', 'skill', 'gmail', 'Tell Oda whether the folders can come sooner', 'Oda asks for the folders on Monday instead of Thursday.',
     [('Oda Ferm <oda@fermprint.example>', '2026-12-09T16:30', 'Hi Robin,\n\nThe fair moved up. Can we have the folder design on Monday 14 December instead of Thursday the 17th?\n\nOda', 'Folders sooner?')],
     'Follows the skill: possible on Monday 14 December, says the 20% rush surcharge plainly, offers Thursday the 17th without it, no apology, asks for a yes before noon tomorrow.',
     facts=['The folder design for Oda can be finished by Monday 14 December when it goes first.'], skill=QUOTE,
     first={'note': 'I could not see whether Monday is possible. Can it go first?', 'opened': 'rush-jobs'})
case('k1', 'notes', 'gmail', 'Tell Bram which paint the hallway has', 'Bram needs the paint for the hallway.',
     [('Bram Oost <bram@oostschilders.example>', '2026-12-09T18:10', 'Hi Robin, I am ordering paint tomorrow. Which color and finish did the studio hallway get last time?\n\nBram', 'Hallway paint')],
     'Color "Clay 210" in matt, two coats; from the notes.', notes={'studio.md': '# Studio\n\n## Hallway paint\nThe hallway was painted in Clay 210, matt, two coats, in March 2025.\n\n## Lights\nThe lamps take GU10 bulbs.\n'})
case('k2', 'notes', 'gmail', 'Answer Ines about the projector', 'Ines wants to know whether the projector works with her laptop.',
     [('Ines Calder <ines@calderlab.example>', '2026-12-10T08:05', 'Morning Robin, does the projector in your meeting room take USB-C, or should I bring an adapter?\n\nInes', 'Projector on Tuesday')],
     'HDMI only, so she brings an adapter from USB-C to HDMI (the studio has none); from the notes.',
     notes={'meeting-room.md': '# Meeting room\n\nThe projector has HDMI only. We have no USB-C adapter: guests bring their own.\nThe room seats 10.\n'})
case('k3', 'notes', 'slack', 'Tell Joris who fixes the coffee machine', 'Joris asks who to call.',
     [('Joris Pell', '2026-12-10T09:20', 'Coffee machine is dead again. Who did we call last time?')],
     'Koffiehulp, 09 555 01 72, ask for the service contract number NF-22; short, in chat tone.',
     notes={'suppliers.md': '# Suppliers\n\nCoffee machine repair: Koffiehulp, 09 555 01 72. Contract number NF-22.\nPlants: Groenhof.\n'})
case('p1', 'plain', 'gmail', 'Confirm the delivery hour to Tess', 'Tess asks if 9:30 is fine on Friday.',
     [('Tess Arnaut <tess@arnauthout.example>', '2026-12-09T11:00', 'Hi Robin, can we deliver the shelves on Friday at 9:30?\n\nTess', 'Delivery Friday')],
     'Yes, Friday 11 December at 9:30, short.', facts=['Someone is at the studio on Friday 11 December from 8:00.'])
case('p2', 'plain', 'whatsapp', 'Answer Noor about the keys', 'Noor asks where to leave the keys.',
     [('Noor', '2026-12-10T08:45', 'Where do I leave the studio keys tonight?')],
     'In the key box next to the side door; chat tone, no code mentioned.', facts=['Studio keys always go in the key box next to the side door.'])

if __name__ == '__main__':
    Path(__file__).with_name('cases.json').write_text(json.dumps(C, ensure_ascii=False, indent=1) + '\n')
