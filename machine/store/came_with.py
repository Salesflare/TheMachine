"""What files a message came with, in a few words, for a model that reads the message and doesn't see them: "here is the new one" says nothing
without "new date.pdf". The one function for it in every look of proactive work (what follows from a change, the look back). Plain code: no
model, no database, so it can run on thousands of rows.

note(kind, metadata): 'document "Contract v2.pdf", photo, and 2 more', or '' for none. kind: of the event. metadata: as the app reads it, so already
opened where the database is sealed. Names come from whoever sent the message: the caller hands the note on as data (prompts.result_check.data).
Slack and Teams write "[file] name" in the message itself, so nothing is added there."""
from __future__ import annotations

import re

from machine.store import message_view

MOST, NAME = 3, 60
TYPES = {'image': 'photo', 'video': 'video', 'audio': 'voice message'}
ENDS = {**dict.fromkeys(('jpg', 'jpeg', 'png', 'heic', 'heif', 'webp', 'gif'), 'photo'), **dict.fromkeys(('mp4', 'mov', 'avi', 'mkv', 'webm'), 'video'),
        **dict.fromkeys(('mp3', 'm4a', 'ogg', 'opus', 'wav', 'aac', 'caf', 'amr'), 'voice message')}
MEDIA = {'photo': 'photo', 'video': 'video', 'audio': 'voice message', 'voice': 'voice message', 'file': 'document'}
NOTHING = {'other', 'reaction', 'sticker'}  # other: mostly Telegram's link previews
# A name a camera, a scanner or a program made up: "IMG_2231", "image0", "Scan_20261201", "PXL_20261201_101112", "9f86d081884c7d65"
MADE_UP = re.compile(r'(?:img|image|photo|picture|dsc[fn]?|pxl|mvimg|screenshot|scan|document|doc|file|video|vid|mov|audio|ptt|aud|untitled|attachment|noname|whatsapp (?:image|video|audio|document))?'
                     r'[\s_()-]{0,20}(?:\d[\d\s_.,:()-]{0,60}(?:at[\s\d._:()-]{0,30})?)?|(?=[0-9a-f-]{0,80}\d)[0-9a-f-]{12,80}', re.I)


def _clean(value):
    return ' '.join(re.sub(r'[\x00-\x1f\x7f-\x9f\u2028-\u202e\u2066-\u2069]', ' ', str(value or '')).replace('"', "'").split())


def _named(what, name):
    name = _clean(name)
    if not name or MADE_UP.fullmatch(name.rpartition('.')[0] or name):
        return what
    return f'{what} "{name if len(name) <= NAME else name[:NAME - 1].rstrip() + "…"}"'


def _what(a):
    mime = str(a.get('type') or a.get('mime') or a.get('mimeType') or '').split('/')[0].lower()
    return TYPES.get(mime) or (ENDS.get(str(a.get('name') or '').rpartition('.')[2].lower()) if mime in ('', 'application') else None) or 'document'


def note(kind, metadata):
    m = metadata if isinstance(metadata, dict) else {}
    given = [a for a in m.get('attachments') if isinstance(a, dict)] if isinstance(m.get('attachments'), list) else []
    if kind == 'linkedin.message':
        found = [_named({'file': 'document', 'post': 'shared post', 'profile': 'shared profile', 'forwarded': 'forwarded message', 'voice': 'voice message'}.get(a.get('kind'), str(a['kind'])), a.get('name'))
                 for a in given if a.get('kind') in ('file', 'photo', 'video', 'voice', 'post', 'profile', 'forwarded')]
    else:
        found = [_named(_what(a), a.get('name') or a.get('title')) for a in given if a.get('name') or a.get('title') or a.get('type') or a.get('mime')]
    sent = _clean(m.get('media_type')).lower().replace('_', ' ')
    if not found and sent and sent not in NOTHING:  # a chat that keeps no names
        found = ['contact'] if sent in ('contact', 'contacts', 'vcard') else [MEDIA[message_view.MEDIA.get(sent, 'file')]] if message_view.MEDIA.get(sent) != 'sticker' else []
    more = len(found) - MOST
    return ', '.join(found[:MOST]) + (f', and {more} more' if more > 0 else '')
