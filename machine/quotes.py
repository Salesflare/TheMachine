"""Quoted replies: a chat message that answers an earlier one names it, as WhatsApp, Telegram, Signal and iMessage show it
(a small block on top of the bubble with who said it and its first line; a tap goes to it).

- A connector marks it structurally, from the source's own field, never from words: metadata[KEY] = {'to': the quoted
  message's own id, as that source keeps it in metadata['message_id']}. WhatsApp: wacli's quoted_msg_id. Signal: the
  quote's author and time, as its message_id is made. iMessage: Messages' thread_originator_guid. Telegram keeps its
  reply_to (the message id) from before this, read here as the same.
- Slack has no quoted replies: a thread reply is shown in its thread.
- It is kept beside the message, never a new version (Store.commit_page leaves it out of the digest), so a daily reread
  adds it to messages already stored without reviewing them again.

A leaf: plain code over metadata, it imports nothing."""

LAYER = 0  # which message a chat message quotes (plain code over its metadata)

KEY = 'quote'
SAID = 80  # characters of the quoted message's first line


def ref(value):
    """A message id as quotes compare them: as text, without spaces around it."""
    return str(value if value is not None else '').strip()[:300]


def mark(to):
    """The metadata a connector stores on a quoted reply, or None when it quotes nothing."""
    to = ref(to)
    return {'to': to} if to else None


def of(kind, meta):
    """The id of the message this one quotes, '' for none."""
    meta = meta if isinstance(meta, dict) else {}
    found = meta.get(KEY)
    if isinstance(found, dict):
        return ref(found.get('to'))
    if kind == 'telegram.message' and isinstance(meta.get('reply_to'), int):
        return ref(meta['reply_to'])
    return ''


def same(kind, key, to):
    """Whether a message whose own id is `key` is the quoted `to`. Signal names a message by its author and time, and a
    quote of the owner's own message names them by their account id where their own rows say 'me': the time decides."""
    if not key or not to:
        return False
    if kind == 'signal.message':
        return key.rpartition(':')[2] == to.rpartition(':')[2]
    return key == to


def line(body):
    """The quoted message's first line, at most SAID characters."""
    first = next((x.strip() for x in str(body or '').splitlines() if x.strip()), '')
    return first if len(first) <= SAID else first[:SAID - 1].rstrip() + '…'
