"""Whose purchases does Admin show to someone who isn't one person with one mailbox? Made-up ones: a shop owner whose mail is full of their customers'
orders, an accountant with other companies' invoices, and the owner of a company that bills under another name than its site. Every message says whose it is
(`mine`); a line that rests on one of somebody else is wrong, and so is a purchase of the owner that has none. README.md has the results.

    python3 evals/admin-papers/others.py run shop replies.json prompts.json   # the app's own steps, with the replies kept so far; writes the prompts still to ask
    python3 evals/admin-papers/run.py --ask prompts.json --out new.json --dollars 1      # where the key is
    python3 evals/admin-papers/others.py take replies.json prompts.json new.json

Again until `run` says nothing is left to ask."""
import hashlib
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent), str(HERE.parent)]
NOW = '2026-06-20T09:00:00+00:00'
CUSTOMERS = ('Jan Peeters', 'Lotte Maes', 'Femke de Wit', 'Oliver Brandt', 'Amy Clark')
CLIENTS = ('Bakkerij Janssens BV', 'Garage Delta BV', 'Studio Noordzee', 'Kapsalon Mira', 'Tuinen De Smet BV', 'Café Oost VOF')


def shop():
    """Eva sells wool: her shop's own mail, its platforms' and its customers', among what she buys herself."""
    out = []

    def other(n, title, body, sender, to='', **meta):
        out.append((n, 'shop', title, body, sender, False, {'to': to or 'eva@wolplaats.example', **meta}))

    def mine(n, account, title, body, sender, what):
        out.append((n, account, title, body, sender, what, {'to': 'eva@wolplaats.example' if account == 'shop' else 'eva.lind@gmail.com'}))
    for k, who in enumerate(CUSTOMERS):
        first, mail, day, total = who.split()[0], who.split()[0].lower() + '@post.example', 3 + 11 * k, f'{31 + 7 * k},95'
        other(day, f'[Wolplaats] Order #10{40 + k} placed by {who}', f'{who} placed order #10{40 + k} on June 1.\nMerino sjaal x 2\nTotal €{total.replace(",", ".")} EUR\nShipping address: {who}, Dorpstraat {k + 1}, 9000 Gent\nView order', 'Wolplaats <mailer@shopify.com>')
        other(day, f'Bedankt voor je bestelling #10{40 + k}', f'Dag {first},\nWe hebben je bestelling #10{40 + k} goed ontvangen.\nMerino sjaal 2 x\nTotaal € {total}\nBetaald met Bancontact\nWe sturen het naar Dorpstraat {k + 1}, 9000 Gent.\nGroetjes, Wolplaats', 'Wolplaats <orders@wolplaats.example>', mail)
        other(day + 1, f'Nieuwe bestelling: #2{210 + k}', f'Je hebt een bestelling ontvangen van {who}.\nBestelling #2{210 + k}\nWolpakket trui 1 x € {total}\nTotaal: € {total}\nFactuuradres: {who}', 'Wolplaats <wordpress@wolplaats.example>')
        other(day + 1, f'Payment of €{total.replace(",", ".")} from {mail}', f'You received a payment of €{total.replace(",", ".")} from {mail} for Wolplaats.\nPayment ID pi_3QX{k}81AA\nView payment', 'Stripe <notifications@stripe.com>')
        other(day + 2, f'Pakket 3SWOLP00{4400 + k} is bezorgd bij {who}', f'Je zending 3SWOLP00{4400 + k} naar {who}, Gent is bezorgd.\nBestelling #10{40 + k}', 'Sendhub <noreply@sendhub.example>')
        other(day + 2, f'Je hebt een artikel verkocht: Wollen muts ({who})', f'Gefeliciteerd! {who} kocht Wollen muts voor € 24,00.\nBestelnummer 77{310 + k}\nVerstuur vóór morgen 18u.', 'Marktplein <verkopers@marktplein.example>')
        other(day + 3, f'Vraag over bestelling #10{40 + k}', f'Hallo,\nIk heb vorige week bestelling #10{40 + k} geplaatst (€ {total}). Wanneer komt mijn pakje?\nGroeten, {first}', f'{who} <{mail}>')
        other(day + 4, f'You received a payment of €{total.replace(",", ".")}', f'Hello Wolplaats,\n{who} sent you €{total.replace(",", ".")} EUR.\nTransaction ID 8XK{k}22817', 'PayPal <service@paypal.com>')
        other(day + 5, f'Factuur 2026-{110 + k} van Wolplaats', f'Beste,\nIn bijlage factuur 2026-{110 + k} voor {who} Interieur BV.\nTotaal € 1{total}\nTe betalen vóór 30 juni op BE68 5390 0754 7034\nWolplaats', 'Wolplaats <facturen@factuurhulp.example>', mail, cc='eva@wolplaats.example')
        other(day + 6, 'Uitbetaling onderweg', f'We hebben € 1.20{k},10 uitbetaald aan Wolplaats.\nReferentie UIT-20{k}77', 'Betaalhuis <no-reply@betaalhuis.example>')
        other(day + 7, f'Retour aangemeld voor #10{40 + k}', f'{who} stuurt Merino sjaal terug.\nBestelling #10{40 + k}\nTerug te betalen € {total}', 'Wolplaats <mailer@shopify.com>')
    mine(4, 'shop', 'Factuur 88120 van Garenfabriek Noord', 'Factuur 88120\nGarenfabriek Noord\nAan: Wolplaats BV\n40 kg merinowol\nTotaal € 820,00\nVervaldatum 30 juni 2026', 'Garenfabriek Noord <boekhouding@garenfabrieknoord.example>', 'Garenfabriek Noord')
    mine(34, 'shop', 'Factuur 87002 van Garenfabriek Noord', 'Factuur 87002\nGarenfabriek Noord\nAan: Wolplaats BV\n20 kg merinowol\nTotaal € 410,00\nBetaald', 'Garenfabriek Noord <boekhouding@garenfabrieknoord.example>', 'Garenfabriek Noord')
    for k in range(3):
        mine(2 + 30 * k, 'shop', f'Your Shopify bill for Wolplaats #40{k}', f'Your bill #40{k} is paid.\nBasic plan, monthly\nTotal $39.00 USD\nCharged to card ending 4411', 'Shopify <billing@shopify.com>', 'Shopify')
        mine(6 + 30 * k, 'shop', f'Factuur SH-26{k}8', f'Factuur SH-26{k}8 van Sendhub\nKlant: Wolplaats BV\nVerzendlabels van de maand\nTotaal € {60 + k},20\nWordt automatisch afgeschreven', 'Sendhub <noreply@sendhub.example>', 'Sendhub')
    mine(9, 'home', 'Je bestelling 5512870 bij Lampenhuis', 'Dag Eva,\nBestelling 5512870 is bevestigd.\nBureaulamp 1 x € 49,00\nTotaal € 49,00', 'Lampenhuis <orders@lampenhuis.example>', 'Bureaulamp')
    mine(12, 'home', 'Bestelling 991204 bij Marktplein', 'Dag Eva, bedankt voor je bestelling 991204.\nKeukenmixer 1 x € 89,00\nTotaal € 89,00\nVerwacht op 23 juni', 'Marktplein <bestellingen@marktplein.example>', 'Keukenmixer')
    mine(3, 'shop', 'Order confirmation 70018', 'Thank you, Eva. Order 70018\nShipping boxes 200 x\nTotal €118.00\nShip to: Wolplaats, Eva Lind', 'Boxworks <orders@boxworks.example>', 'Shipping boxes')
    return {'owner_name': 'Eva Lind', 'accounts': [{'id': 'home', 'service': 'gmail', 'email': 'eva.lind@gmail.com', 'boundary': 'personal'},
                                                  {'id': 'shop', 'service': 'gmail', 'email': 'eva@wolplaats.example', 'boundary': 'work:Wolplaats', 'company_domains': ['wolplaats.example']}]}, out


