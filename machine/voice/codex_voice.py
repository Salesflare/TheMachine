"""Talking on the person's own ChatGPT plan, on a self-hosted Machine (docs/talk-live.md, Through Codex): OpenAI's own Codex program, as OpenAI
publishes it, holds the call, and The Machine answers in it. `voice_codex` in config.json: on by default, for self-hosted Machines only.

- The program is one version (VERSION), checked against the checksum OpenAI published (FILES) and never changed. It is told our own name.
- Its sign-in is its own. Nothing here opens, copies or passes on what it keeps: it says itself whether it is signed in (`account/read`), and
  signs in itself (`account/login/start`). The sign-in of a Codex that is here already is used where it is; else it gets a folder of ours.
- Only its voice is used. The agent in it starts a turn at each question, which is stopped at once (`turn/started`), and has nowhere to send one
  (NOWHERE): so neither the question nor the person's own Codex instructions go to it. It has no tools, no shell, no files and no web. The person's
  own tool servers never start, and their settings, which can hold keys, are never asked for or opened here (CLEARED). What the voice asks
  goes to Chat (machine/app/talk_codex.py), whose answer is given back to be said.
- It runs only while somebody talks or signs in, and for a moment when Settings opens, to say which voice they picked in ChatGPT (`Program.voice`)."""
from __future__ import annotations

import hashlib
import json
import logging
import os
import platform
import re
import shutil
import subprocess
import tarfile
import threading
import time
import urllib.request
from pathlib import Path

from machine import feature_flags, gpt_live

LOG = logging.getLogger('personal-assistant')
FLAG = 'voice_codex'
VERSION = '0.180.0'
URL = 'https://github.com/openai/codex/releases/download/rust-v{version}/{name}.tar.gz'
# {(system, processor): (its file, the size and SHA-256 OpenAI published with the release, the SHA-256 of the program in it)}
FILES = {
    ('linux', 'x86_64'): ('codex-app-server-x86_64-unknown-linux-musl', 96185472, 'b753c409f23441075a02d01a30903f6f81297e85af0a2e53c6caed366800ce2b',
        '05cae16f659b69f0e5f2c485c332f7b10e93bb4bc055cb7bf82d7f2dc1f0c313'),
    ('linux', 'arm64'): ('codex-app-server-aarch64-unknown-linux-musl', 97511478, '4656fb9d58c4d1c575bca6562511eb20dbe752424a740b11a524fd2de6f90f38',
        'ef31084558533299f56ba6e24ad9cc512e73da10850d5872a155c38c8b8213e2'),
    ('darwin', 'x86_64'): ('codex-app-server-x86_64-apple-darwin', 99750090, '3feef37932dac756babee8fd44d63cbf497d3d79de472a18e2c4d6b722c74f99',
        '67249598fc74328daf84ebfb9a9565a483f0ae2a608f87691900ec059e458eec'),
    ('darwin', 'arm64'): ('codex-app-server-aarch64-apple-darwin', 92134505, 'a3e24bf28f46ec8f3db82a2a3aa64d1325da4134091a47f7b1c09fe12be28e5e',
        '8144612c4c284301bc974923af803078b97d13a98a84ae0c326e2bd34752ed89'),
    ('windows', 'x86_64'): ('codex-app-server-x86_64-pc-windows-msvc.exe', 105433151, 'f184b8212ab60f6e9c392e1c4f821cf1303cc5de807bfa46b6aaddad9f78e9ba',
        '18a9ac0a102050885511ed79ddf52617c18343a04a10887230f542ab410a4ccc'),
    ('windows', 'arm64'): ('codex-app-server-aarch64-pc-windows-msvc.exe', 96651037, '0e9406bd44ed43609ee84dc5e277dd5721125738bdec18323ba66ea690f1999a',
        'c8ebca18b32f83a8afb0ab0de73c2eee78387127c84059291bc8e134557f2a22'),
}
ROOM = 800_000_000       # bytes free before it is downloaded: the file and what is in it
UNPACKED = 600_000_000   # bytes, at most, of the program
# Everything of the program that isn't the voice
OFF = ('shell_tool', 'unified_exec', 'view_image', 'apps', 'plugins', 'multi_agent', 'goals', 'sleep_tool', 'image_generation', 'skill_search', 'skill_mcp_dependency_install',
       'tool_suggest', 'browser_use', 'browser_use_external', 'browser_use_full_cdp_access', 'computer_use', 'in_app_browser', 'hooks', 'code_mode_host', 'shell_snapshot',
       'auth_elicitation', 'tool_call_mcp_elicitation', 'guardian_approval', 'daemon_auto_start')
