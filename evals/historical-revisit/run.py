"""What changed? (machine/routines/what_changed.py): does the weekly pass surface the planted matters, and nothing from the traps?
A made-up Machine (cases.json), a real model, graded in code against the key. Nothing is sent; a throwaway store.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/historical-revisit/run.py --model <model> [--runs 2] [--cap 400000]

Per run: a fresh store with the mail (older mail as history, the past week live, plus everyday filler), the pass as it
ships (App.opportunity_pass with revisit), then every to-do it made is dismissed, two more updates on the same matters
arrive and the pass runs again a week later: nothing may come back. The baseline on main has no such pass (0 found)."""
import argparse
import datetime as dt
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
import timeutil  # noqa: E402
from machine.store import first_look  # noqa: E402
NOW = dt.datetime(2026, 11, 9, 18, tzinfo=dt.timezone.utc)
FILLER = [  # everyday mail around the cases, so matching works as in a real mailbox
    ('w', 'Team standup notes', 'Standup: onboarding emails tested, dashboard bug fixed, demo for the bank on Thursday.'),
    ('w', 'Lunch order', 'Ordering sandwiches for the team lunch on Friday, reply with your choice by noon.'),
    ('w', 'Invoice 2041', 'Please find invoice 2041 for October hosting attached, payable within 30 days.'),
    ('w', 'Candidate for support role', 'Sharing the CV of a candidate for the support role, available from January.'),
    ('w', 'Conference booth', 'The booth at the retail tech conference is confirmed, we need the banner by the 1st.'),
    ('w', 'Password reset policy', 'Reminder to rotate shared passwords for the social media accounts this month.'),
    ('w', 'Customer call notes', 'Call with the bakery chain: they want weekly reports by store and a training session.'),
    ('w', 'Bug report from a customer', 'The export to CSV drops the last column when the report has more than 30 columns.'),
    ('w', 'Office plants', 'The plant service comes on Wednesday mornings from now on.'),
    ('w', 'Quarterly planning', 'Agenda for quarterly planning: pricing page, hiring, onboarding funnel, partner program.'),
    ('w', 'Hosting costs', 'Hosting costs went down 8% after the database resize, details in the sheet.'),
    ('w', 'Partner program', 'Two agencies asked about reselling, should we set up a partner discount?'),
    ('p', 'Football practice', 'Practice moves to the indoor hall for the winter, Tuesdays at 5.'),
    ('p', 'Book club', 'Next book club is at my place, we are reading the lighthouse novel.'),
    ('p', 'Car service', 'Your car is due for its yearly service, book a slot online.'),
    ('p', 'Birthday dinner', 'Booking a table for mum\'s birthday dinner, Saturday at 7 works?'),
    ('p', 'Gym membership', 'Your gym membership renews next month at the same rate.'),
    ('p', 'Holiday photos', 'Here are the photos from the beach week, the sunset ones came out great.'),
    ('p', 'School newsletter question', 'Does anyone have the list of things the kids need for the museum trip?'),
    ('p', 'Garden', 'The hedge trimming is planned for next Saturday morning.'),
]


