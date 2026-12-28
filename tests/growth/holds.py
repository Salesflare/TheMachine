"""How much work each write transaction does while it holds the database's one write lock: everyone else's write waits for it, and what
waits longer than 20 seconds fails. Counted in SQLite's own steps, which don't depend on how busy the computer or its disk is.

    python3 tests/growth/holds.py FOLDER OUT.json [only]     FOLDER: a copy of a store made by tests/growth/data.py; it writes

What a write reads or sorts with an index in hand takes a few hundred steps, a look at every message of a large store ten million."""
import collections
import contextlib
import itertools
import json
import os
import re
import sqlite3
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1]), str(HERE.parent)]
from machine import timing  # noqa: E402

OURS = ('message_seal.py', 'timing.py', 'holds.py', 'write_turns.py', 'test_growth.py')
TEST = 'a test'
Hold = collections.namedtuple('Hold', 'holder steps cpu seconds statements worst thread')  # worst: (steps, place, statement) of the dearest


def place():
    """(file, line, function) of the code that sent this statement."""
    frame = sys._getframe(1)
    while frame.f_back and (not frame.f_code.co_filename.startswith(str(HERE.parents[1])) or frame.f_code.co_filename.endswith(OURS)):
        frame = frame.f_back
    return Path(frame.f_code.co_filename), frame.f_lineno, frame.f_code.co_name


def writer():
    """Who holds the lock, as the "slow database write" line in a Machine's log names it with its file; TEST for what a test writes itself."""
    file, _, function = place()
    return TEST if HERE.parent in file.parents else f'{file.stem}.{function}'


@contextlib.contextmanager
def watched(told, every=100):
    """told(Hold) for each write transaction the app's connections end while this is on; its first write counts whole."""
    base, was = timing.StoreConnection, {}

    def swap(name, new):
        was[name] = base.__dict__.get(name)
        setattr(base, name, new)

    def ask(name):
        real = getattr(base, name)

        def run(self, sql, parameters=(), /):
            before = self.__dict__.setdefault('_steps', 0), time.thread_time(), time.monotonic()
            self.__dict__['_before'] = before
            try:
                return real(self, sql, parameters)
            finally:
                holding = self.__dict__.get('_holding')
                if holding:
                    holding['statements'] += 1
                    took = self._steps - before[0]
                    if took >= holding['worst'][0]:
                        holding['worst'] = took, '{0.stem}.{2}:{1}'.format(*place()), ' '.join(sql.split())[:160]
        return run

    def handler(self, look, often):
        turns = itertools.count(1)

        def both():
            self.__dict__['_steps'] = self.__dict__.get('_steps', 0) + every
            return look() if look and not next(turns) % max(1, often // every) else None
        super(base, self).set_progress_handler(both, every)
    started, released, made = base._write_started, base._write_released, base.__init__

    def begin(self, *args, **kwargs):
        made(self, *args, **kwargs)
        with contextlib.suppress(sqlite3.Error):  # the schema's own reading goes by how many tables there are: not counted
            sqlite3.Connection.execute(self, 'SELECT 1 FROM sqlite_master LIMIT 1').fetchone()
        self.set_progress_handler(None, 0)

    def start(self, sql):
        had = self._writer
        started(self, sql)
        if self._writer and not had:
            steps, cpu, at = self.__dict__.get('_before') or (0, time.thread_time(), time.monotonic())
            self.__dict__['_holding'] = {'steps': steps, 'cpu': cpu, 'at': at, 'statements': 0, 'worst': (0, '', ''), 'holder': writer()}

    def release(self):
        holding = self.__dict__.get('_holding')
        released(self)
        if holding and not self._writer:
            self.__dict__['_holding'] = None
            told(Hold(holding['holder'], self._steps - holding['steps'], round(time.thread_time() - holding['cpu'], 3), round(time.monotonic() - holding['at'], 3),
                      holding['statements'], holding['worst'], threading.current_thread().name))
    for name, new in (('__init__', begin), ('set_progress_handler', handler), ('execute', ask('execute')), ('executemany', ask('executemany')),
                      ('_write_started', start), ('_write_released', release)):
        swap(name, new)
    try:
        yield
    finally:
        for name, old in was.items():
            delattr(base, name) if old is None else setattr(base, name, old)


def main():
    folder, out, only = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), re.compile(sys.argv[3] if len(sys.argv) > 3 else '')
    import app_profile
    from operations import ids_of, operations
    found, now = [], ['start']
    with watched(lambda hold: found.append((now[0], *hold)), 1000), contextlib.ExitStack() as after:
        after.callback(lambda: out.write_text(json.dumps(found)))
        app = app_profile.app_of(folder)
        with app_profile.serving(app) as asked:
            for n, (kind, name, call) in enumerate(operations(app, asked, ids_of(app))):
                now[0], began = f'{kind}: {name}', time.monotonic()
                if not only.search(now[0]):
                    continue
                for state in ('first', 'again', 'mail'):
                    if state == 'mail':
                        app_profile.mails(app, 1, 700 + n)
                    before = len(found)
                    with contextlib.suppress(Exception):
                        call()
                    for _, hold in ((None, Hold(*h[1:])) for h in found[before:]):
                        if hold.steps > 200_000 or hold.cpu > .3:
                            print(f'{now[0]} ({state}): {hold.holder} {hold.steps:,} steps, {hold.cpu} s CPU, {hold.statements} statements; most: {hold.worst[0]:,} {hold.worst[1]}', flush=True)
                if time.monotonic() - began > 20:
                    print(f'  .. {now[0]} took {time.monotonic() - began:.0f} s', flush=True)
                out.write_text(json.dumps(found))
    print('done', flush=True)
    os._exit(0)


if __name__ == '__main__':
    main()
