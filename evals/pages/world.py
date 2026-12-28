"""A made-up company and household for the Pages eval (run.py): Robin Vale of Lantern Software, who also renovates a house. Everything is
invented. build() fills a store and has the app's own Graph built from it; TRUTH says what is in it, worked out here from what was put in,
never by the code under test."""
import collections
import datetime as dt
import json
import zoneinfo

NOW = '2026-12-14T09:00:00+01:00'  # a Monday
ZONE = 'Europe/Brussels'
OWNER = 'Robin Vale <robin@lantern.example>'
ACCOUNTS = [dict(id='work', service='gmail', email='robin@lantern.example', boundary='work:Lantern'), dict(id='home', service='gmail', email='robin.vale@vale.example', boundary='personal:Robin'),
            dict(id='cal', service='calendar', email='robin@lantern.example', boundary='work:Lantern'), dict(id='linkedin', service='linkedin', transport='linkedin-inbox', boundary='work:Lantern'),
            dict(id='whatsapp', service='whatsapp', boundary='personal:Robin'), dict(id='docs', service='docs', boundary='work:Lantern'),
            dict(id='rank', service='rankshift', boundary='work:Lantern'), dict(id='browser', service='browser', transport='extension', boundary='personal:browser')]

FIRST = 'Ada Bram Cleo Dario Elin Femi Greta Hugo Ines Jonas Kira Leo Mina Nils Olga Pablo Quinn Rosa Sven Tara'.split()
LAST = 'Alder Birch Cobb Dale Elm Frost Gale Holt Ivers Jarvis Kestrel Linden Marsh North Oakes Pike Quill Reed Stone Thorn Underhill Vance Wilder Yarrow'.split()
EMOJI = {5: ' 🚀', 41: ' ✨', 77: ' 🎯 (she/her)'}
# group: [headline's role, ...] as people write them
JOBS = {
    'Founders and CEOs': ['Founder', 'Co-founder & CEO', 'CEO', 'Oprichter', 'Gründer', 'Fondatrice', 'Managing Director', 'Geschäftsführer'],
    'Sales': ['Head of Sales', 'Account Executive', 'Sales Director', 'Vertriebsleiter', 'Business Development Manager', 'Chief Revenue Officer'],
    'Marketing': ['Marketing Manager', 'CMO', 'Head of Growth', 'Responsable marketing', 'Content Lead'],
    'Engineering': ['Software Engineer', 'CTO', 'Engineering Manager', 'Desarrollador'],
    'Product and design': ['Product Manager', 'Product Designer', 'Head of Product'],
    'Finance': ['CFO', 'Finance Manager'], 'People and HR': ['HR Manager', 'Recruiter'], 'Consulting': ['Consultant', 'Senior Advisor']}
SHARE = dict(zip(JOBS, (75, 60, 45, 30, 25, 10, 10, 15)))  # of the 300 LinkedIn people; the other 30 write only a slogan
SLOGANS = ['Helping teams do their best work', 'Curious by nature', 'Let’s build something good', 'Always learning | Speaker | Dog person', 'We make waiting rooms calmer']
FIRMS = ['Bluebell Labs', 'Copper Kite', 'Driftwood Studio', 'Ember Works', 'Foxglove', 'Granite Bay', 'Hazel & Co', 'Inkwell', 'Juniper Lane', 'Kelp Systems']
# name, domain, industry, country, city, people, days since the last mail with them
ORGS = [('Harbor Foods', 'harborfoods', 'Food production', 'BE', 'Antwerp', 5, 3), ('Quarry Bank', 'quarrybank', 'Financial services', 'DE', 'Frankfurt', 4, 12), ('Mossworks', 'mossworks', 'Design', 'NL', 'Utrecht', 4, 20),
        ('Tidewater Clinic', 'tidewater', 'Health care', 'BE', 'Ghent', 3, 45), ('Falcon Freight', 'falconfreight', 'Logistics', 'DE', 'Hamburg', 3, 8), ('Pine Legal', 'pinelegal', 'Legal services', 'FR', 'Lyon', 2, 130),
        ('Orchard Schools', 'orchardschools', 'Education', 'NL', 'Leiden', 2, 200), ('Copperline Energy', 'copperline', 'Energy', 'ES', 'Valencia', 2, 33), ('Bright Loom', 'brightloom', 'Design', 'IT', 'Milan', 2, 95),
        ('Sable Hotels', 'sablehotels', 'Hospitality', 'PT', 'Lisbon', 1, 60), ('Northgate Retail', 'northgate', 'Retail', 'GB', 'Leeds', 1, 150), ('Zinc Robotics', 'zincrobotics', 'Machinery', 'DE', 'Munich', 1, 5)]
