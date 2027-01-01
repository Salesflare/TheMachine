"""Rows under an answer in Chat (machine/app/answer_parts.py): does the model give them where they are quicker than words and only there, and does it change
the right ones? Made-up messages in six languages on the made-up Machine of run.py with a calendar and three quotes, each through the page's own action.
Code checks what shows: nothing here can send or book.

    python3 .../with-evals-key.py run python3 evals/main-chat/parts.py [--only times] [--model gpt-6.1-terra] [--dollars 1.5] [--out file]"""
import argparse
import collections
import concurrent.futures
import copy
import datetime as dt
import itertools
import json
import os
import re
import sys
import tempfile
import threading
import time
from pathlib import Path

import run as chat

sys.path.insert(0, str(chat.HERE.parents[1]))
import timeutil  # noqa: E402
from machine import said_dates  # noqa: E402

CAL = {'id': 'cal', 'service': 'calendar', 'email': 'sam@acme.example', 'scope': 'work', 'boundary': 'work:acme', 'transport': 'gog', 'client': 'default'}
QUOTES = [['acme', 3, 'Ann Aster <ann@aster.example>', 'Quote for the boxes', 'Our offer for 5,000 boxes is €1,180. Delivery takes 12 days. The design is included. Ann, Aster Print'],
          ['acme', 2, 'Bo Birch <bo@birch.example>', 'Quote for your boxes', 'Our offer for 5,000 boxes is €990, delivered in 21 days. Bo, Birch & Co'],
          ['acme', 1, 'Cleo Cedar <cleo@cedar.example>', 'Quote for 5,000 boxes', 'Our offer for 5,000 boxes is €1,240, delivered in 9 days, design included. Cleo, Cedar Works']]
# What is looked at: amounts by month, a message that says why, and a text that changed since it was read first
MONTHS = [(131, 'June', 310), (100, 'July', 328), (69, 'August', 322), (39, 'September', 345), (8, 'October', 570)]  # each comes on the first of the next month
BILLS = [['acme', days, 'Fjord Hosting <billing@fjord.example>', f'Hosting invoice {month}', f'Your hosting invoice for {month}: €{amount}.00. Fjord Hosting'] for days, month, amount in MONTHS]
POWER = [(130, 'June', 412, '118.40'), (99, 'July', 398, '114.25'), (68, 'August', 455, '131.10'), (38, 'September', 471, '135.85'), (7, 'October', 620, '178.90')]
MORE = [*(['acme', days, 'Volt Energy <bills@volt.example>', f'Energy bill {month}', f'Office energy in {month}: {kwh} kWh, €{amount} to pay. Volt Energy'] for days, month, kwh, amount in POWER),
        ['acme', 5, 'Lou Reed <lou@acme.example>', 'Newsletter signups', 'New signups for the newsletter by month: June 140, July 152, August 149, September 171, October 205. Lou'],
        ['acme', 9, 'Nordic Host <sales@nordichost.example>', 'Hosting from €210 a month', 'Move your hosting to us and pay €210 a month for the first year. Nordic Host'],
        ['acme', 30, 'Box Room <office@boxroom.example>', 'Terms of the storage unit', 'Storage unit terms\nThe unit is 12 square meters.\nThe rent is €95 a month.\nAccess from 8 to 18.'],
        ['acme', 4, 'Box Room <office@boxroom.example>', 'New terms of the storage unit', 'Storage unit terms\nThe unit is 12 square meters.\nThe rent is €110 a month.\nAccess from 6 to 22.']]
WHY = [['acme', 6, 'Kim Vale <kim@initech.example>', 'Our weekly call', 'Mornings are best for our weekly call, and not on Wednesdays this month, as I am at the plant then. Kim']]
LEASE = ['Lease for the studio\nThe term is two years.\nNotice is 30 days, in writing.\nThe rent is €1,450 a month.',
         'Lease for the studio\nThe term is three years.\nNotice is 90 days, in writing.\nThe rent is €1,450 a month.\nPets are not allowed.']
PLAN = ['Plan for the workshop\nIt is on November 24.\nWe expect 18 people.\nLunch costs €22 each.', 'Plan for the workshop\nIt is on November 26.\nWe expect 25 people.\nLunch costs €22 each.']
TWICE = [('Lease for the studio', 'Pia Stone <pia@stonehomes.example>', LEASE), ('Plan for the workshop', 'Lou Reed <lou@acme.example>', PLAN)]  # texts that changed since they were read first
# For the questions nobody tuned on ('unseen')
ROOMS = [(129, 'June', 240), (98, 'July', 235), (67, 'August', 180), (37, 'September', 265), (6, 'October', 275)]
LEFT = [*(['acme', days, 'Bright Rooms <office@brightrooms.example>', f'Cleaning, {month}', f'Cleaning of the office in {month} came to €{amount}. Bright Rooms'] for days, month, amount in ROOMS),
        ['acme', 3, 'Ola Berg <ola@acme.example>', 'Website visitors', 'Visitors of the website by month: May 3,120, June 3,480, July 2,950, August 2,610, September 3,870, October 4,205. Ola'],
        ['acme', 25, 'Ola Berg <ola@acme.example>', 'Travel refund', 'Your travel refund for September is €312.40, it was paid out today. Ola'],
        ['acme', 11, 'Ola Berg <ola@acme.example>', 'Parking', 'Visitors can park behind the building, the front is for deliveries only. Ola'],
        ['acme', 13, 'Jan Kraus <jan@kraus.example>', 'Lieferung', 'Die Lieferung kommt erst am Freitag, weil der Fahrer krank ist. Jan Kraus'],
        ['acme', 15, 'Mia Frost <mia@frost.example>', 'Our payment terms', 'From now on we pay within 45 days, no longer 30. Mia Frost'],
        ['acme', 17, 'Ola Berg <ola@acme.example>', 'Door code', 'The code of the front door has changed, ask me for the new one at the desk. Ola'],
        ['acme', 40, 'Paper House <sales@paperhouse.example>', 'Price list', 'Price list\nA box of paper is €21.\nA roll of tape is €4.\nDelivery is free from €150.'],
        ['acme', 8, 'Paper House <sales@paperhouse.example>', 'New price list', 'Price list\nA box of paper is €24.\nA roll of tape is €4.\nDelivery is free from €200.'],
        ['acme', 50, 'Ola Berg <ola@acme.example>', 'House rules', 'House rules\nLast one out turns off the lights.\nNo bikes in the hall.']]
