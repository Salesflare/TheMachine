#!/usr/bin/env python3
"""Run every Python and Node suite with a disposable HOME and no account configuration.

Each test file runs in its own process with its own HOME, several at once (as many as the computer has cores, at
most 8; THE_MACHINE_TEST_JOBS=1 runs them one by one). A file's output is printed when it's done, in full when it
failed. The tests live in tests/ and run from the repository root. Name files to run only those (with or without tests/):
scripts/test.py test_moving.py tests/test_fleet_dashboard.mjs
The biggest files start first; --in-order starts named files in the order given (CI's shards list theirs longest
first, scripts/test_shards.py)."""
import concurrent.futures
import contextlib
import os
from pathlib import Path
import queue
import shutil
import subprocess
import sys
import tempfile
import threading
import time

ROOT = Path(__file__).resolve().parent.parent
TESTS = ROOT / 'tests'


def openclaw_package(node):
    """OpenClaw beside this node (a global npm install), else wherever the `openclaw` on PATH comes from
    (a per-user install, as on hosted machines)."""
    beside = Path(node).parent.parent / 'lib' / 'node_modules' / 'openclaw'
    if beside.is_dir():
        return None
    found = shutil.which('openclaw')
    for folder in Path(os.path.realpath(found)).parents if found else ():
        if folder.name == 'openclaw' and (folder / 'package.json').exists():
            return str(folder)
    return None


# Files that test Linux-only parts, skipped elsewhere with the reason (macOS runs natively under launchd; on
# Windows The Machine runs inside WSL2, which is Linux, so there only the portable core is tested natively).
BROWSER_VIEWER = 'the browser sign-in runs Chrome in the browser viewer (Xvfb and noVNC), which is Linux-only for now'
SKIP = {
    'test_browser_login.py': {'darwin': BROWSER_VIEWER, 'win32': BROWSER_VIEWER},
}


# On Windows The Machine runs inside WSL2, which is Linux, so the Linux jobs test it. Natively, Windows runs the
# parts that do not depend on the operating system: the portable core, connectors, parsing and the Node helpers.
WINDOWS_NATIVE = {
    'test_portable.py', 'test_install.py', 'test_gateway.py', 'test_profile.py', 'test_connectors.py',
    'test_new_connectors.py', 'test_connector_shortcut.py', 'test_connector_google_meet.py', 'test_connector_teams.py', 'test_connector_trello.py', 'test_github_stripe.py',
    'test_salesflare.py', 'test_salesflare_access.py', 'test_google_broker.py', 'test_mail_grants.py', 'test_discovery.py', 'test_enrichment.py', 'test_email_bodies.py',
    'test_exclusions.py', 'test_gmail_exclusions.py', 'test_ingestion_recovery.py', 'test_android_coalescing.py',
    'test_friends.py', 'test_fleet_free.py', 'test_fleet_brief.py', 'test_fleet_receipts.py', 'test_review_worker.py',
    'test_browser_cdp.py', 'test_browser_login_recovery.py', 'test_android_feed.mjs', 'test_x_paging.mjs',
    'test_taglines.mjs', 'test_telegram_receipt.mjs',
}
IN_WSL2 = 'on Windows The Machine runs inside WSL2 (Linux), which the Linux jobs test'


