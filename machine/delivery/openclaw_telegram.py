"""The two settings The Machine gives OpenClaw for Telegram, only while its own messages go through OpenClaw's bot: nothing on a Machine
without Telegram, one that sends to a bot itself (telegram_bot.direct), or one that never had OpenClaw. Each once and only where
nothing is set: what the owner sets, or sets back, stays. Said in the terminal, and in docs/help/telegram.md.

- `channels.telegram.linkPreview` off. Telegram's servers fetch a preview of the first link in a message as soon as it arrives, before
  anyone taps it. To-dos and the assistant's replies carry text a model wrote from incoming messages, so a link it was talked into
  writing (with something private in the address) would reach that site by itself. OpenClaw takes this per channel, not per message.
- `logging.audit.messages` on `direct`, where Machine health is connected: OpenClaw then keeps, on this computer, which message got which
  reply, without the text. That is how a message of the owner's that never got an answer is found (machine/sources/gateway.py)."""
import json
import re
from pathlib import Path

from machine import openclaw_gateway, openclaw_off
from machine.delivery import telegram_bot
from machine.model_usage import telegram_on

PREVIEWS, AUDIT = 'channels.telegram.linkPreview', 'logging.audit.messages'
AUDIT_FROM = (2026, 11, 10)
SAID = {
    PREVIEWS: 'OpenClaw setting channels.telegram.linkPreview is off now: your to-dos reach Telegram through OpenClaw’s bot, and Telegram would open the links in them by itself',
    AUDIT: 'OpenClaw setting logging.audit.messages is "direct" now: OpenClaw notes on this computer which Telegram message got a reply, without the text, so The Machine can tell you when one of yours got none',
}


def wanted(config, version=()):
    """The settings this Machine needs there now."""
    if not telegram_on(config) or openclaw_off.on(config) or telegram_bot.direct(config):
        return {}
    health = any(a.get('service') == 'gateway' for a in config.get('accounts') or () if isinstance(a, dict))
    return {PREVIEWS: False, **({AUDIT: 'direct'} if health and version >= AUDIT_FROM else {})}


def _at(settings, path):
    for part in path.split('.'):
        settings = settings.get(part) if isinstance(settings, dict) else None
    return settings


def apply(path, openclaw, version, run, say):
    """Those settings in OpenClaw, each once. path: The Machine's config.json. Returns the ones set now."""
    if not openclaw:
        return []
    import onboarding  # late, as in telegram_bot
    try:
        config = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return []
    needs, stamp = wanted(config, tuple(map(int, re.findall(r'\d+', version or '')[:3]))), Path(config['database']).expanduser().with_name('openclaw-quiet.json')
    if not needs or openclaw_gateway.wait({}) is None:  # still starting: a change of its settings would end that
        return []
    settings = onboarding.openclaw_settings()
    channel = _at(settings, 'channels.telegram')
    if not isinstance(channel, dict) or not channel or channel.get('enabled') is False:  # a channel with nothing in it would be a half-made one
        return []
    try:
        done = set(json.loads(stamp.read_text()))
    except (OSError, ValueError, TypeError):
        done = set()
    changed = []
    for key, value in needs.items():
        if key in done:
            continue
        if _at(settings, key) is None and not (key == AUDIT and _at(settings, 'logging.audit.enabled') is False):
            result = run([openclaw, 'config', 'set', key, json.dumps(value), '--strict-json'], timeout=120)
            if result.returncode:
                say(f'  could not set {key} in OpenClaw: ' + (result.stderr or result.stdout or '').strip()[:200])
                continue
            changed.append(key)
            say(SAID[key])
        done.add(key)
    try:
        stamp.parent.mkdir(parents=True, exist_ok=True)
        stamp.write_text(json.dumps(sorted(done)) + '\n')
    except OSError:
        pass
    return changed
