"""`assistant openclaw off | back | status`: The Machine without OpenClaw, and with it again.

needs() says, in plain sentences, what on this Machine still needs OpenClaw. While it says anything, off() changes nothing.
It reads the settings, OpenClaw's own files and the database; it asks no model and changes nothing. What can't be read counts
as needed. off() writes down each step before it takes it (kept),
stops the Gateway and keeps it from starting; nothing of OpenClaw's is removed or edited. back() starts it
again and lets the app use it only once it answers."""
import contextlib
import datetime as dt
import json
import sqlite3
import time
from pathlib import Path

import chat_model
import models
import onboarding
import openclaw_records
import service
import timeutil
import voice_input
from machine import chatgpt_plan, feature_flags, gpt_live, openclaw_gateway, openclaw_off, todo_states

LAYER = 4
WORK = {  # what our own engine has to do here, by its name in `own_loop_kinds`, as the owner knows it
    'preparation': 'Do it and to-do chats', 'review': 'looking through new messages', 'profile': 'learning about you',
    'routine': 'routines', 'skills': 'Find my skills', 'once': 'short questions to the AI', 'batch_review': 'sorting new messages'}
RUNNING = (('preparations', 'status', "'starting','running'"), ('review_runs', 'status', "'starting','running','recovering'"),
           ('profile_runs', 'status', "'starting','running'"), ('routine_runs', 'state', "'running'"))
TALK_DAYS = 30
SHOWN = 6  # names in one sentence
AGENT = 'main'  # OpenClaw's agent that The Machine uses
STARTS = 180  # seconds for the Gateway to answer again
SETTLES = 5  # and for the app to stay up
BUSY = 'OpenClaw is still working on something, maybe a chat of yours in it. Try again when it is done.'
UNSAID = 'OpenClaw doesn’t say whether a chat of yours is going on in it. One that is would be cut off.'


class Refused(Exception):
    """It stays as it is. reasons: plain sentences."""

    def __init__(self, reasons):
        super().__init__(' '.join(reasons))
        self.reasons = reasons


def needs(config, now=None):
    """Why OpenClaw can't be off here: sentences for the owner; [] when nothing needs it."""
    said = [*engine(config), *own_use(config)]
    try:
        with contextlib.closing(sqlite3.connect(f'file:{Path(config["database"]).expanduser()}?mode=ro', uri=True, timeout=5)) as db:
            said += [*talk(config, db, now or timeutil.clock()), *running(db)]
    except (KeyError, sqlite3.Error):
        said.append('The Machine’s own database could not be read just now.')
    return said


def engine(config):
    """What our own engine can't do yet with this setup."""
    if not feature_flags.on(config, 'own_loop'):
        return ['The Machine’s own engine is off here, so OpenClaw does the AI work.']
    from machine.engine import host, kinds, release
    from machine.engine.route import route
    from machine.engine.tools import owner_settings
    out = [] if release.starts(host.program(config)) else ['The Machine’s own engine doesn’t start on this computer.']
    missing = [words for name, words in WORK.items() if not does(config, kinds, name)]
    if missing:
        out.append('OpenClaw still does this work: ' + ', '.join(missing) + '.')
    refs = used_models(config)
    if not refs:
        out.append('No AI is chosen yet.')
    ways = {ref: route(config, *ref.split('/', 1)) for ref in refs}
    out += [f'The Machine’s own engine can’t use {ref} with your sign-in or key yet.' for ref, way in ways.items()
            if way is None or way.kind() == 'openclaw']  # that one goes over OpenClaw's own sign-in
    kept = {setting for way in ways.values() if way for kind in kinds.KINDS.values() if kind.session
            for setting in owner_settings.of(config, way, kind.skills).keeps(kind.tools)}
    if any(owner_settings.of(config, way).search == 'provider' for way in ways.values() if way):
        out.append('Web searches go through a search provider that is set up in OpenClaw.')
    if kept:  # as the runner decides for each run (Runner.takes)
        out.append('Your OpenClaw settings have something the own engine doesn’t follow yet: ' + ', '.join(sorted(kept)) + '.')
    return out


