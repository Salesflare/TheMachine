#!/usr/bin/env python3
"""Looking the same thing up again (machine/routines/lookups_again.py) on made-up browser histories: what plain code finds, what the small model says of it.

  python3 evals/proactive/searches/run.py code            what plain code finds, no model, free
  python3 evals/proactive/searches/run.py judge --most 0.10   every repeat through the small model (the evals key)"""
import argparse
import datetime as dt
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [p for p in (str(ROOT),) if p not in sys.path]

import timeutil  # noqa: E402
from evals.proactive.searches import cases  # noqa: E402

NOW = dt.datetime(2027, 1, 13, 10, 0, tzinfo=dt.timezone.utc)
ACCOUNT = {'id': 'browser', 'service': 'browser', 'transport': 'extension', 'boundary': 'personal:browser'}


def stored(kind, what, when, n):
    title, body = what if kind == 'browser.visit' else (what, '')
    return {'account_id': 'browser', 'source_id': f'{n}', 'reviewed': True, 'kind': kind, 'occurred_at': when.isoformat(), 'title': title, 'body': body, 'metadata': {'host': 'example.com', 'from_me': True}, 'deleted': False}


def add(store, rows, name='c'):
    page, n = [], 0
    for key, what, days, *_ in rows:
        for i, day in enumerate(sorted(days, reverse=True)):
            one = what[i % len(what)]
            n += 1
            page.append(stored('browser.visit' if isinstance(one, tuple) else 'browser.search', one, NOW - dt.timedelta(days=day, minutes=7 * n % 240), f'{name}-{key}-{n}'))
    store.commit_page('browser', {}, page, history=True)


def app(rows, model, config=None, noise=True):
    """A Machine with this history in a store of its own. .folder is the caller's to clean up."""
    import machine.main as main
    from machine.routines import core as routines
    from machine.sources import browser_history
    folder = tempfile.TemporaryDirectory()
    made = object.__new__(main.App)
    made.folder = folder
    made.store = main.Store(Path(folder.name) / 'm.sqlite', protect=True)  # sealed, as on every real Machine
    made.config = {'findings': True, 'lookups_again': True, 'accounts': [dict(ACCOUNT)], 'timezone': 'UTC', **(config or {})}
    made.store.accounts = made.config['accounts']
    made.lookups_model = model
    made.background_pause, made.background_spaced, made.background_started = (lambda job=None: None), (lambda: True), (lambda: None)
    timeutil.pin(NOW)
    with made.store.connect() as db:
        routines.ensure(db)
        browser_history.ensure(db)
        db.execute("INSERT INTO browser_devices(id,account_id,token_hash,label,created_at,paired_at,consent_version) VALUES('br_1','browser','x','Chrome',?,?,?)",
                   (NOW.isoformat(), NOW.isoformat(), browser_history.PREPARE_CONSENT))
    add(made.store, rows)
    if noise:
        add(made.store, [(f'noise{i}', (q,), (3 + 5 * i % 100, 4 + 5 * i % 100)[:1 + i % 2], False, '') for i, q in enumerate(cases.NOISE)], 'n')
    return made


def repeats(made):
    from machine.routines import lookups_again
    with made.store.connect() as db:
        return lookups_again.look(db, 'browser', NOW.isoformat(), 'UTC')


def key_of(x):
    """The case a repeat is, or its words when it is none."""
    for key, what, *_ in cases.CASES + cases.FRESH + cases.LAST:
        if any(x['page'] and x['url'] == w[1] if isinstance(w, tuple) else not x['page'] and x['text'] == w for w in what):
            return key
    return x['text']


def main():
    ask = argparse.ArgumentParser()
    ask.add_argument('what', choices=('code', 'judge'))
    ask.add_argument('--most', type=float, default=0.10)
    ask.add_argument('--set', choices=('cases', 'fresh', 'last'), default='cases')
    args = ask.parse_args()
    rows = getattr(cases, args.set.upper())
    if args.what == 'judge':
        from evals import fence
        fence.close()
    from machine import model_reply
    from machine.routines import lookups_again
    made = app(rows, None)
    found = {key_of(x): x for x in repeats(made)}
    wanted = {c[0] for c in rows} - cases.CODE_ONLY
    print(f'found {len(wanted & set(found))} of {len(wanted)}; missed {sorted(wanted - set(found))}; too many {sorted(set(found) - wanted)}')
    if args.what == 'judge':
        from evals.proactive.asked import Asked
        asked, right, wrong = Asked(args.most), 0, 0
        for key, _, _, offer, why in rows:
            if key not in found:
                continue
            said = lookups_again.judge(lambda text, parse: model_reply.ask(asked, text, parse), found[key])
            right, wrong = right + (offer and said == 'ok'), wrong + (not offer and said == 'ok')
            print('ok ' if (said == 'ok') == offer else 'BAD', key.ljust(12), said.ljust(10), why)
        print(f'offered {right} of {sum(c[3] for c in rows)} right ones, {wrong} wrong; calls={asked.calls} tokens={dict(asked.tokens)} cost=${asked.cost:.4f}')
    made.folder.cleanup()


if __name__ == '__main__':
    main()
