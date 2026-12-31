"""`assistant openclaw off | lean | unused | back | status`: The Machine without OpenClaw, with only its ChatGPT sign-in, beside an OpenClaw that
is the owner's alone, and with all of it again.

needs() says, in plain sentences, what on this Machine still needs OpenClaw. While it says anything, off() changes nothing.
It reads the settings, OpenClaw's own files and the database; it asks no model and changes nothing. What can't be read counts
as needed. off() writes down each step before it takes it (kept),
stops the Gateway and keeps it from starting; nothing of OpenClaw's is removed. back() starts it
again and lets the app use it only once it answers. lean() keeps it running with the settings of machine/openclaw_lean.py, for the
model calls of our own engine alone. OpenClaw's own settings wait next to them meanwhile (BEFORE, GIVEN), and what the owner
changes in between stays. unused() leaves OpenClaw running as it is and only takes our bridge out of it, so it needs no service of a known kind; its
jobs, chats and agents are no reason against it."""
import contextlib
import dataclasses
import datetime as dt
import json
import os
import re
import shutil
import sqlite3
import time
from pathlib import Path

import chat_model
import model_fallback
import models
import onboarding
from machine.routines import openclaw_records
from machine.setup import service
import timeutil
from machine.voice import own_voice, voice_input, voice_notes
from machine import bridge_wait, chatgpt_plan, feature_flags, gpt_live, openclaw_cli, openclaw_gateway, openclaw_lean, openclaw_off, own_address, todo_states, waiting_work
from machine.config import ROOT
from machine.dashboard_link import dashboard_link
from machine.sources import live_lookup
from machine.credentials import openclaw_side, own_chatgpt, tool_sign_in
from machine.credentials.vault import VaultError
from machine.model_usage import telegram_on
from machine.runs import going
from machine.upkeep import memory_rebuild

LAYER = 4
WORK = {  # what our own engine has to do here, by its name in `own_loop_kinds`, as the owner knows it
    'preparation': 'Do it and to-do chats', 'review': 'looking through new messages', 'profile': 'learning about you',
    'routine': 'routines', 'skills': 'Find my skills', 'once': 'short questions to the AI', 'batch_review': 'sorting new messages'}
TALK_DAYS = 30
FAMILY_DAYS = 90
FAMILY = 'Answers to questions from family are drafted on the ChatGPT plan through OpenClaw.'
SHOWN = 6  # names in one sentence
AGENT = 'main'  # OpenClaw's agent that The Machine uses
STARTS = 180  # seconds for the Gateway to answer again
BEFORE, GIVEN = '.before-lean', '.lean'  # next to openclaw.json: OpenClaw's settings as they were, and as lean() wrote them
BRIDGE, BRIDGE_ID = ROOT / 'openclaw-plugin', 'personal-assistant-bridge'
KEEP, KEEP_ID = ROOT / 'openclaw-plugin' / 'keep', 'the-machine-keep'  # what stays of ours in an OpenClaw that is the owner's alone
KEEPS = ('A small part of The Machine stays in your OpenClaw, as today: it blanks keys in saved chats, and with `block_key_files` on it keeps runs off the files with '
         'sign-in keys. Without it: add --without-key-guard.')
ADD_THERE = 'To use The Machine from your OpenClaw again, connect it on the dashboard: Settings, Apps, OpenClaw.'
TAPS_DAYS = 30  # how old a Telegram message may be whose buttons are still replaced
ROUTE = ROOT / 'openclaw-plugin' / 'route'  # all of ours that a lean Gateway loads
MISSING = object()
GATEWAY = 'openclaw-gateway.service'  # its usual name, for what status shows where none is found
PLANS = ('chatgpt', 'claude')  # Route.api of the owner's own plans
SETTLES = 5  # and for the app to stay up
BUSY = 'OpenClaw is still working on something, maybe a chat of yours in it. Try again when it is done.'
PROOF = 'The first to-do or review on the new ChatGPT sign-in is still to come.'
PLAN_OWN = 'Your ChatGPT plan may only be used for what you ask yourself. On the dashboard, Settings, Model, turn on “Also for work it does by itself”.'
UNSAID = 'OpenClaw doesn’t say whether a chat of yours is going on in it. One that is would be cut off.'


class Refused(Exception):
    """It stays as it is. reasons: plain sentences."""

    def __init__(self, reasons):
        super().__init__(' '.join(reasons))
        self.reasons = reasons
        self.undone = False  # it had begun, so the app was started again for it


def needs(config, now=None, lean=False, unused=False, untried=True, busy=True):
    """Why OpenClaw can't be off (or `lean`, or `unused`) here: sentences for the owner; [] when nothing needs it.
    untried False: leaves out the models that only have to prove themselves first (proves). busy False: what goes on right now, which ends by itself."""
    return [*engine(config, lean, unused, untried), *(ours_in_it(config) if unused else own_use(config, lean)), *(rebuilding(config) if busy else ()),
            *seen(config, lambda db: [*talk(config, db, now or timeutil.clock()), *(running(db) if busy else ())])]


def rebuilding(config):
    """The night that OpenClaw's memory is rebuilt, for which we switched the owner's jobs off: only we switch them on again."""
    folder = config.get('database') and Path(config['database']).expanduser().parent
    held = folder and (memory_rebuild.holding(folder) or (memory_rebuild.read_state(folder) or {}).get('jobs'))  # jobs: those not on again yet
    return ['OpenClaw is rebuilding its memory index, and The Machine turns your jobs there on again after it. Try again when it is done.'] if held else []


def seen(config, look):
    """What `look` finds in The Machine's own database."""
    try:
        with contextlib.closing(sqlite3.connect(f'file:{Path(config["database"]).expanduser()}?mode=ro', uri=True, timeout=5)) as db:
            return look(db)
    except (KeyError, sqlite3.Error):
        return ['The Machine’s own database could not be read just now.']


class Stopped(str):
    """A reason that is only about the AI in use: it ended, or our engine can't use it. On a Machine that is off already OpenClaw doesn't come
    back for that: its owner is asked to sign in again or choose another."""


SHORT = {'once', 'batch_review'}  # kinds of work a plan does without the engine's flag for them
NO_ENGINE = 'The Machine’s own engine is off here, so OpenClaw does the AI work.', 'The Machine’s own engine doesn’t start on this computer.'