def does(config, kinds, name):
    if name in ('once', 'batch_review'):
        return kinds.on(config, 'once', name if name == 'batch_review' else None)
    return name in kinds.KINDS and kinds.on(config, name)


def used_models(config):
    """The models work here runs on: the main one, those for background work and drafts, the one picked for chats and those picked in a to-do."""
    others = [models.background_model(config), models.job_model(config, 'drafts')]
    refs = [models.openclaw_model(config), *('/'.join(m) for m in others if m), chat_model.saved_default(config).get('model'), *picked(config)]
    return list(dict.fromkeys(ref for ref in refs if ref and '/' in ref))


def picked(config):
    """The models picked in to-dos that are still open."""
    return [row[0] for row in rows(config, 'SELECT DISTINCT m.model FROM chat_models m JOIN suggestions s ON s.id=m.suggestion_id '
                                           f'WHERE m.model IS NOT NULL AND s.status IN {todo_states.sql(todo_states.OPEN)}')]


def rows(config, sql):
    try:
        with contextlib.closing(sqlite3.connect(f'file:{Path(config["database"]).expanduser()}?mode=ro', uri=True, timeout=5)) as db:
            return db.execute(sql).fetchall()
    except (KeyError, sqlite3.Error):  # a table this Machine never made
        return []


def own_use(config):
    """What the owner uses OpenClaw for themselves, and what comes in through it."""
    out, state = [], openclaw_gateway.state_dir(config)
    jobs, _ = openclaw_records.read_state(config)
    if jobs is None:
        if (state / 'state' / 'openclaw.sqlite').exists():
            out.append('OpenClaw’s own jobs could not be read, so it isn’t sure whether you have any.')
    else:
        mine = [j for j in jobs[0] if j['enabled'] and not str(j['description'] or '').startswith('[managed-by=')]
        if mine:
            out.append('OpenClaw still runs scheduled jobs of your own: ' + listed(j['name'] or 'one without a name' for j in mine) + '.')
    try:
        path = Path(config.get('openclaw_config') or state / 'openclaw.json').expanduser()
        settings = json.loads(path.read_text(encoding='utf-8'))
        channels = settings.get('channels') or {}
        chats = sorted(name for name, c in channels.items() if name != 'defaults' and isinstance(c, dict) and c.get('enabled') is not False)
        agents = settings.get('agents') or {}
        agents = {*(agents.get('entries') or {}), *(str(a.get('id')) for a in agents.get('list') or ())} - {AGENT}
        servers = [n for n, s in ((settings.get('mcp') or {}).get('servers') or {}).items() if s.get('auth') == 'oauth' and s.get('enabled') is not False]
    except (OSError, ValueError, AttributeError):
        out.append('OpenClaw’s settings could not be read.')
        chats, agents, servers = [], (), ()
    if str(config.get('telegram_owner') or '').strip() and 'telegram' not in chats:
        chats.append('telegram')
    if 'telegram' in chats and own_bot(config):
        chats.remove('telegram')
    if chats:
        out.append('OpenClaw still carries your chats on: ' + ', '.join(chats) + '.')
    if agents:
        out.append('OpenClaw has other agents of your own: ' + listed(agents) + '.')
    if servers:
        out.append('OpenClaw keeps you signed in to: ' + listed(servers) + '.')
    accounts = [a for a in config.get('accounts') or () if isinstance(a, dict)]
    if any(a.get('service') == 'android' and a.get('node_id') for a in accounts):
        out.append('Your Android phone sends its notifications through OpenClaw. The Machine’s own phone app can do that instead.')
    if not browser_apart(config):
        readers = [shown for name, shown in (('linkedin', 'LinkedIn'), ('x', 'X')) if any(a.get('service') == name and not a.get('browser_cdp') for a in accounts)]
        out.append('OpenClaw starts the browser that to-dos and routines use here' + (', and that ' + ' and '.join(readers) + (' are' if readers[1:] else ' is') + ' read in' if readers else '') + '.')
    brain = config.get('gbrain')
    if isinstance(brain, dict) and brain.get('on') is True:
        out.append('GBrain works through OpenClaw.')
    if count := handed(config, False):
        out.append(f'{count} open to-do{"s need" if count != 1 else " needs"} something only OpenClaw has.')
    return out


