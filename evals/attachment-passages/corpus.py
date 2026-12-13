"""The made-up emails, files and questions of the attachment-passages eval (README.md): emails whose files (PDFs,
Word files, workbooks and decks) hold facts at a known place among filler that shares their words, the email's own
text never naming the fact. Built the same way every time (a fixed seed). Every name, number and place here is made up."""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / 'tests'))
import office_fixtures  # noqa: E402

SEED = 2026_12_13
PPTX = 'application/vnd.openxmlformats-officedocument.presentationml.presentation'
XLSX = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
DOCX = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'

# (file, place, the fact as the file states it, the answer a reader needs, the question as a to-do title)
# place: a page (PDF), a heading (Word), a row (sheet, the header is row 1) or a slide (deck)
FACTS = [
    ('quote.pdf', 3, 'The onboarding package for the Harbor rollout is quoted at EUR 4,250 one time.', '4,250',
     'Confirm the onboarding price in the Harbor quote'),
    ('quote.pdf', 7, 'Prices in this quote stay valid until 31 January 2027.', '31 January 2027',
     'Until when is the Harbor quote valid'),
    ('quote.pdf', 11, 'Support response time on the Premium tier is within 4 business hours.', '4 business hours',
     'What support response time did the Harbor quote promise'),
    ('contract.docx', 'Termination', 'Either side may end this agreement with 60 days written notice.', '60 days',
     'Reply to Lumen about the notice period in their contract'),
    ('contract.docx', 'Liability', 'Liability is capped at twelve months of fees paid.', 'twelve months',
     'Check the liability cap in the Lumen agreement'),
    ('contract.docx', 'Data location', 'Customer data is stored in the Frankfurt region only.', 'Frankfurt',
     'Where does Lumen keep our data under the contract'),
    ('pricing.xlsx', 41, ['Copperleaf', 'Growth', 'EUR 38', 'per seat per month'], 'EUR 38',
     'What seat price did we give Copperleaf'),
    ('pricing.xlsx', 87, ['Brightwater', 'Scale', 'EUR 29', 'per seat per month'], 'EUR 29',
     'Look up the Brightwater price per seat'),
    ('pricing.xlsx', 133, ['Ostrava Labs', 'Starter', 'EUR 12', 'per seat per month'], 'EUR 12',
     'Price per seat for Ostrava Labs on the sheet'),
    ('roadmap.pptx', 4, 'Offline mode ships to beta testers in week 14.', 'week 14',
     'When does offline mode reach beta testers'),
    ('roadmap.pptx', 9, 'The partner portal is paused until the security review is done.', 'security review',
     'Why is the partner portal on hold'),
    ('roadmap.pptx', 15, 'Single sign-on with Okta is planned for the second quarter.', 'second quarter',
     'When is Okta sign-in planned'),
    ('invoice.pdf', 1, 'Invoice 8812 total due: EUR 1,980.00 by bank transfer.', '1,980.00',
     'Pay invoice 8812'),
    ('invoice.pdf', 2, 'Late payments carry a fee of 1.5 percent a month.', '1.5 percent',
     'What late fee applies to invoice 8812'),
    ('minutes.docx', 'Decisions', 'The board approved hiring two support engineers in Lisbon.', 'two support engineers',
     'Follow up on the hiring decision from the board minutes'),
    ('minutes.docx', 'Budget', 'The marketing budget for next year is set at EUR 310,000.', '310,000',
     'What marketing budget did the board set'),
]

# each file: the email it came with (subject, the email's own text), its type
EMAILS = {
    'quote.pdf': ('Quote for the Harbor rollout', 'Hi, please find our quote attached. Let me know if you have questions.'),
    'contract.docx': ('Lumen agreement for signature', 'Attached is the agreement. Happy to walk through it.'),
    'pricing.xlsx': ('Updated price sheet', 'Here is the latest price sheet for the team.'),
    'roadmap.pptx': ('Roadmap deck for the review', 'Slides for Thursday attached.'),
    'invoice.pdf': ('Invoice 8812', 'Please find the invoice attached.'),
    'minutes.docx': ('Board minutes', 'Minutes from the last board meeting attached.'),
}
FORWARDS = ['quote.pdf', 'pricing.xlsx']  # forwarded again later: the same file in a second email
FILLER = ['onboarding', 'quote', 'support', 'price', 'seat', 'notice', 'contract', 'agreement', 'data', 'region', 'budget', 'invoice',
          'payment', 'fee', 'beta', 'portal', 'review', 'planned', 'quarter', 'hiring', 'board', 'team', 'rollout', 'tier', 'month']