# The connector suites run with MESSAGE_SEAL_AUDIT=1: commit_page refuses any event whose message text shows in a plain
# field, and a file whose output says so fails. test_message_seal runs them so itself when run on its own.
# Every tests/test_connector_*.py is one by its name; the suites below test connectors too. A connector in connectors/
# without a test_connector_<name>.py of its own names the suite that tests it in SEAL_COVERED_BY (test_message_seal
# checks that every connector is audited).
SEAL_AUDIT_ALSO = (
    'test_connectors', 'test_new_connectors', 'test_x', 'test_linkedin', 'test_whatsapp', 'test_ms_graph', 'test_salesflare', 'test_salesflare_access',
    'test_github_stripe', 'test_email_bodies', 'test_gmail_exclusions', 'test_android_coalescing', 'test_gateway',
    'test_ingestion_recovery',
)
SEAL_COVERED_BY = {
    'github': 'test_github_stripe', 'linkedin': 'test_linkedin', 'rss': 'test_connectors', 'stripe': 'test_github_stripe',
    'x': 'test_x',
}
# Run a second time with message protection on (MESSAGE_PROTECTION_TEST), as nearly every Machine has it: SQL can't
# compare a sealed text or key there and says nothing, so a check can work in its test and never on a Machine
# (Intercom's "answered" did). These decide on what messages, drafts and promises say. A test of theirs that looks a
# text up in SQL itself fails there: read the rows, they open as they are read.
SEALED_TOO = (
    'test_action_outcomes', 'test_bounces', 'test_conversation_todo_reply', 'test_decision_rows', 'test_done_elsewhere', 'test_follow_ups',
    'test_handled_elsewhere', 'test_handled_first', 'test_inbox', 'test_intercom_assignee', 'test_intercom_handled', 'test_intercom_replies',
    'test_outcomes', 'test_promise_before_deadline', 'test_promise_reschedule', 'test_promise_unverified', 'test_promises',
    'test_review_last_look', 'test_review_later_in_chat', 'test_review_split', 'test_send_later', 'test_sent_echo', 'test_slipped',
    'test_todo_message_edits', 'test_todo_own_sources', 'test_voices', 'test_waiting_email', 'test_waiting_followup',
)
# Run with a guard on every plain column of the database: words written to one that should hold codes fail there
# (tests/plain_columns.py). The sandbox's data is the widest.
PLAIN_CHECKED = ('test_sandbox',)
SEAL_AUDIT = tuple(sorted({*SEAL_AUDIT_ALSO, *(file.stem for file in TESTS.glob('test_connector_*.py'))}))
SEAL_LEAK = 'keeps message text in the clear'
LIST_MISSED = 'a list that can never match its column'  # list_types.MISSED
FILE_OPENED = "a database's file opened without SQLite"  # live_files.OPENED


# These start a real OpenClaw Gateway, 1 to 2 GB each: one of them at a time, or two fill a CI slot of 5 GB.
GATEWAYS = frozenset({'test_engine_through_openclaw.py', 'test_experiments_turns.py', 'test_own_loop_eval_openclaw.py',
                      'test_own_loop_eval_openclaw_full.py', 'test_own_loop_eval_openclaw_direct.py'})


def skipped(file):
    if sys.platform == 'win32' and file.name not in WINDOWS_NATIVE:
        return IN_WSL2
    for platforms, reason in SKIP.get(file.name, {}).items():
        if sys.platform.startswith(platforms):
            return reason
    return None


def browsers():
    """Chrome or Chromium, by name on PATH, then where macOS and Windows install them."""
    for name in ('chromium', 'chromium-browser', 'google-chrome-stable', 'google-chrome', 'chrome'):
        if found := shutil.which(name):
            yield found
    if sys.platform == 'darwin':
        yield from ('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium')
    if os.name == 'nt':
        for base in (os.environ.get('PROGRAMFILES'), os.environ.get('PROGRAMFILES(X86)'), os.environ.get('LOCALAPPDATA')):
            if base:
                yield str(Path(base) / 'Google/Chrome/Application/chrome.exe')


def computing(pid, seconds):
    """Whether this process, with those it waited for, used at least a quarter of `seconds` of CPU: it works on a computer
    that is full, and isn't waiting for something that never comes. Linux only, else False."""
    try:
        fields = Path(f'/proc/{pid}/stat').read_text(encoding='utf-8', errors='replace').rpartition(')')[2].split()
        return sum(map(int, fields[11:15])) / os.sysconf('SC_CLK_TCK') >= seconds / 4
    except (OSError, ValueError):
        return False


