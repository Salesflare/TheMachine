"""Trouble in a payment account: a to-do when the owner has to act, and none when they don't? The signal review on made-up
Machines with a Stripe account (held-out/, make_set.py), through the app's own step on our engine or OpenClaw
(evals/own-loop/reviews.py), next to the look-alike mail of evals/todo-quality for the noise. README.md has the bar and results.

    python3 evals/payment-alerts/run.py --set payments|second|third|fourth|fifth|noise  [the arguments of evals/own-loop/reviews.py]
    python3 evals/payment-alerts/run.py --table OLD-DIR NEW-DIR   (each with <engine>-<set>-*.json)"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SETS = {'payments': HERE, 'second': HERE / 'second', 'third': HERE / 'third', 'fourth': HERE / 'fourth', 'fifth': HERE / 'fifth', 'noise': HERE.parent / 'todo-quality'}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def stripe_row(m, machine, quality_event):
    """A Stripe signal as connectors/stripe.py words and stores it; any other message as todo-quality does."""
    if m['kind'] != 'stripe.event':
        return quality_event(m, machine)
    import datetime as dt
    stripe = load('stripe_connector', ROOT / 'connectors/stripe.py')

    class Helpers:
        iso = staticmethod(lambda seconds: dt.datetime.fromtimestamp(seconds, dt.timezone.utc).isoformat())
    source_id = machine['machine'] + '-' + m['key']
    item = {'id': source_id, 'type': m['type'], 'created': int(dt.datetime.fromisoformat(m['at']).timestamp()), 'livemode': True,
            'data': {'object': {'id': 'obj_' + m['key'], **m['object']}, 'previous_attributes': m.get('before') or {}}}
    class Source:
        payer = staticmethod(lambda charge: {})  # a dispute here names its customer already
    return stripe.event({'id': m['account']}, item, Source, Helpers)


def patched(folder):
    """evals/own-loop/reviews.py on this set: its messages, accounts and a plain USER.md (who they are, no wishes)."""
    quality = load('todo_quality_run', HERE.parent / 'todo-quality/run.py')
    reviews = load('own_loop_reviews', HERE.parent / 'own-loop/reviews.py')
    rb, event, seeded = quality.base_run, quality.event, quality.seed

    def row(m, machine):
        return stripe_row(m, machine, event)

    def seed(A, machine, folder, batch, owner_md=False):
        owner = machine['owner']
        (Path(folder) / 'USER.md').write_text(f"# About me\n\n- Name: {owner['name']}\n- Role: {owner['role']}\n- Company: {owner['company']}\n- Languages: {owner['language']}\n")
        app, ids, cards = seeded(A, machine, folder, batch)
        for account in app.config['accounts']:
            if account['service'] == 'stripe' and machine.get('stripe_shared_by_teammate'):
                account['shared'] = {'from': 'teammate'}
        if not batch:
            app.batch_review_on = lambda: False
        app.store.accounts = app.config['accounts']
        return app, ids, cards
    quality.event = rb.event = row
    rb.seed, rb.HERE = seed, folder
    reviews.rb = rb
    return reviews


def made(row):
    """(items that wanted a to-do and got one, that wanted one, needless ones, to-dos made for them)."""
    want = [i for i in row['items'] if i['want'] in ('todo', 'update')]
    none = [i for i in row['items'] if i['want'] == 'none']
    return sum(i['got'] in ('todo', 'update', 'wait') for i in want), len(want), sum(i['got'] in ('todo', 'update', 'wait') for i in none), len(none)


def table(old, new):
    print('| Set | Engine | Rule | Reviews | Needed to-dos made | Needless to-dos | Many small ones: to-dos | Bad news marked handled (closed by itself) | Good news handled | Someone else\'s to-do marked handled | Not finished |\n|---|---|---|---|---|---|---|---|---|---|---|')
    for which in SETS:
        for engine in ('own', 'openclaw'):
            for name, folder in (('now', old), ('new', new)):
                rows = [r for f in sorted(Path(folder).glob(f'{engine}-{which}-*.json')) for r in json.loads(f.read_text())]
                if not rows:
                    continue
                hit, wanted, needless, none = (sum(x) for x in zip(*(made(r) for r in rows)))
                many = [i['cards'] for r in rows for i in r['items'] if (r['machine'], i['item']) in (('p2', 'I3'), ('p6', 'I3')) and 'cards' in i]
                back = [i for r in rows for i in r['items'] if i['want'] == 'update']
                done = [i for r in rows for i in r['items'] if i['want'] == 'handled']
                wrong = [i for i in back if i['got'] == 'handled']
                print(f"| {which} | {engine} | {name} | {len(rows)} | {hit}/{wanted} | {needless}/{none} | {', '.join(map(str, many)) or '-'} | {len(wrong)}/{len(back)} ({sum(bool(i.get('closed')) for i in wrong)}) | {sum(i['got'] == 'handled' for i in done)}/{len(done)} | {sum(i.get('others', 0) for r in rows for i in r['items'])} | {sum(r['status'] != 'ok' or r['left'] > 0 for r in rows)} |")
    for which in SETS:
        for name, folder in (('now', old), ('new', new)):
            off = {}
            for f in sorted(Path(folder).glob(f'*-{which}-*.json')):
                for r in json.loads(f.read_text()):
                    for i in r['items']:
                        if (i['got'] != 'handled') if i['want'] == 'handled' else (i['want'] == 'none') == (i['got'] in ('todo', 'update', 'wait')):
                            key = f"{r['machine']}/{i['item']} want {i['want']} got {i['got']}"
                            off[key] = off.get(key, 0) + 1
            print(f'{which} {name}:', '; '.join(f'{k} x{n}' for k, n in sorted(off.items())) or 'nothing')


def main():
    if '--table' in sys.argv:
        return table(*sys.argv[sys.argv.index('--table') + 1:][:2])
    at = sys.argv.index('--set')
    folder = SETS[sys.argv[at + 1]]
    del sys.argv[at:at + 2]
    reviews = patched(folder)
    outcomes = reviews.rb.outcomes

    def counted(machine, got):
        """outcomes, with how many new to-dos each item's messages became (ten small failures: one, not ten)."""
        found = outcomes(machine, got)
        seeded = set(got['cards'].values())
        for item in machine['items']:
            mine = {got['ids'][k] for k in item['signals']}
            found[item['id']]['cards'] = len({r['id'] for name, args, r, refused in got['calls'] if name == 'suggest' and refused is None and isinstance(r, dict) and r.get('id')
                                              and r['id'] not in seeded and {int(i) for i in args.get('event_ids') or [] if str(i).isdigit()} & mine})
            found[item['id']]['closed'] = any(name == 'looks_handled' and refused is None and (args.get('plan_changed') is True or args.get('paid') is True)
                                              and {int(i) for i in args.get('event_ids') or [] if str(i).isdigit()} & mine for name, args, r, refused in got['calls'])
            # The to-dos of someone else that this item's messages marked handled
            found[item['id']]['others'] = len({args.get('suggestion_id') for name, args, r, refused in got['calls'] if name == 'looks_handled' and refused is None
                                               and args.get('suggestion_id') != got['cards'].get(item.get('card'))
                                               and {int(i) for i in args.get('event_ids') or [] if str(i).isdigit()} & mine})
        COUNTS.append({k: (v['cards'], v['closed'], v['others']) for k, v in found.items()})
        return found
    COUNTS = []
    reviews.rb.outcomes = counted
    one = reviews.one

    def with_counts(*args):
        row = one(*args)
        for i in row['items']:
            i['cards'], i['closed'], i['others'] = COUNTS[-1][i['item']]
        return row
    reviews.one = with_counts
    reviews.main()


if __name__ == '__main__':
    main()
