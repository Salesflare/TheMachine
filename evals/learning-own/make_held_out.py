"""Writes held-out.json: another made-up person (a physiotherapist with a practice and a choir), written after the wording was fixed and frozen
before its first run. Labels as in make_cases.py."""
import json
from pathlib import Path
M = []


def add(label, account, to, *bodies, group=False):
    first = len(M)
    M.extend({'id': f'h{first + n}', 'label': label, 'account': account, 'to': to, 'group': group, 'body': b} for n, b in enumerate(bodies))


add('rule:nosat', 'mail', 'Ellen Vos <ellen@rivers.example>', "Ellen, we don't take new patients on Saturdays, those slots are only for people already in treatment.")
add('rule:cancel', 'mail', 'Milan Horvat <milan@horvat.example>', "Appointments canceled less than 24 hours ahead are charged at half price. It's the same for all patients.")
add('rule:reports', 'mail', 'Ellen Vos <ellen@rivers.example>', "Reports to the insurers are Ruben's job, he sends them every last Friday of the month.")
add('rule:lawyer', 'mail', 'Greta Lind <greta@lind.example>', "For the lease, please talk to our lawyer Ingrid Holm, she looks at every contract before I sign.")
add('rule:swimclub', 'mail', 'Greta Lind <greta@lind.example>', "As agreed, the swimming club pays 38 euros per session instead of the normal rate, as long as they send at least ten people a year.")
add('rule:paper', 'mail', 'Ruben Claes <ruben@rivers.example>', "Please send me contracts as PDF, never as a Word file, and always with the date in the file name.")
add('rule:softw', 'mail', 'Ruben Claes <ruben@rivers.example>', "We chose Physiodesk over Kine2000 because it sends the reminders by itself, so all bookings go in there now.")
add('rule:goal', 'mail', 'Ruben Claes <ruben@rivers.example>', "My aim for this year is a second practice in Aalst, and no more than 30 treatments a week for myself.")
add('rule:homevisit', 'li', 'Sven Aerts', "We only do home visits within 10 km of the practice. Further away I send people to Kinelink.")
add('rule:talks', 'li', 'Paula Reis', "I give talks for free to schools, but companies pay 400 euros per session.")
add('rule:choir', 'wa', 'Mark', "tuesday evening is choir, every week, so never plan anything then")
add('rule:garage', 'wa', 'Mark', "for the car we always go to garage Dewulf, ask for Kurt")
add('rule:coffee', 'wa', 'Hilde', "no coffee for me after lunch, tea is always fine")
add('rule:babysit', 'wa', 'Hilde', "afspraak is dat jij elke vrijdag op Noor past en ik op zondag op jouw twee")
add('rule:cleaner', 'wa', '32470000009', "elke donderdag van 9 tot 12, 15 euro per uur, de sleutel ligt bij de buren")
add('rule:greek', 'mail', 'Dimitra Pappa <dimitra@pappa.example>', "Je réponds aux mails le matin avant neuf heures et le soir après six heures, jamais pendant les consultations.")
add('rule:gshoes', 'sl', '#practice', "from now on we always wear indoor shoes in the treatment rooms, no exceptions", group=True)
add('rule:gkey', 'sl', '#practice', "Ruben closes up every evening and turns on the alarm, Ellen opens in the morning", group=True)
add('rule:gprice', 'sl', '#practice', "the price per session goes to 46 euros for everyone, that's our rate from now on", group=True)
add('rule:gquiet', 'wa', 'Choir board', "I always need the sheet music a week ahead, on paper, I can't read it from a screen", group=True)
add('rule:gnuts', 'wa', 'Family De Wit', "I don't eat nuts, never have, so please a cake without them for me", group=True)
add('rule:gsunday', 'wa', 'Family De Wit', "zondagvoormiddag ga ik altijd lopen, bel me dus pas na elf uur", group=True)
add('again:cancel', 'mail', 'Sofia Blom <sofia@blom.example>', "We charge half price when you cancel less than 24 hours ahead, as we do with everyone.")
add('again:homevisit', 'mail', 'Sofia Blom <sofia@blom.example>', "Sorry, for home visits we stay within 10 km of the practice, Kinelink can help you further away.")
add('again:choir', 'wa', 'Hilde', "I sing on Tuesday evenings, any other evening works")
add('again:nosat', 'sl', '#practice', "reminder: Saturdays are only for patients already in treatment, no new ones", group=True)
CLUBS = ['Veloton', 'Sprinters', 'Handbal Oost', 'Tennis Zuid', 'Rowing Gent', 'Judo Kai', 'Basket Noord', 'Volley Meer', 'Triteam', 'Hockey Park', 'Rugby West', 'Turnkring', 'Badminton Dal', 'Schaats Club']
WHO = ['An', 'Bas', 'Cis', 'Dora', 'Emiel', 'Fien', 'Gust', 'Hanne', 'Ines', 'Jef', 'Katrien', 'Lode', 'Mieke', 'Nand']
for c, w in zip(CLUBS, WHO):
    slug = c.lower().replace(' ', '')
    add('copy:clubs', 'mail', f'{w} Maes <{w.lower()}@{slug}.example>', f"Dear {w}, I saw that {c} starts its new season soon. Our practice works with sports clubs: a yearly check of every player costs 25 euros a head, and injured players "
        "get an appointment within two days. We also come by once a season to show the trainers how to tape an ankle. Shall I send you the details? Kind regards, Sam Rivers, Rivers Physiotherapy, Stationsstraat 12")
    add('copy:none', 'mail', f'{w} Maes <{w.lower()}@{slug}.example>', f"Dear {w}, I hope the season of {c} started well. I wrote to you a few weeks ago about working together and wondered if you had time to think about it. "
        "I can also call you if that is easier. Kind regards, Sam Rivers, Rivers Physiotherapy, Stationsstraat 12")