def _filler(rng, n):
    return ' '.join(rng.choice(FILLER + ['the', 'and', 'for', 'with', 'is', 'of']) for _ in range(n)).capitalize() + '.'


def _pdf(pages):
    """A text PDF, a page a list of lines, as tests/test_file_text.py builds them."""
    def stream(body):
        return b'<</Length %d>>stream\n' % len(body) + body + b'\nendstream'
    n = len(pages)
    objects = [b'<</Type/Catalog/Pages 2 0 R>>', b'<</Type/Pages/Kids[' + b' '.join(b'%d 0 R' % (3 + i) for i in range(n)) + b']/Count %d>>' % n]
    font = 3 + 2 * n
    for i in range(n):
        objects.append(b'<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 %d 0 R>>>>/Contents %d 0 R>>' % (font, 3 + n + i))
    for lines in pages:
        text = b' T* '.join(b'(' + line.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)').encode() + b') Tj' for line in lines)
        objects.append(stream(b'BT /F1 11 Tf 14 TL 72 760 Td ' + text + b' ET'))
    objects.append(b'<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>')
    out = b'%PDF-1.7\n'
    for k, body in enumerate(objects, 1):
        out += b'%d 0 obj\n' % k + body + b'\nendobj\n'
    return out + b'trailer\n<</Root 1 0 R>>\n%%EOF\n'


def build():
    """(emails, cases): emails [{'id', 'subject', 'body', 'files': [(name, mime, bytes)]}], cases [{'id', 'file',
    'place', 'answer', 'question', 'split'}]."""
    rng = random.Random(SEED)
    facts = {}
    for name, place, fact, _, _ in FACTS:
        facts.setdefault(name, {})[place] = fact
    files = {}
    for name in EMAILS:
        planted = facts.get(name, {})
        if name.endswith('.pdf'):
            pages = 12 if name == 'quote.pdf' else 3
            files[name] = ('application/pdf', _pdf([[_filler(rng, 14) for _ in range(30)] + ([planted[p]] if p in planted else [])
                                                    for p in range(1, pages + 1)]))
        elif name.endswith('.docx'):
            heads = list(planted) + ['Scope', 'Definitions', 'Payment', 'Contacts', 'Schedule', 'Other']
            rng.shuffle(heads)
            paras = []
            for head in heads:
                paras.append(('Heading1', head))
                paras += [('', _filler(rng, 40)) for _ in range(12)]
                if head in planted:
                    paras.insert(len(paras) - rng.randrange(1, 12), ('', planted[head]))
            files[name] = (DOCX, office_fixtures.word(paras))
        elif name.endswith('.xlsx'):
            rows = [['Customer', 'Plan', 'Price', 'Unit']]
            for r in range(2, 301):
                rows.append(planted.get(r) or [f'Customer {r}', rng.choice(['Starter', 'Growth', 'Scale']), f'EUR {rng.randrange(40, 99)}',
                                               'per seat per month'])
            files[name] = (XLSX, office_fixtures.workbook({'Prices': rows, 'Notes': [['Note'], *[[_filler(rng, 10)] for _ in range(30)]]}))
        else:
            slides = []
            for s in range(1, 21):
                slides.append([f'Topic {s}: ' + _filler(rng, 3)] + [_filler(rng, 12) for _ in range(5)] + ([planted[s]] if s in planted else []))
            files[name] = (PPTX, office_fixtures.deck(slides))
    emails = [{'id': f'm-{name}', 'subject': subject, 'body': body, 'files': [(name, *files[name])]} for name, (subject, body) in EMAILS.items()]
    emails += [{'id': f'fwd-{name}', 'subject': 'Fwd: ' + EMAILS[name][0], 'body': 'Forwarding this for you.', 'files': [(name, *files[name])]}
               for name in FORWARDS]
    for k in range(10):  # mail with files that share the words and hold no answer
        name = f'notes-{k}.docx'
        data = office_fixtures.word([('Heading1', 'Notes')] + [('', _filler(rng, 40)) for _ in range(20)])
        emails.append({'id': f'f-{k}', 'subject': f'Notes {k}', 'body': 'Notes attached.', 'files': [(name, DOCX, data)]})
    cases = [{'id': i, 'file': name, 'place': place, 'answer': answer, 'question': question, 'split': 'dev' if i % 3 == 0 else 'heldout'}
             for i, (name, place, _, answer, question) in enumerate(FACTS)]
    return emails, cases
