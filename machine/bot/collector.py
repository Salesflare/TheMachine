"""What the Slack collector leaves out because of the bot (docs/slack-bot.md#what-is-kept): the bot's own messages, the DM
with it, and what this Machine's person asked it, which is here as a job already. What others write to their own Machine
is a message like any other. Nothing at all while the switch is off."""
from machine.bot import jobs, on
from machine.sources import slack_bot


def skipped(store, config, source, account, state, channel, messages, known=None):
    """The ts of the messages on a page that it doesn't keep. known: which members were found to be the bot before."""
    if not on(config):
        return set()
    if known:
        state['bot_users'] = {**known, **(state.get('bot_users') or {})}
    slack_bot.learn(source, account.get('user_id'), state, channel, messages)
    messages = [m for m in messages or () if isinstance(m, dict)]
    with store.connect() as db:
        asked = jobs.asked_at(db, [f"{channel['id']}:{slack_bot.stamp(m)}" for m in messages])
    return {slack_bot.stamp(m) for m in messages if slack_bot.its_own(state, channel, m) or f"{channel['id']}:{slack_bot.stamp(m)}" in asked}


def the_bot(config, state, member):
    """Whether a direct message's other side is the bot."""
    return on(config) and slack_bot.ours(state, member)


def came_first(store, config, account):
    """The messages to the bot that were collected before their job arrived, as no longer there."""
    if not on(config):
        return []
    with store.connect() as db:
        found = jobs.collected(db, account['id'])
    return [e for e in (store.tombstone(account['id'], message) for message in found) if e]
