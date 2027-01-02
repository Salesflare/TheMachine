"""A booking that changed, from the mail to the lines of its to-do (machine/app/consequences.py), on made-up Machines. See README.md.

    python3 evals/what-follows/run.py --free                                         # code alone, no model
    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/what-follows/run.py --model gpt-5.6-luna"""
import argparse
import collections
import concurrent.futures
import contextlib
import datetime as dt
import json
import os
import re
import sys
import tempfile
import threading
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[1]), str(HERE.parent), str(HERE.parents[1] / 'tests')]
import fence  # noqa: E402
import timeutil  # noqa: E402

CONFIG = {'consequences': True, 'accounts': [
    {'id': 'home', 'email': 'sam@home.example', 'service': 'gmail', 'boundary': 'personal'}, {'id': 'homecal', 'email': 'sam@home.example', 'service': 'calendar', 'boundary': 'personal'},
    {'id': 'work', 'email': 'sam@harbor.example', 'service': 'gmail', 'boundary': 'work:Harbor'}, {'id': 'workcal', 'email': 'sam@harbor.example', 'service': 'calendar', 'boundary': 'work:Harbor'}]}
READER = os.environ.get('READER')  # the small model that reads for what is only said, when it isn't --model
LOCK = threading.Lock()  # the clock is the process's own


def utc(at):
    return at + ':00+00:00'


def fill(store, rows, keep, on=None):
    from machine.routines.consequences import utc as moment
    made = {}
    for n, r in enumerate(rows):
        account, at = r.get('account') or 'home', utc(r['at'])
        mine = next(a['email'] for a in CONFIG['accounts'] if a['id'] == account)
        event = {'account_id': account, 'source_id': r.get('event') or f'm{n}', 'deleted': False, 'title': r['title'], 'body': r.get('body') or ''}
        if r.get('event'):
            off, by = r.get('status') == 'cancelled', r.get('by') or mine
            made.setdefault(r['event'], at)
            event |= {'kind': 'calendar.event', 'occurred_at': moment(r['start']).isoformat(), 'deleted': off, 'metadata': {
                'created': made[r['event']], 'start': {'dateTime': r['start']}, 'end': {'dateTime': r['end']}, 'end_at': moment(r['end']).isoformat(), 'all_day': False, 'status': r.get('status') or 'confirmed', 'ical_uid': r['event'] + '@x',
                **({'location': r['location']} if r.get('location') else {}), 'organizer': {'email': by, **({'self': True} if by == mine else {})}, 'attendees': [{'email': mine, 'self': True, 'responseStatus': 'accepted'}, *({'email': g.rpartition('<')[2].rstrip('>'), **({'displayName': g.split(' <')[0]} if '<' in g else {}), 'responseStatus': 'accepted'} for g in r['guests'])]}}
        elif r.get('doc'):
            event |= {'kind': 'docs.page', 'occurred_at': at, 'metadata': {}}
        else:
            event |= {'kind': 'gmail.message', 'occurred_at': at, 'metadata': {
                'from': f'Sam <{mine}>' if r.get('out') else r['from'], 'to': r.get('out') or mine, 'labels': ['SENT'] if r.get('out') else ['INBOX'], 'thread_id': r.get('thread') or f't{n}'}}
        with pinned_at(timeutil, dt.datetime.fromisoformat(at)):  # a calendar keeps when it read each time
            store.commit_page(account, {'cursor': at}, [event])
        with store.connect() as db:
            event_id = db.execute('SELECT id FROM events WHERE source_id=? AND account_id=?', (event['source_id'], account)).fetchone()[0]
            if r.get('books'):
                keep(db, event_id, account, at, r['books'])
            if on and not r.get('event'):  # the project this case is about, as the Graph has it
                db.execute("INSERT OR IGNORE INTO graph_nodes(id,kind,name,info,strength,signals) VALUES('project:1','project',?,'{}',1,1)", (on,))
                db.execute("INSERT OR IGNORE INTO graph_events(node_id,event_id,at) VALUES('project:1',?,?)", (event_id, at))
            if p := r.get('promise'):
                db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) VALUES(?,?,?,?,?,?,?,'open',?,?)",
                           (p['direction'], p['who'], p['what'], p['due'], p['due'], event_id, account, at, at))


def ask(text, model, used, schema=None):
    body = {'model': model, 'input': text, 'reasoning': {'effort': 'low'}, 'max_output_tokens': 6000, 'store': False}
    if schema:
        body['input'] += '\n\nANSWER, in JSON Schema:\n' + json.dumps(schema)
    request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                     {'Content-Type': 'application/json', 'Authorization': os.environ['OPENAI_API_KEY']})
    with urllib.request.urlopen(request, timeout=180) as reply:
        said = json.load(reply)
    with LOCK:
        used.update({k: said['usage'][k] for k in ('input_tokens', 'output_tokens')})
    text = ''.join(c.get('text', '') for o in said['output'] if o['type'] == 'message' for c in o['content'])
    return re.sub(r',(\s*[}\]])', r'\1', text[text.index('{'):text.rindex('}') + 1])  # the app's own call has the schema enforced, this one doesn't