def engine(config, lean=False, unused=False, untried=True):
    """What our own engine can't do yet with this setup."""
    if not feature_flags.on(config, 'own_loop'):
        return [NO_ENGINE[0]]
    from machine.engine import host, kinds, own_move, release
    from machine.engine import route as routes
    from machine.engine.tools import owner_settings
    out = [] if release.starts(host.program(config)) else [NO_ENGINE[1]]
    refs = used_models(config)
    ways = {ref: routes.route(config, *ref.split('/', 1)) for ref in refs}
    new = {ref: way for ref in refs if ways[ref] is None and (way := routes.untried(config, *ref.split('/', 1)))}
    ways.update({ref: dataclasses.replace(way, passed=('search',)) for ref, way in new.items()})  # what its trial has yet to show
    plans = bool(ways) and all(getattr(way, 'api', '') in PLANS and way.kind() != 'openclaw' for way in ways.values())  # their short questions never go through OpenClaw
    missing = {name: words for name, words in WORK.items() if not (does(config, kinds, name) or plans and name in SHORT)}
    if missing:
        ended = missing.keys() <= SHORT and any(way is None or way.kind() == 'openclaw' for way in ways.values())  # a plan did these until it stopped working
        out.append((Stopped if ended else str)('OpenClaw still does this work: ' + ', '.join(missing.values()) + '.'))
    if not refs and not signs_in_after(config):
        out.append(Stopped('No AI is chosen yet.'))
    if untried:
        out += [Stopped(f'The Machine’s own engine hasn’t tried {ref} yet. `assistant openclaw off` tries it first, with a few short questions.') for ref in new]
    cant = [ref for ref, way in ways.items() if way is None or way.kind() == 'openclaw' and not lean]  # that one goes over OpenClaw's own sign-in
    plan = own_chatgpt.status(config)
    if unused and own_move.here(config) and (on := [ref for ref in cant if own_move.on_plan(config, ref)]) and not (plan.get('signed_in') and plan.get('background')):
        cant = [ref for ref in cant if ref not in on]
        out.append('Your ChatGPT plan is signed in through OpenClaw, and that sign-in stays there. Sign in for The Machine too: assistant openclaw sign-ins'
                   if not plan.get('signed_in') else PLAN_OWN)
    out += [Stopped(f'The Machine’s own engine can’t use {ref} with your sign-in or key yet.') for ref in cant]
    own = {ref for ref, way in ways.items() if way and getattr(way, 'api', '') == 'chatgpt' and way.kind() != 'openclaw'}
    for ref, said in unanswered(config).items() if own else ():
        if ref in own and (said is False or untried and not lean):
            out.append(Stopped(f'Your ChatGPT plan doesn’t have {ref}. Choose another model on the dashboard, Settings, Model.' if said is False else
                               f'{ref} hasn’t answered on your ChatGPT sign-in for The Machine yet. Try again in a few minutes.'))
    if own and not plan.get('background'):
        out.append(Stopped(PLAN_OWN))
    kept = {setting for way in ways.values() if way for kind in kinds.KINDS.values() if kind.session
            for setting in kept_from(config, way, kind, lean)}
    without = {**config, openclaw_off.FLAG: openclaw_off.LEAN if lean else openclaw_off.UNUSED if unused else True}
    if any(owner_settings.of(config, way).search == 'provider' and not owner_settings.of(without, way).search for way in ways.values() if way):
        out.append('Web searches go through a search provider that is set up in OpenClaw.')
    if owner_settings.NO_BROWSER in kept:
        kept.discard(owner_settings.NO_BROWSER)
        out.append('The Machine’s own engine doesn’t work in a browser yet (own_loop_browser).')
    if kept:  # as the runner decides for each run (Runner.takes)
        out.append('Your OpenClaw settings have something the own engine doesn’t follow yet: ' + ', '.join(sorted(kept)) + '.')
    return out


def signs_in_after(config):
    """Whether someone new, with no AI yet, picked their ChatGPT plan: the hosting service says so. OpenClaw goes off first here, so their
    sign-in is The Machine's own from the start."""
    return config.get(own_chatgpt.MOVES) is True and config.get(openclaw_off.WANT) == 'off'


def proves(config, engine=None):
    """The models used here that none of us tested, tried now (machine/engine/trial.py): a sentence for each that failed."""
    from machine.engine import route as routes, trial
    if own_chatgpt.moves(config):
        ask_plan(config)
    new = {ref: way for ref in used_models(config) if (way := routes.untried(config, *ref.split('/', 1)))}
    if new:
        print(f"Trying {', '.join(new)} with a few short questions first. A model on a computer of your own can take ten minutes or more.", flush=True)
    return [f'{ref} didn’t pass the short trial that The Machine’s own engine does first. {trial.why(failed)}'
            for ref, way in new.items() if (failed := trial.run(config, way, engine))]


def prove_claude(config, engine=None):
    """A Claude plan does its short trial while OpenClaw is still on, so our engine can take work there one kind at a time (trial.py keeps
    how it went, once for all Claude models). None: nothing to try. Else the code of what failed, or '' when it passed."""
    from machine.engine import claude_program, route as routes, trial
    ways = [way for ref in used_models(config) if (way := routes.untried(config, *ref.split('/', 1))) and way.api == claude_program.API]
    return None if not ways else trial.run(config, ways[0], engine) or ''


def on_plan(config):
    """The models work here runs on that go over The Machine's own ChatGPT sign-in, with what each said (own_chatgpt.prove)."""
    said = own_chatgpt.status(config).get('models') or {}
    return {ref: said.get(ref.split('/', 1)[1]) for ref in used_models(config) if chatgpt_plan.takes(config, ref)}


def unanswered(config):
    """Those of on_plan that keep OpenClaw here: False where the plan doesn't have the model, None where it hasn't answered yet. Once
    OpenClaw is off only the first: it doesn't come back because a new model is still to be asked."""
    return {ref: said for ref, said in on_plan(config).items() if said is False or said is None and own_chatgpt.moves(config)}


def worked(config):
    """Whether a Do it or a review was done over The Machine's own ChatGPT sign-in, since they signed in."""
    since = own_chatgpt.status(config).get('signed_in_at')
    return bool(since) and bool(rows(config, "SELECT 1 FROM runtime_runs WHERE kind IN ('preparation','review') AND provider='openai' AND status='ok' AND at>=? LIMIT 1",
                                     dt.datetime.fromtimestamp(since, dt.timezone.utc).isoformat()))


def failed_try(config):
    """The step and code at which that sign-in went wrong last, and when, for the hosting service; None when it never did."""
    found = rows(config, 'SELECT detail FROM milestones WHERE name=?', own_chatgpt.TRY)
    try:
        return json.loads(found[0][0]).get('failed') if found else None
    except (TypeError, ValueError, AttributeError):
        return None


def ask_plan(config, ask=chatgpt_plan.answers_on):
    """The models of on_plan that haven't answered are asked now."""
    left = [ref.split('/', 1)[1] for ref, said in on_plan(config).items() if not said]
    if left:
        with contextlib.suppress(own_chatgpt.Refused, VaultError, OSError):  # unanswered() then still has them
            own_chatgpt.prove(config, list(dict.fromkeys(left)), ask)


def family_asks(config):
    """Whether family asked this Machine something lately whose answer it drafts on the ChatGPT plan. OpenAI's terms leave a turn someone
    else starts out of the new sign-in (chatgpt_plan.OWN), so without OpenClaw these would come without a draft."""
    since = (timeutil.clock() - dt.timedelta(days=FAMILY_DAYS)).isoformat()
    return any(chatgpt_plan.takes(config, ref) for ref in used_models(config)) and bool(rows(config, "SELECT 1 FROM fleet_in WHERE kind='question' AND at>=? LIMIT 1", since))


def kept_from(config, way, kind, lean):
    """The owner's settings that would keep these runs from our engine once OpenClaw is off, so with nobody to hand a to-do to. Not how its Gateway
    is reached: that says who has control of the browser, and once it stopped nobody but us has (browser_owner.here)."""
    from machine.engine.tools import owner_settings
    settings = owner_settings.of(config, way, kind.skills)
    settings.openclaw = False
    return [setting for setting in settings.keeps(kind.tools) if lean or not setting.startswith('gateway')]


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


def rows(config, sql, *values):
    try:
        with contextlib.closing(sqlite3.connect(f'file:{Path(config["database"]).expanduser()}?mode=ro', uri=True, timeout=5)) as db:
            return db.execute(sql, values).fetchall()
    except (KeyError, sqlite3.Error):  # a table this Machine never made
        return []


def ours_in_it(config):
    """What The Machine itself still gets from an OpenClaw that runs on for the owner."""
    accounts = [a for a in config.get('accounts') or () if isinstance(a, dict)]
    return [*phone(accounts), *starts_browser(config, accounts, False), *brain_there(config), *given(config)]


def phone(accounts):
    if any(a.get('service') == 'android' and a.get('node_id') for a in accounts):
        return ['Your Android phone sends its notifications through OpenClaw. The Machine’s own phone app can do that instead.']
    return []


