"""An import of older mail killed again and again, with someone deleted for good on the way: crash.py [mails] [kills] [seed]
Run from the repository's root. A child process walks a made-up mailbox (App.history_step) and is killed with SIGKILL at a random
moment; the next one goes on. At the end every mail must be there once, exactly as in a walk nobody touched, and nothing of the
person deleted halfway."""
import datetime as dt
import json
import multiprocessing
import os
from pathlib import Path
import random
import signal
import sys
import tempfile
import time
from unittest import mock

ROOT = Path.cwd()
sys.path[:0] = [str(ROOT), str(ROOT / 'tests'), str(Path(__file__).parent)]
import mails  # noqa: E402
import test_history_backfill as t  # noqa: E402
import graph  # noqa: E402

MAILS, KILLS, SEED = (int(sys.argv[k]) if len(sys.argv) > k else d for k, d in ((1, 600), (2, 40), (3, 1)))
GONE = 'gone.person@example.org'
PAGE = 20


def mailbox():
    out = {}
    for n in range(MAILS):
        raw = mails.mail(n, SEED)
        raw = {**raw, 'id': f'm{n:05d}', 'internalDate': str(int((dt.datetime(2026, 10, 1, tzinfo=dt.timezone.utc) - dt.timedelta(minutes=300 * n)).timestamp() * 1000))}
        if n % 9 == 4 and 'SENT' not in raw['labelIds']:
            heads = [h for h in raw['payload']['headers'] if h['name'].lower() != 'from'] + [{'name': 'From', 'value': f'Gone Person <{GONE}>'}]
            raw['payload'] = {**raw['payload'], 'headers': heads}
        out[raw['id']] = raw
    return out


def app(folder):
    case = t.Base()
    case.accounts = [t.MAIL]
    a = object.__new__(t.a.App)
    a.store = t.a.Store(Path(folder) / 'events.sqlite', protect=True)
    a.config = {'accounts': [t.MAIL], 'database': str(a.store.path)}
    a.collector_resting = {'work'}
    a.HISTORY_SOURCES = {'mail': (t.FakeGmail, t.a.message_event)}
    return a


def walk(folder, box):
    t.FakeGmail.messages = box
    ids = list(box)
    pages = [ids[i:i + PAGE] for i in range(0, len(ids), PAGE)]
    t.FakeGmail.pages = {(f'p{k}' if k else None): {'messages': [{'id': i} for i in page], **({'nextPageToken': f'p{k + 1}'} if k + 1 < len(pages) else {})}
                         for k, page in enumerate(pages)}
    a = app(folder)
    with t.patch_everywhere(t.a, 'now', return_value=t.NOW), mock.patch.object(t.app_history, 'free_disk', return_value=True), \
            mock.patch.object(t.app_history, 'free_memory', return_value=True), mock.patch.object(t.app_history, 'HISTORY_YIELD', .01), \
            mock.patch.object(a, 'history_bookings', return_value=False), mock.patch.object(a, 'history_attachments', return_value=False):
        while a.history_step():
            pass


def start(folder):
    a = app(folder)
    with a.store.connect() as db:
        db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_dig_done',?,'cards')", (t.NOW,))
        db.execute("INSERT INTO milestones(name,at) VALUES('first_import:work',?)", (t.NOW,))
        db.execute('INSERT INTO checkpoints(account_id,state) VALUES(?,?)', ('work', json.dumps({'mode': 'incremental', 'after': 1793350800})))
    return a


def rows(a):
    with a.store.connect() as db:
        found = {r['source_id']: r for r in map(dict, db.execute('SELECT source_id,kind,occurred_at,title,body,metadata,content_hash,version,history FROM events'))}
        assert db.execute('PRAGMA integrity_check').fetchone()[0] == 'ok'
        state = t.history.get(db, 'work')
    opened = a.store.sealer
    return {k: (r['kind'], r['occurred_at'], opened.open(r['title']), opened.open(r['body']), opened.open_json(r['metadata']), r['content_hash'], r['version'], r['history'])
            for k, r in found.items()}, state


def main():
    draw, box = random.Random(SEED), mailbox()
    with tempfile.TemporaryDirectory(dir=os.environ.get('CRASH_DIR')) as quiet, tempfile.TemporaryDirectory(dir=os.environ.get('CRASH_DIR')) as rough:
        a = start(quiet)
        began = time.time()
        walk(quiet, box)
        whole = time.time() - began
        want, _ = rows(a)
        b, killed, dropped = start(rough), 0, None
        while True:
            child = multiprocessing.Process(target=walk, args=(rough, box))
            child.start()
            child.join(draw.uniform(.02, whole / KILLS * 3) if killed < KILLS else None)
            if child.exitcode is None:
                os.kill(child.pid, signal.SIGKILL)
                child.join()
                killed += 1
            elif child.exitcode == 0:
                break
            else:
                raise SystemExit(f'the walk failed: {child.exitcode}')
            if dropped is None and killed >= KILLS // 2:
                with b.store.connect() as db:
                    db.execute("INSERT OR REPLACE INTO graph_nodes(id,kind,name,strength,last_at,signals,gap_days,quiet,trend,info) VALUES(?,'person','Gone Person',1,'2026-09-01T00:00:00+00:00',3,1,0,'','' || ?)", ('email:' + GONE, json.dumps({'identifiers': ['email:' + GONE]})))
                    dropped = graph.delete_person(db, 'email:' + GONE, b.config, t.NOW)['events']
        got, state = rows(b)
        theirs = {k for k, raw in box.items() if any(GONE in h['value'] for h in raw['payload']['headers'] if h['name'] == 'From')}
        want = {k: v for k, v in want.items() if k not in theirs}
        print(f'{MAILS} mails, a quiet walk {whole:.0f} s; killed {killed} times; deleted halfway: {dropped} of their {len(theirs)} mails were in')
        for k in sorted(got.keys() & theirs):
            m = json.loads(got[k][4]) if isinstance(got[k][4], str) else got[k][4]
            print('  still there', k, {x: m.get(x) for x in ('from', 'to', 'cc', 'labels')})
        print('missing', len(want.keys() - got.keys()), 'too many', len(got.keys() - want.keys() - theirs), 'different', sum(got[k] != want[k] for k in want.keys() & got.keys()),
              'of the deleted person', len(got.keys() & theirs), 'walk done', bool(state['done_at']), 'kept by count', state['kept'])


if __name__ == '__main__':
    main()
