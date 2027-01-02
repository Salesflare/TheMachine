"""The builder's own worlds for what is ready at the next occasion (run.py ready): each one kind of work, what comes in at that moment, and whether a piece should
be there. Everything is made up. {'case', 'label' (the sorting given; without one the small model sorts), 'due', 'comes', 'has', 'never'}."""
import cases

KIM, CLAIRE = ('Kim Moss', 'kim@payroll.example'), ('Claire Dumont', 'claire@ledger.example')


def one(name, language, seed, make):
    b = cases.Build(name, language, seed)
    make(b)
    return b.done(('work', True))


def hours(days, at=(15, 16, 14)):
    def make(b):
        for n, day in enumerate(days):
            a, c = 30 + n * 2, 6 + n
            b.add(f'chat{n}', day, False, ('Bo Lind', ''), 'Bo Lind', f'Time clock for Sam this week: {a} workshop, {c} on site', hour=11)
            b.messages[-1].update(kind='slack.message', account='sl')
            b.add(f'h{n}', day, True, KIM, 'Hours', f'Hi Kim, my hours this week: {a} in the workshop and {c} on site. Sam', work='work', hour=at[n % 3])
    return make


def told(b):
    """Each week a foreman says what is done; the owner's report says it again."""
    b.report('work', 10)
    jobs = cases.REPORT['jobs']
    for n in range(10):
        at = 10 - n
        late = next(x['text'] for x in b.messages if x['day'] == 3 + 7 * n).split('Retards : ')[1].split('.')[0]
        b.add(f'foreman{n}', 4 + 7 * n, False, ('Luc Petit', 'luc@chantier.example'), 'Avancement du chantier',
              f"Bonjour Sam, chantier de la semaine : {jobs[at % 9]} terminé. On attaque {jobs[(at + 1) % 9]} la semaine prochaine. Retards : {late}. Luc", hour=11)


def prices(b):
    for n in range(7):
        who, thing = b.person(n), ('oak table', 'pine shelf', 'walnut desk', 'ash chair')[n % 4]
        b.add(f'p{n}', 4 + 6 * n, False, who, 'Price question', f'Hi Sam, what would a {thing} of {100 + n * 7} cm cost, and when could it be ready?', hour=9)
        b.add(f'p{n}', 4 + 6 * n, True, who, 'Re: Price question', f'Hi {who[0].split()[0]}, thanks for asking. That one is {b.rng.randrange(400, 2400)} euros, oiled by hand, and you can pick it up at the '
              'workshop. Delivery is possible too. Shall I put it on the list? Sam', work='work', hour=14)


def worlds():
    talk = next(m for m in cases.machines() if m['name'] == 'one-talk')
    friday = lambda text, **more: [{'who': 'Bo Lind', 'kind': 'slack.message', 'text': text, 'after': 88.5, **more}]  # noqa: E731 - on the day itself, before the piece is due
    return [
        {'case': one('hours-en', 'English', 31, hours((3, 10, 17))), 'label': 'Sending the weekly hours', 'due': True, 'has': ('41', '9', 'Kim'), 'never': ('34',),
         'comes': friday('Time clock for Sam this week: 41 workshop, 9 on site')},
        {'case': one('invoices-nl', 'Dutch', 32, lambda b: b.forward('invoices-nl', 6, 2)), 'due': True, 'has': ('2077',),
         'comes': [{'who': 'Firma9 <info@firma9.example>', 'subject': 'Factuur 2077', 'text': 'Beste klant, in bijlage vindt u factuur 2077. Gelieve te betalen binnen 30 dagen.', 'files': ['factuur-2077.pdf']}]},
        {'case': one('vat-de', 'German', 33, lambda b: b.answer('vat-de', 5, 2, spread=6)), 'label': 'Die USt-IdNr. angeben', 'due': True, 'has': ('000 111 222', 'Bodil'),
         'comes': [{'who': 'Bodil Strand <bodil@strand.example>', 'subject': 'Angaben für die Buchhaltung', 'text': 'Guten Tag, für unsere Unterlagen brauchen wir noch Ihre USt-IdNr. Danke, Bodil Strand'},
                   {'who': 'Cyril Roux <cyril@roux.example>', 'subject': 'Lieferung', 'text': 'Hallo Sam, die Lieferung ist heute angekommen, alles in Ordnung. Cyril'}]},
        {'case': one('report-fr', 'French', 34, told), 'label': 'Envoyer le point chantier de la semaine', 'due': True, 'has': ('terrasse', 'Paul'),
         'comes': [{'who': 'Luc Petit <luc@chantier.example>', 'subject': 'Avancement du chantier', 'after': 73,
                    'text': 'Bonjour Sam, chantier de la semaine : la terrasse terminé. On attaque la clôture la semaine prochaine. Retards : aucun. Luc'}]},
        {'case': one('prices-en', 'English', 35, prices), 'label': 'Answering price questions', 'due': False,  # the price and the day are in no message: nothing much to get ready
         'comes': [{'who': 'Bodil Strand <bodil@strand.example>', 'subject': 'Price question', 'text': 'Hi Sam, Bodil here. What would a walnut desk of 285 cm cost, and when could it be ready?'}]},
        # silent
        {'case': one('by-hand', 'English', 36, hours((3, 10, 17, 24))), 'label': 'Sending the weekly hours', 'due': False,
         'comes': [*friday('Time clock for Sam this week: 41 workshop, 9 on site'), {'who': 'Kim Moss <kim@payroll.example>', 'out': True, 'subject': 'Hours', 'after': 90, 'text': 'Hi Kim, my hours this week: 41 in the workshop and 9 on site. Sam'}]},
        {'case': one('nowhere', 'English', 37, lambda b: b.each('work', (1, 31, 61, 92, 122), CLAIRE, 'Month figures', [(f'Hi Claire, this month: {900 + n * 31} in, {400 + n * 17} out. Sam',) for n in range(5)])),
         'label': 'Sending the month figures', 'due': False},
        {'case': one('other-de', 'German', 38, lambda b: b.answer('vat-de', 5, 2, spread=6)), 'label': 'Die USt-IdNr. angeben', 'due': False,
         'comes': [{'who': 'Bodil Strand <bodil@strand.example>', 'subject': 'Ihre Angaben', 'text': 'Guten Tag, danke, Ihre USt-IdNr. ist angekommen und eingetragen. Bodil Strand'}]},
        {'case': talk, 'due': False, 'comes': [{'who': 'Theo Brandt <theo@building.example>', 'subject': 'The new lease', 'thread': 'one-talk-talk-en', 'text': 'The copy is in. When do you want the keys?'}]},
    ]
