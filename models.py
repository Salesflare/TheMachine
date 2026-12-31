"""Which model OpenClaw runs, whether it can run, and what background work uses: plain functions any module may import
(they read OpenClaw's own config, and which sign-ins work from its Gateway or `openclaw models status`; nothing of the
app's).

`config` is The Machine's config.json (its `openclaw_config` and `openclaw` say where OpenClaw's config and command
are; both default to the usual places)."""
import json
from pathlib import Path
import re
import subprocess
import threading
import time

from machine import openclaw_gateway
from machine import openclaw_cli, openclaw_off, openclaw_use, ours_first
from machine import model_family

AUTH_HELPER = Path(__file__).resolve().parent / 'helpers' / 'model-auth-run.mjs'
# Without a named Sol, the known Sol for an unrestricted OpenAI route: one every supported OpenClaw knows.
DEFAULT_BACKGROUND_SOL = 'gpt-6.1-sol'
UNCACHED_SOL = 'gpt-6.2-sol'
# For now (since 2026-11-22), background work on the ChatGPT sign-in (CHATGPT_PROVIDERS) runs on GPT-6.1 Sol, not
# GPT-6.2 Sol: on that route (OpenClaw's native Codex responses) GPT-6.2 Sol never takes the system prompt
# (`instructions`) from the prompt cache, so every call after a session's first pays about 27k fresh input tokens
# again (fresh input per call tripled). OpenClaw 2026.11.10 caches it (the daily cache probe): from GPT_62_CACHED_FROM
# on (gpt_62_uncached) background work can use 6.2 again; below it, or when the OpenClaw
# version is unknown, it stays on 6.1. Set GPT_62_UNCACHED to False once every Machine runs a version that caches it.
# The owner's chat model and a model they picked stay as they are.
GPT_62_UNCACHED = True
GPT_62_CACHED_FROM = (2026, 11, 10)
CHATGPT_PROVIDERS = ('openai', 'openai-codex')


def signin_provider(model):
    """The OpenClaw sign-in provider for a model. Included AI and Claude Code have their own paths."""
    provider = str(model or '').partition('/')[0]
    if provider in CHATGPT_PROVIDERS:
        return 'chatgpt'
    return provider if provider not in (INCLUDED, 'claude-cli') and re.fullmatch(r'[a-z0-9][a-z0-9._-]*', provider) else None


def openai_by(config):
    """What the owner chose to answer OpenAI's models with where both are here: 'plan' (ChatGPT) or 'key' (an API key). None: never chosen.
    The other one is then never used in its place: a key is billed by the call (config.json `openai_by`, machine/engine/route.py way_to)."""
    by = (config or {}).get('openai_by')
    return by if by in ('plan', 'key') else None


def oauth_configured(config, model):
    """Whether OpenClaw names OAuth, and no key or token, for this model's provider."""
    provider, _, profile = str(model or '').partition('@')
    provider = signin_provider(provider)
    auth = _openclaw_json(config).get('auth')
    profiles = auth.get('profiles') if isinstance(auth, dict) else None
    if not provider or not isinstance(profiles, dict):
        return False
    modes = {str(entry.get('mode')) for name, entry in profiles.items()
             if isinstance(entry, dict) and signin_provider(entry.get('provider')) == provider
             and (not profile or name == profile)}
    if provider == 'openai' and not profile and (by := openai_by(config)):
        return by == 'plan' and 'oauth' in modes
    return modes == {'oauth'}


def openclaw_version(config):
    """The installed OpenClaw's version as a tuple, from the package the installer found (`openclaw_package_dir` in
    config.json, the one the Node helpers load); None when unknown."""
    folder = config.get('openclaw_package_dir')
    if not folder:
        return None
    try:
        package = json.loads((Path(folder).expanduser() / 'package.json').read_text())
        parts = str(package['version']).split('-')[0].split('.') if package.get('name') == 'openclaw' else ()
        return tuple(int(p) for p in parts) or None
    except (OSError, ValueError, KeyError, AttributeError, TypeError):
        return None


def gpt_62_uncached(config):
    """Whether GPT-6.2 Sol on the ChatGPT sign-in pays its system prompt fresh on this Machine: GPT_62_UNCACHED and an
    OpenClaw older than GPT_62_CACHED_FROM, or one whose version is unknown."""
    version = openclaw_version(config)
    return GPT_62_UNCACHED and not (version and version >= GPT_62_CACHED_FROM)


