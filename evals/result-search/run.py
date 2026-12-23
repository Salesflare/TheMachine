"""Does a later to-do's preparation find what an earlier to-do's Do it run concluded (machine/search/result_search.py)? README.md has
the set and the bar.

    python3 evals/result-search/run.py [--split heldout|dev|all] [--out FILE]

No model call: the measure is what the model would be given. A throwaway store and workspace with made-up to-dos,
messages and result files, kept the way a run keeps them (Store.keep_result_files). For each later to-do: the
preparation's results block as it ships (recall 'preparation', block results, in prep_room of an empty notes block)
and Ask's results block for its title (ask_memory.results, inside MEMORY_CHARS). Before this change neither had any."""
import argparse
import json
import statistics
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

import machine.main as machine_main  # noqa: E402
from machine.search import result_search  # noqa: E402
from machine.app.obsidian import PREP_NOTES_CHARS  # noqa: E402
from machine.app import ask_memory, recall  # noqa: E402

AT = '2026-12-01T10:00:00+00:00'
ACCOUNTS = [{'id': 'work', 'service': 'gmail', 'boundary': 'work:northwind'},
            {'id': 'home', 'service': 'gmail', 'boundary': 'personal:home'}]
FILLER = ('This summary covers the background, the options looked at and the next steps for the team. The notes below '
          'come from the messages on this to-do and public pages. ')

# (area, earlier to-do, its result's finding (the answer in it), a later to-do that needs it)
CASES = [
    ('work', 'Research payroll providers for the Lisbon office', 'Remote Payroll Co charges 39 per employee and handles Portuguese filings', 'Set up payroll for the new Lisbon hires'),
    ('work', 'Compare CRM vendors for the sales team', 'Pipedrive fits best at 15 per seat; HubSpot costs twice as much', 'Start the CRM trial with the sales team'),
    ('work', 'Look into SOC 2 auditors', 'Brightline Audit quoted 18,000 for a Type I report in eight weeks', 'Book the SOC 2 audit kickoff'),
    ('work', 'Plan the offsite venue options in Porto', 'Quinta da Ribeira holds 40 people and has rooms free on 12 March', 'Confirm the Porto offsite booking'),
    ('work', 'Research the Dutch VAT rules for software sales', 'B2B sales to Dutch companies use the reverse charge, so no Dutch VAT on the invoice', 'Draft the invoice template for Dutch customers'),
    ('work', 'Outline the pricing page changes', 'Move the annual toggle above the plans and show the per-seat price first', 'Brief the designer on the pricing page'),
    ('work', 'Review the cloud hosting bill', 'Idle staging databases cost 1,200 a month; stopping them overnight saves most of it', 'Cut the staging hosting costs'),
    ('work', 'Research customer support tools', 'Helpwise has a shared inbox at 12 per agent with a Slack bridge', 'Move support email to a shared inbox tool'),
    ('work', 'Plan the onboarding emails for new trial users', 'Send day 1, day 3 and day 7 emails; day 3 shows the import video', 'Write the day 3 onboarding email'),
    ('work', 'Compare background check services for hiring', 'Certn covers Belgium and Portugal and returns results in three days', 'Run background checks for the two new hires'),
    ('work', 'Research the grant options for the AI project', 'The Flanders innovation grant covers 35 percent of wages; the deadline is 30 April', 'Apply for the innovation grant'),
    ('work', 'Look into office lease renewal terms', 'The landlord offers a five year renewal at the same rent with three months free', 'Reply to the landlord about the lease'),
    ('work', 'Analyze why trial users churn in week one', 'Most churned trials never connected a mailbox; the connect step fails on Outlook', 'Fix the Outlook connect step in onboarding'),
    ('work', 'Research conference sponsorship for SaaStock', 'A bronze booth costs 9,500 and includes two passes', 'Decide on the SaaStock sponsorship'),
    ('work', 'Compare accounting firms for the yearly close', 'Ledgerline quoted 6,400 for the close and the corporate tax return', 'Send the yearly close documents to the accountant'),
    ('work', 'Plan the database migration to Postgres 17', 'Run pg_upgrade on a replica first; the downtime window is about 20 minutes', 'Schedule the Postgres upgrade window'),
    ('personal', 'Research summer camps for the kids', 'Camp Zonneveld runs 8 to 12 July and costs 320 per child', 'Sign the kids up for summer camp'),
    ('personal', 'Compare home insurance quotes', 'Ethias quoted 410 a year with storm damage included', 'Switch the home insurance'),
    ('personal', 'Plan the trip to the Dolomites', 'Rifugio Lagazuoi has beds on 4 August; the cable car closes at 17:00', 'Book the Dolomites hut nights'),
    ('personal', 'Look into heat pump installers', 'Warmte Plus can install in May and the regional premium covers 3,000', 'Get the heat pump installation scheduled'),
    ('personal', 'Research a new family car', 'The Skoda Enyaq has the largest boot of the electric options at 585 litres', 'Book a test drive for the family car'),
    ('personal', 'Plan the garden redesign', 'Native hedges like hawthorn need no watering after the first year', 'Order plants for the new garden hedge'),
    ('personal', 'Compare piano teachers for lessons', 'Ms Verbeke teaches on Wednesdays at 30 per lesson near the school', 'Book the first piano lesson'),
    ('personal', 'Research the mortgage refinance options', 'Refinancing at 2.9 percent saves about 140 a month after the fee', 'Ask the bank about refinancing the mortgage'),
]
# written after the two-shared-words floor (result_search.MIN_SHARED) was set on a first run: never tuned on
FRESH = [
    ('work', 'Research e-signature tools for contracts', 'Signwell sends 25 documents a month free and has an API', 'Send the partner contract for signature'),
    ('work', 'Compare laptop leasing offers', 'Grenke leases a MacBook Air for 49 a month over 36 months', 'Order laptops for the two new developers'),
    ('work', 'Look into GDPR rules for call recording', 'Recording calls needs consent at the start of each call, stated out loud', 'Turn on call recording for the sales team'),
    ('work', 'Plan the customer webinar topics', 'Run the reporting deep dive first; it got 64 votes in the survey', 'Invite customers to the first webinar'),
    ('personal', 'Research the best time to visit Japan', 'Late November has the fall colors in Kyoto and fewer crowds than April', 'Book the flights to Japan'),
    ('personal', 'Compare running shoes for a marathon', 'The Asics Novablast suits a neutral stride and costs 140', 'Buy new marathon running shoes'),
    ('personal', 'Look into swimming clubs for the kids', 'De Dolfijn has places on Saturday mornings for 6 to 9 year olds', 'Register the kids at the swimming club'),
    ('work', 'Research uptime monitoring services', 'Better Stack checks every 30 seconds and pages through Slack', 'Set up uptime alerts for the API'),
]
CASES = CASES + FRESH
FRESH_FROM = len(CASES) - len(FRESH)
# later to-dos no earlier result is about: they should get no results block at all
UNRELATED = [('work', 'Thank the speaker for the webinar'), ('work', 'Renew the domain name'), ('work', 'Send the board meeting agenda'),
             ('personal', 'Pick up the dry cleaning'), ('personal', 'Call grandma for her birthday'), ('work', 'Update the team holiday calendar'),
             # fresh, as above
             ('work', 'Reply to the press request about the launch'), ('personal', 'Book the dentist for the kids'), ('work', 'Order new business cards')]
