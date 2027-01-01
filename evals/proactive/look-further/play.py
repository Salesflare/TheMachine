"""How long until the first to-do out of older mail, for somebody who just connected a mailbox? One import played through the app's own steps (App.history_step,
the Graph's slices and builds, App.look_further_step) on a clock that is set by hand, each at the pace its worker keeps: a mail step every 20 seconds, a look
every 10 minutes or when a stretch of mail came in, a build of the Graph when it is asked for or due. What a build or a model call really took is added to that clock.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/look-further/play.py [--a-day 40] [--spend 0.10]

The mail is made up: that of cases.py for Work, between so many others a day (most of them newsletters). The clock starts when the first look ended, as older mail
waits for that; how long a first look takes is not played. Behind evals/fence.py, nothing is sent."""
import argparse
import base64
import datetime as dt
import json
import sys
import tempfile
import time
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path[:0] = [str(HERE), str(ROOT), str(ROOT / 'evals')]
import cases  # noqa: E402
import run  # noqa: E402
import timeutil  # noqa: E402

LOOK, STEP, BUILD = 600, 20, 1800


def mailbox(a_day):
    """{id: a message as Gmail gives it}, newest first."""
    out = []

    def add(key, at, who, to, subject, body, thread, sent=False, bulk=False):
        heads = [('Subject', subject), ('From', who), ('To', to), *([('List-Unsubscribe', '<https://list.example/u>')] if bulk else [])]
        out.append({'id': key, 'threadId': thread, 'internalDate': str(int(at.timestamp() * 1000)), 'labelIds': ['SENT' if sent else 'INBOX'],
                    'payload': {'mimeType': 'text/plain', 'headers': [{'name': n, 'value': v} for n, v in heads], 'body': {'data': base64.urlsafe_b64encode(body.encode()).decode()}}})
    me = f'{cases.OWNER} <{cases.WORK}>'
    for cid, _, side, channel, _, who, subject, said, more in cases.CASES:
        if side == 'work' and channel == 'mail' and not more.get('group'):
            for n, (day, by, text) in enumerate(said):
                mine = by == 'me'
                add(f'{cid}:{n}', run.NOW - dt.timedelta(days=day) + dt.timedelta(minutes=n), me if mine else who, who if mine else me, subject, text, 't-' + cid, mine)
    for day in range(365):
        for n in range(a_day):
            at, bulk = run.NOW - dt.timedelta(days=day, minutes=11 * n + 7), n % 10 < 7
            who = f'Shop {n} <news@shop{n}.example>' if bulk else f'Colleague {n % 9} <c{n % 9}@partner{n % 9}.example>'
            add(f'x{day}-{n}', at, who if bulk or n % 2 else me, me if bulk or n % 2 else who, f'Update {day}.{n}', 'This week in our shop.' if bulk else 'Thanks, all clear. The file is in the folder.',
                f'x{day}-{n}', not bulk and not n % 2, bulk)
    return sorted(out, key=lambda m: -int(m['internalDate']))


class Gmail:
    def __init__(self, messages):
        self.all, self.by_id, self.threads, self.calls = messages, {m['id']: m for m in messages}, {}, 0
        for m in messages:
            self.threads.setdefault(m['threadId'], []).append(m)

    def __call__(self, config, account):
        return self

    def profile(self):
        return {'emailAddress': cases.WORK, 'historyId': '1'}

    def get(self, resource, params=None):
        self.calls += 1
        if resource.startswith('threads/'):
            return {'messages': self.threads[resource.partition('/')[2]][::-1]}
        if resource != 'messages':
            return self.by_id[resource.partition('/')[2]]
        words = dict(w.split(':') for w in params['q'].partition('{')[0].split() if w[0] != '-')
        people = [w.split(':')[1] for w in params['q'].partition('{')[2].strip('}').split()]
        here = [m for m in self.all if int(words['after']) <= int(m['internalDate']) // 1000 < int(words['before']) and ('in' not in words or 'SENT' in m['labelIds'])
                and (not people or any(p in m['payload']['headers'][1]['value'] for p in people))]
        start = int(params.get('pageToken') or 0)
        end = start + params['maxResults']
        return {'messages': [{'id': m['id'], 'threadId': m['threadId']} for m in here[start:end]], **({'nextPageToken': str(end)} if end < len(here) else {})}


