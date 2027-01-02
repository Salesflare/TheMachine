"""The robot's stickers, and which ones an emoji gets back, by what it means: one that fits, never the same picture. Only ever an answer to an emoji or a
sticker of the owner's (machine/app/sticker_back.py), never in an ordinary message, a notice, a briefing or a to-do. An emoji that isn't
here goes to the chat as before. Chat keeps a sticker by its name, never its picture, so a name here stays."""
import random
import re

import i18n

LAYER = 0
PICK = 'chat_sticker_pick'  # the flag for these behind the + of Chat's message box (dashboard/main-chat-stickers.js)

PACK = 'TheMachineStickers'  # the robot's own pack in Telegram (t.me/addstickers/…), which the owner may have too
# name: (its picture in brand/, the emoji it stands for, all that get it)
STICKERS = {
    'love': ('sticker-love.webp', '❤️', '❤♥🧡💛💚💙💜🤎🖤🤍🩷🩵🩶💕💞💓💗💖💘💝💟❣😍🥰😘😻🤗🫶💋'),
    'laugh': ('laugh.webp', '😂', '😂🤣😆😄😁😃😀😅😹😸😜🤪😝😛'),
    'thumbs-up': ('sticker-thumbs-up.webp', '👍', '👍👌💯👏🤝'),
    'party': ('party.webp', '🎉', '🎉🎊🥳🎂🎈🍾🥂🍻🪩'),
    'sad': ('sad.webp', '😢', '😢😭🥺😞😔🙁☹😟😿💔'),
    'sleepy': ('sleepy.webp', '😴', '😴💤🥱😪🛌'),
    'thinking': ('thinking.webp', '🤔', '🤔🧐💭'),
    'idea': ('sticker-idea.webp', '💡', '💡'),
    'wave': ('wave.webp', '👋', '👋🙋'),
    'working': ('sticker-working.webp', '💻', '💻👷'),
    'unicorn': ('sticker-unicorn.webp', '🦄', '🦄'),
    'fixing': ('sticker-fixing.webp', '🔧', '🔧🛠⚙🔨🧰'),
    'done': ('sticker-done.webp', '✅', '✅☑✔🏁'),
    'question': ('sticker-question.webp', '❓', ''),  # one they type asks something: that goes to the chat
    'good-night': ('sticker-good-night.webp', '🌙', '🌙🌛🌜🌚🌝'),
    'oh-no': ('sticker-oh-no.webp', '😱', '😱😨😰😬🙈😳🤯💥'),
}
DONE = 'done'  # reads as "it is done": only ever for an emoji of theirs that says so (back), never picked otherwise
# What can come back for each, never itself
BACK = {'love': ('wave', 'party', 'unicorn'), 'laugh': ('love', 'party', 'unicorn'), 'thumbs-up': ('party', 'love', 'wave'), 'party': ('love', 'thumbs-up', 'wave', 'unicorn'), 'sad': ('love', 'wave'),
        'sleepy': ('good-night', 'wave', 'love'), 'thinking': ('idea', 'question', 'working'), 'idea': ('thumbs-up', 'party', 'love', 'unicorn'), 'wave': ('love', 'thumbs-up', 'unicorn'),
        'working': ('thumbs-up', 'fixing', 'love'), 'unicorn': ('love', 'party', 'laugh'), 'fixing': ('thumbs-up', 'working', 'love'), 'done': ('party', 'thumbs-up', 'love'),
        'question': ('thinking', 'idea', 'wave'), 'good-night': ('sleepy', 'love', 'wave'), 'oh-no': ('fixing', 'love', 'wave')}
ANY = ('love', 'laugh', 'thumbs-up', 'party', 'idea', 'wave', 'unicorn', 'fixing', 'oh-no')  # when they ask for one, whichever
ASKED = tuple(n for n in STICKERS if n != DONE)  # those the model can send when they ask for one
MEANS = {letter: name for name, (_, _, letters) in STICKERS.items() for letter in letters}
# What only dresses an emoji up: how it is drawn, a skin tone, who does it (a person at a laptop), a heart on fire
DRESS = re.compile('\u200d[🔥🩹♀♂]|[\ufe0f\u200d\U0001f3fb-\U0001f3ff👨👩🧑\\s]')
MOST = 40  # characters of a message that is only that


def meant(text):
    """The sticker for a message that is only an emoji, or a few that mean the same; else None."""
    text = str(text or '')
    means = {MEANS.get(letter) for letter in DRESS.sub('', text)} if len(text) <= MOST else ()
    return means.pop() if len(means) == 1 else None


def back(names, last=None, typed=False):
    """One for those they sent, the newest last: not the one that was sent last. typed: that one was an emoji, no picture."""
    fits = [n for n in BACK[names[-1]] if n != last]
    fits = [n for n in fits if n not in names] or fits
    return random.choice([*fits, DONE] if names[-1] == DONE and typed and last != DONE else fits)


def some(last=None):
    return random.choice([n for n in ANY if n != last])


def emoji(name):
    return STICKERS[name][1]


def shown(name):
    """{'file', 'name'} for the page: the picture, and what a screen reader says."""
    words = {'love': i18n.t('Heart'), 'laugh': i18n.t('Laugh'), 'thumbs-up': i18n.t('Thumbs up'), 'party': i18n.t('Party'), 'sad': i18n.t('Sad'), 'sleepy': i18n.t('Sleepy'),
             'thinking': i18n.t('Thinking'), 'idea': i18n.t('Idea'), 'wave': i18n.t('Waving hand'), 'working': i18n.t('Working'), 'unicorn': i18n.t('Unicorn'), 'fixing': i18n.t('Fixing it'),
             'done': i18n.t('Done'), 'question': i18n.t('Question'), 'good-night': i18n.t('Good night'), 'oh-no': i18n.t('Oh no')}
    return {'file': STICKERS[name][0], 'name': words[name]} if name in STICKERS else None
