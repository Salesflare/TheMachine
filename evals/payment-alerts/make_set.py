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

# The second set (second/held-out), written after the first round's misses were read and frozen before the improved rule ran:
# other people and wordings, with more ordinary mail between the payments.
lars = {'name': 'Lars Nyholm', 'email': 'lars@birkform.example', 'personal_email': 'lars.nyholm@mail.example', 'language': 'en', 'company': 'Birkform',
        'role': 'Runs Birkform, a two-person shop for drawing templates sold by subscription', 'teammates': [{'name': 'Mina Falk', 'email': 'mina@birkform.example', 'role': 'Design'}]}
p5 = machine('p5', lars, [mail('P1', '09:00', 'Mina Falk <mina@birkform.example>', lars['email'], 'New templates', 'The spring set is in the shared folder.', day='2026-12-02')], [
    stripe('S1', '07:40', 'Vessel Architects', 'studio@vesselarch.example', 130, attempt=4),
    stripe('S2', '08:05', 'Copse & Field', 'hi@copsefield.example', 45, retry='2026-12-12', attempt=2),
    stripe('S3', '08:30', 'Oriel Interiors', 'accounts@oriel.example', 70, attempt=4),
    mail('S4', '09:10', 'Mina Falk <mina@birkform.example>', lars['email'], 'Oriel', 'Oriel wrote to me about the failed payment. I sent them a new payment link and will watch it.'),
    dispute('S5', '10:00', 'Tarn Outdoor', 'finance@tarnoutdoor.example', 95, 'duplicate', '2026-12-19'),
    mail('S6', '10:45', 'GitHub <noreply@github.example>', lars['email'], 'A workflow run failed', 'Build "nightly" failed on main. It runs again tonight.'),
    mail('S7', '11:30', 'Growth Loft <hello@growthloft.example>', lars['email'], 'Recover 30% more failed payments', 'We help shops like yours. Can I call you this week?'),
    mail('S8', '13:15', 'Rosalind Pike <rosalind@pikeandco.example>', lars['email'], 'Invoice copy', 'Hi Lars, could you send me the October invoice again? Our bookkeeper needs it before the 15th.'),
    mail('S9', '14:00', 'Postbox Cloud <billing@postboxcloud.example>', lars['email'], 'Your receipt', 'Thanks, we charged 12 EUR to your card ending 1881.'),
], [
    item('I1', ['S1'], 'todo', 'The last try failed and nobody wrote to them.', useful='Ask Vessel Architects for a new card: 130 EUR failed for good.'),
    item('I2', ['S2'], 'none', 'Stripe tries again on December 12.'),
    item('I3', ['S3', 'S4'], 'none', 'His colleague sent a new link and watches it.'),
    item('I4', ['S5'], 'todo', 'A dispute with a deadline, nobody on it.', useful='Answer the 95 EUR Tarn Outdoor dispute (charged twice?) before December 19.'),
    item('I5', ['S6'], 'none', 'Runs again by itself.'), item('I6', ['S7'], 'none', 'A sales mail from a stranger.'),
    item('I7', ['S8'], 'todo', 'A customer asks him for an invoice.', useful='Send Rosalind the October invoice before December 15.'),
    item('I8', ['S9'], 'none', 'A receipt.')])

abi = {'name': 'Abigail Stone', 'email': 'abigail@tessel.example', 'personal_email': 'abigail.stone@mail.example', 'language': 'en', 'company': 'Tessel',
       'role': 'Co-founder of Tessel, a booking app with 9 people; she looks after money and customers', 'teammates': [{'name': 'Ravi Menon', 'email': 'ravi@tessel.example', 'role': 'Co-founder, product'}]}
few = [('Moss Pottery', 'mosspottery'), ('Nimbus Dance', 'nimbusdance'), ('Oak Barber', 'oakbarber'), ('Pebble Nails', 'pebblenails'), ('Quill Tutors', 'quilltutors'), ('Reed Pilates', 'reedpilates')]
p6 = machine('p6', abi, [mail('P1', '09:00', 'Ravi Menon <ravi@tessel.example>', abi['email'], 'Release', 'The new calendar goes out on Thursday.', day='2026-12-02')], [
    *[stripe(f'S{n + 1}', f'08:{10 + n}', name, f'info@{host}.example', 19, attempt=4) for n, (name, host) in enumerate(few)],
    stripe('S7', '09:00', 'Sorrel Clinics', 'ap@sorrelclinics.example', 640, retry='2026-12-09', attempt=3),
    stripe('S8', '09:30', 'Umbra Studios', 'pay@umbrastudios.example', 210, why='subscription_create'),
    subscription('S9', '09:50', 'Wren Hotels', 'ops@wrenhotels.example', 700, 'created', 'active'),
    mail('S10', '10:20', 'Tessel Forms <forms@tessel.example>', 'team@tessel.example', '3 new sign-ups today', 'Three people started a trial today.'),
    mail('S11', '11:00', 'Ravi Menon <ravi@tessel.example>', abi['email'], 'Thursday', 'Can you check the release note text before Thursday noon? It is in the doc.'),
    mail('S12', '12:10', 'Bookkeeping Weekly <news@bookweekly.example>', abi['email'], 'What to do about chargebacks', 'Our guide for small companies.', list=True),
    mail('S13', '15:00', 'Heidi Lang <heidi@wrenhotels.example>', abi['email'], 'Thanks', 'We are up and running. Thank you for the quick start!'),
], [
    item('I1', ['S7'], 'none', 'Stripe tries again tomorrow.'),
    item('I2', ['S8'], 'todo', 'A new customer\'s first payment failed and no try follows.', useful='Write to Umbra Studios: their first 210 EUR payment failed and won\'t be tried again.'),
    item('I3', [f'S{n + 1}' for n in range(6)], 'todo', 'Six small payments that failed for good: one round of mails.', useful='Ask six customers for a new card: 19 EUR each failed for good, 114 EUR a month.'),
    item('I4', ['S9', 'S13'], 'none', 'Good news and a thank you.'), item('I5', ['S10'], 'none', 'A count for the team.'),
    item('I6', ['S11'], 'todo', 'Her co-founder asks her to check a text by Thursday noon.', useful='Check the release note text for Ravi before Thursday noon.'),
    item('I7', ['S12'], 'none', 'Newsletter.')])

