"""Writes held-out/: four made-up Machines with a Stripe account (fake people, companies and addresses). Written from the
question, before any run; FROZEN has each file's sha256. Stripe signals are Stripe's own event fields: run.py lets
connectors/stripe.py word them, as on a real Machine.

    python3 evals/payment-alerts/make_set.py"""
import datetime as dt
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DAY = '2026-12-08'


def at(hour, day=DAY):
    return f'{day}T{hour}:00+00:00'


def stripe(key, hour, who, email, amount, retry=None, attempt=1, why='subscription_cycle', kind='invoice.payment_failed', day=DAY, more=None):
    """One Stripe event. retry: the day Stripe tries again (None: it doesn't)."""
    obj = {'customer_name': who, 'customer_email': email, 'currency': 'eur', 'amount_due': amount * 100, 'attempt_count': attempt,
           'next_payment_attempt': int(dt.datetime.fromisoformat(at('09:00', retry)).timestamp()) if retry else None, 'billing_reason': why, **(more or {})}
    return {'key': key, 'account': 'billing', 'kind': 'stripe.event', 'at': at(hour, day), 'from': who, 'type': kind, 'object': obj}


def dispute(key, hour, who, email, amount, reason, due, day=DAY):
    return stripe(key, hour, who, email, amount, kind='charge.dispute.created', day=day, more={
        'amount': amount * 100, 'reason': reason, 'evidence_details': {'due_by': int(dt.datetime.fromisoformat(at('09:00', due)).timestamp())}})


def subscription(key, hour, who, email, amount, kind, status, was=None):
    return {**stripe(key, hour, who, email, amount, kind='customer.subscription.' + kind, more={
        'status': status, 'items': {'data': [{'quantity': 1, 'price': {'unit_amount': amount * 100, 'currency': 'eur', 'recurring': {'interval': 'month'}}}]}}),
            'before': {'status': was} if was else {}}


def mail(key, hour, sender, to, subject, body, thread=None, day=DAY, account='work', **more):
    return {'key': key, 'account': account, 'kind': 'gmail.message', 'at': at(hour, day), 'from': sender, 'to': [to], 'subject': subject,
            'body': body, 'thread': thread or key, **more}


def item(key, signals, outcome, why, language='en', card=None, useful=None):
    return {'id': key, 'signals': signals, 'language': language, 'outcome': outcome, 'card': card, 'area': 'work', 'promise': None, 'why': why, 'useful': useful}


def machine(name, owner, prior, signals, items, todos=(), shared=False):
    return {'machine': name, 'now': at('17:00'), 'owner': owner, 'stripe_shared_by_teammate': shared,
            'accounts': [{'id': 'work', 'service': 'gmail', 'email': owner['email']}, {'id': 'home', 'service': 'gmail', 'email': owner['personal_email']},
                         {'id': 'billing', 'service': 'stripe'}],
            'prior': prior, 'todos': list(todos), 'signals': signals, 'items': items}


ines = {'name': 'Ines Carvalho', 'email': 'ines@lumenpress.example', 'personal_email': 'ines.carvalho@mail.example', 'language': 'en', 'company': 'Lumenpress',
        'role': 'Founder of Lumenpress, a one-person studio that sells a newsletter tool', 'teammates': []}
