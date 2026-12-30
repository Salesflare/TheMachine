"""OpenClaw's memory index rebuild that never ends by itself, and the quiet night that lets it finish.

OpenClaw rebuilds its memory index in full when the saved one no longer fits. One case: from 2026.11.2 the local
embeddinggemma model wants its task prefixes ("embedding input format" 1), and an index saved before has format 0.
Another: 2026.11.33 cuts notes into chunks in a new way (chunking version 7, 6 before), for every model.
On local embeddings a full rebuild of a big index runs for hours, into a copy next to the agent database
(<db>.memory-reindex-<uuid>). It gives up as soon as the agent runs a turn (MemoryBackgroundRebuildInterruptedError in
OpenClaw's log), and the next try starts from the beginning. The embedding cache it could reuse holds 50,000 entries,
fewer than a big index has chunks, so the tries don't add up. On a Machine with turns every few minutes (chat,
OpenClaw's jobs and heartbeat, The Machine's own reviews) it never ends, burns CPU on every try, and the installer's
bridge swap waits for it on every update.

stuck() says when that is so. The installer then stops waiting for the rebuild (installer.gateway_idle), and the
service opens one quiet window a night (step), from `start` local time until `end`. Only once a rebuild is seen running
in it (hold) do The Machine's background turns wait (App.background_pause) and are the OpenClaw jobs that run agent turns
turned off: a night without a rebuild touches none of them. OpenClaw's own rebuild then runs to the end. OpenClaw's own heartbeat monitor ("heartbeat:<agent>") is the exception: OpenClaw
refuses any edit to it from a cron client, so it keeps running. The window closes once the saved index has the format its model wants, at `end`, or
after NO_REBUILD_AFTER without a rebuild running in it (OpenClaw starts one only on a sync, which a quiet night may never
bring), and every job it turned off is turned on again. The owner's own turns (chat, Do it, Review now) still go; one only
makes that night's try start again.

OpenClaw starts a rebuild only when its memory syncs, which a quiet night may never bring. So when the window opens
for an index in an older format, it asks the Gateway for one memory search (start_rebuild): OpenClaw's documented
way, since its first search after a format upgrade rebuilds the index, inside the Gateway.

Nothing here restarts the Gateway or reloads a plugin, and OpenClaw's own reindex command is not used: it runs a second
index manager beside the Gateway's, and OpenClaw coordinates rebuilds only inside one process ("foreign writers must
stop the Gateway"). Reads only file times, OpenClaw's log and the index's saved settings (read-only)."""
from __future__ import annotations

import datetime as dt
import json
import logging
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import time
from machine import openclaw_cli

LOG = logging.getLogger('personal-assistant')

INTERRUPTED = 'MemoryBackgroundRebuildInterruptedError'  # OpenClaw's log line for a try cut off by a turn
STUCK_INTERRUPTS = 3  # tries cut off in the last day that make a rebuild count as one that does not end by itself
LOG_DIR = Path('/tmp/openclaw')  # OpenClaw's file log, one a day (openclaw-YYYY-MM-DD.log), unless logging.file says
META_KEY = 'memory_index_meta_v1'  # the index's saved settings in the agent database (memory_index_meta)
REINDEX_FRESH = 120  # seconds since the last write to a rebuild's copy within which it counts as running
WINDOW = (23, 7)  # local hours: the quiet window opens in the hour from `start` and always closes at `end`
TURN_KINDS = ('agentTurn', 'heartbeat')  # OpenClaw jobs that run an agent turn; scripts and commands keep running
STATE = 'memory-rebuild.json'  # in the data folder: the window that is open or was last open, and the jobs it turned off
SYSTEM_MONITOR = 'heartbeat:'  # declarationKey of OpenClaw's own heartbeat jobs, which no cron client may edit
NO_REBUILD_AFTER = 1800  # seconds: a window that has seen no rebuild running for that long closes
SEEN_SECONDS = 20  # after the search that starts one: how long to look for the rebuild before the next step does
AGENT_DB = re.compile(r'(?P<folder>/[^"\'\s]*)/openclaw-agent\.sqlite(?P<copy>\.memory-reindex-)?')  # in a log line
START_WAIT = 30  # seconds the search that starts the rebuild is waited for; the Gateway goes on with it after that
CLOSE_TRIES = 6  # looks (ten minutes apart) that try to turn a closed window's jobs on again; after that once an hour
CLOSE_MOST = 30  # tries in all, over a day: then it gives up on what is left


