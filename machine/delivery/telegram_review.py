"""A draft shown whole in its to-do's Telegram message, with the Send that sends exactly that: what the OpenClaw plugin shows for the
same tap (sendReview in openclaw-plugin/index.ts), for the bot The Machine talks to itself (machine/app/telegram_taps.py)."""
import re

from i18n import t
from machine import kinds

LAYER = 3
KINDS = (*kinds.IN_TELEGRAM, 'email_demo', 'merge', 'finish')
LONGEST = 3200  # as Telegram counts; a longer one is read on the dashboard


def files(attachments):
    size = lambda n: f'{n} B' if n < 1024 else f'{n / 1024:.0f} KB' if n < 1048576 else f'{n / 1048576:.1f} MB'
    return ', '.join(f'{a["name"]} ({size(a["size"])})' for a in attachments)


def review(draft, root=''):
    """(its text, its buttons as rows of (label, what it does or an address)), or None for a kind that is read on the dashboard."""
    kind = draft['kind']
    if kind not in KINDS:
        return None
    confirm, address = f'confirm_{draft["revision"]}_r', f'{root}#send={{}}&revision={draft["revision"]}'
    edit = [(t('Edit'), address + '&edit=1')] if root else []
    cancel, attached = (t('Cancel'), 'back'), draft.get('attachments')
    sends = [[(t('Send now'), confirm), *edit, cancel]]
    waits = []
    if draft.get('delegate'):
        waits = [t('After sending, this to-do waits {} days for {}’s reply; it closes when they answer.', draft['wait_days'], draft['to_name']) if draft.get('to_name')
                 else t('After sending, this to-do waits {} days for a reply; it closes when they answer.', draft['wait_days'])]
    if kind == 'merge':
        lines = [t('Merge this fix into The Machine?'), '', draft['summary'], '', draft['stat'], '',
                 t('Merge now runs the tests again, then updates the running code and restarts The Machine.')]
        rows = [[(t('Merge now'), confirm), *([(t('See the diff'), address)] if root else []), cancel]]
    elif kind == 'finish':
        message, page = draft.get('message'), draft.get('url')
        lines = [draft['label'] + '?', *(([t('To: {}', draft['to_name'])] if draft.get('to_name') else []) + [draft['preview'], '', message] if message else ['', draft['preview']])]
        lines += ['', t('Attachments: {}', files(attached))] if attached else ['', t('Files: none')] if message else []
        lines += ['', page] if page else []
        lines += ['', t('Confirm does only this last step, checks that it went through and reports back.') if not message else
                  t('Confirm types exactly this text on the page, attaches the files above, submits it, checks that it went through and reports back.') if attached else
                  t('Confirm types exactly this text on the page, attaches no file, submits it, checks that it went through and reports back.')]
        rows = [[(t('Confirm'), confirm), *edit, cancel], *([[(t('Open page'), page)]] if page else [])]
    elif kind == 'linkedin':
        lines = [t('Send this LinkedIn message?'), t('To: {}', draft['to_name']), '', draft['body']]
        link = draft.get('profile_link') or ({'href': 'https://www.linkedin.com/in/' + draft['profile']} if re.fullmatch(r'[\w%-]+', draft.get('profile') or '') else None)
        rows = sends + ([[(link.get('handle') or t('LinkedIn profile'), link['href'])]] if link else [])
    elif kind == 'x':
        name = draft.get('to_name') or ''
        if draft.get('reply_to'):
            handle = '@' + draft['to_screen_name']
            lines = [t('Reply on X as @{}?', draft['handle']), t('To: {}', handle) + (f' ({name})' if name not in ('', handle) else ''),
                     *([f'“{draft["to_text"]}”'] if draft.get('to_text') else [])]
        else:
            lines = [t('Send this X message?'), t('As @{} to {}', draft['handle'], name)]
        lines, rows = [*lines, '', draft['body']], sends
    elif kind == 'whatsapp':
        lines = [t('Send this WhatsApp message?'), t('To: {}', draft['to_name']), *([t('Attachments: {}', files(attached))] if attached else []), *(['', draft['body']] if draft.get('body') else [])]
        rows = sends
    elif kind == 'slack':
        thread = draft.get('thread') or {}  # where it lands, as the dashboard's draft says it (todos-cards.js replyWhere)
        where = [t('In thread') if thread.get('dm') else t('In thread in #{}', thread.get('channel_name') or '')] if thread else []
        lines = [t('Send this Slack message?'), t('To: {}', draft['to_name']) + (f' ({draft["to_email"]})' if draft.get('to_email') else ''), *where, '', draft['body'], *([''] + waits if waits else [])]
        rows = sends
    else:
        demo, options = kind == 'email_demo', draft.get('to_options') or []
        lines = [t('Demo email preview · nothing will be sent') if demo else t('Who should get this email?') if options else t('Send this email?'),
                 t('From: {}', draft.get('from') or ''), t('To: {}', t('you choose below') if options else ', '.join(draft.get('to') or []))]
        lines += [f'{key.upper()}: {", ".join(draft[key])}' for key in ('cc', 'bcc') if draft.get(key)]
        lines += [t('Subject: {}', draft.get('subject') or ''), '', draft['body'], *(['', t('+ your signature')] if draft.get('signature') else []),
                  *(['', t('Attachments: {}', files(attached))] if attached else [])]
        lines += [t('Leaves your inbox for {} days after sending, or until a reply.', draft['snooze_days'])] if draft.get('snooze_days') else []
        lines += waits
        if options:  # no verified recipient: one Send per address found in the thread
            rows = [[(t('Send to {}', to)[:60], f'confirm_{draft["revision"]}_{number}')] for number, to in enumerate(options[:4])]
            rows.append([*([(t('Choose several'), address)] if options[1:] and root else []), *edit, cancel])
        else:
            rows = [[(t('Back'), 'back')]] if demo else sends
    return '\n'.join(str(line) for line in lines), rows


def fits(text):
    return len(text.encode('utf-16-le')) // 2 <= LONGEST