NOWHERE = 'http://127.0.0.1:0/v1'   # where the program's agent would send its turns: nothing can listen on port 0. It fails at once, so no call waits on it
# The program joins its settings in layers: theirs, those of the folder it works in, then what it is started with. A list in the middle one replaces
# their table of tool servers, and the empty table after it is what stays. Were one to start all the same, the call ends (Call.event)
CLEARED = 'mcp_servers = []\n'
CALLS, LISTENS = 'https://chatgpt.com/backend-api/codex', 'https://api.openai.com/v1'   # the program's own addresses for the voice, which stay as they are
# The model of its agent, which never gets a turn: one that doesn't exist. With this list the program doesn't ask OpenAI for the real one first, which took 5 seconds
MODEL = {'slug': 'none', 'display_name': 'none', 'supported_reasoning_levels': [], 'shell_type': 'disabled', 'visibility': 'none', 'supported_in_api': False, 'priority': 0,
         'support_verbosity': False, 'truncation_policy': {'mode': 'bytes', 'limit': 1000}, 'experimental_supported_tools': [], 'base_instructions': 'Reply with nothing.'}
# What it needs of the environment: never a key that may be there
KEEPS = ('PATH', 'HOME', 'LANG', 'LC_ALL', 'TMPDIR', 'TEMP', 'TMP', 'USERPROFILE', 'APPDATA', 'LOCALAPPDATA', 'SystemRoot', 'SYSTEMROOT', 'DBUS_SESSION_BUS_ADDRESS',
         'XDG_RUNTIME_DIR', 'HTTPS_PROXY', 'https_proxy', 'NO_PROXY', 'no_proxy', 'SSL_CERT_FILE', 'SSL_CERT_DIR')
ANSWER = 20          # seconds for one answer of the program
CONNECT = 25         # until the voice is there
SIGN_IN = 900        # a code stays good this long
LEASE = 180          # seconds a sign-in waits on after the page last looked: a phone stops the page while they sign in on another one
PIECE = 1200         # bytes given to the voice at once
USED_UP = 'Your ChatGPT plan has nothing left for talking right now. Try again later. Typing keeps working.'
REFUSED = 'OpenAI didn’t start the call. Try again later. Typing keeps working.'
BROKEN = 'Talking through Codex doesn’t work right now. Typing keeps working.'
FREE = 'Talking needs a paid ChatGPT plan, and yours is the free one. Typing keeps working.'
SIGNED_OUT = 'Codex is no longer signed in to ChatGPT. Press the voice button again to sign in.'
UNFINISHED = 'The sign-in didn’t finish. Try again.'
NO_CODES = 'ChatGPT doesn’t allow signing in with a code yet. Allow it in ChatGPT, under Settings, Security. For a company account, its admin does that.'
LOST = {'used_up': USED_UP, 'refused': REFUSED, 'broken': BROKEN, 'free': FREE, 'signed_out': SIGNED_OUT}


def on(config):
    """Whether this Machine talks through Codex: only a self-hosted one, on a computer the program is made for."""
    config = config or {}
    return feature_flags.on(config, FLAG) and not config.get('manage_url') and bool(config.get('database')) and made_for() in FILES