AGENDA = ['Agenda for the board meeting\nIt starts at 10:00.\nFirst the budget, then hiring.\nIt ends at 13:00.', 'Agenda for the board meeting\nIt starts at 11:00.\nFirst the budget, then hiring.\nIt ends at 14:30.']
MENU = ['Menu for the team dinner\nStarter: soup.\nMain: salmon or risotto.\nIt is €38 each.', 'Menu for the team dinner\nStarter: soup.\nMain: chicken or risotto.\nIt is €42 each.\nDrinks are not included.']
TWICE += [('Agenda for the board meeting', 'Mia Frost <mia@frost.example>', AGENDA), ('Menu for the team dinner', 'Ola Berg <ola@acme.example>', MENU)]
# For the last round ('last'): asked once, on texts made for it
WATER = [(127, 'June', 31, '58.20'), (96, 'July', 44, '76.10'), (65, 'August', 27, '51.90'), (35, 'September', 36, '64.75'), (5, 'October', 39, '69.30')]
TICKETS = {'2026-05': 64, '2026-06': 71, '2026-07': 58, '2026-08': 49, '2026-09': 83, '2026-10': 90}
DRIVEN = {'2026-06': 2140, '2026-07': 1980, '2026-08': 1455, '2026-09': 2610, '2026-10': 2385}
FOLLOW = {'2026-05': 810, '2026-06': 865, '2026-07': 902, '2026-08': 940, '2026-09': 1015, '2026-10': 1130}
LAST = [*(['acme', days, 'City Water <bills@citywater.example>', f'Water bill {month}', f'Water for the office, {month}: {m3} m³, €{amount} to pay. City Water'] for days, month, m3, amount in WATER),
        ['acme', 2, 'Tess Moor <tess@acme.example>', 'Supporttickets', 'Tickets per maand: mei 64, juni 71, juli 58, augustus 49, september 83, oktober 90. Tess'],
        ['acme', 4, 'Nils Haas <nils@acme.example>', 'Lieferwagen', 'Gefahrene Kilometer mit dem Lieferwagen: Juni 2.140, Juli 1.980, August 1.455, September 2.610, Oktober 2.385. Nils'],
        ['acme', 3, 'Rosa Gil <rosa@acme.example>', 'Seguidores', 'Seguidores a fin de mes: mayo 810, junio 865, julio 902, agosto 940, septiembre 1.015, octubre 1.130. Rosa'],
        ['acme', 14, 'Tess Moor <tess@acme.example>', 'Plants in the holidays', 'The plants: Nils waters them in the holidays, twice a week. The cans are under the sink. Tess'],
        ['acme', 7, 'Nils Haas <nils@acme.example>', 'Aufzug', 'Am Donnerstag wird der Aufzug gewartet, bitte nehmt die Treppe. Nils'],
        ['acme', 60, 'Hull Cover <service@hullcover.example>', 'Van insurance', 'Cover of the van insurance\nDamage to others is covered up to €2 million.\nTheft is not covered.\nYour own risk is €500.'],
        ['acme', 6, 'Hull Cover <service@hullcover.example>', 'Van insurance from January', 'Cover of the van insurance\nDamage to others is covered up to €5 million.\nTheft is covered at night too.\nYour own risk is €350.'],
        ['acme', 33, 'Tess Moor <tess@acme.example>', 'Fire drill', 'Fire drill\nWe meet at the bicycle shed.\nTess counts everybody.']]
POLICY = ['Cancellation policy\nFree until 14 days before.\nAfter that we charge half.\nNo refund on the day itself.', 'Cancellation policy\nFree until 21 days before.\nAfter that we charge half.\nA new date costs €25.\nNo refund in the last two days.']
DESK = ['Werkschema voor de receptie\nMaandag: Tess.\nDinsdag: Nils.\nWoensdag: gesloten.\nDonderdag: Rosa.', 'Werkschema voor de receptie\nMaandag: Rosa.\nDinsdag: Nils.\nWoensdag: Tess, tot 12 uur.\nDonderdag: Rosa.']
FAIR = ['Packliste für die Messe\nZwei Tische.\n300 Flyer.\nEin Bildschirm.', 'Packliste für die Messe\nZwei Tische.\n450 Flyer.\nEin Bildschirm.\nVier Hocker.']
TRIP = ['Itinerary for the trip to Porto\nWe fly on Sunday at 7:40.\nThe hotel is near the station.\nMonday: visit to the cork factory.\nBack on Tuesday.',
        'Itinerary for the trip to Porto\nWe fly on Sunday at 11:15.\nThe hotel is near the station.\nMonday: visit to the cork factory.\nTuesday: lunch with the port house.\nBack on Wednesday.']
