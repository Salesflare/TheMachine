"""The browser that LinkedIn and X are read and written in: the assistant's own one, spoken to directly. While OpenClaw is off
(machine/openclaw_off.py) it is started by us when it isn't running and closed again after. With OpenClaw on and our own engine at
work, it is used as it runs: OpenClaw starts it, as its own jobs share it, so while it doesn't answer the reader asks OpenClaw's
command (its `oc`). A browser with an address of its own is the reader's own matter."""
import contextlib
import os

from machine import feature_flags, openclaw_off

LAYER = 4


class Away(Exception):
    """No browser can be had just now. Nothing was asked of the site."""


def running(config, account):
    """The address of the assistant's browser when it runs with OpenClaw on and may be used without asking it, else None: its settings
    limit neither addresses nor scripts, and nobody chose another profile."""
    if account.get('browser_profile') not in (None, '', 'openclaw') or os.environ.get('OPENCLAW_PROFILE') or not feature_flags.on(config, 'own_loop'):
        return None
    from machine.engine.tools import browser_start  # late: only with the flag
    try:
        where = browser_start.place(config)
    except browser_start.Unsure:
        return None
    return where.base if where.policy is None and where.scripts and browser_start.answers(where.base) else None


@contextlib.contextmanager
def env(config, account, prefix, given=None, direct=True):
    """The reader's environment: `given` (None: this process's), with the browser's address in `<prefix>_BROWSER_CDP` when it is ours.
    direct: also while OpenClaw is on (running)."""
    account = account or {}
    if account.get('browser_cdp'):
        yield given
        return
    if not openclaw_off.on(config):
        base = running(config, account) if direct else None
        yield {**(given or os.environ), prefix + '_BROWSER_CDP': base} if base else given
        return
    if account.get('browser_profile') not in (None, '', 'openclaw'):
        raise Away('browser_of_openclaw')  # one of its other profiles, which only it opens
    from machine.engine.tools import browser_start  # late: an app with OpenClaw loads none of it
    try:
        where = browser_start.place(config)
        ours = browser_start.ready(where, config=config)
    except (browser_start.Unsure, OSError) as error:
        raise Away(str(error)) from None
    try:
        yield {**(given or os.environ), prefix + '_BROWSER_CDP': where.base}
    finally:
        if ours and not browser_start.busy(where):
            browser_start.stop(where)


def own(account, prefix, extra=None):
    """The environment for the browser an account reads and sends with, when it has its own; None: this process's as it is."""
    found = {**(extra or {}), **{f'{prefix}_{key.upper()}': account[key] for key in ('browser_profile', 'browser_cdp') if account.get(key)}}
    return {**os.environ, **found} if found else None


@contextlib.contextmanager
def sending(config, action, prefix, busy, extra=None):
    """The environment a LinkedIn or X send goes out with: the browser its account reads with. `busy` is raised when there is none
    just now, so nothing was sent."""
    account = next((a for a in config.get('accounts', []) if a.get('id') == action.get('account_id')), {})
    with contextlib.ExitStack() as stack:
        try:
            # a LinkedIn reply finds the browser by itself, and keeps a tab warm under the name without an address (linkedin_inbox.reply_ledger)
            given = stack.enter_context(env(config, account, prefix, own(account, prefix, extra), direct=prefix != 'LINKEDIN_INBOX'))
        except Away:
            raise busy() from None
        yield given


def again(action, bundled):
    """The argument that lets a reader send an unclear message once more, on the owner's own Send again (confirm_action).
    Only our own readers know it, not a reader the owner set in the config."""
    return ['--again'] if bundled and action.get('again') else []