def first(config):
    """Whether Chat's voice goes this way: a flag somebody set goes before their own key (a trial, which leaves the key as it is), else only without one."""
    return on(config) and (config.get(FLAG) is True or not gpt_live.ready(config))


def made_for():
    machine = platform.machine().lower()
    return platform.system().lower(), {'amd64': 'x86_64', 'aarch64': 'arm64'}.get(machine, machine)


def folder(config):
    return Path(config['database']).expanduser().parent / 'codex-voice'


def program(config):
    """The program's own place here, whether it is there yet or not."""
    return folder(config) / VERSION / FILES[made_for()][0]


def lists(config):
    """Where this version of the program keeps its own lists, apart from those of a Codex that is here."""
    return program(config).parent / 'lists'


def megabytes():
    return round(FILES[made_for()][1] / 1_000_000)


def homes(config):
    """Where a sign-in may be: that of a Codex on this computer, then ours."""
    theirs = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex')
    return [*([theirs] if theirs.is_dir() else []), folder(config) / 'home']


def download(config, progress=lambda done, total: None, opener=urllib.request.urlopen):
    """The program, from OpenAI's release and checked before anything opens it. Raises RuntimeError with words for the owner."""
    name, size, digest, _ = FILES[made_for()]
    place = program(config)
    if place.exists():
        return
    place.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    packed, part = place.parent / 'program.tar.gz.part', place.parent / 'program.part'
    if shutil.disk_usage(place.parent).free < ROOM:
        raise RuntimeError('There isn’t enough free space on this computer for Codex.')
    try:
        found, done = hashlib.sha256(), 0
        with opener(urllib.request.Request(URL.format(version=VERSION, name=name), headers={'User-Agent': 'TheMachine'}), timeout=60) as answer, open(packed, 'wb') as out:
            while done <= size and (chunk := answer.read(1 << 20)):
                out.write(chunk)
                found.update(chunk)
                done += len(chunk)
                progress(done, size)
        if done != size or found.hexdigest() != digest:
            raise RuntimeError('Codex didn’t download correctly. Try again.')
        with tarfile.open(packed, 'r:gz') as files:
            inside = files.getmember(name)
            if not inside.isfile() or inside.size > UNPACKED:
                raise RuntimeError('Codex didn’t download correctly. Try again.')
            with files.extractfile(inside) as source, open(part, 'wb') as out:
                shutil.copyfileobj(source, out, 1 << 20)
        part.chmod(0o700)
        part.replace(place)   # it gets its name only once it is whole
    except (OSError, KeyError, tarfile.TarError) as error:
        LOG.warning('codex voice download failed error=%s', type(error).__name__)
        raise RuntimeError('Codex couldn’t be downloaded. Check the internet connection, then try again.') from error
    finally:
        packed.unlink(missing_ok=True)
        part.unlink(missing_ok=True)
    for old in folder(config).iterdir():   # an earlier version of it
        if old.is_dir() and old.name != VERSION and re.fullmatch(r'\d+\.\d+\.\d+', old.name):
            shutil.rmtree(old, ignore_errors=True)


def whole(config):
    """Whether the program here is still the one OpenAI published: looked at before every start."""
    try:
        with open(program(config), 'rb') as file:
            if hashlib.file_digest(file, 'sha256').hexdigest() == FILES[made_for()][3]:
                return True
    except OSError:
        return False
    LOG.warning('codex voice program is not the published one: removed')
    program(config).unlink(missing_ok=True)
    return False


class Gone(Exception):
    """The program didn't answer, or ended. reason: a word of LOST."""

    def __init__(self, reason='broken'):
        super().__init__(reason)
        self.reason = reason