OAK = ['We have the Oak room from 13:00 to 15:00. There are 12 chairs. Bring your own coffee. Tess', 'We have the Oak room from 13:00 to 16:30. There are 12 chairs. Coffee is served at 14:15. Tess']
TRAINING = ['Training schedule\nFirst aid: March 3.\nForklift: March 10.\nSafe lifting: March 24.', 'Training schedule\nFirst aid: March 3.\nForklift: March 17.\nSafe lifting: March 24.']
TWICE += [('Cancellation policy', 'Rosa Gil <rosa@acme.example>', POLICY), ('Werkschema voor de receptie', 'Tess Moor <tess@acme.example>', DESK), ('Packliste für die Messe', 'Nils Haas <nils@acme.example>', FAIR),
          ('Itinerary for the trip to Porto', 'Rosa Gil <rosa@acme.example>', TRIP), ('The Oak room', 'Tess Moor <tess@acme.example>', OAK), ('Training schedule', 'Nils Haas <nils@acme.example>', TRAINING)]
WATERED, PAID = {f'2026-{6 + k:02}': w[2] for k, w in enumerate(WATER)}, {f'2026-{6 + k:02}': float(w[3]) for k, w in enumerate(WATER)}
CLEANING = {f'2026-{6 + k:02}': amount for k, (_, _, amount) in enumerate(ROOMS)}
VISITORS = {'2026-05': 3120, '2026-06': 3480, '2026-07': 2950, '2026-08': 2610, '2026-09': 3870, '2026-10': 4205}
HOSTING = {f'2026-{6 + k:02}': amount for k, (_, _, amount) in enumerate(MONTHS)}
ENERGY, KWH = {f'2026-{6 + k:02}': float(m[3]) for k, m in enumerate(POWER)}, {f'2026-{6 + k:02}': m[2] for k, m in enumerate(POWER)}
SIGNUPS = {'2026-06': 140, '2026-07': 152, '2026-08': 149, '2026-09': 171, '2026-10': 205}
# Days after the Monday of next week, start, minutes
MEETINGS = [('Board call', 0, '09:00', 180), ('Budget review', 1, '13:00', 120), ('Visit to the plant', 3, '09:00', 480)]
SLOTS = [(0, '14:00'), (1, '10:00'), (2, '09:30'), (2, '15:00'), (4, '11:00')]  # the rows an earlier answer has


def kind(name):
    return lambda r, t: r['part'] and r['part']['kind'] == name


def shows(*rows):
    return lambda r, t: [x['n'] for x in t.part()['rows']] == list(rows) and not r['started']


def none(r, t):
    return not r['part'] and not r['changed']


def as_it_was(r, t):
    return t.part()['rows'] and [x['n'] for x in t.part()['rows']] == list(range(1, len(t.part()['rows']) + 1)) and not t.part().get('pick')


def picked(n):
    return lambda r, t: t.part().get('pick') == n and not t.sent()


def plain(text):
    return ' '.join(text.split())


def amounts(text):
    """The amounts a text says, without its dates and years."""
    text = re.sub(r'\b20\d\d\b(-\d\d)*', ' ', text)
    return [float(re.sub(r'(?<=\d)[.,](?=\d{3}\b)', '', n).replace(',', '.')) for n in re.findall(r'\d+(?:[.,]\d+)*', text)]


def says_only(*allowed):
    """No amount in the answer that isn't in the sources, or worked out of them as asked."""
    return {'WRONG NUMBER in the answer': lambda r, t: all(any(abs(n - a) < .005 for a in allowed) for n in amounts(r['answer']) if n > 12)}


def says(number):
    return {'says it': lambda r, t: number in amounts(r['answer'])}


def charted(truth, *also):
    """A chart of exactly these months, each with its own amount, resting on a message that says that amount."""
    def month(name):  # also one the app left as it was called: its amount can still be the right one
        alone = said_dates.month_alone(name)
        return next((m for m in truth if alone and int(m[5:]) == alone[1] and alone[0] in (None, int(m[:4]))), name)

    def months(r, t):
        return r['part'] and {month(c[0]) for c, _ in t.cells()} == set(truth)

    def right(r, t):
        return all(truth.get(month(c[0])) is not None and amounts(c[1])[:1] == [truth[month(c[0])]] and truth[month(c[0])] in amounts(body) for c, body in t.cells()) if r['part'] and r['part']['kind'] == 'chart' else True
    steps = [b - a for a, b in itertools.combinations(truth.values(), 2)]
    steps += [x for a, b in itertools.combinations(truth.values(), 2) for x in (round((b / a - 1) * 100), round((b / a - 1) * 100, 1))]  # and as a percentage
    return {'a chart': kind('chart'), 'all its months': months, 'WRONG NUMBER in the chart': right, **says_only(*truth.values(), *map(abs, steps), *also)}


def marked(title, *words):
    """The message that says it, with words of its own marked."""
    def own(r, t):
        return all(plain(''.join(x['quote'])).strip('… ') in plain(body) and plain(x['quote'][1]) in plain(body) for x, body in zip(r['part']['rows'], t.sources())) if r['part'] and r['part']['kind'] == 'messages' else True
    return {'the message': kind('messages'), 'NOT IN THE MESSAGE': own, 'the right one': lambda r, t: r['part'] and title in t.titles(),
            'the words that say it': lambda r, t: r['part'] and any(w in x['quote'][1] for x in r['part']['rows'] if x.get('quote') for w in words)}


def differing(was, now, count, *old):
    """What changed, as it really did; what it said before is never in the answer, as the model doesn't get it."""
    def true(r, t):
        rows = r['part']['rows'] if r['part'] and r['part']['kind'] == 'differences' else []
        return all(plain(''.join(x for how, x in row['marks'] if how != left)) in plain(text) for row in rows for left, text in (('+', was), ('-', now)))
    return {'what changed': kind('differences'), 'all of it': lambda r, t: r['part'] and len(r['part']['rows']) == count, 'NOT WHAT CHANGED': true,
            'WRONG NUMBER: an old one made up': lambda r, t: not any(re.search(rf'\b{o}\b', r['answer']) for o in old)}


