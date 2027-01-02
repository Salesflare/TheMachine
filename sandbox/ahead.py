"""Features still behind a flag (machine/feature_flags.py), each a sandbox state named after its flag, with a made-up day for it:

    trip_line       the line above the to-dos about the Lisbon trip
    school_days     a closed day, a trip and a day that needs something, from a school's and a club's mail
    chat_plans      dinner agreed in a chat, offered for the calendar
    spam_auto       what Spam cleanup moved to spam by itself, on its routine's card
    detail_sources  where the details on Mila's page come from
    admin           the Admin page: what is on its way, what can go back, and everything bought
    morning_story   this morning's digest as a story, from the line above the to-dos
    look_further    three to-dos from older messages nobody came back to: a promise, a refund, a question
    takeover        work that keeps coming back: this month's piece with the line under it, and one that wasn't used and paused itself

`all` has only those that are on for everyone (on_for_everyone), so the site's demo, recorded from `all`, shows a feature
from the release that turns its flag on. All of it goes through the app's own code; no model runs."""
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(1, str(ROOT))
from machine import feature_flags  # noqa: E402 - reads no config, so it may come before the sandbox's HOME

FLAGS = ('trip_line', 'school_days', 'chat_plans', 'spam_auto', 'detail_sources', 'admin', 'morning_story', 'look_further', 'takeover')
DAY = 24 * 60


def on_for_everyone():
    return {flag for flag in FLAGS if feature_flags.on({}, flag)}


def load(store, config, base, states):
    """Turns on the flags of these states and loads what each shows. Before the Graph is built again (load.load)."""
    flags = [flag for flag in FLAGS if flag in states]
    config.update(dict.fromkeys(flags, True))
    for flag in flags:
        if flag in LOADERS:
            LOADERS[flag](store, config, base)
    return bool(flags)


def app_of(store, config):
    from machine.sources import calendar_ahead
    return type('SandboxApp', (), {'store': store, 'config': config,
                                   'calendar_ahead': lambda self, *_, **how: calendar_ahead.Found()})()  # no calendar to ask here


def mail(key, minutes, account, title, sender, body, **meta):
    to = 'alex@lumenlabs.example' if account.startswith('work') else 'alex.morgan@mail.example'
    return {'key': key, 'account_id': account, 'kind': 'gmail.message', 'minutes_ago': minutes, 'title': title, 'body': body,
            'metadata': {'from': sender, 'to': to, 'labels': ['INBOX'], 'thread_id': 't-' + key.replace(':', '-'), 'message-id': f'<{key.replace(":", ".")}@mail.example>',
                         'source_url': 'https://mail.example/#inbox/t-' + key.replace(':', '-'), **meta}}


def load_school(store, config, base):
    """Three mails and what a reading of them gives (machine/app/school_days.py): a closed day on a work day, a trip that needs a packed lunch, and
    a match sent on by the other parent."""
    from load import insert_events
    from machine.app.school_days import SchoolDaysApp
    from machine.knowledge import school_days
    at = lambda n: (base + dt.timedelta(days=n)).date()
    closed = next(d for d in map(at, range(2, 9)) if d.weekday() < 5)
    trip = next(d for d in map(at, range((closed - base.date()).days + 1, 12)) if d.weekday() < 5)
    match, words = next(d for d in map(at, range(1, 9)) if d.weekday() == 5), lambda d: d.strftime('%A, %B ') + str(d.day)
    says = [('school:closed', 'No school on ' + closed.strftime('%A'), 'Maple Street School <no-reply@maple-school.example>', f'Dear parents, on {words(closed)} there is no school: the teachers have a training day.',
             {'kind': 'closed', 'place': 'school', 'what': 'Teacher training day', 'who': None, 'start': closed, 'time': None, 'needs': []}),
            ('school:trip', 'Class 3B goes to the farm', 'Maple Street School <no-reply@maple-school.example>', f'On {words(trip)} class 3B visits Willow Farm. Please pack a lunch. We leave at 8:45.',
             {'kind': 'activity', 'place': 'school', 'what': 'Trip to Willow Farm', 'who': 'class 3B', 'start': trip, 'time': '08:45', 'needs': [{'what': 'Pack a lunch', 'by': None}]}),
            ('school:match', 'Fwd: Saturday\'s match', 'Jamie Morgan <jamie@mail.example>', f'Can you take this one?\n\n---------- Forwarded message ---------\nFrom: Riverside Juniors\n\nUnder 9s: match on {words(match)} at 10:00, home.',
             {'kind': 'activity', 'place': 'club', 'what': 'Football match, home', 'who': 'Under 9s', 'start': match, 'time': '10:00', 'needs': []})]
    with store.connect() as db:
        ids = insert_events(db, [mail(key, 60 * (n + 1), 'home-gmail', title, sender, body) for n, (key, title, sender, body, _) in enumerate(says)], base)
        for key, _, _, _, day in says:
            school_days.mark(db, [(ids[key], 'home-gmail', base.isoformat())], school_days.WAIT, base.isoformat())
            day = {**day, 'start': day['start'].isoformat(), 'end': day['start'].isoformat(), 'noted': None}
            school_days.keep(db, [{'id': ids[key]}], ({ids[key]: [day]}, []), base.isoformat())
    app = type('SandboxSchool', (SchoolDaysApp,), {'store': store, 'config': config})()
    app.school_todos()