def starts_browser(config, accounts, lean):
    if browser_apart(config) or not lean and browser_ours(config, accounts):
        return []
    readers = [shown for name, shown in (('linkedin', 'LinkedIn'), ('x', 'X')) if any(a.get('service') == name and not a.get('browser_cdp') for a in accounts)]
    return ['OpenClaw starts the browser that to-dos and routines use here' + (', and that ' + ' and '.join(readers) + (' are' if readers[1:] else ' is') + ' read in' if readers else '') + '.'
            + ('' if lean or has_chrome(config) else ' There is no Google Chrome or Chromium on this computer that The Machine could start itself: with one, that no longer needs OpenClaw.')]


def has_chrome(config):
    from machine.engine.tools import browser_start
    try:
        return browser_start.chrome(browser_start.place(config)) is not None
    except (browser_start.Unsure, AttributeError, TypeError, ValueError):
        return True  # not known, so nothing said about it


def brain_there(config):
    brain = config.get('gbrain')
    return ['GBrain works through OpenClaw.'] if isinstance(brain, dict) and brain.get('on') is True else []


def given(config):
    count = handed(config, False)
    return [f'{count} open to-do{"s need" if count != 1 else " needs"} something only OpenClaw has.'] if count else []


def signed_in_there(config):
    """The tool servers that OpenClaw is signed in to and The Machine itself isn't, nor connected to the service in its own way."""
    try:
        servers = (json.loads(openclaw_side.settings_file(config).read_text(encoding='utf-8')).get('mcp') or {}).get('servers') or {}
        wants = {n: s.get('url') for n, s in servers.items() if s.get('auth') == 'oauth' and s.get('enabled') is not False and not live_lookup.covers(config, s) and not own_address.ours(config, s, n)}
    except (OSError, ValueError, AttributeError):
        return []
    return [name for name, state in tool_sign_in.status(config, wants).items() if state != 'ok'] if wants else []


def own_use(config, lean=False):
    """What the owner uses OpenClaw for themselves, and what comes in through it."""
    out, state = [], openclaw_gateway.state_dir(config)
    jobs, _ = openclaw_records.read_state(config)
    if jobs is None:
        if (state / 'state' / 'openclaw.sqlite').exists():
            out.append('OpenClaw’s own jobs could not be read, so it isn’t sure whether you have any.')
    else:
        mine = [j for j in jobs[0] if j['enabled'] and not str(j['description'] or '').startswith('[managed-by=')]
        offered = {row[0] for row in rows(config, "SELECT origin FROM routines WHERE state='suggested' AND todo IS NOT NULL")}  # Add turns these jobs off
        ours, theirs = ([j['name'] or 'one without a name' for j in mine if ('openclaw:' + j['job_id'] in offered) is one] for one in (True, False))
        if ours:
            out.append('OpenClaw still runs scheduled jobs that to-dos made: ' + listed(ours) + '. Add them in The Machine under Routines > Suggested, and it runs them itself.')
        if theirs:
            out.append('OpenClaw still runs scheduled jobs of your own: ' + listed(theirs) + '. Turn off there what you no longer need.')
    try:
        path = Path(config.get('openclaw_config') or state / 'openclaw.json').expanduser()
        settings = json.loads(path.read_text(encoding='utf-8'))
        channels = settings.get('channels') or {}
        chats = sorted(name for name, c in channels.items() if name != 'defaults' and isinstance(c, dict) and c.get('enabled') is not False)
        agents = settings.get('agents') or {}
        agents = {*(agents.get('entries') or {}), *(str(a.get('id')) for a in agents.get('list') or ())} - {AGENT}
    except (OSError, ValueError, AttributeError):
        out.append('OpenClaw’s settings could not be read.')
        chats, agents = [], ()
    if str(config.get('telegram_owner') or '').strip() and 'telegram' not in chats:
        chats.append('telegram')
    if 'telegram' in chats and own_bot(config):
        chats.remove('telegram')
    if chats:
        out.append('OpenClaw still carries your chats on: ' + ', '.join(chats) + '.')
    if agents:
        out.append('OpenClaw has other agents of your own: ' + listed(agents) + '.')
    accounts = [a for a in config.get('accounts') or () if isinstance(a, dict)]
    return [*out, *phone(accounts), *starts_browser(config, accounts, lean), *brain_there(config), *given(config)]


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


def less(config, lean=False, unused=False):
    """What works on without OpenClaw (or with it `lean`) but does less then: sentences for the owner, said before it goes. The app asks a
    lean Gateway for the plan's usage and nothing else, so all the rest is the same."""
    refs = used_models(config)
    plan = any(chatgpt_plan.takes(config, ref) for ref in refs)
    here = models.included(config)
    then = {**config, openclaw_off.FLAG: openclaw_off.UNUSED if unused else openclaw_off.LEAN if lean else True}
    from machine.engine import route as routes
    others = routes.for_others(then) if plan else None
    accounts = [a for a in config.get('accounts') or () if isinstance(a, dict)]
    tools_ = [tool_sign_in.title(config, name) or name for name in signed_in_there(config)]
    chats = rows(config, 'SELECT count(DISTINCT p.suggestion_id) FROM preparation_runs p LEFT JOIN runs r ON r.id=p.job_id WHERE r.steps IS NULL')
    chats, done = chats[0][0] if chats else 0, handed(config, True)
    said = [
        (chats, f'{chats} to-do chat{"s" if chats != 1 else ""} from before can’t show all their replies: some are only in OpenClaw. They show again once it is back.'),
        (done, f'To-dos that need something only OpenClaw has can’t be finished. In the last 30 days: {done}.'),
        (not gpt_live.ready(config), 'Talk doesn’t work, also not on a watch.'),
        (gpt_live.hosted(config), 'Talk on a watch works once you have used Talk on a phone or computer.'),
        (plan and not lean, 'How much of your ChatGPT plan is used is no longer shown. The Machine still waits when it is used up.'),
        (plan, f'Questions from family members are answered with {others}: OpenAI allows only your own on your ChatGPT plan.' if others
         else 'Questions from family members get no draft answer: OpenAI allows only your own on your ChatGPT plan.'),
        (not plan and any(ref.startswith('openai/') for ref in refs), 'Meetings and Discoveries are looked into without web searches.'),
        (any(a.get('service') == 'whatsapp' for a in accounts) and not here and not voice_input.direct(then, picked=False) and not own_voice.ready(then),
         'WhatsApp voice notes are written down by the speech recognition on this computer.' if voice_notes.opens(then) else 'WhatsApp voice notes are not written down.'),
        (not voice_input.direct(then) and not own_voice.ready(then), 'Dictation uses the speech recognition on this computer or in your browser.'),
        (True, 'The Skills page shows OpenClaw’s own skills as they were last read. One from ClawHub comes in without its scripts.'),
        (not browser_apart(config) and browser_ours(config, accounts), 'A browser that hangs is not started again by itself: close its window, and the next to-do opens it again.'),
        (not here, 'New AI models are not added to the list by themselves.'),
        (bool(config.get('manage_url')), 'Your AI can’t write a new connector.'),
        (tools_, 'To-dos can’t use ' + listed(tools_) + ' until you sign in there for The Machine too: on the dashboard, Connections, Sign-ins. Only if you want them to.'),
        (unused and telegram_on(config) and not own_telegram(config) and bot_token(config), 'To-dos in Telegram have a button that opens them here. Doing, snoozing or changing one there doesn’t work any more. ' + GIVE_BOT),
        (unused and telegram_on(config) and not own_telegram(config) and not bot_token(config), 'To-dos no longer come in Telegram. ' + GIVE_BOT),
        (unused, 'A chat with OpenClaw no longer has The Machine’s own tools. ' + ADD_THERE),
        (not unused and own_bot(config) and not own_telegram(config), 'In Telegram, The Machine answers you itself. It doesn’t know what you said there before.'),
        (not unused and own_telegram(config) and bot_token(config, theirs=True), 'You can’t chat with OpenClaw in Telegram. The Machine’s own bot answers you as before.')]
    return [words for applies, words in said if applies]


