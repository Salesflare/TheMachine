"""A shared record's Timeline under Team (machine/shared_graph/core.py): one line per real event, however many teammates had it.

The same email reaches several teammates' mailboxes, and each Machine writes its own line about it, in its owner's
language and its own words. A teammate's Machine sends each review line with `k`, a hash of the message's own id keyed
with the Fleet's graph key (only teammates' Machines can match it; the Network can't), and `lang`, the language it was
written in. The viewer's Machine folds lines with the same identity. The line it shows is the one in the
viewer's language, then the one that says who did what (it names someone on the record or in the team), then the
fullest, and it says every teammate it came from: "via Sam, Kim and Lee"."""
import re

from machine.graph import core as graph
from machine import locale_prefs
from machine import kinds

HEX = re.compile(r'[a-f0-9]{32}')


def unique_lines(found):
    """A review can put the same recap on every message of one thread; keep it once, newest first."""
    seen, recaps, out = set(), set(), []
    for x in found:
        words = bare(x.get('line')).casefold()
        key, recap = x.get('k') or words, (x.get('tag'), words)
        if key not in seen and (not recap[0] or recap not in recaps):
            seen.add(key)
            recaps.add(recap)
            out.append(x)
    return out


def bare(text):
    """An event line as the Timeline shows it: one line, without a closing period, like a title ("Sam closed the
    request", never "Sam closed the request."). An ellipsis stays."""
    text = ' '.join(str(text or '').split())
    return text[:-1].rstrip() if text.endswith('.') and not text.endswith('..') else text


def marks(k, reviewed, source=None):
    """What a line this Machine sends says beside its text: k, the message's Fleet-keyed hash, and for a review's
    line the language it was written in (the review writes in the owner's language)."""
    return {**({'k': k, **({'source': source} if source else {})} if k else {}),
            **({'lang': locale_prefs.language()} if reviewed else {})}


def cleaned(x):
    """A teammate's line's k and lang, only in their fixed form."""
    source = x.get('source')
    return {**({'k': x['k'], **({'source': source} if source in ('email', 'chats', 'intercom', 'meetings', 'other') else {})}
               if HEX.fullmatch(str(x.get('k'))) else {}), **({'lang': locale_prefs.code(x['lang'])} if locale_prefs.code(x.get('lang')) else {})}


def event_key(kind, metadata, at, account=None, source_id=None):
    """What makes a message the same one in every teammate's copy, or None: an email's Message-ID; a chat message's
    workspace, channel and time stamp; a conversation in a shared tool. Never a mailbox's own thread id."""
    m = metadata or {}
    account = account or {}
    source = kinds.KINDS.get(kind, {})
    family, service = source.get('family'), source.get('service')

    def parts(*values):
        return '|'.join(map(str, values)) if all(values) else None

    if family == kinds.MAIL and service in ('gmail', 'outlook', 'salesflare'):
        mid = str(m.get('message-id') or m.get('internetMessageId') or '').strip().strip('<>').strip().lower()
        if mid:
            return 'mail|' + mid
        return parts('salesflare', account.get('team_id'), source_id) if service == 'salesflare' else None
    if kind == 'intercom.conversation':
        url = re.fullmatch(r'https://app(?:\.(?:eu|au))?\.intercom\.com/a/inbox/([A-Za-z0-9]+)/inbox/shared/all/conversation/[^/?#]+', str(m.get('source_url') or ''))
        return parts('intercom', account.get('workspace_id') or (url[1] if url else None), m.get('conversation_id'))
    if kind == 'slack.message':
        return parts('slack', account.get('team_id'), m.get('channel_id'), m.get('message_ts'))
    if kind == 'teams.message':
        return parts('teams', m.get('chat_id'), m.get('message_id'))
    if family == kinds.CHAT and service in ('whatsapp', 'telegram', 'signal'):
        chat = m.get('chat_id')
        if service == 'telegram' and m.get('chat_kind') != 'group':
            return None  # DM message ids are only local to the Telegram account
        return parts(kind, chat, m.get('message_id'))
    if family == kinds.CHAT and service in ('linkedin', 'x'):
        return parts(kind, m.get('message_id'))
    if kind == 'x.mention':
        return parts(kind, m.get('tweet_id'))
    if service in ('docs', 'notion') and kind.partition('.')[2] in ('comment', 'mention'):
        return parts(service, m.get('file_id'), m.get('comment_id'), m.get('reply_id') or 'root')
    if kind == 'calendar.event':
        return parts(kind, m.get('ical_uid') or m.get('iCalUID'), at)  # recurring meetings share a UID
    key, exact = graph.thread_key(kind, m)
    if key and exact:
        return f'{key}|{at}'
    return None


def _rank(line, lang, names):
    """Which line of an event to show: the viewer's language (a line that doesn't say its language may be), then one
    that says who did what (it names a teammate or the record's own person), then the fullest."""
    words = str(line.get('line') or '').split()
    said = line.get('lang')
    tongue = 2 if said == lang else 1 if not said else 0
    named = any(w.strip('.,:;!?()"\'').casefold() in names for w in words)
    return tongue, named, min(len(words), 16), str(line.get('at') or '')


def merge(lines, lang, names=(), refs=False):
    """lines: [{at, line, member, who, score, k?, lang?, tag?}] from every teammate, any order. Returns the Timeline
    lines, newest first: [{at, line, via: [first names, the closest teammate first], tag?}], each event once. lang:
    the viewer's (None: the owner's UI language now)."""
    lang = lang or locale_prefs.language()
    names ={str(n).casefold() for n in names if n}
    groups = {}
    for i, x in enumerate(sorted(lines, key=lambda x: str(x.get('at') or ''), reverse=True)):
        identity = (x['member'][0], x['k']) if x.get('k') else ('legacy', i)
        groups.setdefault(identity, []).append(x)
    out = []
    for identity, group in groups.items():
        best = max(group, key=lambda x: _rank(x, lang, names))
        who = [x['who'] for x in sorted(group, key=lambda x: -(x.get('score') or 0))]
        out.append({'at': best.get('at'), 'line': bare(best['line']), 'via': list(dict.fromkeys(who)),
                    **({'tag': best['tag']} if best.get('tag') else {}),
                    **({'ref': identity, 'source': best['source']} if refs and best.get('source') else {})})
    return out
