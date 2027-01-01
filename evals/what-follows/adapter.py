"""What follows from a change, for the runner of evals/proactive (--part c --with adapter, this folder on PYTHONPATH): its booking mails are
read as the app does, then each change goes from the code to the lines of a to-do.

Not as in the app: the look has no tools, and no preparation runs, so who a line would write to is the other one in the message it rests on."""
import json

import timeutil

LOOKS = 12  # of one moment


def play(app, part, now, ask):
    if part != 'c':
        return
    import run
    from machine import steps_apart
    from machine.knowledge import trip_notes
    from machine.routines import consequences
    from machine.store import findings, matters
    # Its to-dos have lines findings.show doesn't take, so they are told to the runner here and its own ear is left out
    kept = findings.add, findings.show
    findings.add, findings.show = (getattr(getattr(f, '__self__', None), name, f) for f, name in zip(kept, ('add', 'show')))
    app.config.update(consequences=True, trip_line=True)
    app.background_pause = lambda **more: None
    app.trip_extract_model = app.first_pass_model = ask
    app.finding_model = lambda config, text: _json(ask(text))
    app.finding_ask = lambda area, message, schema: _look(ask, message, schema)
    steps_apart.finder = lambda store, name, *given: _finder(store, consequences, given)
    try:
        _bookings(app, trip_notes)
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not findings.state(db, 'consequences', 'on'):
                findings.set_state(db, 'consequences', 'on', (now - consequences.INSTEAD).isoformat())
        seen = set()
        for _ in range(LOOKS):
            change = app.consequences_next()
            if not change or change['key'] in seen:
                break
            seen.add(change['key'])
            end = app._consequences(change)
            print(f"  {now:%m-%d %H:%M} {change['kind']} rows={len(change['rows'])} {end}")
            if end in ('shown', 'again'):
                _told(app, run, matters, change)
    finally:
        findings.add, findings.show = kept


def _bookings(app, trip_notes):
    while True:
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            news = trip_notes.follows(db, timeutil.now()[:10])
            looked = trip_notes.look(db, news=news)
            trip_notes.collect(db, looked, news)
        if looked[2] is None:
            break
    while rows := app.store.first_pass_due():  # a new mail the small first-pass model calls a booking is read too, as in the app
        with app.store.connect() as db:
            own = app.store.review_own_addresses(db)
        app.first_pass_run(rows, ('eval', 'off'), own)
        if app.__dict__.get('_first_pass_next'):  # it failed
            break
    for _ in range(20):
        with app.store.connect() as db:
            if not trip_notes.waiting(db):
                break
        app.trip_extract_run()


def _json(text):
    return text[text.find('{'):text.rfind('}') + 1]


def _look(ask, message, schema):
    try:
        return {'ok': True, 'answer': json.loads(_json(ask(f'{message}\n\nANSWER, in JSON Schema:\n{json.dumps(schema, ensure_ascii=False)}'))), 'reason': None}
    except ValueError:
        return {'ok': False, 'answer': None, 'reason': 'no_answer'}


def _finder(store, consequences, given):
    with store.connect() as db:
        return consequences.look(db, *given)


def _told(app, run, matters, change):
    from machine.routines import consequence_look
    with app.store.connect() as db:
        finding = app._seen(db)[change['key']]['finding']
        sid, _ = matters.of_finding(db, finding)
        row = db.execute('SELECT title,body,event_ids FROM suggestions WHERE id=?', (sid,)).fetchone()
        rests = {r['id']: r['event_id'] for r in db.execute('SELECT id,event_id FROM finding_parts WHERE finding_id=?', (finding,))}
        steps = []
        for x in matters.lines(db, sid):
            e = rests.get(x['id']) and db.execute('SELECT metadata,kind FROM events WHERE id=?', (rests[x['id']],)).fetchone()
            m = json.loads(e['metadata'] or '{}') if e else {}
            guests = [a['email'] for a in m.get('attendees') or () if not a.get('self')]
            who = guests or [consequence_look._person(m).rpartition('<')[2].rstrip('>')]
            steps.append({'to': [w for w in who if w] if not x['ask'] else [], 'text': f"{x['text']} {x['step']}", 'sure': not x['ask'], 'event_ids': [rests[x['id']]] if rests.get(x['id']) else []})
    run.showed(row['title'], row['body'], json.loads(row['event_ids'] or '[]'), steps)
