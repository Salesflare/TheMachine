"""The Machine in a chat app (docs/slack-bot.md): the messages its person wrote to the bot, which the cloud hands over
sealed, and the replies. Nothing here knows a chat app; what is Slack's is in machine/sources/slack_bot.py."""
import re
import urllib.parse

from machine import feature_flags

LAYER = 2


def on(config):
    return (config or {}).get('slack_bot') is True


def reacts(config):
    return feature_flags.on(config, 'chat_reactions') and feature_flags.on(config, 'main_chat')


def capability(config, sent):
    """What this Machine tells the cloud next to its addresses (Fleet.directory): bot 1 while the switch is on, 0 once
    it went off, and nothing at all on a Machine that never had it on. bot_reactions: it takes the reactions on what the bot said (machine/app/chat_reactions.py)."""
    return {'bot': 1, **({'bot_reactions': 1} if reacts(config) else {})} if on(config) else {'bot': 0} if 'bot' in (sent or {}) else {}


def telegram_capability(config, sent):
    """The same for the one bot in Telegram (machine/app/telegram_shared.py)."""
    return {'telegram': 1} if (config or {}).get('telegram_shared') is True else {'telegram': 0} if 'telegram' in (sent or {}) else {}


ADD_PAGE = '/slack/bot'  # the cloud's page with Add to Slack, on the Account page's host
FLEET = re.compile(r'fl_[0-9a-f]{16}')
NAME_MAX, WORKSPACES_MAX = 100, 10


def _names(listed):
    names = [' '.join(name.split())[:NAME_MAX] for name in listed if isinstance(name, str)] if isinstance(listed, list) else []
    return [name for name in dict.fromkeys(names) if name][:WORKSPACES_MAX]


def connection(config, fleets, account):
    """The Machine in Slack's row in Connections, or None: only while the switch is on here and the cloud says it is on
    for this person in a Work Fleet (its directory's slack_bot: add, whether they may add it; in, the workspaces where it
    answers; files and reactions, those where it can't read files or see reactions yet, for who may allow it). add: the Fleet to
    add it for, while it is in no workspace yet; files and reactions: {fleet, in}, both of the first Fleet that lacks one, for one
    button. reactions only while they are on here (an older cloud says nothing of them)."""
    if not on(config):
        return None
    found, add, lacks = [], None, {}
    for ref, group in (fleets or {}).items():
        entry = group.get('slack_bot') if isinstance(group, dict) and group.get('kind') == 'work' else None
        if not isinstance(entry, dict):
            continue
        found += [name for name in _names(entry.get('in')) if name not in found]
        if account and entry.get('add') is True and FLEET.fullmatch(str(ref)):
            add = add or ref
            lacks = lacks or {key: {'fleet': ref, 'in': names} for key in ('files', *(['reactions'] if reacts(config) else []))
                              if (names := _names(entry.get(key)))}
    return {'in': found[:WORKSPACES_MAX], 'add': None if found else add, 'files': lacks.get('files'), 'reactions': lacks.get('reactions')} if found or add else None