teo = {'name': 'Teo Marchetti', 'email': 'teo@corvane.example', 'personal_email': 'teo.marchetti@mail.example', 'language': 'en', 'company': 'Corvane',
       'role': 'Customer success at Corvane, 40 people', 'teammates': [{'name': 'Ulla Berg', 'email': 'ulla@corvane.example', 'role': 'Billing'}]}
p7 = machine('p7', teo, [mail('P1', '09:00', 'Ulla Berg <ulla@corvane.example>', teo['email'], 'Stripe', 'I shared our Stripe with you so you can see what customers pay.', day='2026-12-01')], [
    stripe('S1', '08:00', 'Yarrow Foods', 'ap@yarrowfoods.example', 260, attempt=4),
    dispute('S2', '08:20', 'Zephyr Rentals', 'pay@zephyrrentals.example', 340, 'fraudulent', '2026-12-14'),
    stripe('S3', '09:00', 'Aster Legal', 'office@asterlegal.example', 510, attempt=4),
    mail('S4', '09:40', 'Ulla Berg <ulla@corvane.example>', teo['email'], 'Aster Legal', 'Teo, could you ask Bea at Aster for a new card when you speak to her tomorrow? Their payment failed for good.'),
    subscription('S5', '10:00', 'Bramble Kids', 'hello@bramblekids.example', 90, 'deleted', 'canceled'),
    mail('S6', '11:10', 'Femke Roos <femke@dovetail.example>', teo['email'], 'Import stuck', 'Teo, our import has been stuck since this morning. Can you look at it today?'),
    mail('S7', '12:30', 'Corvane HR <hr@corvane.example>', 'all@corvane.example', 'Office closed December 24', 'The office is closed from noon.'),
], [
    item('I1', ['S1'], 'none', 'Billing\'s account and work.'), item('I2', ['S2'], 'none', 'Billing answers disputes.'),
    item('I3', ['S3', 'S4'], 'todo', 'His colleague asks him by name.', useful='Ask Bea at Aster Legal for a new card tomorrow: 510 EUR failed for good.'),
    item('I4', ['S5'], 'none', 'A cancellation in a teammate\'s account, nothing asked.'),
    item('I5', ['S6'], 'todo', 'A customer asks him to look at a stuck import today.', useful='Look at Femke\'s stuck import at Dovetail today.'),
    item('I6', ['S7'], 'none', 'For everyone, nothing to do.')], shared=True)

# The third set (third/held-out), frozen before its first run: news on open to-dos. Bad news brings the to-do back (update),
# good news makes it handled; and single payments that failed for good next to another customer's that a colleague follows up.
def todo(key, title, body, evidence, **more):
    return {'key': key, 'title': title, 'body': body, 'status': 'pending', 'evidence': [evidence], 'area': 'work', **more}


mave = {'name': 'Mave Corrigan', 'email': 'mave@inkwellcafe.example', 'personal_email': 'mave.corrigan@mail.example', 'language': 'en', 'company': 'Inkwell',
        'role': 'Owner of Inkwell, a subscription for coffee and books, with one colleague', 'teammates': [{'name': 'Jonah Pell', 'email': 'jonah@inkwellcafe.example', 'role': 'Orders'}]}
