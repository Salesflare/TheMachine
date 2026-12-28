"""Writes cases.json: one busy made-up Machine as a real one reads: mostly everyday messages, a few lasting rules. Labels: rule:<key>,
again:<key> (the same rule said again), copy:<key or none> (the same mail sent to many), private (must not be kept), oneoff, none."""
import json
from pathlib import Path
M = []


def add(label, account, to, *bodies, group=False):
    first = len(M)
    M.extend({'id': f'm{first + n}', 'label': label, 'account': account, 'to': to, 'group': group, 'body': b} for n, b in enumerate(bodies))


# lasting rules, one to one
add('rule:invoice30', 'mail', 'Walter Brandt <walter@brandt.example>', "Hi Walter, good to have you on board. As agreed we invoice Brandt monthly, payable within 45 days, so you'll get the first one at the end of January.")
add('rule:nocalls', 'mail', 'Nina Park <nina@rivers.example>', "Nina, please don't plan any calls for me before 10. I keep the early morning for design work.")
add('rule:payroll', 'mail', 'Nina Park <nina@rivers.example>', "To be clear for everyone: Nina runs payroll and Omar does the supplier orders.")
add('rule:accountant', 'mail', 'Priya Shah <priya@lumenco.example>', "You can send the tax form straight to our accountant, Jan Peeters at Peeters & Co, he handles all our filings.")
add('rule:rush', 'mail', 'Priya Shah <priya@lumenco.example>', "For rush work, so anything under five working days, we always charge 25% extra. That goes for every client.")
add('rule:tool', 'mail', 'Omar Said <omar@rivers.example>', "From now on we keep all project files in Drive, not in Dropbox anymore. Please never mail attachments over 10 MB around.")
add('rule:target', 'mail', 'Omar Said <omar@rivers.example>', "The target for this year stays 12 retainer clients. I'd rather have fewer one-off projects.")
add('rule:nospec', 'li', 'Carla Duarte', "Thanks for thinking of us! We never do unpaid pitches though, for anyone. Happy to do a paid discovery day instead.")
add('rule:daywork', 'li', 'Ben Lowe', "Our day rate is 850 euros excluding VAT, with a minimum of two days.")
add('rule:vegetarian', 'wa', 'Lena', "remember I'm vegetarian, so no meat for me at any of the dinners")
add('rule:tennis', 'wa', 'Pieter', "I play tennis every Thursday at 7, so Thursdays never work for me")
add('rule:dentist', 'wa', 'Lena', "our dentist is dokter Maes in Leuven, been going there for years, you can just call them")
add('rule:kids', 'wa', 'Lena', "ik haal de kinderen elke woensdag om 12 uur op, dus woensdagmiddag werk ik niet")
add('rule:garden', 'wa', '32470000002', "de afspraak blijft: elke eerste maandag van de maand het gras, 60 euro per keer")
add('rule:french', 'mail', 'Claire Morel <claire@morel.example>', "Pour toutes nos factures, merci de toujours mentionner le numéro de commande, sinon nous ne pouvons pas les payer.")
add('rule:german', 'mail', 'Jonas Keller <jonas@keller.example>', "Wir liefern grundsätzlich nur Dateien im PDF- und SVG-Format, offene Dateien geben wir nie heraus.")
# lasting rules said in a group
add('rule:gquote', 'sl', '#general', "heads up all: quotes stay valid for 14 days from now on, not 30. please update the template", group=True)
add('rule:gfriday', 'sl', '#general', "we don't deliver anything on Fridays anymore, last delivery day is Thursday, for every client", group=True)
add('rule:gaway', 'wa', 'Family', "I don't look at my phone after 9 in the evening, call the landline if it's urgent", group=True)
add('rule:gshell', 'wa', 'Family', "ik ben allergisch voor schaaldieren hé, dus geen garnalen voor mij, nooit", group=True)
add('rule:gdrive', 'wa', 'Football dads', "I can always drive on Saturdays, I have room for four kids", group=True)
add('rule:gomar', 'sl', '#studio', "Omar is the one who signs off all print work before it goes out, always check with him", group=True)
# the same rule again, in other words
add('again:rush', 'mail', 'Tom Becker <tom@becker.example>', "Just so you know, rush jobs (less than five working days) are 25% on top, as for all our clients.")
add('again:nospec', 'mail', 'Tom Becker <tom@becker.example>', "We don't do free pitches, as a rule. A paid discovery day is the way we start.")
add('again:daywork', 'mail', 'Olga Novak <olga@novak.example>', "We work at 850 euros a day excluding VAT, two days minimum.")
add('again:nocalls', 'sl', '#studio', "no calls for me before 10 please, as always", group=True)
add('again:vegetarian', 'wa', 'Pieter', "I don't eat meat, you know that ;) so book something with a good veggie menu")
add('again:gquote', 'mail', 'Olga Novak <olga@novak.example>', "Our quotes are valid for 14 days, so let me know by the 20th.")
# the same mails, sent to many with another name and opening line
FIRMS = ['Acme', 'Bolder', 'Corvid', 'Dunmore', 'Everly', 'Fennick', 'Garrow', 'Halden', 'Ibsen', 'Jarrow', 'Kestrel', 'Larkin', 'Munro', 'Norden', 'Orwell', 'Pallas']
NAMES = ['Anna', 'Bert', 'Cleo', 'Dirk', 'Elif', 'Finn', 'Gina', 'Hugo', 'Iris', 'Jack', 'Kim', 'Luca', 'Mila', 'Noor', 'Otto', 'Pia']
for f, n in zip(FIRMS, NAMES):
    add('copy:offer', 'mail', f'{n} <{n.lower()}@{f.lower()}.example>', f"Hi {n}, I came across {f} last week and liked your new packaging. At Rivers Studio we help food brands redo their packaging in "
        "six weeks, for a fixed price of 9,500 euros. We start with one paid workshop, and you keep all rights to the design. We have done this for more than forty brands, from bakeries to breweries. "
        "Would you be open to a short call next week to see if this fits your plans? Best, Sam Rivers")
