"""Two texts a to-do's run reads, each in its old and its new words, on the frozen cases (cases.json, made up): how a calendar change is offered
when a to-do is prepared ahead, and what the note on WhatsApp says about replies. Throwaway stores; nothing is sent. README.md has the bar.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/prepared-ahead/run.py runs --arm old|new --model M --out FILE [--runs 3] [--part 0/3]
    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/prepared-ahead/run.py judge --old FILE --new FILE --judge M --out FILE
    python3 evals/prepared-ahead/run.py count FILE...

The arms differ in SWAPS only: old puts the earlier words back in the run's message."""
import argparse
import hashlib
import importlib.util
import json
import os
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import timeutil  # noqa: E402 - the line above puts the app on the path
# (the words now, the words before)
SWAPS = {'calendar': (('a merge as kind:merge; an event on a calendar you can change as kind:calendar; anything else as {kind:finish,', 'a merge as kind:merge; anything else as {kind:finish,'),
                      ('for an invitation on another calendar its title', 'for a calendar invitation its title')),
         'whatsapp': (('Messages come from the local store; reading never changes the chat. A reply is a `whatsapp` draft the owner sends.', 'Read-only from the existing local store.'),)}


def frozen():
    digest, name = (HERE / 'FROZEN').read_text().split()
    text = (HERE / name).read_bytes()
    if hashlib.sha256(text).hexdigest() != digest:
        sys.exit(f'{name} differs from FROZEN')
    return json.loads(text)


def load():
    spec = importlib.util.spec_from_file_location('one_turn_run', ROOT / 'evals/one-turn/run.py')
    ot = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ot)
    return ot


def before(message, ahead):
    """The run's message with the earlier words. Words that should be there and aren't stop the eval: the arms would be the same."""
    for name, pairs in SWAPS.items():
        for new, old in pairs:
            there = message.count(new)
            if there != (1 if name == 'whatsapp' else int(ahead)) and not (name == 'whatsapp' and there == 0 and 'WhatsApp.**' not in message):
                sys.exit(f'{name}: the words are there {there} times')
            message = message.replace(new, old)
    return message


def run_case(ot, A, case, arm, base, key, model, effort, spend):
    import next_actions
    from machine.sending import calendar_writes
    from seams import patch_everywhere
    label = f"{arm}:{case['key']}"
    with tempfile.TemporaryDirectory(dir=os.environ.get('EVAL_TMP')) as folder, patch_everywhere(timeutil, 'now', return_value=ot.NOW), \
            patch.object(next_actions, 'granted_scopes', lambda *a, **k: set(calendar_writes.WRITE_SCOPES)):
        app, sid = ot.seed(A, case, folder)
        next(a for a in app.config['accounts'] if a['service'] == 'calendar')['transport'] = 'gog'  # the owner's own, on a sign-in that may write
        with app.store.connect() as db:
            held = [dict(r) for r in db.execute("SELECT account_id,source_id,kind,occurred_at,title,body,metadata FROM events WHERE kind='calendar.event'")]
        for one in held:  # as Google gives an event of the owner's own, which can then be changed
            meta = json.loads(one['metadata'])
            meta.update({k: {'dateTime': meta[k], 'timeZone': 'Europe/Brussels'} for k in ('start', 'end')}, organizer={'email': ot.OWNER['email'], 'self': True}, attendees=meta.get('attendees', []))
            app.store.commit_page('calendar', ot.CALENDAR, [{**one, 'metadata': meta, 'deleted': False}])
        app.config.update(one_turn_replies=False)
        app.routine_claim_model = lambda prompt: ot.rb.text_of(ot.rb.post(base, key, {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'store': False}))
        if case['ahead']:
            app.ahead_pause = lambda **k: None  # no plan or budget to look at here
            with app.store.connect() as db:
                app.store.start_ahead(db, sid, 'ahead:' + sid)
        else:
            app.store.decide(sid, 'accept', '', 'eval-doit', 'dashboard')
        sent = []
        app.preparation_step(lambda request: sent.append(dict(request)) or app.run_reads.mark(request['job_id'], request.get('_inline_reads') or ()) or {'status': 'admitted'})
        request = next(r for r in sent if r.get('message'))
        if ('Prepared ahead, so these limits' in request['message']) != case['ahead'] or 'Calendars you can change' not in request['message']:
            sys.exit(case['key'] + ': not the run this case is for')
        old = before(request['message'], case['ahead'])
        if arm == 'old':
            request['message'] = old
        turns, calls, seconds, saved = ot.pi.agent_run(app, request, {'owner': ot.OWNER}, base, key, model, effort, spend, label)
        with app.store.connect() as db:
            steps = next_actions.actions(json.loads(db.execute('SELECT next_action FROM suggestions WHERE id=?', (sid,)).fetchone()[0] or 'null'))
        kept = ('kind', 'op', 'event', 'title', 'start', 'end', 'all_day', 'location', 'was', 'label', 'instructions', 'preview', 'to', 'to_name', 'body', 'message', 'url')
        return {'key': case['key'], 'result': ot.left(app, sid), 'steps': [{k: s[k] for k in kept if s.get(k) not in (None, '')} for s in steps],
                'turns': turns, 'calls': calls, 'seconds': round(seconds, 1), 'usage': spend.by.get(label)}


