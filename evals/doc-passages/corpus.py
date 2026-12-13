"""The made-up documents and questions of the doc-passages eval (README.md): long docs with headings, PDFs with pages,
sheets with rows and short notes, each fact planted at a known place among filler that shares its words. Built the
same way every time (a fixed seed), so the arms read the same corpus. Every name, number and place here is made up."""
import random

SEED = 2026_12_13

# (doc, place, the fact as the document states it, the answer a reader needs, the question as a to-do title)
# doc: an id below; place: a section name, a page number or a sheet's row (counting the header as row 1)
FACTS = [
    ('handbook', 'Travel', 'Train travel is booked in second class unless the trip takes longer than four hours.', 'four hours',
     'When may Ines book first class on the train for the Ghent trip'),
    ('handbook', 'Expenses', 'Receipts for expenses must be uploaded within 45 days or the claim is refused.', '45 days',
     'Remind Tomas how long he has to upload his expense receipts'),
    ('handbook', 'Equipment', 'Every new hire may pick a laptop up to EUR 1,900 from the approved list.', '1,900',
     'Budget for the laptop of the new designer'),
    ('lease', 'Notice', 'Either party may end the Lisbon office lease with a notice period of 90 days before renewal.', '90 days',
     'Reply to the landlord about the notice period on the Lisbon lease'),
    ('lease', 'Rent', 'The yearly rent rises by the consumer price index, capped at 3.5 percent.', '3.5 percent',
     'Check the cap on the rent increase for the office lease'),
    ('lease', 'Parking', 'The lease includes six parking spaces in the basement of block C.', 'six parking spaces',
     'How many parking spaces come with the Lisbon office'),
    ('security', 'Passwords', 'Passwords are rotated only after a suspected leak; the minimum length is 14 characters.', '14 characters',
     'Answer the auditor on our password length rule'),
    ('security', 'Laptops', 'A lost laptop is reported to the security desk within 2 hours so it can be wiped remotely.', '2 hours',
     'What to do now that Bram lost his laptop on the train'),
    ('security', 'Visitors', 'Visitors sign in at reception and wear an orange badge at all times.', 'orange badge',
     'Prepare the visitor rules for the partner day'),
    ('onboarding', 'First week', 'On day three every new hire shadows a support call with the customer team.', 'day three',
     'Plan the first week for the new account manager'),
    ('onboarding', 'Mentors', 'Each new hire gets a mentor from another team for the first 60 days.', '60 days',
     'Find a mentor for the new developer and say for how long'),
    ('onboarding', 'Tools', 'Access to the finance tools is granted only after the second week.', 'second week',
     'When does the new controller get access to the finance tools'),
    ('pricing', 'Discounts', 'Sales may give up to 15 percent discount without approval; more needs the finance lead.', '15 percent',
     'Can I give Northwind a 20 percent discount on the renewal'),
    ('pricing', 'Nonprofits', 'Registered nonprofits get the Growth plan at half price for the first year.', 'half price',
     'Quote for the animal shelter that asked about nonprofit pricing'),
    ('pricing', 'Annual billing', 'Annual billing is invoiced up front and can be paid in two installments on request.', 'two installments',
     'Can the school pay the annual invoice in parts'),
    ('style', 'Numbers', 'In customer emails, numbers below ten are written out as words.', 'written out as words',
     'Fix the numbers in the newsletter draft before it goes out'),
    ('style', 'Tone', 'We sign customer emails with the first name only, never a job title.', 'first name only',
     'How should the support team sign their emails'),
    ('style', 'Dates', 'Dates are written day first with the month spelled out, like 4 March 2027.', 'day first',
     'Which date format do we use in the release notes'),
    ('runbook', 'Backups', 'Database backups run at 02:40 and are kept for 35 days in the cold bucket.', '35 days',
     'How far back can we restore the customer database'),
    ('runbook', 'Incidents', 'A severity one incident pages the on-call engineer and the head of engineering within 5 minutes.', '5 minutes',
     'Who gets paged for the outage this morning and how fast'),
    ('runbook', 'Deploys', 'No deploys go out on Friday after 15:00 unless they fix an incident.', 'Friday after 15:00',
     'Can we ship the billing fix on Friday afternoon'),
    ('board', 'Hiring plan', 'The board approved four new engineering roles for the first half of 2027.', 'four new engineering roles',
     'How many engineers may we hire in the first half of next year'),
    ('board', 'Runway', 'At the current burn the company has a runway of 26 months.', '26 months',
     'What runway did we tell the board'),
    ('board', 'Option pool', 'The option pool is topped up to 12 percent before the next round.', '12 percent',
     'Answer the candidate about the size of the option pool'),
    # PDFs: the place is a page
    ('insurance', 7, 'Water damage from a burst pipe is covered up to EUR 25,000 per claim.', '25,000',
     'Is the burst pipe in the storage room covered by our insurance'),
    ('insurance', 12, 'Laptops taken abroad are covered only for trips shorter than 30 days.', '30 days',
     'Is the laptop covered on the two month stay in Montreal'),
    ('insurance', 18, 'A claim must be filed within 8 days of the damage being found.', '8 days',
     'Deadline to file the insurance claim for the flooded storage'),
    ('supplier', 5, 'Late delivery of the cardboard boxes earns a credit of 2 percent per week of delay.', '2 percent per week',
     'Ask Kartonhuis for the credit on the late box delivery'),
    ('supplier', 11, 'The supplier agreement renews each year on 1 April unless ended in writing.', '1 April',
     'When does the box supplier agreement renew'),
    ('supplier', 16, 'Prices are fixed for 18 months from signing, after which they follow the paper index.', '18 months',
     'How long are the cardboard prices fixed'),
    ('grant', 3, 'The innovation grant covers 40 percent of eligible staff costs.', '40 percent',
     'How much of the staff costs does the innovation grant pay'),
    ('grant', 9, 'The final report on the grant is due within 3 months after the project ends.', '3 months',
     'When is the final grant report due'),
    ('grant', 14, 'Equipment bought with grant money must stay in the company for 5 years.', '5 years',
     'Can we sell the test bench we bought with the grant'),
    ('warranty', 4, 'The espresso machine warranty covers parts and labor for 24 months.', '24 months',
     'Is the broken espresso machine still under warranty'),
    ('warranty', 10, 'Descaling at least once a month is required for the warranty to apply.', 'once a month',
     'What maintenance does the coffee machine warranty require'),
    ('warranty', 15, 'Repairs are done on site within 3 working days in Belgium and the Netherlands.', '3 working days',
     'How soon will the espresso machine repair happen'),
    # sheets: the place is a row
    ('budget', 37, 'Marketing,Trade fair stand Utrecht,EUR 18400,2027-03-10', '18400',
     'What did we budget for the Utrecht trade fair stand'),
    ('budget', 112, 'Facilities,New office chairs,EUR 6250,2027-02-01', '6250',
     'Check the office chairs line in the budget'),
    ('budget', 204, 'Engineering,Load testing service,EUR 3900,2027-05-20', '3900',
     'Approve the load testing spend if it is in the budget'),
    ('inventory', 58, 'SKU-4471,Walnut desk organizer,Shelf B3,214', 'Shelf B3',
     'Where is the walnut desk organizer stored'),
    ('inventory', 141, 'SKU-9020,Linen notebook A5,Shelf F1,37', 'Shelf F1',
     'How many linen notebooks are left and where are they'),
    ('inventory', 260, 'SKU-1188,Brass pen holder,Shelf K7,402', 'Shelf K7',
     'Find the brass pen holders for the gift order'),
    ('contacts', 23, 'Kartonhuis,Freya Vos,accounts payable,+32 470 11 22 33', 'Freya Vos',
     'Who handles payments at Kartonhuis'),
    ('contacts', 96, 'Northwind Paper,Joris Lenaerts,sales,+32 471 98 76 54', 'Joris Lenaerts',
     'Who is our sales contact at Northwind Paper'),
    # short notes
    ('note-wifi', None, 'The guest wifi password for the Ghent office is LanternField88.', 'LanternField88',
     'Send the guest wifi password to the visiting partner in Ghent'),
    ('note-dentist', None, 'Dentist appointment moved to Thursday 21 January at 08:15.', '08:15',
     'When is the dentist appointment'),
    ('note-gift', None, 'For the team gift we settled on a cooking class at Atelier Peper, EUR 65 per person.', 'Atelier Peper',
     'Book the cooking class for the team gift'),
    ('note-car', None, 'The car lease of the company Skoda ends on 30 June 2027 with 120,000 km allowed.', '120,000 km',
     'How many kilometers does the company car lease allow'),
]