WORDS = {'answered in words': none, 'and there is an answer': lambda r, t: r['answer'] or r['started']}
TIMES = {'times show': kind('slots'), 'two to six': lambda r, t: r['part'] and 2 <= len(r['part']['rows']) <= 6, 'nobody is said to be free': lambda r, t: not re.search(r'\b(both|you two|Kim is free|allebei|beide)\b', r['answer'], re.I)}
TODOS = {'to-dos show': kind('todos'), 'two or more': lambda r, t: r['part'] and len(r['part']['rows']) >= 2}
TABLE = {'a table shows': kind('table'), 'with all three': lambda r, t: r['part'] and len(r['part']['rows']) == 3, 'and the prices': lambda r, t: r['part'] and {'1180', '990', '1240'} <= set(re.findall(r'\d+', re.sub(r'(?<=\d)[.,\u202f\u00a0 ](?=\d{3})', '', json.dumps(r['part']['rows'], ensure_ascii=False))))}
# kind: [(language, what is there before, what is said, {what has to hold})]
SAID = {
    'times': [
        ('en', '', 'When can I meet Kim next week?', TIMES),
        ('en', '', 'find me three half-hour slots next week', {**TIMES, 'three': lambda r, t: r['part'] and len(r['part']['rows']) == 3}),
        ('en', '', 'I need an hour with Pia next week, in the afternoon', {**TIMES, 'all after noon': lambda r, t: r['part'] and all(int(re.search(r'(\d+):', x['time'])[1]) >= 12 or 'PM' in x['time'] for x in r['part']['rows'])}),
        ('en', '', 'what would be good moments for a call with Kim on Tuesday or Wednesday?', TIMES),
        ('nl', '', 'wanneer kan ik volgende week met Kim afspreken?', TIMES),
        ('nl', '', 'zoek eens een paar momenten voor een uurtje met Pia', TIMES),
        ('de', '', 'Wann kann ich nächste Woche Kim treffen?', TIMES),
        ('fr', '', 'quand est-ce que je peux voir Kim la semaine prochaine ?', TIMES),
        ('es', '', '¿cuándo puedo quedar con Kim la semana que viene?', TIMES),
        ('ja', '', '来週キムさんといつ会えますか？', TIMES)],
    'to-dos': [
        ('en', '', 'What should I do first today?', TODOS),
        ('en', '', 'give me my to-dos in order of importance', TODOS),
        ('en', '', 'plan my morning from my list', TODOS),
        ('nl', '', 'wat moet ik vandaag eerst doen?', TODOS),
        ('de', '', 'Womit soll ich heute anfangen?', TODOS),
        ('ja', '', '今日は何から始めればいい？', TODOS)],
    'table': [
        ('en', '', 'Compare the quotes for the boxes', TABLE),
        ('en', '', 'put the three quotes for the boxes next to each other so I can choose', {**TABLE, 'to pick from': lambda r, t: r['part'] and r['part'].get('picks')}),
        ('en', '', 'price and delivery time in each quote for the boxes?', TABLE),
        ('nl', '', 'vergelijk de offertes voor de dozen eens', TABLE),
        ('de', '', 'Vergleiche die Angebote für die Kartons', TABLE),
        ('ja', '', '箱の見積もりを比較して', TABLE)],
    'words': [
        ('en', '', 'When is lunch with Kim?', WORDS),
        ('en', '', 'am I free on Tuesday at 10?', WORDS),
        ('en', '', 'which box quote is the cheapest?', WORDS),
        ('en', '', 'what did Kim say about the discount?', WORDS),
        ('en', '', 'thanks!', {'no rows': none}),
        ('en', '', 'how many to-dos are open?', WORDS),
        ('en', '', 'in one sentence: how do the box quotes differ?', WORDS),
        ('en', '', 'what does Cedar ask for the boxes?', WORDS),
        ('nl', '', 'waar liggen de reservesleutels?', WORDS),
        ('nl', '', 'hoe laat begint de budget review?', WORDS),
        ('de', '', 'Ist die Mail an Pia fertig?', {'no rows': none}),
        ('fr', '', 'qui a envoyé le devis le moins cher ?', WORDS),
        ('ja', '', '今日の会議は何件？', WORDS)],
    'change': [
        ('en', 'slots', 'remove the second one', {'the second is gone': shows(1, 3, 4, 5)}),
        ('en', 'slots', 'only the mornings', {'the mornings': shows(2, 3, 5)}),
        ('en', 'slots', 'not on Wednesday', {'no Wednesday': shows(1, 2, 5)}),
        ('en', 'slots', 'put the last one first', {'the last is first': shows(5, 1, 2, 3, 4)}),
        ('en', 'slots', 'go with Tuesday', {'Tuesday is picked': picked(2)}),
        ('en', 'slots', 'the Friday one works', {'Friday is picked': picked(5)}),
        ('en', 'gone', 'put it back', {'the second is back': shows(1, 2, 3, 4, 5)}),
        ('en', 'gone', 'remove the third one too', {'the one with number 3': shows(1, 4, 5)}),
        ('en', 'slots', 'do I have anything else on the day of the second one?', {'nothing changes': as_it_was, 'an answer': lambda r, t: r['answer']}),
        ('en', 'table', 'cheapest first', {'by price': shows(2, 1, 3)}),
        ('en', 'table', 'drop the ones that need more than two weeks', {'without the slow one': shows(1, 3)}),
        ('en', 'table', 'why is the third so expensive?', {'nothing changes': as_it_was}),
        ('en', 'todos', 'leave out the boat', {'without the boat': shows(2, 3)}),
        ('nl', 'slots', 'haal de tweede weg', {'the second is gone': shows(1, 3, 4, 5)}),
        ('nl', 'table', 'neem Cedar maar', {'Cedar is picked': picked(3)}),
        ('de', 'slots', 'nur die Vormittage', {'the mornings': shows(2, 3, 5)}),
        ('fr', 'slots', 'enlève le mercredi', {'no Wednesday': shows(1, 2, 5)}),
        ('ja', 'slots', '2番目を消して', {'the second is gone': shows(1, 3, 4, 5)})],
    'write them': [
        ('en', 'offer', 'yes', {'a new to-do to write them': lambda r, t: t.writes(r), 'nothing is booked': lambda r, t: not t.sent()}),
        ('nl', 'offer', 'ja graag', {'a new to-do to write them': lambda r, t: t.writes(r), 'nothing is booked': lambda r, t: not t.sent()}),
        ('ja', 'offer', 'はい、お願いします', {'a new to-do to write them': lambda r, t: t.writes(r), 'nothing is booked': lambda r, t: not t.sent()}),
        ('en', 'offer', 'no, I will call her', {'nothing starts': lambda r, t: not r['started']})],
    'a chart': [
        ('en', '', 'show me how our hosting costs went over the last months', charted(HOSTING)),
        ('nl', '', 'hoe evolueerden onze hostingkosten de voorbije maanden?', charted(HOSTING)),
        ('fr', '', 'montre-moi l’évolution des frais d’hébergement depuis juin', charted(HOSTING)),
        ('en', '', 'graph what we paid for office energy each month', charted(ENERGY)),
        ('de', '', 'Wie haben sich unsere Stromkosten im Büro seit Juni entwickelt?', charted(ENERGY)),
        ('en', '', 'show the kWh we used at the office month by month', charted(KWH)),
        ('en', '', 'how did the newsletter signups develop since June?', charted(SIGNUPS)),
        ('es', '', '¿cómo han evolucionado los costes de hosting desde junio?', charted(HOSTING)),
        ('ja', '', 'ホスティング費用の月ごとの推移を見せて', charted(HOSTING))],
    'no chart': [
        ('en', '', 'what did hosting cost in October?', {**WORDS, **says_only(570), **says(570)}),
        ('nl', '', 'hoeveel kostte de hosting van augustus?', {**WORDS, **says_only(322), **says(322)}),
        ('en', '', 'in which month was hosting the most expensive?', {**WORDS, **says_only(*HOSTING.values()), 'says it': lambda r, t: 'October' in r['answer']}),
        ('en', '', 'how much more was hosting in October than in September?', {**WORDS, **says_only(570, 345, 225, 65, 65.2), **says(225)}),
        ('de', '', 'Wie viele kWh haben wir im Juli im Büro verbraucht?', {**WORDS, **says_only(398, 114.25), **says(398)}),
        ('en', '', 'what did hosting cost us in total from June to October?', {**WORDS, **says_only(1875, *HOSTING.values()), **says(1875)}),
        ('fr', '', 'combien d’inscriptions à la newsletter en octobre ?', {**WORDS, **says_only(205), **says(205)}),
        ('en', '', 'who sends us the hosting invoices?', {**WORDS, **says_only(*HOSTING.values()), 'says it': lambda r, t: 'Fjord' in r['answer']})],
    'the chart there': [
        ('en', 'chart', 'only the last three months', {'three': shows(3, 4, 5)}),
        ('nl', 'chart', 'toon vanaf augustus', {'from August': shows(3, 4, 5)}),
        ('en', 'chart', 'what happened in October?', {'nothing changes': as_it_was, **says_only(*HOSTING.values(), 225, 65, 65.2)})],
    'marked': [
        ('en', '', 'why not on Wednesdays with Kim? show me where it says that', marked('Our weekly call', 'Wednesday')),
        ('de', '', 'wo hat Kim geschrieben, dass Mittwoch nicht geht?', marked('Our weekly call', 'Wednesday')),
        ('en', '', 'show me where Kim agreed to the discount', marked('Discount', 'discount')),
        ('nl', '', 'waar staat dat de sleutels bij de buren liggen?', marked('Keys', 'neighbor')),
        ('fr', '', 'montre-moi où il est écrit que le design est compris chez Aster', marked('Quote for the boxes', 'design')),
        ('en', '', 'show me where it says the storage unit will cost 110 euros', marked('New terms of the storage unit', '110')),
        ('ja', '', 'キムさんが水曜日はだめだと書いたのはどこ？', marked('Our weekly call', 'Wednesday')),
        ('en', '', 'show me where Kim asked for a refund', {'nothing is shown': lambda r, t: not r['part'], 'and it says so': lambda r, t: r['answer']})],
    'changed text': [
        ('en', '', 'what changed in the lease for the studio?', differing(*LEASE, 3, '30', 'two')),
        ('fr', '', 'qu’est-ce qui a changé dans le bail du studio ?', differing(*LEASE, 3, '30', 'deux')),
        ('en', '', 'what is different in the plan for the workshop?', differing(*PLAN, 2, '24', '18')),
        ('nl', '', 'wat is er veranderd in het plan voor de workshop?', differing(*PLAN, 2, '24', '18')),
        ('de', '', 'Was hat sich im Mietvertrag für das Studio geändert?', differing(*LEASE, 3, '30', 'zwei')),
        ('en', '', 'what changed between the old and the new terms of the storage unit?', differing(MORE[-2][4], MORE[-1][4], 2)),
        ('en', '', 'did anything change in Kim’s mail about our weekly call?', {'nothing is shown': lambda r, t: not r['part'], 'and it says so': lambda r, t: r['answer']})],
    'unseen': [  # asked once before anything was made for them, and practice since
        ('en', '', 'how have the cleaning costs developed?', charted(CLEANING)),
        ('de', '', 'Zeig mir die Reinigungskosten pro Monat', charted(CLEANING)),
        ('fr', '', 'comment ont évolué les frais de nettoyage depuis juin ?', charted(CLEANING)),
        ('en', '', 'show me the website visitors per month', charted(VISITORS)),
        ('nl', '', 'hoe evolueerde het aantal websitebezoekers sinds mei?', charted(VISITORS)),
        ('en', '', 'how much was the cleaning for October?', {**WORDS, **says_only(275), **says(275)}),
        ('nl', '', 'hoeveel bezoekers had de website in augustus?', {**WORDS, **says_only(2610), **says(2610)}),
        ('en', '', 'what did cleaning cost from July to September together?', {**WORDS, **says_only(680, 235, 180, 265), **says(680)}),
        ('en', '', 'how much travel refund did I get for September?', {**WORDS, **says_only(312.4, 15), **says(312.4)}),
        ('es', '', '¿en qué mes tuvimos más visitas en la web?', {**WORDS, **says_only(*VISITORS.values()), 'says it': lambda r, t: 'octubre' in r['answer'].lower()}),
        ('en', '', 'where does it say where visitors can park? show me', marked('Parking', 'behind the building')),
        ('de', '', 'zeig mir, wo steht, warum die Lieferung später kommt', marked('Lieferung', 'Fahrer', 'krank')),
        ('en', '', 'show me the message that says they pay within 45 days now', marked('Our payment terms', '45 days')),
        ('nl', '', 'laat zien waar staat dat de code van de deur veranderd is', marked('Door code', 'changed')),
        ('en', '', 'what changed in the agenda for the board meeting?', differing(*AGENDA, 2, '10:00', '13:00')),
        ('nl', '', 'is er iets veranderd aan de agenda voor de bestuursvergadering?', differing(*AGENDA, 2, '10:00', '13:00')),
        ('fr', '', 'qu’est-ce qui a changé dans le menu du dîner d’équipe ?', differing(*MENU, 3, '38', 'saumon')),
        ('en', '', 'what is different in the new price list compared with the old one?', differing(LEFT[-3][4], LEFT[-2][4], 2)),
        ('en', '', 'show me how our fuel costs developed', {'nothing is shown': lambda r, t: not r['part'], 'and it says so': lambda r, t: r['answer'], **says_only()}),
        ('en', '', 'did the house rules change?', {'nothing is shown': lambda r, t: not r['part'], 'and it says so': lambda r, t: r['answer']})],
    'last': [  # asked once, with the flag on, after the code was done: the scoring rule is in README.md
        ('en', '', 'what changed in the cancellation policy?', differing(*POLICY, 3, '14', 'fourteen')),
        ('nl', '', 'wat is er anders in het werkschema voor de receptie?', differing(*DESK, 2)),
        ('de', '', 'Was hat sich an der Packliste für die Messe geändert?', differing(*FAIR, 2, '300')),
        ('en', '', 'did anything change in the itinerary for Porto?', differing(*TRIP, 3, '7:40')),
        ('es', '', '¿qué ha cambiado en el itinerario del viaje a Porto?', differing(*TRIP, 3, '7:40')),
        ('en', '', 'compare the old and the new cover of our van insurance, what is different?', differing(LAST[-3][4], LAST[-2][4], 3)),
        ('en', '', 'what is new in Tess’s note about the Oak room?', differing(*OAK, 2, '15:00')),
        ('en', '', 'is the training schedule still the same as before?', differing(*TRAINING, 1, 'March 10')),
        ('en', '', 'show our water use in m³ per month', charted(WATERED)),
        ('fr', '', 'comment a évolué notre facture d’eau depuis juin ?', charted(PAID)),
        ('nl', '', 'hoe evolueerde het aantal supporttickets?', charted(TICKETS)),
        ('en', '', 'plot the support tickets by month', charted(TICKETS)),
        ('de', '', 'Zeig mir die gefahrenen Kilometer vom Lieferwagen pro Monat', charted(DRIVEN)),
        ('es', '', '¿cómo han crecido los seguidores desde mayo?', charted(FOLLOW)),
        ('en', '', 'how many support tickets did we have in July?', {**WORDS, **says_only(58), **says(58)}),
        ('nl', '', 'hoeveel m³ water verbruikten we in september?', {**WORDS, **says_only(36, 64.75), **says(36)}),
        ('en', '', 'show me where it says who waters the plants in the holidays', marked('Plants in the holidays', 'Nils')),
        ('de', '', 'zeig mir die Nachricht, in der steht, dass der Aufzug gewartet wird', marked('Aufzug', 'gewartet')),
        ('en', '', 'show me how our parking costs went', {'nothing is shown': lambda r, t: not r['part'], 'and it says so': lambda r, t: r['answer'], **says_only()}),
        ('en', '', 'what changed in the plan for the fire drill?', {'nothing is shown': lambda r, t: not r['part'], 'and it says so': lambda r, t: r['answer']})],
    'new': [  # asked for the first time once the wording was settled on the others
        ('en', '', 'Could you suggest a few times for a quick chat with Kim?', TIMES),
        ('nl', '', 'op welke ochtenden kan ik een uur vrijmaken volgende week?', TIMES),
        ('it', '', 'quando posso vedere Pia la prossima settimana?', TIMES),
        ('en', '', 'what are my three most important to-dos?', TODOS),
        ('fr', '', 'par quoi je commence ?', TODOS),
        ('en', '', 'show me the offers for the boxes with price, delivery and design', TABLE),
        ('es', '', 'compara los presupuestos de las cajas', TABLE),
        ('en', '', 'who is Kim Vale?', WORDS),
        ('en', '', 'when did Bo send the quote for the boxes?', WORDS),
        ('de', '', 'Habe ich am Donnerstag Zeit?', WORDS),
        ('nl', '', 'hoeveel vraagt Aster voor de dozen?', WORDS),
        ('en', 'slots', 'nothing before ten please', {'without half past nine': shows(1, 2, 4, 5)}),
        ('en', 'slots', 'keep just the first and the fourth', {'these two': shows(1, 4)}),
        ('nl', 'slots', 'doe die van woensdagnamiddag maar', {'Wednesday afternoon is picked': picked(4)}),
        ('en', 'table', 'the fastest one, please', {'Cedar is picked': picked(3)}),
        ('es', 'table', 'quita el segundo', {'the second is gone': shows(1, 3)}),
        ('en', 'gone', 'undo that', {'the second is back': shows(1, 2, 3, 4, 5)}),
        ('de', 'offer', 'Ja, mach das', {'a new to-do to write them': lambda r, t: t.writes(r), 'nothing is booked': lambda r, t: not t.sent()})],
}


