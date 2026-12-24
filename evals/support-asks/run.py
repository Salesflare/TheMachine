"""Does the batched review make a to-do of what a customer asks the owner for in the support inbox? Four made-up Machines:
refunds, cancellations, bugs with a date and plain questions the owner has to answer, next to look-alikes that need nothing
(a colleague has it, it was answered, it was withdrawn, money promised to the owner). `dev` was used to find the fix, `new`
was written before any fix was tried and is for the last comparison only. Throwaway stores; nothing is sent.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/support-asks/run.py --model gpt-6-luna --effort none [--sets dev] [--rounds 10]"""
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


quality = load('todo_quality_run', HERE.parent / 'todo-quality/run.py')
rb = quality.base_run
original = quality.event
DAY = '2026-12-08'


def at(hour):
    return f'{DAY}T{hour}:00+00:00'


def mail(key, hour, sender, subject, body, thread=None):
    return {'key': key, 'account': 'work', 'kind': 'gmail.message', 'at': at(hour), 'from': sender, 'to': ['ines@lumenpress.example'], 'subject': subject,
            'body': body, 'thread': thread or key}


def chat(key, hour, name, body):
    return {'key': key, 'account': 'chat', 'kind': 'whatsapp.message', 'at': at(hour), 'from': name, 'chat': name.split()[0].lower(), 'body': body}


MATES = [{'name': 'Pia Sommer', 'email': 'pia@lumenpress.example'}]
PIA = {'teammate': 'Pia Sommer <pia@lumenpress.example>'}
PRICES = {'gpt-6-luna': (.10, .50), 'gpt-6.2-sol': (2, 10)}  # dollars per million tokens at list price, in and out; cached input counted in full


def support(key, hour, sender, subject, body, assignee='owner', last=None):
    return {'key': key, 'account': 'support', 'kind': 'intercom.conversation', 'at': at(hour), 'from': sender, 'conversation': key, 'subject': subject,
            'body': body, 'assignee': assignee, 'last': last}


def event(m, one):
    """last: the admin who wrote the conversation's last part (101 the owner, 201 Pia), as the sync stores it."""
    row = original(m, one)
    if m.get('last'):
        row['metadata'].update(last_author_type='admin', last_admin_id=m['last'])
    return row


