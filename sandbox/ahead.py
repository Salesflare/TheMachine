"""Features still behind a flag (machine/feature_flags.py), each a sandbox state named after its flag, with a made-up day for it:

    trip_line       the line above the to-dos about the Lisbon trip
    school_days     a closed day, a trip and a day that needs something, from a school's and a club's mail
    chat_plans      dinner agreed in a chat, offered for the calendar
    spam_auto       what Spam cleanup moved to spam by itself, on its routine's card
    detail_sources  where the details on Mila's page come from
    admin           the Admin page: what is on its way, what can go back, and everything bought
    morning_story   this morning's digest as a story, from the line above the to-dos
    takeover        work that keeps coming back, offered on to-dos with their examples; one that ends it, and one that wasn't used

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

FLAGS = ('trip_line', 'school_days', 'chat_plans', 'spam_auto', 'detail_sources', 'admin', 'morning_story', 'takeover')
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


PEOPLE = ('Ben Cole', 'Lena Roth', 'Yara Nunes', 'Wim Peters', 'Zeno Marsh', 'Rosa Klein', 'Karl Lind', 'Mia Holt', 'Tom Reyes', 'Ida Falk', 'Noah Berg', 'Eva Stone', 'Omar Said', 'Liv Dahl', 'Finn Moss', 'Ada Price', 'Hugo Lane', 'June Park')
THINGS = ('the onboarding', 'the yearly plan', 'the extra seats', 'the data import', 'the pilot', 'the training days')


def takeover_told():
    """(the kind, its messages [(days ago, hour, mine, who, address, subject, text, thread)], which of those are the work, what was learned, what is written again)."""
    def quotes():
        out, acted = [], []
        for n, name in enumerate(PEOPLE):
            first, address, thing, began = name.split()[0], f"{name.split()[0].lower()}@{name.split()[1].lower()}.example", THINGS[n % 6], 8 + n * 3
            out.append((began, 10, True, name, address, f'Proposal for {thing}', f'Hi {first},\n\nHere is our proposal for {thing}. It holds until the end of next month.\n\nAlex', f'q{n}'))
            if n in (1, 4, 9, 14):
                out.append((began - 1, 15, False, name, address, f'Re: Proposal for {thing}', 'Thanks Alex. We decide on this after our board meeting next month, I will come back to you then.', f'q{n}'))
            else:
                acted.append(len(out))
                out.append((began - 7, 9, True, name, address, f'Re: Proposal for {thing}', f'Hi {first}, did you get a chance to look at the proposal for {thing}? Happy to go through it on a call. Alex' if n % 2 else
                            f'Hi {first}, any thoughts on the proposal for {thing}? If something is missing, tell me. Alex', f'q{n}'))
        return out, acted

    def invoices():
        out, acted = [], []
        for n in range(20):
            firm = ('Copper Print', 'Nova Hosting', 'Hill Cleaning', 'Oak Office')[n % 4]
            address, subject = f"billing@{firm.lower().replace(' ', '')}.example", f'Invoice {2040 - n} from {firm}'
            out.append((2 + n * 3, 9, False, firm, address, subject, f'Dear customer,\n\nPlease find invoice {2040 - n} attached. Payment within 30 days.\n\n{firm}', f'i{n}'))
            acted.append(len(out))
            out.append((2 + n * 3, 16, True, 'Claire Dumont', 'claire@ledger.example', f'Fwd: {subject}', f"Hi Claire, one more for the books. Alex\n\n---------- Forwarded message ---------\nFrom: {firm} <{address}>\nSubject: {subject}\n\nPlease find invoice {2040 - n} attached.", f'f{n}'))
        return out, acted

    def report():
        out, acted = [], []
        for n in range(7):
            out.append((6 + n * 30, 14, False, 'Priya Nair', 'priya@lumenlabs.example', 'Numbers for the month', f'Hi Alex, the numbers: {48 - n * 3} new customers, {6 + n % 3} left. Priya', f'n{n}'))
            acted.append(len(out))
            out.append((5 + n * 30, 10, True, 'Paul Meyer', 'paul@northgate.example', 'Monthly update', f'Hi Paul,\n\nLast month we welcomed {48 - n * 3} new customers and {6 + n % 3} left.\n\nAlex', f'r{n}'))
        return out, acted

    def numbers():
        out, acted = [], []
        for n, name in enumerate(PEOPLE[:12]):
            first, address = name.split()[0], f"{name.split()[0].lower()}@{name.split()[1].lower()}.example"
            out.append((3 + n * 4, 9, False, name, address, f'Invoice {310 + n}', f'Hi Alex, what is your VAT number? It is not on invoice {310 + n}. {first}', f'v{n}'))
            acted.append(len(out))
            out.append((3 + n * 4, 11, True, name, address, f'Re: Invoice {310 + n}', f'Hi {first}, our VAT number is BE 0123.456.789. Alex', f'v{n}'))
        return out, acted
    learned = lambda when, what, not_, title, usually, starts='': {'when': when, 'what': what, 'words': 'Short and friendly, with the first name, signed Alex.', 'not': not_, 'offer': {'title': title, 'usually': usually, 'when': starts, 'if': ''}}  # noqa: E731
    return (('Following up on proposals', 'chase', *quotes(), learned('About a week after the proposal, when nobody answered.', 'Ask if they had a chance to look at it, and offer to go through it.', 'They named a moment to come back.',
             'Prepare your follow-ups on proposals?', 'After about a week, short and friendly.')),
            ('Sending invoices to your accountant', 'forward', *invoices(), learned('The same day an invoice comes in.', 'Forward it to Claire Dumont with one line above it.', '',
             'Get invoices ready for Claire?', 'The same day, with one line above it.', 'a supplier sends an invoice')),
            ('Writing the monthly update', 'sent', *report(), learned('The day after the numbers come in.', 'Write Paul how many customers came and left.', '',
             'Prepare your monthly update for Paul?', 'The day after the numbers come in.')),
            ('Giving your VAT number', 'reply', *numbers(), {**learned('When a customer asks for the VAT number.', 'Say that the VAT number is BE 0123.456.789.', '', 'Answer who asks for your VAT number?', 'The same day, in one line.', 'a customer asks for your VAT number'),
             'ends': {'title': 'Put your VAT number on your invoices', 'step': 'I write the line for your invoice template, for you to add.'}}))


def load_takeover(store, config, base):
    """Kinds of work from made-up mail, tested and offered by the app's own code (machine/app/takeover.py); what a model would say is written here."""
    from load import insert_events
    import machine.main as main
    import timeutil
    from machine.routines import drains, takeover, takeover_follow, takeover_offer
    from machine.store import findings
    now = base.astimezone(timeutil.local_tz())
    app = object.__new__(main.App)
    app.store, app.config, app.fleet = store, config, None
    app.background_pause = lambda job=None: None
    room, findings.room = findings.room, lambda *a, **k: 9  # one a week for real: here all of them, to look at
    try:
        for label, kind, messages, acted, says in takeover_told():
            rows = []
            for n, (days, hour, mine, who, address, subject, text, thread) in enumerate(messages):
                at = (now - dt.timedelta(days=days)).replace(hour=hour, minute=(n * 7) % 60, second=0)
                row = mail(f'takeover:{label[:4].lower()}:{n}', int((base - at).total_seconds() // 60), 'work-gmail', subject, f'{who} <{address}>', text, thread_id=f'take-{thread}')
                if mine:
                    row['metadata'].update({'from': 'Alex Morgan <alex@lumenlabs.example>', 'to': f'{who} <{address}>', 'labels': ['SENT']})
                rows.append(row)
            with store.connect() as db:
                ids = insert_events(db, rows, base)
                at = [(ids[rows[n]['key']], kind) for n in acted]
                openers = [ids[rows[n]['key']] for n, m in enumerate(messages) if kind == 'chase' and m[2] and n not in acted]
                row = {r['id']: (r['account_id'], r['occurred_at']) for r in db.execute('SELECT id,account_id,occurred_at FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([*(i for i, _ in at), *openers]),))}
                drains.keep(db, {'judged': {f'e:{i}': ('sandbox', k, *row[i], i, None) for i, k in [*at, *((i, 'sent') for i in openers)]},
                                 'mark': {'event_id': 0, 'move_id': 0, 'use_id': 0}, 'done': False}, None, base)
                takeover.keep(db, 'work', {f'e:{i}': ('new', label) for i, _ in at})
                if openers:
                    takeover.keep(db, 'work', {f'e:{i}': ('new', label + ', first time') for i in openers})
                db.commit()

            def says_model(prompt, used=None, says=says):
                if 'Learn how one person' in prompt:
                    first = int(re.search(r'\n(?:=> )?\[(\d+)\]', prompt.split('--- Moment')[1]).group(1))
                    return json.dumps({'clear': True, 'already': 0, 'offer': says['offer'], **{p: [{'says': says[p], 'from': [first]}] if says[p] else [] for p in ('when', 'what', 'words', 'not')}})
                if 'You prepare one kind of work' in prompt:
                    return json.dumps(takeover_again(prompt.split('and this is all there is:')[1], prompt))
                if '"fix"' in prompt:
                    return json.dumps({'fix': bool(says.get('ends')), **(says.get('ends') or {})})
                if 'Say for each:' in prompt:
                    return json.dumps({'messages': [{'n': n, 'is': 'answered' if n > 1 else 'more'} for n in range(1, 20)]})
                if 'look at first sight like' in prompt:
                    return '{"alike": []}'
                return json.dumps({'pairs': [{'n': n + 1, 'difference': '', 'would': 'send', 'serious': False} for n in range(prompt.count('The person wrote:'))]})
            app.takeover_main = app.takeover_model = says_model
            with store.connect() as db:
                found = next((dict(k) for k in takeover.counted(db, now, now.tzinfo) if k['label'] == label), None)
                row = db.execute('SELECT procedure FROM work_kinds WHERE id=?', (found['id'],)).fetchone()
            made = app.takeover_test({**found, 'procedure': row['procedure']})
            if not (made.get('result') or {}).get('good'):
                raise SystemExit(f"sandbox: no offer for {label}: {made.get('why') or [(e['verdict']['what'], e['replay']) for e in made['examples']][:2]}")
            todo = app.takeover_offer({**found, 'events': [i for i, _ in at][:40]}, made.get('fix'))
            if kind == 'forward':  # said yes to, and then not used
                with store.connect() as db:
                    local, of = now.replace(tzinfo=None), takeover_offer._kind(db, found['id'])
                    takeover_offer.start(db, of, of['kept'], todo, config['accounts'], local, timeutil.stamp())
                    takeover_follow.pause(db, takeover_offer._kind(db, found['id']), ('noes', 3, 5), store.suggest, 'work-gmail', local, now)
                    db.commit()
                store.decide(todo, 'complete', '', 'sandbox-' + todo, 'dashboard')
    finally:
        findings.room = room


def takeover_again(talk, prompt):
    """What would have been written at one moment, from what the question holds."""
    today = re.search(r'It is \w+ (\d{4}-\d\d-\d\d)', prompt).group(1)
    if 'invoice' in talk.lower() and 'VAT number' not in talk:
        return {'do': True, 'on': today, 'to': 'Claire Dumont <claire@ledger.example>', 'subject': '', 'text': 'Hi Claire, one more for the books. Alex', 'files': [], 'passes_on': True, 'why': 'An invoice came in.'}
    if 'new customers' in talk:
        came, left = re.findall(r'the numbers: (\d+) new customers, (\d+) left', talk)[-1]
        return {'do': True, 'on': today, 'to': 'Paul Meyer <paul@northgate.example>', 'subject': 'Monthly update', 'text': f'Hi Paul,\n\nLast month we welcomed {came} new customers and {left} left.\n\nAlex', 'files': [], 'why': 'The numbers came in.'}
    if 'VAT number' in talk:
        to = re.search(r'from (\w[\w ]{1,40}<[^<>]{3,60}>)', talk).group(1)
        return {'do': True, 'on': today, 'to': to, 'subject': '', 'text': 'Our VAT number is BE 0123.456.789. Alex', 'files': [], 'why': 'They asked for it.'}
    first, thing = re.search(r'Hi (\w+),\n', talk).group(1), re.search(r'Proposal for ([\w ]+)', talk).group(1).strip()
    if 'board meeting' in talk and first != 'Lena':
        return {'do': False, 'why': 'They come back after their board meeting.'}
    to = re.search(r'\bto (\w[\w ]{1,40}<[^<>]{3,60}>)', talk).group(1)
    day = (dt.date.fromisoformat(today) + dt.timedelta(days=7)).isoformat()
    return {'do': True, 'on': day, 'to': to, 'subject': f'Re: Proposal for {thing}', 'text': f'Hi {first}, did you have a chance to look at the proposal for {thing}? Happy to go through it together. Alex', 'files': [], 'why': 'A week went by without an answer.'}


LOADERS = {'school_days': load_school, 'chat_plans': load_plan, 'spam_auto': load_spam, 'detail_sources': load_details, 'admin': load_admin, 'morning_story': load_story, 'takeover': load_takeover}
