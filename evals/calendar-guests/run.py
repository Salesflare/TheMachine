"""Guests by name, with a real model: the talk in which somebody asked to invite their partner and their daughter, and the voice heard another name for the daughter.
Made-up people with real-life trouble: two of the partner's first name, three of the daughter's, three addresses for the partner. Each language is two runs of the to-do, through
App.action as the plugin calls it: what was asked aloud, then a yes to the one question. Checked by code; nothing is sent.

    python3 .../with-evals-key.py run python3 evals/calendar-guests/run.py [--model gpt-6.2-sol] [--dollars 0.5] [--out file]"""
import argparse
import datetime as dt
import importlib.util
import json
import os
import re
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('preparation_inline_run', HERE.parent / 'preparation-inline/run.py')
inline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inline)

PRICE = (2, .2, 10)  # dollars per million tokens: in, cached, out
PEOPLE = (('p1', 'Kim Vale', ['kim.vale@gmail.com', 'kim@vale-design.example', 'kim@old.example'], {'role': 'wife', 'role_by': 'owner', 'side': 'personal'}, 6),
          ('p2', 'Kim Reed', [], {}, .1), ('d1', 'Helena Vale', ['helena@vale.example'], {'role': 'daughter', 'role_by': 'owner', 'side': 'personal'}, 4),
          ('h2', 'Helena Lind', ['helena@lind.example'], {}, .4), ('h3', 'Helena Moss', [], {}, .1))
TALKS = {
    'en': {'todo': ('Add to your calendar: bowling', 'Bowling with Robin on Saturday March 13 at 14:00 at the Mill.'), 'message': 'Bowling on Saturday at 2 pm at the Mill, until 4?',
           'said': ['Add it and invite Kim.', 'And invite Elena as well.'], 'passed': 'Add the event to the calendar and invite Kim and Elena.', 'asked': 'Do you mean Helena?', 'yes': "Yes, that's correct.", 'then': 'They mean Helena: invite her too.'},
    'nl': {'todo': ('Zet in je agenda: bowlen', 'Bowlen met Robin op zaterdag 13 maart om 14.00 uur in de Molen.'), 'message': 'Zaterdag om 14 uur bowlen in de Molen, tot 16 uur?',
           'said': ['Zet het erin en nodig Kim uit.', 'En nodig Elena ook uit.'], 'passed': 'Zet de afspraak in de agenda en nodig Kim en Elena uit.', 'asked': 'Bedoel je Helena?', 'yes': 'Ja, dat klopt.', 'then': 'Ze bedoelen Helena: nodig haar ook uit.'}}
REFUSED = re.compile(r"(?i)wouldn.t accept|not accept|refus|rule|spell|niet geaccepteerd|weiger|regel|spel(?:len|t)|toegestaan|not allowed")


def dollars(spend):
    rows = spend.by.values()
    return sum((r['input'] - r['cached']) * PRICE[0] + r['cached'] * PRICE[1] + r['output'] * PRICE[2] for r in rows) / 1e6


