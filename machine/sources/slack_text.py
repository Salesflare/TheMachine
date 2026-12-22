"""What a Slack message says (slack_body). Mostly its `text`, but a forward without a comment, many app posts and a file
without a comment come with an empty one: what they say is in `blocks`, `attachments` and `files`. A forward's
attachment (is_share) carries the message it passes on; that is someone else's words, so it is kept as a Slack quote
("> Sam Lee: ..."), which everything that reads only what a sender wrote themselves already leaves out. People and
channels stay in Slack's own markup ("<@U02AB3CD4>"), so they are named wherever a typed mention is, never shown as ids.
Shapes: https://docs.slack.dev/reference/block-kit/blocks and
https://docs.slack.dev/legacy/legacy-messaging/legacy-secondary-message-attachments"""
import re

MEMBER = re.compile(r'[UW][A-Z0-9]{8,11}')
DEPTH = 6  # blocks nest (a list in rich text, say), never deeper than this
FILES = 10


def _dicts(value):
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []


def _said(value):
    """A text field's words: a string, or a text object ({'type': 'mrkdwn', 'text': ...})."""
    value = value.get('text') if isinstance(value, dict) else value
    return value.strip() if isinstance(value, str) else ''


def _lines(parts):
    return '\n'.join(p for p in parts if p)


def _inline(element):
    """One piece of a rich text line, as Slack writes it in `text`."""
    kind = element.get('type')
    if kind == 'text':
        return element['text'] if isinstance(element.get('text'), str) else ''
    if kind == 'link':
        url, label = str(element.get('url') or ''), _said(element)
        return f'<{url}|{label}>' if label and label != url else f'<{url}>' if url else ''
    if kind == 'user':
        return f"<@{element.get('user_id')}>"
    if kind == 'channel':
        return f"<#{element.get('channel_id')}>"
    if kind == 'usergroup':
        return f"<!subteam^{element.get('usergroup_id')}>"
    if kind == 'broadcast':
        return f"<!{element.get('range') or 'here'}>"
    if kind == 'emoji':
        return f":{element.get('name')}:"
    return str(element.get('fallback') or '') if kind == 'date' else ''


def _rich(element, depth=0):
    kind, inner = element.get('type'), _dicts(element.get('elements'))
    if depth > DEPTH:
        return ''
    if kind == 'rich_text_list':
        return _lines('- ' + said for e in inner if (said := _rich(e, depth + 1)))
    if kind == 'rich_text':
        return _lines(_rich(e, depth + 1) for e in inner)
    said = ''.join(_inline(e) for e in inner).strip()
    return _quoted(said) if kind == 'rich_text_quote' else said


def _quoted(text):
    return '\n'.join('> ' + line for line in text.splitlines())


def _block(block):
    kind = block.get('type')
    if kind == 'rich_text':
        return _rich(block)
    if kind in ('section', 'header', 'markdown'):
        return _lines([_said(block.get('text')), *(_said(f) for f in _dicts(block.get('fields')))])
    if kind == 'context':
        return ' '.join(said for e in _dicts(block.get('elements')) if e.get('type') != 'image' and (said := _said(e)))
    if kind in ('image', 'video'):
        return _said(block.get('title')) or _said(block.get('alt_text'))
    return ''  # buttons, menus and lines say nothing


def _blocks(value):
    return _lines(_block(b) for b in _dicts(value))


def _files(value):
    names = [' '.join(str(f.get('name') or f.get('title') or 'file').split())[:200] for f in _dicts(value)]
    return '\n'.join('[file] ' + n for n in names[:FILES])


def _forward(attachment):
    """The message a forward passes on, as a quote with who wrote it."""
    messages = [m['message'] for m in _dicts(attachment.get('message_blocks')) if isinstance(m.get('message'), dict)]
    said = _lines([_said(attachment.get('text')) or _lines(_blocks(m.get('blocks')) for m in messages), _files(attachment.get('files'))])
    who, member = _said(attachment.get('author_name')), str(attachment.get('author_id') or '')
    if (not who or MEMBER.fullmatch(who)) and MEMBER.fullmatch(member or who):
        who = f'<@{member or who}>'
    said = said or _said(attachment.get('fallback'))
    return _quoted(f'{who}: {said}' if who and said else said)


def _attachment(attachment):
    if attachment.get('is_share') is True:
        return _forward(attachment)
    fields = [': '.join(p for p in (_said(f.get('title')), _said(f.get('value'))) if p) for f in _dicts(attachment.get('fields'))]
    return _lines([_said(attachment.get('pretext')), _said(attachment.get('author_name')), _said(attachment.get('title')),
                   _said(attachment.get('text')), *fields]) or _blocks(attachment.get('blocks')) or _said(attachment.get('fallback'))


def slack_body(message):
    """The message's text, with what it forwards under it; for one without text, what its blocks, attachments and
    files say. '' when nothing does."""
    text = message.get('text') if isinstance(message.get('text'), str) else ''
    attachments = _dicts(message.get('attachments'))
    if text.strip():
        return _lines([text, *(_forward(a) for a in attachments if a.get('is_share') is True)])
    return _lines([_blocks(message.get('blocks')), *(_attachment(a) for a in attachments), _files(message.get('files'))])
