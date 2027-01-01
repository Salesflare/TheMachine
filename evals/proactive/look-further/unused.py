"""Does it ask about the right subscriptions (machine/routines/unused.py)? One made-up Machine with 14 services and half a year of browser history: 5 to ask about,
9 to leave alone. The code finds them, a small model says what kind of service each is, from its invoice alone. tests/test_unused.py runs it without the model.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/look-further/unused.py [--rounds 3] [--spend 0.05]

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
    'Bookshelfy': (False, True, '5.00', 150, 'Bookshelfy: keep track of your books on our site. €5.00.'),                             # the same name under another ending
}


def day(n):
    return (TODAY - dt.timedelta(days=n)).isoformat()


def machine(path, consent=4, silent=(), cases=CASES):
    """The Store of that Machine. silent: (from, to) days ago without any browsing."""
    import machine.main as main
    from machine.admin import papers
    from machine.routines import subscriptions
    from machine.sources import browser_history as browser
    store = main.Store(path)
    store.accounts = [{'id': MAIL, 'service': 'gmail', 'boundary': 'personal', 'scope': 'personal', 'email': 'robin@home.example'},
                      {'id': BROWSER, 'service': 'browser', 'transport': 'extension', 'boundary': 'personal:browser'}]

    def mail(key, ago, who, title, body, **meta):
        return {'account_id': MAIL, 'source_id': key, 'kind': 'gmail.message', 'occurred_at': day(ago) + 'T09:00:00+00:00', 'title': title, 'body': body, 'deleted': False,
                'metadata': {'from': who, 'to': 'robin@home.example', 'thread_id': key, 'labels': ['INBOX'], **meta}}
    rows = [mail(f'{n}{ago}', ago, f'{n} <billing@{n.lower()}.example>', f'{n}: invoice', c[4]) for n, c in cases.items() for ago in (70, 40, 10)]
    rows += [mail('advert', 15, 'Quillpad <news@quillpad.example>', 'New in Quillpad', 'Quillpad has new themes.', list_unsubscribe='<https://quillpad.example/u>'),
             mail('comment', 12, 'Mapmaker <hello@mapmaker.example>', 'Ana wrote on your map', 'Ana: shall we start here?')]
    store.commit_page(MAIL, None, rows, record_sync=False, history=True)
    store.commit_page('wa', None, [{'account_id': 'wa', 'source_id': 'chat', 'kind': 'whatsapp.message', 'occurred_at': day(9) + 'T10:00:00+00:00', 'title': '', 'deleted': False,
                                    'body': 'I put our idea in Sketchroom, have a look', 'metadata': {'chat_id': '32470@s.whatsapp.net', 'chat_name': 'Ana', 'sender_name': 'Ana'}}], record_sync=False, history=True)
    sites = [('news.example', n) for n in range(0, 180, 2)] + [(f'{n.lower()}.example', c[3] + more) for n, c in cases.items() if c[3] for more in (0, 7, 20)] + [('app.bookshelfy.test', 5)]
    visits = [{'account_id': BROWSER, 'source_id': f'v{n}', 'kind': 'browser.visit', 'occurred_at': day(ago) + 'T20:00:00+00:00', 'title': site, 'body': f'https://{site}/page', 'deleted': False,
               'metadata': {'host': site}} for n, (site, ago) in enumerate(sites) if not (silent and silent[0] >= ago >= silent[1])]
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
    a = p.parse_args()
    from machine.routines import unused
    asked, good, every = run.Asked(a.spend), 0, 0
    for _ in range(a.rounds):
        # each service by itself first in price, so that none falls outside the turn: two Machines of seven
        for part in (dict(list(CASES.items())[::2]), dict(list(CASES.items())[1::2])):
            with tempfile.TemporaryDirectory() as folder:
                store = machine(Path(folder) / 'e.sqlite3', cases=part)
                with store.connect() as db:
                    rows = unused.look(db, [BROWSER], TODAY.isoformat())
                    told = [(r, db.execute('SELECT body FROM events WHERE id=?', (r['event'],)).fetchone()[0]) for r in rows]
                out = {r['name'] for r in unused.answers(asked(a.model, unused.prompt(told)), told)} if told else set()
            for n in part:
                every += 1
                good += (n in out) == CASES[n][0]
                if (n in out) != CASES[n][0]:
                    print('BAD', n, 'asked' if n in out else 'left out', '(code)' if n not in {r['name'] for r in rows} else '(model)')
    print(json.dumps({'right': f'{good} of {every}', 'dollars': round(asked.cost, 4)}))


if __name__ == '__main__':
    main()