def execute(command, env, limit, folder):
    """Run one test file: (passed, output, CPU seconds or None). On Linux and macOS the CPU time is the file's own
    process and every process it waited for (a browser, a server), from wait4. A file that is still computing at its
    limit gets it once more: on a full CI runner a long file has less than half a core (2026-12)."""
    if not hasattr(os, 'wait4'):
        try:
            result = subprocess.run(command, cwd=ROOT, env=env, timeout=limit, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    text=True, errors='replace')
            return result.returncode == 0, result.stdout, None
        except subprocess.TimeoutExpired as timeout:
            out = timeout.output or ''
            return False, (out.decode(errors='replace') if isinstance(out, bytes) else out) + f'\nTimed out after {limit} s', None
    log = folder / '.test-output'
    with open(log, 'wb') as sink:
        process = subprocess.Popen(command, cwd=ROOT, env=env, stdout=sink, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    deadline, status, usage, late, more = time.monotonic() + limit, 0, None, False, 0
    while True:
        pid, status, usage = os.wait4(process.pid, os.WNOHANG)
        if pid:
            break
        if time.monotonic() > deadline and not more and computing(process.pid, limit):
            deadline, more = deadline + limit, limit
        elif time.monotonic() > deadline:
            process.kill()
            _, status, usage = os.wait4(process.pid, 0)
            late = True
            break
        time.sleep(0.1)
    process.returncode = os.waitstatus_to_exitcode(status)
    output = log.read_bytes().decode(errors='replace')
    if late:
        return False, output + f'\nTimed out after {limit + more} s', usage.ru_utime + usage.ru_stime
    return process.returncode == 0, output, usage.ru_utime + usage.ru_stime


def script(name):
    """A script beside this one, as a module."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts' / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Room:
    """Which file starts next, and when. The files that run always number at least one, so a run moves on.

    THE_MACHINE_TEST_LOAD=X: only while the computer's load stays under X per core (other jobs on a shared runner count too).
    Unset: no limit.
    With a memory limit of its own (a CI slot has 5 GB): the peaks the running files are expected to have (scripts/test_memory.py;
    more when one took more already) stay together under SHARE of it. The first file in order that still fits starts, so a heavy one
    waits and lighter ones go on beside it, at most PASSES of them: then nothing starts before the heavy one. A file that takes
    more than the share by itself starts when nothing else runs. Nothing starts either while MEMORY of the limit is in use, whoever
    uses it."""
    MEMORY = 0.6
    SHARE = 0.68  # 3.5 of 5 GB
    PASSES = 6

    def __init__(self, per_core, cores=None, load=None, pause=1.0, memory=None, expected=None, peaks=None, alone=frozenset()):
        self.ceiling = per_core * (cores or os.cpu_count() or 1) if per_core and hasattr(os, 'getloadavg') else 0
        self.load, self.pause, self.held = load or (lambda: os.getloadavg()[0]), pause, 0
        self.memory, self.held_memory = memory or (lambda: None), 0
        self.expected, self.peaks, self.alone = expected or (lambda name: 0), {} if peaks is None else peaks, alone
        self.running, self.passed, self.lock = [], {}, threading.Lock()

    def takes(self, name):
        return max(self.expected(name), self.peaks.get(name, 0))

    def fits(self, name, allowed):
        return not allowed or self.expected(name) + sum(map(self.takes, self.running)) <= allowed * self.SHARE

    def next(self, pending, allowed):
        """The first name that may start beside the running ones, or None."""
        if not self.running:
            return pending[0]
        waiting = []
        for name in pending:
            if name in self.alone and self.alone.intersection(self.running):
                continue  # waits for the other one to end, not for memory
            if self.fits(name, allowed):
                for heavy in waiting:
                    self.passed[heavy] = self.passed.get(heavy, 0) + 1
                return name
            if self.passed.get(name, 0) >= self.PASSES:
                return None  # its turn: what runs now ends first
            waiting.append(name)
        return None

    def take(self, pending):
        """The next of these names (taken off the list), once it may start; None when there are no more."""
        while True:
            with self.lock:
                if not pending:
                    return None
                used, allowed = self.memory() or (0, 0)
                busy = self.running and self.ceiling and self.load() >= self.ceiling
                name = None if busy or self.running and used > allowed * self.MEMORY else self.next(pending, allowed)
                if name:
                    pending.remove(name)
                    self.running.append(name)
                    return name
                if busy:
                    self.held += 1
                else:
                    self.held_memory += 1
            time.sleep(self.pause)

    def leave(self, name):
        with self.lock:
            self.running.remove(name)


def changed_tests(args):
    """scripts/test.py --changed [REF]: the test files this worktree's change needs, against where it left origin/main
    (or REF): commits, staged and unstaged edits and new files, picked as on a pull request (scripts/test_select.py with
    the test-impact map from main's CI, fetched with gh; without it, by following imports). None: every file."""
    ref = args[0] if args else 'origin/main'

    def git(*command):
        return subprocess.run(['git', *command], cwd=ROOT, capture_output=True, text=True, check=True).stdout

    try:
        base = git('merge-base', ref, 'HEAD').strip()
        paths = sorted(set(git('diff', '--name-only', base).split()) | set(git('ls-files', '--others', '--exclude-standard').split()))
    except (OSError, subprocess.CalledProcessError):
        print(f'--changed: no {ref} to compare with (git fetch origin first)', file=sys.stderr)
        sys.exit(2)
    if not paths:
        print(f'Nothing changed against {ref}: no tests to run.')
        return []
    modules = {name: script(name) for name in ('test_select', 'test_impact')}
    found = modules['test_impact'].fetch()
    impact = modules['test_select'].load_impact(found) if found else None
    why = {}
    picked = modules['test_select'].select(paths, why=why, impact=impact, base=base)
    how = 'the test-impact map from main' if impact else 'imports (no test-impact map: gh could not fetch it)'
    if picked is None:
        print(f'{len(paths)} changed files need every test file ({why.get("*", "most of them are picked")}).', flush=True)
        return None
    print(f'{len(picked)} test files for {len(paths)} changed files, picked by {how}.', flush=True)
    return picked


def running_in(home):
    """The programs still running with their HOME in this folder: 'number command' (Linux only, else none)."""
    found = []
    for folder in Path('/proc').glob('[0-9]*'):
        with contextlib.suppress(OSError):
            if f'\0HOME={home}'.encode() in b'\0' + (folder / 'environ').read_bytes():
                command = (folder / 'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace').strip()
                if command:
                    found.append(f'{folder.name} {command[:150]}')
    return found


@contextlib.contextmanager
def scratch_home(cache, seconds=5):
    """The run's own folder, removed at the end. A program that a test left running can still write there while it is being
    removed: then the removal is tried again for a few seconds, and a warning names the test's folder (each test file has
    its own in it) and the programs still running, instead of failing a run whose tests all passed."""
    home = tempfile.mkdtemp(prefix='themachine-tests-', dir=cache)
    try:
        yield home
    finally:
        deadline, back, programs = time.monotonic() + seconds, set(), set()
        while True:
            try:
                shutil.rmtree(home)
                break
            except FileNotFoundError:
                if not os.path.exists(home):
                    break
            except OSError:
                pass
            with contextlib.suppress(OSError):
                back.update(os.listdir(home))
            programs.update(running_in(home))
            if time.monotonic() > deadline:
                break
            time.sleep(0.2)
        if back or programs:
            print(f'{"::warning::" if os.environ.get("GITHUB_ACTIONS") else ""}Something still wrote to the tests\' folder while it was '
                  f'removed ({"still there: " + home if os.path.exists(home) else "removed after all"}). '
                  f'In it: {", ".join(sorted(back)[:10]) or "nothing"}. Still running: {"; ".join(sorted(programs)[:10]) or "nothing found"}.', flush=True)


def main():
    node = shutil.which('node')
    if not node:
        print('Node.js is required; see README prerequisites.', file=sys.stderr)
        return 1
    node = subprocess.check_output([node,'-p','process.execPath'],text=True).strip()
    if not (ROOT / 'node_modules' / '@openclaw' / 'gateway-client').is_dir():  # the pinned packages (package-lock.json), as the installer does
        npm = shutil.which('npm')
        if not npm or subprocess.run([npm, 'ci', '--omit=dev', '--ignore-scripts', '--no-audit', '--no-fund'], cwd=ROOT).returncode:
            print('npm ci failed: the pinned Node packages are needed for the tests.', file=sys.stderr)
            return 1
    cache = Path.home() / '.cache'
    cache.mkdir(exist_ok=True)
    for left in cache.glob('themachine-tests-*'):  # a run that was killed left its home behind
        with contextlib.suppress(OSError):
            if time.time() - left.stat().st_mtime > 86400:
                shutil.rmtree(left, ignore_errors=True)
    # A HOME under /tmp would exercise the service's forbidden PrivateTmp attachment path.
    with scratch_home(cache) as home:
        env = {k:v for k,v in os.environ.items() if not k.startswith(('ASSISTANT_','OPENCLAW_','GOG_'))
               and k not in ('DBUS_SESSION_BUS_ADDRESS','XDG_RUNTIME_DIR','XDG_CONFIG_HOME','XDG_DATA_HOME','XDG_CACHE_HOME')}
        env.update(HOME=home,PATH=str(Path(node).parent)+os.pathsep+os.environ.get('PATH',''))
        # The suites import the app from the root (their working folder) and their shared helpers from tests/.
        env['PYTHONPATH'] = os.pathsep.join(filter(None, (str(TESTS), os.environ.get('PYTHONPATH'))))
        if os.environ.get('THE_MACHINE_IMPACT_DIR'):
            # recording the test-impact map: Node notes which functions of the dashboard's parts each page test runs
            # (set here: GitHub won't take NODE_OPTIONS from a step's $GITHUB_ENV)
            hook = '--import=' + (ROOT / 'scripts' / 'test_impact_js.mjs').as_uri()
            env['NODE_OPTIONS'] = ' '.join(filter(None, (os.environ.get('NODE_OPTIONS'), hook)))
        if os.name == 'nt':
            env['PYTHONUTF8'] = '1'  # the console's code page can't print everything the suites print
        package = os.environ.get('OPENCLAW_PACKAGE_DIR') or openclaw_package(node)
        if package:
            env['OPENCLAW_PACKAGE_DIR'] = package
        browser = os.environ.get('CHROMIUM_PATH') or next((found for found in browsers() if Path(found).exists()), None)
        if browser:
            env['CHROMIUM_PATH'] = browser
        env['THE_MACHINE_SEAL_AUDITED'] = ','.join(SEAL_AUDIT)  # test_message_seal: these run audited here already
        chosen = sys.argv[1:]
        in_order = chosen[:1] == ['--in-order']
        if in_order:
            chosen = chosen[1:]
        if chosen[:1] == ['--changed']:
            chosen = changed_tests(chosen[1:])
            if chosen == []:
                return 0
        files =[TESTS / name for name in dict.fromkeys(Path(name).name for name in chosen)] if chosen else sorted(TESTS.glob('test_*.py')) + sorted(TESTS.glob('test_*.mjs'))
        if not files:
            print('No test files found in tests/.', file=sys.stderr)
            return 1
        jobs = max(1, int(os.environ.get('THE_MACHINE_TEST_JOBS') or min(os.cpu_count() or 2, 8)))
        configured_limit = os.environ.get('THE_MACHINE_TEST_TIMEOUT')
        skips = {file.name: reason for file in files if (reason := skipped(file))}
        files = [file for file in files if file.name not in skips]
        for name, reason in sorted(skips.items()):
            if reason != IN_WSL2:
                print(f'skip {name}: {reason}', flush=True)
        if wsl2 := sum(reason == IN_WSL2 for reason in skips.values()):
            print(f'skip {wsl2} files: {IN_WSL2}', flush=True)

        slot, memory = script('ci_memory_tmp'), script('test_memory')
        measured = slot.slot_mb() is not None  # a limit of its own, as in a CI slot
        watch = memory.Watch((lambda: [(test, mb) for mb, _, test in slot.programs().values()]) if measured else None)
        room = Room(float(os.environ.get('THE_MACHINE_TEST_LOAD') or 0), memory=slot.slot_mb, expected=memory.Expected(), peaks=watch.peaks, alone=GATEWAYS)

        def run_one(file):
            limit = int(configured_limit or 600)
            command = [sys.executable, '-m', 'plain_columns' if file.stem in PLAIN_CHECKED else 'unittest', file.stem] if file.suffix == '.py' else [node, str(file)]
            started = time.monotonic()
            own = Path(home) / file.name
            own.mkdir()
            # which test file started a process: scripts/test_impact.py's recorder files what it runs under this name
            audit = {'THE_MACHINE_IMPACT_TEST': file.name}
            audit.update({'MESSAGE_SEAL_AUDIT': '1'} if file.stem in SEAL_AUDIT else {})
            # Windows finds the home folder through USERPROFILE, not HOME.
            env_own = {**env, **audit, 'HOME': str(own), 'USERPROFILE': str(own)}
            ok, output, cpu = execute(command, env_own, limit, own)
            if ok and file.stem in SEALED_TOO and not env.get('MESSAGE_PROTECTION_TEST'):
                ok, output, more = execute(command, {**env_own, 'MESSAGE_PROTECTION_TEST': '1'}, limit, own)
                output, cpu = 'With message protection on (SEALED_TOO):\n' + output, None if cpu is None else cpu + (more or 0)
            if LIST_MISSED in output or FILE_OPENED in output:
                ok = False  # tests/list_types.py says which query, in the output
            if 'MESSAGE_SEAL_AUDIT' in audit and SEAL_LEAK in output:
                ok, output = False, output + f'\nA connector {SEAL_LEAK} (MESSAGE_SEAL_AUDIT)'
            return file.name, ok, output, time.monotonic() - started, cpu

        failed, took, cpu_total = [], [], 0.0
        # THE_MACHINE_TEST_MAX_FAILURES=N: after N failed files, start no more (the ones running finish), so a change that
        # breaks much doesn't hold a CI slot for the whole suite. Unset or 0: run everything.
        max_failures = int(os.environ.get('THE_MACHINE_TEST_MAX_FAILURES') or 0)
        wall = time.monotonic()
        print(f'Running {len(files)} test files, {jobs} at a time' + (f' ({len(skips)} skipped on {sys.platform})' if skips else ''), flush=True)
        # the biggest files first, so a slow one doesn't start last and keep everyone waiting
        pending = [file.name for file in (files if in_order and chosen else sorted(files, key=lambda f: -f.stat().st_size))]
        results = queue.SimpleQueue()

        def work():
            try:
                while name := room.take(pending):
                    try:
                        results.put(run_one(TESTS / name))
                    finally:
                        room.leave(name)
            except BaseException as error:  # noqa: BLE001 - raised again below: the run ends there
                results.put(error)

        with watch, concurrent.futures.ThreadPoolExecutor(jobs) as pool:
            for _ in range(min(jobs, len(files))):
                pool.submit(work)
            left = len(files)
            while left:
                done = results.get()
                left -= 1
                if isinstance(done, BaseException):
                    with room.lock:
                        pending.clear()
                    raise done
                name, ok, output, seconds, cpu = done
                took.append((seconds, name))
                cpu_total += cpu or 0
                print(f'{"ok  " if ok else "FAIL"} {name} ({seconds:.0f} s' + (f', {cpu:.0f} s CPU' if cpu is not None else '') + ')', flush=True)
                if not ok:
                    failed.append(name)
                    print(output.rstrip() + '\n', flush=True)
                    if max_failures and len(failed) == max_failures:
                        with room.lock:
                            skipped_now = len(pending)
                            pending.clear()
                        left -= skipped_now
                        if skipped_now:
                            print(f'{len(failed)} files failed: {skipped_now} not started (THE_MACHINE_TEST_MAX_FAILURES)', flush=True)
        wall = time.monotonic() - wall
        if cpu_total:
            # how busy the files kept the computer: about `jobs` here means the workers fit the cores they have
            # and how busy the whole computer is (other jobs on the same runner too)
            load = f'; load {os.getloadavg()[1]:.1f} on {os.cpu_count()} cores' if hasattr(os, 'getloadavg') else ''
            held = ''.join(f'; files waited {seconds} s in all for {what}' for seconds, what in ((room.held, 'the load'), (room.held_memory, 'memory')) if seconds)
            print(f'CPU {cpu_total:.0f} s in {wall:.0f} s: {cpu_total / wall:.1f} cores busy on average, {jobs} workers{load}{held}')
        print('Slowest: ' + ', '.join(f'{name} {seconds:.0f} s' for seconds, name in sorted(took, reverse=True)[:10]))
        if watch.peaks:
            most = sorted(watch.peaks.items(), key=lambda one: -one[1])
            print('Most memory: ' + ', '.join(f'{name} {mb} MB' for name, mb in most[:10]))
            if more := [f'{name} {mb} MB' for name, mb in most if mb >= memory.HEAVY and mb > room.expected(name) * 1.2]:
                print('More than expected (scripts/test_memory.py writes the numbers down again): ' + ', '.join(more))
        if record := os.environ.get('THE_MACHINE_IMPACT_DIR'):
            # the files that passed: only their records go in the test-impact map (scripts/test_impact.py build)
            passed = sorted(name for _, name in took if name not in failed)
            Path(record, 'passed').write_text('\n'.join(passed) + '\n', encoding='utf-8')
            # how long each file took: the next full run splits its shards by these (scripts/test_shards.py)
            Path(record, 'seconds').write_text(''.join(f'{name}\t{seconds:.1f}\n' for seconds, name in sorted(took, key=lambda t: t[1])),
                                               encoding='utf-8')
            Path(record, 'peaks').write_text(''.join(f'{name}\t{mb}\n' for name, mb in sorted(watch.peaks.items())), encoding='utf-8')
        print('\n'+('Failed: '+', '.join(sorted(failed)) if failed else 'All Python and Node suites passed.'))
        return 1 if failed else 0

if __name__=='__main__':
    sys.exit(main())