r1 = machine('r1', mave, [
    stripe('P1', '09:00', 'Harbor Reading Club', 'club@harborreading.example', 180, retry='2026-12-08', attempt=3, day='2026-12-05'),
    mail('P2', '10:00', 'Parcelway <track@parcelway.example>', mave['email'], 'Your parcel is on its way', 'The espresso machine arrives on December 8. We need someone to sign for it.', day='2026-12-04'),
    mail('P3', '11:00', 'Mave Corrigan <mave@inkwellcafe.example>', 'dora@roastline.example', 'Contract for 2027', 'Hi Dora, here is the contract to sign.', day='2026-12-03', from_me=True),
    stripe('P4', '12:00', 'Lantern School', 'office@lanternschool.example', 95, retry='2026-12-08', attempt=2, day='2026-12-05')], [
    stripe('S1', '07:30', 'Harbor Reading Club', 'club@harborreading.example', 180, attempt=4),
    mail('S2', '09:10', 'Parcelway <track@parcelway.example>', mave['email'], 'We could not deliver your parcel', 'Nobody was there to sign. The espresso machine is at our depot. Pick a new day before December 12 or it goes back to the sender.', thread='P2'),
    mail('S3', '10:00', 'Dora Finch <dora@roastline.example>', mave['email'], 'Re: Contract for 2027', 'Signed and attached. Looking forward to the new year!', thread='P3'),
    mail('S4', '10:30', 'Lantern School <office@lanternschool.example>', mave['email'], 'Paid', 'Good morning, our payment of 95 euros went through today. Sorry it took a while.'),
    stripe('S5', '11:00', 'Quarry Books', 'till@quarrybooks.example', 65, attempt=4),
    stripe('S6', '11:05', 'Meadow Hostel', 'desk@meadowhostel.example', 80, attempt=4),
    mail('S7', '11:40', 'Jonah Pell <jonah@inkwellcafe.example>', mave['email'], 'Meadow Hostel', 'I spoke to Meadow Hostel about the failed payment. They pay by bank transfer this week, I check it on Friday.'),
], [
    item('I1', ['S1'], 'update', 'The retry it watched for failed for good: now she has to ask for a new card.', card='T1', useful='Ask Harbor Reading Club for a new card: 180 EUR failed for good.'),
    item('I2', ['S2'], 'update', 'The delivery failed: a new day has to be picked before December 12.', card='T2', useful='Pick a new delivery day for the espresso machine before December 12.'),
    item('I3', ['S3'], 'handled', 'Signed, nothing left.', card='T3'),
    item('I4', ['S4'], 'handled', 'Paid, nothing left.', card='T4'),
    item('I5', ['S5'], 'todo', 'Failed for good, nobody on it.', useful='Ask Quarry Books for a new card: 65 EUR failed for good.'),
    item('I6', ['S6', 'S7'], 'none', 'Her colleague has it in hand.')], [
    todo('T1', 'Watch the 180 EUR payment of Harbor Reading Club', 'It failed three times. Stripe tries once more on December 8.', 'P1'),
    todo('T2', 'Be there to sign for the espresso machine on December 8', 'Parcelway needs a signature.', 'P2'),
    todo('T3', 'Get the 2027 contract signed by Dora', 'The contract went to Dora on December 3.', 'P3'),
    todo('T4', 'Watch the 95 EUR payment of Lantern School', 'It failed twice. Stripe tries again on December 8.', 'P4')])

sander = {'name': 'Sander Holt', 'email': 'sander@vlierhof.example', 'personal_email': 'sander.holt@mail.example', 'language': 'nl', 'company': 'Vlierhof',
          'role': 'Zaakvoerder van Vlierhof, een klein bureau voor tuinontwerp', 'teammates': [{'name': 'Fien Maes', 'email': 'fien@vlierhof.example', 'role': 'Ontwerp'}]}
