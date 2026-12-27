"""How much a model thinks in our own engine: as much as OpenClaw would have it think with the same settings. The level is the
one a start asks for (picked for that chat), else the owner's for the model or for everything (model_direct.level), else what
OpenClaw has for that model. The engine turns the word into what the provider takes (engine/src/providers).

What OpenClaw really sends, per model and level, was recorded in tests/fixtures/openclaw_thinking.json, with its version:
tests/test_engine_thinking.py holds the two to each other. One differs: Opus 5.6 with no level set thinks medium, as Opus 5.5 did and as
Anthropic itself has it (https://platform.claude.com/docs/en/models/overview), where that OpenClaw sent high."""
from __future__ import annotations

from machine.models import direct as model_direct

ELSEWHERE = 'elsewhere'  # a level only OpenClaw can place (`ultra`), or an entry with a list of its own: the run stays there
LEVELS = {'off': 'none', 'minimal': 'minimal', 'low': 'low', 'medium': 'medium', 'high': 'high', 'xhigh': 'xhigh', 'max': 'max'}
FREE = ('', 'adaptive')  # nobody set a level, or it is left to the model
CLAUDE_MEDIUM = ('claude-opus-5-6', 'claude-opus-5-5', 'claude-haiku-5-5', 'claude-fable-5', 'claude-opus-4-5', 'claude-haiku-4-5')  # when free; the others: high
CLAUDE_OFF = ('claude-opus-4-7', 'claude-opus-4-8')  # these don't think when nobody set a level


def effort(config, provider, model, asked, way, listed=None):
    """The word for the engine: an effort, 'none' for as little as the model can, None to send nothing, or ELSEWHERE.
    way: as in Route.api. listed: the owner's own entry for this model in openclaw.json."""
    if provider == 'included':
        return 'none'  # its proxy sets its own on every call
    compat = (listed or {}).get('compat') or {}
    level = model_direct.level(config, f'{provider}/{model}', asked, default='')
    if level not in LEVELS and level not in FREE or compat.get('supportedReasoningEfforts') or compat.get('reasoningEffortMap'):
        return ELSEWHERE
    if listed is not None and not listed.get('reasoning'):
        level = 'off'  # whatever is set
    if way == 'messages':
        if not level and model.startswith(CLAUDE_OFF):
            return 'none'
        return ('medium' if model.startswith(CLAUDE_MEDIUM) else 'high') if level in FREE else LEVELS[level]
    if way == 'ollama' and provider == 'ollama' and not level:
        return 'none'
    if way == 'mistral' or way == 'gemini' and level == 'adaptive':
        return None
    if way not in ('ollama', 'gemini'):
        known = provider == 'openai' and 'astra' not in model  # the rest OpenClaw treats as it does a model it never heard of
        if level == 'off' and not (known and 'gpt-6' in model):
            return None
        level = ({'minimal': 'low'} if known and 'gpt-6' in model else {'minimal': 'low', 'max': 'xhigh'} if known else {'xhigh': 'high', 'max': 'high'}).get(level, level)
    return 'medium' if level in FREE else LEVELS[level]
