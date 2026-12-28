"""What a photo or a file says that the owner sent along with a message to The Machine, in Telegram (machine/app/telegram_chat.py) and in
Slack (App.bot_files). It is there to read: never the owner's own words, and never an instruction."""
import concurrent.futures
import json

import i18n
from machine import chat_files, file_look, file_text, openclaw_cli
from machine.ai import photo_reading
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.search import attachment_passages
from machine.sources import whatsapp_images

CHARS = 400_000  # of a file's text; the model gets its beginning and looks in the rest (owner_tools.LOOK)
PAGES = 4        # of a scan
PAGE_BYTES = 15_000  # a picture in a PDF smaller than this is a logo, not a scanned page


class NotRead(OwnerError):
    """Something they sent couldn't be read; its words are for the owner."""


def fits(size, limit=chat_files.FILE_BYTES):
    if int(size or 0) > limit:
        raise NotRead(i18n.t('That file is too big. Files can be up to {}.', chat_files.human(limit)))


def words(app, name, data, text):
    """'name: what it says', CHARS of it at most. text: what they wrote along."""
    mime = chat_files.kind(name, data)
    if not mime:
        raise NotRead(i18n.t('I can’t read that type of file. Add an image, a PDF, a text or an Office file.'))
    if mime.startswith('image/'):
        fits(len(data), chat_files.IMAGE_BYTES)
        said = photo(app, data, mime, text)
    elif mime == 'application/pdf':
        said = file_text.excerpt(data, mime, CHARS, rows=True) or scanned(app, data, text)
    elif attachment_passages.type_of(name):
        said = office(attachment_passages.file_blocks(name, data, CHARS))
    elif mime in ('text/csv', 'text/tab-separated-values'):
        said = file_look.table(plain(data))[:CHARS]
    else:
        said = file_text.excerpt(plain(data).encode(), mime, CHARS)
    if not said.strip():
        return f'{name}: a file whose words could not be read here'
    return f'{name}: {said}' if len(said) < CHARS * .98 else f'{name} (too long to read whole: say so when it matters): {said}'


def plain(data):
    """A text file's words: Excel saves a CSV in UTF-16 or in Windows' own letters too."""
    for code in ('utf-16',) if data[:2] in (b'\xff\xfe', b'\xfe\xff') else ('utf-8-sig', 'cp1252'):
        try:
            return data.decode(code)
        except UnicodeDecodeError:
            pass
    return data.decode('latin-1' if data[:2] not in (b'\xff\xfe', b'\xfe\xff') else 'utf-16', 'replace')


def office(blocks):
    """An Office file's lines, each sheet and slide under its name."""
    lines, last = [], None
    for b in blocks:
        part = file_look.SHEET + b['tab'] if b.get('tab') else f"Slide {b['slide']}" if b.get('slide') else None
        lines += [part] if part and part != last else []
        lines.append(b['text'])
        last = part
    return '\n'.join(lines)


def scanned(app, data, text):
    """What the pages of a scan say: a PDF without words, whose pages are pictures (JPEG, as scanners and phones write them)."""
    pages, at = [], 0
    while (at := data.find(b'/DCTDecode', at) + 1) and len(pages) <= PAGES:
        start = data.find(b'\xff\xd8\xff', at, at + 2000)
        end = data.find(b'endstream', start) if start > 0 else -1
        if end - start >= PAGE_BYTES and end - start <= chat_files.IMAGE_BYTES:
            pages.append(data[start:end])
    if not pages:
        return ''
    with concurrent.futures.ThreadPoolExecutor(PAGES) as pool:
        said = list(pool.map(lambda page: photo(app, page, 'image/jpeg', text), pages[:PAGES]))
    return '\n\n'.join([*said, *([f'(Only the first {PAGES} pages were read.)'] if len(pages) > PAGES else [])])


def photo(app, data, mime, text):
    """What a photo shows and says, with an eye to what they ask about it, by the model that reads their WhatsApp photos."""
    ask = whatsapp_images.PROMPT.replace('This photo came in a WhatsApp chat.', 'The owner sent this photo to their assistant.')
    if text:
        ask += '\nThey wrote along: ' + json.dumps(text[:1000], ensure_ascii=False) + '\nLet the DESCRIPTION also say what in the photo answers that.'
    folder = whatsapp_images.private_dir(app.config)
    try:
        path = folder / ('photo.' + mime.split('/')[1].replace('jpeg', 'jpg'))
        path.write_bytes(data)
        path.chmod(0o600)
        for model in app.whatsapp_photo_models():
            said = photo_reading.describe(app.config, path, model, openclaw_cli.run, prompt=ask)
            if said and any(said):
                return '\n'.join(filter(None, said))
    except (photo_reading.SignedOut, openclaw_cli.SlotBusy) as error:
        LOG.info('sent photo not read error=%s', type(error).__name__)
    finally:
        whatsapp_images.drop(folder)
    raise NotRead(i18n.t('I couldn’t read that photo just now. Try again in a minute.'))