def load_plan(store, config, base):
    """Dinner with Elise, agreed on WhatsApp for the day after tomorrow, as a review's answer has it (machine/app/plan_todos.py), and the other time
    she suggested after that (plan_later.py)."""
    from load import insert_events
    from machine.app import plan_later, plan_todos
    from machine.sending import calendar_writes
    day = (base + dt.timedelta(days=2)).date()
    name = day.strftime('%A')
    ask, yes = f'Dinner on {name} at 19:30? Trattoria Sole has a table by the window.', 'Sounds good, see you there!'
    chat = {'chat_name': 'Elise Marchetti', 'chat_id': 'elisemarchetti', 'group': False}
    with store.connect() as db:
        ids = insert_events(db, [
            {'key': 'plan:0', 'account_id': 'home-whatsapp', 'kind': 'whatsapp.message', 'minutes_ago': 95, 'title': 'Elise Marchetti', 'body': ask,
             'metadata': {**chat, 'from_me': False, 'sender_display': 'Elise Marchetti', 'message_id': 'wa-plan-0'}},
            {'key': 'plan:1', 'account_id': 'home-whatsapp', 'kind': 'whatsapp.message', 'minutes_ago': 88, 'title': 'Elise Marchetti', 'body': yes,
             'metadata': {**chat, 'from_me': True, 'sender_display': 'Alex Morgan', 'message_id': 'wa-plan-1'}}], base)
        later = insert_events(db, [{'key': 'plan:2', 'account_id': 'home-whatsapp', 'kind': 'whatsapp.message', 'minutes_ago': 41, 'title': 'Elise Marchetti',
                                    'body': '8 would be even better for me', 'metadata': {**chat, 'from_me': False, 'sender_display': 'Elise Marchetti', 'message_id': 'wa-plan-2'}}], base)
    kept = calendar_writes.may_write
    calendar_writes.may_write = lambda *a, **k: True  # the made-up calendars take a change; no sign-in to ask
    try:
        made = plan_todos.keep(app_of(store, config), [{'event_id': ids['plan:1'], 'what': 'Dinner with Elise', 'where': 'Trattoria Sole', 'day': day.isoformat(),
                                                        'weekday': name[:3], 'time': '19:30', 'asked': f'Dinner on {name} at 19:30', 'yes': 'Sounds good'}],
                               set(ids.values()), base)
        moved = plan_later.keep(app_of(store, config), [{'offer': made[0], 'time': '20:00', 'said': '8 would be even better', 'only_suggested': True}], set(later.values()), base) if made else []
    finally:
        calendar_writes.may_write = kept
    if len(made) != 1 or moved != made:
        raise SystemExit('sandbox: the plan from a chat made no to-do')


SPAM = (('Growth Rocket', 'nina@growthrocket.example', 'Get 40 new leads a week, guaranteed', 'pitch', 70),
        ('Parcel Service', 'notice@parcel-hold.example', 'Your parcel is on hold: pay the $1.99 fee', 'phishing', 190),
        ('Global Business Register', 'billing@global-register.example', 'Invoice 88213: your yearly registry listing', 'invoice', 560),
        ('Ranking Pros', 'tom@rankingpros.example', 'Your site is missing from page one', 'again', 1330),
        ('Crypto Desk', 'win@crypto-desk.example', 'You have been picked for our winners list', 'scam', 1900))


