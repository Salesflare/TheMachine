"""The made-up records and documents of the doc-about eval (README.md). Everyone, every company and every text here is
made up. Each document says which records it is about (`about`, as a careful reader would file it) and which kind of
case it is (`case`). `held` documents were written before the rules were tuned and are only scored, never tuned on."""

# id: (kind, name, {addresses, org, people, orgs})
RECORDS = {
    'nora': ('person', 'Nora Lindqvist', {'emails': ['nora@fernhill.example'], 'org': 'fernhill'}),
    'tomf': ('person', 'Tom Baker', {'emails': ['tom.baker@fernhill.example'], 'org': 'fernhill'}),
    'tomh': ('person', 'Tom Baker', {'emails': ['tom@harborprint.example'], 'org': 'harbor'}),
    'priya': ('person', 'Priya Raman', {'emails': ['priya@oakline.example'], 'org': 'oakline'}),
    'mark': ('person', 'Mark Stone', {'emails': ['mark@oakline.example'], 'org': 'oakline'}),
    'elena': ('person', 'Elena Costa', {'emails': ['elena@brightwater.example'], 'org': 'brightwater'}),
    'ruiz': ('person', 'Elena Costa-Ruiz', {'emails': ['elena@costaruiz.example']}),
    'jonas': ('person', 'Jonas Weber', {'emails': ['jonas@acme.example']}),
    'grace': ('person', 'Grace Hill', {'emails': ['grace@home.example']}),
    'ivo': ('person', 'Ivo Petrov', {'emails': ['ivo@petrovbouw.example']}),
    'bram': ('person', 'Bram de Vries', {'emails': ['bram@front.example'], 'org': 'front'}),
    'lena': ('person', 'Лена Орлова', {'emails': ['lena@romashka.example'], 'org': 'romashka'}),
    'fernhill': ('org', 'Fernhill Clinics', {'domain': 'fernhill.example'}),
    'oakline': ('org', 'Oakline Logistics', {'domain': 'oakline.example'}),
    'brightwater': ('org', 'Brightwater', {'domain': 'brightwater.example'}),
    'harbor': ('org', 'Harbor Print', {'domain': 'harborprint.example'}),
    'front': ('org', 'Front', {'domain': 'front.example'}),
    'romashka': ('org', 'Ромашка', {'domain': 'romashka.example'}),
    'rollout': ('project', 'Fernhill rollout', {'people': ['nora', 'tomf', 'jonas'], 'orgs': ['fernhill']}),
    'renewal': ('project', 'Oakline renewal 2027', {'people': ['priya', 'mark'], 'orgs': ['oakline']}),
    'website': ('project', 'Website', {'people': ['elena', 'jonas'], 'orgs': ['brightwater']}),
    'kitchen': ('project', 'Kitchen renovation', {'people': ['ivo', 'ruiz'], 'orgs': []}),
    'atlas': ('project', 'Atlas', {'people': ['jonas', 'bram'], 'orgs': ['front']}),
    'annual': ('project', 'Annual report', {'people': ['tomh'], 'orgs': ['harbor']}),
}

FORTY = ', '.join(f'{a} {b}' for a, b in zip(
    ['Ada', 'Ben', 'Cleo', 'Dirk', 'Esme', 'Finn', 'Gita', 'Hugo', 'Iris', 'Jack', 'Kira', 'Liam', 'Mona', 'Nils', 'Olga', 'Paul', 'Quinn', 'Rosa',
     'Sven', 'Tara', 'Uma', 'Vera', 'Wim', 'Xena', 'Yara', 'Zeno', 'Abel', 'Bibi', 'Carl', 'Dora', 'Emil', 'Fay', 'Gus', 'Hana'],
    ['Moss', 'Reed', 'Park', 'Lane', 'Wood', 'Dale', 'Shaw', 'Ford', 'Bell', 'Cole', 'Hale', 'Nash', 'Pike', 'Rowe', 'Sims', 'Tate', 'Vane'] * 2))


def doc(id_, case, title, text, about=(), folder='', held=False):
    return {'id': id_, 'case': case, 'title': title, 'text': text, 'folder': folder, 'about': set(about), 'held': held}