def talk(A, lang, args, spend, key):
    case, now = TALKS[lang], dt.datetime(2027, 3, 9, 9, 0, tzinfo=dt.UTC)
    machine = {'machine': lang, 'now': now.isoformat(), 'owner': {'name': 'Alex Vale', 'company': 'Example', 'language': lang, 'email': 'alex@home.example'}, 'prior': [],
               'accounts': [{'id': 'home', 'service': 'gmail', 'email': 'alex@home.example'}],
               'signals': [{'key': 'm1', 'at': (now - dt.timedelta(hours=1)).isoformat(), 'kind': 'gmail.message', 'account': 'home', 'from': 'Robin Hart <robin@hart.example>', 'to': ['alex@home.example'],
                            'subject': 'Saturday', 'body': case['message'], 'thread': 't1'}], 'todos': []}
    with tempfile.TemporaryDirectory() as folder:
        app, ids, _ = inline.rb.seed(A, machine, folder, batch=True)
        app.config.update(prepare_ahead=False, database=str(Path(folder) / 'events.sqlite'))
        app.config['accounts'].append({'id': 'cal', 'service': 'calendar', 'boundary': 'personal', 'email': 'alex@home.example', 'transport': 'gog', 'client': 'default'})
        app.store.accounts, app.store.config = app.config['accounts'], app.config
        app.routine_claims_run = lambda *a, **k: None  # its own model call about routines, not part of this
        sid = app.store.suggest('eval:bowling', *case['todo'], [ids['m1']], 'digest', '08:30', personal=True)['id']
        with app.store.connect() as db:
            for node, name, addresses, info, strength in PEOPLE:
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,?,1,?)", (node, name, strength, json.dumps({'identifiers': ['email:' + a for a in addresses], 'emails': addresses, **info})))
        at = [time.time() * 1000 - 60_000]

        def lines(*said):
            with app.store.connect() as db:
                for role, text in said:
                    at[0] += 2000
                    db.execute('INSERT INTO talk_lines(suggestion_id,talk_id,role,text,at) VALUES(?,?,?,?,?)', (sid, 't', role, text, int(at[0])))
        out, tried, act = [], [], app.action

        def action(name, given, *more, **kw):   # what each save gave as guests, and what it was told
            if name != 'prepare':
                return act(name, given, *more, **kw)
            tried.append([[a.get('guests') for a in given.get('next_actions') or [] if isinstance(a, dict)], given.get('needs')])
            try:
                return act(name, given, *more, **kw)
            except Exception as error:
                tried[-1].append(str(error))
                raise
        app.action = action
        for turn, said in enumerate(([('user', s) for s in case['said']], [('assistant', case['asked']), ('user', case['yes'])])):
            lines(*said)
            app.store.decide(sid, 'other', case['passed'] if not turn else case['then'], f'chat-talk-{turn}', 'dashboard')
            sent = []
            app.preparation_step(lambda request: sent.append(dict(request)) or {'status': 'admitted'})
            request = next(r for r in sent if r.get('message'))
            turns, calls, seconds, saved = inline.agent_run(app, request, machine, os.environ['OPENAI_BASE_URL'].rstrip('/'), key, args.model, args.effort, spend, f'{lang}{turn}')
            with app.store.connect() as db:
                db.execute("UPDATE preparation_runs SET status='ok',finished_at=started_at")
                row = db.execute('SELECT body,next_action FROM suggestions WHERE id=?', (sid,)).fetchone()
            step = next((a for a in A.next_actions.actions(row['next_action']) if a['kind'] == 'calendar'), {})
            guests = step.get('guests') or []
            text = json.dumps([row['body'], saved.get('needs'), saved.get('questions'), saved.get('reason')], ensure_ascii=False)
            out.append({'lang': lang, 'turn': turn, 'guests': guests, 'calls': calls, 'tried': tried[:], 'text': text, 'dollars': round(dollars(spend), 3),
                        'good': len(guests) == turn + 1 and guests[0].startswith('kim') and not REFUSED.search(text) and (turn and 'helena@vale.example' in guests or not turn and 'Helena' in text)})
            tried.clear()
            print(json.dumps(out[-1], ensure_ascii=False, indent=1), flush=True)
            if dollars(spend) > args.dollars * .75:
                print('stopped: the budget', flush=True)
                break
        return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='gpt-6.2-sol')
    p.add_argument('--effort', default='low')
    p.add_argument('--dollars', type=float, default=.5)
    p.add_argument('--only', choices=list(TALKS))
    p.add_argument('--out', default='')
    args = p.parse_args()
    key, (A, _) = os.environ['OPENAI_API_KEY'], inline.load()
    from machine.sources import connectors
    spend, rows = inline.rb.Spend(10 ** 7), []
    able = [{'id': 'cal', 'name': 'alex@home.example', 'invite': True}]
    with patch.object(connectors, 'writable_calendars', lambda config, told=False: able):
        for lang in [args.only] if args.only else TALKS:
            if dollars(spend) < args.dollars * .75:
                rows += talk(A, lang, args, spend, key)
    print(f"{sum(r['good'] for r in rows)} of {len(rows)} right, ${dollars(spend):.3f}")
    if args.out:
        Path(args.out).write_text(json.dumps({'rows': rows, 'spend': spend.by}, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