def load_spam(store, config, base):
    """Spam cleanup, added last week, and what it moved to spam by itself since (machine/routines/spam_auto.py)."""
    from load import insert_events, stamp
    from machine.routines import core as routines
    from machine.routines import spam_auto, templates
    now = base.replace(tzinfo=None)
    template = templates.TEMPLATES['spam']['auto']
    with store.connect() as db:
        spam_auto.ensure(db)
        ids = insert_events(db, [mail(f'spam:{n}', minutes, 'work-gmail', title, f'{name} <{address}>', f'Hello,\n\n{title}. Reply today to find out more.\n\n{name}', labels=['SPAM'])
                                 for n, (name, address, title, _, minutes) in enumerate(SPAM)], base)
        for n, (_, address, _, kind, minutes) in enumerate(SPAM):
            spam_auto.claim(db, {'event': ids[f'spam:{n}'], 'account': 'work-gmail', 'address': address}, kind, stamp(minutes - 25, base), stamp(DAY, base))
        routine = routines.create(db, template['words'], routines.HOURLY, now.date(), '09:00', now, stamp(8 * DAY, base), name='Spam cleanup', origin='template:spam')
        run = routines.begin(db, routine, 'event:sandbox:spam', stamp(45, base))
        routines.finish(db, run, 'nothing', stamp(44, base), why='Moved 1 to spam. Nothing worth a look.')


def load_details(store, config, base):
    """What four sources say about Mila, one of them changed last month and one not agreeing (machine/people/detail_page.py)."""
    from load import stamp
    from machine.sources import enrichment
    enrichment.detail_sources_step(store.connect, config, base.isoformat())
    mila = ['email:mila@northwindanalytics.example']
    with store.connect() as db:
        said = db.execute("SELECT id FROM events WHERE source_id='sandbox:story:pricing:2'").fetchone()[0]
        for source, days, rank, fields, event in (
                ('linkedin', 70, enrichment.STATED, {'title': 'Senior Data Lead', 'company': 'Northwind Analytics', 'location': 'Boston, United States'}, None),
                ('google', 41, enrichment.RECORD, {'title': 'Head of Data', 'phones': [('+1 617 555 0142', 'mobile')]}, None),
                ('linkedin', 33, enrichment.STATED, {'title': 'Head of Data', 'company': 'Northwind Analytics', 'location': 'Boston, United States'}, None),
                ('salesflare', 12, enrichment.RECORD, {'title': 'Data Analyst', 'phones': [('+1 617 555 0100', 'work')]}, None),
                ('signature', 0, enrichment.STATED, {'title': 'Head of Data'}, said)):
            enrichment.offer_facts(db, [(mila, fields, rank, None, event)], source, stamp(days * DAY + 45, base))


