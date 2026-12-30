"""Everything in this app that starts an `openclaw` command or asks OpenClaw's Gateway something, and how often it did.

The Machine's own engine and sign-ins go first wherever they can do the same (machine/ours_first.py). CALLERS is what is left, each with
its reason: tests/test_openclaw_use.py finds every such place in the code and holds the two to each other, so none is added unseen.

Each start or question is one line in a file beside the database (note), from whichever process made it, and once a day the service
log says how many there were, by place (daily): `openclaw use day=2026-12-25 total=0`."""
from __future__ import annotations

import logging
import os
import sys
from collections import Counter
from pathlib import Path

import portable
import timeutil

LAYER = 0
LOG = logging.getLogger('personal-assistant')
NAME = 'openclaw-use.log'
ENV = 'THE_MACHINE_OPENCLAW_USE'  # the same file, for the readers that are programs of their own (integrations/linkedin_inbox.py, x_inbox.py)
MOST = 2_000_000  # bytes: past this, today is no longer counted line by line
UP = '-'  # a day the app ran: only such a day can say 0

file = None  # set once, as the app or a command loads its config (start). None (a test, a tool): nothing is counted

FIRST = 'ours first'  # our own way is asked before it, and this only when ours can't
STAYS = 'stays'       # only OpenClaw can say or do this
THEIRS = 'on a press'  # the owner, the installer or support works on OpenClaw itself
CALLERS = {
    # what runs in the service
    'model_service.py:_turn': (FIRST, 'a one-shot question no way of ours takes: another person started it, no yes for the Machine’s own work, or a model the account doesn’t list'),
    'machine/help/chat.py:openclaw_model_run': (FIRST, 'the same through the command, when the Gateway helper is away'),
    'machine/learning/missed_work.py:model_run': (THEIRS, 'only when a test hands it a command of its own'),
    'model_fallback.py:turn': (FIRST, 'the check of a model that didn’t answer our way, or that only OpenClaw reaches'),
    'models.py:_gateway_has': (FIRST, 'whether a model only OpenClaw reaches is signed in'),
    'models.py:_read_model_ready': (FIRST, 'the same through the command'),
    'chat_model.py:gateway_call': (FIRST, 'the models in OpenClaw’s settings that we can’t run, a few times a day'),
    'model_check.py:call': (FIRST, 'readies its agent for a first review, when reviews run there'),
    'machine/app/preparation.py:program': (FIRST, 'a run of a kind, or on a model, our engine doesn’t take'),
    'machine/run_status.py:check': (FIRST, 'how such a run goes'),
    'machine/app/talk.py:memory_search': (FIRST, 'the notes OpenClaw’s own chats left, when its index is the one in use'),
    'machine/app/secondhand.py:secondhand_photo_ask': (FIRST, 'a picture on a Machine without any AI our own ways reach'),
    'machine/ai/photo_reading.py:by_openclaw': (FIRST, 'the same for a photo from a chat or on a new to-do'),
    'machine/signin_search.py:provider_set_up': (FIRST, 'whether a search provider is set up, when its settings can’t be read'),
    'machine/signin_search.py:_chatgpt': (FIRST, 'a search on a ChatGPT sign-in that only OpenClaw has, or that OpenAI refused us'),
    'machine/app/meeting_prep.py:meeting_prep_search': (FIRST, 'the search provider the owner set up in OpenClaw, when the model’s own search can’t'),
    'machine/engine/tools/search.py:_provider': (FIRST, 'the same for a run'),
    'machine/voice/voice_input.py:providers': (FIRST, 'what writes down voice there; asked again when its settings or sign-ins changed'),
    'machine/voice/voice_input.py:openai_transcribe': (FIRST, 'voice on a ChatGPT sign-in: OpenAI takes no sound from other apps'),
    'machine/voice/voice_notes.py:transcribe': (FIRST, 'as openai_transcribe'),
    'machine/voice/voice_input.py:transcribe': (FIRST, 'the same, while someone speaks'),
    'machine/voice/voice_input.py:_worker': (FIRST, 'its program for that'),
    'machine/talk_live.py:__init__': (FIRST, 'Talk on a ChatGPT sign-in: only OpenClaw has a way for it'),
    'machine/talk_live.py:helper': (FIRST, 'the same'),
    'machine/model_usage.py:usage_status': (STAYS, 'how much of a plan is used: no sign-in of ours says it; the command only when its Gateway doesn’t answer us'),
    'machine/engine/gateway_ask.py:usage': (STAYS, 'the same, over a connection'),
    'machine/engine/tools/browser_owner.py:_ask': (STAYS, 'whether the owner has taken over the browser: only OpenClaw knows'),
    'machine/engine/tools/browser_start.py:ready': (STAYS, 'starts it while OpenClaw is in use: OpenClaw works in a browser we started, but can’t stop it, and after that no longer starts its own (2026.11.33)'),
    'machine/browser.py:browser': (STAYS, 'the same browser, when it hangs'),
    'integrations/linkedin_inbox.py:oc': (FIRST, 'the same browser, for LinkedIn, while it doesn’t run (machine/reader_browser.py)'),
    'integrations/x_inbox.py:oc': (FIRST, 'and for X'),
    'machine/engine/tools/mcp_settings.py:renew': (STAYS, 'a tool server signed in there: a second one renewing it would end that sign-in'),
    'machine/app/card_chat.py:card_chat_gateway': (STAYS, 'an old chat that ran there'),
    'machine/delivery/telegram.py:telegram_request': (FIRST, 'Telegram while it is OpenClaw’s bot'),
    'machine/app/feedback.py:native_change_prompt': (FIRST, 'the same, for the question after Change'),
    'machine/sources/android.py:snapshot': (STAYS, 'an Android phone paired with OpenClaw'),
    'machine/upkeep/model_discovery.py:step': (STAYS, 'adds a newer model to OpenClaw’s own settings, once a day at most'),
    'machine/upkeep/newer_opus.py:_openclaw': (STAYS, 'moves Opus 5.5 to 5.6 in OpenClaw’s own settings, once'),
    'machine/upkeep/memory_rebuild.py:list_jobs': (STAYS, 'OpenClaw’s own memory index, when it is stuck'),
    'machine/upkeep/memory_rebuild.py:switch_jobs': (STAYS, 'the same'),
    'machine/upkeep/memory_rebuild.py:start_rebuild': (STAYS, 'the same'),
    'machine/skills/core.py:_cli': (STAYS, 'OpenClaw’s skills, asked again when something of them changed; installing one'),
    # its own things, when somebody works on them
    'machine/app/routines.py:openclaw_job_off': (THEIRS, 'a job of theirs that became a routine'),
    'browser_viewer.py:install': (THEIRS, 'setup'),
    'machine/knowledge/gbrain.py:server': (THEIRS, 'GBrain in OpenClaw'), 'machine/knowledge/gbrain.py:plugin': (THEIRS, 'GBrain in OpenClaw'),
    'machine/knowledge/gbrain.py:link': (THEIRS, 'GBrain in OpenClaw'), 'machine/knowledge/gbrain.py:unlink': (THEIRS, 'GBrain in OpenClaw'),
    **{f'installer.py:{name}': (THEIRS, 'the installer') for name in ('set_up_on_claude', 'offer_openclaw', 'bridge_in_openclaw', 'restore_model_runtime', 'install_plugin',
       'staged_swap', 'quiet_openclaw', 'start_thinking', 'gateway_health', 'uninstall')},
    **{f'onboarding.py:{name}': (THEIRS, 'setup and the doctor') for name in ('pairing_requests', 'telegram_from_pairing', 'android_nodes', 'set_telegram', 'doctor')},
    'machine/setup/support.py:report': (THEIRS, 'a support report'), 'machine/setup/support.py:bundle': (THEIRS, 'a support report'),
    'machine/delivery/openclaw_telegram.py:apply': (THEIRS, 'the installer and assistant telegram on'),
    'machine/setup/service.py:model_runtime': (THEIRS, 'the installer'),
    'machine/openclaw_switch.py:at_work': (THEIRS, 'assistant openclaw'), 'machine/openclaw_switch.py:command': (THEIRS, 'assistant openclaw'),
    'machine/openclaw_switch.py:slim': (THEIRS, 'assistant openclaw'),
}
ROOT = Path(__file__).resolve().parents[1]