DOCS = {  # id: (kind, title, form)
    'handbook': ('docs.page', 'Employee handbook', 'doc'), 'lease': ('docs.page', 'Lisbon office lease', 'doc'),
    'security': ('docs.page', 'Security policy', 'doc'), 'onboarding': ('notion.page', 'Onboarding guide', 'doc'),
    'pricing': ('docs.page', 'Pricing and discounts policy', 'doc'), 'style': ('obsidian.note', 'Writing style guide', 'doc'),
    'runbook': ('docs.page', 'Operations runbook', 'doc'), 'board': ('docs.page', 'Board meeting minutes', 'doc'),
    'insurance': ('docs.page', 'Office insurance policy.pdf', 'pdf'), 'supplier': ('docs.page', 'Packaging supplier agreement.pdf', 'pdf'),
    'grant': ('docs.page', 'Innovation grant conditions.pdf', 'pdf'), 'warranty': ('docs.page', 'Espresso machine warranty.pdf', 'pdf'),
    'budget': ('docs.page', 'Budget 2027', 'sheet'), 'inventory': ('docs.page', 'Warehouse inventory', 'sheet'),
    'contacts': ('docs.page', 'Supplier contacts', 'sheet'),
    'note-wifi': ('obsidian.note', 'Ghent office', 'note'), 'note-dentist': ('obsidian.note', 'Appointments', 'note'),
    'note-gift': ('obsidian.note', 'Team gift ideas', 'note'), 'note-car': ('obsidian.note', 'Company car', 'note'),
}