def local_search(settings):
    """Whether OpenClaw embeds its memory on this computer (memory.search.provider "local", or the same under
    agents.defaults.memorySearch). Only there does a rebuild take hours."""
    def provider(*keys):
        value = settings
        for key in keys:
            value = value.get(key) if isinstance(value, dict) else None
        return value
    return 'local' in (provider('memory', 'search', 'provider'), provider('agents', 'defaults', 'memorySearch', 'provider'))


def agent_dirs(settings, state_dir):
    """The folders OpenClaw keeps its agents' databases in: <state dir>/agents/<agent>/agent, and any agentDir
    openclaw.json sets (agents.list[].agentDir)."""
    found = []
    try:
        found = sorted((Path(state_dir) / 'agents').glob('*/agent'))
    except OSError:
        pass
    agents = settings.get('agents')
    for entry in (agents.get('list') if isinstance(agents, dict) else None) or []:
        value = entry.get('agentDir') if isinstance(entry, dict) else None
        if isinstance(value, str) and value.strip():
            found.append(Path(value.strip()).expanduser())
    return list(dict.fromkeys(found))


def wanted_format(model):
    """The embedding input format OpenClaw wants for this model: 1 for embeddinggemma (task prefixes), else 0."""
    return 1 if 'embeddinggemma' in str(model or '').lower() else 0


def wanted_chunking(settings):
    """The chunking version OpenClaw wants: 7 from 2026.11.33 on, 0 (whatever the index has) before. Which OpenClaw
    runs here is what openclaw.json says it was last written by: an update writes it, and no `openclaw` has to start."""
    meta = settings.get('meta') if isinstance(settings, dict) else None
    found = re.match(r'(\d+)\.(\d+)\.(\d+)', str(meta.get('lastTouchedVersion') or '') if isinstance(meta, dict) else '')
    return 7 if found and tuple(map(int, found.groups())) >= (2026, 11, 33) else 0


def index_meta(folder):
    """The saved settings of the memory index in an agent folder ({} when there is none), read-only."""
    try:
        paths = sorted(p for p in Path(folder).glob('*.sqlite') if '.sqlite.' not in p.name)
    except OSError:
        return {}
    for path in paths:
        try:
            with sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=5) as db:
                row = db.execute('SELECT value FROM memory_index_meta WHERE key=?', (META_KEY,)).fetchone()
        except sqlite3.Error:
            continue
        try:
            meta = json.loads(row[0]) if row else None
        except ValueError:
            meta = None
        if isinstance(meta, dict):
            return meta
    return {}


def format_behind(meta, settings):
    """A saved local index whose embedding input format is older than its model wants, or whose chunks are older than
    this OpenClaw cuts them (wanted_chunking): OpenClaw rebuilds it in full."""
    if not meta or meta.get('provider') != 'local':
        return False

    def saved(key):
        try:
            return int(meta.get(key) or 0)
        except (TypeError, ValueError):
            return 0
    return wanted_format(meta.get('model')) > saved('embeddingInputFormatVersion') or wanted_chunking(settings) > saved('chunkingVersion')


def rebuild_running(folders, now):
    """A rebuild's copy written in the last REINDEX_FRESH seconds in any agent folder."""
    newest = 0.0
    for folder in folders:
        try:
            for path in Path(folder).glob('*.memory-reindex-*'):
                try:
                    newest = max(newest, path.stat().st_mtime)
                except OSError:
                    pass
        except OSError:
            continue
    return bool(newest) and now - newest < REINDEX_FRESH


def log_files(settings, today, days=1):
    """OpenClaw's log files for today and the `days` before: logging.file when openclaw.json sets one."""
    file = (settings.get('logging') or {}).get('file') if isinstance(settings.get('logging'), dict) else None
    if isinstance(file, str) and file.strip():
        return [Path(file.strip()).expanduser()]
    folder = Path(os.environ.get('ASSISTANT_OPENCLAW_LOG_DIR') or LOG_DIR)
    return [folder / f'openclaw-{(today - dt.timedelta(days=n)).isoformat()}.log' for n in range(days + 1)]


def line_time(line):
    """When an OpenClaw log line was written (its JSON `time`), as epoch seconds; None when it doesn't say."""
    try:
        found = json.loads(line).get('time')
        return dt.datetime.fromisoformat(found).timestamp() if isinstance(found, str) else None
    except (ValueError, AttributeError, TypeError):
        return None


