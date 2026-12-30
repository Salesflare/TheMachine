"""Which model and thinking level answer in a chat: the default for chats (Settings, Model) and one chat's own choice
(the small pill under a to-do chat's or Help's message box).

The choices are what OpenClaw's running Gateway lists (`models.list`, its "configured" view: the configured models and
those of every provider with a sign-in, each with the thinking levels it supports for that model). Only models whose
provider is signed in (`available`) and that the owner's model allowlist allows are offered, so a Machine signed in with
ChatGPT only offers ChatGPT's models, and Claude's only show once Claude is connected.

A choice goes with each turn (the Gateway's `agent` call takes provider, model and thinking, also Help's one-shot turn
from model_service.py; its `infer model run` fallback takes --model and --thinking), so nothing in OpenClaw's own config changes and the Gateway never reloads or restarts.
Without any choice, turns run exactly as before: OpenClaw's main model and thinking level. The default for chats is
`chat_model` in config.json ({"model": "provider/id", "thinking": "high"}, either may be missing: then OpenClaw's); a
to-do's own choice is in the chat_models table, and Help's lives in the dashboard for that Help conversation. Background
work (reviews, drafts prepared ahead, the profile) keeps its own model (assistant.background_model).

Fast (the person's own choice, in the model menu under a to-do chat's message box; `chat_fast` in config.json, off by
default) runs the turns they wait on in a to-do chat on the provider's fast option, at a higher price: OpenAI's Fast
mode (service_tier "priority"), Codex's fast mode on a ChatGPT sign-in, Anthropic's fast mode (speed "fast") on Opus
with an API key. OpenClaw sends the right one for the model; the Gateway's model list says which models have one
(`supportsFastMode`, or a "priority" service tier). Only chat messages and a Do it the person started on the dashboard
are fast (fast_turn); preparations, reviews, syncs and everything else in the background never are."""
from __future__ import annotations

import json
import re
import subprocess
import time
from pathlib import Path
from machine.owner_error import OwnerError
from machine import openclaw_cli, openclaw_off, ours_first

# Every thinking level OpenClaw knows, from none to most; a model supports some of them.
LEVELS = ('off', 'minimal', 'low', 'medium', 'high', 'xhigh', 'adaptive', 'max', 'ultra')
REF = re.compile(r'[a-z0-9][a-z0-9._-]{0,39}/[A-Za-z0-9._:/-]{1,120}')
CATALOG_SECONDS = 600  # how long one reading of the Gateway's model list holds
MAX_MODELS = 80
FAST_TIERS = {'priority', 'fast', 'ultrafast'}  # service tiers that are a model's fast option


def initialize(db):
    db.execute('CREATE TABLE IF NOT EXISTS chat_models(suggestion_id TEXT PRIMARY KEY,model TEXT,thinking TEXT,updated_at TEXT NOT NULL)')
    # Preparation sessions a fast turn ran in: their next turn sets the session back to standard first (fast_reset)
    db.execute('CREATE TABLE IF NOT EXISTS chat_fast_sessions(session_job_id TEXT PRIMARY KEY,at TEXT NOT NULL)')


def fast_ran(db, session_job_id, at):
    db.execute('INSERT OR REPLACE INTO chat_fast_sessions(session_job_id,at) VALUES(?,?)', (session_job_id, at))


def fast_reset(db, session_job_id):
    """Whether this session ran a fast turn whose speed still needs setting back to standard."""
    return bool(db.execute('SELECT 1 FROM chat_fast_sessions WHERE session_job_id=?', (session_job_id,)).fetchone())


def fast_cleared(db, session_job_id):
    db.execute('DELETE FROM chat_fast_sessions WHERE session_job_id=?', (session_job_id,))