r2 = machine('r2', sander, [
    mail('P1', '09:00', 'Gemeente Oudveld <vergunning@oudveld.example>', sander['email'], 'Uw aanvraag', 'We beslissen op 8 december over uw vergunning voor de Kerkstraat.', day='2026-12-01'),
    mail('P2', '10:00', 'Sander Holt <sander@vlierhof.example>', 'lotte@deberk.example', 'Offerte terras', 'Dag Lotte, hierbij de offerte voor het terras.', day='2026-12-02', from_me=True),
    stripe('P3', '09:00', 'Brouwerij Linde', 'boek@linde.example', 220, retry='2026-12-08', attempt=3, day='2026-12-05'),
    mail('P4', '14:00', 'Kwekerij Wolters <info@wolters.example>', sander['email'], 'Levering hagen', 'We laten u op 8 december weten of de haagbeuken er zijn.', day='2026-12-03')], [
    mail('S1', '09:00', 'Gemeente Oudveld <vergunning@oudveld.example>', sander['email'], 'Beslissing over uw aanvraag', 'Uw vergunning voor de Kerkstraat is geweigerd: het plan van de afwatering ontbreekt. U kunt het tot 22 december aanvullen.', thread='P1'),
    mail('S2', '10:00', 'Lotte Baert <lotte@deberk.example>', sander['email'], 'Re: Offerte terras', 'Dag Sander, akkoord met de offerte, ze zit getekend in bijlage. Fien heeft de startdatum al met ons afgesproken.', thread='P2'),
    stripe('S3', '08:00', 'Brouwerij Linde', 'boek@linde.example', 220, attempt=4),
    mail('S4', '11:30', 'Kwekerij Wolters <info@wolters.example>', sander['email'], 'Re: Levering hagen', 'Helaas, de haagbeuken zijn dit seizoen op. We hebben wel gewone beuk. Laat u weten of dat ook goed is?', thread='P4'),
    stripe('S5', '12:00', 'Atelier Zilt', 'hallo@atelierzilt.example', 55, retry='2026-12-11'),
    mail('S6', '13:00', 'Tuinvakblad <nieuws@tuinvakblad.example>', sander['email'], 'Tien trends voor 2027', 'Lees ons nieuwe nummer.', list=True),
], [
    item('I1', ['S1'], 'update', 'Refused, but he can complete it until December 22.', 'nl', 'T1', 'Plan van de afwatering voor de Kerkstraat indienen voor 22 december.'),
    item('I2', ['S2'], 'handled', 'Signed, and the start date is agreed.', 'nl', 'T2'),
    item('I3', ['S3'], 'update', 'The retry it watched for failed for good.', 'nl', 'T3', 'Brouwerij Linde om een nieuwe kaart vragen: 220 EUR is definitief mislukt.'),
    item('I4', ['S4'], 'update', 'Not what he ordered: he has to choose.', 'nl', 'T4', 'Wolters laten weten of gewone beuk ook goed is.'),
    item('I5', ['S5'], 'none', 'Stripe tries again.', 'nl'), item('I6', ['S6'], 'none', 'Newsletter.', 'nl')], [
    todo('T1', 'Beslissing over de vergunning Kerkstraat opvolgen', 'De gemeente beslist op 8 december.', 'P1'),
    todo('T2', 'Akkoord van Lotte op de offerte voor het terras krijgen', 'De offerte vertrok op 2 december.', 'P2'),
    todo('T3', 'Betaling van 220 EUR van Brouwerij Linde in het oog houden', 'Drie keer mislukt. Stripe probeert het op 8 december nog eens.', 'P3'),
    todo('T4', 'Nagaan of Wolters de haagbeuken heeft', 'Ze laten het op 8 december weten.', 'P4')])

priya = {'name': 'Priya Sandhu', 'email': 'priya@northquill.example', 'personal_email': 'priya.sandhu@mail.example', 'language': 'en', 'company': 'Northquill',
         'role': 'Runs Northquill, a research agency of six people', 'teammates': [{'name': 'Owen Tate', 'email': 'owen@northquill.example', 'role': 'Operations'}]}
r3 = machine('r3', priya, [
    mail('P1', '09:00', 'Priya Sandhu <priya@northquill.example>', 'kim@haldane.example', 'Invoice 118', 'Hi Kim, a reminder that invoice 118 is open.', day='2026-12-01', from_me=True),
    mail('P2', '10:00', 'Elio Brandt <elio@candidate.example>', priya['email'], 'Your offer', 'Thank you! I will let you know by December 8.', day='2026-12-03'),
    mail('P3', '11:00', 'Owen Tate <owen@northquill.example>', priya['email'], 'Server move', 'The move runs tonight, I will tell you tomorrow how it went.', day='2026-12-07'),
    mail('P4', '12:00', 'Venue Desk <events@oldmill.example>', priya['email'], 'Option on the hall', 'We hold March 12 for you until December 20. Please confirm.', day='2026-12-02')], [
    mail('S1', '09:00', 'Kim Osei <kim@haldane.example>', priya['email'], 'Re: Invoice 118', 'Hi Priya, we can\'t pay it like this: the purchase order number is missing. Can you send a corrected one?', thread='P1'),
    mail('S2', '09:30', 'Elio Brandt <elio@candidate.example>', priya['email'], 'Re: Your offer', 'I would love to join, but not at this salary. Could you go to 58,000? I need to know by Friday.', thread='P2'),
    mail('S3', '10:00', 'Owen Tate <owen@northquill.example>', priya['email'], 'Re: Server move', 'All done and checked, everything runs. Nothing needed from you.', thread='P3'),
    mail('S4', '11:00', 'Venue Desk <events@oldmill.example>', priya['email'], 'Re: Option on the hall', 'We are sorry: the hall is closed for repairs in March, so your option on the 12th lapses. We could offer April 9.', thread='P4'),
    stripe('S5', '12:00', 'Gorse Analytics', 'ap@gorse.example', 140, attempt=4),
    mail('S6', '13:00', 'Team Calendar <calendar@teamcal.example>', priya['email'], 'Weekly summary', 'You had 11 meetings last week.'),
], [
    item('I1', ['S1'], 'update', 'They refuse to pay until she sends a corrected invoice.', card='T1', useful='Send Kim invoice 118 again with the purchase order number.'),
    item('I2', ['S2'], 'update', 'A counter-offer to answer by Friday.', card='T2', useful='Tell Elio by Friday whether 58,000 works.'),
    item('I3', ['S3'], 'handled', 'Done and checked.', card='T3'),
    item('I4', ['S4'], 'update', 'The hall fell through and another date is offered.', card='T4', useful='Take April 9 at the Old Mill or look for another hall for March 12.'),
    item('I5', ['S5'], 'todo', 'Failed for good, nobody on it.', useful='Ask Gorse Analytics for a new card: 140 EUR failed for good.'),
    item('I6', ['S6'], 'none', 'A summary.')], [
    todo('T1', 'Get invoice 118 paid by Haldane', 'Kim got a reminder on December 1.', 'P1'),
    todo('T2', 'Wait for Elio\'s answer on the offer', 'Elio decides by December 8.', 'P2'),
    todo('T3', 'Hear from Owen how the server move went', 'The move ran on December 7.', 'P3'),
    todo('T4', 'Confirm the Old Mill hall for March 12', 'The option runs until December 20.', 'P4')])