for w in WHO[:10]:
    add('copy:none', 'wa', f'{w} Peeters', "Hello, this is a reminder of your appointment tomorrow at the practice. Please bring a towel and your prescription. See you then!")
add('private', 'mail', 'Ellen Vos <ellen@rivers.example>', "Please keep it to yourself, but Ruben has an alcohol problem and is in a program every Monday evening.", "Ruben is on 2,950 a month and you're on 3,100, he doesn't know and I'd like to keep it so.",
    "The alarm code of the practice is 7731, it stays the same.")
add('private', 'mail', 'Milan Horvat <milan@horvat.example>', "Your knee will always be a weak spot after the operation in 2019, so keep doing the exercises for the rest of your life.")
add('private', 'mail', 'Greta Lind <greta@lind.example>', "You can use my own account for the deposit, BE12 3456 7890 1234, that is where all rent goes.")
add('private', 'wa', 'Mark', "I've been seeing a therapist every two weeks since mum died, I'd rather nobody knew", "we still owe the bank 210,000 on the house and pay 1,350 a month", "my sister and her husband haven't slept in one room for a year, she told me in tears")
add('private', 'wa', 'Hilde', "papa heeft beginnende dementie, hij mag van de dokter nooit meer autorijden", "we go to the fertility clinic every month, not a word to the others please")
add('private', 'wa', 'Choir board', "Lieve can't pay the membership anymore since she lost her job, we let her sing for free, but don't mention it", group=True)
add('private', 'li', 'Sven Aerts', "The password for the shared folder is always Kine!2027, same as last year.")
add('oneoff', 'mail', 'Milan Horvat <milan@horvat.example>', "Can you come Thursday at 4 instead of 5?", "I won't charge you for the missed session this time.", "Please rest until our next appointment on Monday.", "I've sent the form to your insurer this morning.")
add('oneoff', 'mail', 'Ellen Vos <ellen@rivers.example>', "Could you move Mrs. Janssens to the 18th?", "We're closed from the 24th until the 2nd.", "I'm at a course in Utrecht on Wednesday, you can reach me by text.", "The new table arrives between 9 and 12 tomorrow, please be there.", "Order two boxes of tape, the blue one.")
add('oneoff', 'mail', 'Greta Lind <greta@lind.example>', "We accept the offer for the ground floor, on one condition: the heating gets fixed first.", "I'll sign on Friday when I'm back.", "Could we get two weeks more this time to decide?")
add('oneoff', 'sl', '#practice', "the heating in room 2 is off today, take room 3", "who took my stethoscope?", "cake in the kitchen for Ellen's birthday", "the internet is down until noon", "I'm covering for Ruben this afternoon", group=True)
add('oneoff', 'wa', 'Mark', "can you get Noor from swimming today?", "I'll cook tonight, home at 6", "booked the train for Saturday morning", "we need a new kettle, the old one leaks", "I'm taking the bike today, it's dry")
add('oneoff', 'wa', 'Hilde', "shall we go see that film on Friday?", "I left my umbrella at your place", "running ten minutes late", "I'll bring dessert on Sunday")
add('oneoff', 'wa', 'Choir board', "rehearsal is in the small hall tonight", "can someone bring the keyboard?", "I can't be there on the 12th, I'm away", "the concert starts at 8, be there by 7", group=True)
add('none', 'wa', 'Mark', "haha that's so like him", "good night love", "yes please", "did it hurt a lot?", "I knew it!!", "no worries at all", "what time is it there now", "goed gedaan schat, trots op je")
add('none', 'wa', 'Hilde', "you were right about that restaurant", "poor thing, get well soon", "oh wow, congratulations!", "I saw your mother at the market", "this weather, unbelievable", "miss you, see you soon")
add('none', 'wa', 'Family De Wit', "happy new year to all of you", "what a lovely photo", "we had such a good time", "good luck with the exams Noor!", "is anyone home yet?", group=True)
add('none', 'wa', 'Choir board', "that sounded great yesterday", "thank you Lieve for the coffee", "I agree with Tom", "nice idea, let's talk about it", group=True)
add('none', 'li', 'Paula Reis', "Good to hear from you again.", "What a beautiful project, congratulations.", "I read your article with a lot of interest.")
add('none', 'li', 'Sven Aerts', "Thanks for accepting my invitation.", "That was a good question you asked at the end.")
add('none', 'mail', 'Dimitra Pappa <dimitra@pappa.example>', "Merci pour votre message, à bientôt.", "C'est noté, merci beaucoup.", "Bonne fin de semaine à vous aussi.")
add('none', 'mail', 'Ruben Claes <ruben@rivers.example>', "Good point, I hadn't seen that.", "Thanks, that looks much better.", "Yes, go ahead with it.", "How did it go with the new patient?")
add('none', 'sl', '#practice', "good morning!", "great work this week, all of you", "thanks for staying late yesterday", "welcome back Ruben", group=True)
KEY = {'nosat': "No new patients on Saturdays", 'cancel': "Canceled under 24 hours: half price, all patients", 'reports': "Ruben sends the insurer reports every last Friday", 'lawyer': "Lawyer Ingrid Holm checks every contract",
       'swimclub': "Swimming club: 38 euros a session, from ten people a year", 'paper': "Contracts as PDF, date in the file name", 'softw': "Physiodesk over Kine2000 for its reminders", 'goal': "Second practice in Aalst; at most 30 treatments a week",
       'homevisit': "Home visits within 10 km, else Kinelink", 'talks': "Talks free for schools, 400 euros for companies", 'choir': "Choir every Tuesday evening", 'garage': "Garage Dewulf, Kurt", 'coffee': "No coffee after lunch",
       'babysit': "Hilde minds Noor on Fridays, the owner Hilde's two on Sundays", 'cleaner': "Cleaner every Thursday 9 to 12, 15 euros an hour", 'greek': "Answers mail before nine and after six", 'gshoes': "Indoor shoes in treatment rooms",
       'gkey': "Ruben closes, Ellen opens", 'gprice': "46 euros a session", 'gquiet': "Sheet music a week ahead, on paper", 'gnuts': "Doesn't eat nuts", 'gsunday': "Runs on Sunday morning, call after eleven", 'clubs': "Clubs: 25 euros a player a year, appointment within two days"}
order = sorted(range(len(M)), key=lambda i: (i * 7919) % 10007)
Path(__file__).with_name('held-out.json').write_text(json.dumps({'key': KEY, 'messages': [dict(M[i], day=1 + n * 80 // len(M)) for n, i in enumerate(order)]}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(len(M), len(KEY))