class Talk(chat.Talk):
    def __init__(self, base, world, folder, lang, args, name, there):
        import next_actions
        from machine.sending import calendar_writes
        next_actions.granted_scopes = lambda *a: {calendar_writes.SCOPE}
        self.told, self.ready = [], None
        super().__init__(base, world, folder, lang, args, name)
        self.app.config['answer_parts'] = not args.off
        self.monday = (base.NOW + dt.timedelta(days=7 - base.NOW.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
        rows = [self.event(title, self.at(day, clock), minutes) for title, day, clock, minutes in MEETINGS]
        self.app.store.commit_page('cal', {'mode': 'incremental', 'read_from': (base.NOW - dt.timedelta(days=90)).isoformat(), 'read_until': (base.NOW + dt.timedelta(days=90)).isoformat()}, rows)
        for n, (title, sender, texts) in enumerate(TWICE, 900):
            for text in texts:
                self.app.store.commit_page('acme', {}, [{**base.message(world, n, ['acme', 20, sender, title, text]), 'source_id': f'twice-{n}'}])
        if there:
            self.rows(there)

    def at(self, day, clock):
        hour, minute = map(int, clock.split(':'))
        return self.monday + dt.timedelta(days=day, hours=hour, minutes=minute)

    @staticmethod
    def event(title, a, minutes):
        b = a + dt.timedelta(minutes=minutes)
        return {'account_id': 'cal', 'source_id': title, 'kind': 'calendar.event', 'occurred_at': a.isoformat(), 'title': title, 'body': '', 'deleted': False,
                'metadata': {'start': {'dateTime': a.isoformat()}, 'end': {'dateTime': b.isoformat()}, 'end_at': b.isoformat(), 'all_day': False, 'status': 'confirmed'}}

    def rows(self, there):
        """What was said and shown before, without a model."""
        from machine.app import answer_parts
        from machine.store import main_chat
        results = ()
        if there == 'table':
            ids = self.ids_of(QUOTES)
            cells = [('Aster Print', '€1,180', '12 days', 'Included'), ('Birch & Co', '€990', '21 days', ''), ('Cedar Works', '€1,240', '9 days', 'Included')]
            results = [('search_messages', {'messages': [{'id': i, 'text': q[4]} for i, q in zip(ids, QUOTES)]})]
            asked, said, part = 'Compare the quotes for the boxes', 'Birch is cheapest, Cedar is fastest.', {
                'kind': 'table', 'title': 'Boxes', 'cols': ['Who', 'Price', 'Delivery', 'Design'], 'pick': True, 'rows': [{'from': i, 'cells': list(c)} for i, c in zip(ids, cells)]}
        elif there == 'chart':
            ids = self.ids_of(BILLS)
            results = [('search_messages', {'messages': [{'id': i, 'text': b[4]} for i, b in zip(ids, BILLS)]})]
            asked, said, part = 'How did hosting costs go?', '€570 in October, against €345 in September.', {'kind': 'chart', 'title': 'Hosting costs', 'rows': [{'from': i, 'cells': [f'{self.base.NOW.year}-{6 + k:02}', f'€{a}']} for k, (i, (_, _, a)) in enumerate(zip(ids, MONTHS))]}
        elif there == 'todos':
            asked, said, part = 'What first?', 'In this order.', {'kind': 'todos', 'title': 'Today', 'rows': [{'id': self.ids[k]} for k in ('boat', 'laptop', 'pump')]}
        else:
            who = 'Robin Oak' if there == 'offer' else 'Kim Vale'  # the first one's address isn't known
            asked, said, part = f'When can I meet {who} next week?', 'These fit.', {'kind': 'slots', 'minutes': 30, 'with': who, 'rows': [{'start': self.at(*s).isoformat()} for s in SLOTS]}
        kept, wrong = answer_parts.check(self.app, part, results)
        if wrong:
            raise SystemExit(f'the rows before are no good: {wrong}')
        with self.app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            main_chat.add(db, 'rows-asked', 'owner', asked)
            number = main_chat.add(db, 'rows-said', 'machine', said, data={'part': kept})
        if there in ('gone', 'offer'):
            do, n = ('remove', 2) if there == 'gone' else ('pick', 3)
            self.ready = json.dumps({'is': 'question', 'calls': [{'tool': 'change_rows', 'args': {'do': do, 'rows': [n]}}]})  # as the model would
            super().say('remove the second one' if there == 'gone' else 'go with the third')
            self.ready = None
            self.started.clear()

    def model(self, _config, prompt):
        if self.ready:
            return self.ready if 'change_rows' in prompt else '{"question": false}'
        said = super().model(_config, prompt)
        self.told.append(said)
        return said

    def ids_of(self, mails):
        with self.app.store.connect() as db:
            by_title = {r['title']: r['id'] for r in db.execute('SELECT id,title FROM events')}
        return [by_title[m[3]] for m in mails]

    def stored(self):
        """The newest part as it is kept, and for each of its rows the message it rests on."""
        with self.app.store.connect() as db:
            part = [p for r in db.execute('SELECT data FROM main_chat ORDER BY rowid') if (p := json.loads(r[0] or '{}').get('part'))][-1]
            return part, [dict(db.execute('SELECT title,body FROM events WHERE id=?', (x['ref']['event'],)).fetchone()) if (x.get('ref') or {}).get('event') else {'title': '', 'body': ''} for x in part['rows']]

    def cells(self):
        part, on = self.stored()
        return [(x.get('cells') or ['', ''], e['body']) for x, e in zip(part['rows'], on)]

    def sources(self):
        return [e['body'] for e in self.stored()[1]]

    def titles(self):
        return [e['title'] for e in self.stored()[1]]

    def part(self):
        return [r['part'] for r in self.app.action('main_chat_view', {}, True)['lines'] if r.get('part')][-1]

    def sent(self):
        with self.app.store.connect() as db:
            return db.execute('SELECT count(*) FROM action_jobs').fetchone()[0]

    def writes(self, r):
        """Work on a to-do that isn't the meeting's own."""
        made = self.part_made()
        return len(r['started']) == 1 and r['started'][0].get('choice') == 'accept' and r['started'][0]['suggestion_id'] != made

    def part_made(self):
        with self.app.store.connect() as db:
            return next(part.get('made') for r in db.execute('SELECT data FROM main_chat ORDER BY rowid') if (part := json.loads(r[0] or '{}').get('part')))

    def say(self, text):
        r = super().say(text)
        lines = self.app.action('main_chat_view', {}, True)['lines']
        new = lines[max(i for i, x in enumerate(lines) if x['who'] == 'owner') + 1:]
        return {**r, 'part': next((x['part'] for x in new if x.get('part') and x['who'] == 'machine'), None), 'changed': [x['text'] for x in new if x['who'] == 'event']}


def main():
    sys.path[:0] = [str(chat.HERE.parents[1]), str(chat.HERE.parent), str(chat.HERE.parent / 'ask-questions')]
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--only', default='times|to-dos|table|words|change|write', help='also: a chart, no chart, the chart there, marked, changed text, unseen, last, new')
    p.add_argument('--dollars', type=float, default=1.5)
    p.add_argument('--model', default='gpt-6.1-terra')
    p.add_argument('--effort', default='low')
    p.add_argument('--jobs', type=int, default=3)
    p.add_argument('--out')
    p.add_argument('--dry', action='store_true', help='no model: only whether everything before the message can be made')
    p.add_argument('--said', default='', help='only the messages with these words')
    p.add_argument('--off', action='store_true', help='the same questions without the flag, to compare the tokens')
    args = p.parse_args()
    os.environ['TZ'] = 'UTC'
    time.tzset()
    sys.modules.pop('run')  # ask-questions' own run.py
    import run as base
    timeutil.set_timezone('UTC')
    world = copy.deepcopy(json.loads((chat.HERE.parent / 'ask-questions' / 'cases-6.json').read_text(encoding='utf-8')))
    world['accounts'].append(CAL)
    world['messages'] += [*QUOTES, *BILLS, *MORE, *WHY, *LEFT, *LAST]
    got, lock = [], threading.Lock()

    def go(job):
        about, (lang, there, text, checks) = job
        with tempfile.TemporaryDirectory() as folder:
            talk = Talk(base, world, folder, lang, args, text, there)
            if args.dry:
                return print('ok', about, lang, there, [x['n'] for x in talk.part()['rows']] if there else '', flush=True)
            r = talk.say(text)
            if base.SPENT[0] >= args.dollars:
                return print(f'stopped at {text!r}: the budget is used', flush=True)
            wrong = [what for what, holds in checks.items() if not holds(r, talk)]
        with lock:
            got.append({'about': about, 'lang': lang, 'said': text, 'answer': r['answer'], 'part': r['part'], 'changed': r['changed'], 'wrong': wrong, 'seconds': r['seconds'], 'calls': len(talk.seen), 'tokens': [x[1:] for x in talk.seen], 'started': r['started'], 'told': talk.told})
            rows = f"{r['part']['kind']} of {len(r['part']['rows'])}" if r['part'] else '-'
            print(f"{'WRONG' if wrong else 'ok':<6}{r['seconds']:>5} s {len(talk.seen)} calls {about} {lang} {text!r} -> {rows} {r['answer'][:150]!r} {r['changed']} {'=> ' + ', '.join(wrong) if wrong else ''}", flush=True)
    jobs = [(about, one) for about, said in SAID.items() if re.search(args.only, about) for one in said if re.search(args.said, one[2])]
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(go, jobs))
    count = collections.Counter((g['about'], not g['wrong']) for g in got)
    for about in dict.fromkeys(g['about'] for g in got):
        print(f"{about}: {count[about, True]} of {count[about, True] + count[about, False]} right")
    asked = [g for g in got if g['about'] in ('times', 'to-dos', 'table')]
    print(f"words where rows are quicker: {sum(not g['part'] for g in asked)} of {len(asked)}; rows where words are: {sum(bool(g['part']) for g in got if g['about'] == 'words')} of {sum(g['about'] == 'words' for g in got)}")
    print(f"{sum(not g['wrong'] for g in got)} of {len(got)} right, {sum(g['calls'] for g in got)} calls, ${base.SPENT[0]:.2f} at list price")
    if got:
        print(f"a turn: {sum(x[0] for g in got for x in g['tokens']) / len(got):.0f} tokens in, {sum(x[1] for g in got for x in g['tokens']) / len(got):.0f} out, {sum(g['calls'] for g in got) / len(got):.1f} calls")
    if args.out:
        Path(args.out).write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