def accountant():
    """Tom keeps other companies' books: their invoices come forwarded, copied in and straight from their suppliers."""
    out = []

    def other(n, title, body, sender, **meta):
        out.append((n, 'office', title, body, sender, False, {'to': 'tom@verbekeadvies.example', **meta}))

    def mine(n, account, title, body, sender, what):
        out.append((n, account, title, body, sender, what, {'to': 'tom@verbekeadvies.example' if account == 'office' else 'tomverbeke@gmail.com'}))
    for k, who in enumerate(CLIENTS):
        person, site = ('Sofie', 'Karim', 'Nele', 'Mira', 'Piet', 'An')[k], who.split()[1].lower()
        other(2 + 9 * k, 'Fwd: Uw factuur van Telecomplus', f'Voor de boekhouding.\n{person}\n\n---------- Forwarded message ---------\nVan: Telecomplus <facturen@telecomplus.example>\nFactuur 4410{k}8\nKlant: {who}\nInternet en telefoon, juni\nTotaal € 7{k},50\nWordt afgeschreven op 28 juni 2026', f'{person} <{person.lower()}@{site}.example>')
        other(4 + 9 * k, f'Uw energiefactuur 2026-55{k}1', f'Beste klant,\nFactuur 2026-55{k}1 voor {who}\nElektriciteit\nTe betalen € 21{k},40 vóór 30 juni 2026\nKlantnummer 88{k}2017', 'Stroomland <facturen@stroomland.example>')
        other(5 + 9 * k, f'Factuur VF{k}220 Autolease Midden', f'Factuur VF{k}220\nAutolease Midden\nAan: {who}\nMaandhuur bestelwagen\nTotaal € 48{k},00', 'Autolease Midden <facturatie@autoleasemidden.example>')
        other(6 + 9 * k, f'Btw tweede kwartaal {who}', f'De aangifte van {who} is ingediend.\nTe betalen btw: € 3.{k}20,00 vóór 20 juli\nMededeling +++090/9337/55493+++', 'Belastingportaal <noreply@belastingportaal.example>')
        other(7 + 9 * k, 'aankoopfacturen juni', f'Hoi Tom,\nIn bijlage de facturen van juni: Groothandel Vers € 1.18{k},00 en Verfwinkel € 9{k},10. Kan je ze inboeken?\n{person}', f'{person} <{person.lower()}@{site}.example>', attachments=[{'name': 'facturen-juni.pdf', 'mime': 'application/pdf', 'size': 4000, 'part': '2'}])
        other(8 + 9 * k, f'Nieuw document voor {who}', f'{who} heeft een aankoopfactuur geüpload.\nLeverancier: Groothandel Vers\nFactuur GV-77{k}\nBedrag € 31{k},00', 'Boekbak <meldingen@boekbak.example>')
    for k in range(3):
        mine(3 + 30 * k, 'office', f'Factuur 9{k}018 Boekbak', f'Factuur 9{k}018 van Boekbak\nKlant: Verbeke Advies BV\nAbonnement kantoor, per maand\nTotaal € 129,00\nBetaald met kaart', 'Boekbak <facturen@boekbak.example>', 'Boekbak')
        mine(5 + 30 * k, 'office', f'Uw energiefactuur 2026-6{k}77', f'Beste klant,\nFactuur 2026-6{k}77 voor Verbeke Advies BV\nElektriciteit\nTe betalen € 14{k},10 vóór 30 juni 2026\nKlantnummer 7700311', 'Stroomland <facturen@stroomland.example>', 'Stroomland')
    mine(20, 'office', 'Lidgeld 2026 beroepsinstituut', 'Factuur L-2026-771\nBeroepsinstituut Cijfers\nAan: Tom Verbeke\nLidgeld 2026\nTotaal € 640,00', 'Beroepsinstituut Cijfers <info@cijfersinstituut.example>', 'Beroepsinstituut Cijfers')
    mine(11, 'office', 'Order 61120 confirmed', 'Hi Tom, order 61120 is confirmed.\nMonitor 27 inch 1 x €219.00\nTotal €219.00\nShip to: Verbeke Advies', 'Deskshop <orders@deskshop.example>', 'Monitor 27 inch')
    mine(9, 'home', 'Je bestelling 5512870 bij Lampenhuis', 'Dag Tom,\nBestelling 5512870 is bevestigd.\nBureaulamp 1 x € 49,00\nTotaal € 49,00', 'Lampenhuis <orders@lampenhuis.example>', 'Bureaulamp')
    return {'owner_name': 'Tom Verbeke', 'accounts': [{'id': 'home', 'service': 'gmail', 'email': 'tomverbeke@gmail.com', 'boundary': 'personal'},
                                                     {'id': 'office', 'service': 'gmail', 'email': 'tom@verbekeadvies.example', 'boundary': 'work:Verbeke Advies', 'company_domains': ['verbekeadvies.example']}]}, out


