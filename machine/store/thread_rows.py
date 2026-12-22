"""Which index finds a conversation's messages. Left to itself SQLite walks the account's messages in time order and tests
each one's conversation: quick in a chat that never stops, but for an email thread of two messages in a large mailbox it
is a pass over the whole account. The conversation key's own index (Store: events_thread_id, events_channel, events_chat,
events_conversation) finds the few there are, so a conversation of at most SHORT messages is read by that one."""

SHORT = 4000  # reading and sorting this many by their key stays cheaper than a walk that finds few of them
KEYS = ('thread_id', 'channel_id', 'chat_id', 'conversation_id')  # each has its index on events
_SOME = {key: f"SELECT count(*) FROM (SELECT 1 FROM events WHERE json_extract(metadata,'$.{key}')=? LIMIT {SHORT + 1})" for key in KEYS}


def short(db, key, value):
    """Whether the conversation has few enough messages to read by its key. Counted from the index alone, up to SHORT."""
    return db.execute(_SOME[key], (value,)).fetchone()[0] <= SHORT


def account(db, key, value, column='account_id'):
    """The account column for a query on one conversation: +account_id (no index on it, so the key's is taken) when it
    is short, else plain, for the walk in time order. The rows are the same either way."""
    return '+' + column if short(db, key, value) else column