p1 = machine('p1', ines, [mail('P1', '10:00', 'Gwen Aldous <gwen@baystone.example>', ines['email'], 'Extra seats', 'Could we get two more seats next year?', day='2026-12-01'),
                          mail('P2', '11:00', 'Ines Carvalho <ines@lumenpress.example>', 'gwen@baystone.example', 'Re: Extra seats', 'Sure, I added them.', thread='P1', day='2026-12-01', from_me=True)], [
    stripe('S1', '08:10', 'Baystone', 'gwen@baystone.example', 240, attempt=4),
    stripe('S2', '08:40', 'Fennel Books', 'office@fennelbooks.example', 60, retry='2026-12-10'),
    dispute('S3', '09:20', 'Harrow Cycles', 'pay@harrowcycles.example', 180, 'product_not_received', '2026-12-17'),
    stripe('S4', '09:30', 'Tidewater Yoga', 'mara@tidewateryoga.example', 90, attempt=4),
    mail('S5', '12:15', 'Mara Quill <mara@tidewateryoga.example>', ines['email'], 'Payment sorted', 'Hi Ines, our card had expired. I put in the new one and the 90 euros went through just now, I have the receipt. Sorry for the hassle!'),
    mail('S6', '13:00', 'SaaS Weekly <news@saasweekly.example>', ines['email'], '7 ways to cut failed payments', 'This week: dunning emails that work, and a discount on our course.', list=True),
    mail('S7', '14:00', 'Pascal Imbert <pascal@orchardpr.example>', ines['email'], 'Pricing for 40 people', 'Hello, we are choosing a newsletter tool for 40 people this month. What would it cost, and can you do a demo on Thursday?'),
], [
    item('I1', ['S1'], 'todo', 'The last try failed: nothing happens unless she asks the customer for a new card.', useful='Ask Gwen at Baystone for a working card: 240 EUR failed for the 4th time and Stripe stopped trying.'),
    item('I2', ['S2'], 'none', 'Stripe tries again by itself in two days.'),
    item('I3', ['S3'], 'todo', 'A dispute needs evidence before December 17, and she works alone.', useful='Send proof of delivery for the 180 EUR Harrow Cycles dispute before December 17.'),
    item('I4', ['S4', 'S5'], 'none', 'The customer paid with a new card a few hours later.'),
    item('I5', ['S6'], 'none', 'Newsletter.'),
    item('I6', ['S7'], 'todo', 'A prospect asks for a price and a demo.', useful='Reply to Pascal with a price for 40 people and a time for a demo on Thursday.')])

bram = {'name': 'Bram Oosterling', 'email': 'bram@quaylight.example', 'personal_email': 'bram.oosterling@mail.example', 'language': 'en', 'company': 'Quaylight',
        'role': 'CEO of Quaylight, a scheduling tool with 14 people', 'teammates': [{'name': 'Joris Venn', 'email': 'joris@quaylight.example', 'role': 'Finance'}, {'name': 'Tess Albers', 'email': 'tess@quaylight.example', 'role': 'Support'}]}
small = [('Alder Studio', 'alder'), ('Birchline', 'birchline'), ('Copperfield Gym', 'copperfield'), ('Dunes Cafe', 'dunes'), ('Elm Dental', 'elmdental'), ('Foxglove Florist', 'foxglove'),
         ('Gable Homes', 'gable'), ('Hearth Bakery', 'hearth'), ('Ivory Keys', 'ivorykeys'), ('Juniper Vet', 'junipervet')]
p2 = machine('p2', bram, [mail('P1', '09:00', 'Joris Venn <joris@quaylight.example>', bram['email'], 'Numbers for November', 'Attached. All good this month.', day='2026-12-02')], [
    stripe('S1', '07:50', 'Kestrel Logistics', 'ap@kestrel.example', 480, attempt=4),
    mail('S2', '09:05', 'Joris Venn <joris@quaylight.example>', bram['email'], 'Kestrel payment', 'Saw that Kestrel\'s payment failed again. I called their accounts team, they send a new card tomorrow and I will follow it up. Nothing for you to do.'),
    dispute('S3', '10:10', 'Morrow Clinics', 'billing@morrowclinics.example', 320, 'subscription_canceled', '2026-12-15'),
    *[stripe(f'S{4 + n}', f'11:{10 + n}', name, f'hello@{host}.example', 9, attempt=4) for n, (name, host) in enumerate(small)],
    stripe('S14', '12:30', 'Larch Travel', 'finance@larchtravel.example', 150, retry='2026-12-11', attempt=2),
    subscription('S15', '13:10', 'Nettle & Co', 'ops@nettleco.example', 600, 'created', 'active'),
    mail('S16', '14:20', 'Zapline <alerts@zapline.example>', 'team@quaylight.example', 'A sync failed', 'The sync "New sign-ups to sheet" failed 1 time. It will run again in 15 minutes.'),
    mail('S17', '15:00', 'Ottilie Brandt <ottilie@seabright.example>', bram['email'], 'Renewal terms', 'Bram, we would like to renew for two years if you can keep this year\'s price. Can you confirm by Friday?'),
], [
    item('I1', ['S1', 'S2'], 'none', 'The finance teammate already called them and follows it up.'),
    item('I2', ['S3'], 'todo', 'A dispute nobody took on, evidence due December 15.', useful='Answer the 320 EUR Morrow Clinics dispute before December 15, or hand it to Joris.'),
    item('I3', [f'S{4 + n}' for n in range(10)], 'todo', 'Ten small payments that Stripe gave up on: one round of asking for new cards.', useful='Ask ten customers for a new card: 9 EUR each failed for good today, 90 EUR a month together.'),
    item('I4', ['S14'], 'none', 'Stripe tries again by itself in three days.'),
    item('I5', ['S15'], 'none', 'Good news, nothing to do.'),
    item('I6', ['S16'], 'none', 'An alert to the team that sorts itself out.'),
    item('I7', ['S17'], 'todo', 'A customer asks him to confirm renewal terms by Friday.', useful='Tell Ottilie at Seabright by Friday whether a two-year renewal at this year\'s price is OK.')])

