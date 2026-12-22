"""The tokens that prove a press in The Machine's own card in a connected AI (machine/ai/apps.py): a press on one to-do, and Send
on one exact draft, which works once. They are signed with this process's own key. A leaf."""
import hashlib
import hmac
import re
import secrets
import threading
import time

LAYER = 0  # tokens for presses in a connected AI's card (a leaf)

PRESS_HOURS = 12               # how long a card's press token holds (press_token)
SEND_MINUTES = 15              # how long a card's Send token holds (send_token), and it works once
_PRESS_KEY = secrets.token_bytes(32)  # this process's: a token from before a restart is no press, so it counts as the AI's


def press_token(connection_id, todo_id, at=None):
    """A token for presses in the card on one to-do, bound to the connection, for PRESS_HOURS: only in a result's _meta."""
    until = int((at if at is not None else time.time()) + PRESS_HOURS * 3600)
    mac = hmac.new(_PRESS_KEY, f'{connection_id}|{todo_id}|{until}'.encode(), hashlib.sha256).hexdigest()[:32]
    return f'{until}.{mac}'


_SENT_TOKENS, _SENT_LOCK = {}, threading.Lock()  # Send tokens used: each works once (mac -> until)


def send_token(connection_id, todo_id, revision, at=None):
    """A token for Send on one draft revision of one to-do, bound to the connection, for SEND_MINUTES, once: only in a
    result's _meta, and only to a host that keeps _meta from its model (CARD_PROVEN)."""
    until = int((at if at is not None else time.time()) + SEND_MINUTES * 60)
    nonce = secrets.token_hex(8)
    mac = hmac.new(_PRESS_KEY, f'send|{connection_id}|{todo_id}|{revision}|{until}|{nonce}'.encode(), hashlib.sha256).hexdigest()[:32]
    return f'{until}.{nonce}.{mac}'


def send_pressed(connection_id, todo_id, revision, token):
    """Whether token is send_token's for this connection, to-do and revision, still holds and was never used; using it
    here spends it (a second call with it is refused)."""
    until, nonce, mac = (str(token or '').split('.') + ['', '', ''])[:3]
    if not until.isdigit() or int(until) < time.time() or not re.fullmatch(r'[0-9a-f]{16}', nonce):
        return False
    want = hmac.new(_PRESS_KEY, f'send|{connection_id}|{todo_id}|{revision}|{until}|{nonce}'.encode(), hashlib.sha256).hexdigest()[:32]
    if not hmac.compare_digest(mac, want):
        return False
    with _SENT_LOCK:
        now = time.time()
        for used in [k for k, v in _SENT_TOKENS.items() if v < now]:
            del _SENT_TOKENS[used]
        if mac in _SENT_TOKENS:
            return False
        _SENT_TOKENS[mac] = int(until)
    return True


def pressed(connection_id, todo_id, token):
    """Whether token is press_token's for this connection and to-do, and still holds."""
    until, _, mac = str(token or '').partition('.')
    if not until.isdigit() or int(until) < time.time():
        return False
    want = hmac.new(_PRESS_KEY, f'{connection_id}|{todo_id}|{until}'.encode(), hashlib.sha256).hexdigest()[:32]
    return hmac.compare_digest(mac, want)