DOCS = [
    # ------------------------------------------------------------------ named: the plain cases
    doc('n1', 'title', 'Nora Lindqvist', 'Runs operations at the clinics.\n\nPrefers calls before ten. Two kids, sails in summer.', ['nora']),
    doc('n2', 'title', 'Call with Priya Raman', 'She wants a fixed price for two years.\n\nPriya will send the volumes on Friday. Next: draft the offer.', ['priya']),
    doc('n3', 'title', 'Fernhill rollout kickoff', 'Six sites, two a month.\n\nNora signs off on each site. Tom Baker trains the front desks.', ['rollout', 'fernhill']),
    doc('n4', 'title', 'Brightwater pricing', 'Brightwater pays per seat now. For Brightwater a flat fee works better, since the crew changes every season.', ['brightwater']),
    doc('n5', 'body', 'Notes from Tuesday', 'Long talk with Nora Lindqvist about the budget.\n\nNora can move money from training to hardware if we decide this month.\n\n'
        'What Nora needs from us: one page with costs per site.', ['nora']),
    doc('n6', 'body', 'Account plan', 'Oakline Logistics ships for three retailers.\n\nOakline has 140 drivers and one planner.\n\nRisk: Oakline is talking to two others.\n\n'
        'Next step with Oakline is a visit in March.', ['oakline']),
    doc('n7', 'folder', 'Quotes', 'Tiles 1,900. Worktop 2,400, oak. Plumber comes in week 12.', ['kitchen'], folder='Home/Kitchen renovation'),
    doc('n8', 'folder', 'Open questions', 'Who hosts the images? Do we keep the old blog?', ['website'], folder='Projects/Website'),
    doc('n9', 'title', 'Лена Орлова: договор', 'Лена просит скидку на второй год. Орлова пришлёт документы в понедельник.', ['lena']),
    doc('n10', 'title', 'Meeting Bram de Vries', 'Bram wants to see the numbers first. Follow up after the holidays.', ['bram']),
    doc('n11', 'title', 'Oakline renewal 2027 - terms', 'Two years, capped at 3 percent. Mark Stone checks the liability part.', ['renewal', 'oakline']),
    doc('n12', 'title', 'Gift ideas Grace Hill', 'A book on ferns. Tickets for the lake concert.', ['grace']),
    # ------------------------------------------------------------------ same names
    doc('s1', 'same name', 'Tom Baker', 'Lunch on Thursday. Bring the drawings.', []),
    doc('s2', 'same name', 'Call Tom Baker', 'Paper prices go up in May. Harbor Print can hold the old price until April if we order now.', ['tomh', 'harbor']),
    doc('s3', 'same name', 'Training plan with Tom Baker', 'Reach him at tom.baker@fernhill.example. Front desk staff first, then the nurses.', ['tomf']),
    doc('s4', 'same name', 'Elena Costa-Ruiz drawings', 'The wall between kitchen and hall can go. Elena sends new drawings.', ['ruiz']),
    doc('s5', 'first name only', 'Tom', 'Birthday on 4 May. Likes climbing.', []),
    doc('s6', 'first name only', 'Coffee with Elena', 'She may change jobs in spring. Ask again in February.', []),
    doc('s7', 'near name', 'Grace Hill Road parking', 'Permit costs 40 a month. The office on Grace Hill Road has six spaces.', []),
    doc('s8', 'near name', 'Mark stone samples', 'Mark stone samples with tape before they go back to the shop.', []),
    # ------------------------------------------------------------------ lists and daily notes
    doc('l1', 'list', 'Guest list summer party', FORTY + ', Nora Lindqvist, Priya Raman, Jonas Weber, Elena Costa, Bram de Vries, Grace Hill', []),
    doc('l2', 'daily note', '2026-11-03', '- Mailed Nora Lindqvist the new dates\n- Priya Raman: call back\n- Lunch with Jonas Weber\n- Ivo Petrov comes at four\n'
        '- Mark Stone asked about the invoice\n- Elena Costa sent logos\n- Groceries', []),
    doc('l3', 'daily note', 'Weekly review 44', 'Went well: the talk. Nora Lindqvist was happy.\n\nSlow: hiring.\n\nNext week: budget, dentist, Oakline Logistics visit.', []),
    doc('l4', 'one mention', 'How we do discounts', 'Never more than 15 percent. Ask finance above that.\n\nExample: Priya Raman got 10 percent in 2024.\n\nWrite the reason in the CRM.\n\n'
        'A discount ends with the term.', []),
    doc('l5', 'one mention', 'Book notes: Deep work', 'Block mornings. Quit most tools. Jonas Weber recommended it.\n\nDepth beats hours.', []),
    doc('l6', 'one mention', 'Vacation packing', 'Passports, sunscreen, chargers. Give the key to Grace Hill.\n\nWater the plants before we go.', []),
    # ------------------------------------------------------------------ common words as names
    doc('w1', 'common word', 'Front page ideas', 'Bigger photo. The front should load in a second. Front and back of the flyer match.', []),
    doc('w2', 'common word', 'Website performance reading list', 'Articles on caching, images and fonts. Every website gets slower with time.', []),
    doc('w3', 'common word', 'Atlas of the northern birds', 'Maps by month. The Atlas has 300 species.', []),
    doc('w4', 'common word', 'Annual report 2019 Oakline Logistics', 'Revenue up 4 percent. Oakline Logistics opened a second depot. Oakline has no debt.', ['oakline']),
    doc('w5', 'common word', 'Front', 'Bram de Vries runs support there. Contract at front.example until June.', ['front']),
    # ------------------------------------------------------------------ about it without its name
    doc('c1', 'no name', 'Site by site plan', 'Week 3: Nora opens the first two locations. Week 7: Tom trains the desks in the next two.\n\nJonas brings the tablets. Every clinic gets one spare.', ['rollout']),
    doc('c2', 'no name', 'What we can give them', 'They pay 48,000 a year now and want two more years. Priya cares about the cap, Mark about liability.\n\nWe can go to 3 percent.', ['renewal']),
    doc('c3', 'no name', 'Demolition week', 'Sink out on Monday, wall on Tuesday. Ivo brings two people. Eat at the neighbors until Friday.', ['kitchen']),
    # ------------------------------------------------------------------ held out
    doc('h1', 'title', 'Elena Costa intro', 'Met at the fair. Leads marketing, wants new photos every season.', ['elena'], held=True),
    doc('h2', 'title', '2026-10-12 Jonas Weber 1:1', 'Wants to lead a team. Jonas will write down what he would change first.', ['jonas'], held=True),
    doc('h3', 'title', 'Harbor Print quote', 'Harbor Print asks 0.12 a page. Delivery in five days.', ['harbor'], held=True),
    doc('h4', 'title', 'Budget Kitchen renovation', 'Total 18,000. Ivo needs a third up front.', ['kitchen'], held=True),
    doc('h5', 'body', 'Trip report', 'Visited Ромашка on Wednesday. Лена Орлова showed the plant.\n\nЛена wants the contract in two languages.\n\nОрлова decides alone.', ['lena'], held=True),
    doc('h6', 'body', 'References for the tender', 'Fernhill Clinics is the best reference we have.\n\nFernhill moved six sites in three months.\n\nAsk Fernhill for a quote by May.', ['fernhill'], held=True),
    doc('h7', 'folder', 'Draft letter', 'Dear all, prices stay the same this year. Yours, the team.', ['oakline'], folder='Clients/Oakline Logistics', held=True),
    doc('h8', 'same name', 'Tom Baker and the invoice', 'Tom Baker says it was paid. Check the bank.', [], held=True),
    doc('h9', 'same name', 'Tom Baker, brochure', 'Tom Baker at Harbor Print wants the files as PDF. Tom prints on Monday.', ['tomh'], held=True),
    doc('h10', 'first name only', 'Priya wedding speech', 'Start with the ski trip. Keep it under three minutes. Priya laughs at the bus story.', [], held=True),
    doc('h11', 'list', 'Team directory', 'Jonas Weber, engineering\nBram de Vries, partner\nNora Lindqvist, customer\nMark Stone, customer\nElena Costa, agency\nIvo Petrov, contractor', [], held=True),
    doc('h12', 'daily note', '2026-12-01', 'Slept badly. Nora Lindqvist moved the call. Nora is sick, says Jonas Weber.\n\nBought paint. Ivo Petrov late again.\n\nRead for an hour. Early night.', [], held=True),
    doc('h13', 'one mention', 'Pricing principles', 'Charge for value. Brightwater taught us that seats are a bad unit.\n\nRaise prices once a year.\n\nTell people early.', [], held=True),
    doc('h14', 'one mention', 'Recipe: lentil soup', 'Onion, carrot, cumin. From Grace Hill.\n\nSimmer for forty minutes.', [], held=True),
    doc('h15', 'common word', 'Up front costs', 'Front loaded plans fail. Pay up front only with a discount.', [], held=True),
    doc('h16', 'common word', 'Website', 'Elena Costa makes the new pages, Jonas Weber the forms. Live in March.', ['website'], held=True),
    doc('h17', 'near name', 'Baker Tom Lane bakery', 'Best bread in town, closed on Mondays.', [], held=True),
    doc('h18', 'common word', 'Annual report', 'Paper: 120 grams. Tom Baker of Harbor Print needs the text by the 9th.', ['annual'], held=True),
    doc('h19', 'no name', 'Questions for the second depot', 'Does the cap hold when volumes double? Mark wants an answer before he signs. Priya has the volumes.', ['renewal'], held=True),
    doc('h20', 'no name', 'Desk training', 'One hour per desk, on the tablet. Tom does the first group, Nora sits in.', ['rollout'], held=True),
    doc('h21', 'body', 'Talk prep', 'Story one: how Priya Raman cut her night shifts.\n\nStory two: the printer that never worked.\n\nStory three: what a school taught us.', [], held=True),
    doc('h22', 'title', 'Atlas - open points', 'Bram de Vries waits for the export. Jonas Weber fixes the import.', ['atlas'], held=True),
]