def openclaw_settings(config):
    path = Path((openclaw_off.ai(config) or {}).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json')
    try:
        data = json.loads(path.read_text())
    except (OSError, ValueError):
        return {}
    defaults = (data.get('agents') or {}).get('defaults') if isinstance(data, dict) else None
    return defaults if isinstance(defaults, dict) else {}


def main(config):
    """(model, thinking) OpenClaw answers with when nothing is chosen: agents.defaults.model.primary and
    agents.defaults.thinkingDefault; None for what it doesn't set."""
    defaults = openclaw_settings(config)
    model = defaults.get('model')
    model = model.get('primary') if isinstance(model, dict) else model
    thinking = defaults.get('thinkingDefault')
    return (model.strip() if isinstance(model, str) and REF.fullmatch(model.strip()) else None,
            thinking if thinking in LEVELS else None)


def allowed(config, ref):
    """Whether the owner's model allowlist (agents.defaults.models, or agents.defaults.modelPolicy.allow) lets a turn use
    this model. No allowlist allows every model."""
    defaults = openclaw_settings(config)
    keys = set()
    if isinstance(defaults.get('models'), dict):
        keys |= set(defaults['models'])
    policy = defaults.get('modelPolicy')
    if isinstance(policy, dict) and isinstance(policy.get('allow'), list):
        keys |= {k for k in policy['allow'] if isinstance(k, str)}
    return not keys or ref in keys or ref.split('/')[0] + '/*' in keys or '*' in keys


def runtime(config, key):
    """The agent runtime OpenClaw's config pins a model key to (agents.defaults.models[key].agentRuntime.id), or None."""
    models = openclaw_settings(config).get('models')
    entry = models.get(key) if isinstance(models, dict) else None
    found = entry.get('agentRuntime') if isinstance(entry, dict) else None
    return found.get('id') if isinstance(found, dict) and found.get('id') not in (None, 'default') else None


def claude_code(config, ref):
    """Whether a model ref runs through Claude Code: `claude-cli/*`, or an `anthropic/*` one the config pins to Claude
    CLI (the form OpenClaw 2026.11 lists and `openclaw doctor --fix` writes; older ones list `claude-cli/*`)."""
    provider = ref.split('/')[0]
    return provider == 'claude-cli' or (provider == 'anthropic' and
                                        (runtime(config, ref) or runtime(config, 'anthropic/*')) == 'claude-cli')


def claude_form(config):
    """The provider Claude Code's models go by in the picker: the main model's when it runs through Claude Code (so it
    stays the selected one), else `anthropic` when the config pins those to Claude CLI, else `claude-cli`."""
    main_model = main(config)[0]
    if main_model and claude_code(config, main_model):
        return main_model.split('/')[0]
    return 'anthropic' if runtime(config, 'anthropic/*') == 'claude-cli' else 'claude-cli'


def same_claude(config, ref, refs):
    """`ref` as the picker names it: itself when listed, else the same Claude Code model under its other name
    (`claude-cli/x` and `anthropic/x` pinned to Claude CLI), else None."""
    if not ref or ref in refs:
        return ref if ref in refs else None
    provider, _, name = ref.partition('/')
    if provider in ('anthropic', 'claude-cli') and claude_code(config, ref):
        other = ('claude-cli' if provider == 'anthropic' else 'anthropic') + '/' + name
        if other in refs and claude_code(config, other):
            return other
    return None


def parse_catalog(reply, config=None):
    """The models a chat can pick, from a `models.list` reply: [{'ref', 'name', 'levels', 'default'}], signed-in and
    allowed ones only, in the Gateway's order (each provider's recommended ones first). Claude Code's models show once,
    under one name (claude_form), whether the Gateway lists them as `claude-cli/*`, `anthropic/*` or both. The Gateway
    can't see Claude Code's own sign-in and may call its models unavailable: while the main model runs through Claude
    Code, they are offered all the same (else a Claude plan's chats had no model or thinking picker)."""
    out, seen = [], set()
    form = claude_form(config)
    main_model = main(config)[0]
    on_claude = bool(main_model) and claude_code(config, main_model)
    for row in (reply or {}).get('models') or []:
        if not isinstance(row, dict):
            continue
        ref = f"{row.get('provider')}/{row.get('id')}"
        if row.get('available') is not True and not (on_claude and REF.fullmatch(ref) and claude_code(config, ref)):
            continue
        names = [ref]
        if REF.fullmatch(ref) and ref.split('/')[0] in ('anthropic', 'claude-cli') and claude_code(config, ref):
            # one model under either name: the allowlist may name it either way too
            names = [f"{p}/{ref.split('/', 1)[1]}" for p in ('anthropic', 'claude-cli')]
            ref = form + '/' + ref.split('/', 1)[1]
        if not REF.fullmatch(ref) or ref in seen or not any(allowed(config, name) for name in names):
            continue
        levels = [x.get('id') for x in row.get('thinkingLevels') or [] if isinstance(x, dict)]
        levels = [x for x in LEVELS if x in levels]  # in order, only the ones OpenClaw knows
        seen.add(ref)
        out.append({'ref': ref, 'name': str(row.get('name') or row.get('id'))[:80], 'levels': levels,
                    'default': row.get('thinkingDefault') if row.get('thinkingDefault') in levels else (levels[0] if levels else None),
                    'fast': has_fast(row), **served(row)})
        if len(out) >= MAX_MODELS:
            break
    return out


def has_fast(row):
    """Whether the Gateway says this model has a fast option with this sign-in: `supportsFastMode` (OpenClaw's own
    check: OpenAI's API, Anthropic's API key on a model with fast mode), or, when it doesn't say, a fast service tier
    the account lists (Codex on a ChatGPT sign-in). A Claude plan (Claude CLI, a sign-in token) has none."""
    said = row.get('supportsFastMode')
    if said is not None:
        return said is True
    tiers = row.get('serviceTiers')
    return isinstance(tiers, list) and bool(FAST_TIERS & {t for t in tiers if isinstance(t, str)})


def served(row):
    """{'served': tier} when the provider served this model's last fast request at another tier than asked (OpenClaw
    notes that, `serviceTierObservation`); else {}."""
    seen = row.get('serviceTierObservation')
    if not isinstance(seen, dict) or not isinstance(seen.get('requestedTier'), str):
        return {}
    got = seen.get('responseTier')
    return {} if got == seen['requestedTier'] else {'served': str(got or 'rejected')[:40]}


def gateway_call(config, method, params, run=openclaw_cli.try_run):
    """One read-only Gateway RPC (a short client, no model call); its JSON reply, or None. Background work: raises
    openclaw_cli.SlotBusy while another `openclaw` command runs."""
    try:
        result = run([str((config or {}).get('openclaw') or 'openclaw'), 'gateway', 'call', method, '--json',
                      '--timeout', '30000', '--params', json.dumps(params)],
                     capture_output=True, text=True, timeout=60)
        reply = json.loads(result.stdout)
    except openclaw_cli.SlotBusy:
        raise
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None
    return reply if result.returncode == 0 and isinstance(reply, dict) else None


def session_levels(reply):
    """(model ref, levels, default) of the latest session in a `sessions.list` reply, or None without levels."""
    sessions = (reply or {}).get('sessions')
    session = sessions[0] if isinstance(sessions, list) and sessions and isinstance(sessions[0], dict) else {}
    ref = f"{session.get('modelProvider') or ''}/{session.get('model') or ''}"
    levels = {x.get('id') for x in session.get('thinkingLevels') or [] if isinstance(x, dict)}
    levels = [x for x in LEVELS if x in levels]
    if not REF.fullmatch(ref) or len(levels) < 2:
        return None
    return ref, levels, session.get('thinkingDefault') if session.get('thinkingDefault') in levels else levels[0]


def fill_levels(models, config, session):
    """The model list with the main model's thinking levels filled in from its session when the list has none for it.
    Some Gateways list a model without its levels (or not at all, while it is the one every turn runs on), though a
    session on it has them: without this a chat showed the model but no thinking picker."""
    if not session:
        return models
    ref, levels, default = session
    main_model = main(config)[0]
    provider, _, name = ref.partition('/')
    # a session on a Claude Code main model may go by `anthropic/x` where the config has `claude-cli/x`, or back
    if main_model and provider in ('anthropic', 'claude-cli') and claude_code(config, main_model) \
            and main_model.split('/', 1)[1] == name:
        ref = main_model
    if ref != main_model and ref not in {m['ref'] for m in models}:
        return models
    for entry in models:
        if entry['ref'] == ref:
            if len(entry['levels']) < 2:
                entry.update(levels=levels, default=default)
            return models
    if allowed(config, ref):
        models.insert(0, {'ref': ref, 'name': ref.split('/', 1)[1][:80], 'levels': levels, 'default': default})
    return models


def read_catalog(config, run=openclaw_cli.try_run):
    """The Gateway's model list, parsed; None when it can't be read, or not now (another `openclaw` command runs: the
    last reading stays and the next round reads it). When the main model is missing or comes without its thinking
    levels, the latest session says them (fill_levels). With OpenClaw off, or chats running in our own engine, the providers are asked themselves,
    and OpenClaw only about the models in its settings that ours can't run (gateway_models)."""
    theirs = [] if openclaw_off.on(config) else ours_first.theirs(config) if run in (openclaw_cli.run, openclaw_cli.try_run) else None
    if theirs is None:
        return gateway_models(config, run)
    from machine.engine import account  # only here: an app with OpenClaw loads none of it
    from machine.engine.route import route  # what the picker offers is what a run can use
    ours = [m for m in parse_catalog(account.listing(config), config) if route(config, *m['ref'].split('/', 1), background=False)]
    if not theirs:
        return ours
    from machine.credentials import openclaw_side
    stamp = openclaw_side.stamp(config)
    if _theirs.get('stamp') != stamp or time.monotonic() - _theirs['at'] >= THEIRS_KEPT:
        if (found := gateway_models(config, run)) is None:
            return None
        _theirs.update(stamp=stamp, at=time.monotonic(), found=found)
    return ours + [m for m in _theirs['found'] if m['ref'] in theirs]


THEIRS_KEPT = 6 * 3600  # seconds, unless its settings or sign-ins change
_theirs = {}  # {'stamp', 'at', 'found'} of the last answer about the models only OpenClaw runs


def gateway_models(config, run):
    """The Gateway's own list, as read_catalog gives it."""
    try:
        reply = gateway_call(config, 'models.list', {'view': 'configured'}, run)
        if not reply or not isinstance(reply.get('models'), list):
            return None
        models = parse_catalog(reply, config)
        main_model = main(config)[0]
        if main_model and not any(m['ref'] == main_model and len(m['levels']) > 1 for m in models):
            models = fill_levels(models, config, session_levels(gateway_call(config, 'sessions.list', {'limit': 1}, run)))
    except openclaw_cli.SlotBusy:
        return None
    return models


class Catalog:
    """The last good reading of the model list, read again when CATALOG_SECONDS old (from the model usage worker).
    owner=True: the owner waits on it (the model picker, Help with a picked model), so a reading waits its turn for an
    `openclaw` command (openclaw_cli.run); else it is background work that keeps the last reading while one runs."""

    def __init__(self, reader=read_catalog):
        self.reader, self.models, self.read_at = reader, None, 0.0

    def refresh(self, config, force=False, owner=False):
        if not force and self.models is not None and time.monotonic() - self.read_at < CATALOG_SECONDS:
            return self.models
        found = self.reader(config, openclaw_cli.run) if owner and self.reader is read_catalog else self.reader(config)
        if found is not None:
            self.models, self.read_at = found, time.monotonic()
        return self.models


def nearest(level, levels):
    """The supported level closest to the one asked for (OpenClaw maps the same way); None without levels."""
    if not levels:
        return None
    if level in levels:
        return level
    at = LEVELS.index(level) if level in LEVELS else LEVELS.index('low')
    return min(levels, key=lambda x: (abs(LEVELS.index(x) - at), -LEVELS.index(x)))


def clean(choice):
    """{'model', 'thinking'} with what isn't a model ref or a known level left out."""
    choice = choice if isinstance(choice, dict) else {}
    model, thinking = choice.get('model'), choice.get('thinking')
    out = {}
    if isinstance(model, str) and REF.fullmatch(model):
        out['model'] = model
    if thinking in LEVELS:
        out['thinking'] = thinking
    return out


def saved_default(config):
    return clean((config or {}).get('chat_model'))


def resolve(config, models, own=None):
    """{'model', 'thinking'} a chat runs with: its own choice, else the default for chats, else OpenClaw's; a model the
    sign-in no longer offers falls back to OpenClaw's main model, and the level to the nearest that model supports."""
    main_model, main_thinking = main(config)
    picked = {**saved_default(config), **clean(own)}
    by_ref = {m['ref']: m for m in models or []}
    model = picked.get('model') or main_model
    if models is not None and model not in by_ref:  # a Claude Code model kept under its other name is still that one
        model = same_claude(config, model, by_ref) or same_claude(config, main_model, by_ref) or main_model
    entry = by_ref.get(model)
    levels = entry['levels'] if entry else []
    thinking = picked.get('thinking') or main_thinking or (entry or {}).get('default')
    if levels:
        thinking = nearest(thinking, levels)
    return {'model': model, 'thinking': thinking}


def chosen(config, own=None):
    """Whether anything was picked for this chat or as the default; without that, turns go exactly as before."""
    return bool(saved_default(config) or clean(own))


def turn_args(config, models, own=None):
    """What the Gateway's `agent` call gets for an owner's chat turn: {} when nothing was picked, else the provider,
    model and thinking level (resolve)."""
    if not chosen(config, own):
        return {}
    found = resolve(config, models, own)
    out = {}
    if found['model']:
        provider, _, name = found['model'].partition('/')
        out.update(provider=provider, model=name)
    if found['thinking']:
        out['thinking'] = found['thinking']
    return out


def check(choice, models, config=None):
    """A choice from the dashboard, checked against what the sign-in offers. Raises ValueError otherwise."""
    if models is None:
        raise OwnerError('The model list isn’t loaded yet. Try again in a minute.')
    choice = choice if isinstance(choice, dict) else {}
    out = {}
    by_ref = {m['ref']: m for m in models}
    model = choice.get('model')
    if model not in (None, ''):
        if not isinstance(model, str) or model not in by_ref:
            raise OwnerError('That model isn’t available with your sign-in.')
        out['model'] = model
    thinking = choice.get('thinking')
    if thinking not in (None, ''):
        target = by_ref.get(resolve(config, models, out)['model'])
        if not target or thinking not in target['levels']:
            raise OwnerError('That model has no such thinking level.')
        out['thinking'] = thinking
    return out


def card_choice(db, suggestion_id):
    row = db.execute('SELECT model,thinking FROM chat_models WHERE suggestion_id=?', (suggestion_id,)).fetchone()
    return clean({'model': row[0], 'thinking': row[1]}) if row else {}


def moved(db, old, new):
    """Every to-do's chat on this model goes on with another one, at the level it has."""
    db.execute('UPDATE chat_models SET model=? WHERE model=?', (new, old))


def set_card(db, suggestion_id, choice, at):
    """Keeps a to-do chat's own choice; one that is the same as the default for chats is not kept (it then follows the
    default when that changes)."""
    if not choice:
        db.execute('DELETE FROM chat_models WHERE suggestion_id=?', (suggestion_id,))
        return
    db.execute('INSERT INTO chat_models(suggestion_id,model,thinking,updated_at) VALUES(?,?,?,?) ON CONFLICT(suggestion_id) '
               'DO UPDATE SET model=excluded.model,thinking=excluded.thinking,updated_at=excluded.updated_at',
               (suggestion_id, choice.get('model'), choice.get('thinking'), at))


def minimal(config, models, choice, base=None):
    """The part of a choice that differs from what it would get anyway (`base`, else the default for chats)."""
    base = resolve(config, models, base) if base is not None else resolve(config, models)
    found = resolve(config, models, choice)
    return {k: found[k] for k in ('model', 'thinking') if found[k] and found[k] != base[k]}


def fast_on(config):
    """The person's Fast choice for to-do chats (config.json `chat_fast`); off unless turned on."""
    return (config or {}).get('chat_fast') is True


def interactive_turn(decision_id, ahead=False, changing=False, do_it_source=None):
    """Whether a preparation turn is one the person waits on in a to-do chat: a message they sent there (a `chat-`
    decision, also from Talk or the mic), or a Do it they started on the dashboard. Never work done ahead, a follow-up
    review's Change (a batch rewrite) or anything else that runs on its own."""
    if ahead or changing:
        return False
    return str(decision_id or '').startswith('chat-') or do_it_source == 'dashboard'


def fast_turn(config, models, own=None, interactive=False):
    """Whether this turn runs fast: Fast is on, the turn is interactive (interactive_turn) and the model it runs on
    has a fast option (has_fast). Returns (fast, model entry or None)."""
    if not interactive or not fast_on(config):
        return False, None
    model = resolve(config, models, own)['model']
    entry = next((m for m in models or [] if m['ref'] == model), None)
    return bool(entry and entry.get('fast')), entry


def view(config, models):
    """What the dashboard shows: the models to pick from, OpenClaw's own, and the default for chats as it resolves."""
    main_model, main_thinking = main(config)
    return {'models': models or [], 'known': models is not None, 'main': {'model': main_model, 'thinking': main_thinking},
            'default': resolve(config, models), 'saved': saved_default(config), 'fast': fast_on(config)}
