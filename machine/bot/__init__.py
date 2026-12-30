"""The Machine in a chat app (docs/slack-bot.md): the messages its person wrote to the bot, which the cloud hands over
sealed, and the replies. Nothing here knows a chat app; what is Slack's is in machine/sources/slack_bot.py."""
import re
import urllib.parse

LAYER = 2


def on(config):
    return (config or {}).get('slack_bot') is True


def capability(config, sent):
    """What this Machine tells the cloud next to its addresses (Fleet.directory): bot 1 while the switch is on, 0 once
    it went off, and nothing at all on a Machine that never had it on."""
    return {'bot': 1} if on(config) else {'bot': 0} if 'bot' in (sent or {}) else {}



def telegram_capability(config, sent):
    """The same for the one bot in Telegram (machine/app/telegram_shared.py)."""
    return {'telegram': 1} if (config or {}).get('telegram_shared') is True else {'telegram': 0} if 'telegram' in (sent or {}) else {}


ADD_PAGE = '/slack/bot'  # the cloud's page with Add to Slack, on the Account page's host
FLEET = re.compile(r'fl_[0-9a-f]{16}')
NAME_MAX, WORKSPACES_MAX = 100, 10


def connection(config, fleets, account):
    """The Machine in Slack's row in Connections, or None: only while the switch is on here and the cloud says it is on
    for this person in a Work Fleet (its directory's slack_bot: add, whether they may add it; in, the workspaces where it
    answers). add: the cloud's page with Add to Slack, on the Account page's host, while it is in none yet."""
    if not on(config):
        return None
    found, add = [], None
    for ref, group in (fleets or {}).items():
        entry = group.get('slack_bot') if isinstance(group, dict) and group.get('kind') == 'work' else None
        if not isinstance(entry, dict):
            continue
        for name in entry.get('in') or () if isinstance(entry.get('in'), list) else ():
            name = ' '.join(str(name).split())[:NAME_MAX] if isinstance(name, str) else ''
            if name and name not in found:
                found.append(name)
        if add is None and entry.get('add') is True and FLEET.fullmatch(str(ref)):
            add = ref
    page = urllib.parse.urljoin(account, ADD_PAGE) + '?' + urllib.parse.urlencode({'fleet': add}) if add and account and not found else None
    return {'in': found[:WORKSPACES_MAX], 'add': page} if found or page else None
