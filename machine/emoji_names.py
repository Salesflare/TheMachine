"""The standard emojis by the names Slack has for them (":wave:", ":thumbsup:", ":wave::skin-tone-3:"), for what Slack only tells by name:
its reactions. What is kept stays as Slack said it, so one from before a name was known shows right too; each place that shows one asks here.
A workspace's own emojis aren't among them (machine/sources/slack_emoji.py): those stay ":name:", with their picture where there is one.

Kept here and never in the page, whose own short list is for what people type (EMOJI, dashboard/events-message-media.js). The list is made by
scripts/emoji_names.py. A leaf: it imports nothing of the app."""
import functools
import json
import re
from pathlib import Path

LAYER = 0  # a list of names and what they stand for

CODE = re.compile(r':?([^\s:]{1,100})(?:::skin-tone-([2-6])(?:-[2-6])?)?:?')
PEOPLE = re.compile('([\U0001f466-\U0001f469\U0001f9d1])\ufe0f?')
TONES = {str(n): chr(0x1F3F9 + n) for n in range(2, 7)}


@functools.cache
def names():
    return json.loads(Path(__file__).with_suffix('.json').read_text(encoding='utf-8'))


def emoji(code):
    """The emoji of a standard name, with or without its colons and in the skin tone it has, '' for any other."""
    found = CODE.fullmatch(str(code or ''))
    plain = names().get(found[1], '') if found else ''
    if not plain or not found[2]:
        return plain
    tone = TONES[found[2]]
    if len(PEOPLE.findall(plain)) > 1:  # two people: both
        return PEOPLE.sub(lambda m: m[1] + tone, plain)
    return plain[0] + tone + plain[1:].removeprefix('\ufe0f')


def shown(reaction):
    """A reaction as it is kept, as the emoji it is; a workspace's own stays ":name:"."""
    return (emoji(reaction) if str(reaction or '').startswith(':') else '') or reaction


def said(reaction):
    """The same in words for a model or a person: a workspace's own is its name."""
    return str(shown(reaction) or '').strip(':')


@functools.cache
def _codes():
    out = {}
    for name, plain in names().items():
        out.setdefault(plain.replace('\ufe0f', ''), name)
    return out


def code(shown_as):
    """Slack's name for an emoji ("wave::skin-tone-3"), '' when it has none."""
    bare = str(shown_as or '').replace('\ufe0f', '')
    tone = next((n for n, mark in TONES.items() if mark in bare), '') if bare not in TONES.values() else ''
    name = _codes().get(bare.replace(TONES[tone], '') if tone else bare, '')
    return name + (f'::skin-tone-{tone}' if name and tone else '')