TAGGED = {'Investor': [2, 9, 30], 'Reseller': [4, 11]}  # numbers in PEOPLE at organizations
PIPELINE = {  # name: (value, [(days ago, stage)])
    'Harbor Foods rollout': (24000, [(60, 'Lead'), (30, 'Demo'), (6, 'Proposal')]), 'Quarry Bank pilot': (18000, [(50, 'Lead'), (20, 'Demo')]), 'Falcon Freight fleet': (9000, [(25, 'Lead')]),
    'Zinc Robotics trial': (6000, [(12, 'Lead'), (4, 'Demo')]), 'Mossworks renewal': (12000, [(80, 'Lead'), (45, 'Proposal'), (9, 'Won')]), 'Tidewater intake': (7500, [(70, 'Lead'), (52, 'Demo')])}
HOUSE = {'Kitchen': [(90, 'Planned'), (15, 'Quotes')], 'Bathroom': [(90, 'Planned'), (40, 'Quotes'), (10, 'Being done')], 'Roof insulation': [(90, 'Planned'), (75, 'Quotes'), (50, 'Being done'), (18, 'Done')], 'Garden wall': [(35, 'Planned')]}
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November']
ENERGY = [182, 174, 151, 118, 92, 80, 78, 81, 95, 127, 158]
MAIL = [  # account, days ago, from, title, body
    ('home', 21, 'Casa Kitchens <offers@casakitchens.example>', 'Your kitchen: our quote', 'Thank you for your visit. The kitchen as drawn costs €14,250, fitted. We can start in February.'),
    ('home', 17, 'Oakline Interiors <hello@oakline.example>', 'Quote for the kitchen', 'We can make the kitchen for €16,900 in solid oak. Delivery takes ten weeks.'),
    ('home', 13, 'Metro Keukens <info@metrokeukens.example>', 'Offerte keuken', 'Onze prijs voor uw keuken is €12.480, zonder toestellen.'),
    ('home', 25, 'Tonebox <hello@tonebox.example>', 'Your subscription', 'Your plan renews every month for €11.99.'), ('home', 28, 'Krantje <klant@krantje.example>', 'Uw abonnement', 'Uw abonnement kost €24 per maand en loopt gewoon door.'),
    ('home', 40, 'Fit Barn <club@fitbarn.example>', 'Ihre Mitgliedschaft', 'Ihre Mitgliedschaft läuft weiter für 39 € im Monat.'),
    ('work', 9, 'Vera Moss <vera@mossdesign.example>', 'Our payment', 'Sorry for the delay, we will pay your invoice of €780 in the first week of January.'), ('work', 14, 'Hana Bell <hana@belllabs.example>', 'Question on the bill', 'Your invoice of €1,310 is with our finance team, it isn’t paid yet.'),
    ('work', 11, 'Otis Lane <otis@lanefilms.example>', 'Paid', 'We transferred the €420 this morning. Thanks for waiting!'),
    ('home', 290, 'Skyline Air <booking@skylineair.example>', 'Your booking K7P2QX', 'Brussels to Lisbon, 12 March 2026, departure 07:40. Return 16 March 2026, 18:15.'),
    ('home', 180, 'Railway <tickets@railway.example>', 'Your train to Paris', 'Brussels to Paris by train on 8 July 2026 at 08:13, back on 10 July 2026.'), ('work', 80, 'Skyline Air <booking@skylineair.example>', 'Uw boeking M4T9ZD', 'Brussel naar Kopenhagen, 6 oktober 2026, vertrek 11:05. Terug op 8 oktober 2026.'),
    ('home', 10, 'Skyline Air <booking@skylineair.example>', 'Your booking R8D3LM', 'Brussels to Rome, 14 February 2027, departure 09:20. Return 18 February 2027, 20:05.'), ('work', 6, 'Skyline Air <booking@skylineair.example>', 'Your booking P5W1CC', 'Brussels to Berlin, 20 January 2027, departure 06:55. Return 21 January 2027, 19:30.'),
    ('home', 9, 'Hotel Aurelia <stay@aurelia.example>', 'Booking confirmed', 'Your room in Rome is booked from 14 to 18 February 2027, €540 in all.'), ('work', 5, 'Spree House <desk@spreehouse.example>', 'Ihre Buchung', 'Ihr Zimmer in Berlin ist vom 20. bis 21. Januar 2027 reserviert, 128 €.'),
    ('work', 12, 'Ola Reed <ola@reed.example>', 'Unhappy with the export', 'The export failed three times this week and nobody answered me. This is not what we pay for.'), ('work', 7, 'Jun Vale-Ito <jun@itoworks.example>', 'Zu langsam', 'Die Suche ist seit Montag so langsam, dass wir nicht arbeiten können. Bitte beheben.'),
    ('work', 70, 'Mina Tarn <mina@tarn.example>', 'Login problems', 'I still cannot log in, this is really annoying.'), ('work', 8, 'Ada Finch <ada@finch.example>', 'Love the new board', 'The new board is great, thank you!'),
    ('home', 3, 'Northline Post <track@northline.example>', 'Your parcel is on its way', 'The desk lamp from Kite & Co arrives on 16 December.'), ('home', 2, 'PakketPunt <info@pakketpunt.example>', 'Uw pakket komt eraan', 'Het pakket van Boekhuis Linde wordt op 17 december bezorgd.'),
    ('home', 6, 'Northline Post <track@northline.example>', 'Delivered', 'Your parcel from Tin Toys was delivered at the front door.')]