class Program:
    """The program while it runs: what it is asked over its own channel, and what it tells (on_event(method, params))."""

    def __init__(self, config, home, on_event=lambda method, params: None, popen=subprocess.Popen):
        self.on_event, self.lock, self.count, self.waits, self.over = on_event, threading.Lock(), 0, {}, False
        work, state = folder(config) / 'work', lists(config)
        for made in (work, state, *([home] if folder(config) in home.parents else [])):
            made.mkdir(parents=True, exist_ok=True, mode=0o700)
        self.work, models = work, program(config).parent / 'models.json'
        models.write_text(json.dumps({'models': [MODEL]}), encoding='utf-8')
        told = {'model_provider': 'openai', 'model_catalog_json': str(models), 'openai_base_url': NOWHERE, 'experimental_realtime_webrtc_call_base_url': CALLS, 'experimental_realtime_ws_base_url': LISTENS,
                'web_search': 'disabled', 'sqlite_home': str(state)}   # sqlite_home: this version writes its lists here, never into those of the Codex that is here
        (work / '.codex').mkdir(exist_ok=True, mode=0o700)
        (work / '.codex' / 'config.toml').write_text(CLEARED, encoding='utf-8')
        flags = [x for key, value in told.items() for x in ('-c', f'{key}={json.dumps(value)}')] + [x for name in OFF for x in ('-c', f'features.{name}=false')]
        flags += ['-c', 'mcp_servers={}', '-c', 'projects={%s={trust_level="trusted"}}' % json.dumps(str(work), ensure_ascii=False)]   # its own folder: only then are the settings there read
        if not whole(config):
            raise Gone()
        more = {'start_new_session': True} if os.name == 'posix' else {'creationflags': getattr(subprocess, 'CREATE_NO_WINDOW', 0)}
        self.process = popen([str(program(config)), '--listen', 'stdio://', *flags], cwd=work, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                             text=True, encoding='utf-8', bufsize=1, env={**{k: os.environ[k] for k in KEEPS if k in os.environ}, 'CODEX_HOME': str(home)}, **more)
        threading.Thread(target=self._read, name='codex-voice', daemon=True).start()
        try:
            self.ask('initialize', {'clientInfo': {'name': 'the_machine', 'title': 'The Machine', 'version': '1'}, 'capabilities': {'experimentalApi': True}})
            self.tell({'method': 'initialized'})
        except Gone:
            self.close()   # nobody has it: it would go on running
            raise

    def _read(self):
        try:
            for line in self.process.stdout:
                try:
                    said = json.loads(line)
                except ValueError:
                    continue
                if 'method' not in said:
                    if waits := self.waits.pop(said.get('id'), None):
                        waits[1].append(said)
                        waits[0].set()
                elif said.get('id') is not None:   # it asks for a tool, a file or a yes: never from here
                    self.tell({'id': said['id'], 'error': {'code': -32601, 'message': 'not here'}})
                else:
                    self.on_event(said['method'], said.get('params') or {})
        except (OSError, ValueError):
            pass
        self.process.stdout.close()
        self.over = True
        for event, _ in list(self.waits.values()):
            event.set()
        self.on_event('over', {})

    def tell(self, message):
        try:
            with self.lock:
                self.process.stdin.write(json.dumps(message) + '\n')
                self.process.stdin.flush()
        except (OSError, ValueError):
            raise Gone() from None

    def send(self, method, params):
        """Asked without waiting for what it says: from the thread that reads, and where nothing hangs on it."""
        with self.lock:
            self.count += 1
            number = self.count
        self.tell({'id': number, 'method': method, 'params': params})
        return number

    def ask(self, method, params=None, seconds=ANSWER):
        event, answer = threading.Event(), []
        with self.lock:
            self.count += 1
            number = self.count
        self.waits[number] = event, answer
        self.tell({'id': number, 'method': method, 'params': params or {}})
        if self.over or not event.wait(seconds) or not answer:
            self.waits.pop(number, None)
            raise Gone()
        if error := answer[0].get('error'):
            raise Gone(refusal(error))
        return answer[0].get('result') or {}

    def signed_in(self):
        """Whether it has a ChatGPT sign-in: an API key can't do this voice."""
        account = self.ask('account/read').get('account') or {}
        self.free = account.get('planType') == 'free'
        return account.get('type') == 'chatgpt'

    def voice(self):
        """The name of the voice they picked in ChatGPT, or ''. The call speaks with that one: this version takes none of ours, and can only change it for ChatGPT too."""
        found = self.ask('account/voiceSettings/read')
        names = {v.get('voice'): v.get('name') for v in found.get('voices') or [] if isinstance(v, dict)}
        return ' '.join(str(names.get(found.get('selected')) or '').split())[:40]

    def close(self, wait=False):
        """It ends by itself once nobody is on its channel. What it still says then is for nobody. wait: until it has."""
        self.on_event = lambda method, params: None
        def end():
            try:
                self.process.stdin.close()
            except (OSError, ValueError):
                pass
            try:
                self.process.wait(5)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait()
        if wait:
            end()
        else:
            threading.Thread(target=end, daemon=True).start()