def ask(base, key, model, effort, prompt, spent, cap):
    if spent[0] + spent[1] + len(prompt) // 3 > cap:
        raise SystemExit(f'token cap {cap} reached: {spent}')
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 8000}
    for attempt in range(6):
        try:
            request = urllib.request.Request(base + '/responses', json.dumps(body).encode(), {'Authorization': key, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=240) as r:
                reply = json.load(r)
            used = reply.get('usage') or {}
            spent[0] += used.get('input_tokens', 0)
            spent[1] += used.get('output_tokens', 0)
            return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
        except (urllib.error.URLError, OSError, ValueError):
            if attempt == 5:
                raise
            time.sleep(2 ** attempt)


class Machine:
    def __init__(self, case, path, main, timeutil):
        self.case, self.timeutil = case, timeutil
        self.accounts = case['accounts']
        self.store = main.Store(path)
        self.store.accounts = self.accounts
        self.app = object.__new__(main.App)
        self.app.store, self.app.config, self.app.fleet = self.store, {'accounts': self.accounts, 'owner_name': case['owner']['name']}, None
        self.ids = {}

    def own(self, account):
        return next(a['email'] for a in self.accounts if a['id'] == account)

    def add(self, m, current):
        when = current - dt.timedelta(days=m['day'], hours=1)
        kind = m.get('kind', 'gmail.message')
        if kind == 'gmail.message':
            sender = f"{m['from'][0]} <{m['from'][1]}>"
            sent = m['from'][1] == self.own(m['account'])
            to = f"{m['to'][0]} <{m['to'][1]}>" if m.get('to') else f"{self.case['owner']['name']} <{self.own(m['account'])}>"
            meta = {'from': sender, 'to': to, 'thread_id': m['thread'], 'labels': ['SENT'] if sent else ['INBOX']}
        elif kind == 'slack.message':  # from[1]: the member id, named in identity_names as Slack's users.info would
            sent = m['from'][1] == self.own(m['account'])
            meta = {'channel_id': m['thread'], 'channel_name': m.get('channel', 'general'), 'user_id': m['from'][1],
                    'message_ts': f"{when.timestamp():.6f}"}
        else:  # a WhatsApp chat with one person
            sent = m['from'][1] == self.own(m['account'])
            meta = {'chat_id': m['thread'], 'chat_name': (m.get('to') or m['from'])[0], 'from': m['from'][0], 'sender_display': m['from'][0],
                    'from_me': sent, 'message_id': m['key'], 'display_text': False}
        if m.get('bulk'):
            meta['list_unsubscribe'] = '<mailto:unsubscribe@list.example>'
        self.store.commit_page(m['account'], {}, [{'account_id': m['account'], 'source_id': m['key'], 'kind': kind, 'deleted': False,
                                                  'occurred_at': when.isoformat(), 'title': m['subject'], 'body': m['body'], 'metadata': meta}],
                               history=m['day'] > 7)
        with self.store.connect() as db:
            self.ids[m['key']] = db.execute('SELECT id FROM events WHERE source_id=?', (m['key'],)).fetchone()[0]

    def load(self):
        for n, (account, subject, body) in enumerate(FILLER):
            for copy, day in enumerate((3 + n % 5, 90 + 11 * n)):
                self.add({'key': f'f{n}-{copy}', 'account': account, 'thread': f'filler{n}-{copy}', 'day': day, 'subject': subject, 'body': body,
                          'from': [f'Contact {n}', f'contact{n}@org{n}.example']}, NOW)
        for m in self.case['messages']:
            self.add(m, NOW)
        with self.store.connect() as db:
            from machine.graph import core as graph
            graph.ensure(db)
            db.executemany('INSERT OR REPLACE INTO identity_names(identifier,name,checked_at) VALUES(?,?,?)',
                           [('slack:' + i, n, NOW.isoformat()) for i, n in self.case.get('slack_names', {}).items()])
            for a in self.accounts:  # each connection's first import is in, as the sync marks it
                first_look.note_first_import(db, a['id'], {'mode': 'incremental'})
            db.commit()

    def run(self, current, turn):
        from machine.routines import opportunities
        self.timeutil.pin(current)
        self.app.opportunity_model = lambda config, text: turn(text)
        with self.store.connect() as db:
            before = {r[0] for r in db.execute('SELECT id FROM suggestions')}
            run_id = opportunities.begin(db)
            db.commit()
        titles, error = self.app.opportunity_pass(run_id, current, revisit=True)
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT id,title,body,event_ids FROM suggestions')]
        return [r for r in rows if r['id'] not in before], error


def grade(case, ids, rows):
    """Each to-do: a planted matter (both its messages cited), a trap (cites a trap's message), or false."""
    key_of = {v: k for k, v in ids.items()}
    out = []
    for r in rows:
        keys = {key_of.get(e, f'E{e}') for e in json.loads(r['event_ids'])}
        hit = next((p['id'] for p in case['planted'] if p['old'] in keys and keys & {p['new'], *p.get('also', ())}), None)
        trap = next((t['id'] for t in case['traps'] if keys & set(t['keys'])), None)
        out.append({'label': 'match' if hit else 'trap' if trap else 'false', 'of': hit or trap, 'title': r['title'],
                    'sources': sorted(keys), 'body': r['body']})
    return out


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--effort', default='low')
    p.add_argument('--runs', type=int, default=2)
    p.add_argument('--cap', type=int, default=400000)
    p.add_argument('--out')
    a = p.parse_args()
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    import machine.main as main_module
    from machine.routines import opportunities
    case = json.loads((HERE / 'cases.json').read_text())
    spent, results = [0, 0], []
    for n in range(a.runs):
        with tempfile.TemporaryDirectory() as temp:
            timeutil.pin(NOW)
            m = Machine(case, Path(temp) / 'r.sqlite', main_module, timeutil)
            m.load()
            calls = []

            talk = []

            def turn(text):
                calls.append(len(text))
                answer = ask(base, key, a.model, a.effort, text, spent, a.cap)
                talk.append({'prompt': text, 'answer': answer})
                return answer
            m.app.opportunity_dropped = dropped = {}
            first, error = m.run(NOW, turn)
            graded = grade(case, m.ids, first)
            first_calls = len(calls)
            for n_made, row in enumerate(first):  # Not needed on every to-do it made
                m.store.decide(row['id'], 'reject', '', f'eval-{n}-{n_made}', 'dashboard')
            later = NOW + dt.timedelta(days=7)
            for d in case['after_dismissal']:
                m.add(d, later)
            again, error2 = m.run(later, turn)
            back = grade(case, m.ids, again)
            results.append({'run': n + 1, 'error': error or error2, 'calls': first_calls, 'calls_after': len(calls) - first_calls,
                            'longest_prompt_chars': max(calls or [0]), 'dropped': dropped, 'talk': talk, 'first': graded, 'after_dismissal': back})
            timeutil.pin(None)
    found = [{g['of'] for g in r['first'] if g['label'] == 'match'} for r in results]
    bad = [[g for g in r['first'] if g['label'] != 'match'] for r in results]
    summary = {'model': a.model, 'effort': a.effort, 'runs': a.runs, 'planted': len(case['planted']), 'traps': len(case['traps']),
               'found_per_run': [len(f) for f in found], 'false_or_trap_per_run': [len(b) for b in bad],
               'found_across_channels_per_run': [sum(1 for i in f if 'channels' in next(p for p in case['planted'] if p['id'] == i)) for f in found],
               'came_back_after_dismissal': [sum(1 for g in r['after_dismissal'] if g['of'] in f) for r, f in zip(results, found)],
               'new_in_week_two': [sum(1 for g in r['after_dismissal'] if g['label'] == 'match' and g['of'] not in f) for r, f in zip(results, found)],
               'false_or_trap_week_two': [sum(1 for g in r['after_dismissal'] if g['label'] != 'match') for r in results],
               'calls_per_run': [r['calls'] for r in results], 'tokens_in_out': spent, 'cap_per_week': opportunities.CAP}
    print(json.dumps(summary, indent=1))
    for r in results:
        for g in r['first'] + r['after_dismissal']:
            print(r['run'], g['label'], g['of'], g['title'])
    if a.out:
        Path(a.out).write_text(json.dumps({'summary': summary, 'results': results}, indent=1))


if __name__ == '__main__':
    main()