def browser_apart(config):
    """Whether the assistant's browser runs without OpenClaw, as a hosted Machine's does: its settings name its address."""
    from machine.engine.tools import browser_start
    try:
        return browser_start.place(config).folder is None
    except (browser_start.Unsure, AttributeError, TypeError, ValueError):
        return False


def browser_ours(config, accounts):
    """Whether we can start that browser ourselves once OpenClaw is off, for runs and for the LinkedIn and X readers."""
    from machine.engine.tools import browser_start
    try:
        return browser_start.can(browser_start.place(config)) and not any(
            a.get('service') in ('linkedin', 'x') and not a.get('browser_cdp') and a.get('browser_profile') not in (None, '', browser_start.PROFILE) for a in accounts)
    except (browser_start.Unsure, AttributeError, TypeError, ValueError):
        return False


def browser_closed(config):
    """The browser we started closed, before OpenClaw may start it: one profile never has two programs."""
    from machine.engine.tools import browser_start
    try:
        return browser_apart(config) or browser_start.let_go(browser_start.place(config))
    except (browser_start.Unsure, AttributeError, TypeError, ValueError):  # not one that we could have started
        return True


def talk(config, db, now):
    """Talk, when it was used lately and has no way of its own to OpenAI."""
    if gpt_live.ready(config):
        return []
    since = int((now - dt.timedelta(days=TALK_DAYS)).timestamp() * 1000)  # as talk_live.py keeps them
    try:
        used = db.execute('SELECT 1 FROM talk_lines WHERE at>=? LIMIT 1', (since,)).fetchone()
    except sqlite3.OperationalError:  # never opened here: no such table
        return []
    return ['Talk, which you used in the last month, still needs OpenClaw.'] if used else []


def running(db):
    if db.execute("SELECT 1 FROM preparations WHERE status IN ('starting','running') LIMIT 1").fetchone() or any(going.background(db).values()):
        return ['Work is going on right now. Try again when it is done.']
    return []


def running_here(db):
    """running, on the way back: what waits because nobody here can start it holds nothing up, since that is what goes back for it."""
    reviews = db.execute("SELECT run_id,error FROM review_runs WHERE status IN ('starting','recovering')").fetchall() if waiting_work.has(db, 'review_runs') else ()
    held = {run for run, error in reviews if error == 'openclaw_unavailable'}
    started = db.execute("SELECT status,error FROM preparations WHERE status IN ('starting','running')").fetchall()
    if any(status == 'running' or error != 'openclaw_unavailable' for status, error in started) \
            or any(row['id'] not in held for rows in going.background(db).values() for row in rows):
        return ['Work is going on right now. Try again when it is done.']
    return []


def handed(config, closed):
    """How many open (or closed) to-dos our engine gave to OpenClaw in the last 30 days, as they needed something only it has. Not one that
    went there for a browser, from before our engine had its own (the call written down is then the browser's: tools/hand_over.py STAND_IN)."""
    found = rows(config, "SELECT count(DISTINCT p.suggestion_id) FROM runtime_runs r JOIN preparation_runs p ON p.job_id=r.id JOIN suggestions s ON s.id=p.suggestion_id "
                         "WHERE r.error='handed_over' AND (NOT EXISTS(SELECT 1 FROM runtime_calls c WHERE c.run_id=r.id AND c.tool='browser') "
                         "OR EXISTS(SELECT 1 FROM runtime_calls c WHERE c.run_id=r.id AND c.tool='hand_over')) "
                         f"AND s.status {'' if closed else 'NOT '}IN {todo_states.sql(todo_states.CLOSED)}")
    return found[0][0] if found else 0


# --- the switch itself ----------------------------------------------------------------------------------------------------


def kept(path):
    """The last switch: {'to': 'off' or 'back', 'unit', 'enabled', 'done'}, written before the first change it makes, so a command that
    was cut off is finished by the next one, and `back` starts the very unit `off` stopped, the way it started before."""
    try:
        found = json.loads(record(path).read_text(encoding='utf-8'))
        if not (isinstance(found, dict) and found.get('unit')):
            return {}
        if str(found['unit']).endswith('.service') if service.manager() == 'launchd' else str(found['unit']).startswith('ai.openclaw.'):
            found['unit'] = openclaw_gateway.unit()  # it came along from Linux to a Mac, or back: the one here
        return found
    except (OSError, ValueError):
        return {}


def finished_off(path):
    """Whether the switch to off ended well: before that the settings say off already, and it may still go back."""
    last = kept(path)
    return last.get('to') == 'off' and last.get('done') is True


def record(path):
    return Path(path).with_name('openclaw-switch.json')


def keep(path, **values):
    onboarding.write_private(record(path), json.dumps(values) + '\n')


def state(path, run=onboarding.run):
    """What is chosen, what really runs, whether a switch was cut off halfway, why OpenClaw can't be off and what does less without it."""
    config, last = onboarding.load(path), kept(path)
    unit = last.get('unit') or openclaw_gateway.unit(run)
    lean_ = openclaw_off.lean(config)
    unused_, never_ = openclaw_off.unused(config), openclaw_off.never(config)
    off_ = openclaw_off.on(config) and not lean_ and not unused_ and not never_
    needed = [] if off_ or unused_ or never_ else needs(config)
    from machine.engine import own_move
    alone = {**config, **own_move.ENGINE} if own_move.here(config) else config  # as unused() has it
    return {'off': off_, 'lean': lean_, 'unused': unused_, 'never': never_, 'gateway': openclaw_gateway.show(run, unit).get('ActiveState') if unit else None, 'app': service.active(run=run),
            'unfinished': last.get('to') if last and not last.get('done') else None, 'needs': needed,
            'can_lean': bool(needed) and not lean_ and not needs(config, lean=True), 'cant_unused': [] if unused_ or not needed else needs(alone, unused=True), 'missing': own_move.lost(config), 'take_over': unused_ and own_move.here(config) and not config.get(openclaw_off.AI),
            'less': [] if never_ else less(config, lean_, unused_)}


def settle(path, values, names=()):
    """config.json with these values, and without what else it has of `names`: in one step."""
    config = onboarding.load(path)
    onboarding.save(path, {**{name: value for name, value in config.items() if name not in names}, **values})


def write(path, value=None):
    config = onboarding.load(path)
    if value:
        config[openclaw_off.FLAG] = value
    else:
        config.pop(openclaw_off.FLAG, None)
    onboarding.save(path, config)


def app_up(run, sleep):
    """The app started again with its settings as they are now. Whether it stayed up."""
    if service.restart(service.UNIT_NAME, run=run).returncode:
        return False
    sleep(SETTLES)
    return service.active(run=run)


def gateway(run, unit, enabled, on, anew=False):
    """The Gateway's unit started (anew: also when it runs) or stopped, also for the next login when it was so. Whether it worked."""
    if service.manager() == 'launchd':
        return on_a_mac(run, unit, enabled, on, anew)
    steps = [['enable' if on else 'disable']] if enabled else []
    for step in (*steps, ['restart' if anew else 'start'] if on else ['stop']):
        if run(['systemctl', '--user', *step, unit], timeout=120).returncode:
            return False
    return on or not alive(run, unit)