def refusal(error):
    """OpenAI's or the program's own words for why not, as a word of LOST: they are never shown or kept."""
    said = json.dumps(error).lower()
    if 'usage limit' in said or 'usagelimit' in said or 'usage_limit' in said or 'insufficient_quota' in said or 'out of credits' in said:
        return 'used_up'
    if '401' in said or 'unauthorized' in said or 'not logged in' in said or 'token_expired' in said or 'sign in again' in said:
        return 'signed_out'
    return 'refused' if re.search(r'\b(403|429|5\d\d)\b|forbidden|not (?:available|supported|allowed)', said) else 'broken'


def signed_in(config, on_event=lambda method, params: None, start=Program):
    """The program, running where it is signed in, or None."""
    begun = lists(config) / 'begun'
    if not begun.exists():
        # It lists every conversation in the folder it is started on, once, when it has no lists yet: 20 seconds and more for a Codex in daily use, and a
        # list of what the person talks about with it. So it makes its lists on an empty folder first, and never reads theirs
        shutil.rmtree(lists(config), ignore_errors=True)
        start(config, program(config).parent / 'empty').close(wait=True)
        begun.touch()
    for home in homes(config):
        if home.parent == folder(config) and not home.exists():
            continue   # it never signed in there
        try:
            found = start(config, home, on_event)
        except Gone:   # settings there that this version can't read: ours is next
            continue
        try:
            if found.signed_in():
                return found
        except Gone:
            pass
        found.close()
    return None


def used_up(limits):
    """Whether the plan's own meter says there is nothing left."""
    limits = limits.get('rateLimits') or {}
    windows = [limits.get(k) or {} for k in ('primary', 'secondary')]
    return bool(limits.get('rateLimitReachedType')) or any((w.get('usedPercent') or 0) >= 100 for w in windows) and not (limits.get('credits') or {}).get('hasCredits')