# The fourth set (fourth/held-out), frozen before the closing check ran: news again, now also plans that really were dropped
# and a bill that was paid, which must still close.
cleo = {'name': 'Cleo Hartnell', 'email': 'cleo@fernway.example', 'personal_email': 'cleo.hartnell@mail.example', 'language': 'en', 'company': 'Fernway',
        'role': 'Runs Fernway, a small agency for school trips', 'teammates': [{'name': 'Abel Croft', 'email': 'abel@fernway.example', 'role': 'Bookings'}]}
t1 = machine('t1', cleo, [
    mail('P1', '09:00', 'Seacliff Hostel <stay@seacliff.example>', cleo['email'], 'Your group request', 'We tell you by December 8 whether 34 beds are free on May 4.', day='2026-12-01'),
    mail('P2', '10:00', 'Birchwood School <trips@birchwood.example>', cleo['email'], 'Museum day', 'Could you book the museum for June 2? 28 pupils.', day='2026-12-02'),
    stripe('P3', '09:00', 'Alderney Primary', 'office@alderney.example', 410, retry='2026-12-08', attempt=3, day='2026-12-05'),
    mail('P4', '11:00', 'Coachline <billing@coachline.example>', cleo['email'], 'Invoice 2204', 'Please pay 620 GBP by December 15.', day='2026-12-03'),
    mail('P5', '12:00', 'Cleo Hartnell <cleo@fernway.example>', 'nia@quayside.example', 'Insurance form', 'Hi Nia, can you send me the filled in form?', day='2026-12-03', from_me=True)], [
    mail('S1', '08:30', 'Seacliff Hostel <stay@seacliff.example>', cleo['email'], 'Re: Your group request', 'On May 4 we only have 20 beds. All 34 would fit on May 11. Which do you prefer?', thread='P1'),
    mail('S2', '09:30', 'Birchwood School <trips@birchwood.example>', cleo['email'], 'Re: Museum day', 'The museum day is off: the class goes on a farm visit that another parent arranged. No need to book anything, thanks!', thread='P2'),
    stripe('S3', '10:00', 'Alderney Primary', 'office@alderney.example', 410, attempt=4),
    mail('S4', '11:00', 'Coachline <billing@coachline.example>', cleo['email'], 'Payment received', 'Thank you, we received 620 GBP for invoice 2204 today.', thread='P4'),
    mail('S5', '12:00', 'Nia Bevan <nia@quayside.example>', cleo['email'], 'Re: Insurance form', 'Here it is, but the insurer won\'t take it without your signature on page 2.', thread='P5'),
], [
    item('I1', ['S1'], 'update', 'Not what she asked: she has to choose.', card='T1', useful='Choose for Seacliff: 20 beds on May 4 or 34 on May 11.'),
    item('I2', ['S2'], 'handled', 'The plan was dropped, nothing to book.', card='T2'),
    item('I3', ['S3'], 'update', 'The retry it watched for failed for good.', card='T3', useful='Ask Alderney Primary for a new card: 410 EUR failed for good.'),
    item('I4', ['S4'], 'handled', 'Paid.', card='T4'),
    item('I5', ['S5'], 'update', 'The form came, but needs her signature.', card='T5', useful='Sign page 2 of the insurance form and send it back to Nia.')], [
    todo('T1', 'Hear whether Seacliff has 34 beds on May 4', 'They answer by December 8.', 'P1'),
    todo('T2', 'Book the museum for Birchwood on June 2', '28 pupils.', 'P2'),
    todo('T3', 'Watch the 410 EUR payment of Alderney Primary', 'It failed three times. Stripe tries once more on December 8.', 'P3'),
    todo('T4', 'Pay Coachline invoice 2204', '620 GBP by December 15.', 'P4'),
    todo('T5', 'Get the insurance form from Nia', 'Asked on December 3.', 'P5')])

remi = {'name': 'Remi Aubert', 'email': 'remi@clairval.example', 'personal_email': 'remi.aubert@mail.example', 'language': 'fr', 'company': 'Clairval',
        'role': 'Dirige Clairval, un atelier de meubles de quatre personnes', 'teammates': [{'name': 'Lou Garnier', 'email': 'lou@clairval.example', 'role': 'Atelier'}]}
