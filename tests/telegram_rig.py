"""A made-up Telegram and an app that can be killed at any point, for tests/test_telegram_killed.py. Telegram is a process of its own, so what it
took and what still waits there outlives the app. The app is another one: the bot's reader, its chat, delivery and the outbox, with a
stand-in for the model and for mail. kill=n ends it, as a power cut would, at the nth thing that lasts: a call to Telegram about to go or just
answered, a change saved, a turn of the model. Made-up ids, tokens and words only; nothing outside this computer is reached."""
import contextlib
import http.server
import json
import os
import signal
import socket
import threading
import time
import traceback
import urllib.error
import urllib.request
from unittest import mock

from machine import main as machine_main
from machine.app import telegram_chat, telegram_taps
from machine.delivery import deliver, telegram_bot as bot
from machine.ai import photo_reading
from machine.voice import voice_notes

OWNER, OURS, THEIRS = '1000001', '67890:our_own_made_up_token_0123', '12345:openclaws_made_up_token'
JPEG = b'\xff\xd8\xffmade up'
COUNTED = ('telegram', 'telegram-chat', 'telegram-voice', 'delivery')  # whose points count: the rest only looks


# ---------------------------------------------------------------- Telegram
class Telegram:
    """What each bot got, sent and still holds. `faults`: [[method, times, how, value]], used in order."""

    def __init__(self):
        self.lock, self.bots, self.faults, self.calls = threading.Lock(), {}, [], []

    def bot(self, token):
        return self.bots.setdefault(token, {'news': [], 'messages': {}, 'last': 100})

    def method(self, token, method, params):
        me = self.bot(token)
        if method == 'getUpdates':
            me['news'] = [u for u in me['news'] if u['update_id'] >= params.get('offset', 0)]
            return me['news'][:100]
        if method == 'sendMessage':
            me['last'] += 1
            me['messages'][str(me['last'])] = {'text': params['text'], 'markup': params.get('reply_markup'), 'at': time.time()}
            return {'message_id': me['last']}
        if method in ('editMessageText', 'editMessageReplyMarkup'):
            shown = me['messages'].setdefault(str(params['message_id']), {})
            shown['markup'] = params.get('reply_markup')
            if 'text' in params:
                shown['text'] = params['text']
            return {'message_id': params['message_id']}
        if method == 'getFile':
            return {'file_path': params['file_id']}
        return True

    def fault(self, method):
        for found in self.faults:
            if found[0] == method and found[1] > 0:
                found[1] -= 1
                return found[2], found[3]
        return None, None


def telegram():
    """(address, stop): the made-up Telegram in its own process."""
    listening = socket.create_server(('127.0.0.1', 0), backlog=64)
    port, pid = listening.getsockname()[1], os.fork()
    if pid:
        listening.close()

        def stop():
            os.kill(pid, signal.SIGKILL)
            os.waitpid(pid, 0)
        return f'http://127.0.0.1:{port}', stop
    try:
        it = Telegram()

        class Handler(http.server.BaseHTTPRequestHandler):
            def answer(self, code, data):
                with contextlib.suppress(OSError):
                    self.send_response(code)
                    self.send_header('Content-Length', str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)

            def do_GET(self):
                self.answer(200, JPEG if 'photo' in self.path else b'made-up sound')

            def do_POST(self):
                params = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                if self.path == '/control':  # the test's: news for a bot, faults to come, or how it all is
                    with it.lock:
                        for token, updates in (params.get('news') or {}).items():
                            it.bot(token)['news'] += updates
                        it.faults += params.get('faults') or []
                        return self.answer(200, json.dumps({'bots': it.bots, 'calls': it.calls}).encode())
                _, token, method = self.path.split('/')
                token = token[3:]
                with it.lock:
                    it.calls.append([token, method])
                    how, value = it.fault(method)
                    if how == 'code':
                        return self.answer(value, json.dumps({'description': 'made up', 'parameters': {'retry_after': .2} if value == 429 else {}}).encode())
                if how == 'slow':
                    time.sleep(value)
                until = time.time() + (.1 if method == 'getUpdates' else 0)
                while True:
                    with it.lock:
                        result = it.method(token, method, params)
                    if result or time.time() >= until:
                        break
                    time.sleep(.01)
                if how == 'lost':  # it went through and its answer never came
                    self.close_connection = True
                    return self.connection.shutdown(socket.SHUT_RDWR)
                self.answer(200, json.dumps({'ok': True, 'result': result}).encode())

            def log_message(self, *_):
                pass
        server = http.server.ThreadingHTTPServer(('127.0.0.1', port), Handler, bind_and_activate=False)
        server.socket.close()
        server.socket, server.daemon_threads = listening, True
        server.serve_forever()
    finally:
        os._exit(0)


def control(address, **what):
    request = urllib.request.Request(address + '/control', data=json.dumps(what).encode())
    with urllib.request.urlopen(request, timeout=10) as answer:
        return json.loads(answer.read())


# ---------------------------------------------------------------- the app
class Stop:
    """The app's stop, with waits a hundredth as long."""

    def __init__(self):
        self.event = threading.Event()
        self.is_set, self.set = self.event.is_set, self.event.set

    def wait(self, seconds=0):
        return self.event.wait(min(seconds or 0, max(.02, seconds / 100)))