def uncached_chatgpt_sol(config, ref):
    """The Sol to skip for this sign-in, or None when the cache restriction doesn't apply."""
    if ref.partition('/')[0] in CHATGPT_PROVIDERS and gpt_62_uncached(config) and not key_configured(config, ref):
        return UNCACHED_SOL
    return None


def openclaw_model(config):
    """The model OpenClaw answers with by default (`agents.defaults.model` in openclaw.json); None when unknown."""
    path = Path(openclaw_off.ai(config).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json')
    try:
        model = json.loads(path.read_text()).get('agents', {}).get('defaults', {}).get('model')
    except (OSError, ValueError, AttributeError):
        return None
    model = model.get('primary') if isinstance(model, dict) else model
    return model.strip()[:80] if isinstance(model, str) and model.strip() else None


def claude_plan_route(config):
    """Whether OpenClaw runs the default model through the installed Claude Code (its Claude CLI route), so usage
    counts against the Claude plan Claude Code is signed in to. Read from openclaw.json; Claude Code's own sign-in is
    never read."""
    path = Path(openclaw_off.ai(config).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json')
    try:
        defaults = json.loads(path.read_text()).get('agents', {}).get('defaults', {})
        model, models = defaults.get('model'), defaults.get('models') or {}
    except (OSError, ValueError, AttributeError):
        return False
    model = model.get('primary') if isinstance(model, dict) else model
    if not isinstance(model, str) or not isinstance(models, dict):
        return False
    if model.startswith('claude-cli/'):
        return True

    def runtime(key):
        entry = models.get(key)
        found = entry.get('agentRuntime') if isinstance(entry, dict) else None
        return found.get('id') if isinstance(found, dict) and found.get('id') not in (None, 'default') else None
    return (runtime(model) or (runtime('anthropic/*') if model.startswith('anthropic/') else None)) == 'claude-cli'


def main_model(config=None):
    """OpenClaw's main model (agents.defaults.model), or ''. From the settings file config.json names, as everything else that reads it."""
    import onboarding
    named = (openclaw_off.ai(config) or {}).get('openclaw_config')
    model = ((onboarding.openclaw_settings(path=named and Path(named).expanduser()).get('agents') or {}).get('defaults') or {}).get('model')
    model = model.get('primary') if isinstance(model, dict) else model
    return model.strip() if isinstance(model, str) else ''


MODEL_READY_SECONDS = {True: 600, False: 60}  # how long one reading holds, by its answer
MODEL_UNREAD_SECONDS = 300  # after a `models status` that gave no answer (stopped at the memory ceiling, timed out)
_model_ready = {}
_model_unread = {}  # model -> when a background read may try again
_model_reading = set()  # models whose `models status` is being read in the background now
_model_lock = threading.Lock()


def model_ready(config=None, run=openclaw_cli.run, wait=True):
    """Whether the main model can run (no model call): its provider has a sign-in or key. The running Gateway says so
    (_gateway_has); when it doesn't, `openclaw models status` decides, the same reading a hosted Machine's health report
    uses: any provider in use without one is only a fallback's. None when that can't be read. Cached a short while; a
    not-ready answer for less long.

    wait=None only reads the cache. wait=False never runs the command on the caller's thread (a request answering the status poll: one `openclaw`
    process takes 20 s or more on a busy Machine): the last reading, even an expired one, or None before the first,
    while one background thread reads it again. That read is background work: it skips while another `openclaw`
    command runs (openclaw_cli.try_run; nothing kept) and the next poll asks again. After a `models status` that ran
    and gave no answer it rests MODEL_UNREAD_SECONDS: the command takes 400 to 520 MB, and on a Machine at its memory
    ceiling the kernel stopped it and the next poll started it again, every 15 seconds."""
    model = main_model(config)
    if not model:
        return False
    hit = _model_ready.get(model)
    if hit and hit[0] > time.monotonic():
        return hit[1]
    if wait:
        return _read_model_ready(model, config, run)
    if wait is None or time.monotonic() < _model_unread.get(model, 0):
        return hit[1] if hit else None
    with _model_lock:
        start = model not in _model_reading
        _model_reading.add(model)
    if start:
        def read():
            try:
                _read_model_ready(model, config, openclaw_cli.try_run if run is openclaw_cli.run else run)
            finally:
                with _model_lock:
                    _model_reading.discard(model)
        threading.Thread(target=read, name='model-ready', daemon=True).start()
    return hit[1] if hit else None


def _gateway_has(config, provider, run):
    """Whether the running Gateway has a working sign-in or key for this provider (helpers/model-auth-run.mjs, about
    100 MB for a second or two). False when it has none, doesn't know or can't be asked: `models status` decides then.
    Through the same gate: at the memory ceiling the kernel then stops this program, never the service."""
    from machine.model_usage import node_bin, node_env  # it imports this module
    openclaw_use.note()
    try:
        result = run([node_bin(config or {}), str(AUTH_HELPER)], env=node_env(config or {}), stdin=subprocess.DEVNULL,
                     capture_output=True, text=True, timeout=30)
        return provider in json.loads(result.stdout).get('providers', ())
    except openclaw_cli.SlotBusy:
        raise
    except (OSError, ValueError, AttributeError, TypeError, subprocess.TimeoutExpired):
        return False


def _ready_without_openclaw(model, config):
    """The same with OpenClaw off: Claude Code is here, or our own engine has a way to this model."""
    import chat_model
    if chat_model.claude_code(config, model):
        from machine.models import claude_print
        return bool(claude_print.binary(config))
    from machine.engine.route import way_to
    return way_to(config, *model.split('/', 1), background=False) is not None


def _read_model_ready(model, config, run):
    if openclaw_off.on(config) or run in (openclaw_cli.run, openclaw_cli.try_run) and ours_first.works(config, model) and _ready_without_openclaw(model, config):
        ready = '/' in model and _ready_without_openclaw(model, config)
        _model_ready[model] = (time.monotonic() + MODEL_READY_SECONDS[ready], ready)
        return ready
    if openclaw_gateway.starting(config):  # its startup cleanup would make a starting Gateway exit (openclaw_gateway.py): the next poll reads
        return None
    try:
        if run in (openclaw_cli.run, openclaw_cli.try_run) and _gateway_has(config, model.split('/')[0], run):
            _model_ready[model] = (time.monotonic() + MODEL_READY_SECONDS[True], True)
            return True
        result = run([str((config or {}).get('openclaw') or 'openclaw'), 'models', 'status', '--json'],
                     capture_output=True, text=True, timeout=90)
        data = json.loads(result.stdout)
        missing = {p for p in (data.get('auth') or {}).get('missingProvidersInUse') or [] if isinstance(p, str)}
        fallbacks = {m.split('/')[0] for m in data.get('fallbacks') or [] if isinstance(m, str)}
    except openclaw_cli.SlotBusy:  # never ran: the next poll asks again
        return None
    except (OSError, ValueError, AttributeError, subprocess.TimeoutExpired):
        _model_unread[model] = time.monotonic() + MODEL_UNREAD_SECONDS
        return None
    ready = model.split('/')[0] not in missing and missing <= fallbacks
    _model_ready[model] = (time.monotonic() + MODEL_READY_SECONDS[ready], ready)
    return ready


def background_swap(config, ref):
    """(provider, model) for background work in place of Astra or uncached ChatGPT Sol, if the allowlist permits it."""
    provider, _, name = (ref or '').partition('/')
    astra = model_family.astra(ref)
    if not astra and not (name == UNCACHED_SOL and uncached_chatgpt_sol(config, ref)):
        return None
    path = Path(openclaw_off.ai(config).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json')
    try:
        allowed = json.loads(path.read_text()).get('agents', {}).get('defaults', {}).get('models') or {}
    except (OSError, ValueError, AttributeError):
        allowed = {}
    allowed = set(allowed) if isinstance(allowed, dict) else set()
    if astra:
        skipped = uncached_chatgpt_sol(config, ref)
        ranked = []
        for choice in allowed:
            route, _, model = choice.partition('/')
            if route == provider and model.lower() != skipped:
                found = model_family.versioned(model)
                if found and found[0] == model_family.GPT_SOL:
                    ranked.append((found[1], -len(model), model))
        if ranked:
            return provider, max(ranked)[2]
    elif f'{provider}/{DEFAULT_BACKGROUND_SOL}' in allowed:
        return provider, DEFAULT_BACKGROUND_SOL
    if provider in CHATGPT_PROVIDERS and (not allowed or f'{provider}/*' in allowed):
        return provider, DEFAULT_BACKGROUND_SOL


def background_model(config):
    """An override for background work, or None to keep running on the main model."""
    return background_swap(config, openclaw_model(config))


# Included AI (a hosted account's AI, no sign-in of the owner's: docs/models.md): the control plane gives the Machine
# an OpenClaw provider of this name, metered per Machine on its own token. GPT-6 Luna is its main model, for reviews,
# Do it and chats; drafts prepared ahead run on GPT-6.1 Terra (INCLUDED_JOBS).
INCLUDED = 'included'
INCLUDED_JOBS = {'drafts': 'gpt-6.1-terra'}
JOBS = ('drafts',)  # the kinds of work that may run on a model of their own (job_model)


def included(config):
    """Whether the main model is Included AI's."""
    return (openclaw_model(config) or '').partition('/')[0] == INCLUDED


def included_beside(config):
    """Whether Included AI is set up here while another model is the main one: it stands in at a limit of theirs, or theirs
    stands in while its month is used up (the account's budget says which: included_budget's `over`)."""
    path = Path(openclaw_off.ai(config).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json')
    try:
        providers = json.loads(path.read_text()).get('models', {}).get('providers', {})
    except (OSError, ValueError, AttributeError):
        return False
    return isinstance(providers, dict) and INCLUDED in providers and not included(config)


def job_model(config, job):
    """(provider, model) for one kind of work in JOBS, or None: the model it ran on before (background_model, else the
    main model). The owner's own choice first (`job_models` in config.json, e.g. {"drafts": "openai/gpt-6.1-sol"}),
    when OpenClaw's model allowlist allows it; then Included AI's model for it while Included AI runs the main model
    (and the allowlist has it: the control plane adds both of its models)."""
    import chat_model  # chat_model is a leaf; imported here so models.py stays importable on its own
    own = (config.get('job_models') or {}).get(job) if isinstance(config.get('job_models'), dict) else None
    if isinstance(own, str) and '/' in own and not model_family.astra(own.strip()) and chat_model.allowed(config, own.strip()):
        return tuple(own.strip().split('/', 1))
    name = INCLUDED_JOBS.get(job)
    if name and included(config) and chat_model.allowed(config, f'{INCLUDED}/{name}'):
        return INCLUDED, name
    return None


# The first pass's small model (machine/store/first_pass.py) per provider of the main model: GPT-6 Luna on a ChatGPT
# sign-in and on Included AI. On the Claude CLI route Claude Code's smallest (`haiku`, its alias for the newest Haiku) instead.
SMALL_MODELS = {'openai': 'gpt-6-luna', 'openai-codex': 'gpt-6-luna', INCLUDED: 'gpt-6-luna'}


def small_model(config):
    """(model ref, thinking) for the first pass's small model calls, on the main model's own sign-in; None when that
    sign-in has none here or the owner's model allowlist leaves it out: then nothing is sorted out before a review."""
    import chat_model  # chat_model is a leaf; imported here so models.py stays importable on its own
    main = openclaw_model(config) or ''
    provider = main.partition('/')[0]
    if main and chat_model.claude_code(config, main):
        # Claude Code's print mode: OpenClaw's allowlist doesn't apply. The main model's provider form only when that
        # form takes Claude Code's route too: an `anthropic/*` main pinned to it alone would send `anthropic/haiku` past it
        haiku = f'{provider}/haiku'
        return (haiku if chat_model.claude_code(config, haiku) else 'claude-cli/haiku'), 'off'
    name = SMALL_MODELS.get(provider)
    if not name or not chat_model.allowed(config, f'{provider}/{name}'):
        return None
    # OpenClaw takes only "off" for a model whose openclaw.json entry doesn't say it reasons (Included AI's GPT-6 Luna:
    # the control plane lists it without `reasoning`) and refuses the run asked at "low"
    entry = _provider_model(config, f'{provider}/{name}')
    return f'{provider}/{name}', 'off' if entry is not None and entry.get('reasoning') is not True else 'low'


def drafts_model(config):
    """(model ref, thinking) for a short text of ours written with the care of a draft: the model their drafts are prepared on (job_model, else
    background_model, else the main one), at low thinking where it can."""
    ref = '/'.join(job_model(config, 'drafts') or background_model(config) or ()) or openclaw_model(config)
    entry = _provider_model(config, ref) if ref else None
    return (ref, 'off' if entry is not None and entry.get('reasoning') is not True else 'low') if ref else None


def _openclaw_json(config):
    path = Path(openclaw_off.ai(config).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json')
    try:
        data = json.loads(path.read_text())
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def image_route(config):
    """The image models the owner chose in OpenClaw (`agents.defaults.imageModel`: its primary, then its fallbacks),
    as `provider/model` refs; [] when none is set."""
    chosen = ((_openclaw_json(config).get('agents') or {}).get('defaults') or {}).get('imageModel')
    refs = [chosen] if isinstance(chosen, str) else [chosen.get('primary'), *(chosen.get('fallbacks') or [])] if isinstance(chosen, dict) else []
    return list(dict.fromkeys(r.strip() for r in refs if isinstance(r, str) and '/' in r.strip()))


def takes_images(config, ref):
    """Whether a model is known here to read images: one the owner chose for images (image_route), a Claude model on
    Claude Code's route (every Claude model reads them), or one whose entry in openclaw.json's `models.providers` lists
    image input. Anything else is not known to, and is not asked to read a photo."""
    import chat_model  # a leaf, as in small_model
    if not ref or '/' not in ref:
        return False
    if ref in image_route(config) or chat_model.claude_code(config, ref):
        return True
    found = _provider_model(config, ref)
    return bool(found) and 'image' in (found.get('input') or ())


def _provider_model(config, ref):
    """A model's own entry in openclaw.json's `models.providers` (a provider of the owner's or the control plane's), or
    None: OpenClaw's built-in catalog has it, or nothing does."""
    provider, _, name = ref.partition('/')
    entry = ((_openclaw_json(config).get('models') or {}).get('providers') or {}).get(provider)
    return next((m for m in (entry or {}).get('models') or () if isinstance(m, dict) and m.get('id') == name), None) if isinstance(entry, dict) else None


def has_model(config=None, wait=True, answered=None, unknown=True):
    """Whether OpenClaw has a main model to review with that can run (model_ready). When that can't be read,
    a main model set in its config is taken as one (`unknown`; None returns None so callers tell unread apart from
    signed out in one call). wait=False uses the last reading and refreshes it in the background; wait=None only
    reads the cache. answered: the app's database; then also that the main model
    answered its real check (model_check.py), or another model the first look can fall back to did, unless the main
    model's key was refused (model_check.key_refused): only the owner fixes that, so the first look waits and says so
    (a new owner's first look once went on and kept failing, with nothing saying the key was bad)."""
    model = main_model(config)
    ready = model_ready(config, wait=wait) if model else False
    if ready is False or (ready is None and not unknown):
        return None if ready is None and unknown is None else False
    if answered is None:
        return True
    import model_check
    return model_check.passed(answered, model) or (bool(model_check.fallback(answered, model)) and not model_check.key_refused(answered, model))


def key_configured(config, model):
    """Whether an API key of the owner's own, and no sign-in, holds this model's provider: OpenClaw's auth profiles for
    it are all keys (mode api_key), or it is a provider of the owner's own with its key in the config. Never Included
    AI (its key is the Machine's own) or Claude Code."""
    provider = str(model or '').partition('/')[0]
    if not provider or provider in (INCLUDED, 'claude-cli'):
        return False
    if provider == 'openai' and (by := openai_by(config)):
        return by == 'key'
    data = _openclaw_json(config)
    auth = data.get('auth')
    profiles = auth.get('profiles') if isinstance(auth, dict) else None
    modes = {str(entry.get('mode')) for entry in (profiles or {}).values() if isinstance(entry, dict) and entry.get('provider') == provider} \
        if isinstance(profiles, dict) else set()
    if modes:
        return modes == {'api_key'}
    own = ((data.get('models') or {}).get('providers') or {}).get(provider) if isinstance(data.get('models'), dict) else None
    return isinstance(own, dict) and bool(own.get('apiKey'))