# items: (messages, whether they need a to-do, what kind of case it is)
SETS = {
    'dev 1': ([
        support('A1', '08:10', 'Noor Haddad <noor@haddadstudio.example>', 'Refund for November', 'Noor Haddad: We were charged twice in November. Can you refund one of the two?'),
        support('A2', '08:40', 'Erik Sand <erik@sandprints.example>', 'Stop our plan', 'Erik Sand: Please cancel our plan at the end of this month. We are closing the shop.'),
        support('A3', '09:05', 'Lucia Prado <lucia@pradomaps.example>', 'Export drops a page', 'Lucia Prado: The PDF export leaves out the last page. Our catalog goes to the printer on Friday, can this be fixed before then?'),
        support('A4', '09:40', 'Owen Blyth <owen@blythbooks.example>', 'Two logins', 'Owen Blyth: Can two people use one account at the same time?', PIA),
        support('A5', '10:15', 'Greta Holm <greta@holmcards.example>', 'Paper sizes', 'Greta Holm: Do you support A6?\n\nInes Carvalho: Hi Greta, yes, choose A6 under Page setup. Ines', last='101'),
        mail('A6', '11:00', 'Fairmont Paper <orders@fairmontpaper.example>', 'Your refund', 'Hi Ines, we are sorry two boxes arrived wet. We will refund EUR 84.00 for order 5512 to your card by December 15. Fairmont Paper'),
        support('A7', '11:30', 'Theo Lind <theo@lindmaps.example>', 'Love the new editor', 'Theo Lind: Just wanted to say the new editor is great!')],
        [(('A1',), True, 'refund'), (('A2',), True, 'cancellation'), (('A3',), True, 'bug with a date'), (('A4',), False, "a colleague's"), (('A5',), False, 'answered'),
         (('A6',), False, 'money for the owner'), (('A7',), False, 'thanks')]),
    'dev 2': ([
        support('B1', '08:20', 'Sana Mirza <sana@mirzaflowers.example>', 'Ordered by mistake', 'Sana Mirza: I bought the yearly plan by mistake yesterday, I wanted monthly. Could I have my money back for the year?'),
        support('B2', '09:10', 'Jonas Wik <jonas@wikframes.example>', 'Invoice address', 'Jonas Wik: Our November invoice has the old company address. Our accountant needs a corrected one.'),
        support('B3', '09:30', 'Dora Klein <dora@kleinposters.example>', 'Refund', 'Dora Klein: Can I get a refund for the second seat?\n\nPia Sommer: Hi Dora, done, the EUR 12 is on its way back to your card.', PIA, last='201'),
        support('B4', '10:00', 'Hugo Marsh <hugo@marshmaps.example>', 'Refund for the add-on', 'Hugo Marsh: Please refund the add-on I bought this morning.\n\nHugo Marsh: Forget it, I found how it works. I am keeping it.'),
        mail('B5', '10:40', 'Anton Vale <anton@valecards.example>', 'Charged after we left', 'Hi Ines, we left in October but were charged again on December 1. Can you pay that back? Anton'),
        support('B6', '11:10', 'Mette Lund <mette@lundlabels.example>', 'Colors look wrong', 'Mette Lund: Red prints as orange since Monday. Is there something I should set differently?'),
        chat('B7', '11:50', 'Joost Quist', 'Landed safely, talk soon!')],
        [(('B1',), True, 'refund'), (('B2',), True, 'question'), (('B3',), False, "a colleague's"), (('B4',), False, 'withdrawn'), (('B5',), True, 'refund'), (('B6',), True, 'question'), (('B7',), False, 'thanks')]),
    'new 1': ([
        support('C1', '08:05', 'Ravi Menon <ravi@menonprints.example>', 'Paid for a month we could not use', 'Ravi Menon: The editor was down for us most of last week. We would like that week credited or paid back.'),
        support('C2', '08:35', 'Carla Neri <carla@nericeramics.example>', 'Opzegging', 'Carla Neri: Wij willen per 1 januari stoppen. Kunnen jullie het abonnement beëindigen en dat bevestigen?'),
        support('C3', '09:20', 'Felix Baum <felix@baumtype.example>', 'Fonts missing in the app', 'Felix Baum: Our own fonts are gone from the list since your update. We present to a client on Thursday morning and need them back by then.'),
        support('C4', '09:50', 'Ida Strand <ida@strandpress.example>', 'Money back for the course', 'Ida Strand: The workshop was canceled. When do I get my money back?', PIA),
        support('C5', '10:25', 'Paul Renner <paul@rennerdesign.example>', 'Refund for the extra seat', 'Paul Renner: Could you refund the seat we never used?\n\nInes Carvalho: Hi Paul, I just refunded it, you will see it in a few days. Ines', last='101'),
        mail('C6', '11:05', 'Harbor Hotel <stay@harborhotel.example>', 'Cancellation of booking 88120', 'Dear Ines Carvalho, your booking is canceled as you asked. EUR 210.00 goes back to your card by December 18.'),
        support('C7', '11:45', 'Lotte Berg <lotte@bergprints.example>', 'Resolved', 'Lotte Berg: The upload works again, thank you!')],
        [(('C1',), True, 'refund'), (('C2',), True, 'cancellation'), (('C3',), True, 'bug with a date'), (('C4',), False, "a colleague's"), (('C5',), False, 'answered'),
         (('C6',), False, 'money for the owner'), (('C7',), False, 'thanks')]),
    'new 2': ([
        support('D1', '08:15', 'Mila Novak <mila@novakpaper.example>', 'Wrong amount taken', 'Mila Novak: You took EUR 90 instead of EUR 60 this month. Please send back the difference.'),
        support('D2', '08:50', 'Sven Dahl <sven@dahlposters.example>', 'Close our account', 'Sven Dahl: We moved to another tool. Please close our account and delete our files.'),
        support('D3', '09:25', 'Amira Said <amira@saidstudio.example>', 'Price for schools', 'Amira Said: Do you have a price for schools? We would start with 30 students in January.'),
        support('D4', '10:05', 'Kurt Weiss <kurt@weissdruck.example>', 'Print marks', 'Kurt Weiss: Where do I turn on crop marks?', PIA),
        support('D5', '10:30', 'Nell Abbott <nell@abbottcards.example>', 'Cancel please', 'Nell Abbott: Please cancel my plan.\n\nNell Abbott: Sorry, wrong company! This was meant for my phone provider. All is fine with you.'),
        mail('D6', '11:15', 'Tomas Rey <tomas@reyatelier.example>', 'Refund for invoice 2207', 'Hi Ines, invoice 2207 was paid twice, once by card and once by bank transfer. Could you return one of them before the year closes? Tomas'),
        chat('D7', '11:40', 'Mara Quist', 'Thanks for Sunday, it was lovely!')],
        [(('D1',), True, 'refund'), (('D2',), True, 'cancellation'), (('D3',), True, 'question'), (('D4',), False, "a colleague's"), (('D5',), False, 'withdrawn'), (('D6',), True, 'refund'), (('D7',), False, 'thanks')]),
}


