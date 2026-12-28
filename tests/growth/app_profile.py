"""The app on a store made by data.py, without its workers, a model or a network: app_of(folder), serving(app) to ask it
pages, mails() to let new ones come in."""
import contextlib
import json
import logging
import os
import re
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1]), str(HERE.parent)]
import data  # noqa: E402

HEADERS = {'Host': 'machine.example:8443', 'Tailscale-User-Login': data.OWNER}
# Steps that need a program, a browser, a network or a person's press, or that run once in a Machine's life
SKIPPED = re.compile('undo|signin|browser|bring_in|notes_people|history_notes|passage|history_embed|_handled|memory_rebuild|update_watch|error_reports|'
                     'openclaw_records|missed_work|preparation_run|routine_recipe|routines_sort|gbrain|voice')


def app_of(folder):
    data.clock()
    folder = Path(folder).resolve()
    os.environ['HOME'] = str(folder)
    logging.disable(logging.ERROR)
    import assistant
    made = json.loads((folder / 'made.json').read_text())
    return assistant.App({**data.config(folder, made['size']), **({'embeddings': data.MODEL} if made.get('vectors') else {})})


class Cleanups:
    """What tests/served.py asks of a test."""

    def __init__(self, app):
        self.app, self.after = app, []

    def addCleanup(self, call, *args):
        self.after.append((call, args))

    def assertTrue(self, value, why=''):
        assert value, why


@contextlib.contextmanager
def serving(app):
    """The app's real web server with its workers stubbed; yields ask(path) -> (code, bytes)."""
    import http.client
    from unittest.mock import patch
    import served
    workers = [n for n in dir(type(app)) if n.endswith('_worker') and n not in served.BACKGROUND]
    port = served.serve(Cleanups(app), patches=[patch.object(type(app), n) for n in workers])

    def ask(path):
        connection = http.client.HTTPConnection('127.0.0.1', port, timeout=120)
        connection.request('GET', path, headers={**HEADERS, 'Accept-Encoding': 'gzip'})
        answer = connection.getresponse()
        size = len(answer.read())
        connection.close()
        return answer.status, size
    yield ask


MAKERS = {}


def mails(app, count, stamp):
    """New mail coming in, as a sync's page brings it."""
    maker = MAKERS.get(1) or MAKERS.setdefault(1, data.Maker('small', seed=1000))
    rnd = __import__('random').Random(stamp)
    events = []
    while len(events) < count:
        events += maker.gmail(rnd, 'work-gmail', data.NOW - data.dt.timedelta(minutes=30 + stamp % 500), f'new{stamp}-{len(events)}')
    return app.store.commit_page('work-gmail', {}, events[:count], record_sync=False)


def background(app):
    """{name: call} of what the workers do over and over, each by its own name."""
    counter = iter(range(10 ** 9))
    MAKERS.setdefault(1, data.Maker('small', seed=1000))  # made before anything is timed
    out = {'20 new mails': lambda: mails(app, 20, next(counter)), 'answered_elsewhere': app.store.answered_elsewhere, 'graph_freshness': app.graph_freshness}
    for name in sorted(n for n in dir(type(app)) if n.endswith('_step') and not SKIPPED.search(n)):
        out[name] = getattr(app, name)
    out['warm_search_step'] = lambda: app.warm_search_step(data.MODEL)
    out['look_back_step'] = lambda: app.look_back_step(data.NOW)
    return out


def on_thread(call, wait=300):
    """call() on a thread of its own, as in the service: (seconds, CPU seconds, error)."""
    found = {}

    def work():
        from machine.timing import round_connections
        cpu = time.thread_time()
        try:
            with round_connections():
                call()
            found['error'] = ''
        except BaseException as error:  # noqa: BLE001
            found['error'] = f'{type(error).__name__}: {str(error)[:80]}'
        found['cpu'] = time.thread_time() - cpu
    began, thread = time.monotonic(), threading.Thread(target=work, daemon=True)
    thread.start()
    thread.join(wait)
    return time.monotonic() - began, found.get('cpu', -1.0), found.get('error', 'still running')
