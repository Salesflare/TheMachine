"""The browser that LinkedIn and X are read and written in while OpenClaw is off on a computer of the owner's own
(machine/openclaw_off.py): the assistant's own one, with the same sign-ins, started by us when it isn't running and closed again
after. With OpenClaw on, or a browser that has an address of its own, nothing here does anything."""
import contextlib
import os

from machine import openclaw_off

LAYER = 4


class Away(Exception):
    """No browser can be had just now. Nothing was asked of the site."""


@contextlib.contextmanager
def env(config, account, prefix, given=None):
    """The reader's environment: `given` (None: this process's), with the browser's address in `<prefix>_BROWSER_CDP` when it is ours."""
    account = account or {}
    if not openclaw_off.on(config) or account.get('browser_cdp'):
        yield given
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
            given = stack.enter_context(env(config, account, prefix, own(account, prefix, extra)))
        except Away:
            raise busy() from None
        yield given


def again(action, bundled):
    """The argument that lets a reader send an unclear message once more, on the owner's own Send again (confirm_action).
    Only our own readers know it, not a reader the owner set in the config."""
    return ['--again'] if bundled and action.get('again') else []