class Call:
    """One conversation's way to the voice (`ask` as gpt_live.Direct's): the program runs from its start to its end."""

    def __init__(self, config, session, start=signed_in):
        self.config, self.session, self.start = config, session, start
        self.found = self.thread = None
        self.answer, self.sdp, self.ended, self.closing = threading.Event(), '', '', False

    def ask(self, request, timeout=ANSWER):
        if request['method'] == 'start':
            return {'secret': 'none', 'via': 'live', 'model': 'codex ' + VERSION} if self.found or self.ready() else {'error': 'unavailable', 'reason': 'auth'}
        return self.create(request['sdp']) if request['method'] == 'offer' else {'ok': True}

    def ready(self):
        """The program is on and signed in. What is asked of it before the call goes on meanwhile, so the call starts sooner."""
        try:
            self.found = self.start(self.config, self.event)
        except (Gone, OSError):
            self.found = None
        if self.found:
            self.opened = threading.Event()
            threading.Thread(target=self._open, daemon=True).start()
        return bool(self.found)

    def _open(self):
        try:
            if used_up(self.found.ask('account/rateLimits/read')):
                self.ended = 'used_up'
                return
            made = self.found.ask('thread/start', {'model': MODEL['slug'], 'cwd': str(self.found.work), 'ephemeral': True, 'environments': [], 'sandbox': 'read-only', 'approvalPolicy': 'never', 'dynamicTools': [],
                                                   'baseInstructions': 'Reply with nothing.', 'developerInstructions': ''})
            self.thread = made['thread']['id']
        except Gone as gone:
            self.ended = self.ended or gone.reason
        except (KeyError, TypeError):
            self.ended = 'broken'
        finally:
            self.opened.set()

    def event(self, method, params):
        if method == 'turn/started':   # its own agent, at every question: stopped before it does a thing
            try:
                self.found.send('turn/interrupt', {'threadId': params.get('threadId'), 'turnId': (params.get('turn') or {}).get('id')})
            except Gone:
                pass
        elif method == 'mcpServer/startupStatus/updated':   # one of their tool servers, which CLEARED keeps out
            self.ended = self.ended or 'broken'
            self.answer.set()
        elif method == 'thread/realtime/sdp':
            self.sdp = str(params.get('sdp') or '')
            self.answer.set()
        elif method in ('thread/realtime/error', 'thread/realtime/closed', 'over') and not self.closing:
            self.ended = self.ended or (refusal(params) if method == 'thread/realtime/error' else 'broken' if method == 'over' else 'refused')
            self.answer.set()

    def create(self, sdp):
        """The call, or why there is none: {'sdp'} or {'error', 'reason', 'why'}."""
        self.opened.wait(CONNECT)
        if self.thread and not self.ended:
            try:
                self.found.ask('thread/realtime/start', {'threadId': self.thread, 'outputModality': 'audio', 'version': 'v3',
                                                         'includeStartupContext': False, 'clientManagedHandoffs': True, 'delegationAckFiller': True, 'transport': {'type': 'webrtc', 'sdp': sdp},
                                                         'prompt': self.session['instructions']}, CONNECT)
                self.answer.wait(CONNECT)
            except Gone as gone:
                self.ended = self.ended or gone.reason
        if self.sdp and not self.ended:
            return {'sdp': self.sdp[:gpt_live.MAX_SDP]}
        reason = self.ended or 'broken'
        if reason in ('broken', 'refused') and getattr(self.found, 'free', False):   # OpenAI answers a free plan with "not found"; asked each time, for the day it may
            reason = self.ended = 'free'
        return {'error': 'unavailable', 'reason': reason, 'why': LOST[reason]}

    def say(self, text):
        """Given to the voice: something to say, or how to say it."""
        if self.ended or not self.thread:
            raise Gone(self.ended or 'broken')
        self.found.ask('thread/realtime/appendSpeech', {'threadId': self.thread, 'text': text})

    def why(self):
        """Closed without this page: why, in a sentence, or None when nothing here knows."""
        return LOST.get(self.ended)

    def close(self):
        self.closing = True
        found, self.found = self.found, None
        if found:
            try:
                if self.thread:
                    found.send('thread/realtime/stop', {'threadId': self.thread})
            except Gone:
                pass
            found.close()


def instructions(given):
    """What the voice is told: as on GPT-Live, and that what it is given back is for them."""
    return given + ('\n\nThe backend doesn’t talk to you: it gives you what to say or read next, one thing at a time. Do that at once, once, and add nothing before or after it. '
                    'Never say aloud that you were told to. Text between <say> and </say> you read exactly as written.\n'
                    'It takes a few seconds. When you hand something over, say two to four words that you heard them, each time others: "Okay, one second.", "Right.", "Hm, let me see.", '
                    '"Good question." Nothing else until it comes back: not what they asked for, and never that you send, change, find or do it. You don’t know that yet, and it may not happen.\n'
                    'Hand over every question about one of their to-dos, a person or a subject, also when they go back to one and you think you know the answer: what they see on the screen has to go along. '
                    'Never offer or promise something by yourself. They say yes to something you said: hand that over too.')