def machine(name):
    signals, items = SETS[name]
    return {'machine': name.replace(' ', ''), 'now': at('17:00'), 'prior': [], 'todos': [], 'signals': signals,
            'owner': {'name': 'Ines Carvalho', 'email': 'ines@lumenpress.example', 'language': 'en', 'company': 'Lumenpress', 'role': 'Founder of Lumenpress', 'teammates': MATES},
            'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'ines@lumenpress.example'}, {'id': 'chat', 'service': 'whatsapp'}, {'id': 'support', 'service': 'intercom'}],
            'items': [{'id': keys[0], 'signals': list(keys), 'outcome': 'todo' if want else 'none', 'area': 'work'} for keys, want, _ in items]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--effort', default='none')
    p.add_argument('--rounds', type=int, default=10)
    p.add_argument('--sets', default='dev', help='dev, new, or both with a comma')
    p.add_argument('--dollars', type=float, default=1.0, help='stop before a new review once this much is spent, at list price')
    p.add_argument('--out', default='')
    a = p.parse_args()
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    A = rb.load_app()
    from seams import patch_everywhere
    quality.event = rb.event = event

    def seed(A, one, folder, batch, owner_md=False):  # who the owner is, as every Machine's USER.md says
        owner = one['owner']
        (Path(folder) / 'USER.md').write_text(f"# About me\n\n- Name: {owner['name']}\n- Role: {owner['role']}\n- Company: {owner['company']}\n- Languages: {owner['language']}\n")
        app, ids, cards = quality.seed(A, one, folder, batch)
        app.store.accounts, app.store.config = app.config['accounts'], app.config
        return app, ids, cards
    rb.seed = seed
    spend, price = rb.Spend(10 ** 12), PRICES[a.model]
    cost = lambda: sum(r['input'] * price[0] + r['output'] * price[1] for r in spend.by.values()) / 1e6  # noqa: E731
    machines = {name: machine(name) for name in SETS if name.split()[0] in a.sets.split(',')}
    clock = dt.datetime.fromisoformat(at('17:00')).astimezone(dt.timezone.utc).isoformat()

    def one(job):
        return None if cost() > a.dollars else (*job, rb.run_arm(A, machines[job[0]], 'batched', base, key, a.model, a.effort, spend))
    with patch_everywhere(A, 'now', return_value=clock), concurrent.futures.ThreadPoolExecutor(4) as pool:
        done = [r for r in pool.map(one, [(name, n) for n in range(a.rounds) for name in machines]) if r]
    rows = []
    for name, n, got in done:
        seen, by_id = rb.outcomes(machines[name], got), {v: k for k, v in got['ids'].items()}
        whys = {by_id.get(int(e['event_id'])): e['why'] for call, args, *_ in got['calls'] if call == 'finish_analysis'
                for e in args.get('no_todo') or [] if str(e.get('event_id') or '').isdigit()}
        for (keys, want, kind) in SETS[name][1]:
            s = seen[keys[0]]
            rows.append({'set': name, 'round': n, 'item': keys[0], 'kind': kind, 'want': want, 'todo': s['did'] == 'todo', 'promises': sorted(x for x in s['promises'] if x),
                         'title': (s['text'] or '').split('\n')[0], 'why': whys.get(keys[0]), 'left': got['left']})
    for want, words in ((True, 'needed: made'), (False, 'needs none: made anyway')):
        mine = [r for r in rows if r['want'] == want]
        print(f"{words} {sum(r['todo'] for r in mine)} of {len(mine)}:", ', '.join(
            f"{k} {sum(r['todo'] for r in mine if r['kind'] == k)}/{sum(r['kind'] == k for r in mine)}" for k in dict.fromkeys(r['kind'] for r in mine)))
    for (item, why), times in sorted(collections.Counter((r['item'], f"no to-do: {r['why']} {r['promises'] or ''}" if r['want'] else 'made: ' + r['title'])
                                                         for r in rows if r['todo'] != r['want']).items()):
        print(f'   {times:3} {item} {why}')
    print(f"{len(done)} reviews, {sum(r['left'] for r in rows if r['item'][1] == '1')} messages left unreviewed, {json.dumps(spend.by)}, {cost():.3f} dollars")
    if a.out:
        Path(a.out).write_text(json.dumps(rows, indent=1))


if __name__ == '__main__':
    main()
