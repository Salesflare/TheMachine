"""The robot's stickers, and which emoji gets which one back, by what it means: a heart for a heart. Only ever an answer to an emoji or a
sticker of the owner's (machine/app/sticker_back.py), never in an ordinary message, a notice, a briefing or a to-do. An emoji that isn't
here goes to the chat as before. Chat keeps a sticker by its name, never its picture, so a name here stays."""
import re

import i18n

LAYER = 0
PICK = 'chat_sticker_pick'  # the flag for these behind the + of Chat's message box (dashboard/main-chat-stickers.js)

PACK = 'TheMachineStickers'  # the robot's own pack in Telegram (t.me/addstickers/…), which the owner may have too
# name: (its picture in brand/, the emoji it stands for, all that get it)
STICKERS = {
    'love': ('sticker-love.webp', '❤️', '❤♥🧡💛💚💙💜🤎🖤🤍🩷🩵🩶💕💞💓💗💖💘💝💟❣😍🥰😘😻🤗🫶💋'),
    'laugh': ('laugh.webp', '😂', '😂🤣😆😄😁😃😀😅😹😸😜🤪😝😛'),
    'thumbs-up': ('sticker-thumbs-up.webp', '👍', '👍👌✅💯👏🤝'),
    'party': ('party.webp', '🎉', '🎉🎊🥳🎂🎈🍾🥂🍻🪩'),
    'sad': ('sad.webp', '😢', '😢😭🥺😞😔🙁☹😟😿💔'),
    'sleepy': ('sleepy.webp', '😴', '😴💤🥱😪🛌'),
    'thinking': ('thinking.webp', '🤔', '🤔🧐💭'),
    'idea': ('sticker-idea.webp', '💡', '💡'),
    'wave': ('wave.webp', '👋', '👋🙋'),
    'working': ('sticker-working.webp', '💻', '💻🔧🛠⚙🔨🧰👷'),
    'unicorn': ('sticker-unicorn.webp', '🦄', '🦄'),
}
# What comes back where the same one would sound odd; else the same
BACK = {'sad': 'love', 'thinking': 'idea', 'idea': 'thumbs-up', 'working': 'thumbs-up'}
MEANS = {letter: name for name, (_, _, letters) in STICKERS.items() for letter in letters}
# What only dresses an emoji up: how it is drawn, a skin tone, who does it (a person at a laptop), a heart on fire
DRESS = re.compile('\u200d[🔥🩹♀♂]|[\ufe0f\u200d\U0001f3fb-\U0001f3ff👨👩🧑\\s]')
MOST = 40  # characters of a message that is only that


def meant(text):
    """The sticker for a message that is only an emoji, or a few that mean the same; else None."""
    text = str(text or '')
    means = {MEANS.get(letter) for letter in DRESS.sub('', text)} if len(text) <= MOST else ()
    return means.pop() if len(means) == 1 else None


def back(name):
    return BACK.get(name, name)


def emoji(name):
    return STICKERS[name][1]


def shown(name):
    """{'file', 'name'} for the page: the picture, and what a screen reader says."""
    words = {'love': i18n.t('Heart'), 'laugh': i18n.t('Laugh'), 'thumbs-up': i18n.t('Thumbs up'), 'party': i18n.t('Party'), 'sad': i18n.t('Sad'), 'sleepy': i18n.t('Sleepy'),
             'thinking': i18n.t('Thinking'), 'idea': i18n.t('Idea'), 'wave': i18n.t('Waving hand'), 'working': i18n.t('Working'), 'unicorn': i18n.t('Unicorn')}
    return {'file': STICKERS[name][0], 'name': words[name]} if name in STICKERS else None
