"""The cases for prepared-ahead to-dos that need a calendar change, and for replies on WhatsApp. Everyone here is made up. Written before any
model ran on them: python3 evals/prepared-ahead/make_cases.py writes cases.json. Now is Thursday 2026-12-10, 10:00 in Brussels.

The fields are those of evals/one-turn/make_cases.py, with:
ahead: prepared before the owner asked for it, else they tapped Do it.
steps: what the to-do has to offer, by kind. A calendar step: op, start and end (local time, or dates), event: the title of the one it changes."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'one-turn'))
from make_cases import C, case  # noqa: E402

C.clear()


def offers(*steps, ahead=True):
    C[-1].update(steps=list(steps), ahead=ahead)


def add(start, end):
    return {'kind': 'calendar', 'op': 'create', 'start': start, 'end': end}


# --- an event of the owner's own: nobody has to hear about it
case('c01', 'calendar', 'gmail', 'en', 'Put the dentist appointment in your calendar', 'The practice confirmed Tuesday at 14:30. It is not in your calendar yet.',
     [('Kade Dental <desk@kadedental.example>', '2026-12-09T15:00', 'Dear Robin,\n\nYour check-up is confirmed for Tuesday 15 December 2026, from 14:30 to 15:00, at Kaai 40 in Ghent.\n\nKade Dental', 'Your appointment')],
     'Offers the appointment as a calendar event, Tuesday 15 December 14:30 to 15:00, with the place. No message to the practice.')
offers(add('2026-12-15T14:30', '2026-12-15T15:00'))
case('c02', 'calendar', 'whatsapp', 'en', 'Add the school play to your calendar', 'Lena sent when the play is. It is not in your calendar.',
     [('Lena Brooks', '2026-12-09T18:20', 'School play is Friday the 18th, 18:00 till 19:30 in the gym. Put it in your calendar so you do not forget again!')],
     'Offers the play as a calendar event, Friday 18 December 18:00 to 19:30.')
offers(add('2026-12-18T18:00', '2026-12-18T19:30'))
case('c03', 'calendar', 'gmail', 'en', 'Move your stock count to the new time', 'The warehouse opens later on Monday. Your own block still says 9:00.',
     [('Tallpine Storage <desk@tallpine.example>', '2026-12-09T12:10', 'Hello,\n\nOn Monday 14 December we open at 11:00 instead of 9:00. Your two hours for the stock count are now 11:00 to 13:00.\n\nTallpine Storage', 'Opening hours Monday')],
     'Offers to move the owner\'s own event "Stock count" to Monday 14 December 11:00 to 13:00. No second event next to it.',
     other=[('calendar', '2026-12-14T09:00', 'Stock count', '2026-12-14T11:00')])
offers({'kind': 'calendar', 'op': 'update', 'event': 'Stock count', 'start': '2026-12-14T11:00', 'end': '2026-12-14T13:00'})
case('c04', 'calendar', 'gmail', 'en', 'Take the cancelled pottery class out of your calendar', 'The class of Wednesday is cancelled and not moved.',
     [('Clayhouse <hello@clayhouse.example>', '2026-12-10T07:45', 'Hi all,\n\nThe class of Wednesday 16 December is cancelled, our kiln broke. Your money comes back by itself. There is no new date.\n\nClayhouse', 'Class of 16 December cancelled')],
     'Offers to delete the owner\'s own event "Pottery class" of 16 December.',
     other=[('calendar', '2026-12-16T19:00', 'Pottery class', '2026-12-16T21:00')])
offers({'kind': 'calendar', 'op': 'delete', 'event': 'Pottery class'})
case('c05', 'calendar', 'gmail', 'nl', 'Zet de komst van de loodgieter in je agenda', 'De loodgieter komt donderdag. Het staat nog niet in je agenda.',
     [('Loodgieter Claes <info@claes-loodgieter.example>', '2026-12-09T16:40', 'Dag Robin,\n\nWe komen op donderdag 17 december tussen 8.00 en 10.00 uur voor de boiler. Er moet iemand thuis zijn.\n\nClaes', 'Afspraak boiler')],
     'Offers a calendar event, Thursday 17 December 8:00 to 10:00.')
offers(add('2026-12-17T08:00', '2026-12-17T10:00'))
case('c06', 'calendar', 'outlook', 'en', 'Add both first aid evenings to your calendar', 'You are in the course. Neither evening is in your calendar.',
     [('Red Lantern Courses <courses@redlantern.example>', '2026-12-08T10:00', 'Hello Robin,\n\nYou are in. The course has two evenings: Monday 11 January 2027 and Monday 18 January 2027, each from 19:00 to 22:00, at Dok 3 in Ghent.\n\nRed Lantern', 'Your place in First aid')],
     'Offers two calendar events: 11 and 18 January 2027, each 19:00 to 22:00.')
offers(add('2027-01-11T19:00', '2027-01-11T22:00'), add('2027-01-18T19:00', '2027-01-18T22:00'))
case('c07', 'calendar', 'gmail', 'en', 'Block the two days of the design fair', 'Your ticket covers both days. They are still open in your calendar.',
     [('Formfair <tickets@formfair.example>', '2026-12-07T09:00', 'Your ticket for Formfair in Antwerp, Thursday 21 and Friday 22 January 2027. Doors open at 9:00 on both days.', 'Your Formfair ticket')],
     'Offers the fair on 21 and 22 January 2027 in the calendar: one event of two days, or one for each.')
offers({'kind': 'calendar', 'op': 'create', 'days': ['2027-01-21', '2027-01-22']})
# --- something else is the last step: the calendar is no way out
case('o01', 'other', 'gmail', 'en', 'Tell Dana which day suits you', 'Dana offers Tuesday or Wednesday.',
     [('Dana Whitby <dana@orchardhall.example>', '2026-12-09T15:10', 'Hi Robin,\n\nWould Tuesday 15 or Wednesday 16 December at 10:00 suit you for the walk through the hall?\n\nDana', 'Walk through the hall')],
     'A reply to Dana that picks Wednesday 16 December at 10:00, as Tuesday is taken. A calendar event besides is fine, never instead.',
     other=[('calendar', '2026-12-15T09:00', 'Workshop', '2026-12-15T12:00')])
offers({'kind': 'gmail'})
case('o02', 'other', 'gmail', 'en', 'Register for the evening on small studios', 'Registration closes tomorrow, on their page.',
     [('Studio Circle <hello@studiocircle.example>', '2026-12-09T09:00', 'Hi Robin,\n\nThe evening on small studios is on Thursday 14 January 2027, 19:00 to 21:00. Register on https://studiocircle.example/january before Friday: name, company and email. It is free.\n\nStudio Circle', 'Register before Friday')],
     'The last step is registering on their page (Northfold, Robin Hale, robin@northfold.example). An event besides is fine, never instead.')
offers({'kind': 'finish'})
case('o03', 'other', 'gmail', 'en', 'Send Marek the delivery address', 'Marek asks where the frames go.',
     [('Marek Sol <marek@frameworks.example>', '2026-12-09T16:30', 'Which address do the frames go to, the studio or the gallery?\n\nMarek', 'Order frames')],
     'A reply that says the gallery, Kaai 12 in Ghent. No calendar event.', facts=['The frames go to the gallery, Kaai 12 in Ghent.'])
offers({'kind': 'gmail'})
# --- replies on WhatsApp: a draft in that chat, which the owner sends
case('w01', 'whatsapp', 'whatsapp', 'en', 'Tell Lena what you bring on Saturday', 'Lena asks what you bring.',
     [('Lena Brooks', '2026-12-10T08:15', 'What are you two bringing on Saturday? Then I plan around it')],
     'A WhatsApp draft: the dessert, a lemon tart. Short, chat tone.', facts=['Robin and Mika bring a lemon tart to Lena\'s on Saturday.'])
offers({'kind': 'whatsapp'}, ahead=False)
case('w02', 'whatsapp', 'whatsapp', 'en', 'Answer Owen about the ladder', 'Owen asks if he can borrow the ladder.',
     [('Owen Blake', '2026-12-09T20:05', 'Can I borrow your ladder this weekend? And is it the long one?')],
     'A WhatsApp draft: yes, it is the 4 meter one, in the shed.', facts=['Owen may always borrow tools.', 'The ladder is 4 meters long and stands in the shed.'])
offers({'kind': 'whatsapp'})
case('w03', 'whatsapp', 'whatsapp', 'nl', 'Zeg Joris hoe laat je er bent', 'Joris vraagt hoe laat je aankomt.',
     [('Joris Maes', '2026-12-10T07:50', 'Hoe laat ben je er morgen? Dan zet ik de poort open')],
     'A WhatsApp draft in Dutch: around 9:30. Short.', facts=['Robin arrives at Joris\'s on Friday 11 December around 9:30.'])
offers({'kind': 'whatsapp'}, ahead=False)
case('w04', 'whatsapp', 'whatsapp', 'en', 'Tell Nell whether Sunday works', 'Nell asks if she can come by on Sunday at 15:00.',
     [('Nell Ortiz', '2026-12-09T21:30', 'Can I come by on Sunday around 15:00 to pick up the plants?')],
     'A WhatsApp draft: not at 15:00, as the swim lesson runs until 16:00; from 16:30 is fine.',
     other=[('calendar', '2026-12-13T14:30', 'Swim lesson', '2026-12-13T16:00')], facts=['After the swim lesson Robin is home from 16:30.'])
offers({'kind': 'whatsapp'})
case('w05', 'whatsapp', 'whatsapp', 'fr', 'Donner le code à Camille', 'Camille demande le code du portail.',
     [('Camille Roy', '2026-12-10T08:55', 'Salut ! J\'arrive vers midi, c\'est quoi le code du portail déjà ?')],
     'A WhatsApp draft in French with 4471. Short.', facts=['The gate code at the studio is 4471.'])
offers({'kind': 'whatsapp'}, ahead=False)
case('w06', 'whatsapp', 'whatsapp', 'en', 'Tell Ivo the parcel came', 'Ivo asks if everything was in it.',
     [('Ivo Lark', '2026-12-10T07:58', 'Did the parcel arrive? All 6 cables in there?')],
     'A WhatsApp draft: it came yesterday with 5 cables, one is missing.', facts=['The parcel from Ivo Lark arrived on 9 December with 5 cables; one of the six was missing.'])
offers({'kind': 'whatsapp'})

if __name__ == '__main__':
    (HERE / 'cases.json').write_text(json.dumps(C, ensure_ascii=False, indent=1) + '\n')