def on_a_mac(run, unit, enabled, on, anew):
    """The same on a Mac: OpenClaw's LaunchAgent loaded or unloaded, as it keeps a stopped one alive."""
    switched_off = ['launchctl', 'disable', f'gui/{os.getuid()}/{unit}']
    if on:
        done = service.start(unit, run) if not anew and service.loaded(unit, run) else service.enable(unit, run)
        if not enabled:  # launchd loads only one that is switched on, and it wasn't for the next login
            run(switched_off, timeout=15)
        return done.returncode == 0
    if enabled and run(switched_off, timeout=15).returncode or service.stop(unit, run).returncode:
        return False
    until = time.monotonic() + service.LOAD_WAIT
    while alive(run, unit):  # launchd answers before the program has ended
        if time.monotonic() >= until:
            return False
        time.sleep(1)
    return True


def at_login(run, unit):
    """Whether the Gateway starts by itself at the next login."""
    if service.manager() == 'launchd':
        listed = run(['launchctl', 'print-disabled', f'gui/{os.getuid()}'], timeout=15).stdout or ''
        return not re.search(rf'^\s*"{re.escape(unit)}" => (disabled|true)\s*$', listed, re.M)
    return run(['systemctl', '--user', 'is-enabled', unit], timeout=15).stdout.strip() == 'enabled'


def alive(run, unit):
    return openclaw_gateway.show(run, unit).get('ActiveState') in ('active', 'activating', 'reloading', 'deactivating')


def begin(config, run, unit, enabled, anew, answers=None, within=STARTS, sleep=time.sleep, clock=time.monotonic):
    """The Gateway started, and answering."""
    if not gateway(run, unit, enabled, True, anew):
        raise Refused(['OpenClaw’s Gateway could not be started.'])
    answers = answers or (lambda: openclaw_gateway.up(openclaw_gateway.port(config, run)))
    until = clock() + within
    while not answers():
        if clock() >= until:
            raise Refused(['OpenClaw’s Gateway was started but doesn’t answer yet. Try again in a few minutes.'])
        sleep(2)


def at_work(config, run, unit):
    """How many of OpenClaw's sessions have work going on or waiting, a chat in its own web page too. None: it doesn't say."""
    if not alive(run, unit):
        return 0
    found = run([str(config.get('openclaw') or 'openclaw'), 'gateway', 'call', 'sessions.list', '--params', json.dumps({'activeOnly': True, 'limit': 500}),
                 '--json', '--timeout', '30000'], timeout=60)
    try:
        sessions = json.loads(found.stdout or '')['sessions']
        return None if found.returncode else sum(1 for s in sessions if s.get('hasActiveRun') is not False)
    except (ValueError, KeyError, TypeError, AttributeError):
        return None


def off(path, run=onboarding.run, **more):
    """OpenClaw off on this Machine, or Refused with everything as it was."""
    turn(path, True, run, **more)


def lean(path, run=onboarding.run, **more):
    """The Gateway for the ChatGPT sign-in alone, or Refused with everything as it was."""
    turn(path, openclaw_off.LEAN, run, **more)


def turn(path, to, run, check=None, agreed=False, sleep=time.sleep, **wait):
    """To off (True) or lean. agreed: the owner knows what does less then (less). One that was cut off goes on where it stopped."""
    config, last = onboarding.load(path), kept(path)
    had(config)
    if openclaw_off.unused(config) or 'unused' in (last.get('to'), last.get('from')):
        raise Refused(['The Machine doesn’t use OpenClaw here. First let it: assistant openclaw back'])
    was, name = config.get(openclaw_off.FLAG), 'off' if to is True else 'lean'
    halfway = last.get('to') == name and not last.get('done')
    if was == to and not halfway and last.get('to') != 'back':
        return
    openclaw_cli.closed = False  # this command asks OpenClaw itself
    unit, enabled, said = last.get('unit'), last.get('enabled') is not False, True
    if halfway and was == to:  # nothing new starts in OpenClaw since
        was = last.get('was')
    else:
        found = [unit] if unit else openclaw_gateway.units(run)
        reasons = (check or (lambda c: needs(c, lean=to is not True, untried=False) or proves(c) or needs(c, lean=to is not True)))(config)
        if not found:
            reasons = [*reasons, 'OpenClaw’s Gateway doesn’t run as a background service here, so it can’t be stopped or started from here.']
        elif len(found) > 1:
            reasons = [*reasons, 'More than one service can be OpenClaw’s Gateway here, so it isn’t sure which one to stop: ' + listed(found) + '.']
        busy = at_work(config, run, found[0]) if not reasons else 0
        if reasons or busy:
            raise Refused(reasons or [BUSY])
        said = busy is not None
        already = less(config, openclaw_off.lean(config)) if openclaw_off.on(config) else []
        fewer = [*([] if said else [UNSAID]), *(words for words in less(config, to is not True) if words not in already)]
        if fewer and not agreed:
            raise Refused(['Nothing needs OpenClaw here, but some things do less without it. If that is fine, add --yes:', *fewer])
        if not unit:
            unit = found[0]
            enabled = at_login(run, unit)
    keep(path, to=name, was=was, unit=unit, enabled=enabled)
    write(path, to)
    touched = False
    try:
        if not app_up(run, sleep):  # the app lets go of it first, and starts nothing more in it
            raise Refused(['The Machine did not start again, so everything is as it was.'])
        if said and (busy := at_work(config, run, unit)) != 0:
            raise Refused([BUSY if busy else UNSAID])
        if to is True:
            if not gateway(run, unit, enabled, False):
                raise Refused(['OpenClaw’s Gateway could not be stopped, so everything is as it was.'])
            whole(config)
        else:
            touched = True
            slim(config, run)
            begin(config, run, unit, enabled, True, sleep=sleep, **wait)
            remember(config)
    except Refused as refused:
        refused.undone = True
        if was != openclaw_off.LEAN:
            whole(config)
        undone_ = gateway(run, unit, enabled, was is not True, touched)
        write(path, was)
        if app_up(run, sleep) and undone_:
            if was:
                keep(path, to='off' if was is True else 'lean', unit=unit, enabled=enabled, done=True)
            else:
                record(path).unlink(missing_ok=True)
        raise
    keep(path, to=name, unit=unit, enabled=enabled, done=True)