def own_bot(config):
    """Whether the app itself would talk to the owner's Telegram bot once OpenClaw is off (`telegram_direct`)."""
    try:
        from machine.delivery import telegram_bot
    except ImportError:  # this version doesn't have it
        return False
    return telegram_bot.direct({**config, openclaw_off.FLAG: True})


def listed(names):
    names = sorted(set(names))
    return ', '.join(names[:SHOWN]) + (f' and {len(names) - SHOWN} more' if len(names) > SHOWN else '')


def less(config):
    """What works on without OpenClaw but does less then: sentences for the owner, said before it goes."""
    refs = used_models(config)
    plan = any(chatgpt_plan.takes(config, ref) for ref in refs)
    here = models.included(config)
    accounts = [a for a in config.get('accounts') or () if isinstance(a, dict)]
    chats = rows(config, 'SELECT count(DISTINCT p.suggestion_id) FROM preparation_runs p LEFT JOIN runs r ON r.id=p.job_id WHERE r.steps IS NULL')
    chats, done = chats[0][0] if chats else 0, handed(config, True)
    said = [
        (chats, f'{chats} to-do chat{"s" if chats != 1 else ""} from before can’t show all their replies: some are only in OpenClaw. They show again once it is back.'),
        (done, f'To-dos that need something only OpenClaw has can’t be finished. In the last 30 days: {done}.'),
        (not gpt_live.ready(config), 'Talk doesn’t work.'),
        (gpt_live.ready(config), 'Talk on a watch and practicing a meeting don’t work.'),
        (plan, 'How much of your ChatGPT plan is used is no longer shown. The Machine still waits when it is used up.'),
        (plan, 'Questions from family members are not answered on your ChatGPT plan.'),
        (any(ref.startswith('openai/') for ref in refs), 'Meetings and Discoveries are looked into without web searches.'),
        (any(a.get('service') == 'whatsapp' for a in accounts) and not here and not voice_input.direct(config, picked=False), 'WhatsApp voice notes are not written down.'),
        (not voice_input.direct(config), 'Dictation uses the speech recognition on this computer or in your browser.'),
        (True, 'The Skills page shows OpenClaw’s own skills as they were last read, and can’t add or update one from its library.'),
        (not here, 'New AI models are not added to the list by themselves.'),
        (bool(config.get('manage_url')), 'Your AI can’t write a new connector.'),
        (own_bot(config), 'You can’t chat with your assistant in Telegram. Its to-dos, their buttons and your replies to them keep working there.')]
    return [words for applies, words in said if applies]


def browser_apart(config):
    """Whether the assistant's browser runs without OpenClaw, as a hosted Machine's does: its settings name its address."""
    from machine.engine.tools import browser_start
    try:
        return browser_start.place(config).folder is None
    except (browser_start.Unsure, AttributeError, TypeError, ValueError):
        return False


def talk(config, db, now):
    """Talk, when it was used lately and has no way of its own to OpenAI."""
    if gpt_live.ready(config):
        return []
    since = int((now - dt.timedelta(days=TALK_DAYS)).timestamp())
    try:
        used = db.execute('SELECT 1 FROM talk_lines WHERE at>=? LIMIT 1', (since,)).fetchone()
    except sqlite3.OperationalError:  # never opened here: no such table
        return []
    return ['Talk, which you used in the last month, still needs OpenClaw.'] if used else []


