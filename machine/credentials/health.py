"""The sign-in service as the app and the fleet see it: one small summary, never a value.

`report(config)` reads what the service last wrote of itself (status.json: no secrets) and whether it answers on its
socket now. None while the flag is off (nothing to say: OpenClaw keeps its sign-ins as before). Otherwise:

  state     'kept'        the service owns the ChatGPT sign-in and keeps it renewed
            'ready'       it runs, OpenClaw still owns the sign-in (no take-over yet)
            'signed_out'  OpenAI ended the sign-in: the owner signs in again
            'failing'     renewing keeps failing (FAILING times in a row); the sign-in is kept and tried again
            'down'        the flag is on but the service does not answer: callers use OpenClaw's path
  owner, signed_in, failures, expires_at, alerts (the kinds of the last day's alerts), behind (OpenClaw's copy waits)

The app shows it in Settings (status `sign_in_service`), puts a signed-out ChatGPT on Needs you, logs a change into
`down` or `failing` as an error (the error feed: assistant.FaultLog), and the cloud's agent reads `report` into the
Machine's health for ops (docs/credential-broker.md, Rollout)."""
from __future__ import annotations

import time

from machine.credentials import CHATGPT, enabled
from machine.credentials.broker import runtime_socket, socket_alive
from machine.credentials.vault import folder, read_status

FAILING = 5          # failures in a row before Settings and ops hear of it (the service's own alert is at 5 too)
ALERT_HOURS = 24     # alerts this recent are reported
KINDS = ('signed_out', 'refresh_failing', 'openclaw_behind', 'openclaw_refreshed', 'vault_write_failed', 'broker_error',
         'unsaved_dropped', 'openclaw_paused_busy', 'openclaw_not_started', 'openclaw_unsafe_sqlite')


def report(config, alive=None, now=time.time):
    """The summary above, or None with the flag off."""
    if not enabled(config):
        return None
    status = read_status(folder(config)) or {}
    answering = (alive or (lambda: socket_alive(runtime_socket())))()
    chatgpt = (status.get('credentials') or {}).get(CHATGPT) or {}
    owner = status.get('owner') or 'openclaw'
    failures = chatgpt.get('failures') if isinstance(chatgpt.get('failures'), int) else 0
    if not answering:
        state = 'down'
    elif chatgpt and chatgpt.get('signed_in') is False:
        state = 'signed_out'
    elif owner == 'broker' and failures >= FAILING:
        state = 'failing'
    elif owner == 'broker' and chatgpt:
        state = 'kept'
    else:
        state = 'ready'
    since = now() - ALERT_HOURS * 3600
    alerts = sorted({a.get('kind') for a in status.get('alerts') or []
                     if isinstance(a, dict) and a.get('kind') in KINDS and (a.get('at') or 0) >= since})
    return {'state': state, 'owner': owner, 'signed_in': chatgpt.get('signed_in') if chatgpt else None,
            'failures': failures, 'expires_at': chatgpt.get('expires_at') if isinstance(chatgpt.get('expires_at'), int) else None,
            'behind': bool(chatgpt.get('openclaw_behind')), 'alerts': alerts}
