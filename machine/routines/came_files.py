"""The files that came with a message, by name and kind, for a question to a model: "here it is" says nothing without them. Names are data."""
import re

FILES, NAME = 3, 60  # shown of one message; characters of a name
KINDS = {'photo': 'jpg jpeg png heic heif webp gif tif tiff bmp', 'spreadsheet': 'xls xlsx xlsm ods csv tsv numbers', 'voice': 'ogg opus m4a mp3 wav aac amr', 'video': 'mp4 mov webm avi mkv',
         'slides': 'ppt pptx odp key', 'document': 'pdf doc docx odt rtf txt md pages'}
MEDIA = {'image': 'photo', 'photo': 'photo', 'sticker': 'photo', 'gif': 'photo', 'audio': 'voice', 'voice': 'voice', 'ptt': 'voice', 'video': 'video', 'document': 'document', 'file': 'file'}


def kind_of(name):
    ending = name.rpartition('.')[2].casefold() if '.' in name else ''
    return next((kind for kind, endings in KINDS.items() if ending in endings.split()), 'file')


def names(meta):
    """Without the pictures of a mail's signature and a calendar's invitation."""
    found = [str(a.get('filename') or a.get('name') or '').strip() for a in meta.get('attachments') or () if isinstance(a, dict)]
    return [n[:120] for n in found if n and not re.match(r'(image\d*\.\w+|.*\.ics)$', n, re.I)][:20]


def told(meta):
    """'"Quote 12.pdf" (document), 2 more', 'a photo' for one without a name, or ''."""
    clean = [' '.join(re.sub(r'["\x00-\x1f]', ' ', n).split()) for n in names(meta)]
    shown = [f'"{n if len(n) <= NAME else n[:NAME - 9].rstrip() + "…" + n[-8:]}" ({kind_of(n)})' for n in clean[:FILES]]
    media = MEDIA.get(str(meta.get('media_type') or ('image' if meta.get('photo') else 'voice' if meta.get('voice') else '')).casefold())
    if not clean and media:
        return f'a {media}'
    return ', '.join(shown) + (f', {len(clean) - FILES} more' if len(clean) > FILES else '')