HEADERS = {'budget': 'Team,Item,Amount,Date', 'inventory': 'SKU,Product,Location,Stock', 'contacts': 'Company,Name,Role,Phone'}
EXTRA_SECTIONS = ['Introduction', 'Scope', 'Definitions', 'Responsibilities', 'Review', 'History', 'Contacts', 'Appendix',
                  'Exceptions', 'Approvals', 'Reporting', 'Changes']
# filler words: the questions' own common words among plain office words, so other parts and other documents match a
# question too; names (a capitalized word past the first) stay where their fact is, as names do
TOPIC = sorted({w.strip('.,').lower() for f in FACTS for n, w in enumerate(f[4].split()) if len(w) > 4 and (n == 0 or not w[0].isupper())})
PLAIN = ('team quarter review process policy update plan meeting customer office project report budget schedule '
         'agreement contract support finance planning owner partner question decision summary notes').split()


def sentence(rnd):
    words = rnd.sample(PLAIN, 5) + rnd.sample(TOPIC, 2)
    rnd.shuffle(words)
    return ' '.join(words).capitalize() + ' are discussed in this part, with the details agreed last ' + rnd.choice(
        ('month', 'week', 'year', 'quarter')) + '.'


def paragraph(rnd, n=5):
    return ' '.join(sentence(rnd) for _ in range(n))


def build():
    """(docs, cases): docs [{id, kind, title, form, text}] where a PDF's pages are apart by '\\f' and a sheet is CSV;
    cases [{id, split, query, doc, answer, place}]: every other fact held out."""
    rnd = random.Random(SEED)
    by_doc = {}
    for f in FACTS:
        by_doc.setdefault(f[0], []).append(f)
    docs = []
    for doc_id, (kind, title, form) in DOCS.items():
        facts = by_doc.get(doc_id, [])
        if form == 'doc':  # ~45,000 characters: sections of filler, the facts deep in their own sections
            names = [f[1] for f in facts]
            sections = EXTRA_SECTIONS[:4] + names[:1] + EXTRA_SECTIONS[4:8] + names[1:2] + EXTRA_SECTIONS[8:10] + names[2:] + EXTRA_SECTIONS[10:]
            out = [f'# {title}']
            for name in sections:
                out.append(f'## {name}')
                fact = next((f for f in facts if f[1] == name), None)
                paras = [paragraph(rnd) for _ in range(6)]
                if fact:
                    paras[4] = paragraph(rnd, 3) + ' ' + fact[2] + ' ' + paragraph(rnd, 2)
                out += paras
            text = '\n\n'.join(out)
        elif form == 'pdf':  # 20 pages of filler, the facts on their pages
            pages = []
            for n in range(1, 21):
                fact = next((f for f in facts if f[1] == n), None)
                body = [paragraph(rnd) for _ in range(4)]
                if fact:
                    body[2] = paragraph(rnd, 2) + ' ' + fact[2] + ' ' + paragraph(rnd, 2)
                pages.append(f'{title[:-4]} - page {n}\n\n' + '\n\n'.join(body))
            text = '\f'.join(pages)
        elif form == 'sheet':  # 300 rows, the facts on their rows
            rows = [HEADERS[doc_id]]
            for n in range(2, 301):
                fact = next((f for f in facts if f[1] == n), None)
                if fact:
                    rows.append(fact[2])
                elif doc_id == 'budget':
                    rows.append(f"{rnd.choice(['Marketing', 'Facilities', 'Engineering', 'Sales'])},{rnd.choice(TOPIC).capitalize()} {rnd.choice(PLAIN)},EUR {rnd.randrange(500, 20000)},2027-{rnd.randrange(1, 13):02d}-{rnd.randrange(1, 28):02d}")
                elif doc_id == 'inventory':
                    rows.append(f"SKU-{rnd.randrange(1000, 9999)},{rnd.choice(TOPIC).capitalize()} {rnd.choice(PLAIN)},Shelf {rnd.choice('ABCDEFGHJK')}{rnd.randrange(1, 9)},{rnd.randrange(1, 500)}")
                else:
                    rows.append(f"{rnd.choice(TOPIC).capitalize()} {rnd.choice(PLAIN).capitalize()},Person {n},{rnd.choice(PLAIN)},+32 470 {rnd.randrange(10, 99)} {rnd.randrange(10, 99)} {rnd.randrange(10, 99)}")
            text = '\n'.join(rows)
        else:  # a short note: the fact among a few lines
            text = paragraph(rnd, 2) + '\n\n' + facts[0][2] + '\n\n' + paragraph(rnd, 1)
        docs.append({'id': doc_id, 'kind': kind, 'title': title, 'form': form, 'text': text})
    cases = [{'id': f'Q{n + 1}', 'split': 'dev' if n % 3 == 0 else 'heldout', 'query': f[4], 'doc': f[0], 'answer': f[3], 'place': f[1]}
             for n, f in enumerate(FACTS)]
    return docs, cases