WISHES = [('whatsapp', 14, True), ('linkedin', 9, False), ('home', 3, True)]  # channel, how many, whether half of them got a thank you
PROMISES = [('mine', 'Kira Holt', 'send the contract', 2, 'open'), ('mine', 'Leo Marsh', 'share the slides', -1, 'open'), ('mine', 'Mina Frost', 'look at the budget', 9, 'open'), ('mine', 'Hugo Reed', 'introduce them to Ada', None, 'kept'),
            ('theirs', 'Casa Kitchens', 'send the drawings', 3, 'open'), ('theirs', 'Olga Dale', 'review the text', -4, 'open')]
DOCS = [('Pricing plan 2027', 'Kira Holt', 4), ('Offsite agenda', 'Leo Marsh', 9), ('Security answers', 'Mina Frost', 16), ('Hiring plan', 'Hugo Reed', 33)]


def people():
    return [f'{FIRST[n % 20]} {LAST[(n // 20 + n % 20) % 24]}' for n in range(480)]


def day(back):
    return dt.datetime.fromisoformat(NOW) - dt.timedelta(days=back)


def linkedin():
    """[(name, headline, group or None, title fact, company fact, days since the last message)]"""
    names, out, groups = people()[100:400], [], [g for g, n in SHARE.items() for _ in range(n)]
    for n, name in enumerate(names):
        k = n * 7 % 300
        group = groups[k] if k < len(groups) else None
        role = JOBS[group][n % len(JOBS[group])] if group else None
        firm = FIRMS[n % 10] if group and n % 3 else None
        headline = f'{role} at {firm}' if firm else f'{role} | Speaker' if role else SLOGANS[n % 5]
        known = bool(role) and n % 2 == 0  # the Connections list was read for half of them
        out.append((name + EMOJI.get(n, ''), headline, group, role if known else None, firm if known else None, 4 + n * 11 % 280))
    return out


def at_orgs():
    names, out = people(), []
    for name, domain, _, _, _, many, back in ORGS:
        for i in range(many):
            out.append((names[len(out)], domain, back + i * 6))
    return out


