"""The Machine's own bot in Slack (docs/slack-bot.md): whose messages it takes, and what of it the Slack collector leaves
out. People talk to the bot; that is never a message to review, keep or make a to-do from."""
import re

from machine.sources.slack import Slack, slack_hiccup
from sources import SourceError, rate_limited, transient

APP_ID = 'A0CD1K2KNRZ'  # The Machine's Slack app, public: what its bot user carries on its Slack profile
OPENS_WITH = re.compile(r'\s*<@([UW][A-Z0-9]+)(?:\|[^>]*)?>')


def person_fits(config, tenant, person):
    """Whether a message's writer is this Machine's person: the member of the Slack connection of their own here. Without
    one for that workspace, the link made on the account page stands, which is why the job came to this Machine."""
    members = {str(a.get('user_id')) for a in (config or {}).get('accounts') or () if isinstance(a, dict) and a.get('service') == 'slack'
               and not a.get('shared') and str(a.get('team_id') or '').lower() == str(tenant or '').lower()}
    return bool(tenant and person) and (not members or str(person).lower() in {m.lower() for m in members})


def _said(raw):
    """The message itself: an edit carries it inside."""
    return raw['message'] if isinstance(raw.get('message'), dict) else raw


def _dm_with(channel):
    found = re.fullmatch(r'DM ([UW][A-Z0-9]+)', str(channel.get('name') or '')) if channel.get('type') == 'dm' else None
    return found[1] if found else None


def _opens_with(raw):
    found = OPENS_WITH.match(str(_said(raw).get('text') or ''))
    return found[1] if found else None


def _signed(raw):
    """The bot user behind a message an app posted. The app's id on it decides nothing yet: what people send through
    The Machine as themselves can carry it too."""
    said = _said(raw)
    return said.get('user') if said.get('bot_id') or said.get('bot_profile') or said.get('app_id') else None


def learn(source, me, state, channel, messages):
    """Notes in state['bot_users'] which members seen on this page are The Machine's bot. Slack is asked once for each:
    the other side of a DM, who a message opens with, and who an app's message is by. me: the member it reads as."""
    known = state.setdefault('bot_users', {})
    messages = [m for m in messages or () if isinstance(m, dict)]
    if not messages or not isinstance(source, Slack):
        return
    people = {_said(m).get('user') for m in messages if not _signed(m)}  # what the bot posts always names its app
    asked = {_dm_with(channel), *(_opens_with(m) for m in messages), *(_signed(m) for m in messages)} - people - {None, me} - set(known)
    for member in sorted(asked):
        try:
            user = source.get('users.info', {'user': member}).get('user') or {}
        except SourceError as error:
            if transient(error) or rate_limited(error) or slack_hiccup(error):
                raise  # read again later: a guess could keep what was said to the bot
            user = {}
        known[member] = bool(user.get('is_bot')) and (user.get('profile') or {}).get('api_app_id') == APP_ID


def ours(state, member):
    return bool(member) and (state.get('bot_users') or {}).get(member) is True


def left_out(state, channel, raw):
    """Whether a message is the bot's own, in the DM with it, or opens by mentioning it."""
    return ours(state, _dm_with(channel)) or ours(state, _said(raw).get('user')) or ours(state, _opens_with(raw))