def purchases(base):
    """[(the mail, the papers a model would read in it)]: a household's shopping. Every shop and thing is invented."""
    day = lambda n: (base + dt.timedelta(days=n)).date()  # noqa: E731
    says = lambda d: f'{d:%B} {d.day}, {d.year}'  # noqa: E731
    out = []

    def order(key, shop, site, number, ago, item, total, kind, back='', keeps='', **more):
        on = day(-ago)
        body = (f'Thank you for your order with {shop}.\nOrder {number}, {says(on)}\n{item}  ${total}\nTotal ${total}'
                + (f'\nReturns: within {back} days of your order.' if back else '') + (f'\nWarranty: {keeps} months.' if keeps else ''))
        paper = {'role': 'order', 'about': 'purchase', 'supplier': shop, 'order': number, 'date': on.isoformat(), 'total': total, 'currency': 'USD', 'items': [{'name': item, 'is': kind, 'qty': 1}],
                 **({'return_days': int(back), 'return_from': 'order'} if back else {}), **({'warranty_months': int(keeps), 'warranty_from': 'order'} if keeps else {}), **more}
        out.append((mail(f'admin:{key}', ago * DAY, 'home-gmail', f'Your {shop} order {number}', f'{shop} <orders@{site}>', body), [paper]))

    def parcel(key, shop, site, number, ago, line, **state):
        out.append((mail(f'admin:{key}:parcel', ago * DAY - 90, 'home-gmail', f'Order {number}: {line}', f'{shop} <orders@{site}>',
                         f'{shop} order {number}\n{line}.' + (f"\nExpected on {says(dt.date.fromisoformat(state['expected']))}." if state.get('expected') else '')
                         + (f"\nPickup point: {state['place']}. Code {state['code']}. Pick it up by {says(dt.date.fromisoformat(state['until']))}." if state.get('code') else '')),
                    [{'role': 'parcel', 'supplier': shop, 'order': number, 'parcels': [state]}]))

    order('lamp', 'Nordlight Home', 'nordlight.example', 'NL-3071', 8, 'Floor lamp', '79.00', 'lamp', back='30')
    parcel('lamp', 'Nordlight Home', 'nordlight.example', 'NL-3071', 1, 'Your parcel is ready to pick up', state='pickup', place='Corner Kiosk', code='4821', until=day(5).isoformat())
    order('shoes', 'Stridewell', 'stridewell.example', 'SW-20481', 5, 'Running shoes', '94.95', 'shoes', back='30')
    parcel('shoes', 'Stridewell', 'stridewell.example', 'SW-20481', 0.2, 'Out for delivery today', state='out', expected=day(0).isoformat())
    order('grinder', 'Kettle & Kin', 'kettleandkin.example', 'KK-1187', 4, 'Coffee grinder', '129.00', 'coffee grinder', keeps='24')
    parcel('grinder', 'Kettle & Kin', 'kettleandkin.example', 'KK-1187', 2, 'Your order is on its way', state='shipped', expected=day(3).isoformat())
    order('coat', 'Fjordline', 'fjordline.example', 'FL-5520', 24, 'Wool coat', '189.00', 'coat', back='30')
    order('chair', 'Holm & Elm', 'holmandelm.example', 'HE-9034', 16, 'Desk chair', '249.00', 'chair', back='30', keeps='60')
    for key, shop, site, number, ago in (('coat', 'Fjordline', 'fjordline.example', 'FL-5520', 21), ('chair', 'Holm & Elm', 'holmandelm.example', 'HE-9034', 12)):  # what came can go back
        parcel(key, shop, site, number, ago, 'Your parcel was delivered', state='delivered')
    order('phone', 'Voltaro', 'voltaro.example', 'VO-1001', 205, 'Voltaro P9 phone', '699.00', 'phone', keeps='24')
    order('drill', 'Tern Tools', 'terntools.example', 'TT-4417', 260, 'Cordless drill', '134.50', 'drill', keeps='24')
    order('washer', 'Brightwash', 'brightwash.example', 'BW-7702', 320, 'Washing machine', '619.00', 'washing machine', keeps='60')
    order('books', 'Pine & Paper', 'pineandpaper.example', 'PP-2260', 47, 'Two sketchbooks', '24.00', 'notebooks')

    def counts(key, sender, site, ago, title, line, ends, **said):
        out.append((mail(f'admin:{key}', ago * DAY, 'home-gmail', title, f'{sender} <hello@{site}>', f'{line}\nNumber {said["contract"]}\nValid until {says(dt.date.fromisoformat(ends))}.'),
                    [{'role': 'notice', 'about': 'document', 'supplier': sender, 'ends': ends, **said}]))

    counts('voucher', 'Harbor Books', 'harborbooks.example', 40, 'Your gift card', 'A gift card worth $50.00.', day(180).isoformat(), document='voucher', contract='HB-4471', total='50.00', currency='USD')
    counts('boiler', 'Morel Heating', 'morelheating.example', 340, 'Boiler inspection report', 'Boiler inspection passed.', day(25).isoformat(), document='inspection', contract='MH-0918', plan='Boiler inspection')
    counts('aid', 'Riverside First Aid', 'riversidefirstaid.example', 90, 'Your certificate', 'First aid certificate for completing the course.', day(700).isoformat(), document='certificate', contract='RFA-66120', plan='First aid certificate')
    return out