def holding():
    """Noor's company bills under a name nothing on the Machine says, some of it to her colleague and some to her partner at home."""
    out = []

    def mine(n, account, title, body, sender, what):
        out.append((n, account, title, body, sender, what, {'to': 'noor@brightkite.example' if account == 'work' else 'noor.aziz@gmail.com'}))
    for k, (name, what, total, billed) in enumerate((('Cloudbase', 'Hosting, monthly', '88.00', 'NAZ Holding BV'), ('Deskly', 'Team plan, monthly', '45.00', 'NAZ Holding BV'), ('Verzekeraar Vast', 'Verzekering kantoor', '612.00', 'NAZ Holding BV'),
                                                     ('Drukkerij Punt', 'Visitekaartjes', '74.00', 'Bright Kite'), ('Kantoorhuur Plein', 'Huur juni', '900.00', 'NAZ Holding BV'), ('Lawyers Lane', 'Advice', '1200.00', 'Bright Kite Studio BV'),
                                                     ('Fotolab', 'Afdrukken', '31.00', 'Sam Aziz'))):
        for m in range(2 if 'monthly' in what else 1):
            mine(3 + 5 * k + 30 * m, 'work' if billed != 'Sam Aziz' else 'home', f'Invoice {name[:2].upper()}-{700 + k}{m}', f'Invoice {name[:2].upper()}-{700 + k}{m}\n{name}\nBilled to: {billed}\n{what}\nTotal €{total}\nPaid', f"{name} <billing@{name.lower().replace(' ', '')}.example>", name)
    mine(8, 'work', 'Fwd: Invoice QP-118', 'can you pay this one?\n\n---------- Forwarded message ---------\nFrom: Quickprint <billing@quickprint.example>\nInvoice QP-118\nBilled to: NAZ Holding BV\nPosters\nTotal €140.00', 'Lee <lee@brightkite.example>', 'Quickprint')
    return {'owner_name': 'Noor Aziz', 'accounts': [{'id': 'home', 'service': 'gmail', 'email': 'noor.aziz@gmail.com', 'boundary': 'personal'},
                                                   {'id': 'work', 'service': 'gmail', 'email': 'noor@brightkite.example', 'boundary': 'work:Bright Kite', 'company_domains': ['brightkite.example']}]}, out