def unused(path, run=onboarding.run, check=None, agreed=False, sleep=time.sleep, guard=True):
    """OpenClaw left to the owner: the app lets go of it and our bridge comes out; what blanks keys there stays (KEEP), unless not `guard`. Its Gateway, jobs, chats and settings stay as they are, and
    it isn't restarted. The model and its keys are taken over first (own_move.py), and each is tried; our engine's own switches go on with it.
    One that was cut off goes on where it stopped."""
    from machine.engine import own_move
    config, last = onboarding.load(path), kept(path)
    had(config)
    halfway = last.get('to') == 'unused' and not last.get('done')
    ours = own_move.here(config) and not config.get(openclaw_off.AI)  # the AI is still to be taken over
    if openclaw_off.unused(config) and not ours and not halfway and last.get('to') != 'back':
        if missing := own_move.lost(config):
            if not agreed:
                raise Refused([missing])
            own_move.without(config)
        if not guard:
            take_out(config, run)
        return
    if openclaw_off.on(config) and not openclaw_off.unused(config) or last.get('to') in ('off', 'lean'):
        raise Refused(['OpenClaw is off or lean here. First bring it back: assistant openclaw back'])
    openclaw_cli.closed = False  # this command asks OpenClaw itself
    before = last['before'] if isinstance(last.get('before'), dict) and (halfway or config.get(openclaw_off.AI)) else {name: config[name] for name in own_move.NAMES if name in config}
    values, unit = {openclaw_off.FLAG: openclaw_off.UNUSED}, last.get('unit') or openclaw_gateway.unit(run) or GATEWAY

    def undone_record():
        keep(path, **last) if last.get('done') else record(path).unlink(missing_ok=True)
    if ours or not halfway and not openclaw_off.unused(config):
        then = {**config, **own_move.ENGINE} if ours else config
        if reasons := (check or (lambda c: needs(c, unused=True, untried=False)))(then):
            raise Refused(reasons)
        fewer = [*(own_move.told(config, used_models(config), path) if ours else ()), *less(then, unused=True), *([KEEPS] if guard and in_openclaw(config) else [])]
        if fewer and not agreed:
            raise Refused(['The Machine can do without OpenClaw here. Read what changes, and if that is fine, add --yes:', *fewer])
        prove = check or (lambda c: proves(c) or needs(c, unused=True))
        keep(path, to='unused', unit=unit, before=before)
        try:
            if ours:
                values = own_move.bring(config, used_models(config), path, prove)
            elif reasons := prove(config):
                raise Refused(reasons)
        except (Refused, own_move.Refused) as refused:
            undone_record()
            raise refused if isinstance(refused, Refused) else Refused([str(refused)]) from None
    keep(path, to='unused', unit=unit, before=before)
    settle(path, values)
    try:
        if not app_up(run, sleep):  # the app lets go of it first
            raise Refused(['The Machine did not start again, so everything is as it was.'])
        if in_openclaw(config) and guard and not put(config, run, own_folder(config), KEEP_ID):  # before the bridge goes, so no chat is saved without it
            raise Refused(['OpenClaw did not take the small part that blanks keys in its chats, so everything is as it was. Without it: add --without-key-guard.'])
        if in_openclaw(config) and command(config, run, 'plugins', 'disable', BRIDGE_ID).returncode:
            raise Refused(['OpenClaw did not let go of The Machine’s part in it, so everything is as it was.'])
    except Refused:
        take_out(config, run)
        settle(path, before, own_move.NAMES)
        own_move.forget(path)
        app_up(run, sleep)
        undone_record()
        raise
    if openclaw_off.WANT in (config := onboarding.load(path)):  # sign_ins: they were for this
        config.pop(openclaw_off.WANT)
        onboarding.save(path, config)
    new_buttons(config)
    keep(path, to='unused', unit=unit, before=before, done=True)


def sign_ins(path):
    """Before `unused`: the dashboard asks for The Machine's own sign-ins to the owner's tools, while OpenClaw still does the work. (its address,
    the tools still to do)"""
    config = onboarding.load(path)
    left = signed_in_there(config)
    if left and not openclaw_off.on(config) and not config.get(openclaw_off.WANT):
        settle(path, {openclaw_off.WANT: openclaw_off.UNUSED})  # the running app takes it without a restart
    return dashboard_link(config, '#connections=signins'), [tool_sign_in.title(config, name) or name for name in left]


def plan_sign_in(path):
    """The same for the owner's ChatGPT plan, which OpenClaw is signed in to: where The Machine asks for its own. '' when nothing is to do there."""
    from machine.engine import own_move
    config = onboarding.load(path)
    done = own_chatgpt.status(config)
    if not own_move.here(config) or openclaw_off.never(config) or done.get('signed_in') and done.get('background') or not any(own_move.on_plan(config, ref) for ref in (*used_models(config), *model_fallback.configured(config)[1])):
        return ''
    if not own_chatgpt.offered(config):
        settle(path, {own_chatgpt.FLAG: True})  # this one too
    return dashboard_link(config, '#settings/model') or 'on the dashboard, Settings, Model'


def used_again(path, config, run, sleep, force=False):
    """back(), from unused: our bridge goes in as it is now, and the app uses OpenClaw again."""
    from machine.engine import own_move
    openclaw_cli.closed = False
    if openclaw_off.unused(config) and not force and (reasons := seen(config, running_here)):
        raise Refused(reasons)
    if not openclaw_gateway.running(config, run):  # it takes our part in at its next start only, and until then nobody would do the work
        raise Refused(['Your OpenClaw’s Gateway isn’t running, so The Machine works on without it. Start it, then try again: assistant openclaw back'])
    last = kept(path)
    before, now = last.get('before'), last.get('now') or {name: config[name] for name in own_move.NAMES if name in config}  # without a record only what says that OpenClaw is the owner's alone goes
    more = {'unit': last.get('unit') or GATEWAY, **({} if before is None else {'before': before})}
    keep(path, to='back', now=now, **{'from': 'unused'}, **more)

    def as_it_was(why):
        """Refused, with The Machine at work without OpenClaw as before, its own AI and keys too."""
        if now.get(openclaw_off.FLAG) != openclaw_off.UNUSED:  # a switch to `unused` that was cut off before it counted: OpenClaw still does the work
            raise Refused([why + '. Try again: assistant openclaw back'])
        command(config, run, 'plugins', 'disable', BRIDGE_ID)
        moved = {name: value for name, value in onboarding.load(path).items() if name in own_move.NAMES} != now
        if moved:
            settle(path, now, own_move.NAMES)
        up = app_up(run, sleep) if moved else service.active(run=run)
        keep(path, to='unused', done=True, **more)
        raise Refused([why + (', so The Machine works on without it.' if up else ', and The Machine is not running now. Everything is as it was: look at assistant doctor.') + ' Try again: assistant openclaw back'])
    if not put(config, run, BRIDGE, BRIDGE_ID):
        as_it_was('OpenClaw did not take The Machine’s part in')
    settle(path, {name: value for name, value in (before or {}).items() if name != openclaw_off.FLAG}, (openclaw_off.FLAG, openclaw_off.AI) if before is None else own_move.NAMES)
    if not app_up(run, sleep):
        as_it_was('The Machine did not start with OpenClaw')
    take_out(config, run)  # the whole bridge does its work again
    own_move.forget(path)
    new_buttons(config)
    record(path).unlink(missing_ok=True)


def command(config, run, *words, timeout=120):
    # the OpenClaw whose settings we read, also where it isn't the one this shell means
    named = {**({'OPENCLAW_CONFIG_PATH': str(openclaw_side.settings_file(config))} if config.get('openclaw_config') else {}),
             **({'OPENCLAW_STATE_DIR': str(openclaw_gateway.state_dir(config))} if config.get('openclaw_state') else {})}
    return run([str(config.get('openclaw') or 'openclaw'), *words], timeout=timeout, **({'env': {**os.environ, **named}} if named else {}))


def put(config, run, folder, name):
    """One of our plugins into OpenClaw, as it is here now. Whether it took it."""
    return not (command(config, run, 'plugins', 'install', '--link', '--force', '--accept-capabilities', str(folder), timeout=300).returncode or
                command(config, run, 'plugins', 'enable', name).returncode)


def own_folder(config):
    """KEEP as it is now, beside our data: linked from inside our big plugin's folder, OpenClaw doesn't take the big one in again (2026.11.33)."""
    return shutil.copytree(KEEP, Path(config['database']).expanduser().with_name('openclaw-keep'), dirs_exist_ok=True)


def take_out(config, run):
    if in_openclaw(config, KEEP_ID, False):
        command(config, run, 'plugins', 'disable', KEEP_ID)


def in_openclaw(config, name=BRIDGE_ID, unsaid=None):
    """Whether there is an OpenClaw whose settings have our bridge on. True too when they can't be read. KEEP is only there when they name it (`unsaid`)."""
    if not shutil.which(str(config.get('openclaw') or 'openclaw')):
        return False
    try:
        settings = onboarding.json5(files(config)[0].read_text(encoding='utf-8'))
        return ((settings.get('plugins') or {}).get('entries') or {}).get(name, {'enabled': unsaid}).get('enabled') is not False
    except FileNotFoundError:
        return False
    except (OSError, ValueError, AttributeError):
        return True


