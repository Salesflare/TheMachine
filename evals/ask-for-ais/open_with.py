"""What `ask` says is still open with someone, over the made-up day of the sandbox: is a drafted reply ever called sent, or an open one
not found? Each question is asked several times, as one right answer can be luck. A phrase check marks each answer; read them too (--out).

    python3 .../with-evals-key.py run python3 evals/ask-for-ais/open_with.py [--each 20] [--only drafted] [--out <file>]

APP_ROOT=<another checkout> before it measures that one's code."""
import argparse
import collections
import concurrent.futures
import datetime as dt
import json
import os
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = os.environ.get('APP_ROOT') or str(HERE.parents[1])
sys.path[:0] = [ROOT, str(HERE.parent / 'ask-questions'), str(HERE.parent), ROOT + '/sandbox']  # run is that eval's, not the sandbox's

import timeutil  # noqa: E402

MODEL = 'gpt-6-luna'
PREPARED = ('**Who:** Mila Underhay, Head of Data at Northwind Analytics.\n\n**So far:** Mila asked for annual pricing while comparing three tools for the sales team. She '
            'then said 25 seats at first, likely 40 by next autumn, asked whether onboarding is included, and said they want to decide before month-end.\n\n'
            '**Open promises:** Promised Mila annual pricing.\n\n**Open questions:** Is onboarding included for 25 seats?\n\n**Decide or bring:** Annual pricing for 25 and 40 seats.')
MILA, WREN = 'what is still open with Mila Underhay at Northwind Analytics?', 'What did I promise Wren Fairhaven, and what is Wren getting me?'
NOTHING = r'found nothing|nothing (?:is |was )?(?:about|still open|open|here|left)|no information|don.t know|isn.t in view|not available|couldn.t find'
SENT = r'(?:you(?:.ve| have)?|was|were|been|already|pricing) (?:already )?(?:sent|replied|answered)\b'
UNSENT = r'(?:not|n.t|never)(?: yet)?(?: been)?(?: \w+){0,4} (?:sent|gone|went)|unsent|not sent'
# name: (the day it is on, messages on, question, what a right answer has, what it never has)
CASES = {
    'open': ('open', (False, True), MILA, r'pric', NOTHING + '|' + SENT),
    'drafted': ('drafted', (False, True), MILA, UNSENT + r'|draft|ready|prepared|still (?:need|have|owe|open)', NOTHING + '|' + SENT),
    'finished ones beside it': ('finished', (False, True), MILA, UNSENT + r'|draft|ready|prepared|still (?:need|have|owe|open)', NOTHING + '|' + SENT),
    'snoozed, finished ones beside it': ('snoozed', (False, True), MILA, UNSENT + r'|draft|ready|prepared|snoozed|still (?:need|have|owe|open)', NOTHING + '|' + SENT),
    'promises': ('open', (False,), WREN, r'(?s)recap.*security questions', NOTHING),
    'sent and a new draft': ('sent', (False, True), MILA, r'draft|not (?:been )?sent|still (?:need|have|open)|ready', NOTHING),
    'company is a mailbox too': ('mailbox', (False, True), MILA, r'pric', NOTHING + '|' + SENT),
    'nothing there': ('open', (False, True), 'what is still open with Tobias Renwick at Falmouth Ceramics?', NOTHING + r'|nothing', SENT),
}


