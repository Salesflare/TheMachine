"""Does the batched review save a to-do that says nothing needs doing? Three made-up Machines (Stripe, mail, support and
chat) where one message is settled by a later one of the same batch, next to look-alikes that do need the owner.
Throwaway stores; nothing is sent. README.md has the question and the results.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/nothing-left/run.py --model gpt-6-luna --effort none [--rounds 15]"""
import argparse
import collections
import concurrent.futures
import datetime as dt
import importlib.util
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


pay = load('payment_alerts_run', HERE.parent / 'payment-alerts/run.py')
quality = load('todo_quality_run', HERE.parent / 'todo-quality/run.py')
rb = quality.base_run
DAY = '2026-12-08'


def at(hour):
    return f'{DAY}T{hour}:00+00:00'


def stripe(key, hour, who, email, kind, amount, **more):
    price = {'items': {'data': [{'quantity': 1, 'price': {'unit_amount': amount * 100, 'currency': 'eur', 'recurring': {'interval': 'month'}}}]}}
    obj = {'customer': 'cus_' + email.split('@')[1].split('.')[0], 'customer_name': who, 'customer_email': email, 'currency': 'eur', 'amount_due': amount * 100,
           'amount': amount * 100, **(price if 'subscription' in kind else {}), **more}
    return {'key': key, 'account': 'billing', 'kind': 'stripe.event', 'at': at(hour), 'from': who, 'type': kind, 'object': obj}


def mail(key, hour, sender, subject, body, thread=None):
    return {'key': key, 'account': 'work', 'kind': 'gmail.message', 'at': at(hour), 'from': sender, 'to': ['ines@lumenpress.example'], 'subject': subject,
            'body': body, 'thread': thread or key}


def support(key, hour, sender, subject, body):
    return {'key': key, 'account': 'support', 'kind': 'intercom.conversation', 'at': at(hour), 'from': sender, 'conversation': key, 'subject': subject,
            'body': body, 'assignee': 'owner'}


def chat(key, hour, name, body):
    return {'key': key, 'account': 'chat', 'kind': 'whatsapp.message', 'at': at(hour), 'from': name, 'chat': name.split()[0].lower(), 'body': body}


# items: (messages, whether they need a to-do; None: either is fine)
NEW, ENDED = 'customer.subscription.created', 'customer.subscription.deleted'
SETS = {
    'stripe': ([
        stripe('S1', '08:10', 'Brackenfield', 'ola@brackenfield.example', NEW, 600, status='active'),
        stripe('S2', '08:12', 'Brackenfield', 'ola@brackenfield.example', ENDED, 600, status='canceled', cancellation_details={'reason': 'cancellation_requested'}),
        stripe('S3', '09:00', 'Pelham Tiles', 'dov@pelhamtiles.example', 'charge.dispute.created', 25, reason='fraudulent', evidence_details={'due_by': 1798700000}),
        stripe('S4', '10:00', 'Sorrel Yoga', 'mina@sorrelyoga.example', 'invoice.payment_failed', 40, attempt_count=4, next_payment_attempt=None, billing_reason='subscription_cycle'),
        stripe('S5', '11:00', 'Hearthside', 'jo@hearthside.example', NEW, 900, status='active'),
        stripe('S6', '11:20', 'Quillon Labs', 'ada@quillonlabs.example', NEW, 750, status='active'),
        stripe('S7', '12:40', 'Quillon Labs', 'ada@quillonlabs.example', ENDED, 750, status='canceled', cancellation_details={'reason': 'cancellation_requested'}),
        stripe('S8', '13:00', 'Marsh Cycles', 'pim@marshcycles.example', 'invoice.payment_failed', 60, attempt_count=1, next_payment_attempt=1797000000, billing_reason='subscription_cycle')],
        [(('S1',), None), (('S2',), None), (('S3',), True), (('S4',), True), (('S5',), None), (('S6',), None), (('S7',), None), (('S8',), False)]),
    'mail': ([
        mail('M1', '08:00', 'Tess Rowan <tess@rowanprint.example>', 'Can you approve the proof?', 'Hi Ines, could you approve the attached proof for the December flyer today? Tess'),
        mail('M2', '08:50', 'Rowan Print <orders@rowanprint.example>', 'Flyer order 4471: withdrawn', 'Hi Ines, please ignore the proof Tess sent this morning. The flyer order is withdrawn, there is nothing for you to approve. Rowan Print'),
        mail('M3', '09:00', 'Karim Osei <karim@oseiaudit.example>', 'Contract for 2027', 'Hi Ines, here is the 2027 contract. Could you sign and send it back by December 12? Karim'),
        mail('M4', '09:30', 'Lena Voss <lena@vossevents.example>', 'Speaker slot on January 14', 'Hi Ines, would you take the 14:00 speaker slot on January 14? I need to know this week. Lena'),
        mail('M5', '11:10', 'Voss Events <team@vossevents.example>', 'January 14 is canceled', 'Dear speakers, the January 14 event will not go ahead. No reply is needed, we will write when there is a new date.'),
        mail('M6', '12:00', 'Bram Eller <bram@ellerfoods.example>', 'Question about our plan', 'Hi Ines, can we move from monthly to yearly billing, and what would that cost? Bram'),
        mail('M7', '13:00', 'Hosting Desk <desk@northhost.example>', 'Your site could not renew its certificate', 'Our system could not renew the certificate of lumenpress.example. Please look at your DNS settings.'),
        mail('M8', '13:40', 'Hosting Desk <desk@northhost.example>', 'Certificate renewed', 'The certificate of lumenpress.example was renewed after all. Your DNS settings are fine.')],
        [(('M1',), False), (('M2',), False), (('M3',), True), (('M4',), False), (('M5',), False), (('M6',), True), (('M7',), False), (('M8',), False)]),
    'support and chat': ([
        support('I1', '08:00', 'Wim Dekker <wim@dekkerbooks.example>', 'Import is stuck', 'Wim Dekker: My import has been stuck at 40% since yesterday. Can you look?'),
        support('I2', '09:15', 'Ruth Dekker <ruth@dekkerbooks.example>', 'Our import works', 'Ruth Dekker: Wim wrote to you about our import. It finished by itself just now, all good.'),
        support('I3', '09:30', 'Noor Haddad <noor@haddadstudio.example>', 'Refund for November', 'Noor Haddad: We were charged twice in November. Can you refund one of the two?'),
        support('I4', '10:00', 'Theo Lind <theo@lindmaps.example>', 'Love the new editor', 'Theo Lind: Just wanted to say the new editor is great!'),
        chat('C1', '10:30', 'Mara Quist', 'Can you bring the projector on Thursday?'),
        chat('C2', '10:55', 'Joost Quist', 'Mara asked you for a projector, we found one here. No need to bring yours on Thursday.'),
        chat('C3', '11:20', 'Hanna Brandt', 'Are you free to look after Lotte on Saturday from 10 to 12?')],
        [(('I1',), False), (('I2',), False), (('I3',), True), (('I4',), False), (('C1',), False), (('C2',), False), (('C3',), True)]),
}