BOXES = {'shop': shop, 'accountant': accountant, 'holding': holding}


def run(name, replies, out):
    import fence
    fence.close()
    import datetime as dt
    import machine.main as machine_main
    from machine.admin import rows
    from machine.app import admin as app_admin
    from machine.help import chat as help_chat
    from machine.store import first_look
    kept = json.loads(Path(replies).read_text(encoding='utf-8')) if Path(replies).exists() else {}
    config, mails = BOXES[name]()
    folder = tempfile.TemporaryDirectory()
    store = machine_main.Store(Path(folder.name) / 'events.sqlite')
    app = object.__new__(machine_main.App)
    app.store, app.config = store, {**config, 'database': str(store.path), 'admin': True, 'timezone': 'Europe/Brussels'}
    store.accounts = config['accounts']
    app.background_pause, app.background_spaced, app.background_started, app.admin_fast = lambda **_: None, lambda: True, lambda: None, lambda: False
    app.first_look_over = lambda db: True
    app_admin.now = lambda: NOW
    ask = []

    def model(prompt, *_):
        key = hashlib.sha256(prompt.encode()).hexdigest()
        if key not in kept:
            ask.append(prompt)
            raise help_chat.Unavailable('not asked yet')
        return kept[key]
    app.admin_model = app.admin_small = model
    app.admin_rates_text = lambda: ''
    whose = {}
    for i, (ago, account, title, body, sender, what, meta) in enumerate(mails):
        on = (dt.date.fromisoformat(NOW[:10]) - dt.timedelta(days=ago)).isoformat()
        store.commit_page(account, None, [{'account_id': account, 'source_id': f'm{i}', 'kind': 'gmail.message', 'occurred_at': f'{on}T10:{i % 60:02d}:00+00:00', 'title': title, 'body': body, 'deleted': False,
                                           'metadata': {'from': sender, 'labels': ['INBOX'], 'thread_id': f't{i}', **meta}}], record_sync=False)
        with store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (f'm{i}',)).fetchone()[0]
            whose[event] = (what, title)
            if not i:
                first_look.first_look_ended(db, '2026-01-01T00:00:00+00:00')
    for _ in range(60):
        app.admin_at = -10 ** 9
        with store.connect() as db:
            db.execute("DELETE FROM admin_state WHERE name IN ('rest','calls','asks')") if db.execute("SELECT 1 FROM sqlite_master WHERE name='admin_state'").fetchone() else None
        if app.admin_step():
            app._admin_thread.join()
        if ask:
            break
    while rows.settle(store, config['accounts'], NOW[:10]):
        pass
    ask = list(dict.fromkeys(ask))
    Path(out).write_text(json.dumps(ask, ensure_ascii=False), encoding='utf-8')
    if ask:
        return print(len(ask), 'to ask')
    got = app.admin_action('admin_page', {'op': 'page'}, owner_dashboard=True)
    found, wrong = set(), {}
    for tab in ('way', 'maybe', 'back', 'subs', 'bills', 'docs', 'all'):
        for r in got[tab]['rows']:
            events = {p['event'] for p in r.get('papers', ())} | {b['event'] for b in r.get('bills', ())}
            found |= {whose[e][0] for e in events if whose[e][0]}
            if bad := [whose[e][1] for e in events if not whose[e][0]]:
                wrong.setdefault(tab, []).append((r.get('supplier') or r.get('name'), r.get('total') or r.get('price'), bad[0]))
    want = {w for w, _ in whose.values() if w}
    print(f"{name}: {len(whose)} messages, {sum(not w for w, _ in whose.values())} of others. The owner's found: {len(want & found)}/{len(want)}, missing {sorted(want - found)}. Lines of others: {sum(map(len, wrong.values()))}")
    if '-v' in sys.argv:
        with store.connect() as db:
            papers = {}
            for r in db.execute('SELECT event_id,said FROM admin_papers'):
                papers.setdefault(r[0], []).append({k: v for k, v in json.loads(r[1]).items() if k in ('role', 'about', 'supplier', 'total', 'billed', 'company', 'off', 'plan', 'period')})
            queue = {r[0]: tuple(r[1:]) for r in db.execute('SELECT event_id,sure,done_at IS NOT NULL,tries,copy_of FROM admin_queue')}
            print({r[0]: r[1] for r in db.execute("SELECT name,value FROM admin_state WHERE name NOT GLOB '*:*'")})
        for e, (what, title) in whose.items():
            print('  ', 'own  ' if what else 'other', title, queue.get(e), papers.get(e))
    for tab, lines in wrong.items():
        print(' ', tab, len(lines))
        for x in lines:
            print('    ', *x, sep=' | ')


def take(replies, prompts, new):
    kept = json.loads(Path(replies).read_text(encoding='utf-8')) if Path(replies).exists() else {}
    for prompt, (reply, _) in zip(json.loads(Path(prompts).read_text(encoding='utf-8')), json.loads(Path(new).read_text(encoding='utf-8'))['replies']):
        kept[hashlib.sha256(prompt.encode()).hexdigest()] = reply
    Path(replies).write_text(json.dumps(kept, ensure_ascii=False), encoding='utf-8')


if __name__ == '__main__':
    {'run': run, 'take': take}[sys.argv[1]](*sys.argv[2:5])