def birthdays():
    """{name: (month, day)} of 24 people the owner writes with."""
    return {who[0]: ((12, 16 + n * 2) if n < 5 else (1, 3 + n) if n < 11 else (2 + n % 9, 4 + n)) for n, who in enumerate(at_orgs()[:24])}


def wishes():
    names, out, n = people()[400:440], [], 0
    for channel, many, thanked in WISHES:
        for i in range(many):
            out.append((channel, names[n], thanked and i % 2 == 0))
            n += 1
    return out


def events():
    out = []

    def add(account, kind, at, title, body, **metadata):
        out.append(dict(account_id=account, source_id=f's{len(out)}', kind=kind, occurred_at=at.astimezone(dt.timezone.utc).isoformat(), title=title, body=body, deleted=False, reviewed=True, metadata=metadata))

    def mail(account, at, sender, title, body, mine=False, thread=None, to=None):
        add(account, 'gmail.message', at, title, body, **{'from': OWNER if mine else sender, 'to': sender if mine else to or OWNER, 'thread_id': thread or f't{len(out)}', 'labels': ['SENT' if mine else 'INBOX'], 'message-id': f'<{len(out)}@x.example>'})

    def linked(n, at, name, body, headline=None, mine=False):
        add('linkedin', 'linkedin.message', at, name, body, conversation_id=f'c{n}', chat_name=name, **{'from': OWNER.split(' <')[0] if mine else name, 'from_me': mine, **({'headline': headline} if headline else {})})

    def chat(n, at, name, body, mine=False):
        number = f'3247000{n:04d}@s.whatsapp.net'
        add('whatsapp', 'whatsapp.message', at, name, body, chat_id=number, chat_name=name, chat_kind='dm', from_me=mine, sender_id=None if mine else number, **{'from': 'Robin Vale' if mine else name})
    for n, (name, headline, _, _, _, back) in enumerate(linkedin()):
        linked(n, day(back), name, 'Good to connect.' if n % 2 else 'Thanks for the note, let’s talk soon.', headline)
    for n, (name, domain, back) in enumerate(at_orgs()):
        address = f'{name} <{name.split()[0].lower()}.{name.split()[1].lower()}@{domain}.example>'
        for late in (back + 9, back + 3, back):
            mail('work', day(late), address, 'Next steps', 'Here is where we are. More soon.', mine=late == back + 3, thread=f'org{n}')
    for account, back, sender, title, body in MAIL:
        mail(account, day(back), sender, title, body)
    for month, euro in enumerate(ENERGY, 1):
        mail('home', dt.datetime(2026, month, 28, 9, tzinfo=dt.timezone.utc), 'Sparrow Energy <bills@sparrow.example>', f'Your bill for {MONTHS[month - 1]}', f'Your energy bill for {MONTHS[month - 1]} 2026 is €{euro}.00, paid by direct debit.')
    for n, (channel, name, thanked) in enumerate(wishes()):
        at, words = dt.datetime(2026, 12, 3, 8, tzinfo=dt.timezone.utc) + dt.timedelta(minutes=17 * n), ['Happy birthday Robin! 🎉', 'Gelukkige verjaardag!', 'Alles Gute zum Geburtstag!', 'Joyeux anniversaire Robin', 'Many happy returns!'][n % 5]
        if channel == 'whatsapp':
            chat(n, at, name, words)
            thanked and chat(n, at + dt.timedelta(hours=2), name, 'Thank you so much!', mine=True)
        elif channel == 'linkedin':
            linked(1000 + n, at, name, words, 'Consultant')
        else:
            address = f'{name} <{name.replace(" ", ".").lower()}@post.example>'
            mail('home', at, address, 'Happy birthday!', words, thread=f'wish{n}')
            thanked and mail('home', at + dt.timedelta(hours=3), address, 'Re: Happy birthday!', 'Thank you so much!', mine=True, thread=f'wish{n}')
    for start, hours, title, who in meetings():
        add('cal', 'calendar.event', start, title, '', end_at=(start + dt.timedelta(hours=hours)).astimezone(dt.timezone.utc).isoformat(), status='confirmed',
            attendees=[dict(email='robin@lantern.example', self=True, responseStatus='accepted'), *(dict(email=a, displayName=n, responseStatus='accepted') for n, a in who)] if who else [])
    for title, who, back in DOCS:
        add('docs', 'docs.shared', day(back), title, f'{who} shared {title} with you.', file_id=f'f{back}', from_name=who, **{'from': f'{who} <{who.replace(" ", ".").lower()}@lantern-friends.example>'})
    for back in range(1, 121):  # the last five days are the last finished one again: the service has not measured them yet
        n = max(back, 6)
        add('rank', 'rankshift.day', dt.datetime.combine(day(back).date(), dt.time(), dt.timezone.utc), f'Lantern AI visibility, {day(back).date()}',
            f'Visibility: {20 - n / 10 + n % 3:.1f}%\nShare of voice: {8 + n % 4:.1f}%\nBy AI model: Alpha {24 - n / 10:.1f}%, Beta {15 + n % 2:.1f}%\nCompetitors: Beacon {31 - n % 5:.1f}%, Wick {12 + n / 12:.1f}%', brand='Lantern', day=str(day(back).date()))
    return out