class Mail:
    """A mailbox: what went out, one line each, and a look at whether one did."""

    def __init__(self, file):
        self.file = file

    def preflight(self, _action):
        return None

    def send(self, action, job):
        with self.file.open('a') as out:
            out.write(json.dumps({'job': job['id'], 'body': action['body'], 'to': action['to']}) + '\n')
        return {'message_id': 'mail-' + job['id']}

    def reconcile(self, _action, job):
        return {'message_id': 'mail-' + job['id']} if any(m['job'] == job['id'] for m in lines(self.file)) else {}


def lines(file):
    return [json.loads(line) for line in file.read_text().splitlines()] if file.exists() else []


def start(root, address, config, kill=0):
    """The app in a process of its own: its pid. It ends with 9 at point `kill`, and writes the points it passes to root/points."""
    pid = os.fork()
    if pid:
        return pid
    try:
        serve(root, address, config, kill)
    except BaseException:  # noqa: BLE001 - the test only sees its exit code
        traceback.print_exc()
    finally:
        os._exit(1)


def serve(root, address, config, kill):
    points, mutex = (root / 'points').open('a', buffering=1), threading.Lock()
    passed = [0]

    def point(name):
        if threading.current_thread().name not in COUNTED:
            return
        with mutex:
            passed[0] += 1
            points.write(f'{threading.current_thread().name}: {name}\n')
            if passed[0] == kill:
                os._exit(9)

    bot.API, bot.SILENT, bot.QUICK = address, .2, .5
    telegram_taps.WAIT, telegram_chat.GATHER = 1, .05
    call, fetched, opened = bot.call, bot.fetched, urllib.request.urlopen

    def urlopen(request, **kw):
        if (root / 'offline').exists():
            raise urllib.error.URLError(OSError(101, 'Network is unreachable'))
        return opened(request, **kw)

    def called(config_, method, params, timeout=None):
        if method in ('getUpdates', 'sendChatAction'):
            found = call(config_, method, params, timeout)
            if found and method == 'getUpdates':
                point('news in')
                if (at := root / 'at-news').exists():  # the app is stopped, or OpenClaw comes back, just as something came
                    app.stop.set() if at.read_text() == 'stop' else (root / 'openclaw-runs').touch()
                    at.unlink()
            return found
        point('before ' + method)
        if (at := root / 'offline-at').exists() and at.read_text() == 'before ' + method:
            (root / 'offline').touch()
        found = call(config_, method, params, timeout)
        point('after ' + method)
        return found

    def file(config_, file_id):
        data = fetched(config_, file_id)
        point('file in')
        return data

    app = object.__new__(machine_main.App)
    app.store, app.stop = machine_main.Store(root / 'events.sqlite'), Stop()
    app.config = config
    connect = app.store.connect

    @contextlib.contextmanager
    def connected():
        with connect() as db:
            before = db.total_changes
            yield db
            changed = db.total_changes != before
        if changed:
            point('saved')

    def model(_config, prompt):
        point('model asked')
        time.sleep(.03)
        asked = prompt.rsplit('\n', 12)
        words = next((w for line in reversed(asked) for w in ('ALPHA', 'BRAVO', 'BOOK', 'PHOTO', 'SOUND') if w in line), 'nothing')
        point('model answered')
        return json.dumps({'is': 'work'} if words == 'BOOK' else {'is': 'question', 'answer': 'Answer to ' + words})

    app.ask_model, app.whatsapp_photo_models = model, lambda: [None]
    app.reply_wakes = {}
    app.wake_approved_reply = lambda *_: None
    patches = [mock.patch.object(urllib.request, 'urlopen', urlopen), mock.patch.object(bot, 'call', called), mock.patch.object(bot, 'fetched', file),
               mock.patch.object(app.store, 'connect', connected), mock.patch.object(telegram_taps.openclaw_gateway, 'running', lambda _config: (root / 'openclaw-runs').exists()),
               mock.patch.object(photo_reading, 'describe', lambda *_a, **_k: ('A made-up photo', 'PHOTO')), mock.patch.object(voice_notes, 'way', lambda *_: 'local'),
               mock.patch.object(voice_notes, 'here', lambda *_: 'What about SOUND?'), mock.patch.object(deliver, 'in_hours', lambda *_: True),
               mock.patch.object(deliver, 'delivery_time', lambda *_a, **_k: None), mock.patch.object(deliver.notify, 'calm_reason', lambda *_: None)]
    for patch in patches:
        patch.start()
    mail = Mail(root / 'mail')

    def delivery():
        while not app.stop.is_set():
            for step in (lambda: app.feedback_prompt_step(), lambda: deliver.deliver(app.store, app.config), lambda: app.action_step(mail)):
                try:
                    step()
                except Exception as error:  # noqa: BLE001 - as the app's workers: said, and on
                    print('delivery', type(error).__name__, error, flush=True)
            time.sleep(.03)
    if (root / 'mail-on').exists():
        threading.Thread(target=delivery, name='delivery', daemon=True).start()
    if bot.reads(app.config):
        threading.Thread(target=telegram_taps.listen, args=(app,), name='telegram', daemon=True).start()
    signal.signal(signal.SIGTERM, lambda *_: app.stop.set())
    app.stop.event.wait()
    time.sleep(1)
    os._exit(0)
