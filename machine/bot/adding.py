"""Add to Slack, Allow files and Allow reactions from Connections (docs/slack-bot.md#adding-it): straight to Slack's own page and back.

The cloud starts it, as every sign-in (device_connect there): this Machine asks for a one-time link, signed with its own
key, with the Work Fleet and whether the desktop app asked. Its owner opens the link in any browser signed in to their
account; the cloud checks that they may, goes to Slack and comes back to this dashboard. An older cloud, or a Machine
without keys there yet: the account's page for it, which has the same button."""
from __future__ import annotations

import urllib.parse

from machine import bot
from machine.config import LOG
from machine.fleet import core
from machine.owner_error import OwnerError

SOURCE = 'slack_bot'  # the cloud's device_connect.BOT


def start(fleet, config, ref, files=False, desktop=False):
    """Where to go for it: {'url'}. files: Allow, where it is in already; the cloud asks Slack for all it lacks there."""
    ref, account = str(ref or ''), core.account_url(config)
    if not account or not bot.on(config) or not bot.FLEET.fullmatch(ref):
        raise OwnerError('Your account can’t do this yet. Try again later.')
    try:
        return {'url': fleet.connect_start(SOURCE, another=files is True, fleet=ref, desktop=desktop is True)}
    except (ValueError, OSError) as error:  # OwnerError, SigninUnavailable and the cloud's own refusals are ValueErrors
        LOG.info('slack bot start by its page error=%s', type(error).__name__)
        return {'url': urllib.parse.urljoin(account, bot.ADD_PAGE) + '?' + urllib.parse.urlencode({'fleet': ref})}


def state(fleet, config):
    """The row as the cloud has it now (bot.connection), for the moment they come back from Slack."""
    fleet.directory(refresh=True)
    return {'slack_bot': bot.connection(config, fleet.fleets(), core.account_url(config))}