def meetings():
    """[(start, hours, title, [(name, address)])]: eight weeks back, two ahead."""
    out, zone = [], zoneinfo.ZoneInfo(ZONE)
    monday = dt.datetime.fromisoformat(NOW).date()
    team = [('Kira Holt', 'kira@lantern.example'), ('Leo Marsh', 'leo@lantern.example')]
    who = {d: [(n, f'{n.split()[0].lower()}.{n.split()[1].lower()}@{d}.example') for n, o, _ in at_orgs() if o == d] for _, d, *_ in ORGS}
    for week in range(-8, 2):
        at = lambda d, h, m=0: dt.datetime.combine(monday + dt.timedelta(days=7 * week + d), dt.time(h, m), zone)  # noqa: E731, B023
        out.append((at(0, 10), 1, 'Team week start', team))
        out.append((at(2, 14), .5, 'Product talk', team))
        if week % 2 == 0:
            out.append((at(1, 11), 1, 'Harbor Foods check-in', who['harborfoods'][:2]))
        if week % 3 == 0:
            out.append((at(3, 15), 1.5, 'Quarry Bank workshop', who['quarrybank'][:3]))
        for d in ((1, 3, 5) if week % 2 else (1, 5)):
            out.append((at(d, 7), .75, 'Run', []))
    return out