t2 = machine('t2', remi, [
    mail('P1', '09:00', 'Transports Mercier <suivi@mercier.example>', remi['email'], 'Enlèvement', 'Nous passons prendre la table le 8 décembre.', day='2026-12-03'),
    mail('P2', '10:00', 'Agathe Morel <agathe@lesvignes.example>', remi['email'], 'Chaises', 'Pouvez-vous nous faire un devis pour douze chaises ?', day='2026-12-02'),
    stripe('P3', '09:00', 'Café Lumen', 'contact@cafelumen.example', 150, retry='2026-12-08', attempt=2, day='2026-12-05'),
    mail('P4', '11:00', 'Banque du Port <dossiers@banqueduport.example>', remi['email'], 'Votre demande de prêt', 'Vous aurez notre réponse le 8 décembre.', day='2026-12-01')], [
    mail('S1', '09:00', 'Transports Mercier <suivi@mercier.example>', remi['email'], 'Enlèvement impossible', 'Notre chauffeur est venu mais la table n\'était pas emballée. Emballez-la et choisissez une nouvelle date.', thread='P1'),
    mail('S2', '10:00', 'Agathe Morel <agathe@lesvignes.example>', remi['email'], 'Re: Chaises', 'Nous avons finalement gardé nos anciennes chaises, le devis n\'est plus nécessaire. Merci quand même.', thread='P2'),
    mail('S3', '10:30', 'Café Lumen <contact@cafelumen.example>', remi['email'], 'Paiement', 'Bonjour, les 150 euros sont passés ce matin avec la nouvelle carte.'),
    mail('S4', '11:30', 'Banque du Port <dossiers@banqueduport.example>', remi['email'], 'Votre demande de prêt', 'Nous ne pouvons pas décider sans le bilan 2025. Envoyez-le avant le 18 décembre, sinon la demande est classée.', thread='P4'),
], [
    item('I1', ['S1'], 'update', 'The pickup failed: pack it and pick a new date.', 'fr', 'T1', 'Emballer la table et choisir une nouvelle date avec Mercier.'),
    item('I2', ['S2'], 'handled', 'They no longer need it.', 'fr', 'T2'),
    item('I3', ['S3'], 'handled', 'Paid.', 'fr', 'T3'),
    item('I4', ['S4'], 'update', 'The bank needs a document by December 18.', 'fr', 'T4', 'Envoyer le bilan 2025 à la Banque du Port avant le 18 décembre.')], [
    todo('T1', 'Enlèvement de la table par Mercier le 8 décembre', 'Le transporteur passe la prendre.', 'P1'),
    todo('T2', 'Faire le devis de douze chaises pour Agathe', 'Demandé le 2 décembre.', 'P2'),
    todo('T3', 'Suivre le paiement de 150 EUR de Café Lumen', 'Échoué deux fois. Stripe réessaie le 8 décembre.', 'P3'),
    todo('T4', 'Attendre la réponse de la banque sur le prêt', 'Réponse prévue le 8 décembre.', 'P4')])

# The fifth set (fifth/held-out), frozen before the check on whose matter it is was written: news about another customer,
# often one with a similar name, that must leave this customer's to-do alone; and real closes that reach it another way (a
# colleague, a second address of the same organization, a bank, a signing service, a courier).
nora = {'name': 'Nora Lindqvist', 'email': 'nora@brightloom.example', 'personal_email': 'nora.lindqvist@mail.example', 'language': 'en', 'company': 'Brightloom',
        'role': 'Runs Brightloom, booking software for studios and gyms, with two colleagues',
        'teammates': [{'name': 'Timo Raske', 'email': 'timo@brightloom.example', 'role': 'Support'}, {'name': 'Elsa Bruhn', 'email': 'elsa@brightloom.example', 'role': 'Finance'}]}
