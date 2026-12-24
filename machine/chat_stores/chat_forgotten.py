"""People deleted permanently, as a chat mirror's own store keeps them (machine/chat_stores/telegram_store.py, machine/chat_stores/signal_store.py). The
mirror never opens the Machine's database, so Delete permanently (graph_actions.forget_in_chats) writes into each
chat store's state what keeps them out there: a keyed hash of each of their user IDs, with the store's own key, as
machine/forgotten_people.py does for the Machine. The mirror then keeps nothing new from them: no private chat with them, no
message they send in a group. Standard library only."""
import hashlib
import hmac
import secrets

KEY = 'forgotten_key'
DIGESTS = 'forgotten'


def _digest(key, user_id):
    return hmac.new(bytes.fromhex(key), str(user_id).strip().encode(), hashlib.sha256).hexdigest()


def check(state):
    """user ID -> True when that person was deleted permanently. `state`: the store's state (get_state)."""
    key, found = state.get(KEY), set(state.get(DIGESTS) or ())
    if not key or not found:
        return lambda user_id: False
    return lambda user_id: bool(user_id) and _digest(key, user_id) in found


def remember(state, user_ids):
    """The state values that keep these user IDs out too, for set_state."""
    key = state.get(KEY) or secrets.token_hex(32)
    return {KEY: key, DIGESTS: sorted(set(state.get(DIGESTS) or ()) | {_digest(key, u) for u in user_ids if u})}