def main():
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--a-day', type=int, default=40)
    p.add_argument('--hours', type=float, default=12)
    p.add_argument('--spend', type=float, default=0.10)
    a = p.parse_args()
    import machine.main as main_module
    from machine import steps_apart
    from machine.app import history as app_history
    from machine.graph import core as graph
    from machine.store import first_look, graph_history, history
    asked, gmail = run.Asked(a.spend), Gmail(mailbox(a.a_day))
    account = {'id': 'w', 'service': 'gmail', 'boundary': 'work:Lintworks', 'scope': 'work', 'email': cases.WORK}
    with tempfile.TemporaryDirectory() as folder, mock.patch.object(app_history, 'free_disk', return_value=True), mock.patch.object(app_history, 'free_memory', return_value=True):
        timeutil.pin(run.NOW)
        store = main_module.Store(Path(folder) / 'e.sqlite3')
        store.accounts = [account]
        app = object.__new__(main_module.App)
        app.store, app.fleet, app.collector_resting = store, None, {'w'}
        app.config = {'accounts': [account], 'owner_name': cases.OWNER, 'openclaw_config': '/nowhere', 'look_further': True, 'database': str(store.path)}
        app.HISTORY_SOURCES = {'mail': (gmail, main_module.message_event)}
        app.background_pause, app.background_spaced = lambda **_: None, lambda: True
        app.finding_reader, app.finding_model = lambda _, text: asked('gpt-6-luna', text), lambda _, text: asked('gpt-6.1-terra', text)
        wanted = [True]
        app.graph_worker_on, app.graph_dirty = True, mock.Mock(set=lambda: wanted.__setitem__(0, True))

        def finder(of, name, *given):  # its child process is no matter of this eval, and the fence lets none start
            with of.connect() as db:
                return steps_apart._finder(db, name, *given)
        steps_apart.finder = finder
        week = [e for m in gmail.all if int(m['internalDate']) / 1000 > (run.NOW - dt.timedelta(days=7)).timestamp() and (e := main_module.message_event(account, m, app.config))]
        store.commit_page('w', {'mode': 'incremental'}, week, record_sync=False)
        with store.connect() as db:
            graph_history.ensure(db)
            db.execute("UPDATE events SET analyzed_version=version")
            for name in ('tracking_since', 'first_page:w', 'first_import:w', 'first_dig', 'first_dig_done'):
                db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (name, run.NOW.isoformat(), 'cards' if name == 'first_dig_done' else None))
        now, at, next_build, log, last = 0.0, {'step': 0.0, 'look': 120.0}, 0.0, [], None

        def took(work):
            began = time.monotonic()
            out = work()
            return out, time.monotonic() - began
        while now < a.hours * 3600 and len(log) < 40:
            timeutil.pin(run.NOW + dt.timedelta(seconds=now))
            if now >= at['step']:
                app.history_step()
                at['step'] = now + STEP
                with store.connect() as db:
                    oldest = history.get(db, 'w')
                back = (run.NOW - dt.datetime.fromisoformat(oldest['oldest'])).days if oldest and oldest['oldest'] else 7
                if oldest and oldest['state'].get('lead', {}).get('over') and 'led' not in [x[1] for x in log]:
                    log.append((now, 'led', f'the conversations the owner wrote in are here, {gmail.calls} calls'))
                for mark in (30, 90, 180):
                    if back >= mark and mark not in [x[1] for x in log]:
                        log.append((now, mark, f'{mark} days of mail are here, {gmail.calls} calls'))
            if wanted[0] or now >= next_build:
                wanted[0] = False

                def build():
                    with store.connect() as db:
                        db.isolation_level = None
                        graph.build(db, app.config, timeutil.now(), history=True)
                _, seconds = took(build)
                last = (now, seconds)
                with store.connect() as db:
                    db.execute('UPDATE graph_state SET built_at=?', ((run.NOW + dt.timedelta(seconds=now + seconds)).isoformat(),))
                timeutil.pin(run.NOW + dt.timedelta(seconds=now + seconds + 1))
                next_build = now + (60 if app.history_graph_step() else BUILD)
            if now >= at['look'] or app.__dict__.pop('_look_further_due', False):
                word, seconds = took(app.look_further_step)
                at['look'] = now + LOOK
                if word:
                    log.append((now + seconds, word, f'look: {word} ({seconds:.0f} s)'))
                with store.connect() as db:
                    done = db.execute('SELECT detail FROM milestones WHERE name=?', (first_look.FIRST_FINDING,)).fetchone()
                    if done:
                        title, ids = db.execute('SELECT title,event_ids FROM suggestions ORDER BY rowid LIMIT 1').fetchone()
                        of = {r[0].partition(':')[0] for r in db.execute('SELECT source_id FROM events WHERE id IN (SELECT value FROM json_each(?))', (ids,))}
                        right = any(c[0] in of and c[1] for c in cases.CASES)
                        log.append((now + seconds, 'first', f"FIRST TO-DO ({'right' if right else 'WRONG'}): {title}"))
                        break
            now = min(at['step'], at['look'], *([now + 1] if wanted[0] else [next_build]))
        timeutil.pin(None)
    for when, _, line in log:
        print(f'{when / 60:6.1f} min  {line}')
    print(json.dumps({'mails a day': a.a_day, 'minutes': round(log[-1][0] / 60, 1) if log and log[-1][1] == 'first' else None, 'last build seconds': round(last[1], 1), 'dollars': round(asked.cost, 4)}))


if __name__ == '__main__':
    main()
