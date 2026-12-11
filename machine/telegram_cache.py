"""Read OpenClaw's private Telegram cache without bringing message bodies into a review."""
import contextlib
import re
import sqlite3

from machine.model_usage import telegram_account
from routine_imports import state_path

LAYER = 1
CACHE_LIMIT = 3000  # OpenClaw's persistent Telegram cache limit
SCOPE = re.compile(r'[0-9a-f]{24}')


@contextlib.contextmanager
def read_cache(config, timeout=.1):
    with contextlib.closing(sqlite3.connect(state_path(config).absolute().as_uri() + '?mode=ro', uri=True, timeout=timeout)) as db:
        yield db


def owner_dm(db, config, *, receipt=None, since=0):
    """(message id, date, is bot, reply id) in the configured bot's private owner chat.

    Receipt reconciliation can also check legacy keys so an uncertain send isn't retried just because it predates
    scoping. Only this local lookup checks the receipt markers; it never returns the matching text.
    """
    owner = str(config.get('telegram_owner') or '')
    account = telegram_account(config)
    if not re.fullmatch(r'[0-9]+', owner):
        raise ValueError('telegram_owner_missing')
    prefix = f'{account}:{owner}:'
    markers, where = (), ''
    if receipt is not None:
        markers = (f'assistant:{receipt}:', '#card='+receipt, '#chat='+receipt, '#result='+receipt)
        where = "AND json_extract(value_json,'$.sourceMessage.from.is_bot')=1 AND (" + ' OR '.join(['instr(value_json,?)>0'] * 4) + ')'
    rows = db.execute(f"""SELECT entry_key, json_extract(value_json,'$.sourceMessage.message_id'),
        json_extract(value_json,'$.sourceMessage.date'), json_extract(value_json,'$.sourceMessage.from.id'),
        json_extract(value_json,'$.sourceMessage.from.is_bot'), json_extract(value_json,'$.sourceMessage.reply_to_message.message_id')
        FROM plugin_state_entries WHERE plugin_id='telegram' AND namespace='telegram.message-cache'
        AND (substr(entry_key,26,?)=? OR (? AND substr(entry_key,1,?)=?))
        AND CAST(json_extract(value_json,'$.sourceMessage.chat.id') AS TEXT)=?
        AND json_extract(value_json,'$.sourceMessage.chat.type')='private'
        AND json_extract(value_json,'$.sourceMessage.message_thread_id') IS NULL
        AND json_extract(value_json,'$.sourceMessage.date')>=?
        {where} LIMIT ?""", (len(prefix), prefix, receipt is not None, len(prefix), prefix, owner, since, *markers, CACHE_LIMIT + 1)).fetchall()
    if len(rows) > CACHE_LIMIT:
        raise ValueError('telegram_cache_incomplete')
    return [(mid, stamp, bot == 1, reply) for key, mid, stamp, sender, bot, reply in rows
            if type(mid) is int and mid > 0 and type(stamp) is int and (bot == 1 or str(sender) == owner)
            and ((key[24:] == ':' + prefix + str(mid) and SCOPE.fullmatch(key[:24]))
                 or (receipt is not None and key == prefix + str(mid)))]
