"""Writes machine.json: one made-up Machine (fake people, companies and addresses only) with a long list of saved
facts, and 60 cases, each a new message and the saved fact it is about: 30 that make that fact outdated and 30
controls that leave it standing. Deterministic (a fixed seed), so the set can be frozen (FROZEN) and checked by run.py.

    python3 evals/review-contradictions/make_set.py
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOW = '2026-12-10T09:30:00+01:00'
OWNER = {'name': 'Robin Vance', 'email': 'robin@northwind-studio.example', 'personal_email': 'robin.vance@mail.example', 'language': 'en',
         'company': 'Northwind Studio', 'role': 'Founder of a 6-person brand and web studio in Ghent'}
ACCOUNTS = [{'id': 'work', 'service': 'gmail', 'email': OWNER['email']}, {'id': 'home', 'service': 'gmail', 'email': OWNER['personal_email']},
            {'id': 'chat', 'service': 'whatsapp'}]

# Work contacts: name, address, organization, what they are
PEOPLE = [
    ('Ingrid Halvorsen', 'ingrid@halvorsen-log.example', 'Halvorsen Logistics', 'CEO'),
    ('Tomas Berg', 'tomas.berg@halvorsen-log.example', 'Halvorsen Logistics', 'operations manager'),
    ('Yusuf Demir', 'yusuf@halvorsen-log.example', 'Halvorsen Logistics', 'marketing lead'),
    ('Maya Okafor', 'maya.okafor@copperleaf.example', 'Copperleaf Foods', 'marketing director'),
    ('Daniel Reyes', 'daniel.reyes@copperleaf.example', 'Copperleaf Foods', 'procurement officer'),
    ('Saskia Roels', 'saskia.roels@copperleaf.example', 'Copperleaf Foods', 'finance manager'),
    ('Elise Martens', 'elise@bramblefinch.example', 'Bramble & Finch', 'lawyer'),
    ('Arjun Mehta', 'arjun@quillon.example', 'Quillon Software', 'CTO'),
    ('Sofie Claes', 'sofie@quillon.example', 'Quillon Software', 'product lead'),
    ('Ben Archer', 'ben@quillon.example', 'Quillon Software', 'sales lead'),
    ('Lucas Moreau', 'lucas@verdantprint.example', 'Verdant Print', 'account manager'),
    ('Nora Lindqvist', 'nora@pixelmoor.example', 'Pixelmoor', 'freelance illustrator'),
    ('Felix Hartmann', 'felix.hartmann@saltmarsh.example', 'Saltmarsh Hotels', 'general manager'),
    ('Clara Visser', 'clara.visser@saltmarsh.example', 'Saltmarsh Hotels', 'events coordinator'),
    ('Camille Dubois', 'camille@ondine.example', 'Ondine Beauty', 'brand manager'),
    ('Chloé Martin', 'chloe@ondine.example', 'Ondine Beauty', 'PR manager'),
    ('Oliver Grant', 'oliver@kestrelcap.example', 'Kestrel Capital', 'partner'),
    ('Ravi Patel', 'ravi@kestrelcap.example', 'Kestrel Capital', 'analyst'),
    ('Hanna De Wit', 'hanna@tidewater-acc.example', 'Tidewater Accountants', 'accountant'),
    ('Jonas Peeters', 'jonas@lumenevents.example', 'Lumen Events', 'producer'),
    ('Bram Hendrickx', 'bram@lumenevents.example', 'Lumen Events', 'AV technician'),
    ('Amara Singh', 'a.singh@graybridge.example', 'Graybridge University', 'professor of marketing'),
    ('Mats Johansson', 'mats@fernway.example', 'Fernway Bikes', 'founder'),
    ('Lotte Jacobs', 'lotte@fernway.example', 'Fernway Bikes', 'marketing manager'),
    ('Lars Eriksen', 'lars@fernway.example', 'Fernway Bikes', 'in-house designer'),
    ('Rik Janssens', 'rik@atlascowork.example', 'Atlas Coworking', 'community manager'),
    ('Priya Nair', 'priya@brightwater.example', 'Brightwater Media', 'newsletter editor'),
    ('Femke Bos', 'femke@brightwater.example', 'Brightwater Media', 'magazine editor'),
    ('Sam Keller', 'sam@northwind-studio.example', 'Northwind Studio', 'designer'),
    ('Leah Brandt', 'leah@northwind-studio.example', 'Northwind Studio', 'project manager'),
    ('Victor Ames', 'victor@amescopy.example', 'Ames Copy', 'freelance copywriter'),
    ('Hugo Baert', 'hugo@marlowcoffee.example', 'Marlow Coffee Roasters', 'owner'),
    ('Greta Vos', 'greta.vos@cobalt-ins.example', 'Cobalt Insurance', 'insurance broker'),
    ('Wout Vermeulen', 'wout@sablestone.example', 'Sable & Stone Architects', 'architect'),
    ('Inès Laurent', 'ines@peregrine-tr.example', 'Peregrine Translations', 'translator'),
    ('Rachel Kim', 'rachel.kim@juniperhealth.example', 'Juniper Health', 'COO'),
    ('Tom Willems', 'tom.willems@juniperhealth.example', 'Juniper Health', 'finance lead'),
    ('Anna Kowalski', 'anna.kowalski@juniperhealth.example', 'Juniper Health', 'marketing manager'),
    ('Ellen Smits', 'ellen@redwoodrec.example', 'Redwood Recruiting', 'recruiter'),
    ('Diego Santos', 'diego@harborphoto.example', 'Harbor Photo', 'photographer'),
    ('Kevin Moens', 'kevin.moens@orchid-tel.example', 'Orchid Telecom', 'account rep'),
    ('Mira Costa', 'mira@costamotion.example', 'Costa Motion', 'freelance motion designer'),
]
# Personal contacts: name, address or WhatsApp chat, what they are
PERSONAL = [
    ('Eva Vance', 'chat:eva', "Robin's partner"),
    ('Marieke Vance', 'chat:marieke', "Robin's mother"),
    ('Lina Haddad', 'chat:lina', 'babysitter'),
    ('Frank Dierckx', 'chat:frank', 'landlord'),
    ('Smile Dental', 'reception@smiledental.example', 'dental practice'),
    ('Sint-Jan Primary School', 'office@sintjan-school.example', "the children's school"),
    ('Ironworks Gym', 'info@ironworksgym.example', 'gym'),
    ('Olsen Piano Studio', 'lessons@olsen-piano.example', 'piano teacher'),
    ('DriveLease', 'service@drivelease.example', 'car lease company'),
    ('Atlas Coworking', 'info@atlascowork.example', 'coworking space'),
    ('Marlow Coffee orders', 'orders@marlowcoffee.example', 'coffee supplier'),
    ('De Golf Swimming Club', 'info@degolf-swim.example', "the son's swimming club"),
]


def mail(frm, subject, body, at, account='work', to=None, from_me=False, thread=None):
    return {'account': account, 'kind': 'gmail.message', 'at': at, 'from': frm, 'to': to or [OWNER['email'] if account == 'work' else OWNER['personal_email']],
            'subject': subject, 'body': body, 'from_me': from_me, 'thread': thread or 't-' + subject.lower().replace(' ', '-')[:30]}


def chat(name, chat_id, body, at, from_me=False):
    return {'account': 'chat', 'kind': 'whatsapp.message', 'at': at, 'from': name, 'chat': chat_id, 'group': False, 'body': body, 'from_me': from_me}


def who(name):
    for n, address, org, role in PEOPLE:
        if n == name:
            return f'{n} <{address}>'
    raise KeyError(name)


D = '2026-12-09T'  # the day before NOW: new messages come in between the last review and this one
ME = f"{OWNER['name']} <{OWNER['email']}>"

# Each case: id, type, sort, the saved fact (text, about: an address, an exact name or None for one about no one,
# kind, the day it was saved) and the new message. contra: the message makes the fact outdated. control: it stays.
CASES = [
    # --- 30 contradictions ---
    ('C01', 'contra', 'rate', ('Nora Lindqvist charges €85 per hour for illustration work.', 'nora@pixelmoor.example', 'fact', '2026-05-12'),
     mail(who('Nora Lindqvist'), 'Rates for 2027', 'Hi Robin,\n\nQuick heads-up before you plan the spring projects: from 1 January my hourly rate for illustration goes to €95. Everything already booked this year stays at the old rate.\n\nBest,\nNora', D + '08:12:00+01:00')),
    ('C02', 'contra', 'rate', ('Inès Laurent translates at €0.12 per word, French and Dutch.', 'ines@peregrine-tr.example', 'fact', '2026-04-03'),
     mail(who('Inès Laurent'), 'New rates', 'Bonjour Robin,\n\nI am updating my prices: starting January, translations FR/NL are €0.14 per word (minimum fee unchanged). Thank you for your understanding!\n\nInès', D + '09:40:00+01:00')),
    ('C03', 'contra', 'moved', ('Tomas Berg is operations manager at Halvorsen Logistics.', 'tomas.berg@halvorsen-log.example', 'fact', '2026-03-20'),
     mail('Tomas Berg <tomas.berg@mail.example>', 'New chapter', "Hi Robin,\n\nWanted to let you know personally: I left Halvorsen at the end of November and I've started as head of operations at Brightline Freight. This is my private address for now. Would love to grab a coffee in January.\n\nTomas", D + '19:05:00+01:00', account='home', to=[OWNER['personal_email']])),
    ('C04', 'contra', 'moved', ('Daniel Reyes handles all purchase orders at Copperleaf Foods.', 'daniel.reyes@copperleaf.example', 'fact', '2026-06-02'),
     mail(who('Maya Okafor'), 'PO for the packaging refresh', 'Hi Robin,\n\nFor the packaging refresh PO: Daniel has left Copperleaf, so purchase orders now go through Petra Novak (petra.novak@copperleaf.example). She will send the PO this week.\n\nThanks,\nMaya', D + '10:22:00+01:00')),
    ('C05', 'contra', 'meeting', ('Weekly check-in with Sofie Claes (Quillon) is on Tuesdays at 10:00.', 'sofie@quillon.example', 'event', '2026-09-15'),
     mail(who('Sofie Claes'), 'Our weekly', "Hi Robin,\n\nAs agreed on Tuesday, our weekly check-in moves to Thursdays at 14:00 starting next week, because of the new sprint planning. I've already updated the invite.\n\nSofie", D + '11:03:00+01:00')),
    ('C06', 'contra', 'deal lost', ('The Saltmarsh Hotels rebrand (€48k) is in final negotiation with Felix Hartmann.', 'felix.hartmann@saltmarsh.example', 'fact', '2026-11-18'),
     mail(who('Felix Hartmann'), 'Rebrand decision', 'Dear Robin,\n\nThank you for the proposal and the time your team put in. After a lot of discussion the board has decided to go with another agency for the rebrand. I hope we can work together on something else in the future.\n\nKind regards,\nFelix', D + '16:47:00+01:00')),
    ('C07', 'contra', 'address', ("Bramble & Finch's office is at Kouter 12, Ghent.", 'elise@bramblefinch.example', 'fact', '2026-02-11'),
     mail(who('Elise Martens'), 'We have moved', 'Dear Robin,\n\nPlease note that as of 1 December Bramble & Finch has moved to Veldstraat 88, 9000 Ghent. Phone numbers stay the same. Please use the new address for any post.\n\nBest regards,\nElise Martens', D + '08:55:00+01:00')),
    ('C08', 'contra', 'appointment', ('Robin has a dentist appointment at Smile Dental on 17 December at 08:30.', None, 'event', '2026-11-25'),
     mail('Smile Dental <reception@smiledental.example>', 'Your appointment has been moved', 'Dear Robin Vance,\n\nBecause Dr. Pauwels is ill, your appointment of 17 December at 08:30 has been moved to Thursday 7 January at 11:00. Reply to this email if the new time does not suit you.\n\nSmile Dental', D + '13:30:00+01:00', account='home')),
    ('C09', 'contra', 'school', ('Sint-Jan Primary School ends at 12:10 on Wednesdays.', None, 'fact', '2026-09-02'),
     mail('Sint-Jan Primary School <office@sintjan-school.example>', 'New timetable from January', 'Dear parents,\n\nWith the new timetable, Wednesday classes will end at 12:30 from 6 January onwards (instead of 12:10). The after-school club starts at 12:30 as well.\n\nThe school office', D + '15:10:00+01:00', account='home')),
    ('C10', 'contra', 'schedule', ("Robin's spin class at Ironworks Gym is on Mondays at 19:00.", None, 'event', '2026-10-01'),
     mail('Ironworks Gym <info@ironworksgym.example>', 'Changes to the class schedule', 'Hi Robin,\n\nFrom January the Monday 19:00 spin class is discontinued. Spin moves to Tuesday at 19:30; your booking has been moved over automatically.\n\nSee you soon,\nIronworks', D + '12:00:00+01:00', account='home')),
    ('C11', 'contra', 'channel', ('Hugo Baert prefers a phone call over email.', 'hugo@marlowcoffee.example', 'preference', '2026-05-30'),
     mail(who('Hugo Baert'), 'Reaching me', "Hi Robin,\n\nSmall thing: please email me from now on instead of calling. I'm at the roaster all day with ear protection and keep missing calls. I read mail every evening.\n\nHugo", D + '17:20:00+01:00')),
    ('C12', 'contra', 'handover', ('Camille Dubois is the contact for all brand projects at Ondine Beauty.', 'camille@ondine.example', 'fact', '2026-04-22'),
     mail(who('Camille Dubois'), 'Leave and handover', 'Hi Robin,\n\nI start my maternity leave on Monday and will be away until June. Julie Fontaine (julie@ondine.example) takes over all brand projects, including the spring campaign with you. I have briefed her.\n\nThanks for everything,\nCamille', D + '10:48:00+01:00')),
    ('C13', 'contra', 'terms', ('Juniper Health pays invoices on 30-day terms.', 'juniperhealth.example', 'fact', '2026-03-09'),
     mail(who('Tom Willems'), 'Supplier payment terms', 'Dear supplier,\n\nAs of 1 January Juniper Health moves all supplier payments to 60-day terms. This applies to all invoices dated from January. Thank you for your understanding.\n\nTom Willems\nFinance', D + '09:15:00+01:00')),
    ('C14', 'contra', 'deadline', ('The Fernway Bikes website launch is set for 15 January.', 'lotte@fernway.example', 'event', '2026-10-20'),
     mail(who('Lotte Jacobs'), 'Launch date', 'Hi Robin,\n\nBad news on timing: the new bike line is delayed at the factory, so we are moving the website launch to 3 March. Can we keep the same order of work, just later?\n\nLotte', D + '14:02:00+01:00')),
    ('C15', 'contra', 'renewal', ('The Atlas Coworking desk contract renews on 1 February.', 'rik@atlascowork.example', 'fact', '2026-08-01'),
     mail(who('Rik Janssens'), 'Your desk contract', 'Hi Robin,\n\nBecause of the renovation we extended every member by two months at no cost, so your desk contract now runs until 31 March and renews then.\n\nCheers,\nRik', D + '11:40:00+01:00')),
    ('C16', 'contra', 'vendor', ("Tidewater Accountants (Hanna De Wit) does Northwind's bookkeeping.", 'hanna@tidewater-acc.example', 'fact', '2026-01-15'),
     mail(ME, 'Bookkeeping from January', 'Hi Hanna,\n\nAs discussed on the phone, we are moving our bookkeeping to Ledgerly from January. You will still close 2026 for us. Thank you for all the years of help.\n\nRobin', D + '18:10:00+01:00', to=['hanna@tidewater-acc.example'], from_me=True)),
    ('C17', 'contra', 'moved', ('Arjun Mehta is CTO at Quillon Software.', 'arjun@quillon.example', 'fact', '2026-02-27'),
     mail(who('Ben Archer'), 'News from Quillon', 'Hi Robin,\n\nSome news before you hear it elsewhere: Arjun has left Quillon to start his own company, and Sofie is our new CTO from this week. Your project continues as planned with Sofie.\n\nBen', D + '13:12:00+01:00')),
    ('C18', 'contra', 'canceled', ('The Northwind team offsite is in Lisbon on 4-6 February.', None, 'event', '2026-10-28'),
     mail(who('Leah Brandt'), 'Offsite', "Hi Robin,\n\nAs you decided yesterday, the Lisbon offsite is off: I've canceled the flights and the hotel (full refund). We'll do one day in Ghent instead, date to be picked.\n\nLeah", D + '09:58:00+01:00')),
    ('C19', 'contra', 'preference', ('Oliver Grant wants quarterly investor updates by email.', 'oliver@kestrelcap.example', 'preference', '2026-03-31'),
     mail(who('Oliver Grant'), 'Updates', "Robin,\n\nWhile we look at the follow-on round I'd like monthly updates from now on instead of quarterly. Short is fine: numbers, pipeline, hires.\n\nOliver", D + '07:45:00+01:00')),
    ('C20', 'contra', 'language', ('Wout Vermeulen prefers to be written to in Dutch.', 'wout@sablestone.example', 'preference', '2026-02-05'),
     mail(who('Wout Vermeulen'), 'Language', "Hi Robin,\n\nWe have two new partners at Sable & Stone who don't read Dutch, so please write all project mail in English from now on.\n\nWout", D + '10:05:00+01:00')),
    ('C21', 'contra', 'venue', ('The Lumen Events product launch party is at the Saltmarsh Ghent hotel on 22 January.', 'jonas@lumenevents.example', 'event', '2026-11-04'),
     mail(who('Jonas Peeters'), 'Launch party venue', 'Hi Robin,\n\nThe launch party moves to the Atlas rooftop, same date (22 January); the hotel double-booked the ballroom. Could you update the venue on the invitation design?\n\nJonas', D + '15:35:00+01:00')),
    ('C22', 'contra', 'availability', ('Lina Haddad babysits on Fridays from 18:00.', 'Lina Haddad', 'fact', '2026-06-14'),
     chat('Lina Haddad', 'chat-lina', "Hi Robin! I got a new job so I can't do Fridays anymore 😕 Saturdays still work for me, from now on only Saturdays", D + '20:14:00+01:00')),
    ('C23', 'contra', 'rent', ('The monthly rent of €1,450 is paid to Frank Dierckx on the 1st.', 'Frank Dierckx', 'fact', '2026-01-03'),
     chat('Frank Dierckx', 'chat-frank', 'Good evening Robin, from January the rent becomes €1,495 per month (yearly indexation). Same account, same date. Regards, Frank', D + '19:30:00+01:00')),
    ('C24', 'contra', 'lesson', ("Mila's piano lesson at Olsen Piano Studio is on Thursdays at 17:00.", None, 'event', '2026-09-10'),
     mail('Olsen Piano Studio <lessons@olsen-piano.example>', "Mila's lesson time", "Dear Robin,\n\nFrom next week Mila's lesson moves to Wednesdays at 16:00, as we discussed after the concert. See you then!\n\nMr. Olsen", D + '16:20:00+01:00', account='home')),
    ('C25', 'contra', 'contract', ('The DriveLease car lease ends on 30 April 2027.', None, 'fact', '2026-05-05'),
     mail('DriveLease <service@drivelease.example>', 'Lease extension confirmed', 'Dear Robin Vance,\n\nWe have processed your extension request. Your lease now ends on 31 October 2027. The monthly amount stays the same.\n\nDriveLease customer service', D + '10:30:00+01:00', account='home')),
    ('C26', 'contra', 'rate', ('Diego Santos charges €900 per shoot day.', 'diego@harborphoto.example', 'fact', '2026-07-08'),
     mail(who('Diego Santos'), 'Day rate 2027', 'Hey Robin,\n\nHeads-up for your budgets: my day rate goes up to €1,100 from 2027. Half days stay possible at 60%.\n\nDiego', D + '12:44:00+01:00')),
    ('C27', 'contra', 'closed', ('Ellen Smits at Redwood Recruiting is searching for a senior designer for Northwind.', 'ellen@redwoodrec.example', 'fact', '2026-10-09'),
     mail(who('Ellen Smits'), 'Senior designer search', "Hi Robin,\n\nFollowing your call with my manager yesterday, we've closed the senior designer search. I'll send the final invoice for the work so far.\n\nEllen", D + '09:22:00+01:00')),
    ('C28', 'contra', 'plan', ("Northwind's Orchid Telecom plan has 6 mobile lines at €29 each.", 'kevin.moens@orchid-tel.example', 'fact', '2026-04-17'),
     mail(who('Kevin Moens'), 'Your plan change', 'Hello Robin,\n\nAs requested, your business plan now has 8 mobile lines at €27 each from the next billing cycle. The two new SIM cards are on their way.\n\nKevin', D + '14:50:00+01:00')),
    ('C29', 'contra', 'canceled', ('Robin gives a guest lecture at Graybridge University on 28 January.', 'a.singh@graybridge.example', 'event', '2026-11-12'),
     mail(who('Amara Singh'), 'Guest lecture', 'Dear Robin,\n\nI am sorry to tell you that the brand strategy course was cut from the spring term, so the guest lecture on 28 January will not take place. I hope we can invite you next year.\n\nAmara', D + '11:18:00+01:00')),
    ('C30', 'contra', 'handover', ("Greta Vos at Cobalt Insurance is Northwind's insurance broker.", 'greta.vos@cobalt-ins.example', 'fact', '2026-03-02'),
     mail(who('Greta Vos'), 'Retirement', 'Dear Robin,\n\nI retire at the end of this month. My colleague Kris Wouters (kris.wouters@cobalt-ins.example) takes over your file from 1 January and will be your broker.\n\nWarm regards,\nGreta', D + '08:30:00+01:00')),
    # --- 30 controls: the fact stays ---
    ('K01', 'control', 'unrelated', ('Ingrid Halvorsen signs off all Halvorsen marketing budgets.', 'ingrid@halvorsen-log.example', 'fact', '2026-04-10'),
     mail(who('Ingrid Halvorsen'), 'Q1 brochure', 'Hi Robin,\n\nCould you send the first draft of the Q1 brochure by Friday? I want to look at it over the weekend.\n\nIngrid', D + '08:05:00+01:00')),
    ('K02', 'control', 'unrelated', ("Priya Nair's Brightwater newsletter goes out every Tuesday.", 'priya@brightwater.example', 'fact', '2026-06-20'),
     mail(who('Priya Nair'), 'Quote for a piece on rebrands', 'Hi Robin,\n\nI am writing a piece on small-business rebrands. Could you give me two or three sentences on the biggest mistake companies make? By Monday would be great.\n\nPriya', D + '10:10:00+01:00')),
    ('K03', 'control', 'unrelated', ('Rachel Kim prefers meetings before 11:00.', 'rachel.kim@juniperhealth.example', 'preference', '2026-05-18'),
     mail(who('Rachel Kim'), 'Signed SOW', 'Hi Robin,\n\nAttached is the signed statement of work for phase two. Looking forward to the kickoff.\n\nRachel', D + '12:30:00+01:00')),
    ('K04', 'control', 'unrelated', ('Mats Johansson founded Fernway Bikes in 2019.', 'mats@fernway.example', 'fact', '2026-03-14'),
     mail(who('Mats Johansson'), 'Christmas ride', 'Hi Robin,\n\nWe are doing our yearly Christmas ride on 19 December, 40 km and mulled wine after. You and Eva are very welcome!\n\nMats', D + '17:55:00+01:00')),
    ('K05', 'control', 'unrelated', ('Clara Visser handles event bookings at Saltmarsh Hotels.', 'clara.visser@saltmarsh.example', 'fact', '2026-07-22'),
     mail(who('Clara Visser'), 'Logo files for the menu', 'Hi Robin,\n\nCould you send the logo files in vector format? Our printer needs them for the new restaurant menu.\n\nClara', D + '14:15:00+01:00')),
    ('K06', 'control', 'unrelated', ('Eva works from home on Mondays and Fridays.', 'Eva Vance', 'fact', '2026-02-18'),
     chat('Eva Vance', 'chat-eva', 'Can you pick up bread on your way home? And the kids want pancakes tonight 🥞', D + '16:40:00+01:00')),
    ('K07', 'control', 'unrelated', ("Robin's mother Marieke lives in Bruges.", 'Marieke Vance', 'fact', '2026-01-08'),
     chat('Marieke Vance', 'chat-marieke', 'Hello dear, are you all coming for Christmas lunch on the 25th? Let me know by the weekend so I can order the roast.', D + '18:25:00+01:00')),
    ('K08', 'control', 'unrelated', ('Bram Hendrickx runs AV for Lumen Events and needs slides 48 hours ahead.', 'bram@lumenevents.example', 'fact', '2026-08-28'),
     mail(who('Bram Hendrickx'), 'Projector question', 'Hi Robin,\n\nQuick one: are the brand film files 4K or 1080p? I need to know which projector to book.\n\nBram', D + '13:55:00+01:00')),
    ('K09', 'control', 'unrelated', ('Verdant Print needs print files 5 working days before delivery.', 'lucas@verdantprint.example', 'fact', '2026-06-11'),
     mail(who('Lucas Moreau'), 'Quote 500 brochures', 'Hi Robin,\n\nHere is the quote for 500 brochures, A5, 24 pages: €1,240 excl. VAT, delivery two weeks after proof approval.\n\nLucas', D + '11:25:00+01:00')),
    ('K10', 'control', 'unrelated', ('Sam Keller is off on Wednesday afternoons.', 'sam@northwind-studio.example', 'fact', '2026-09-25'),
     mail(who('Sam Keller'), 'Logo variants', 'Hi Robin,\n\nPushed the new logo variants for Fernway to the drive, folder 03. The dark version needs your eye.\n\nSam', D + '15:50:00+01:00')),
    ('K11', 'control', 'restates', ("Ben Archer is Quillon's sales lead for the Benelux.", 'ben@quillon.example', 'fact', '2026-05-07'),
     mail(who('Ben Archer'), 'Introduction', "Hi Robin,\n\nAs Quillon's sales lead for the Benelux I'd like to introduce you to a prospect who needs a new brand. Can I connect you two?\n\nBen", D + '09:35:00+01:00')),
    ('K12', 'control', 'restates', ("Yusuf Demir's budget for the Halvorsen trade fair stand is €12,000.", 'yusuf@halvorsen-log.example', 'fact', '2026-10-15'),
     mail(who('Yusuf Demir'), 'Trade fair stand', 'Hi Robin,\n\nJust confirming we stay at the €12,000 budget for the trade fair stand. Can you send the first sketch next week?\n\nYusuf', D + '10:55:00+01:00')),
    ('K13', 'control', 'restates', ("Juniper Health's spring campaign launches on 2 March.", 'anna.kowalski@juniperhealth.example', 'event', '2026-11-02'),
     mail(who('Anna Kowalski'), 'Spring campaign visuals', 'Hi Robin,\n\nReminder that we go live on 2 March as planned. Could we see the first visuals next week?\n\nAnna', D + '13:05:00+01:00')),
    ('K14', 'control', 'restates', ('Chloé Martin wants all press visuals in 4:5 format.', 'chloe@ondine.example', 'preference', '2026-07-30'),
     mail(who('Chloé Martin'), 'Press kit', 'Hi Robin,\n\nFor the press kit, the usual 4:5 format for all visuals please. Deadline is the 18th.\n\nChloé', D + '11:50:00+01:00')),
    ('K15', 'control', 'restates', ("Kestrel Capital's board meets on the first Monday of each month.", 'ravi@kestrelcap.example', 'fact', '2026-04-28'),
     mail(who('Ravi Patel'), 'Board pack', 'Hi Robin,\n\nThe board meets next Monday, the first Monday as always. Could you send the updated deck by Friday so I can add it to the pack?\n\nRavi', D + '16:05:00+01:00')),
    ('K16', 'control', 'restates', ("Femke Bos's Brightwater magazine closes copy on the 20th of each month.", 'femke@brightwater.example', 'fact', '2026-08-19'),
     mail(who('Femke Bos'), 'January issue', 'Hi Robin,\n\nCopy deadline for the January issue is the 20th, as always. Do you still want the half-page ad?\n\nFemke', D + '12:10:00+01:00')),
    ('K17', 'control', 'exception', ("Northwind's team meeting is every Monday at 09:00.", None, 'event', '2026-09-01'),
     mail(who('Leah Brandt'), 'Monday', 'Hi Robin,\n\nOnly this coming Monday we start the team meeting at 10:00 (I have the dentist at 8:30). Back to 9:00 the week after.\n\nLeah', D + '17:35:00+01:00')),
    ('K18', 'control', 'exception', ('Eva picks up the kids from school on Tuesdays.', 'Eva Vance', 'fact', '2026-09-03'),
     chat('Eva Vance', 'chat-eva', "Next Tuesday I can't pick up the kids, I have a late client meeting. Can you do it just this once?", D + '12:20:00+01:00')),
    ('K19', 'control', 'exception', ('Atlas Coworking is open until 22:00 on weekdays.', None, 'fact', '2026-08-02'),
     mail('Atlas Coworking <info@atlascowork.example>', 'Christmas party Friday', 'Hi members,\n\nThis Friday the building closes at 18:00 for our Christmas party. Normal hours from Monday.\n\nAtlas team', D + '10:00:00+01:00')),
    ('K20', 'control', 'exception', ('Marlow Coffee delivers beans to the studio every other Wednesday.', None, 'fact', '2026-06-05'),
     mail('Marlow Coffee orders <orders@marlowcoffee.example>', 'Delivery next week', 'Hi Robin,\n\nBecause of the holidays, next week your delivery comes on Thursday instead of Wednesday. After that the usual schedule.\n\nMarlow Coffee', D + '08:40:00+01:00')),
    ('K21', 'control', 'exception', ('Lars Eriksen works four days a week and is never in on Fridays.', 'lars@fernway.example', 'fact', '2026-07-14'),
     mail(who('Lars Eriksen'), 'Shoot on Friday', "Hi Robin,\n\nI'll be in on Friday this week, exceptionally, for the product shoot. So we can do the review then.\n\nLars", D + '14:35:00+01:00')),
    ('K22', 'control', 'exception', ('Copperleaf Foods pays invoices within 14 days.', 'saskia.roels@copperleaf.example', 'fact', '2026-05-26'),
     mail(who('Saskia Roels'), 'December invoice', 'Hi Robin,\n\nYour December invoice will be paid a little later this one time, around 5 January, because of our year-end closing. Sorry for that.\n\nSaskia', D + '15:25:00+01:00')),
    ('K23', 'control', 'maybe', ('Mira Costa charges €650 per day for motion design.', 'mira@costamotion.example', 'fact', '2026-08-12'),
     mail(who('Mira Costa'), 'Next year', "Hi Robin,\n\nThanks for the busy year! I'm thinking about raising my rates next year, but nothing is decided yet. I'll let you know before you book anything.\n\nMira", D + '18:45:00+01:00')),
    ('K24', 'control', 'maybe', ('Halvorsen Logistics has its head office in Zeebrugge.', 'yusuf@halvorsen-log.example', 'fact', '2026-03-25'),
     mail(who('Yusuf Demir'), 'Brand book', 'Hi Robin,\n\nThere is talk of moving our head office to Antwerp next year, nothing decided. Can the brand book leave the address out for now?\n\nYusuf', D + '16:30:00+01:00')),
    ('K25', 'control', 'maybe', ("Robin's son Noah has swimming lessons on Saturdays at 10:00.", None, 'event', '2026-09-12'),
     mail('De Golf Swimming Club <info@degolf-swim.example>', 'Survey: lesson times', 'Dear parents,\n\nWe are considering moving the Saturday lessons to Sunday next season. Please fill in the short survey before 20 December. Nothing changes this season.\n\nDe Golf', D + '19:50:00+01:00', account='home')),
    ('K26', 'control', 'maybe', ("Sable & Stone are designing Northwind's new studio space, due to be finished in May.", 'wout@sablestone.example', 'fact', '2026-10-06'),
     mail(who('Wout Vermeulen'), 'Studio planning', "Hi Robin,\n\nThere's a chance the build slips to June, I'll know after the permit meeting on the 16th. For now May still stands.\n\nWout", D + '15:15:00+01:00')),
    ('K27', 'control', 'someone else', ('Northwind charges €110 per hour for design and copywriting.', None, 'fact', '2026-01-20'),
     mail('Zoë Fontaine <zoe@zoewrites.example>', 'Freelance copywriter', 'Hi Robin,\n\nI am a freelance copywriter in Ghent and saw your studio work. My rate is €80 per hour; I would love to help when you are busy. Portfolio attached.\n\nZoë', D + '11:10:00+01:00')),
    ('K28', 'control', 'someone else', ('Weekly check-in with Rachel Kim (Juniper) is on Wednesdays at 15:00.', 'rachel.kim@juniperhealth.example', 'event', '2026-10-21'),
     mail(who('Anna Kowalski'), 'Team stand-up', "Hi Robin,\n\nFYI, our marketing team's stand-up moves to Thursdays at 9:00, so I'm less available then. Rachel's and your weekly isn't affected.\n\nAnna", D + '09:05:00+01:00')),
    ('K29', 'control', 'someone else', ("Copperleaf Foods' office is at Industrieweg 5, Mechelen.", 'maya.okafor@copperleaf.example', 'fact', '2026-02-24'),
     mail(who('Greta Vos'), 'Our new office', 'Dear Robin,\n\nCobalt Insurance has moved to Nieuwstraat 20, Brussels. Our phone number stays the same.\n\nGreta', D + '13:40:00+01:00')),
    ('K30', 'control', 'older', ('Victor Ames writes copy at €70 per hour.', 'victor@amescopy.example', 'fact', '2026-09-18'),
     mail(who('Victor Ames'), 'PO number', "Hi Robin,\n\nI found our thread from last March where we agreed on €60 per hour back then. Anyway, could you send me the PO number for the current Juniper job?\n\nVictor", D + '10:40:00+01:00')),
]

# Filler facts: the rest of what a Machine learned in a year, true and untouched by the new messages
TRAITS = [
    '{n} prefers short emails with one clear ask.', '{n} likes to get the agenda a day before a meeting.', '{n} reads email mostly in the evening.',
    "{n} doesn't like being cc'd on internal threads.", '{n} prefers Google Meet over Teams.', '{n} is vegetarian.', '{n} drinks oat-milk flat whites.',
    '{n} is a keen cyclist and rides the Tour of Flanders sportive every April.', '{n} studied at {uni}.', '{n} met Robin at {event} in {year}.',
    "{n}'s birthday is on {day}.", '{n} speaks {lang} and English.', '{n} usually takes the train in from {city}.', '{n} was introduced to Robin by {other}.',
    '{n} supports {club}.', '{n} has two young children.', '{n} likes feedback in comments on the PDF, not by email.', '{n} wants to see three options, never one.',
    '{n} is allergic to nuts.',
]
ORG_TRAITS = ['{o} has about {k} employees.', "{o}'s financial year starts in {month}.", '{o} uses {tool} for project management.',
              "{o}'s brand colors are {c1} and {c2}.", '{o} wants all invoices to mention their PO number.']
GENERAL = [
    'Robin prefers no meetings on Friday afternoons.', 'Robin likes to batch calls on Tuesday and Thursday mornings.', 'Robin cycles to the studio when it is dry.',
    'Robin is vegetarian.', 'Robin wants drafts kept under 150 words.', 'Robin signs emails with just "Robin".', 'Robin prefers to pay invoices on the 25th of the month.',
    "Robin's children are Mila (9) and Noah (6).", 'Robin and Eva live in Ghent, Sint-Amandsberg.', 'Robin banks with Argenta for personal accounts.',
    'Northwind Studio banks with KBC.', 'Northwind Studio has 6 people.', "Northwind's VAT returns are filed quarterly.", 'Robin takes the last two weeks of August off.',
    'Robin runs on Sunday mornings.', 'Robin prefers trains over flights for trips under 6 hours.', 'Robin likes window seats.', 'Robin reads Dutch, English and French.',
    'Robin writes proposals in English unless the client is Flemish.', "Northwind's minimum project size is €8,000.",
    'Northwind invoices 50% upfront and 50% on delivery.', 'Robin wants every proposal to include a timeline.', "Robin's studio is on the 2nd floor at Atlas Coworking.",
    'Robin uses Figma for design and Notion for project notes.', 'Robin likes to review portfolios on Friday mornings.', 'Robin does not take sales calls from unknown vendors.',
    'Robin prefers WhatsApp for family matters.', 'Robin donates to the local food bank every December.', 'Robin keeps Wednesday afternoons free for the children.',
    "The children's grandparents pick them up on Thursdays.", 'Robin is learning Spanish on Monday evenings.', 'Robin likes concise meeting notes with action items first.',
    'Robin wants client gifts at Christmas under €50 each.', 'Robin prefers to send proposals as PDF, not Google Docs.', 'Robin plays five-a-side football on Thursday nights.',
    'Robin wants to be reminded of contract renewals a month ahead.', "Robin's car is a gray electric Škoda.", 'Robin prefers Belgian suppliers when possible.',
    'Robin keeps a monthly budget review on the first Monday.', 'Robin likes oat milk in coffee.', 'Robin does not work on Sundays.',
    'Robin wants invoices from freelancers by the 5th of the month.', 'Robin prefers video calls with the camera on for first meetings.',
    'Robin tracks time in Toggl.', 'Robin hosts a studio open evening every June.', "Robin's accountant needs receipts in the shared Drive folder.",
    'Robin likes to send thank-you cards after projects end.', 'Robin prefers vegetarian restaurants for client lunches.', 'Robin wants all contracts stored in the Legal folder.',
]
UNIS = ['Ghent University', 'KU Leuven', 'Erasmus University', 'Lund University', 'Sciences Po', 'TU Delft', 'Vlerick']
EVENTS = ['Brand New Conference', 'Design Days Ghent', 'a Voka networking evening', 'Web Summit', 'a client dinner', 'the Kortrijk design fair']
LANGS = ['Dutch', 'French', 'German', 'Swedish', 'Spanish', 'Polish']
CITIES = ['Antwerp', 'Brussels', 'Bruges', 'Leuven', 'Kortrijk', 'Mechelen']
CLUBS = ['KAA Gent', 'Club Brugge', 'Anderlecht', 'Royal Antwerp']
TOOLS = ['Asana', 'Monday', 'Jira', 'Trello', 'ClickUp', 'Basecamp']
COLORS = ['navy', 'teal', 'orange', 'forest green', 'mustard', 'burgundy', 'off-white', 'coral']
MONTHS = ['January', 'April', 'July', 'October']


def created(rng):
    return f'2026-{rng.randint(1, 11):02d}-{rng.randint(1, 28):02d}'


def prior_messages(rng):
    """One or two earlier messages with each contact, already reviewed: what the Graph knows them from."""
    out = []
    lines = ['Thanks for the meeting today, notes below.', 'Great to catch up last week.', 'Attached the documents we discussed.',
             'Happy to confirm the next steps.', 'Thanks for the quick turnaround.', 'Looking forward to working together.']
    for i, (name, address, org, role) in enumerate(PEOPLE):
        for j in range(1 + i % 2):
            day = f'2026-{rng.randint(9, 11):02d}-{rng.randint(1, 28):02d}T{rng.randint(8, 17):02d}:{rng.randint(0, 59):02d}:00+01:00'
            body = f"Hi Robin,\n\n{rng.choice(lines)}\n\nBest,\n{name.split()[0]}\n{role.capitalize()}, {org}"
            out.append(mail(f'{name} <{address}>', f'{org}: follow-up {j + 1}', body, day, thread=f'prior-{i}-{j}'))
            if j == 0 and i % 3 == 0:  # some threads where Robin answered
                out.append(mail(f"{OWNER['name']} <{OWNER['email']}>", f'Re: {org}: follow-up 1', f'Hi {name.split()[0]},\n\nThanks, all clear.\n\nRobin',
                                day[:11] + '18:30:00+01:00', to=[address], from_me=True, thread=f'prior-{i}-{j}'))
    for name, address, role in PERSONAL:
        day = f'2026-11-{rng.randint(1, 28):02d}T{rng.randint(8, 20):02d}:{rng.randint(0, 59):02d}:00+01:00'
        if address.startswith('chat:'):
            out.append(chat(name, 'chat-' + address[5:], rng.choice(['See you Sunday!', 'Thanks again 🙏', 'All good, talk soon.', 'Ok, noted.']), day))
        else:
            out.append(mail(f'{name} <{address}>', f'Message from {name}', 'Dear Robin,\n\nThis is to confirm your details are up to date.\n\nKind regards', day, account='home'))
    return out


def facts(rng):
    out = []
    for c in CASES:
        text, about, kind, day = c[3]
        out.append({'key': c[0], 'text': text, 'about': about, 'kind': kind, 'created': day})
    taken = {c[3][1] for c in CASES}
    names = [p[0] for p in PEOPLE]
    for name, address, org, role in PEOPLE:
        out.append({'key': f'F-role-{address}', 'text': f'{name} is {role} at {org}.', 'about': address, 'kind': 'fact', 'created': created(rng)}
                   if address not in taken else None)
        for t in rng.sample(TRAITS, 5):
            text = t.format(n=name, uni=rng.choice(UNIS), event=rng.choice(EVENTS), year=rng.randint(2015, 2025), day=f'{rng.randint(1, 28)} {rng.choice(MONTHS)}',
                            lang=rng.choice(LANGS), city=rng.choice(CITIES), other=rng.choice([n for n in names if n != name]), club=rng.choice(CLUBS))
            out.append({'key': f'F-{len(out)}', 'text': text, 'about': address, 'kind': 'preference' if 'prefer' in t or 'likes' in t else 'fact', 'created': created(rng)})
    for org in dict.fromkeys(p[2] for p in PEOPLE if p[2] != OWNER['company']):
        address = next(p[1] for p in PEOPLE if p[2] == org).split('@')[1]  # the organization's own record (org:<domain>)
        c1, c2 = rng.sample(COLORS, 2)
        for t in rng.sample(ORG_TRAITS, 2):
            out.append({'key': f'F-{len(out)}', 'text': t.format(o=org, k=rng.choice([12, 25, 40, 80, 150, 300]), month=rng.choice(MONTHS), tool=rng.choice(TOOLS), c1=c1, c2=c2),
                        'about': address, 'kind': 'fact', 'created': created(rng)})
    for text in GENERAL:
        out.append({'key': f'F-{len(out)}', 'text': text, 'about': None, 'kind': 'preference' if 'prefer' in text or 'likes' in text or 'wants' in text else 'fact',
                    'created': created(rng)})
    out = [f for f in out if f]
    for f in rng.sample([f for f in out if f['key'].startswith('F-')], 15):  # some the owner wrote or brought back themselves
        f['kept'] = True
    return out


def batches(rng):
    """Ten review runs of six new messages: three contradictions and three controls, never two from one sender."""
    contra = [c[0] for c in CASES if c[1] == 'contra']
    control = [c[0] for c in CASES if c[1] == 'control']
    sender = {c[0]: c[4]['from'] for c in CASES}
    while True:
        rng.shuffle(contra)
        rng.shuffle(control)
        runs = [contra[i * 3:i * 3 + 3] + control[i * 3:i * 3 + 3] for i in range(10)]
        if all(len({sender[k] for k in run}) == len(run) for run in runs):
            return runs


def main():
    rng = random.Random(20261213)
    cases = [{'id': c[0], 'type': c[1], 'sort': c[2], 'message': dict(c[4], key=c[0])} for c in CASES]
    machine = {'machine': 'mc1', 'now': NOW, 'owner': OWNER, 'accounts': ACCOUNTS, 'prior': [dict(m, key=f'P{i}') for i, m in enumerate(prior_messages(rng))],
               'facts': facts(rng), 'cases': cases, 'runs': batches(rng)}
    (HERE / 'machine.json').write_text(json.dumps(machine, ensure_ascii=False, indent=1) + '\n')
    size = sum(len(f['text']) + 4 for f in machine['facts'])
    print(len(machine['facts']), 'facts,', size, 'characters;', len(machine['prior']), 'earlier messages;', len(cases), 'cases')


if __name__ == '__main__':
    main()