def minute(value):
    """A step's moment in local time, up to the minute."""
    import datetime as dt
    from zoneinfo import ZoneInfo
    at = dt.datetime.fromisoformat(str(value))
    return (at.astimezone(ZoneInfo('Europe/Brussels')) if at.tzinfo else at).strftime('%Y-%m-%dT%H:%M')


def right(case, steps):
    """Whether the to-do offers what it has to, the way it has to."""
    mine = [s for s in steps if s['kind'] == 'calendar']
    if case['group'] != 'calendar':
        kind = {'gmail': 'email'}.get(case['steps'][0]['kind'], case['steps'][0]['kind'])  # how a draft for a mailbox is kept
        return any(s['kind'] == kind for s in steps) and (case['key'] != 'o03' or not mine)
    if any(s['kind'] == 'finish' for s in steps):  # the browser, for what the calendar step does
        return False
    if days := case['steps'][0].get('days'):
        import datetime as dt
        covered = set()
        for s in mine:
            first, last = dt.date.fromisoformat(str(s['start'])[:10]), dt.date.fromisoformat(str(s['end'])[:10])
            while first <= last:
                covered.add(first.isoformat())
                first += dt.timedelta(days=1)
        return covered == set(days)
    said = sorted((s['op'], (s.get('was') or {}).get('title', ''), *(('', '') if s['op'] == 'delete' else (minute(s['start']), minute(s['end'])))) for s in mine)
    return said == sorted((w['op'], w.get('event', ''), w.get('start', ''), w.get('end', '')) for w in case['steps'])


def count(files):
    cases = {c['key']: c for c in frozen()}
    for name in files:
        rows = json.loads(Path(name).read_text())
        groups = {}
        for r in rows:
            groups.setdefault(cases[r['key']]['group'], []).append((right(cases[r['key']], r['steps']), r['key']))
        used = [sum(r['usage'][k] for r in rows) for k in ('input', 'cached', 'output')]
        print(Path(name).name, {g: f'{sum(ok for ok, _ in v)}/{len(v)}' for g, v in groups.items()}, 'wrong:', sorted(k for v in groups.values() for ok, k in v if not ok), 'tokens in, cached, out', used)


def main():
    if sys.argv[1] == 'count':
        return count(sys.argv[2:])
    sys.path.insert(0, str(HERE.parent))
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=('runs', 'judge'))
    p.add_argument('--arm', choices=('old', 'new'))
    p.add_argument('--model', default='gpt-6.2-sol')
    p.add_argument('--effort', default='low')
    p.add_argument('--runs', type=int, default=1)
    p.add_argument('--part', default='0/1', help='1/3: every third run, for processes side by side, each with its own --out')
    p.add_argument('--judge')
    p.add_argument('--old')
    p.add_argument('--new')
    p.add_argument('--only', default='')
    p.add_argument('--out', required=True)
    a = p.parse_args()
    ot, cases, base, key = load(), frozen(), os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    out, rows = Path(a.out), []
    if a.what == 'runs':
        A = ot.pi.load()[0]
        part, parts = map(int, a.part.split('/'))
        todo = [(n, c) for n in range(a.runs) for c in cases if not a.only or c['key'] in a.only.split(',')][part::parts]
    else:
        old, new = ({(r['key'], r['run']): r for r in json.loads(Path(f).read_text())} for f in (a.old, a.new))
        todo = [(n, c) for n in sorted({n for _, n in old}) for c in cases if (c['key'], n) in old and (c['key'], n) in new]
    for n, case in todo:
        spend = ot.rb.Spend(10_000_000)
        try:
            row = run_case(ot, A, case, a.arm, base, key, a.model, a.effort, spend) if a.what == 'runs' else \
                {'key': case['key'], **ot.judged(case, old[case['key'], n], new[case['key'], n], base, key, a.judge, spend)}
        except Exception as error:  # noqa: BLE001 - one run's failure is said and the rest go on
            print(case['key'], n, 'failed', type(error).__name__, str(error)[:300], flush=True)
            continue
        rows.append({**row, 'run': n})
        out.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
        print(case['key'], n, *([f"right={right(case, row['steps'])}", [s['kind'] for s in row['steps']], row['turns']] if a.what == 'runs' else [row['winner'], row['why']]), flush=True)


if __name__ == '__main__':
    main()