UNRELATED_FRESH = 6


def answer_word(finding):
    """The finding's one distinctive token the block must carry (a name or a number)."""
    for word in finding.split():
        if any(c.isdigit() for c in word) or (word[:1].isupper() and word.lower() not in {'the', 'most', 'move', 'send', 'run', 'b2b', 'idle', 'a', 'native', 'refinancing'}):
            return word.strip(';.,')
    return finding.split()[0]


def report(title, finding):
    return (f'# {title}\n\n{FILLER * 2}\n\n## Finding\n\n{finding}. That is the main thing to act on.\n\n'
            f'## Next steps\n\n{FILLER}\n')


def seed(folder):
    folder = Path(folder)
    space = folder / 'workspace'
    (space / 'memory/assistant').mkdir(parents=True)
    store = machine_main.Store(folder / 'events.sqlite')
    events = {a['id']: [] for a in ACCOUNTS}
    for n, (area, earlier, finding, later) in enumerate(CASES):
        account = 'work' if area == 'work' else 'home'
        events[account].append({'account_id': account, 'source_id': f'e{n}', 'kind': 'gmail.message', 'occurred_at': AT,
                                'title': earlier, 'body': f'Can you look into this? {earlier}.', 'metadata': {}, 'deleted': False})
        events[account].append({'account_id': account, 'source_id': f'l{n}', 'kind': 'gmail.message', 'occurred_at': AT,
                                'title': later, 'body': f'{later}, please.', 'metadata': {}, 'deleted': False})
    for n, (area, later) in enumerate(UNRELATED):
        account = 'work' if area == 'work' else 'home'
        events[account].append({'account_id': account, 'source_id': f'u{n}', 'kind': 'gmail.message', 'occurred_at': AT,
                                'title': later, 'body': f'{later}, please.', 'metadata': {}, 'deleted': False})
    for account, rows in events.items():
        store.commit_page(account, {}, rows)
    with store.connect() as db:
        ids = {r[0]: r[1] for r in db.execute('SELECT source_id,id FROM events')}
    # each to-do through Store.suggest, as a review makes it; an earlier one links its result and a draft it also left
    for n, (area, earlier, finding, later) in enumerate(CASES):
        name = f'26120{n % 10}-result-{n}.md'
        (space / 'memory/assistant' / name).write_text(report(earlier, finding), encoding='utf-8')
        (space / 'memory/assistant' / f'draft-{n}.md').write_text(f'Hi, a draft reply about {earlier}. ' * 8, encoding='utf-8')
        saved = f'[r](memory/assistant/{name}) [d](memory/assistant/draft-{n}.md)'
        store.suggest(f'old{n}', earlier, saved, [ids[f'e{n}']], suggestion_id=f'old{n}')
        store.suggest(f'new{n}', later, 'I can do this.', [ids[f'l{n}']], suggestion_id=f'new{n}')
        # as the run saves its result (prepare_action): the files its saved body links are its own
        store.keep_result_files(f'old{n}', f'job{n}', 'saved', {'accounts': ACCOUNTS}, (saved,), workspace=space)
    for n, (area, later) in enumerate(UNRELATED):
        store.suggest(f'un{n}', later, 'I can do this.', [ids[f'u{n}']], suggestion_id=f'un{n}')
    app = object.__new__(machine_main.App)
    app.config, app.store = {'accounts': ACCOUNTS}, store
    return app


