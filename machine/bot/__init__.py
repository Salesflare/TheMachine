"""The Machine in a chat app (docs/slack-bot.md): the messages its person wrote to the bot, which the cloud hands over
sealed, and the replies. Nothing here knows a chat app; what is Slack's is in machine/sources/slack_bot.py."""
LAYER = 2


def on(config):
    return (config or {}).get('slack_bot') is True


def capability(config, sent):
    """What this Machine tells the cloud next to its addresses (Fleet.directory): bot 1 while the switch is on, 0 once
    it went off, and nothing at all on a Machine that never had it on."""
    return {'bot': 1} if on(config) else {'bot': 0} if 'bot' in (sent or {}) else {}