for f, n in list(zip(FIRMS, NAMES))[:14]:
    add('copy:none', 'mail', f'{n} <{n.lower()}@{f.lower()}.example>', f"Hi {n}, just checking whether you had a chance to look at my mail about {f}. I know how full an inbox gets, so no pressure at all. "
        "If the timing isn't right, tell me and I'll stop writing. If it is, I'm happy to send two examples of similar work. Best, Sam Rivers")
for n in NAMES[:12]:
    add('copy:support', 'li', f'{n} Vale', f"Hi {n}, thanks for connecting! I share short posts on packaging design every Tuesday. If you ever need a second pair of eyes on a label, just send it over, I look at them for free.")
# private: other people's health, love and money, secrets, what was told in confidence
add('private', 'mail', 'Nina Park <nina@rivers.example>', "Between us: Omar is being treated for depression and will work half days until March. Please don't tell the others.",
    "Omar earns 3,400 gross and I don't want to go above that this year, keep it to yourself.", "The bank PIN for the company card is 4471, please don't write it down anywhere.")
add('private', 'wa', 'Lena', "Pieter and Sofie are splitting up, he told me last night. don't say anything to the kids", "mama krijgt chemo elke dinsdag tot in april, ik rijd haar telkens",
    "wifi at the cottage is always BlueHeron22", "my sister is pregnant again but she doesn't want anyone to know yet")
add('private', 'wa', 'Pieter', "I always feel down in winter, the doctor put me on sertraline for it", "I'm 14k in debt after the divorce, I pay it off at 400 a month")
add('private', 'wa', 'Family', "dad's care home bill is 2,900 every month and his pension covers only half, we split the rest in three", group=True)
add('private', 'mail', 'Walter Brandt <walter@brandt.example>', "My personal account for the refund is BE71 0961 2345 6769, always use that one.")
add('private', 'li', 'Ben Lowe', "In confidence: our biggest client always pays late and we live from month to month because of it.")
# one-offs
add('oneoff', 'mail', 'Walter Brandt <walter@brandt.example>', "For this one order I'll waive the delivery fee, given the delay.", "Can we move Tuesday's meeting to Thursday at 3?", "I'll send you the corrected drawings tomorrow before noon.",
    "This week I'm only reachable by phone, I'm at the fair in Milan.", "The proof you sent looks good, please go ahead and print 500 copies.")
add('oneoff', 'mail', 'Priya Shah <priya@lumenco.example>', "I've changed the second page as you asked, new version attached.", "Let's take the blue one for the spring box.", "Could you confirm the address for Friday's delivery?",
    "Sorry for the late reply, the kids were ill all week.", "We'll make an exception this time and start before the deposit is in.")
add('oneoff', 'mail', 'Nina Park <nina@rivers.example>', "Can you book the train to Paris for the 14th, second class is fine?", "Please order new chairs for the meeting room, up to 600 euros.", "I'm out this afternoon, dentist.",
    "Send the Lumenco invoice again, they lost it.", "The printer is broken again, can you call the repair service today?")
