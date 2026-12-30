"""Read OpenClaw's private Telegram cache without bringing message bodies into a review."""
import contextlib
import json
import re
import sqlite3
import time
from pathlib import Path

from machine.model_usage import telegram_account
from machine.openclaw_state import state_path

LAYER = 1
CACHE_LIMIT = 3000  # OpenClaw's persistent Telegram cache limit
SCOPE = re.compile(r'[0-9a-f]{24}')


@contextlib.contextmanager
def read_sqlite(path, timeout=.1):
    with contextlib.closing(sqlite3.connect(path.absolute().as_uri() + '?mode=ro', uri=True, timeout=timeout)) as db:
        yield db


def read_cache(config, timeout=.1):
    return read_sqlite(state_path(config), timeout)


def owner_dm(db, config):
    """Message IDs, dates and reply references in the configured bot's private owner chat."""
    owner = str(config.get('telegram_owner') or '')
    account = telegram_account(config)
    if not re.fullmatch(r'[0-9]+', owner):
        raise ValueError('telegram_owner_missing')
    prefix = f'{account}:{owner}:'
    rows = db.execute("""SELECT entry_key, json_extract(value_json,'$.sourceMessage.message_id'),
        json_extract(value_json,'$.sourceMessage.date'), json_extract(value_json,'$.sourceMessage.from.id'),
        json_extract(value_json,'$.sourceMessage.from.is_bot'), json_extract(value_json,'$.sourceMessage.reply_to_message.message_id'),
        json_extract(value_json,'$.promptContextProjection.transcriptMessageId')
        FROM plugin_state_entries WHERE plugin_id='telegram' AND namespace='telegram.message-cache'
        AND substr(entry_key,26,?)=?
        AND CAST(json_extract(value_json,'$.sourceMessage.chat.id') AS TEXT)=?
        AND json_extract(value_json,'$.sourceMessage.chat.type')='private'
        AND json_extract(value_json,'$.sourceMessage.message_thread_id') IS NULL
        LIMIT ?""", (len(prefix), prefix, owner, CACHE_LIMIT + 1)).fetchall()
    if len(rows) > CACHE_LIMIT:
        raise ValueError('telegram_cache_incomplete')
    return [(mid, stamp, bot == 1, reply, transcript) for key, mid, stamp, sender, bot, reply, transcript in rows
            if type(mid) is int and mid > 0 and type(stamp) is int and (bot == 1 or str(sender) == owner)
            and key[24:] == ':' + prefix + str(mid) and SCOPE.fullmatch(key[:24])]


# beside the database, 0600: {'token', 'id', 'name', 'title'} of The Machine's own bot (machine/app/telegram_own.py), or without a token {'shared': True,
# 'id', 'name', 'title', 'person', ...} while it is the one bot for everybody, reached through our cloud (telegram_shared.py)
KEY_FILE = 'telegram-bot.key'
TOKEN = re.compile(r'\d{1,20}:[\w-]{1,200}')


def own_file(config):
    return Path((config or {}).get('database') or '~/.local/share/personal-assistant/events.sqlite').expanduser().with_name(KEY_FILE)


def own_bot(config):
    """The Machine's own bot, or {}."""
    try:
        found = json.loads(own_file(config).read_text(encoding='utf-8'))
        return found if found.get('shared') is True and found['person']['id'] or TOKEN.fullmatch(found['token']) else {}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return {}


def bot_ids(config):
    """The ids of the bots whose messages are in the owner's chat, as text. Empty without a cache to read."""
    try:
        with read_cache(config) as db:
            return {str(row[0]) for row in db.execute("""SELECT DISTINCT json_extract(value_json,'$.sourceMessage.from.id') FROM plugin_state_entries
                WHERE plugin_id='telegram' AND namespace='telegram.message-cache' AND CAST(json_extract(value_json,'$.sourceMessage.chat.id') AS TEXT)=?
                AND json_extract(value_json,'$.sourceMessage.from.is_bot')=1 LIMIT 20""", (str(config.get('telegram_owner') or ''),)) if row[0]}
    except (sqlite3.Error, OSError):
        return set()


BOT_NAMES_SECONDS = 600  # how long the bot's names are kept before the cache is read again
_bot_names = {}


def bot_names(config, clock=time.monotonic):
    """The names the owner's chat with The Machine's Telegram bot goes by on their phone, casefolded: its first and last
    name as the bot's own messages in the owner chat carry them (OpenClaw labels its own copies "(you)", which Telegram
    never shows), and The Machine's own bot's (own_bot). Empty without Telegram or a cache to read. The cache is read at most every
    BOT_NAMES_SECONDS."""
    ours = ' '.join(str(own_bot(config).get('title') or '').split()).casefold()
    return _cached_names(config, clock) | ({ours} if ours else set())


def _cached_names(config, clock):
    owner = str(config.get('telegram_owner') or '')
    if not re.fullmatch(r'[0-9]+', owner):
        return frozenset()
    key = (str(state_path(config)), owner, telegram_account(config))
    kept = _bot_names.get(key)
    if kept and clock() - kept[0] < BOT_NAMES_SECONDS:
        return kept[1]
    prefix = f'{key[2]}:{owner}:'
    try:
        with read_cache(config) as db:
            rows = db.execute("""SELECT DISTINCT json_extract(value_json,'$.sourceMessage.from.first_name'),
                json_extract(value_json,'$.sourceMessage.from.last_name')
                FROM plugin_state_entries WHERE plugin_id='telegram' AND namespace='telegram.message-cache'
                AND substr(entry_key,26,?)=? AND CAST(json_extract(value_json,'$.sourceMessage.chat.id') AS TEXT)=?
                AND json_extract(value_json,'$.sourceMessage.from.is_bot')=1 LIMIT 20""", (len(prefix), prefix, owner)).fetchall()
    except (sqlite3.Error, OSError):
        rows = []
    names = frozenset(name.casefold() for first, last in rows
                      if (name := ' '.join(' '.join(str(p) for p in (first, last) if p).removesuffix(' (you)').split())))
    _bot_names[key] = (clock(), names)
    return names


def transcript_refs(db, config, agent, session, ids):
    """Only exact transcript entries, and only their run and source message IDs. Never read their text into Python."""
    if not (agent and session and ids):
        return {}
    paths = db.execute('SELECT path FROM agent_databases WHERE agent_id=? LIMIT 2', (agent,)).fetchall()
    if len(paths) != 1:
        return {}
    root = state_path(config).resolve().parent.parent
    path = (root / Path(paths[0][0])).resolve()
    if not path.is_relative_to(root):
        return {}
    with read_sqlite(path) as transcript:
        return {entry: (run, source) for entry, run, source in transcript.execute(f"""
            SELECT i.event_id, json_extract(t.event_json,'$.message.__openclaw.runId'),
                   json_extract(t.event_json,'$.message.openclawDelivery.sourceMessageId')
            FROM transcript_event_identities i JOIN transcript_events t USING(session_id,seq)
            WHERE i.session_id=? AND i.event_id IN ({','.join('?' for _ in ids)})
            AND t.message_role='assistant' AND t.event_json IS NOT NULL
            """, (session, *ids))}