def interruptions(paths, since, folders=None):
    """Rebuild tries a turn cut off since `since` (epoch seconds), from OpenClaw's log. The default log folder is
    shared by every Gateway on the computer (a test or eval run's too), and the interrupted line doesn't say whose try
    it was. So once the log names an agent database outside `folders`, a cut-off try counts only when the last
    rebuild copy the log named before it is in one of `folders`. `folders` None: every one counts."""
    ours = {os.path.normpath(str(folder)) for folder in folders} if folders is not None else None
    cut, shared, last_ours = [], False, False
    for path in reversed(paths):  # oldest first, so a try is matched with the copy named before it
        try:
            with open(path, encoding='utf-8', errors='replace') as lines:
                for line in lines:
                    if ours is not None and 'openclaw-agent.sqlite' in line:
                        for found in AGENT_DB.finditer(line):
                            mine = os.path.normpath(found.group('folder')) in ours
                            shared = shared or not mine
                            if found.group('copy'):
                                last_ours = mine
                    if INTERRUPTED in line and (line_time(line) or 0) >= since:
                        cut.append(last_ours)
        except OSError:
            continue
    return sum(cut) if shared else len(cut)


def stuck(settings, folders, now=None, today=None):
    """None, or why OpenClaw's memory rebuild does not end by itself: on local embeddings, a saved index in an older
    format than OpenClaw wants (format_behind), or at least STUCK_INTERRUPTS tries cut off in the last day.
    {'format_behind': bool, 'interrupted': n}."""
    if not local_search(settings):
        return None
    now = time.time() if now is None else now
    today = today or dt.date.fromtimestamp(now)
    behind = any(format_behind(index_meta(folder), settings) for folder in folders)
    cut = interruptions(log_files(settings, today), now - 86400, folders)
    if behind or cut >= STUCK_INTERRUPTS:
        return {'format_behind': behind, 'interrupted': cut}
    return None


def read_state(folder):
    try:
        found = json.loads((Path(folder) / STATE).read_text())
    except (OSError, ValueError):
        return None
    return found if isinstance(found, dict) else None


def write_state(folder, state):
    path = Path(folder) / STATE
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(json.dumps(state, sort_keys=True))
    os.replace(temporary, path)


def holding(folder, now=None):
    """The open quiet window ({'until', ...}) once a rebuild runs in it (hold), or None: The Machine's background turns wait for that."""
    state = read_state(folder)
    now = time.time() if now is None else now
    if state and not state.get('closed') and (state.get('held') or state.get('jobs')) and float(state.get('until') or 0) > now:
        return state
    return None


def list_jobs(openclaw, run=openclaw_cli.try_run):
    """Every OpenClaw job, disabled ones too (`cron list` hides those without --all); None when the Gateway can't say."""
    try:
        result = run([openclaw, 'cron', 'list', '--all', '--json'], capture_output=True, text=True, timeout=60)
        jobs = json.loads(result.stdout or 'null').get('jobs') if result.returncode == 0 else None
    except (OSError, ValueError, AttributeError, subprocess.SubprocessError):
        return None
    if not isinstance(jobs, list):
        return None
    return [job for job in jobs if isinstance(job, dict) and isinstance(job.get('id'), str)]


def turn_jobs(openclaw, run=openclaw_cli.try_run):
    """The enabled OpenClaw jobs that run an agent turn (TURN_KINDS), by id; None when the Gateway can't say.
    OpenClaw's own heartbeat monitors (declarationKey "heartbeat:<agent>") are left out: OpenClaw refuses every edit to
    them from a cron client ("system-owned monitor jobs cannot be edited"), so they can't be turned off."""
    jobs = list_jobs(openclaw, run)
    if jobs is None:
        return None
    return [job['id'] for job in jobs if job.get('enabled') and (job.get('payload') or {}).get('kind') in TURN_KINDS
            and not str(job.get('declarationKey') or '').startswith(SYSTEM_MONITOR)]


def switch_jobs(openclaw, ids, on, run=openclaw_cli.run):
    """Turn these OpenClaw jobs off or on again; the ids that are not in that state. The exit code alone doesn't say:
    when a switch fails, `cron list` does. A job already in the wanted state, or one that is gone, counts as done."""
    failed = []
    for job in ids:
        try:
            result = run([openclaw, 'cron', 'enable' if on else 'disable', job], capture_output=True, text=True, timeout=60)
            ok = result.returncode == 0
        except (OSError, subprocess.SubprocessError):
            ok = False
        if not ok:
            failed.append(job)
    if failed:
        jobs = list_jobs(openclaw, run)
        if jobs is not None:
            enabled = {job['id']: bool(job.get('enabled')) for job in jobs}
            failed = [job for job in failed if job in enabled and enabled[job] != on]
    return failed