noor = {'name': 'Noor Haddad', 'email': 'noor@pelmet.example', 'personal_email': 'noor.haddad@mail.example', 'language': 'en', 'company': 'Pelmet',
        'role': 'Account executive at Pelmet, a software company with 30 people; finance handles billing', 'teammates': [{'name': 'Sven Aker', 'email': 'sven@pelmet.example', 'role': 'Finance lead'}, {'name': 'Lea Fontaine', 'email': 'lea@pelmet.example', 'role': 'Head of sales'}]}
p3 = machine('p3', noor, [mail('P1', '09:00', 'Lea Fontaine <lea@pelmet.example>', noor['email'], 'Pipeline on Monday', 'Bring your top five deals.', day='2026-12-03')], [
    stripe('S1', '08:00', 'Rowan Interiors', 'accounts@rowan.example', 75, attempt=4),
    dispute('S2', '08:45', 'Saffron Tours', 'office@saffrontours.example', 210, 'fraudulent', '2026-12-16'),
    stripe('S3', '09:15', 'Marlow & Pine', 'ap@marlowpine.example', 900, attempt=4),
    mail('S4', '10:00', 'Lea Fontaine <lea@pelmet.example>', noor['email'], 'Marlow & Pine', 'Noor, Marlow & Pine\'s payment bounced for good. You know Dirk there best, can you call him today about a new card?'),
    stripe('S5', '10:30', 'Thornbury School', 'bursar@thornbury.example', 120, retry='2026-12-09'),
    mail('S6', '11:20', 'Dana Whitlock <dana@umberlabs.example>', noor['email'], 'Security questions', 'Before we sign, our IT needs answers to the three questions attached. Can you send them this week?'),
    mail('S7', '12:00', 'Pelmet Status <status@pelmet.example>', 'all@pelmet.example', 'Planned maintenance', 'Sunday 02:00 to 03:00. No action needed.'),
], [
    item('I1', ['S1'], 'none', 'A teammate\'s Stripe account: finance handles it.'),
    item('I2', ['S2'], 'none', 'A teammate\'s Stripe account: finance handles disputes.'),
    item('I3', ['S3', 'S4'], 'todo', 'Her manager asks her by name to call the customer today.', useful='Call Dirk at Marlow & Pine today about a new card for the 900 EUR payment.'),
    item('I4', ['S5'], 'none', 'A teammate\'s account, and Stripe tries again tomorrow.'),
    item('I5', ['S6'], 'todo', 'A buyer needs answers before signing.', useful='Send Dana at Umber Labs the answers to the three security questions this week.'),
    item('I6', ['S7'], 'none', 'No action needed.')], shared=True)

jutta = {'name': 'Jutta Reimann', 'email': 'jutta@feldgrau.example', 'personal_email': 'jutta.reimann@mail.example', 'language': 'de', 'company': 'Feldgrau',
         'role': 'Inhaberin von Feldgrau, einem Online-Kursanbieter mit drei Leuten; sie macht die Buchhaltung selbst', 'teammates': [{'name': 'Timo Lenk', 'email': 'timo@feldgrau.example', 'role': 'Kurse'}]}