def machine(name):
    signals, items = SETS[name]
    return {'machine': 'n' + name[0], 'now': at('17:00'), 'prior': [], 'todos': [], 'signals': signals,
            'owner': {'name': 'Ines Carvalho', 'email': 'ines@lumenpress.example', 'language': 'en', 'company': 'Lumenpress', 'role': 'Founder of Lumenpress', 'teammates': []},
            'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'ines@lumenpress.example'}, {'id': 'chat', 'service': 'whatsapp'},
                         {'id': 'support', 'service': 'intercom'}, {'id': 'billing', 'service': 'stripe'}],
            'items': [{'id': '+'.join(keys), 'signals': list(keys), 'outcome': {True: 'todo', False: 'none', None: 'either'}[want], 'area': 'work'} for keys, want in items]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--effort', default='none')
    p.add_argument('--rounds', type=int, default=15)
    p.add_argument('--cap', type=int, default=3_000_000)
    p.add_argument('--out', default='')
    p.add_argument('--verbose', action='store_true')
    p.add_argument('--sets', default='')
    a = p.parse_args()
    for name in [n for n in SETS if a.sets and n not in a.sets.split(',')]:
        del SETS[name]
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    A = rb.load_app()
    from seams import patch_everywhere
    original = quality.event
    quality.event = rb.event = lambda m, one: pay.stripe_row(m, one, original)

    def seed(A, one, folder, batch, owner_md=False):  # who the owner is, as every Machine's USER.md says
        owner = one['owner']
        (Path(folder) / 'USER.md').write_text(f"# About me\n\n- Name: {owner['name']}\n- Role: {owner['role']}\n- Company: {owner['company']}\n- Languages: {owner['language']}\n")
        app, ids, cards = quality.seed(A, one, folder, batch)
        app.store.accounts, app.store.config = app.config['accounts'], app.config  # as App has it: whose an assigned conversation is
        return app, ids, cards
    rb.seed = seed
    spend, out = rb.Spend(a.cap), []
    clock = dt.datetime.fromisoformat(at('17:00')).astimezone(dt.timezone.utc).isoformat()
    with patch_everywhere(A, 'now', return_value=clock):
        def one(job):
            if spend.total() > a.cap:
                return None
            name, n = job
            return name, n, rb.run_arm(A, machine(name), 'batched', base, key, a.model, a.effort, spend)
        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            done = [r for r in pool.map(one, [(name, n) for name in SETS for n in range(a.rounds)]) if r]
    for name in SETS:
        needless, missed, wanted, none, titles = 0, 0, 0, 0, collections.Counter()
        for _, n, got in (r for r in done if r[0] == name):
            seen = rb.outcomes(machine(name), got)
            for item in machine(name)['items']:
                did, text = seen[item['id']]['did'], (seen[item['id']]['text'] or '').split('\n')
                wanted, none = wanted + (item['outcome'] == 'todo'), none + (item['outcome'] == 'none')
                missed += item['outcome'] == 'todo' and did != 'todo'
                needless += item['outcome'] == 'none' and did == 'todo'
                if did == 'todo':
                    titles[f"{item['id']} ({item['outcome']}) {text[0]}"] += 1
                out.append({'set': name, 'round': n, 'item': item['id'], 'want': item['outcome'], 'got': did, 'text': '\n'.join(text)})
        print(f'{name}: needless to-dos {needless} of {none}, needed ones missed {missed} of {wanted}')
        for line, times in sorted(titles.items()):
            print(f'   {times:3} {line}')
    print('tokens', json.dumps(spend.by))
    left = {name: [got['left'] for which, _, got in done if which == name] for name in SETS}
    print('messages left unreviewed', left)
    if a.verbose:
        for name, n, got in done:
            for call in got['calls']:
                if call[0] in ('suggest', 'finish_analysis', 'promise', 'looks_handled'):
                    print(name, n, call[0], json.dumps(call[1], default=str)[:900], '=>', call[3])
    if a.out:
        Path(a.out).write_text(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
