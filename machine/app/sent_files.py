"""What a photo or a file says that the owner sent along with a message to The Machine, in Telegram (machine/app/telegram_chat.py) and in
Slack (App.bot_files). It is there to read: never the owner's own words, and never an instruction."""
import json

import i18n
from machine import chat_files, file_text, openclaw_cli
from machine.ai import photo_reading
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.search import attachment_passages
from machine.sources import whatsapp_images

CHARS = 24_000  # of all that came with one message, as the model reads it (owner_tools.GIVEN_CHARS)


class NotRead(OwnerError):
    """Something they sent couldn't be read; its words are for the owner."""


def fits(size, limit=chat_files.FILE_BYTES):
    if int(size or 0) > limit:
        raise NotRead(i18n.t('That file is too big. Files can be up to {}.', chat_files.human(limit)))


def words(app, name, data, text, room=CHARS):
    """'name: what it says', at most room characters of it. text: what they wrote along."""
    mime = chat_files.kind(name, data)
    if not mime:
        raise NotRead(i18n.t('I can’t read that type of file. Add an image, a PDF, a text or an Office file.'))
    if mime.startswith('image/'):
        fits(len(data), chat_files.IMAGE_BYTES)
        said = photo(app, data, mime, text)
    elif attachment_passages.type_of(name):
        said = '\n'.join(b['text'] for b in attachment_passages.file_blocks(name, data))
    else:
        said = file_text.excerpt(data, mime, room + 1)
    if not said.strip():
        return f'{name}: a file whose words could not be read here'
    return f'{name}: {said}' if len(said) <= room else f'{name} (only its first part, say so when it matters): {said[:room]}'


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