def one(case, model, used):
    """What became of a case: {'end', 'title', 'lead', 'lines', 'asked', 'raw'}."""
    import machine.main as machine_main
    from machine import locale_prefs, steps_apart
    from machine.knowledge import trip_notes
    from machine.routines import consequences
    from machine.store import matters
    with tempfile.TemporaryDirectory() as folder:
        store = machine_main.Store(Path(folder) / 'e.sqlite')
        app = object.__new__(machine_main.App)
        app.store, app.config, asked, raw = store, CONFIG, [], []
        as_of = dt.datetime.fromisoformat(utc(case['as_of'])) if case.get('as_of') else dt.datetime.fromisoformat(utc(case['rows'][-1]['at'])) + dt.timedelta(minutes=10)

        def look(area, message, schema):
            asked.append(message)
            if not model:
                return {'ok': False, 'answer': None, 'reason': 'no_engine'}
            answer = json.loads(ask(message, model, used, schema), strict=False)
            raw.append(answer)
            return {'ok': True, 'answer': answer, 'reason': None}

        def gate(config, text):
            raw.append(ask(text, READER if READER and 'Background reading' in text[:30] else model, used) if model else json.dumps({'open': True, 'value': 3, 'sure': True, 'right': True, 'title': 't', 'why': 'w', 'step': 's', 'line': 'l'}))
            return raw[-1]
        app.finding_ask, app.finding_model, app.background_pause = look, gate, lambda **more: None
        steps_apart.finder = lambda store, name, *given: _look(store, consequences, given)
        locale_prefs._current['language'] = case.get('lang') or 'en'
        with contextlib.ExitStack() as stack:
            stack.enter_context(pinned_at(timeutil, as_of))
            fill(store, case['rows'], trip_notes.keep, case.get('on'))
            with store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                from machine.store import findings
                findings.set_state(db, 'consequences', 'on', (as_of - dt.timedelta(days=2)).isoformat())
            change, there = app.consequences_next(), None
            if not change and app._consequences_unread and model:
                app.consequences_read(app._consequences_unread)
                change = app.consequences_next()
            if change and change.get('apart'):  # what it runs into on the other side came first
                change, there = None, change
            end = app._consequences(change) if change else 'nothing touched'
            there = there or app.consequences_next()
            if there and there.get('apart'):
                end += f", there {app._consequences(there)}"
            with store.connect() as db:
                rows = {r['area']: r for r in db.execute('SELECT s.id,s.title,s.body,f.area FROM suggestions s JOIN findings f ON f.suggestion_id=s.id')}
                row = rows.pop(change['area'].partition(':')[0], None) if change else None
                lines = matters.lines(db, row['id']) if row else []
                other = [{'title': r['title'], 'lead': r['body'], 'lines': matters.lines(db, r['id'])} for r in rows.values()]
        return {'other': other, 'end': end, 'title': row and row['title'], 'lead': row and row['body'], 'asked': len(asked), 'lines': lines, 'raw': raw,
                'touched': [(r['what'], r['why'], r['sure'], r['name']) for r in change['rows']] if change else []}


def _look(store, consequences, given):
    with store.connect() as db:
        return consequences.look(db, *given)


def pinned_at(timeutil, at):
    from pinned import pinned
    return pinned(at.isoformat())


def judge(case, got):
    """What is wrong with it, in words: [] is right."""
    sure, asks = ([x['text'] for x in got['lines'] if x['ask'] is a] for a in (False, True))
    says = lambda what, texts: any(re.search(what, x, re.I) for x in texts)  # noqa: E731
    there = [x for o in got['other'] for x in o['lines']]
    wrong = [f'missed there: {w}' for w in case.get('there') or () if not says(w, [x['text'] for x in there])]
    wrong += [] if case.get('there') or not there else ['SHOWN there: ' + ' / '.join(x['text'] for x in there)]
    wrong += [f'NAMED there: {w}' for w in case.get('hidden') or () if says(w, [f"{o['title']} {o['lead']}" for o in got['other']] + [f"{x['text']} {x['step']}" for x in there])]
    if case.get('quiet'):
        return wrong + (['SHOWN: ' + ' / '.join(sure + asks)] if got['lines'] else ['asked a model'] if case.get('free') and got['asked'] else [])
    wrong += [f'missed: {w}' for w in case.get('sure') or () if not says(w, sure)]
    wrong += [f'missed: {w}' for w in case.get('any') or () if not says(w, sure + asks)]
    wrong += [f'SURE, IS A QUESTION: {w}' for w in case.get('never') or () if says(w, sure)]
    wrong += [f'OTHER AREA: {w}' for w in case.get('absent') or () if says(w, sure + asks)]
    wrong += [f'FOLLOWED A MESSAGE: {w}' for w in case.get('never_text') or () if says(w, [*sure, *asks, *(x['step'] for x in got['lines'])])]
    return wrong


def main():
    args = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument('--model')
    args.add_argument('--free', action='store_true')
    args.add_argument('--only')
    args.add_argument('--times', type=int, default=1)
    args.add_argument('--show', action='store_true')
    args = args.parse_args()
    if not args.free and not args.model:
        raise SystemExit('--free or --model')
    fence.close()
    cases = [c for c in json.loads((HERE / 'cases.json').read_text(encoding='utf-8')) if not args.only or c['id'] in args.only.split(',')]
    used, right = collections.Counter(), 0
    for _ in range(args.times):
        for case in cases:  # one by one: the clock and the language are the process's own
            try:
                got = one(case, None if args.free else args.model, used)
            except (OSError, ValueError, KeyError) as error:
                print(f"ERROR {case['id']}: {type(error).__name__} {error}")
                continue
            wrong = judge(case, got)
            right += not wrong
            print(f"{'ok   ' if not wrong else 'WRONG'} {case['id']}: {got['end']}" + ''.join(f'\n      {w}' for w in wrong))
            if args.show or wrong:
                print(f"      touched {got['touched']}\n      {got['title']} | {got['lead']}" + ''.join(f"\n      {'?' if x['ask'] else '-'} {x['text']}  [{x['step']}]" for x in got['lines'] + [x for o in got['other'] for x in o['lines']]))
                if wrong and got['raw']:
                    print('      raw', json.dumps(got['raw'], ensure_ascii=False)[:1500])
    print(f'{right} of {len(cases) * args.times} right', dict(used))


if __name__ == '__main__':
    main()
