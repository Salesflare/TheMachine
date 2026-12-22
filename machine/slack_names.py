"""Slack member ids in text and titles: found, and replaced by the names given. Plain functions: no database, nothing
from the Graph, so anything may use them; graph.slack_names looks the names up. machine/graph/core.py hands them out too."""
from __future__ import annotations

import re

LAYER = 0  # Slack member ids in text and titles, by name (a leaf)

# A Slack member id ("U02AB3CD4"): a message carries only this. People never see it: titles, lists and what goes to the
# team name the person (graph.slack_names), and sharing decides on who they are, not on the id (shared_graph.visibility).
SLACK_MEMBER = re.compile(r'\b[UW](?=[A-Z0-9]*\d)[A-Z0-9]{8,11}\b')
SLACK_MENTION = re.compile(r'<@([UW][A-Z0-9]{8,11})(?:\|([^>]*))?>')


def slack_dm_user(m):
    """A Slack direct message's other person (the channel is named "DM <their id>" when it is read)."""
    found = re.fullmatch(r'DM ([UW][A-Z0-9]+)', str((m or {}).get('channel_name') or ''))
    return found[1] if found else None


def slack_members_on(m):
    """The Slack members on a message: whoever wrote it and, in a direct message, the other person."""
    found = {str((m or {}).get('user_id') or ''), slack_dm_user(m) or ''}
    return sorted(u for u in found if re.fullmatch(r'[UW][A-Z0-9]{8,11}', u))


# What a Slack member is called when Slack has no name for them at all: their account is gone (FORMER_SLACK_USER), or
# they were not looked up yet (SOMEONE_ON_SLACK). Never their id, and never left blank.
FORMER_SLACK_USER = 'a former Slack user'
SOMEONE_ON_SLACK = 'someone on Slack'


def _mention(names, match):
    return '@' + (names.get(match[1]) or (match[2] or '').strip() or SOMEONE_ON_SLACK)


def slack_text_named(text, names, unknown=None, mention=None):
    """Text a model or a person reads with Slack members by name, never by id: a mention ("<@U02AB3CD4>") as "@Sam Lee",
    "DM U02AB3CD4" as "DM Sam Lee", "Slack teammate U02AB3CD4" as "Sam Lee", and any other member id with a known name. A member no
    name is known for: SOMEONE_ON_SLACK in a mention or after "DM"; a bare one is replaced only when `unknown` is
    given (a code that merely looks like an id stays)."""
    text = str(text or '')
    if not text or not ('<@' in text or SLACK_MEMBER.search(text)):
        return text
    text = SLACK_MENTION.sub(lambda m: mention(m[1], _mention(names, m)) if mention else _mention(names, m), text)
    text = re.sub(r'\b(DM|Slack (?:teammate|user|member|colleague|contact)) ([UW][A-Z0-9]{8,11})\b',
                  lambda m: ('DM ' if m[1] == 'DM' else '') + (names.get(m[2]) or SOMEONE_ON_SLACK), text)
    return SLACK_MEMBER.sub(lambda m: names.get(m[0]) or (unknown if unknown is not None else m[0]), text)


def slack_ids_in(text):
    """The Slack member ids a text names."""
    return {m[1] for m in SLACK_MENTION.finditer(str(text or ''))} | set(SLACK_MEMBER.findall(str(text or '')))


def slack_title(channel_name, text, names):
    """A Slack message's title: "#channel: first line", a direct message as "#DM <their name>: first line", mentions
    ("<@U02AB3CD4>") as "@name". A member no name is known for yet is "someone on Slack", never an id or a blank: the
    title is written again once their name is known (Store.name_slack_titles)."""
    channel_name = str(channel_name or '')
    partner = slack_dm_user({'channel_name': channel_name})
    head = '#DM ' + (names.get(partner) or SOMEONE_ON_SLACK) if partner else '#' + channel_name
    line = str(text or '').splitlines()[0] if str(text or '').strip() else '(message)'
    line = re.sub(r'^(?:> ?)+(?=\S)', '', line)  # a forward's first line is a quote (machine/sources/slack_text.py): its words alone
    line = SLACK_MENTION.sub(lambda m: _mention(names, m), line)
    line = SLACK_MEMBER.sub(lambda m: names.get(m[0], SOMEONE_ON_SLACK), line)
    return (head + ': ' + line)[:1000]


def slack_title_unnamed(title):
    """A stored Slack title still waiting for a name: an id in it, or "someone on Slack", or a blank DM from before."""
    title = str(title or '')
    return bool(SLACK_MEMBER.search(title)) or SOMEONE_ON_SLACK in title or title.startswith('#DM:') or '@…' in title


def slack_title_lost(title):
    """A stored Slack title that left a member out (no name was known when it was made): only the message can tell who."""
    title = str(title or '')
    return SOMEONE_ON_SLACK in title or title.startswith('#DM:') or '@…' in title


def slack_title_shown(title, names):
    """A stored Slack title as people see it: "#DM <id>" and mentions by name; an id no name is known for is "someone on
    Slack", never shown."""
    title = str(title or '')
    title = re.sub(r'^#DM ([UW][A-Z0-9]{8,11})\b', lambda m: '#DM ' + (names.get(m[1]) or SOMEONE_ON_SLACK), title)
    title = re.sub(r'^#DM:', '#DM ' + SOMEONE_ON_SLACK + ':', title)
    title = SLACK_MENTION.sub(lambda m: _mention(names, m), title)
    return SLACK_MEMBER.sub(lambda m: names.get(m[0], SOMEONE_ON_SLACK), title)