def load_admin(store, config, base):
    """The mail read as machine/app/admin.py does, with what a model would answer written beside each mail."""
    from load import insert_events
    from machine.admin import lines, papers, rows, sieve
    found, today = purchases(base), base.date().isoformat()
    with store.connect() as db:
        papers.ensure(db)
        ids = insert_events(db, [{**m, 'minutes_ago': int(m['minutes_ago'])} for m, _ in found], base)
        reply = {ids[m['key']]: said for m, said in found}
        days = db.execute('SELECT id,occurred_at FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(reply)),)).fetchall()
        # what it would look at next: nothing, so no step asks a model
        done = {'top': max(reply) + 1, 'bottom': 1, 'near': 'done', 'day': today, 'shop': today}
        sieve.collect(db, (done, [(event, at, 1) for event, at in days]), base.isoformat())
        while lines.fill(db):
            pass
    accounts = config['accounts']
    while True:
        with store.connect() as db:
            mails, copies = papers.pending(db, base.isoformat(), papers.areas(accounts))
            if not mails:
                break
            kept = papers.answered(db, mails, papers.parse(json.dumps({str(m['id']): reply[m['id']] for m in mails}), mails, config.get('owner_name', '')), base.isoformat())
        if kept != len(mails):
            raise SystemExit(f'sandbox: {len(mails) - kept} made-up purchases did not hold up against their mail')
    while rows.settle(store, accounts, today):
        pass


# What a model could write about the busy day (tell): a line per to-do, by its title, in paragraphs; {} is where its link goes
STORY = (
    (('Reply to Mila about pricing', "Start with [Mila’s question about pricing]({}): she decides this month, and your answer for 25 seats only waits for your OK."),
     ('Answer Cobalt & Finch about invoice', 'So does [your answer to Cobalt & Finch]({}), who sent a second reminder about an invoice that is 14 days overdue.'),
     ('Send the pilot recap', 'You also promised Wren [the recap of the pilot]({}) for today.'),
     ('Who picks up the kids', 'You and Robin still have to settle [who picks up the kids on Wednesday]({}): Robin has the dentist at 4, and your calendar is free after 15:00.'),
     ('Book the car service', 'The garage needs a day’s notice, so [book the car service]({}) before Friday.')),
    (('Fill in the security questionnaire', 'On your last work day you filled in [the security questionnaire for Ironbark Outdoor]({}).'),
     ('Send Liesel the webinar recording', 'You also sent Liesel [the webinar recording]({}).'),
     ('Tell Sam which weekend', 'Sam would like to know [which weekend in December suits you]({}) for the cabin.')),
    (('Prepare for the Aldermoss intro call', 'What is coming is [the intro call with Aldermoss]({}): think about how reminders would work on their shared support inbox.'),),
)


def tell(job, prompt):
    """A stand-in for the models of machine/prompts/morning_story.py: STORY's lines whose to-do is among the prompt's items, all of them ok."""
    if job == 'check':
        return json.dumps({n: {'verdict': 'ok'} for n in re.findall(r'^(\d+)\. ', prompt, re.M)})
    refs = [(title, ref) for ref, title in re.findall(r'^([a-z]\d+) \| [^|]* \| ([^|\n]*)', prompt, re.M)]
    story = [[{'text': line.format(ref), 'ids': [ref]} for start, line in lines for title, ref in refs if title.startswith(start)] for lines in STORY]
    return json.dumps({'story': [p for p in story if p]})


def load_story(store, config, base):
    """This morning's digest, made and kept as the app does (machine/app/notifications.py), with `tell` in the model's place."""
    from machine import notify
    from machine.main import App
    app = object.__new__(App)
    app.store, app.config, app.morning_story_model = store, config, tell
    day = base.date().isoformat()
    app.story_ready(day, base)
    app._morning_story['thread'].join()
    digest = app.story_into(app.digest(base), day, base)
    if not digest.get('sections'):
        raise SystemExit('sandbox: the made-up morning story did not hold up against its items')
    with store.connect() as db:
        notify.digest_claim(db, day, base.isoformat())
        notify.digest_done(db, day, 'sent', ['push'], digest)



def older(base):
    """What the look back finds (machine/routines/look_further.py): per matter its messages (days ago, from, text; the last one is quoted), what a
    model would say of it, and the draft. The first LOOK_BACK of them make a to-do."""
    day = lambda n: f'{(base - dt.timedelta(days=n)):%B} {(base - dt.timedelta(days=n)).day}'  # noqa: E731
    me, home = 'Alex Morgan <alex@lumenlabs.example>', 'Alex Morgan <alex.morgan@mail.example>'
    return (
        {'key': 'packages', 'account': 'work-gmail', 'reason': 'promised', 'who': 'Nerys Calloway <nerys@fenwickceramics.example>', 'subject': 'Which package fits us?',
         'said': ((26, None, 'Hi Alex,\n\nWe are 14 people in two studios. Which of your packages fits us, and what would it cost a year? We would like to start next quarter.\n\nNerys'),
                  (25, me, 'Hi Nerys,\n\nGood question. I will send you a comparison of the two packages this week.\n\nAlex')),
         'quote': 'I will send you a comparison of the two packages this week.',
         'title': 'Send Nerys the comparison of the two packages', 'value': 3,
         'why': f'Nerys at Fenwick Ceramics asked on {day(26)} which package fits 14 people. You wrote the next day that the comparison would come that week. Nothing went out since.',
         'step': 'A late reply with the comparison is ready.', 'line': f'Nerys still waits for the comparison you promised on {day(25)}.',
         'draft': 'Hi Nerys,\n\nSorry for the late reply. Here is the comparison for 14 people, on annual billing:\n\n- Starter: €19 a seat a month, so €3,192 a year. One shared inbox.\n- Team: €29 a seat a month, so €4,872 a year. A shared inbox for each studio, and onboarding for everyone.\n\nWith two studios, Team fits better. If you still want to start next quarter, I can set it up in the first week.\n\nBest,\nAlex'},
        {'key': 'refund', 'account': 'home-gmail', 'reason': 'promised', 'who': 'Parcelwise Support <help@parcelwise.example>', 'subject': 'Your return PW-20418',
         'said': ((52, home, 'Hi,\n\nI sent the lamp back last week. When do I get the €180 back?\n\nAlex'),
                  (51, None, 'Hi Alex,\n\nWe received your return. Your refund of €180 will be on your account within 10 days.\n\nParcelwise Support')),
         'quote': 'Your refund of €180 will be on your account within 10 days.',
         'title': 'Ask Parcelwise for your €180 refund', 'value': 3,
         'why': f'They confirmed it on {day(51)} and said 10 days. No message says it was paid, and they have not written since.',
         'step': 'A reply in the same conversation is ready.', 'line': f'The €180 Parcelwise confirmed on {day(51)} is still open.',
         'draft': f'Hi,\n\nOn {day(51)} you confirmed a refund of €180 for return PW-20418, within 10 days. I have not seen it on my account yet.\n\nCould you check when it was paid, or pay it this week?\n\nThank you,\nAlex'},
        {'key': 'roof', 'account': 'home-gmail', 'reason': 'asked', 'who': 'Piet Hallam <piet@hallamroofing.example>', 'subject': 'Roof inspection before winter',
         'said': ((40, home, 'Hi Piet,\n\nCan you look at our roof before winter? Two tiles are loose above the back door.\n\nAlex'),
                  (38, None, 'Hi Alex,\n\nSure, the inspection is €95. I am in your area on Tuesdays and Thursdays. Which morning suits you?\n\nPiet')),
         'quote': 'Which morning suits you?',
         'title': 'Give Piet a morning for the roof inspection', 'value': 2,
         'why': f'You asked Piet to look at the loose tiles. On {day(38)} he asked €95 for it and which Tuesday or Thursday morning suits you. He has had no answer.',
         'step': 'A late reply with two mornings that are free in your calendar is ready.', 'line': 'Piet still waits for a morning to inspect the roof.',
         'draft': 'Hi Piet,\n\nSorry for the late answer. Would next Tuesday or Thursday at 9:00 still work for you? And what does the €95 cover, only the inspection or also fixing the tiles?\n\nIt is still the two loose tiles above the back door.\n\nThanks,\nAlex'},
        {'key': 'speaker', 'account': 'work-gmail', 'reason': 'promised', 'who': 'Livia Brandt <livia@oakmeresummit.example>', 'subject': 'Your talk at the Oakmere Summit',
         'said': ((45, me, 'Hi Livia,\n\nHappy to speak. Could you send the speaker agreement, so I can book my train?\n\nAlex'),
                  (44, None, 'Hi Alex,\n\nWonderful! I will send you the agreement with the travel budget by the end of next week.\n\nLivia')),
         'quote': 'I will send you the agreement with the travel budget by the end of next week.',
         'title': 'Ask Livia for the speaker agreement', 'value': 2,
         'why': f'Livia wrote on {day(44)} that it would come by the end of the next week, with the travel budget. It did not arrive, and you wanted it before booking your train.',
         'step': 'A short reply is ready.', 'line': 'The speaker agreement Livia promised never came.',
         'draft': 'Hi Livia,\n\nI am looking forward to the summit. Could you send me the speaker agreement and the travel budget? Then I can book my train.\n\nBest,\nAlex'},
        {'key': 'workshop', 'account': 'work-linkedin', 'reason': 'intended', 'who': 'Ruben Aldana', 'subject': 'Ruben Aldana',
         'said': ((80, None, 'We would love that workshop for our support team. We move offices first though, all done by the end of next month.'),
                  (79, me, 'Good luck with the move! I will come back to you about the workshop once you are settled.')),
         'quote': 'I will come back to you about the workshop once you are settled.',
         'title': 'Get back to Ruben about the workshop', 'value': 2,
         'why': f'Ruben wanted it for the support team once their move was done. You wrote on {day(79)} that you would come back to it then, and have not talked since.',
         'step': 'A short message on LinkedIn, where you last talked, is ready.', 'line': 'Ruben wanted the workshop after their move, which should be done by now.',
         'draft': 'Hi Ruben, how is the new office? You wanted the support workshop once the move was done. Shall we pick a date?'})


LOOK_BACK = 3  # findings.OPEN_MOST


def load_look_back(store, config, base):
    """Older conversations, found, checked and shown by the app's own code: older() has what a model would say."""
    from load import insert_events
    from machine.main import App
    from machine.routines import finding_gate, look_further
    from machine import todo_states
    from machine.store import decisions, findings, todo_moves
    matters, first = {}, {}
    with store.connect() as db:
        for m in older(base)[:LOOK_BACK]:
            address = re.search(r'<([^<>]+)>', m['who'])
            rows = []
            for n, (days, sender, body) in enumerate(m['said']):
                key, minutes = f"older:{m['key']}:{n}", days * DAY - 60 * n
                if address:
                    own = re.search(r'<([^<>]+)>', sender)[1] if sender else None
                    to = address[1] if own else 'alex@lumenlabs.example' if m['account'].startswith('work') else 'alex.morgan@mail.example'
                    rows.append(mail(key, minutes, m['account'], ('Re: ' if n else '') + m['subject'], sender or m['who'], body, to=to, labels=['SENT' if own else 'INBOX'], thread_id='t-older-' + m['key']))
                else:
                    rows.append({'key': key, 'account_id': m['account'], 'kind': 'linkedin.message', 'minutes_ago': minutes, 'title': m['subject'], 'body': body,
                                 'metadata': {'chat_name': m['who'], 'from': 'Alex Morgan' if sender else m['who'], 'from_me': bool(sender), 'conversation_id': 'li-older-' + m['key'],
                                              'source_url': 'https://linkedin.example/messaging/' + m['key']}})
            matters[m['key']] = insert_events(db, rows, base)
        for m in older(base)[:LOOK_BACK]:
            rows = [(db.execute('SELECT * FROM events WHERE id=?', (i,)).fetchone(), {}) for i in matters[m['key']].values()]
            quoted = next(e['id'] for e, _ in rows if m['quote'] in e['body'])
            first[m['key']] = look_further.keep(db, 'work' if m['account'].startswith('work') else 'personal', rows,
                                                {'reason': m['reason'], 'due': None, 'event_id': quoted, 'quote': m['quote'], 'value': m['value']})
    app = object.__new__(App)
    app.store, app.config, app.fleet, app.background_pause = store, config, None, lambda **_: None
    app.finding_reader = lambda _config, _prompt: '{}'  # the small model points nothing out that ended one of them
    for m in older(base)[:LOOK_BACK]:
        app.finding_model = lambda _config, _prompt, m=m: json.dumps({'open': True, 'sure': True, 'right': True, **{k: m[k] for k in ('value', 'title', 'why', 'step', 'line')}})
        said = finding_gate.passes(app, first[m['key']])
        made = said['ok'] and findings.show(app, first[m['key']], 'look_further:' + m['key'])
        if not made:
            raise SystemExit(f"sandbox: the older matter {m['key']} made no to-do: {said['reason']}")
        name, address = m['who'].split(' <')[0], re.search(r'<([^<>]+)>', m['who'])
        action = {'body': m['draft'], 'account_id': m['account'], 'to_name': name, 'label': 'Send to ' + name.split()[0], 'revision': 'older-' + m['key']}
        if address:
            action.update(kind='email', to=[address[1]], cc=[], bcc=[], subject='Re: ' + m['subject'], in_reply_to=f"<older.{m['key']}.{len(m['said']) - 1}@mail.example>",
                          **{'from': 'alex@lumenlabs.example' if m['account'].startswith('work') else 'alex.morgan@mail.example'})
        else:
            action.update(kind='linkedin', conversation_id='li-older-' + m['key'])
        with store.connect() as db:
            todo_moves.transition(db, made, todo_states.PREPARED, 'prepared')  # as its run leaves it
            db.execute('UPDATE suggestions SET body=?,next_action=? WHERE id=?', (m['why'], json.dumps(action), made))
            decisions.preparation_saved(db, made, base.isoformat())


def load_takeover(store, config, base):
    """A monthly update to one person, prepared by the app's own code (machine/app/takeover.py) with what its run would have written here; and the weekly
    hours, said yes to earlier and then not used."""
    from load import insert_events
    import timeutil
    from machine.routines import core as routines, drains, takeover, takeover_follow, takeover_offer, work_only
    now = base.astimezone(timeutil.local_tz())
    local, stamp = now.replace(tzinfo=None), timeutil.stamp()

    def work(label, days, who, address, subject, text):
        rows = []
        for n, back in enumerate(days):
            at = (now - dt.timedelta(days=back)).replace(hour=10, minute=(n * 7) % 60, second=0)
            row = mail(f'takeover:{label[:4].lower()}:{n}', int((base - at).total_seconds() // 60), 'work-gmail', subject, f'{who} <{address}>', text.format(48 - n * 3, 6 + n % 3))
            row['metadata'].update({'from': 'Alex Morgan <alex@lumenlabs.example>', 'to': f'{who} <{address}>', 'labels': ['SENT']})
            rows.append(row)
        with store.connect() as db:
            return label, list(insert_events(db, rows, base).values())

    def counted(label, ids):
        with store.connect() as db:
            takeover.keep(db, {f'e:{i}': ('new', label) for i in ids})
            return next(dict(k) for k in takeover.counted(db, now, now.tzinfo, work_only.accounts(config['accounts'])) if k['label'] == label)

    def prepared(kind, title, text):
        """Its run's draft as the to-do it becomes."""
        with store.connect() as db:
            run = takeover_offer.begin(db, kind, kind['way'], config['accounts'], local, stamp)['run']
            routines.report(db, run, text='Ready.', stamp=stamp)
            routine = takeover_offer.routine(db, kind['id'])['id']
        event = store.reviewed_event('work-gmail', f'routine-draft:{run}', 'routine.draft', title, text, {'routine': routine, 'act': 'send', 'sender_display': kind['label']})
        todo = store.suggest(f'routine-draft:{run}', title, text, [event], when='now', work=True)['id']
        with store.connect() as db:
            takeover_offer.settle(db)
        return todo
    with store.connect() as db:
        drains.ensure(db)
    hours = work('Sending the weekly hours', (7, 14, 21, 28), 'Priya Nair', 'priya@lumenlabs.example', 'Hours this week', 'Hi Priya, {} hours this week. Alex')
    update = work('Writing the monthly update', (30, 60, 91, 121), 'Paul Meyer', 'paul@northgate.example', 'Monthly update', 'Hi Paul,\n\nLast month we welcomed {} new customers and {} left.\n\nAlex')
    while drains.step(store, {**config, 'takeover': True}, local.replace(hour=10)) is not None:
        pass
    hours, update = counted(*hours), counted(*update)
    todo = prepared(hours, 'Send Priya the hours of this week', 'Hi Priya, 38 hours this week. Alex')
    with store.connect() as db:
        takeover_offer.answer(db, todo, True, local, stamp)
        takeover_follow.pause(db, takeover_offer._kind(db, hours['id']), ('noes', 3, 5), store.suggest, 'work-gmail', local, now)
    prepared(update, 'Send Paul the monthly update', 'Hi Paul,\n\nLast month we welcomed 51 new customers and 6 left.\n\nAlex')
    store.decide(todo, 'complete', '', 'sandbox-' + todo, 'dashboard')


LOADERS = {'school_days': load_school, 'chat_plans': load_plan, 'spam_auto': load_spam, 'detail_sources': load_details, 'admin': load_admin, 'morning_story': load_story, 'look_further': load_look_back, 'takeover': load_takeover}