def running(db):
    if any(db.execute(f'SELECT 1 FROM {table} WHERE {column} IN ({states}) LIMIT 1').fetchone() for table, column, states in RUNNING):
        return ['Work is going on right now. Try again when it is done.']
    return []


def handed(config, closed):
    """How many open (or closed) to-dos our engine gave to OpenClaw in the last 30 days, as they needed something only it has."""
    found = rows(config, "SELECT count(DISTINCT p.suggestion_id) FROM runtime_runs r JOIN preparation_runs p ON p.job_id=r.id JOIN suggestions s ON s.id=p.suggestion_id "
                         f"WHERE r.error='handed_over' AND s.status {'' if closed else 'NOT '}IN {todo_states.sql(todo_states.CLOSED)}")
    return found[0][0] if found else 0


# --- the switch itself ----------------------------------------------------------------------------------------------------


def kept(path):
    """The last switch: {'to': 'off' or 'back', 'unit', 'enabled', 'done'}, written before the first change it makes, so a command that
    was cut off is finished by the next one, and `back` starts the very unit `off` stopped, the way it started before."""
    try:
        found = json.loads(record(path).read_text(encoding='utf-8'))
        return found if isinstance(found, dict) and found.get('unit') else {}
    except (OSError, ValueError):
        return {}


def record(path):
    return Path(path).with_name('openclaw-switch.json')


def keep(path, **values):
    onboarding.write_private(record(path), json.dumps(values) + '\n')


def state(path, run=onboarding.run):
    """What is chosen, what really runs, whether a switch was cut off halfway, why OpenClaw can't be off and what does less without it."""
    config, last = onboarding.load(path), kept(path)
    unit = last.get('unit') or openclaw_gateway.unit(run)
    off_ = openclaw_off.on(config)
    return {'off': off_, 'gateway': openclaw_gateway.show(run, unit).get('ActiveState') if unit else None, 'app': service.active(run=run),
            'unfinished': last.get('to') if last and not last.get('done') else None, 'needs': [] if off_ else needs(config), 'less': less(config)}


def write(path, value):
    config = onboarding.load(path)
    if value:
        config[openclaw_off.FLAG] = True
    else:
        config.pop(openclaw_off.FLAG, None)
    onboarding.save(path, config)


def app_up(run, sleep):
    """The app started again with its settings as they are now. Whether it stayed up."""
    if service.restart(service.UNIT_NAME, run=run).returncode:
        return False
    sleep(SETTLES)
    return service.active(run=run)


def gateway(run, unit, enabled, on):
    """The Gateway's unit started or stopped, also for the next login when it was so. Whether it worked."""
    how = (['enable', '--now'] if on else ['disable', '--now']) if enabled else ['start' if on else 'stop']
    if run(['systemctl', '--user', *how, unit], timeout=120).returncode:
        return False
    return on or openclaw_gateway.show(run, unit).get('ActiveState') not in ('active', 'activating', 'reloading', 'deactivating')


def at_work(config, run):
    """How many of OpenClaw's sessions have work going on or waiting, a chat in its own web page too. None: it doesn't say."""
    found = run([str(config.get('openclaw') or 'openclaw'), 'gateway', 'call', 'sessions.list', '--params', json.dumps({'activeOnly': True, 'limit': 500}),
                 '--json', '--timeout', '30000'], timeout=60)
    try:
        sessions = json.loads(found.stdout or '')['sessions']
        return None if found.returncode else sum(1 for s in sessions if s.get('hasActiveRun') is not False)
    except (ValueError, KeyError, TypeError, AttributeError):
        return None


