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
    if not openclaw_off.on(config) or account.get('browser_cdp') or account.get('browser_profile') not in (None, '', 'openclaw'):
        yield given
        return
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