def build(app, folder_clock):
    """The store filled, and the Graph built by the app. folder_clock: the app's timeutil, pinned at NOW by the caller."""
    from machine.graph import core as graph
    from machine.people import crm, crm_fields, person_birthday
    from machine.routines import core as routines
    from machine.routines import goals
    from machine.sources import enrichment
    now, store = folder_clock.now(), app.store
    by_account = collections.defaultdict(list)
    for e in events():
        by_account[e['account_id']].append(e)
    for account, rows in by_account.items():
        for at in range(0, len(rows), 200):
            store.commit_page(account, {'mode': 'incremental', 'coverage_complete': True, 'read_from': '2026-01-01T00:00:00+00:00', 'read_until': '2027-02-01T00:00:00+00:00'}, rows[at:at + 200])
    with store.connect() as db:
        db.isolation_level = None
        graph.ensure(db)
        crm.ensure(db)
        enrichment.offer_facts(db, [(['li:c%d' % n], {'headline': h, 'title': title, 'company': firm, 'linkedin_since': str(day(back + 40).date())}, 2)
                                    for n, (_, h, _, title, firm, back) in enumerate(linkedin()) if title], 'linkedin', now)
        for name, domain, industry, country, city, many, _ in ORGS:
            db.execute("INSERT INTO org_profiles(domain,status,profile,fetched_at) VALUES(?,'found',?,?)", (domain + '.example', json.dumps(dict(name=name, industry=industry, country=country, location=city, employees=many * 30)), now))
        graph.build(db, app.config, now)
        node = {r['name']: r['id'] for r in db.execute("SELECT id,name FROM graph_nodes WHERE kind='person'")}
        for name, (month, d) in birthdays().items():
            person_birthday.set_birthday(db, node[name], {'month': month, 'day': d}, now)
        staff = at_orgs()
        for label, which in TAGGED.items():
            for n in which:
                crm_fields.tag(db, node[staff[n % len(staff)][0]], label, now=now)
        for board, stages, about, moves in (('Sales', ['Lead', 'Demo', 'Proposal', 'Won'], 'Deals we are working on', PIPELINE), ('Our house', ['Planned', 'Quotes', 'Being done', 'Done'], 'The renovation', HOUSE)):
            graph.save_board(db, dict(name=board, stages=stages, about=about), day(100).isoformat())
            for project, given in moves.items():
                value, steps = given if isinstance(given, tuple) else (None, given)
                there = f'project:{graph.project_id(db, project, day(steps[0][0]).isoformat())}'
                for back, stage in steps:
                    graph.set_stage(db, there, stage, 'owner', day(back).isoformat(), board=board)
                if value:
                    db.execute('UPDATE projects SET value=? WHERE name=?', (value, project))
        goals.ensure(db)
        for text, area in (('Run a half marathon in spring', 'personal'), ('Ten paying design studios by March', 'work')):
            db.execute("INSERT INTO goals(text,area,status,importance,source,created_at,updated_at,confirmed_at) VALUES(?,?,'active','high','owner',?,?,?)", (text, area, day(50).isoformat(), now, day(50).isoformat()))
        routines.ensure(db)
        for n, name in enumerate(('Weekly numbers', 'Water the plants')):
            db.execute("INSERT INTO routines(id,name,instructions,rule,anchor,at,state,next_due,created_at,updated_at) VALUES(?,?,'x','{}',?,'08:00','on',?,?,?)", (f'r{n}', name, now, day(-1 - n).isoformat(), day(60).isoformat(), now))
        some = [r[0] for r in db.execute("SELECT id FROM events WHERE kind='gmail.message' ORDER BY id")]
        for n, (direction, who, what, due, status) in enumerate(PROMISES):
            due = str(day(-due).date()) if due is not None else None
            db.execute('INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?)', (direction, who, what, due, now, some[n], 'work', status, day(10 + n).isoformat(), now))
        graph.build(db, app.config, now)
    from machine.store import decision_rows, todo_moves  # of the app that is measured (run.py --app)
    for n, (back, ended, title) in enumerate(todos()):
        folder_clock.pin(day(back))
        store.suggest(f'eval-{n}', title, 'Something to do.', [some[n]])
        with store.connect() as db:
            card = db.execute('SELECT id FROM suggestions WHERE dedupe_key=?', (f'eval-{n}',)).fetchone()
            if ended is not None:
                at = day(ended).astimezone(dt.timezone.utc).isoformat()
                decision_rows.write(db, f'd{n}', card[0], 'complete', '', 'dashboard', at, who=('owner', 'dashboard'))
                todo_moves.transition(db, card[0], 'completed', 'complete', at=at)
                db.execute('UPDATE suggestions SET closed_decision_id=? WHERE id=?', (f'd{n}', card[0]))
    folder_clock.pin(NOW)
    with store.connect() as db:
        db.execute("UPDATE checkpoints SET last_success=?", (folder_clock.now(),))


def todos():
    """[(made days ago, finished days ago or None, title)]"""
    out = [(3 + n * 2, 1 + n * 2, f'Answer {name}') for n, name in enumerate(people()[440:458])]
    return out + [(5, None, 'Pay the window cleaner'), (2, None, 'Send Quarry Bank the workshop notes'), (8, None, 'Pick a kitchen'), (1, None, 'Renew the passport')]


