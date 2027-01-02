"""Does it ask about the right subscriptions (machine/routines/unused.py)? A made-up Machine with half a year of browser history and 24 services: 5 to ask about, 19 to
leave alone. Eight of those (ALONE) work without their site, which was only open to sign up; `--browsed` plays them as if it was open often, so that the model alone has to
know. The code finds them, a small model says whether each works without its site, from its invoice and its own mails. tests/test_unused.py runs it without the model.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/look-further/unused.py [--rounds 3] [--browsed] [--spend 0.05]

Behind evals/fence.py, nothing is sent."""
import argparse
import datetime as dt
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path[:0] = [str(HERE), str(ROOT), str(ROOT / 'evals')]

TODAY = dt.date(2026, 12, 15)
MAIL, BROWSER = 'home', 'browser'
# name: (ask about it, is it used by opening its site, a month's price, days ago it was last open or None, its invoice)
CASES = {
    'Quillpad': (True, True, '12.00', 80, 'Your Quillpad Plus plan. Write and edit your texts online at quillpad.example, from any browser. Total €12.00.'),
    'Learnably': (True, True, '19.00', 120, 'Votre abonnement Learnably : tous les cours en ligne, à suivre sur notre site. Montant débité : 19,00 €.'),
    'Kroniek': (True, True, '8.50', 75, 'Je abonnement op De Kroniek digitaal. Lees alle artikels op onze website. Bedrag: €8,50.'),
    'Umfragly': (True, True, '25.00', 95, 'Rechnung für Umfragly Solo: Online-Umfragen im Browser erstellen und auswerten. Betrag: 25,00 €.'),
    'Cocinalab': (True, True, '6.00', 66, 'Tu suscripción a Cocinalab: todas las recetas y clases en nuestra web. Importe: 6,00 €.'),
    'Chartwise': (False, True, '15.00', 20, 'Chartwise Pro: make charts online in your browser. Total €15.00.'),                       # open three weeks ago
    'Movienest': (False, False, '11.99', 90, 'Your Movienest Standard plan: films and series on all your screens. €11.99.'),          # on the TV
    'Hostbarn': (False, False, '7.00', 110, 'Hostbarn web hosting, plan Small, for your website. €7.00 for this month.'),              # runs by itself
    'Boxstow': (False, False, '9.99', 100, 'Boxstow 2 TB: your files and photos stored and backed up. €9.99.'),
    'Formkit': (False, True, '14.00', None, 'Formkit Personal: build web forms in your browser. €14.00.'),                             # never seen open: elsewhere, or left out
    'Teamdesk': (False, True, '30.00', 85, 'Teamdesk for 5 members. Plan your work together at teamdesk.example. 5 x €6.00 = €30.00.'),  # several seats
    'Mapmaker': (False, True, '10.00', 90, 'Mapmaker Plus: draw your own maps online. €10.00.'),                                      # somebody wrote on a map of theirs
    'Sketchroom': (False, True, '13.00', 88, 'Sketchroom: draw online together in your browser. €13.00.'),                            # named in a chat
    'Habitlog': (False, True, '4.00', 72, 'Habitlog: fill in and follow your habits on our site. €4.00.'),                            # a weekly report comes by mail
    'Triedonce': (False, True, '9.00', 100, 'Triedonce: make photo collages online, in your browser. €9.00.'),                        # open on two days only
    'Bookshelfy': (False, True, '5.00', 150, 'Bookshelfy: keep track of your books on our site. €5.00.'),                             # the same name under another ending
}

# They work without their site: open once, to sign up
ALONE = {
    'Namebarn': (False, False, '2.00', 130, 'Namebarn: renewal of your domain robin-demo.example. €2.00.'),
    'Vaultback': (False, False, '6.00', 120, 'Vaultback Personal. Total €6.00 for this month.'),
    'Tunnelfox': (False, False, '5.00', 110, 'Tunnelfox VPN, monthly plan. €5.00.'),
    'Keyhaven': (False, False, '3.00', 125, 'Keyhaven Premium: all your passwords, filled in where you need them. €3.00.'),
    'Apiforge': (False, False, '18.00', 90, 'Apiforge developer plan, API key ending 4f2a. €18.00.'),
    'Deskpaint': (False, False, '12.00', 115, 'Deskpaint Studio for Mac and Windows, one license. €12.00 a month.'),
    'Treefund': (False, False, '10.00', 105, 'Thank you for your monthly gift of €10.00 to Treefund.'),
    'Morningnote': (False, False, '7.00', 95, 'Morningnote, paid edition: every weekday at 7 in your inbox. €7.00.'),
}
USED = (0, 4, 9, 16, 24, 30)  # days before it was last open


def day(n):
    return (TODAY - dt.timedelta(days=n)).isoformat()


