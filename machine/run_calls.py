"""What a run's status line and its recorded tool calls say, for the browser view, the to-dos and the chat, which read them
without the rest of preparation_state."""
import json
import re

from machine import i18n

LAYER = 0  # small rules over one row (a leaf)

PROVIDER_REASONS = {'provider_overloaded', 'provider_error'}
PREPARATION_WAITING = 'Waiting for the AI to come back. Then I’ll carry on.'
FAST_STEP = 'assistant_browser_step'  # many clicks and reads on one tab in one call (openclaw-plugin/fast-browser.ts)
BROWSER_TOOLS = ('browser', FAST_STEP)


def provider_wait_note(status, error, provider_wait, *, lang=None):
    """One status line for the dashboard, notifications and connected AIs. Only public provider names leave here."""
    if status == 'starting' and error == 'openclaw_unavailable':
        return i18n.t(PREPARATION_WAITING, lang=lang)
    if status == 'queued' and error in PROVIDER_REASONS:
        name = (json.loads(provider_wait or '{}').get('name') or i18n.t('The AI service', lang=lang))
        if error == 'provider_overloaded':
            return i18n.t('{} is overloaded right now. I’ll carry on as soon as it answers.', name, lang=lang)
        return i18n.t('{} isn’t responding right now. I’ll carry on as soon as it answers.', name, lang=lang)


def leading_action(text):
    """The action a clipped record's text starts with. Only a leading action counts, never an action mentioned inside
    the draft/text being saved. Also reads an old hook's clipped record."""
    match = re.match(r'^\s*\{\s*"action"\s*:\s*"([^"\\]*)"\s*[,}]', str(text or ''))
    return match[1] if match else None


def call_action(params):
    """The action of a recorded assistant_signals call, also when its record was clipped; None when it has none."""
    if not isinstance(params, dict):
        return None
    action = leading_action(params.get('preview', '')) if clipped(params) else params.get('action')
    return action if isinstance(action, str) else None


def clipped(value):
    return isinstance(value, dict) and value.get('clipped') is True and value.get('full') == 'retained session transcript'