def start(config):
    """Where this process counts from now on."""
    global file
    file = Path((config or {}).get('database') or '~/.local/share/personal-assistant/events.sqlite').expanduser().with_name(NAME)
    os.environ[ENV] = str(file)


def caller(frame):
    """The nearest place in CALLERS on the way here; else where it was started, by its file and function."""
    first = None
    while frame is not None:
        code = frame.f_code
        try:
            name = f'{Path(code.co_filename).relative_to(ROOT).as_posix()}:{code.co_name}'
        except ValueError:
            name = None
        if name in CALLERS:
            return name
        if name and first is None and not name.startswith('machine/openclaw_'):
            first = name
        frame = frame.f_back
    return first or 'unknown'


def note(name=None):
    """One start or question more. Never in the way of the work: a file that can't be written loses the count."""
    if file is None:
        return
    try:
        _add(name or caller(sys._getframe(1)))
    except OSError:
        pass


def _add(name):
    with open(file, 'a', encoding='utf-8') as out:
        if out.tell() < MOST:
            out.write(f'{timeutil.today()} {name}\n')  # one short write to a file opened to append: whole, also from two processes


def daily():
    """Says each day that ended in the log, with its places, and forgets it. For the service, every now and then."""
    if file is None:
        return
    today = str(timeutil.today())
    with open(file, 'a+', encoding='utf-8') as kept:
        portable.lock(kept)
        kept.seek(0)
        days = {}
        for line in kept.read().splitlines():
            day, _, name = line.partition(' ')
            days.setdefault(day, Counter())[name] += 1
        ended = sorted(day for day in days if day < today)
        for day in ended:
            of = days[day]
            up = of.pop(UP, 0)
            if up or of:
                LOG.info('openclaw use day=%s total=%d%s', day, sum(of.values()), ''.join(f' {name}={n}' for name, n in of.most_common()))
        if ended or not days.get(today, {}).get(UP):
            rest = [line for line in _lines(kept) if line.partition(' ')[0] >= today]
            kept.seek(0)
            kept.truncate()
            kept.writelines(f'{line}\n' for line in rest)
            if not days.get(today, {}).get(UP):
                kept.write(f'{today} {UP}\n')


def _lines(kept):
    """Read again just before it is rewritten: another process may have added one."""
    kept.seek(0)
    return kept.read().splitlines()