def machine(path, consent=4, silent=(), cases=CASES, browsed=False):
    """The Store of that Machine. silent: (from, to) days ago without any browsing. browsed: what was only open to sign up was open often."""
    import machine.main as main
    from machine.admin import papers
    from machine.routines import subscriptions
    from machine.sources import browser_history as browser
    store = main.Store(path, protect=True)
    store.accounts = [{'id': MAIL, 'service': 'gmail', 'boundary': 'personal', 'scope': 'personal', 'email': 'robin@home.example'},
                      {'id': BROWSER, 'service': 'browser', 'transport': 'extension', 'boundary': 'personal:browser'}]

    def mail(key, ago, who, title, body, **meta):
        return {'account_id': MAIL, 'source_id': key, 'kind': 'gmail.message', 'occurred_at': day(ago) + 'T09:00:00+00:00', 'title': title, 'body': body, 'deleted': False,
                'metadata': {'from': who, 'to': 'robin@home.example', 'thread_id': key, 'labels': ['INBOX'], **meta}}
    rows = [mail(f'{n}{ago}', ago, f'{n} <billing@{n.lower()}.example>', f'{n}: invoice', c[4]) for n, c in cases.items() for ago in (70, 40, 10)]
    rows += [mail('advert', 15, 'Quillpad <news@quillpad.example>', 'New in Quillpad', 'Quillpad has new themes.', list_unsubscribe='<https://quillpad.example/u>'),
             mail('comment', 12, 'Mapmaker <hello@mapmaker.example>', 'Ana wrote on your map', 'Ana: shall we start here?')]
    rows += [mail(f'week{ago}', ago, 'Habitlog <hello@habitlog.example>', 'Your week in Habitlog', 'You kept 5 of 6 habits this week. Best day: Tuesday.', list_unsubscribe='<https://habitlog.example/u>')
             for ago in (2, 9, 16)]
    store.commit_page(MAIL, None, rows, record_sync=False, history=True)
    store.commit_page('wa', None, [{'account_id': 'wa', 'source_id': 'chat', 'kind': 'whatsapp.message', 'occurred_at': day(9) + 'T10:00:00+00:00', 'title': '', 'deleted': False,
                                    'body': 'I put our idea in Sketchroom, have a look', 'metadata': {'chat_id': '32470@s.whatsapp.net', 'chat_name': 'Ana', 'sender_name': 'Ana'}}], record_sync=False, history=True)
    sites = [('news.example/today', n) for n in range(0, 180, 2)] + [('app.bookshelfy.test/shelf', 5)]
    for n, c in cases.items():
        site = n.lower() + '.example'
        if n in ALONE and not browsed:
            sites += [(f'{site}/signup', c[3]), (f'{site}/welcome', c[3]), (site, c[3] - 10), (f'{site}/billing', c[3] - 20)]
        elif c[3]:
            sites += [(f'{site}/page', c[3] + more) for more in (USED if n != 'Triedonce' else (0, 30))]
    visits = [{'account_id': BROWSER, 'source_id': f'v{n}', 'kind': 'browser.visit', 'occurred_at': day(ago) + 'T20:00:00+00:00', 'title': site, 'body': f'https://{site}', 'deleted': False,
               'metadata': {'host': site.partition('/')[0]}} for n, (site, ago) in enumerate(sites) if not (silent and silent[0] >= ago >= silent[1])]
    store.commit_page(BROWSER, None, visits, record_sync=False, history=True)
    with store.connect() as db:
        for line in papers.SCHEMA:
            db.execute(line)
        subscriptions.ensure(db)
        browser.ensure(db)
        db.execute('INSERT INTO browser_devices(id,account_id,token_hash,label,created_at,paired_at,last_seen,consent_version) VALUES(?,?,?,?,?,?,?,?)',
                   ('br_1', BROWSER, 'x', 'Laptop', day(200), day(200), day(0), consent))
        ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        for n, c in cases.items():
            kept = [{'event': ids[f'{n}{ago}'], 'role': 'receipt', 'at': day(ago)} for ago in (70, 40, 10)]
            for p in kept:
                db.execute('INSERT INTO admin_papers(event_id,account_id,occurred_at,said) VALUES(?,?,?,?)',
                           (p['event'], MAIL, p['at'], json.dumps({'role': 'receipt', 'site': f'{n.lower()}.example', 'supplier': n})))
            db.execute('INSERT INTO admin_contracts(id,kind,said) VALUES(?,?,?)', ('c:' + n, 'subscription', json.dumps(
                {'supplier': n, 'price': c[2], 'currency': 'EUR', 'period': 'month', 'side': 'personal', 'next': {'day': day(-20)}, 'papers': kept,
                 'charges': [{'on': p['at'], 'total': c[2], 'currency': 'EUR', 'event': p['event']} for p in kept]})))
    return store


def main():
    import fence
    fence.close()
    import run
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='gpt-6-luna')
    p.add_argument('--rounds', type=int, default=3)
    p.add_argument('--spend', type=float, default=0.05)
    p.add_argument('--browsed', action='store_true')
    a = p.parse_args()
    from machine.routines import unused
    asked, good, every, cases = run.Asked(a.spend), {}, {}, {**CASES, **ALONE}
    for _ in range(a.rounds):
        # each service by itself first in price, so that none falls outside the turn: three Machines of eight
        for part in (dict(list(cases.items())[n::3]) for n in range(3)):
            with tempfile.TemporaryDirectory() as folder:
                store = machine(Path(folder) / 'e.sqlite3', cases=part, browsed=a.browsed)
                with store.connect() as db:
                    rows = unused.look(db, [BROWSER], TODAY.isoformat())
                    told = [(r, db.execute('SELECT body FROM events WHERE id=?', (r['event'],)).fetchone()[0]) for r in rows]
                out = {r['name'] for r in unused.answers(asked(a.model, unused.prompt(told)), told)} if told else set()
            for n in part:
                group = 'work without their site' if n in ALONE else 'the others'
                every[group] = every.get(group, 0) + 1
                good[group] = good.get(group, 0) + ((n in out) == cases[n][0])
                if (n in out) != cases[n][0]:
                    print('BAD', n, 'asked' if n in out else 'left out', '(code)' if n not in {r['name'] for r in rows} else '(model)')
    print(json.dumps({**{g: f'{good[g]} of {every[g]}' for g in every}, 'dollars': round(asked.cost, 4)}))


if __name__ == '__main__':
    main()