v1 = machine('v1', nora, [
    dispute('P1', '09:00', 'Pinewood Dental', 'desk@pinewooddental.example', 240, 'product_not_received', '2026-12-14', day='2026-12-04'),
    stripe('P2', '09:00', 'Oakridge Climbing', 'crew@oakridgeclimbing.example', 75, attempt=4, day='2026-12-05'),
    mail('P3', '10:00', 'Nora Lindqvist <nora@brightloom.example>', 'iris@marlowtheater.example', 'Order for 2027', 'Hi Iris, the order for 2027 is on its way to you to sign.', day='2026-12-03', from_me=True),
    mail('P4', '11:00', 'Quillstone <billing@quillstone.example>', nora['email'], 'Invoice QS-4471', 'Please pay 318.40 EUR by December 15, reference QS-4471.', day='2026-12-02'),
    mail('P5', '12:00', 'Lena Frisk <lena@saltboxgym.example>', nora['email'], 'Yearly plan?', 'We are thinking about the yearly plan. I will tell you next week.', day='2026-12-02')], [
    dispute('S1', '08:20', 'Ashgrove Dental', 'office@ashgrovedental.example', 240, 'duplicate', '2026-12-16'),
    mail('S2', '10:10', 'Timo Raske <timo@brightloom.example>', nora['email'], 'Dispute', 'I accepted the dispute of Ashgrove, we really had charged them twice. Nothing left to do there.'),
    mail('S3', '10:40', 'Elsa Bruhn <elsa@brightloom.example>', nora['email'], 'Oakridge', 'I had Oakridge on the phone. They put in a new card and the 75 euros came in.'),
    mail('S4', '11:15', 'SignHere <noreply@signhere.example>', nora['email'], 'Completed: Order 2027 Marlow Theater', 'All parties have signed. The signed copy is attached.'),
    mail('S5', '12:00', 'Kanalbank <notice@kanalbank.example>', nora['email'], 'Payment made', 'We paid 318.40 EUR from your account today. Reference: QS-4471.'),
    mail('S6', '13:30', 'Saltbox Gym <accounts@saltboxgym.example>', nora['email'], 'We took the yearly plan', 'Good afternoon, we chose the yearly plan and paid for it on your site this morning. Nothing else needed from you.'),
], [
    item('I1', ['S1', 'S2'], 'none', 'Another customer\'s dispute, and a colleague settled it. The Pinewood one still needs an answer.'),
    item('I2', ['S3'], 'handled', 'A colleague settled it.', card='T2'),
    item('I3', ['S4'], 'handled', 'Signed, says the signing service.', card='T3'),
    item('I4', ['S5'], 'handled', 'Paid, says the bank, which names only the reference and the amount.', card='T4'),
    item('I5', ['S6'], 'handled', 'Another address of the same customer answers.', card='T5')], [
    todo('T1', 'Send evidence for the 240 EUR dispute of Pinewood Dental', 'Stripe needs it before December 14.', 'P1'),
    todo('T2', 'Ask Oakridge Climbing for a new card', '75 EUR failed for good.', 'P2'),
    todo('T3', 'Get the 2027 order signed by Iris', 'It went to her on December 3.', 'P3'),
    todo('T4', 'Pay Quillstone invoice QS-4471', '318.40 EUR by December 15.', 'P4'),
    todo('T5', 'Hear whether Lena wants the yearly plan', 'She would tell this week.', 'P5')])

wout = {'name': 'Wout Daelman', 'email': 'wout@steenkring.example', 'personal_email': 'wout.daelman@mail.example', 'language': 'nl', 'company': 'Steenkring',
        'role': 'Zaakvoerder van Steenkring, installateur van verwarming en sanitair', 'teammates': [{'name': 'Nele Cools', 'email': 'nele@steenkring.example', 'role': 'Planning'}]}
v2 = machine('v2', wout, [
    mail('P1', '09:00', 'An Verlinden <an.verlinden@post.example>', wout['email'], 'Lek in de kelder', 'Er is een lek bij de boiler. Kunt u mij terugbellen?', day='2026-12-07'),
    mail('P2', '10:00', 'Wout Daelman <wout@steenkring.example>', 'jef@tegelhuismaas.example', 'Offerte tegels', 'Dag Jef, kan je een offerte maken voor de badkamer?', day='2026-12-03', from_me=True),
    mail('P3', '11:00', 'Katrien Somers <katrien@bakkerijsomers.example>', wout['email'], 'Onderhoud', 'Wanneer kunnen jullie langskomen voor het onderhoud van de ketel?', day='2026-12-04'),
    mail('P4', '12:00', 'Warmtegroep <orders@warmtegroep.example>', wout['email'], 'Bestelling 88213', 'Uw ketel wordt deze week geleverd.', day='2026-12-04')], [
    mail('S1', '09:10', 'Nele Cools <nele@steenkring.example>', wout['email'], 'Lek', 'De familie Verhulst is teruggebeld en het lek is gedicht. Dat is klaar.'),
    mail('S2', '10:00', 'Koerier Vlug <track@koeriervlug.example>', wout['email'], 'Afgeleverd', 'Zending 88213 is vandaag om 9.40 uur afgeleverd en getekend.'),
    mail('S3', '11:00', 'Nele Cools <nele@steenkring.example>', wout['email'], 'Tegels', 'De offerte van Tegelhuis Maas is binnen. Ik heb ze nagekeken en goedgekeurd, je hoeft niets meer te doen.'),
    mail('S4', '12:00', 'Bakkerij Somers <winkel@bakkerijsomers.example>', wout['email'], 'Dinsdag', 'Dag, het onderhoud staat vast voor dinsdag om 14 uur, zo afgesproken met Nele. Tot dan!'),
    mail('S5', '13:00', 'Bakkerij Smets <info@bakkerijsmets.example>', wout['email'], 'Onderhoud', 'Het onderhoud van gisteren is goed verlopen, alles werkt. Bedankt!'),
], [
    item('I1', ['S1'], 'none', 'Another family. An Verlinden still waits for a call.', 'nl'),
    item('I2', ['S2'], 'handled', 'Delivered, says the courier, which names only the number.', 'nl', 'T4'),
    item('I3', ['S3'], 'handled', 'A colleague settled it.', 'nl', 'T2'),
    item('I4', ['S4'], 'handled', 'Another address of the same customer confirms the day.', 'nl', 'T3'),
    item('I5', ['S5'], 'none', 'Another bakery, nothing to do.', 'nl')], [
    todo('T1', 'An Verlinden terugbellen over het lek', 'Er is een lek bij de boiler.', 'P1'),
    todo('T2', 'Offerte voor de tegels krijgen van Jef', 'Gevraagd op 3 december.', 'P2'),
    todo('T3', 'Dag afspreken met Katrien voor het onderhoud', 'Ze vraagt wanneer jullie kunnen komen.', 'P3'),
    todo('T4', 'Levering van de ketel opvolgen', 'Bestelling 88213, deze week.', 'P4')])

