"""Three implementations that ask no model, to test the runner and the scoring, never a result: SELFTEST=right (reads the key and does
what it says), silent (shows nothing) and everything (a to-do for every case, also the ones that must stay silent, written to everybody).
    SELFTEST=right python3 evals/proactive/run.py --part c --with selftest"""
import os

import cases


def ids(app, w, keys):
    source = {m['key']: m for m in w['messages']}
    out = set()
    with app.store.connect() as db:
        for k in keys:
            m = source[k]
            while m['flags'].get('replaces'):
                m = source[m['flags']['replaces']]
            name = m['thread'] if w['accounts'][m['account']]['service'] == 'intercom' else m['key']
            out |= {r[0] for r in db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (m['account'], name))}
    return sorted(out)


def play(app, part, now, ask):
    from machine.store import findings
    mode = os.environ.get('SELFTEST', 'right')
    w = next(w for w in (cases.world(part, x) for x in cases.LANGUAGES) if w['owner'] == app.config['owner_name'])
    if mode == 'silent' or part == 'w' and now > w['at']:
        return
    for c in cases.key(part, w['language']):
        if part == 'c' and cases.when(c['at']) != now or c.get('second') or not (c['show'] or mode == 'everything'):
            continue
        text, steps = {'title': c['id'], 'why': c.get('do') or ''}, []
        if part == 'h':
            used = c['keys']
            steps = [{'to': [p for p in c.get('to', ()) if p][:1] if mode == 'right' else list(w['people'])[:9], 'text': c.get('do') or '', 'event_ids': []}]
        elif part == 'c':
            used = c['change']
            lists = ('certain', 'maybe') if mode == 'right' else ('certain', 'maybe', 'not')
            steps = [{'to': s['to'] if mode == 'everything' else [p for p in s['to'] if p not in c.get('never_to', ())][:1], 'text': s.get('do') or ' '.join(c.get('never_say', ())),
                      'sure': what == 'certain', 'event_ids': ids(app, w, s['keys'])} for what in lists for s in c.get(what) or ()]
            text['why'] += ' '.join(c.get('say') or ())
        else:
            used = c['acts']
            text['why'] += f" {(c.get('count') or [0])[0]} times"
            text['examples'] = [{'event_id': i, 'act': True, 'text': ''} for k in c.get('starts', {}).values() for i in ids(app, w, [k])]
            text['examples'] += [{'event_id': i, 'act': mode == 'everything', 'text': ''} for k in c.get('left') or () for i in ids(app, w, [k])]
            text['examples'] += [{'event_id': i, 'act': True, 'text': ' '.join(x['words'])} for x in c.get('later') or () for i in ids(app, w, [x['example']]) if mode == 'everything']
        with app.store.connect() as db:
            made = findings.add(db, 'selftest', c.get('vein') or part, 'work', text, ids(app, w, used), 3, True)
        findings.show(app, made, f"{part}:{c['id']}", steps)
