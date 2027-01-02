"""What follows from a change (machine/store/matters.py), the sandbox states `changes` and `changes-many`: made-up to-dos with a line per thing
the change touches, each with its step prepared. A flight that lands later, a meeting that moved into another, a date that was promised
to three people; `changes-many` has one with eight lines. Written through the app's own code; no model runs."""
import datetime as dt
import hashlib
import json
import types


def load(store, config, base, many=False):
    import next_actions
    from ahead import mail
    from load import insert_events
    from machine.knowledge import trip_notes
    from machine.sending import calendar_writes
    from machine.store import findings
    config['consequences'] = True
    findings.CHANGES_A_DAY = findings.CHANGES_OPEN = 9  # all at once, where a Machine shows two a day and four open
    app = types.SimpleNamespace(store=store, config=config)
    day = lambda n: (base + dt.timedelta(days=n)).astimezone().date()
    said = lambda n: f'{day(n):%A}'

    def revised(action, part):
        action = {**{k: v for k, v in action.items() if k != 'revision'}, 'part': part}
        return {**action, 'revision': hashlib.sha256(next_actions.canonical(action).encode()).hexdigest()[:12]}

    def write(account, to, name, subject, body):
        sender = next(a['email'] for a in config['accounts'] if a['id'] == account)
        return {'kind': 'email', 'account_id': account, 'from': sender, 'to': [to], 'cc': [], 'bcc': [], 'subject': subject,
                'label': f'Send to {name}', 'to_name': name, 'body': body}

    def whatsapp(name, body):
        return {'kind': 'whatsapp', 'account_id': 'home-whatsapp', 'chat': '32470000001@s.whatsapp.net', 'chat_name': name, 'to_name': name, 'label': f'Send to {name}', 'body': body}

    def moved(event_id, account, title, when, start, end):
        row = {'account_id': account, 'source_id': 'sandbox:flight', 'title': title, 'start': when[0], 'end': when[1], 'all_day': False, 'guests': []}
        return calendar_writes.validate({'kind': 'calendar', 'op': 'update', 'event': event_id, 'start': start, 'end': end}, config, {event_id: row})

    from machine.routines import consequence_look

    def make(key, account, area, title, line, source, lines):
        """source: the mail that says it; lines: [(text, the step or None for a question)]."""
        with store.connect() as db:
            event = insert_events(db, [source], base)[source['key']]
            fid = findings.add(db, 'consequences', 'change', area, {'title': title, 'why': line, 'line': title, 'quotes': []}, [event], 3, True, matter=key)
            findings.looked(db, fid, True, 3, True)
            db.commit()
        sid = findings.show(app, fid, 'change:' + fid, ahead=False)
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            ids = findings.keep_parts(db, fid, [{'text': {k: v for k, v in text.items() if k in ('text', 'picks')} if isinstance(text, dict) else {'text': text}, 'sure': 'certain' if step else 'maybe', 'event_id': event, 'ref': None} for text, step in lines])
        steps = [revised(step(event) if callable(step) else step, part) for (_, step), part in zip(lines, ids) if step]
        if not steps:
            return fid
        store.code_draft(sid, {'kind': 'menu', 'actions': steps} if len(steps) > 1 else steps[0], line)
        return fid

    fly = day(3)
    at = lambda hour, minute=0, on=None: f'{on or fly}T{hour:02d}:{minute:02d}:00+00:00'
    flight = mail('change:flight', 25, 'work-gmail', 'Your flight to Lisbon has a new time', 'Example Air <bookings@air.example>',
                  'Your flight EX 412 to Lisbon now leaves at 20:50 and lands at 23:40.')
    hotel = ('The hotel desk closes at 22:00. Tell them you arrive around 00:30.',
             write('work-gmail', 'desk@hotel-rua.example', 'Hotel Rua', 'Late arrival, booking 88213',
                   f'Hello,\n\nMy flight was moved, so I will arrive around 00:30 on the night of {said(3)}. Can you keep the room and tell me how I get in?\n\nThank you,\nAlex'))
    dinner = ('Dinner with Inês at 20:30 won’t work. Ask her to move it to the next evening.',
              whatsapp('Inês', f'Hi Inês, my flight lands at 23:40 now, so dinner on {said(3)} won’t work. Does {said(4)} at 20:30 suit you?'))
    calendar = ('Your calendar still has the flight landing at 19:40.',
                lambda event: moved(event, 'work-calendar', 'Flight to Lisbon, EX 412', (at(16, 50), at(19, 40)), at(20, 50), at(23, 40)))
    short_night = (f'Is the 9:00 meeting on {said(4)} still fine? You get to the hotel around 00:30.', None)
    if many:
        more = [('The car desk closes at 21:00. Ask them to keep the car until the morning.',
                 write('work-gmail', 'lisbon@cars.example', 'Example Cars', 'Pick-up in the morning, booking C-771', f'Hello,\n\nMy flight lands at 23:40. Can I pick up the car on {said(4)} at 8:00 instead?\n\nThank you,\nAlex')),
                ('The transfer waits for you at 20:00. Ask them to come at 23:55.',
                 write('work-gmail', 'ride@transfer.example', 'Example Transfer', 'New pick-up time', 'Hello,\n\nMy flight now lands at 23:40. Can you pick me up at 23:55?\n\nThank you,\nAlex')),
                ('Tomas expects you at the office drinks at 21:00.',
                 write('work-gmail', 'tomas@lumenlabs.example', 'Tomas', 'I won’t make the drinks', f'Hi Tomas,\n\nMy flight lands at 23:40, so I won’t make the drinks. See you on {said(4)}.\n\nAlex')),
                ('Mila sees you before the workshop, at 8:15.',
                 write('work-gmail', 'mila@northwindanalytics.example', 'Mila', 'A bit later on the day', f'Hi Mila,\n\nI land late the evening before. Can we meet at 8:45 instead of 8:15 on {said(4)}?\n\nAlex')),
                ('Home expects a call at 20:30.', whatsapp('Sam', 'I’m in the air until 23:40 now, so I’ll call you in the morning.'))]
        make('flight', 'work-gmail', 'work', 'Your flight to Lisbon now lands at 23:40', 'That is 4 hours later. This goes with it:', flight, [hotel, dinner, calendar, *more])
        # And one that is canceled: nothing is sure, so each thing is a question with its own choices
        off = {'kind': 'booking_canceled', 'event_id': None, 'booking': {'type': 'flight', 'to': 'Porto'}, 'now': None}
        make('canceled', 'home-gmail', 'personal', 'Your flight to Porto was canceled', 'This goes with it:',
             mail('change:canceled', 20, 'home-gmail', 'Your flight is canceled', 'Example Air <bookings@air.example>', 'Your flight EX 30 to Porto is canceled. We can book you on another flight for free.'),
             [(consequence_look.after_all(off, 'Example Air books you on another flight for free.'), None),
              ({'text': f'Casa Douro is free to cancel until {day(9):%b} {day(9).day}. What should happen to it?', 'picks': consequence_look.choices({'what': 'booking'})}, None),
              ({'text': f'Inês counts on {day(12):%b} {day(12).day}. What should she hear?', 'picks': consequence_look.choices({'what': 'told'})}, None)])
        return
    make('flight', 'work-gmail', 'work', 'Your flight to Lisbon now lands at 23:40', 'That is 4 hours later. This goes with it:', flight, [hotel, dinner, calendar, short_night])
    # The same flight at home: what it runs into there is a to-do of its own, which only the owner's dashboard says the flight of
    home = make('dinner', 'home-gmail', 'personal', 'Dinner with Nora no longer fits', 'Ask Nora for another evening.',
                mail('change:dinner', 200, 'home-gmail', 'Dinner', 'Nora Lind <nora@family.example>', f'Dinner is at 21:30 on {said(3)}, we wait for you before we order!'),
                [(f'Dinner with Nora, {day(3):%b} {day(3).day}, 21:30', write('home-gmail', 'nora@family.example', 'Nora', 'Re: Dinner', f'Hi Nora,\n\nI can’t make dinner at 21:30 on {said(3)} after all. Does {said(4)} work for you?\n\nAlex'))])
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        event = db.execute('SELECT id FROM events WHERE source_id=?', ('sandbox:' + flight['key'],)).fetchone()[0]
        now = {'start': f'{fly}T20:50', 'end': f'{fly}T23:40'}
        trip_notes.keep(db, event, 'work-gmail', base.isoformat(), [{'type': 'flight', 'code': 'EX412', 'number': 'EX 412', 'to': 'Lisbon', **now}])
        findings.set_state(db, 'consequences', 'seen', json.dumps({'home': {'finding': home, 'other': event, 'now': now, 'at': base.isoformat()}}))
        db.commit()
    make('meeting', 'work-gmail', 'work', f'The board meeting moved into your call with Mila', f'Both are now on {said(5)} at 14:00.',
         mail('change:meeting', 50, 'work-gmail', 'Updated invitation: Board meeting', 'Priya Raman <priya@lumenlabs.example>', f'The board meeting is now on {said(5)} from 14:00 to 16:00.'),
         [('Offer Mila 16:30 that day, or the morning after.',
           write('work-gmail', 'mila@northwindanalytics.example', 'Mila', 'Our call this week', f'Hi Mila,\n\nSomething moved on my side, so I can’t make our call on {said(5)} at 14:00. Does 16:30 that day work, or {said(6)} morning?\n\nBest,\nAlex'))])
    # A family evening on another day: the coach is asked, and who would babysit is a question with the choices for it
    fourth, fifth = (f'{day(n):%b} {day(n).day}' for n in (4, 5))
    make('evening', 'home-gmail', 'personal', f'Parents evening is now on {fifth}, 19:00', f'It was on {fourth}, 19:00. This goes with it:',
         mail('change:evening', 35, 'home-gmail', 'Parents evening: new date', 'Oak School <office@oakschool.example>', f'The parents evening moves to {said(5)}, at 19:00.'),
         [('Swimming is at the same time. Ask Coach Bram to move it?', write('home-gmail', 'bram@swim.example', 'Bram', f'Swimming on {said(5)}', f'Hi Bram,\n\nWe have the parents evening on {said(5)} at 19:00. Can Mila swim with the Friday group this once?\n\nAlex')),
          ({'text': f'Can Nina babysit on {fifth} instead of {fourth}?', 'picks': consequence_look._picks('hear')}, None)])
    new, old, demo = (f'{d:%B} {d.day}' for d in (day(27), day(20), day(21)))
    make('release', 'work-gmail', 'work', f'The export release is now on {new}', f'It was on {old}. This goes with it:',
         mail('change:release', 90, 'work-gmail', 'Export release: new date', 'Tomas Lind <tomas@lumenlabs.example>', f'We need one more week for the exports. The release is now on {new}.'),
         [(f'{name} {why}. Tell {who} the new date?', write('work-gmail', address, name, subject, f'Hi {name},\n\nI told you the export release would be there on {old}. It is now planned for {new}, a week later.{extra}\n\nBest,\nAlex'))
          for name, who, why, address, subject, extra in (
              ('Mila', 'her', 'starts her rollout that day', 'mila@northwindanalytics.example', 'Export release: a week later', ' Shall we move the start of your rollout with it?'),
              ('Jonah', 'him', 'waits for it to connect his reports', 'jonah@glasswingapps.example', 'Export release: a week later', ''),
              ('Wren', 'her', 'has it in her pilot plan', 'wren@brightpath.example', 'Export release: a week later', ''))]
         + [(f'Do you still want to show the exports in the demo on {demo}?', None)])
    # A new account number is never passed on before they checked it
    make('account', 'work-gmail', 'work', 'Is this really new: the account ending in 2204?', 'Check it with them by phone before you pass it on.',
         mail('change:account', 110, 'work-gmail', 'Our bank account', 'Tomas Lind <tomas@lumenlabs.example>', 'All payments now go to the account ending in 2204, no longer to the one ending in 7731.'),
         [({'text': 'Wren has the old one. Pass the new one on?', 'picks': consequence_look._picks('pass_on')}, None)])