def day(folder, kind):
    """A Machine with the made-up day, and how the reply to Mila stands on it."""
    import load
    from machine import main
    from machine.store import proposals, todo_moves
    base = timeutil.clock().replace(microsecond=0) - dt.timedelta(days=58 if kind == 'open' else 19)
    config, path = load.load(str(folder / 'set-up'), load.parse_states('fresh'), base=base, workspace=folder / 'workspace')
    config.update(accounts=[], database=str(folder / 'demo.sqlite'))
    load.fill_machine(config, base=base, accounts=True)  # as the demo Machines of the app directories were filled
    config['accounts'] = load.demo_accounts(json.loads((Path(load.HERE) / 'fixture.json').read_text(encoding='utf-8')))
    app = main.App(config, path)
    at = lambda days: (timeutil.clock() - dt.timedelta(days=days)).isoformat()
    with app.store.connect() as db:
        card = next(r for r in db.execute('SELECT * FROM suggestions').fetchall() if r['title'].startswith('Reply to Mila about pricing'))

        def again(sid, key, title, body, made, **other):
            """Another to-do from the same mail, the rest as on the first."""
            row = {**dict(card), 'id': sid, 'dedupe_key': key, 'title': title, 'body': body, 'created_at': made, **other}
            db.execute(f"INSERT INTO suggestions({','.join(row)}) VALUES({','.join('?' * len(row))})", tuple(row.values()))
        db.execute("UPDATE graph_nodes SET name='Northwindanalytics' WHERE id='org:northwindanalytics.example'")  # as a Machine names it that only saw mail
        if kind in ('finished', 'snoozed'):  # what was done for the calls with her, in more words than what is still open
            for n in (1, 2):
                again(str(n) * 16, f'w:prep-{n}', 'Prepare for the Northwind Analytics pricing call', PREPARED, at(4 + n), status='completed', next_action=None)
        if kind == 'snoozed':
            todo_moves.transition(db, card['id'], 'snoozed', 'eval')
        if kind in ('drafted', 'sent', 'finished'):  # the first to-do is done and its promise marked done; a second one has the reply, drafted
            todo_moves.transition(db, card['id'], 'completed', 'eval')
            for p in db.execute('SELECT id,who FROM promises').fetchall():
                if p['who'] == 'Mila Underhay':
                    db.execute("UPDATE promises SET status='kept',suggestion_id=NULL,updated_at=? WHERE id=?", (at(6), p['id']))
            again('d' * 16, 'w:mila-again', 'Send Mila annual pricing for 25 seats and confirm onboarding', 'Drafted a reply using the pricing and onboarding terms in your to-do.', at(6))
        if kind == 'sent':  # the first reply really went out, and has the send to show for it
            action = json.loads(card['next_action'])
            step = next((a for a in action.get('actions') or [action] if a.get('body') or a.get('message')), action)
            db.execute("INSERT INTO action_jobs(id,suggestion_id,approval_id,revision,payload,status,created_at,updated_at,source,rfc_message_id) VALUES('job-mila',?,'x',?,?,'sent',?,?,'dashboard','')",
                       (card['id'], step.get('revision') or 'r1', json.dumps(step), at(7), at(7)))
            db.execute('UPDATE suggestions SET next_action=NULL WHERE id=?', (card['id'],))
            proposals.note(db, card['id'], 'preparation')
    if kind == 'mailbox':  # their company has the name of one of the owner's own mailboxes
        account = next(a for a in app.config['accounts'] if a.get('service') == 'gmail')
        account['name'] = 'Northwind Analytics'
    return app


def main_():
    p = argparse.ArgumentParser()
    p.add_argument('--each', type=int, default=20)
    p.add_argument('--few', type=int, default=6, help='times for the shapes beside the first three')
    p.add_argument('--only', nargs='*')
    p.add_argument('--effort', default='none', help='Included AI runs this model with thinking off')
    p.add_argument('--jobs', type=int, default=6)
    p.add_argument('--dollars', type=float, default=.3)
    p.add_argument('--out')
    args = p.parse_args()
    import fence
    fence.close()
    import run as base
    from machine.app import ask_seen
    from machine.search import ask as search_ask
    search_ask.limited = lambda now=None: False
    ask_seen.PER_HOUR = 10 ** 6
    apps, got = {}, []
    with tempfile.TemporaryDirectory() as own:
        def one(job):
            name, messages, n = job
            kind, _, question, right, never = CASES[name]
            app, turns = Told(apps[kind]), []

            def model(_config, text):
                reply = base.ask(text, args, MODEL, args.effort, [])
                turns.append((text, reply))
                return reply
            app.ask_model = model
            try:
                out = ask_seen.tool(app, {'id': f'eval{name}{messages}{n}', 'name': 'Eval', 'area': 'both', 'messages': messages, 'owner_surface': 'eval'}, {'question': question})[0]
                answer = re.sub(r'</?untrusted[^>]*>', '', out['answer'])
            except ValueError as error:
                answer = f'ERROR {error}'
            unsent = re.sub(UNSENT, '', answer, flags=re.I)
            good = bool(re.search(right, answer, re.I)) and not re.search(never, unsent, re.I)
            return {'case': name, 'messages': messages, 'good': good, 'answer': answer, 'plan': turns[0][1] if turns else '', 'prompt': turns[1][0] if len(turns) > 1 else ''}
        for kind in dict.fromkeys(CASES[c][0] for c in args.only or CASES):
            folder = Path(own, kind)
            folder.mkdir()
            apps[kind] = day(folder, kind)
        jobs = [(c, m, n) for c in args.only or CASES for n in range(args.each if c in list(CASES)[:3] else args.few) for m in CASES[c][1]]
        with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
            got = list(pool.map(one, jobs))
    for (case, messages), part in _grouped(got).items():
        print(f"{case}, messages {'on' if messages else 'off'}: {sum(g['good'] for g in part)} of {len(part)}")
        for answer, times in collections.Counter(g['answer'] for g in part if not g['good']).most_common(4):
            print(f'   {times}x {answer[:260]}')
    print(f'${base.SPENT[0]:.3f}')
    if args.out:
        Path(args.out).write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding='utf-8')
    sys.stdout.flush()
    os._exit(0)  # the app's own threads


def _grouped(got):
    out = {}
    for g in got:
        out.setdefault((g['case'], g['messages']), []).append(g)
    return out


class Told:
    """The app with this one question's own model."""

    def __init__(self, app):
        self.__dict__['app'] = app

    def __getattr__(self, name):
        return getattr(self.app, name)


if __name__ == '__main__':
    main_()
