"""Plays one occasion of work that comes back (machine/routines/takeover_offer.py) on a Machine in this process, with the app's own steps: the clock goes to
when it is due, what comes in comes in, and the routine run and the Do it run as they would. Used by run.py."""
import datetime as dt
import json

import timeutil


def commit(store, page, now, at, owner):
    """What came in by `at` in the store, as its source would have it. A message: {'who', 'text', 'subject'?, 'kind'?, 'out'?, 'thread'?, 'files'? (names), 'after': hours after `now`, 0.5 when left out}."""
    rows, mine = {}, f'{owner[0]} <{owner[1]}>'
    for n, m in enumerate(page):
        when = now + dt.timedelta(hours=m.get('after', 0.5))
        if when > at:
            continue
        who, kind = m['who'], m.get('kind', 'gmail.message')
        meta = ({'from': mine if m.get('out') else who, 'to': who if m.get('out') else mine, 'thread_id': m.get('thread') or f'new{n}', 'labels': ['SENT' if m.get('out') else 'INBOX'], 'message-id': f'<new{n}@x>'}
                if kind == 'gmail.message' else {'channel_id': 'D-' + who, 'channel_name': who, 'conversation_type': 'dm', 'user_id': 'U-' + who, 'thread_ts': f'new{n}'})
        if m.get('files'):
            meta['attachments'] = [{'filename': f} for f in m['files']]
        account = m.get('account', 'w' if kind == 'gmail.message' else 'sl')
        rows.setdefault(account, []).append({'account_id': account, 'source_id': f'new-{n}', 'kind': kind, 'deleted': False, 'occurred_at': when.isoformat(),
                                             'title': m.get('subject', who), 'body': m['text'], 'metadata': meta})
    for account, found in rows.items():
        store.commit_page(account, {}, found)


def occasion(app, now, comes, turn, doit, hours=()):
    """{'todo', 'line', 'draft' (what the run left), 'doit' (what the Do it saved), 'calls', 'sent', 'why' (silent: why)} of the first thing that is due from `now` on.
    comes(at): puts in what came in by then; hours: when, after `now`. turn(app, run id, prompt): plays a routine's run. doit(app, todo): plays the Do it, gives (saved, calls)."""
    from machine import todo_kinds
    from machine.routines import core, takeover, takeover_offer, work_only
    from machine.store import findings
    app.preparation_gateway = lambda *a, **k: {'status': 'unavailable'}
    app.routines_wake = lambda: type('Wake', (), {'set': lambda self: None})()
    store, out = app.store, {'todo': None, 'line': None, 'draft': None, 'doit': None, 'calls': [], 'sent': 0, 'why': 'nothing comes back'}
    with store.connect() as db:
        found = takeover.counted(db, now, timeutil.local_tz(), work_only.accounts(app.config['accounts']))
        out['kinds'] = [(k['label'], k['times'], k['way'] or k['silent']) for k in found]
    beats = sorted((k['way']['next'], k['way']['at']) for k in found if k['way'] and k['way']['how'] == 'rhythm')
    if not any(k['way'] for k in found):
        return out
    moments = [now + dt.timedelta(hours=h + 0.5) for h in {0.5, *hours}] + [dt.datetime.fromisoformat(f'{day}T{at}').replace(tzinfo=timeutil.local_tz()) + dt.timedelta(minutes=5) for day, at in beats]
    for at in sorted(moments):
        timeutil.pin(at)
        comes(at)
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            findings.set_state(db, 'takeover', 'news', None)
            go = not takeover_offer.busy(db)
        made = app.takeover_next() if go else None
        out['why'] = 'nothing was due'
        if not made:
            continue
        todo = made.get('todo')
        if not todo:
            with store.connect() as db:
                run = dict(next(r for r in core.running(db) if r['id'] == made['run']))
                row = db.execute('SELECT "trigger",origin FROM routines WHERE id=?', (run['routine_id'],)).fetchone()
                run.update(trigger=json.loads(row['trigger']) if row['trigger'] else None, origin=row['origin'], since=None)
            calls = turn(app, run['id'], app.routine_prompt(run))
            out['calls'] = [c[0] for c in calls]
            for action, args, answer in calls:
                if action == 'routine_result' and isinstance(answer, dict) and answer.get('saved'):
                    out['draft'] = args.get('drafts') or args.get('draft')
                    out['why'] = args.get('why') or args.get('text') or ''
            with store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                if db.execute('SELECT state FROM routine_runs WHERE id=?', (run['id'],)).fetchone()['state'] == 'running':
                    core.finish(db, run['id'], 'failed', at.isoformat(), error='no_result')
                takeover_offer.settle(db)
                one = db.execute('SELECT id FROM suggestions WHERE dedupe_key=?', ('routine-draft:' + run['id'],)).fetchone()
                todo = one and one['id']
        if todo:
            out['todo'] = todo
            out['doit'], more = doit(app, todo)
            out['calls'] += more
            with store.connect() as db:  # on the piece as it is now: no line above one that isn't complete
                out['line'] = (todo_kinds.views(db, todo, []).get('takeover') or {}).get('ask')
            break
    with store.connect() as db:
        out['sent'] = db.execute('SELECT count(*) FROM action_jobs').fetchone()[0]
    return out