def behind_agents(settings, state_dir):
    """The agents whose saved index is in an older format than OpenClaw wants (format_behind), by id."""
    found = [(path.parent.name, path) for path in agent_dirs({}, state_dir)]
    agents = settings.get('agents')
    for entry in (agents.get('list') if isinstance(agents, dict) else None) or []:
        if isinstance(entry, dict) and isinstance(entry.get('id'), str) and isinstance(entry.get('agentDir'), str):
            found.append((entry['id'], Path(entry['agentDir'].strip()).expanduser()))
    return list(dict.fromkeys(agent for agent, path in found if format_behind(index_meta(path), settings)))


BUSY = 'busy'


def start_rebuild(openclaw, agent, run=openclaw_cli.try_run):
    """Start OpenClaw's rebuild of an agent's index the way OpenClaw documents: its first search after an index-format
    upgrade rebuilds the index (memory.search, which runs in the Gateway on the Gateway's own index managers).
    `gateway call` only asks the running Gateway, never opens the index itself as `openclaw memory search` does when no
    Gateway answers. The search waits for the rebuild, which takes hours; the Gateway goes on with it when the call
    times out. The results are thrown away, never logged. 'answered', 'no answer' (none in START_WAIT, or an error: a
    rebuild that runs, or one that didn't start; the window's NO_REBUILD_AFTER tells them apart), 'busy' (never asked:
    another `openclaw` command ran; the open window asks again on its next step) or 'failed' (the command couldn't
    run)."""
    params = json.dumps({'query': 'memory', 'agentId': agent, 'maxResults': 1})
    try:
        result = run([openclaw, 'gateway', 'call', 'memory.search', '--params', params, '--json',
                      '--timeout', str(START_WAIT * 1000)], capture_output=True, text=True, timeout=START_WAIT + 30)
    except openclaw_cli.SlotBusy:  # never asked: another `openclaw` command ran
        return BUSY
    except subprocess.TimeoutExpired:
        return 'no answer'
    except (OSError, subprocess.SubprocessError):
        return 'failed'
    return 'answered' if result.returncode == 0 else 'no answer'


def window_bounds(local_now, hours=WINDOW):
    """(opens, closes) of tonight's window as aware datetimes, when `local_now` is in its first hour; else None."""
    start, end = hours
    if local_now.hour != start:
        return None
    opens = local_now.replace(minute=0, second=0, microsecond=0)
    closes = opens.replace(hour=end)
    if closes <= opens:
        closes += dt.timedelta(days=1)
    return opens, closes


def finished(state, folders, now, settings):
    """The rebuild the window was opened for is done: no rebuild runs, the saved index is in the format OpenClaw
    wants, and it was saved again since the window opened."""
    if rebuild_running(folders, now):
        return False
    metas = [index_meta(folder) for folder in folders]
    return not any(format_behind(meta, settings) for meta in metas) and json.dumps(metas, sort_keys=True) != state.get('meta')


def close(folder, openclaw, state, why, now, run=openclaw_cli.run):
    """Turn the window's jobs on again; the window stays closing (and holds nothing) until all of them are. After
    CLOSE_TRIES looks it tries once an hour, and after CLOSE_MOST it logs once and gives up: the ones left stay in `not_on`."""
    tries = int(state.get('tries') or 0) + 1
    if tries > CLOSE_TRIES and now - float(state.get('tried') or 0) < 3600:
        return
    left = switch_jobs(openclaw, state.get('jobs') or [], True, run)
    closing = {**state, 'jobs': left, 'closed': state.get('closed') or now, 'outcome': why, 'tries': tries, 'tried': now}
    if left and tries >= CLOSE_MOST:
        write_state(folder, {**closing, 'jobs': [], 'not_on': left})
        LOG.warning('memory rebuild window gave up turning jobs on again jobs_left=%s tries=%s', len(left), tries)
        return
    write_state(folder, closing)
    if left:
        LOG.warning('memory rebuild window closing jobs_left=%s', len(left))
    else:
        LOG.info('memory rebuild window closed outcome=%s minutes=%s', why, int((now - float(state.get('opened') or now)) / 60))