def off(path, run=onboarding.run, check=needs, agreed=False, sleep=time.sleep):
    """OpenClaw off on this Machine, or Refused with everything as it was. agreed: the owner knows what does less then (less).
    One that was cut off goes on where it stopped."""
    config, last = onboarding.load(path), kept(path)
    halfway = openclaw_off.on(config) and last.get('to') == 'off' and not last.get('done')
    if openclaw_off.on(config) and not halfway and last.get('to') != 'back':
        return
    if halfway or openclaw_off.on(config):  # nothing new starts in OpenClaw since; or a `back` that was cut off
        unit, enabled = last['unit'], last.get('enabled') is not False
        busy = at_work(config, run) if openclaw_gateway.show(run, unit).get('ActiveState') == 'active' else 0
        said = busy is not None
    else:
        found = openclaw_gateway.units(run)
        reasons = check(config)
        if not found:
            reasons = [*reasons, 'OpenClaw’s Gateway doesn’t run as a systemd service here, so it can’t be stopped for good.']
        elif len(found) > 1:
            reasons = [*reasons, 'More than one service can be OpenClaw’s Gateway here, so it isn’t sure which one to stop: ' + listed(found) + '.']
        busy = at_work(config, run) if not reasons else 0
        if busy:
            reasons = [BUSY]
        if reasons:
            raise Refused(reasons)
        said = busy is not None
        fewer = [*([] if said else [UNSAID]), *less(config)]
        if fewer and not agreed:
            raise Refused(['Nothing needs OpenClaw here, but some things do less without it. If that is fine, add --yes:', *fewer])
        unit = found[0]
        enabled = run(['systemctl', '--user', 'is-enabled', unit], timeout=15).stdout.strip() == 'enabled'
    keep(path, to='off', unit=unit, enabled=enabled)
    write(path, True)
    problem = None
    if not app_up(run, sleep):  # the app lets go of it first, and starts nothing more in it
        problem = 'The Machine did not start again without OpenClaw, so everything is as it was.'
    elif said and (busy := at_work(config, run) if openclaw_gateway.show(run, unit).get('ActiveState') == 'active' else 0) != 0:
        problem = BUSY if busy else UNSAID
    elif not gateway(run, unit, enabled, False):
        problem = 'OpenClaw’s Gateway could not be stopped, so everything is as it was.'
    if problem:
        undone = gateway(run, unit, enabled, True)
        write(path, False)
        if undone and app_up(run, sleep):
            record(path).unlink(missing_ok=True)
        raise Refused([problem])
    keep(path, to='off', unit=unit, enabled=enabled, done=True)


def back(path, run=onboarding.run, answers=None, within=STARTS, sleep=time.sleep, clock=time.monotonic):
    """OpenClaw on again. The app uses it only once the Gateway answers; until then it works on without. One that was cut off goes on."""
    config, last = onboarding.load(path), kept(path)
    if not openclaw_off.on(config) and (last.get('to') != 'back' or last.get('done')):
        return
    unit, enabled = last.get('unit') or openclaw_gateway.unit(run), last.get('enabled') is not False
    if not unit:
        raise Refused(['OpenClaw’s Gateway is not here any more. The Machine works on without it.'])
    keep(path, to='back', unit=unit, enabled=enabled)
    ours = openclaw_off.on(config) and own_bot(config)
    if ours:  # the bot has one reader at a time: the app starts again as one that waits for the Gateway
        service.stop(run=run)
    began = gateway(run, unit, enabled, True)
    if ours:
        service.start(run=run)
    if not began:
        raise Refused(['OpenClaw’s Gateway could not be started. The Machine works on without it.'])
    answers = answers or (lambda: openclaw_gateway.accepts(openclaw_gateway.port(config, run)))
    until = clock() + within
    while not answers():
        if clock() >= until:
            raise Refused(['OpenClaw’s Gateway was started but doesn’t answer yet. The Machine works on without it; try again in a few minutes.'])
        sleep(2)
    write(path, False)
    if not app_up(run, sleep):
        raise Refused(['OpenClaw runs again, but The Machine did not start. Try again: assistant openclaw back'])
    record(path).unlink(missing_ok=True)