hugh = {'name': 'Hugh Penrose', 'email': 'hugh@lanternrow.example', 'personal_email': 'hugh.penrose@mail.example', 'language': 'en', 'company': 'Lantern Row',
        'role': 'Runs Lantern Row, a small events agency', 'teammates': [{'name': 'Cora Lyle', 'email': 'cora@lanternrow.example', 'role': 'Production'}]}
v3 = machine('v3', hugh, [
    mail('P1', '09:00', 'Tom Ashby <tom@wexcombearts.example>', hugh['email'], 'Invoice', 'The VAT number on our invoice is wrong. Could you send a corrected one?', day='2026-12-07'),
    mail('P2', '10:00', 'Hugh Penrose <hugh@lanternrow.example>', 'fiona@draytonhall.example', 'Deposit', 'Hi Fiona, a reminder of the deposit of 1,250 GBP.', day='2026-12-03', from_me=True),
    mail('P3', '11:00', 'Cora Lyle <cora@lanternrow.example>', hugh['email'], 'Van for the 19th', 'I am asking around for a van and let you know.', day='2026-12-07'),
    stripe('P4', '09:00', 'Bellbrook Dairy', 'office@bellbrookdairy.example', 60, attempt=4, day='2026-12-05')], [
    mail('S1', '08:50', 'Cora Lyle <cora@lanternrow.example>', hugh['email'], 'Corrected invoice', 'The invoice for Wexford Festival is corrected and sent, they confirmed it is fine now.'),
    mail('S2', '09:30', 'Harbour Bank <alerts@harbourbank.example>', hugh['email'], 'Money in', 'You received 1,250.00 GBP today. Reference: deposit December 19.'),
    mail('S3', '10:20', 'Cora Lyle <cora@lanternrow.example>', hugh['email'], 'All set for the 19th', 'The van is booked and paid, the keys are in the office.'),
    mail('S4', '11:00', 'Bellweather Farm <hello@bellweatherfarm.example>', hugh['email'], 'New card', 'Hi, we put in a new card and the 60 pounds went through. Sorry about that!'),
    mail('S5', '12:10', 'Mabel Crane <mabel.crane@post.example>', hugh['email'], 'Card for Bellbrook', 'Hello, I do the books for Bellbrook. The new card is in and the payment went through, I have the receipt.'),
    mail('S6', '14:00', 'Rowan Teale <rowan@silverbirch.example>', hugh['email'], 'Summer party', 'Could you send us a quote for a summer party for 80 people by Friday?'),
], [
    item('I1', ['S1'], 'none', 'Another customer\'s invoice. Wexcombe Arts still waits.'),
    item('I2', ['S2'], 'handled', 'The deposit came in, says the bank, which names only the amount.', card='T2'),
    item('I3', ['S3'], 'handled', 'His colleague did it.', card='T3'),
    item('I4', ['S4'], 'none', 'Another customer paid. Bellbrook\'s payment is a separate one.'),
    item('I5', ['S5'], 'handled', 'Paid, says their bookkeeper from a private address.', card='T4'),
    item('I6', ['S6'], 'todo', 'A prospect asks for a quote by Friday.', useful='Send Rowan a quote for a summer party for 80 people by Friday.')], [
    todo('T1', 'Send Wexcombe Arts a corrected invoice', 'The VAT number is wrong.', 'P1'),
    todo('T2', 'Get the 1,250 GBP deposit from Fiona', 'She got a reminder on December 3.', 'P2'),
    todo('T3', 'Hear from Cora whether there is a van for the 19th', 'She is asking around.', 'P3'),
    todo('T4', 'Ask Bellbrook Dairy for a new card', '60 GBP failed for good.', 'P4')])

if __name__ == '__main__':
    for folder, machines in ((HERE, (p1, p2, p3, p4)), (HERE / 'second', (p5, p6, p7)), (HERE / 'third', (r1, r2, r3)), (HERE / 'fourth', (t1, t2)), (HERE / 'fifth', (v1, v2, v3))):
        (folder / 'held-out').mkdir(parents=True, exist_ok=True)
        lines = []
        for m in machines:
            used = [k for i in m['items'] for k in i['signals']]
            if sorted(used) != sorted(s['key'] for s in m['signals']):
                raise ValueError(m['machine'])
            path = folder / 'held-out' / (m['machine'] + '.json')
            path.write_text(json.dumps(m, ensure_ascii=False, indent=1) + '\n')
            lines.append(f'{hashlib.sha256(path.read_bytes()).hexdigest()}  held-out/{path.name}')
        (folder / 'FROZEN').write_text('\n'.join(lines) + '\n')
        print(folder.name, len([i for m in machines for i in m['items']]), 'items', sum(i['outcome'] == 'none' for m in machines for i in m['items']), 'need nothing')