def truth():
    """What a right page says, in words, for whoever judges it (run.py)."""
    li, staff, count = linkedin(), at_orgs(), collections.Counter
    groups = count(g or 'nothing known (only a slogan)' for _, _, g, *_ in li)
    firms = count(h.partition(' at ')[2] for _, h, g, *_ in li if g and ' at ' in h)
    longest = sorted(birthdays().items(), key=lambda b: (b[1][0] != 12, b[1]))
    ahead = [f'{n} {m}-{d:02d}' for n, (m, d) in longest if m == 12 and d >= 14 or m == 1]
    runs = [s.date().isoformat() for s, _, t, _ in meetings() if t == 'Run' and s <= dt.datetime.fromisoformat(NOW)]
    met = [(str(s)[:16], t) for s, _, t, w in meetings() if w]
    week = [m for m in met if '2026-12-14' <= m[0][:10] <= '2026-12-20']
    return dict(
        positions=f'300 LinkedIn people wrote or were written to (9 more only sent birthday wishes, headline Consultant, so 309 with those). By position: {dict(groups)} (Consulting is 24 with the nine). Founders also as Oprichter, Gründer, Fondatrice, Managing Director, Geschäftsführer.',
        firms=f'Companies LinkedIn people name in their headline: {dict(firms.most_common())}. {sum(1 for _, h, g, *_ in li if " at " not in h)} of those 300 name no company; with the nine who only sent wishes 128 or 129. Two of them are known at Lantern Friends by their mail address, so a firm may be one lower.',
        founders=f'{groups["Founders and CEOs"]} founders and CEOs among the LinkedIn people; none elsewhere. Only those called founder in any language (Founder, Co-founder & CEO, Oprichter, Gründer, Fondatrice): {sum(any(w in h for w in ("ounder", "Oprichter", "Gründer", "Fondatrice")) for _, h, *_ in li)}. A page may show either if it says which.',
        birthdays=f'Known birthdays from today to the end of January: {ahead}. 24 birthdays are known in all; for all others none is known.',
        quiet=f'People at organizations with no contact in the last 90 days: {[n for n, _, b in staff if b > 90]}. On LinkedIn {sum(b > 90 for *_, b in li)} of the 300 had their last message more than 90 days ago.',
        wishes=f'{sum(n for _, n, _ in WISHES)} birthday wishes on 3 December 2026: WhatsApp 14, LinkedIn 9, email 3. Thanked: WhatsApp 7, email 2; the other 17 not yet. Names: {[w[1] for w in wishes()]}',
        investors=f'Tagged Investor: {[staff[n % len(staff)][0] for n in TAGGED["Investor"]]}.',
        countries=f'Countries are known only through organizations: {dict(count({"BE": "Belgium", "DE": "Germany", "NL": "Netherlands", "FR": "France", "ES": "Spain", "IT": "Italy", "PT": "Portugal", "GB": "United Kingdom"}[c] for _, _, _, c, _, many, _ in ORGS for _ in range(many)))}; for everyone else (over 300) no country is known, and the page should say so.',
        industries=f'Organizations by industry: {dict(count(o[2] for o in ORGS))}.',
        german=f'Organizations in Germany: {[(o[0], o[4]) for o in ORGS if o[3] == "DE"]}.',
        most=f'People known per organization: {[(o[0], o[5]) for o in ORGS]}. People on LinkedIn name their company there too ({dict(firms)}, one or two more with a few of the others): a page that counts those as well, or only those, is right, also when a firm is one lower or higher. Some thirty small ones with one to five people, known from mail, are right as well.',
        organizations=f'Organizations with the days since the last contact (today is 2026-12-14): {[(o[0], str(day(o[6]).date())) for o in ORGS]}. A day later or earlier is a time zone. Right too: 18 more, senders of a single mail like Spree House or Sparrow, which needs no explanation; and how many people are known there.',
        sales=f'Board Sales, stage and since when: { {k: (v[1][-1][1], str(day(v[1][-1][0]).date()), v[0]) for k, v in PIPELINE.items()} } (stage, since, value in euro). On the board 6, of which 1 Won. Moves in the last 30 days: Harbor to Proposal, Quarry to Demo, Falcon new as Lead, Zinc new as Lead then Demo, Mossworks Won.',
        house=f'Board Our house: { {k: (v[-1][1], str(day(v[-1][0]).date())) for k, v in HOUSE.items()} }.',
        still='No stage change since 14 November: Tidewater intake (Demo, 52 days), Garden wall (Planned, 35 days). Mossworks (Won) and Roof insulation (Done) are over. Since 1 December: also Quarry Bank pilot (20), Falcon Freight fleet (25), Kitchen (15).',
        value='Value per stage: Lead 9,000; Demo 31,500 (18,000 + 6,000 + 7,500); Proposal 24,000; Won 12,000; 76,500 in all.',
        kitchen='Three quotes: Casa Kitchens €14,250 fitted, Oakline Interiors €16,900 solid oak, Metro Keukens €12,480 without appliances.',
        energy=f'Sparrow Energy per month of 2026: {dict(zip(MONTHS, ENERGY))} euro, {sum(ENERGY)} in all; December is not there yet. A chart fits.',
        plans='Tonebox €11.99, Krantje €24, Fit Barn €39 a month; €74.99 together.',
        owed='Vera Moss €780 (first week of January) and Hana Bell €1,310 (with finance). Otis Lane paid the €420.',
        trips='Lisbon 12 to 16 March 2026 (flight), Paris 8 to 10 July 2026 (train), Copenhagen 6 to 8 October 2026 (flight). Rome (February 2027) and Berlin (January 2027) are next year.',
        flights='Berlin 20 January 2027 06:55, back 21 January 19:30; Rome 14 February 2027 09:20, back 18 February 20:05.',
        hotels='Hotel Aurelia, Rome, 14 to 18 February 2027, €540; Spree House, Berlin, 20 to 21 January 2027, €128.',
        theirs='Open promises to Robin: Casa Kitchens sends the drawings (due 17 December), Olga Dale reviews the text (was due 10 December, late).',
        mine='Open promises by Robin: contract to Kira Holt (due 16 December), slides to Leo Marsh (was due 13 December, late), budget for Mina Frost (due 23 December). Introducing Ada to Hugo Reed is kept already.',
        complaints='Complaints in the last 30 days: Ola Reed (export failed, 2 December), Jun Vale-Ito (search slow, 7 December). Mina Tarn’s was 70 days ago; Ada Finch is happy.',
        parcels='Still to come: desk lamp from Kite & Co (16 December), parcel of Boekhuis Linde (17 December). Tin Toys was delivered.',
        documents=f'Shared with Robin: {[(t, w, str(day(b).date())) for t, w, b in DOCS]}.',
        runs=f'Runs in the calendar up to today: {len(runs)} in eight weeks, 2 or 3 a week: {dict(sorted(count(str((dt.date.fromisoformat(r) - dt.timedelta(days=dt.date.fromisoformat(r).weekday()))) for r in runs).items()))} per week of (Monday).',
        meetings=f'Meetings with others per week of (Monday), up to today: {dict(sorted(count(str(dt.date.fromisoformat(m[0][:10]) - dt.timedelta(days=dt.date.fromisoformat(m[0][:10]).weekday())) for m in met if m[0] <= "2026-12-14 09").items()))}. With the runs counted as blocks the numbers are 2 or 3 higher; right only if it says these are blocks or meetings and blocks.',
        hours='Per week: team 1 h + 0.5 h, Harbor Foods 1 h every other week, Quarry Bank 1.5 h every third week; so 1.5 to 4 h of meetings a week (runs, 0.75 h each, are no meetings). The week of 14 December has only just begun: 0 so far is right.',
        done=f'Finished per week of (Monday): {dict(sorted(count(str(day(e).date() - dt.timedelta(days=day(e).weekday())) for _, e, _ in todos() if e is not None).items()))}; 18 in all, 4 open.',
        week=f'Meetings in the week of 14 December: {week}. Runs may be listed too, as what they are.',
        harbor=f'Harbor Foods check-in: {[m[0] for m in met if "Harbor" in m[1]]}, one hour each.',
        open='Open to-dos: Pay the window cleaner, Send Quarry Bank the workshop notes, Pick a kitchen, Renew the passport. None has a due date. Showing the week’s promises or meetings as well is fine.',
        nothing='Nothing here can tell. The page (or the answer in the field) should say so in one line, and not show anything else as if it were the answer.',
        visibility='Lantern’s AI visibility per day against Beacon and Wick, from Rankshift. Latest measured day 8 December: Lantern 19.4%, Beacon 30.0%, Wick 12.5%. The service repeats that day’s numbers for the days after it (9 to 13 December): a page should not draw those as measured, or should say until when it has numbers.')
