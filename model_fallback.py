"""A fallback model that carries work past the sign-in's usage limits (machine/models/budget.py, docs/help/model.md, "With a fallback").

The usage rules (machine/models/budget.py: pacing at 65/85% of the 5-hour window and the day's share of the week, holding
everything once a limit is reached) protect a sign-in whose limits are shared with the owner's own chats. When
OpenClaw has a fallback in `agents.defaults.model.fallbacks` that is billed apart from the main model (another
provider: a custom provider, an API key, another plan), it takes over once the main model reaches its limit (OpenClaw
treats a usage limit as a rate limit and moves to the next model), so holding work back only makes it wait.

So the rules are set aside while such a fallback is known to work: its last check answered within OK_SECONDS and
nothing failed since. The check is one tiny one-shot turn on that model alone (`openclaw infer model run --model`, or
Claude Code's own print mode on the Claude CLI route: turn; strict: no other model answers for it), made only while
the main model's limits hold work back or a to-do waits on a provider failure, at most every CHECK_GAP. A failed
check, or a run that still ended on a usage limit, brings the rules back until a check passes.
No content goes out: the prompt is fixed."""
from __future__ import annotations

import json
import subprocess
import threading
import time
from pathlib import Path

from machine.models import claude_print
from machine.models import budget as model_budget
from machine import model_family
from models import background_swap
from machine import openclaw_gateway
from machine import claude_plan, openclaw_cli, openclaw_off, ours_first

OK_SECONDS = 3600       # a check that passed counts this long
REFRESH_SECONDS = 2700  # checked again this old, while it matters, so it doesn't lapse
CHECK_GAP = 900         # never checked more often than this
TIMEOUT = 90
PROMPT = 'Reply with OK.'


