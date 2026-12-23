"""How long an answer to OpenClaw's agent may be, counted the way OpenClaw counts it.

OpenClaw keeps the start and the end of a tool answer that is too long and drops the middle. Its note about that comes
last, so a model reads on as if nothing were missing: an ask in the middle of a long mail got no to-do. What it lets
through depends on the model's context as its config has it (its src/agents/tool-result-limits.ts, 2026.11.33): 64,000
characters from 200,000 tokens, 32,000 from 100,000 (also for a model with no size written: it assumes 128,000), 16,000
below. It counts the text as the model gets it, so with the escaping of a tool called through another one, and a
Chinese, Japanese or Korean character as four or more.

The plugin says with each call how much context the run's model has now (its config says it when the plugin can't). The
web handler binds the limit for that call (passed_on); within it, `size` counts and `room` scales this
way. Outside it nothing changes: the app's one-shot reviews and its own engine cut no answer, and read full pages."""
import contextlib
import contextvars
import json
import logging
import os
from pathlib import Path
import re

from machine.text import encoded

LAYER = 1  # beside machine/text.py's encoded

LOG = logging.getLogger('personal-assistant')
FULL = 64_000  # what the app's page sizes are written for
CUTS = ((200_000, FULL), (100_000, 32_000), (0, 16_000))  # (context from, in tokens; characters of one answer)
UNSIZED = 32_000  # a model whose size the config doesn't say
SHARE = 1.2  # characters of one answer per token of context, at most
BATCH = 120  # messages one review takes at most, with FULL
WRAPPED = 200  # what a tool called through another one adds around its answer
# Characters OpenClaw counts as more than one (its cjk-chars.ts): what each adds to its own length, and their ranges
HEAVY = (
    (3, ((183, 183), (12288, 12703), (19968, 40869), (44032, 55215), (65281, 65376))),
    (11, ((4352, 4607), (11904, 12287), (12704, 19967), (40870, 40959), (40960, 42239), (42752, 42759), (43360, 43391), (55216, 55295), (63744, 64255))),
    (7, ((711, 711), (713, 715), (729, 729), (746, 747), (773, 773), (803, 803), (65040, 65103), (65377, 65500), (65504, 65510))),
    (10, ((119648, 119665),)),
    (14, ((94176, 101647), (110576, 111359), (127488, 127743), (131072, 195103), (196608, 210047))))
HEAVY = tuple((more, re.compile('[' + ''.join(f'{chr(a)}-{chr(b)}' for a, b in ranges) + ']')) for more, ranges in HEAVY)
WIDE = re.compile('[\U00010000-\U0010ffff]')  # two characters each in OpenClaw's own count of a text
_cut = contextvars.ContextVar('answer_cut', default=None)


def counted(text):
    """The length OpenClaw gives a text."""
    if text.isascii():
        return len(text)
    return len(text) + len(WIDE.findall(text)) + sum(more * len(found.findall(text)) for more, found in HEAVY)


def size(value):
    """The length of an answer as compact JSON; for OpenClaw as it counts it, with its escaping."""
    text = encoded(value)
    return len(text) if _cut.get() is None else counted(json.dumps(text, ensure_ascii=False))


def room(chars):
    """A page size written for FULL, for the answer being made now."""
    cut = _cut.get()
    return chars if cut is None else chars * cut // FULL - WRAPPED