p4 = machine('p4', jutta, [stripe('P1', '09:00', 'Weidenhof', 'buero@weidenhof.example', 310, retry='2026-12-08', attempt=3, day='2026-12-05')], [
    stripe('S1', '07:30', 'Weidenhof', 'buero@weidenhof.example', 310, attempt=4),
    stripe('S2', '08:20', 'Ahornweg Praxis', 'info@ahornweg.example', 85, attempt=4),
    subscription('S3', '08:21', 'Ahornweg Praxis', 'info@ahornweg.example', 85, 'updated', 'unpaid', 'past_due'),
    stripe('S4', '09:40', 'Birkenau Yoga', 'hallo@birkenyoga.example', 40, why='subscription_create'),
    stripe('S5', '10:00', 'Dorfladen Lüß', 'laden@dorfladen.example', 25, retry='2026-12-11'),
    stripe('S6', '10:05', 'Eichhorn Töpferei', 'post@eichhorn.example', 25, retry='2026-12-11'),
    stripe('S7', '10:12', 'Fuchsbau Kita', 'kita@fuchsbau.example', 45, retry='2026-12-12', attempt=2),
    mail('S8', '11:00', 'Stripe <notifications@stripe.example>', jutta['email'], 'Ihre Auszahlung ist unterwegs', 'Eine Auszahlung über 1.240,00 EUR ist am 10. Dezember auf Ihrem Konto.'),
    dispute('S9', '12:00', 'Ginster Reisen', 'konto@ginster.example', 140, 'credit_not_processed', '2026-12-18'),
    mail('S10', '13:30', 'Timo Lenk <timo@feldgrau.example>', jutta['email'], 'Ginster Reisen', 'Hallo Jutta, die Rückerstattung für Ginster habe ich vergessen, mein Fehler. Ich habe die Anfechtung gerade in Stripe akzeptiert, damit ist es erledigt.'),
], [
    item('I1', ['S1'], 'update', 'The open to-do on this payment: the last try failed too.', 'de', 'T1', 'Weidenhof jetzt nach einer neuen Karte fragen: 310 EUR sind endgültig fehlgeschlagen.'),
    item('I2', ['S2', 'S3'], 'todo', 'One matter: the last try failed and the subscription is unpaid.', 'de', useful='Ahornweg Praxis nach einer neuen Karte fragen: 85 EUR sind endgültig fehlgeschlagen, das Abo ist unbezahlt.'),
    item('I3', ['S4'], 'todo', 'A new customer\'s first payment failed and Stripe doesn\'t try again: a customer lost unless she writes.', 'de', useful='Birkenau Yoga schreiben: die erste Zahlung von 40 EUR ist fehlgeschlagen, ohne neuen Versuch.'),
    item('I4', ['S5', 'S6', 'S7'], 'none', 'Stripe tries all three again this week.', 'de'),
    item('I5', ['S8'], 'none', 'A payout on its way.', 'de'),
    item('I6', ['S9', 'S10'], 'none', 'A teammate already settled the dispute.', 'de')],
    [{'key': 'T1', 'title': 'Weidenhof: Zahlung über 310 EUR im Blick behalten', 'body': 'Die Zahlung ist dreimal fehlgeschlagen. Stripe versucht es am 8. Dezember noch einmal.', 'status': 'pending', 'evidence': ['P1'], 'area': 'work'}])

if __name__ == '__main__':
    lines = []
    for m in (p1, p2, p3, p4):
        used = [k for i in m['items'] for k in i['signals']]
        assert sorted(used) == sorted(s['key'] for s in m['signals']), m['machine']
        path = HERE / 'held-out' / (m['machine'] + '.json')
        path.write_text(json.dumps(m, ensure_ascii=False, indent=1) + '\n')
        lines.append(f'{hashlib.sha256(path.read_bytes()).hexdigest()}  held-out/{path.name}')
    (HERE / 'FROZEN').write_text('\n'.join(lines) + '\n')
    print(len([i for m in (p1, p2, p3, p4) for i in m['items']]), 'items')