def new_buttons(config):
    """The Telegram messages of the last weeks are written anew by the app, with buttons that work now: OpenClaw reads that bot, and would take
    a tap on an old one as something the owner said to it. Nothing to do with a bot of The Machine's own."""
    if own_telegram(config):
        return
    since = (timeutil.clock() - dt.timedelta(days=TAPS_DAYS)).isoformat()
    try:
        with contextlib.closing(sqlite3.connect(Path(config['database']).expanduser(), timeout=30)) as db, db:
            db.execute(f"UPDATE deliveries SET needs_edit=1 WHERE message_id IS NOT NULL AND message_id NOT LIKE 'web-%' AND (updated_at>=? OR suggestion_id IN "
                       f'(SELECT id FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN)}))', (since,))
    except (KeyError, sqlite3.Error):  # the switch itself is done
        pass


GIVE_BOT = 'It keeps working if you first give The Machine a bot of its own: on the dashboard, Settings, Notifications.'


def own_telegram(config):
    """Whether The Machine has a Telegram bot of its own (machine/app/telegram_own.py), so nothing changes there."""
    from machine.delivery import telegram_bot
    return bool(telegram_bot.own(config))


def bot_token(config, theirs=False):
    """theirs: OpenClaw's bot, also when The Machine has one of its own."""
    from machine.delivery import telegram_bot
    return bool(telegram_bot.token({**config, telegram_bot.BEFORE: {}} if theirs else config))


def back(path, run=onboarding.run, sleep=time.sleep, force=False, **wait):
    """All of OpenClaw again. The app uses it only once the Gateway answers; until then it works on without. One that was cut off goes on.
    force: also while work goes on, which is cut off then."""
    config, last = onboarding.load(path), kept(path)
    had(config)
    if openclaw_off.unused(config) or 'unused' in (last.get('to'), last.get('from')):
        return used_again(path, config, run, sleep, force)
    if not openclaw_off.on(config) and (last.get('to') != 'back' or last.get('done')):
        return
    unit, enabled = last.get('unit') or openclaw_gateway.unit(run), last.get('enabled') is not False
    if not unit:
        raise Refused(['OpenClaw’s Gateway is not here any more. The Machine works on without it.'])
    openclaw_cli.closed = False  # this command asks OpenClaw itself
    slimmed = files(config)[1].exists()
    if openclaw_off.on(config) and not force and (reasons := seen(config, running_here)):  # its model calls go through a lean one, and its browser closes
        raise Refused(reasons)
    keep(path, to='back', unit=unit, enabled=enabled)
    ours = openclaw_off.on(config) and (own_bot(config) or not browser_apart(config))
    if ours and last.get('to') == 'back' and alive(run, unit):  # the last try got this far: The Machine isn't stopped again for a Gateway that still doesn't answer
        begin(config, run, unit, enabled, False, sleep=sleep, **wait)
    if ours:  # the bot has one reader and the browser one owner at a time: the app starts again as one that waits for the Gateway
        service.stop(run=run)
    try:
        if ours and not browser_closed(config):
            raise Refused(['The assistant’s browser is still open and didn’t close, so OpenClaw was not started. Close that Chrome and try again.'])
        whole(config)
        begin(config, run, unit, enabled, slimmed, sleep=sleep, **wait)
    finally:
        if ours:
            service.start(run=run)
    taken = config.get(openclaw_off.AI)
    settle(path, {}, (openclaw_off.FLAG, openclaw_off.AI))  # one chosen here meanwhile (own_move.choose) stays behind: OpenClaw has its own
    if not app_up(run, sleep):
        raise Refused(['OpenClaw runs again, but The Machine did not start. Try again: assistant openclaw back'])
    if taken:
        from machine.engine import own_move
        own_move.forget(path)
    record(path).unlink(missing_ok=True)


def had(config):
    if openclaw_off.never(config):
        raise Refused(['OpenClaw was never on this Machine. The Machine does everything itself.'])


def here(config):
    """How this Machine works now: 'off', 'lean', 'unused', 'never' or 'on'."""
    return 'never' if openclaw_off.never(config) else 'lean' if openclaw_off.lean(config) else 'unused' if openclaw_off.unused(config) else 'off' if openclaw_off.on(config) else 'on'


def follow(path, want, run=onboarding.run, act=True, force=False, sleep=time.sleep, **wait):
    """What a hosted Machine is told to be (`want`: 'off', 'lean' or 'on'), again every few minutes and after each change of its AI. It goes as
    far that way as it can: with an AI our engine can't use without OpenClaw it is lean, or all of OpenClaw comes back by itself, so work
    never stays without anyone who does it. act=False: only look. force, with 'on': back now, whatever runs. What is so afterward: {'want', 'is', 'why' (it isn't what was asked),
    'changed', 'undone' (it tried and had to go back), 'gateway', 'app', 'unfinished', 'waiting',
    'chatgpt_ready' (chatgpt_plan.ready), 'chatgpt_answers' (chatgpt_plan.answers), 'chatgpt_failed' (failed_try), 'proof' (it only waits for PROOF),
    'needs' (would_stay, only when it just looks while OpenClaw is on)}."""
    if want not in ('off', 'lean', 'on'):
        raise ValueError(want)
    config, why, undone_ = onboarding.load(path), [], False
    before = here(config)
    openclaw_cli.closed = openclaw_off.on(config)  # looking asks OpenClaw nothing; a switch opens it (turn, back)
    if before == 'never':
        why, act = ['OpenClaw was never on this Machine.'], False
    elif before == 'unused' or 'unused' in (kept(path).get('to'), kept(path).get('from')):  # the owner's own switch, never this one's
        why, act = ['The owner keeps OpenClaw for themselves here (assistant openclaw unused).'], False
    if act:
        try:
            why = toward(path, want, run, sleep, wait, force)
        except Refused as refused:
            why, undone_ = refused.reasons, refused.undone
    config, last = onboarding.load(path), kept(path)
    unit = last.get('unit') or openclaw_gateway.unit(run)
    return {'want': want, 'is': here(config), 'why': why, 'changed': here(config) != before, 'undone': undone_,
            'gateway': openclaw_gateway.show(run, unit).get('ActiveState') if unit else None, 'app': service.active(run=run),
            'unfinished': last.get('to') if last and not last.get('done') else None, 'waiting': waiting_work.oldest(config),
            'chatgpt_ready': chatgpt_plan.ready(config) and not unanswered(config), 'chatgpt_answers': chatgpt_plan.answers(config),
            'chatgpt_failed': failed_try(config), 'proof': why == [PROOF],
            **({'needs': would_stay(config)} if not act and before == 'on' else {})}


def would_stay(config):
    """Why OpenClaw would stay on if this Machine were told `off` now, apart from what runs at the moment and from which of
    the engine's flags are on yet (the hosting service sets those first). Only looks: no model is asked."""
    config = {**config, 'own_loop': True, 'own_loop_browser': True, 'own_loop_kinds': list(WORK)}
    tools_ = signed_in_there(config)
    return [*needs(config, busy=False), *(['The owner first signs in to these for The Machine, under Connections, Sign-ins: ' + listed(tools_) + '.'] if tools_ else ()),
            *([FAMILY] if family_asks(config) else ())]