class Setup:
    """What is still missing before the first call, one step at a time: view() is {'step': 'get' (with mb), 'getting' (with percent), 'sign_in' (with url, and
    code when they sign in on another device), 'ready' or 'failed' (with why)}. The program signs in by itself, and says when it is done."""

    def __init__(self, config, get=download, start=Program):
        self.config, self.get, self.start = config, get, start
        self.lock, self.state, self.signing, self.looked = threading.Lock(), {}, None, time.monotonic()

    def view(self):
        with self.lock:
            state, self.looked = dict(self.state), time.monotonic()
        if state.get('step') in ('getting', 'sign_in', 'ready', 'failed'):
            return state
        return {'step': 'sign_in'} if program(self.config).exists() else {'step': 'get', 'mb': megabytes()}

    def _set(self, **state):
        with self.lock:
            self.state = state

    def forget(self):
        """The next look starts over."""
        self._end()
        self._set()

    def leave(self):
        """The panel closed. A download goes on, and then no sign-in starts."""
        self.looked = float('-inf')
        if self.state.get('step') != 'getting':
            self.forget()

    def watched(self):
        return time.monotonic() - self.looked < LEASE

    def _end(self):
        with self.lock:
            signing, self.signing = self.signing, None
        if signing:
            signing.close()

    def fetch(self, here):
        """The one press: download it, and then the sign-in where one is needed."""
        with self.lock:
            if self.state.get('step') == 'getting':
                return
            self.state, self.looked = {'step': 'getting', 'percent': 0}, time.monotonic()

        def work():
            try:
                self.get(self.config, lambda done, total: self._set(step='getting', percent=done * 100 // total))
                if found := signed_in(self.config, start=self.start):
                    found.close()
                    self._set(step='ready')
                elif self.watched():
                    self.sign_in(here)
                else:
                    self._set()
            except RuntimeError as error:
                self._set(step='failed', why=str(error))
            except (Gone, OSError) as error:
                LOG.warning('codex voice setup failed error=%s', type(error).__name__)
                self._set(step='failed', why=BROKEN)
        threading.Thread(target=work, name='codex-voice-get', daemon=True).start()

    def sign_in(self, here):
        """here: their browser is on this computer, so the sign-in comes back by itself; else with a code they enter at its page."""
        self._end()
        self.looked = time.monotonic()

        def event(method, params):
            if method == 'account/login/completed':
                self._set(**({'step': 'ready'} if params.get('success') is True else {'step': 'failed', 'why': UNFINISHED}))
                self._end()
            elif method == 'over':   # it ended by itself
                self._set(step='failed', why=BROKEN)
        try:
            signing = self.start(self.config, folder(self.config) / 'home', event)
        except Gone:
            return self._set(step='failed', why=BROKEN)
        with self.lock:
            self.signing = signing
        try:
            made = signing.ask('account/login/start', {'type': 'chatgpt' if here else 'chatgptDeviceCode'})
            url = str(made.get('authUrl') or made.get('verificationUrl') or '')
            if not url.startswith('https://auth.openai.com/'):
                raise Gone()
        except Gone:
            self._end()
            return self._set(step='failed', why=BROKEN if here else NO_CODES)
        with self.lock:
            if self.signing is not signing:   # it finished meanwhile
                return
            self.state = {'step': 'sign_in', 'url': url, **({'code': str(made.get('userCode') or '')[:20]} if not here else {})}
        until = time.monotonic() + SIGN_IN

        def wait():
            while self.signing is signing and self.watched() and time.monotonic() < until:
                time.sleep(1)
            if self.signing is signing:
                self.forget()
        threading.Thread(target=wait, name='codex-voice-sign-in', daemon=True).start()