def run(split):
    def wanted(n):
        if split in ('all', 'fresh'):
            return split == 'all' or n >= FRESH_FROM
        return n < FRESH_FROM and (n % 3 == 0) == (split == 'dev')
    picked = [(n, c) for n, c in enumerate(CASES) if wanted(n)]
    with tempfile.TemporaryDirectory() as folder:
        app = seed(folder)
        rows, times = [], []
        for n, (area, earlier, finding, later) in picked:
            started = time.perf_counter()
            block = recall.recall(app, 'preparation', {'todo': f'new{n}'}).text('results', result_search.prep_room('', PREP_NOTES_CHARS))
            times.append((time.perf_counter() - started) * 1000)
            about = {'question': later, 'area': area, 'accounts': ['work', 'home'], 'subjects': [], 'days': None, 'keep': lambda r: r}
            asked = ask_memory.results(app, about, ask_memory.MEMORY_CHARS)
            lines = [x for x in block.splitlines() if x.startswith('- result ')]
            word = answer_word(finding)
            rows.append({'case': n, 'hit': word in block, 'first': bool(lines) and earlier[:60] in lines[0], 'draft': 'draft reply' in block,
                         'other_area': any(CASES[m][0] != area and CASES[m][1][:60] in block for m in range(len(CASES))),
                         'chars': len(block), 'ask_hit': word in asked, 'ask_chars': len(asked)})
        empty = []
        for n, (area, later) in enumerate(UNRELATED):
            if split != 'all' and (n >= UNRELATED_FRESH) != (split == 'fresh'):
                continue
            empty.append(recall.recall(app, 'preparation', {'todo': f'un{n}'}).text('results', result_search.prep_room('', PREP_NOTES_CHARS)))
    count = len(rows)
    pct = lambda key: round(100 * sum(r[key] for r in rows) / count)
    return {'split': split, 'cases': count, 'found_in_prep': pct('hit'), 'right_result_first': pct('first'), 'drafts_shown': pct('draft'),
            'other_area_shown': pct('other_area'), 'found_in_ask': pct('ask_hit'),
            'prep_tokens_before': 0, 'prep_tokens_after_mean': round(statistics.mean(r['chars'] for r in rows) / 4),
            'prep_tokens_after_max': round(max(r['chars'] for r in rows) / 4),
            'ask_tokens_after_mean': round(statistics.mean(r['ask_chars'] for r in rows) / 4),
            'notes_room_tokens': round(result_search.prep_room('', PREP_NOTES_CHARS) / 4),
            'unrelated_with_a_block': f"{sum(bool(e) for e in empty)}/{len(empty)}",
            'median_ms': round(statistics.median(times))}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--split', default='heldout', choices=('heldout', 'dev', 'fresh', 'all'))
    parser.add_argument('--out')
    args = parser.parse_args()
    out = run(args.split)
    print(json.dumps(out, indent=1))
    if args.out:
        Path(args.out).write_text(json.dumps(out, indent=1) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