def hold(folder, openclaw, state, now, run=openclaw_cli.try_run):
    """A rebuild runs: turn off the jobs whose turns would cut it off, and have The Machine's own wait. Their ids are saved first, so
    whatever ends this halfway, the window's close still turns every one of them on again. While the Gateway can't say its
    jobs, none is touched and the next step looks again."""
    jobs = turn_jobs(openclaw, run)
    if jobs is None:
        return state
    state = {**state, 'held': now, 'jobs': list(dict.fromkeys([*(state.get('jobs') or []), *jobs]))}
    write_state(folder, state)
    left = switch_jobs(openclaw, jobs, False, run)  # one left on while another command ran is only not held
    LOG.info('memory rebuild window holds jobs=%s not_off=%s', len(jobs), len(left))
    return state


def seen(folders, seconds):
    """Whether a rebuild runs, or starts within `seconds`."""
    until = time.monotonic() + seconds
    while not (found := rebuild_running(folders, time.time())) and time.monotonic() < until:
        time.sleep(1)
    return found


def step(folder, openclaw, settings, state_dir, now, local_now, hours=WINDOW, run=openclaw_cli.run):
    """One look (the service's retention worker, every ten minutes). An open window closes when its rebuild is done or
    its time is up; a closing one turns its jobs on again; in the first hour of tonight's window, a stuck rebuild opens
    one (once a night), and the first look that sees a rebuild running holds the turns for it (hold). `hours` None: never opens one, and closes any that is open. Returns what it did, for the log.
    Turning the owner's jobs on again waits its turn for an `openclaw` command (`run`); opening a window is background
    work that skips while another one runs (openclaw_cli.try_run) and looks again on the next step."""
    background = openclaw_cli.try_run if run is openclaw_cli.run else run
    folders = agent_dirs(settings, state_dir)
    state = read_state(folder)
    if state and state.get('closed'):
        if state.get('jobs'):
            close(folder, openclaw, state, state.get('outcome') or 'ended', now, run)
            return 'closing'
    elif state:
        if hours is None or now >= float(state.get('until') or 0):
            close(folder, openclaw, state, 'ended', now, run)
            return 'ended'
        if finished(state, folders, now, settings):
            close(folder, openclaw, state, 'done', now, run)
            return 'done'
        if rebuild_running(folders, now):
            state = {**state, 'rebuild_seen': now}
            write_state(folder, state)
            if not state.get('held'):
                hold(folder, openclaw, state, now, background)
            return 'open'
        started = state.get('started') or {}
        if BUSY in started.values():  # a start that found another `openclaw` command running: asked again, in the window
            started = {**started, **{agent: start_rebuild(openclaw, agent, background) for agent, how in started.items() if how == BUSY}}
            asked = BUSY not in started.values()
            state = {**state, 'started': started, **({'asked': now} if asked else {})}
            write_state(folder, state)
            LOG.info('memory rebuild window started again asked=%s', asked)
            return 'open'
        if now - max(float(state.get(key) or 0) for key in ('rebuild_seen', 'asked', 'opened')) >= NO_REBUILD_AFTER:
            close(folder, openclaw, state, 'no rebuild', now, run)  # none started, or the one that ran stopped: nothing to hold for
            return 'no rebuild'
        return 'open'
    if hours is None:
        return None
    bounds = window_bounds(local_now, hours)
    if not bounds or (state and state.get('night') == bounds[0].date().isoformat()):
        return None
    why = stuck(settings, folders, now, local_now.date())
    if not why:
        return None
    if list_jobs(openclaw, background) is None:
        return None  # the Gateway doesn't answer (or another command ran): no rebuild runs either, the next step looks again
    metas = [index_meta(folder) for folder in folders]
    opened = {'opened': now, 'until': bounds[1].timestamp(), 'night': bounds[0].date().isoformat(), 'jobs': [],
              'meta': json.dumps(metas, sort_keys=True), 'why': why}
    write_state(folder, opened)
    started = {agent: start_rebuild(openclaw, agent, background) for agent in behind_agents(settings, state_dir)}
    if started:
        opened = {**opened, 'started': started}
        write_state(folder, opened)
    LOG.info('memory rebuild window opened format_behind=%s interrupted=%s started=%s',
             why['format_behind'], why['interrupted'], ','.join(sorted(set(started.values()))) or '-')
    if rebuild_running(folders, now) or started and seen(folders, SEEN_SECONDS):
        hold(folder, openclaw, {**opened, 'rebuild_seen': now}, now, background)
    return 'opened'