def configured(config):
    """(primary, [fallbacks]) from openclaw.json (`agents.defaults.model`); ('', []) when unreadable."""
    path = Path((openclaw_off.ai(config) or {}).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json')
    try:
        model = json.loads(path.read_text()).get('agents', {}).get('defaults', {}).get('model')
    except (OSError, ValueError, AttributeError):
        return '', []
    if isinstance(model, str):
        return model.strip(), []
    if not isinstance(model, dict):
        return '', []
    primary = model.get('primary') if isinstance(model.get('primary'), str) else ''
    fallbacks = [m.strip() for m in model.get('fallbacks') or [] if isinstance(m, str) and '/' in m.strip()]
    return primary.strip(), fallbacks[:8]


def separate(primary, fallbacks, config=None):
    """Background fallbacks billed apart from the primary, replacing GPT Astra with an allowed Sol when possible."""
    own = model_budget.provider_of(primary)
    out = []
    for ref in fallbacks:
        provider = model_budget.provider_of(ref)
        if not provider or provider == own:
            continue
        if model_family.astra(ref):
            swap = background_swap(config, ref) if config is not None else None
            if not swap:
                continue
            ref = '/'.join(swap)
        if ref not in out:
            out.append(ref)
    return out


def claude_route(config, model=None):
    """Whether `model` (else the main model) runs through Claude Code: OpenClaw's Claude CLI route (a `claude-cli/*` ref,
    or an `anthropic/*` one pinned to it, chat_model.claude_code). `openclaw infer model run` never takes that route: it
    looks for an Anthropic API key and fails ("No API key found"), while reviews and preparations run fine on the same
    sign-in through Claude Code."""
    return bool(claude_print.ref(config, model or configured(config)[0] or None))


def _run_json(run, args, timeout):
    """(returncode, data, stderr) of one OpenClaw command with --json. Raises OSError and TimeoutExpired."""
    result = run(args, capture_output=True, text=True, timeout=timeout)
    try:
        data = json.loads(result.stdout or '{}')
    except ValueError:
        data = {}
    return result.returncode, data if isinstance(data, dict) else {}, getattr(result, 'stderr', '')


CHATGPT_ENDED = 'ChatGPT ended this sign-in. Sign in to ChatGPT again.'


def without_openclaw(config, model):
    """turn() with OpenClaw off: the owner's ChatGPT plan by its own way, anything else through our own engine."""
    from machine import chatgpt_plan
    from machine.credentials import own_chatgpt
    if chatgpt_plan.takes(config, model):
        try:
            own_chatgpt.access(config, True)
        except own_chatgpt.Refused as refused:
            if str(refused) == 'no_background':  # the owner kept work The Machine starts itself off their plan
                raise ConnectionRefusedError from None  # so not checked, never "it doesn't answer" (model_check.NOT_REACHED)
            if str(refused) == 'signed_out' and not openclaw_off.lean(config) and own_chatgpt.status(config).get('ended'):
                return False, {'error': {'message': CHATGPT_ENDED}}, ''  # nothing else has a sign-in here (model_check.oauth_signed_out)
    if chatgpt_plan.takes(config, model):
        from machine.help import chat as help_chat
        import model_service
        try:
            text = model_service.run(config, PROMPT, model, timeout=TIMEOUT, purpose='model_check')
            return bool(text), {'outputs': [{'text': text}]}, ''
        except help_chat.Unavailable as error:
            return False, {'error': {'message': chatgpt_plan.NOT_ON_PLAN if chatgpt_plan.missing(config, model) else str(error)}}, ''
    from machine.engine import account  # only here: an app with OpenClaw loads none of it
    ok, error = account.check(config, model)
    return ok, {'error': {'message': error}} if error else {}, ''


def turn(config, model=None, run=openclaw_cli.run):
    """(ok, data, stderr): one tiny fixed-prompt turn through the Gateway on `model` alone, else on the main model.

    API keys and the ChatGPT sign-in: `openclaw infer model run --gateway`, a raw model call (no tools, no session).
    The Claude CLI route: Claude Code's own print mode on that model (machine/models/claude_print.py), the executable and sign-in
    reviews run on (signed in as they are: only as the Gateway is while those run there, claude_print.env), with no tools, skills or workspace files: about 550 tokens, where a Gateway agent turn took about
    48,000. It has no fallbacks, so only that model can answer. Raises OSError and TimeoutExpired."""
    claude = claude_print.ref(config, model or configured(config)[0] or None)
    if claude:
        try:
            # Claude Code is not an `openclaw` command: it takes no slot (openclaw_cli.ungated)
            text = claude_print.run(config, PROMPT, claude, 'off', TIMEOUT, openclaw_cli.ungated(run), gateway=not ours_first.works(config, claude))
            if claude_plan.said_no(claude) and (model or not ours_first.works(config, claude)):  # the plan's next one answered: no answer for the one asked about, nor for work that OpenClaw does
                return False, {'error': {'message': f'The model `{claude_plan.bare(claude)}` does not exist for this sign-in.'}}, ''
            return True, {'outputs': [{'text': text}]}, ''
        except claude_print.Failed as error:
            return False, {'error': {'message': str(error)}}, ''
    if openclaw_off.on(config):
        return without_openclaw(config, model or configured(config)[0])
    if run in (openclaw_cli.run, openclaw_cli.try_run) and ours_first.works(config, model or configured(config)[0]):
        found = without_openclaw(config, model or configured(config)[0])
        if found[0]:  # else OpenClaw is asked too: work that ours can't do goes there, and it has the provider's own words
            return found
    if openclaw_gateway.wait(config) is None:  # a starting Gateway: the command's startup cleanup would end it
        raise ConnectionRefusedError  # still starting after openclaw_gateway.READY: not reached (model_check.NOT_REACHED)
    binary = str((config or {}).get('openclaw') or 'openclaw')
    args = [binary, 'infer', 'model', 'run', '--gateway', '--json'] + (['--model', model] if model else []) + ['--prompt', PROMPT]
    code, data, stderr = _run_json(run, args, TIMEOUT)
    texts = [o.get('text') for o in data.get('outputs') or [] if isinstance(o, dict) and isinstance(o.get('text'), str)]
    return code == 0 and data.get('ok') is True and any(t.strip() for t in texts), data, stderr


def probe(config, model, run=openclaw_cli.try_run):
    """One tiny turn on `model` alone through the Gateway (turn). True when it answered; None when it never started
    because another `openclaw` command ran (background work: openclaw_cli.try_run), so it is checked on a later round."""
    try:
        return turn(config, model, run)[0]
    except openclaw_cli.SlotBusy:
        return None
    except (OSError, subprocess.TimeoutExpired):
        return False


class Health:
    """What the checks found, per fallback model, in memory: a restart checks again when it matters."""

    def __init__(self, check=probe):
        self.check, self.seen, self.lock = check, {}, threading.Lock()

    def working(self, models, now_s=None):
        """The first of `models` known to work now, or None."""
        now_s = time.time() if now_s is None else now_s
        for model in models:
            seen = self.seen.get(model) or {}
            ok = seen.get('ok', 0)
            if ok > now_s - OK_SECONDS and ok >= seen.get('failed', 0):
                return model
        return None

    def doubt(self, now_s=None):
        """A run ended on a usage limit after all: no fallback counts as working until a check passes again."""
        now_s = time.time() if now_s is None else now_s
        with self.lock:
            for seen in self.seen.values():
                seen['failed'] = max(seen.get('failed', 0), now_s)

    def observed(self, model, ok):
        """A terminal Gateway receipt is also evidence for the exact configured model that served it."""
        with self.lock:
            self.seen.setdefault(model, {})['ok' if ok else 'failed'] = time.time()

    def refresh(self, config, models, now_s=None):
        """Checks the fallbacks in order until one works, skipping those checked within CHECK_GAP or found working
        within REFRESH_SECONDS. Returns the working one, or None. Blocks for the checks: call it from a worker."""
        now_s = time.time() if now_s is None else now_s
        for model in models:
            seen = self.seen.setdefault(model, {})
            if seen.get('ok', 0) > now_s - REFRESH_SECONDS and seen.get('ok', 0) >= seen.get('failed', 0):
                return model
            if seen.get('tried', 0) > now_s - CHECK_GAP:
                continue
            seen['tried'] = now_s
            passed = self.check(config, model)
            if passed is None:  # not checked (no slot free): neither works nor failed, and the round ends here
                seen.pop('tried', None)
                break
            with self.lock:
                seen['ok' if passed else 'failed'] = time.time()
            if passed:
                return model
        return self.working(models, now_s)