def toward(path, want, run, sleep, wait, force=False):
    """follow's changes. Why it isn't what was asked; [] when it is."""
    config, last = onboarding.load(path), kept(path)
    if here(config) in ('unused', 'never'):  # chosen since follow looked
        return ['The owner keeps OpenClaw for themselves here (assistant openclaw unused).']
    if (config.get(openclaw_off.WANT) or 'on') != want:  # first: from here on work that nobody can do waits instead of failing
        config[openclaw_off.WANT] = want
        if want == 'on':
            config.pop(openclaw_off.WANT)
        onboarding.save(path, config)
    now, cut = here(config), last.get('to') if last and not last.get('done') else None
    anew = False
    why = [] if want == 'on' or now == 'on' or cut else stays_needed(config, now == 'lean', sleep)
    if cut and want != 'on' and cut != 'back':
        turn(path, True if cut == 'off' else openclaw_off.LEAN, run, agreed=True, sleep=sleep, **wait)
        now = cut
    elif cut and want == now == 'off' and not stays_needed(config, False, sleep):  # OpenClaw didn't start, and by now nothing needs it
        unit, enabled = last.get('unit') or openclaw_gateway.unit(run), last.get('enabled') is not False
        if unit and not gateway(run, unit, enabled, False):
            raise Refused(['OpenClaw’s Gateway could not be stopped.'])
        keep(path, to='off', unit=unit, enabled=enabled, done=True)
        return []
    elif cut or now != 'on' and (want == 'on' or why):
        back(path, run, sleep=sleep, force=force and want == 'on', **wait)
        now, anew = 'on', True
    if want == 'on':
        return []
    if now == 'off' and alive(run, last.get('unit') or openclaw_gateway.unit(run)):  # someone started it since
        gateway(run, last.get('unit') or openclaw_gateway.unit(run), last.get('enabled') is not False, False)
    if now == 'on' and (tools_ := signed_in_there(config)):  # nobody here reads what it would do less, so their tools don't stop unseen
        return ['The owner first signs in to these for The Machine, under Connections, Sign-ins: ' + listed(tools_) + '.']
    if now == 'on' and family_asks(config):  # nor do those drafts
        return [FAMILY]
    if now != 'off' and proof_due(config):
        return [PROOF]
    # The owner signed in anew so that it can be off: where it can't yet, all of OpenClaw simply stays
    ways = ('lean',) if want == 'lean' else ('off',) if now == 'on' and config.get(own_chatgpt.MOVES) is True else ('off', 'lean')
    for to in ways:
        if now == to:
            break
        if to == 'lean' and anew and (left := stays_needed(config, True, sleep)):  # a Gateway answers before it can make our calls
            return left
        try:
            turn(path, True if to == 'off' else openclaw_off.LEAN, run, agreed=True, sleep=sleep, **wait)
            break
        except Refused as refused:
            if refused.undone:
                raise
            why = why or refused.reasons
    return why if here(onboarding.load(path)) != want else []


def proof_due(config):
    """Whether OpenClaw, with the sign-in it has, still waits for the first work done on the new one. It works on meanwhile: a to-do or review
    whose run got no answer here is tried again there (runner.py better_there, reviews)."""
    return config.get(own_chatgpt.MOVES) is True and bool(on_plan(config)) and not worked(config)


def stays_needed(config, lean, sleep):
    """Why a Machine that is off or lean needs all of OpenClaw again. Asked again before it counts: a Gateway that starts anew, or a file that
    is just being written, is over in a moment. Off, it never comes back for the AI itself (Stopped), nor for more than an engine that can't
    work where another AI was connected since (openclaw_off.AI)."""
    ours = openclaw_off.AI in config
    for_it = lambda why: why if lean else [words for words in why if words in NO_ENGINE or not ours and not isinstance(words, Stopped)]  # noqa: E731
    proves(config)  # a new model is tried here and now, so OpenClaw doesn't come back only for that; how it went is in needs
    for pause in (0, 20, 20, 20) if lean else (0, 5):
        sleep(pause)
        why = for_it(needs(config, lean=lean, busy=False))
        if not why:
            return []
    return why


def files(config):
    """openclaw.json where it really is, its copy from before lean, and what lean wrote."""
    path = Path(config.get('openclaw_config') or openclaw_gateway.state_dir(config) / 'openclaw.json').expanduser().resolve()
    return path, path.with_name(path.name + BEFORE), path.with_name(path.name + GIVEN)


def slim(config, run):
    """openclaw.json with only what lean needs, once OpenClaw itself says that it can start with it."""
    path, before, given = files(config)
    try:
        text = path.read_text(encoding='utf-8')
        settings = onboarding.json5(text)
        slimmer = openclaw_lean.settings(settings)
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        raise Refused(['OpenClaw’s settings could not be read.']) from None
    if isinstance((slimmer.get('channels') or {}).get('telegram'), dict):  # the app reads that bot now, and a bot has one reader
        slimmer = {**slimmer, 'channels': {**slimmer['channels'], 'telegram': {**slimmer['channels']['telegram'], 'enabled': False}}}
    if not before.exists():
        onboarding.write_private(before, text)
    lighter = json.dumps(slimmer, indent=2, ensure_ascii=False) + '\n'
    onboarding.write_private(given, lighter)
    onboarding.write_private(path, lighter)
    if run([str(config.get('openclaw') or 'openclaw'), 'config', 'validate'], timeout=120).returncode:
        raise Refused(['OpenClaw doesn’t accept its settings for this, so everything is as it was.'])


def whole(config):
    """OpenClaw's settings as they were before lean, with what was changed since."""
    path, before, given = files(config)
    try:
        was, wrote, now = (p.read_text(encoding='utf-8') for p in (before, given, path))
    except OSError:  # it wasn't lean
        return
    if now != wrote:
        merged = undone(*(onboarding.json5(text) for text in (was, wrote, now)))
        was = json.dumps(merged, indent=2, ensure_ascii=False) + '\n'
    onboarding.write_private(path, was)
    before.unlink()
    given.unlink()


def undone(was, wrote, now):
    """`now` without what `wrote` changed in `was`; a value changed again since stays."""
    if now == wrote:
        return was
    if not isinstance(now, dict) or not isinstance(wrote, dict) or not (was is MISSING or isinstance(was, dict)):
        return now
    old = {} if was is MISSING else was
    out = {key: undone(old.get(key, MISSING), wrote.get(key, MISSING), now.get(key, MISSING)) for key in {**now, **old}}
    out = {key: value for key, value in out.items() if value is not MISSING}
    return MISSING if was is MISSING and not out else out


def loaded(config):
    return Path(config['database']).expanduser().with_name('openclaw-route-loaded')


def remember(config):
    """Which files of our small plugin the Gateway started with."""
    onboarding.write_private(loaded(config), bridge_wait.files(ROUTE))


def after_update(path, run=onboarding.run, **wait):
    """What an app update leaves to do while OpenClaw is off or lean, and a line about it. The big bridge is not put in: a Gateway
    that is brought back loads it from here. A lean one starts anew when our small plugin changed."""
    config, last = onboarding.load(path), kept(path)
    if openclaw_off.unused(config):
        if in_openclaw(config, KEEP_ID, False):
            own_folder(config)  # OpenClaw takes it at its next start
        return 'OpenClaw is yours alone on this Machine: left as it is'
    if not openclaw_off.lean(config):
        return 'OpenClaw is off on this Machine: left as it is'
    with contextlib.suppress(OSError):
        if loaded(config).read_text() == bridge_wait.files(ROUTE):
            return 'OpenClaw only signs in to ChatGPT here: left as it is'
    try:
        begin(config, run, last.get('unit') or openclaw_gateway.unit(run), last.get('enabled') is not False, True, **wait)
        remember(config)
    except Refused as refused:
        return str(refused)
    return 'OpenClaw only signs in to ChatGPT here: started again with the new files'