def batch(messages):
    """How many of these messages one review takes: with less room in its context fewer, by the same measure as the answers.
    120 long messages that all arrive whole fill a context of 128,000 tokens; OpenClaw then sums the chat up and the review
    reads every page again, round after round (2026-12-23)."""
    cut = _cut.get()
    return messages if cut is None else min(messages, max(10, BATCH * cut // FULL))


def cut_at(context):
    """The longest answer OpenClaw passes on whole to a model with this context, in tokens."""
    return min(int(context * SHARE), next(chars for least, chars in CUTS if context >= least))


def config_path(config):
    named = (config or {}).get('openclaw_config') or os.environ.get('OPENCLAW_CONFIG_PATH', '').strip()
    return Path(named).expanduser() if named else Path.home() / '.openclaw/openclaw.json'


def main_models(given):
    """The model the main agent starts a run with, and that agent's own fallbacks. Not what else the config lists (allowed
    models, another agent's, a summary's small one): a run never ends up on those by itself."""
    agents = given.get('agents') or {}
    defaults = agents.get('defaults') or {}
    own = (agents.get('entries') or {}).get('main') or next((a for a in agents.get('list') or [] if isinstance(a, dict) and a.get('id') == 'main'), None) or {}
    parts = [m if isinstance(m, dict) else {'primary': m} if m else {} for m in (own.get('model'), defaults.get('model'))]
    main = next((m['primary'] for m in parts if m.get('primary')), None)
    fallbacks = next((m['fallbacks'] for m in parts if m.get('fallbacks') is not None), [])
    caps = [n for n in (own.get('contextTokens'), defaults.get('contextTokens')) if isinstance(n, (int, float)) and n > 0]
    return main, [m for m in fallbacks if isinstance(m, str)], caps[0] if caps else None


def sizes(entry):
    return [n for n in (entry.get('contextWindow'), entry.get('contextTokens')) if isinstance(n, (int, float)) and n > 0]


def known(package, provider, name):
    """The sizes OpenClaw's own catalog has for a model the config gives none for."""
    if not package or not re.fullmatch(r'[\w.-]+', provider):
        return []
    try:
        catalog = json.loads((Path(package) / 'dist/extensions' / provider / 'openclaw.plugin.json').read_text())['modelCatalog']['providers'][provider]
        return next((sizes(m) for m in catalog['models'] if m.get('id') == name), [])
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return []


def cut_for(given, package=None):
    """The longest answer a run of the main agent gets whole, going by the config: for a call that doesn't say which size the
    run has (passed_on). Claude's own program cuts none. A fallback that is smaller still is caught when it happens
    (review_delivery)."""
    main, fallbacks, cap = main_models(given)
    if not isinstance(main, str) or '/' not in main:
        return UNSIZED
    if main.startswith('claude-cli/'):
        return FULL
    cuts = []
    for ref in (main, *(m for m in fallbacks if '/' in m and not m.startswith('claude-cli/'))):
        provider, _, name = ref.partition('/')
        listed = ((given.get('models') or {}).get('providers') or {}).get(provider) or {}
        size = sizes(next((m for m in listed.get('models') or [] if isinstance(m, dict) and m.get('id') == name), {})) or known(package, provider, name)
        cuts.append(cut_at(min([*size, *([cap] if cap else [])])) if size else UNSIZED)
    return min(cuts)


_read = {}


def cut(config):
    """cut_for the config as it is now; read again only when the file changed. UNSIZED when it can't be read."""
    path = config_path(config)
    try:
        stat = path.stat()
        key = (str(path), stat.st_mtime_ns, stat.st_size)
        if _read.get('key') != key:
            _read.update(cut=cut_for(json.loads(path.read_text()), (config or {}).get('openclaw_package_dir')), key=key)
        return _read['cut']
    except (OSError, ValueError, TypeError, AttributeError):
        return UNSIZED


@contextlib.contextmanager
def passed_on(config, args=None):
    """Around a call of OpenClaw's plugin: its answer is made to be passed on whole. args: the call's, whose `_context` the
    plugin sets to the context in tokens OpenClaw has for the model the run is on now; taken out here."""
    context = args.pop('_context', None) if isinstance(args, dict) else None
    token = _cut.set(cut_at(context) if type(context) is int and context > 0 else cut(config))
    try:
        yield
    finally:
        _cut.reset(token)


def checked(action, result):
    """After the call, still within passed_on: an answer that is too long all the same is logged, by action and length."""
    most = _cut.get()
    if most is not None and (length := size(result) + WRAPPED) > most:
        LOG.warning('answer too long for the agent action=%s length=%s most=%s', str(action)[:60], length, most)
    return result