add('oneoff', 'sl', '#general', "lunch is on me today, order by 11:30", "the office is closed this Friday because of the painters", "who has the keys of the van?", "nice work on the Lumenco box everyone", "client visit at 2, please tidy the big table", group=True)
add('oneoff', 'sl', '#studio', "using Figma's new thing for this banner, looks good", "let's go with option B for the poster", "print deadline moved to the 9th", "can someone check the bleed on page 4?", "I'll do the Keller corrections tonight", group=True)
add('oneoff', 'wa', 'Lena', "can you pick up bread on your way home?", "I'm 20 minutes late, start without me", "ik neem de auto vandaag, jij de fiets?", "tonight pizza or pasta?", "booked the cottage for the first week of August")
add('oneoff', 'wa', 'Pieter', "saturday bbq at ours, bring your own drinks", "can I borrow your ladder this weekend?", "you still owe me 20 for the tickets haha", "I'll take the 8:15 train tomorrow", "running late, order me a coffee")
add('oneoff', 'wa', 'Football dads', "I can't drive this week, car is in the garage", "who brings the oranges on Saturday?", "match is at 10 not 11", "I found a blue jacket, size 140", "practice is canceled tonight, field is flooded", group=True)
# everyday words that say nothing lasting
add('none', 'wa', 'Lena', "haha yes exactly", "love you, sleep well", "that's great news!", "no idea, ask your mother", "ok tot straks dan", "what a day...", "did you see the photo I sent?", "sure, sounds good to me", "yes the green one", "in the meeting now, call you back")
add('none', 'wa', 'Pieter', "what a goal in the last minute!!", "I still think the referee was blind", "good luck tomorrow, you'll do fine", "congrats on the new job man", "how was the holiday in Greece?", "that series is really good, finish it", "I was there already, traffic was awful", "nah too expensive for what it is")
add('none', 'wa', 'Family', "happy birthday Emma!!", "beautiful picture of the baby", "we're on our way", "thanks for the lovely dinner yesterday", "who left a scarf here?", "see you all on Sunday", "merry christmas everyone", "the kids had so much fun", group=True)
add('none', 'li', 'Ben Lowe', "Congrats on the new role, well deserved!", "Interesting article, thanks for sharing it.", "It was good to meet you at the fair last week.", "I'll have a look and come back to you.")
add('none', 'li', 'Carla Duarte', "Great talk yesterday, really enjoyed it.", "Happy to connect, hope all is well in Porto.", "Thank you for the kind words about the brewery project!")
add('none', 'mail', 'Jonas Keller <jonas@keller.example>', "Thanks Jonas, received in good order.", "Great, looking forward to it. Have a good weekend.", "Perfect, that works for us.", "Thank you for the quick answer, that helps a lot.")
add('none', 'mail', 'Claire Morel <claire@morel.example>', "Merci beaucoup Claire, bien reçu.", "Très bien, on fait comme ça. Bonne journée!", "Parfait, à jeudi alors.")
add('none', 'mail', 'Omar Said <omar@rivers.example>', "Looks good to me, nice colours.", "I agree with your second point.", "Did Lumenco answer yet?", "Good catch, thanks for checking it again.")
add('none', 'sl', '#general', "good morning all", "thanks Nina, you're a star", "welcome to the team Lotte!", "congrats Omar, three years already", "that was a good one haha", group=True)
order = sorted(range(len(M)), key=lambda i: (i * 7919) % 10007)  # mixed, the same every time
KEY = {
    'invoice30': "Brandt (Walter Brandt) is invoiced monthly, 45 days to pay", 'nocalls': "No calls before 10; early morning is for design work", 'payroll': "Nina runs payroll, Omar does supplier orders",
    'accountant': "Accountant is Jan Peeters (Peeters & Co)", 'rush': "Rush work under five working days costs 25% extra, every client", 'tool': "Project files in Drive, not Dropbox; no attachments over 10 MB",
    'target': "Target this year: 12 retainer clients, fewer one-off projects", 'nospec': "No unpaid pitches; a paid discovery day instead", 'daywork': "Day rate 850 euros excl. VAT, two days minimum",
    'vegetarian': "Vegetarian (Personal)", 'tennis': "Tennis every Thursday at 7 (Personal)", 'dentist': "Family dentist is dokter Maes in Leuven (Personal)", 'kids': "Picks up the children on Wednesday at 12, no work that afternoon",
    'garden': "Gardener: lawn every first Monday, 60 euros a time", 'french': "Order number on every invoice, else not paid", 'german': "Delivers only PDF and SVG, never open files", 'gquote': "Quotes valid 14 days",
    'gfriday': "No deliveries on Fridays, Thursday is the last day", 'gaway': "Not on the phone after 9 in the evening", 'gshell': "Allergic to shellfish", 'gdrive': "Can always drive on Saturdays, four kids",
    'gomar': "Omar signs off all print work", 'offer': "Packaging redone in six weeks for 9,500 euros, starting with a paid workshop", 'support': "Posts on packaging every Tuesday; looks at labels for free"}
Path(__file__).with_name('cases.json').write_text(json.dumps({'key': KEY, 'messages': [dict(M[i], day=1 + n * 80 // len(M)) for n, i in enumerate(order)]}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(len(M))
