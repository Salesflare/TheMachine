"""Whether a message to the bot is really its person's (docs/slack-bot.md#checked): the cloud only passes messages on, so
before anything is worked the Machine looks the message up in Slack itself, with its person's own Slack connection to
that workspace: there at that channel and ts, written by them, saying what the job says. What the collector kept is
looked at first; otherwise one replies read, ahead of the collector's own (Slack.first). Without that connection
nothing is worked."""
import html
import json
import re

from machine.bot import jobs
from sources import SourceError, rate_limited, transient
from machine.sources.slack import slack_hiccup

OK, CONNECT, UNCONFIRMED = 'ok', 'connect', 'unconfirmed'
PERSON = '\x00'
WRITTEN = (None, 'thread_broadcast', 'file_share')  # a person's own message, also one sent to the channel too or with a file
LEADING = re.compile(r'^\s*<@[UW][A-Z0-9]{2,20}(?:\|[^>]*)?>[\s,:]*')


def account(config, body):
    """This person's own Slack connection to the job's workspace, or None."""
    tenant, person = str(body.get('tenant') or '').lower(), str(body.get('person') or '').lower()
    return next((a for a in (config or {}).get('accounts') or () if isinstance(a, dict) and a.get('service') == 'slack' and not a.get('shared')
                 and tenant and person and str(a.get('team_id') or '').lower() == tenant and str(a.get('user_id') or '').lower() == person), None)


def plain(text):
    """Slack's markup as the cloud passes a message on (cloud slack_bot._names), with each person mentioned as PERSON:
    the cloud names them as it knows them."""
    text = re.sub(r'<@[UW][A-Z0-9]{2,20}(?:\|[^>]*)?>', PERSON, text)
    text = re.sub(r'<#[CG][A-Z0-9]+\|([^>]*)>', r'#\1', text)
    text = re.sub(r'<!(?:subteam\^[A-Z0-9]+\|)?@?([a-z]+)(?:[|^][^>]*)?>', r'@\1', text)
    text = re.sub(r'<((?:https?|mailto):[^|>]+)\|([^>]*)>', r'[\2](\1)', text)
    return html.unescape(re.sub(r'<((?:https?|mailto):[^|>]+)>', r'\1', text))


def same(slack_text, said):
    """Whether the job's text is this Slack message's, as the cloud renders it (a leading mention of the bot left out)."""
    said = ' '.join(str(said or '').split())
    for text in {slack_text, LEADING.sub('', slack_text)}:
        parts = ' '.join(plain(text).split()).split(PERSON)
        if re.fullmatch(r'@[^\n]{1,100}?'.join(re.escape(p) for p in parts), said, re.S):
            return True
    return False


def stored(store, account_id, message):
    """(writer, text) of the message as the collector kept it, or None."""
    with store.connect() as db:
        row = db.execute("SELECT body,metadata FROM events WHERE account_id=? AND source_id=? AND kind='slack.message' AND deleted=0",
                         (account_id, message)).fetchone()
    return (json.loads(row['metadata']).get('user_id'), row['body']) if row else None


def confirm(app, entry):
    """OK, CONNECT (no Slack connection of their own here), UNCONFIRMED, or the seconds to wait before looking again."""
    body = entry['body']
    found = account(app.config, body)
    if not found:
        return CONNECT
    if entry['kind'] == 'action':  # its message is the bot's own, which holds the button
        return OK if (body.get('action') or {}).get('name') == 'stop' else UNCONFIRMED  # Stop: run.press, only on their own run
    message = jobs.place(body.get('message'))
    if not message:
        return UNCONFIRMED
    person, text = str(body['person']).lower(), body.get('text')
    kept = stored(app.store, found['id'], message)
    if kept and str(kept[0] or '').lower() == person and same(kept[1], text):
        return OK
    channel, ts = message.split(':')
    try:
        page = app.slack_source(found).first('conversations.replies', {'channel': channel, 'ts': ts, 'oldest': ts, 'latest': ts,
                                                                       'inclusive': 'true', 'limit': 2})
    except SourceError as error:
        if rate_limited(error) or transient(error) or slack_hiccup(error):
            return max(5, min(600, int(error.retry_after or 60)))
        return UNCONFIRMED
    said = next((m for m in page.get('messages') or () if isinstance(m, dict) and m.get('ts') == ts), None)
    ok = said and said.get('subtype') in WRITTEN and not said.get('bot_id') and str(said.get('user') or '').lower() == person and same(str(said.get('text') or ''), text)
    return OK if ok else UNCONFIRMED
