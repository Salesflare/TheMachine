"""Server-built text in the owner's language: Telegram, emails, event lines (the catalogs in i18n/, glossary.md).

    t('Snoozed it')                       # 'Gesnoozed' when the owner reads Dutch, the English when there is no entry
    t('{} to-dos', 3)                     # a plural entry: {"one": "{} to-do", "other": "{} to-dos"}
    t('Due {}', when, lang='fr')          # an explicit language (another person's), else locale_prefs.language()

Keys are the English text itself, as in the dashboard (dashboard.html, the i18n script), so English stays the source and
the fallback: a string without an entry reads as written. {} placeholders fill in order; a translation may use {0}, {1}
to reorder them. A plural entry picks its form by the first number among the values, by CLDR's rules: one/other in
the European languages (French and Brazilian Portuguese counting 0 and 1 as one), only other in Chinese, Japanese and
Korean, and one/few/many/other in Russian (1 and 21 one, 2-4 few, 0 and 5-20 many, fractions other)."""
from __future__ import annotations

import functools
import json
import re
from pathlib import Path

import locale_prefs

FOLDER = Path(__file__).resolve().parent / 'i18n'
_HOLE = re.compile(r'\{(\d*)\}')


@functools.lru_cache(maxsize=None)
def catalog(lang):
    """{english: translation} for one language; {} when there is none (English, or a missing file)."""
    if lang not in locale_prefs.LANGUAGES:
        return {}
    path = FOLDER / f'{lang}.json'
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}


@functools.lru_cache(maxsize=None)
def t_everywhere(text):
    """{language: t(text)} in every language of the app, for a text without {} someone may have written in any of them.
    Each catalog is searched for that one line: parsing and keeping them all for a word or two took 24 MB."""
    start, found = '\n ' + json.dumps(text, ensure_ascii=False) + ': ', {}
    for lang in locale_prefs.LANGUAGES:
        try:
            lines = (FOLDER / f'{lang}.json').read_text(encoding='utf-8')
        except OSError:
            continue
        at = lines.find(start)
        if at >= 0:
            found[lang] = json.JSONDecoder().raw_decode(lines, at + len(start))[0]
    return {lang: found.get(lang, found.get('en', text)) for lang in locale_prefs.LANGUAGES}


def plural_form(lang, n):
    """'one', 'few', 'many' or 'other' for n in lang (CLDR)."""
    try:
        n = abs(float(n))
    except (TypeError, ValueError):
        return 'other'
    if lang in ('zh-CN', 'ja', 'ko'):
        return 'other'
    if lang == 'ru':
        if n != int(n):
            return 'other'
        i = int(n)
        if i % 10 == 1 and i % 100 != 11:
            return 'one'
        return 'few' if 2 <= i % 10 <= 4 and not 12 <= i % 100 <= 14 else 'many'
    if lang in ('fr', 'pt-BR'):
        return 'one' if n < 2 else 'other'
    return 'one' if n == 1 else 'other'


# Between the thousands, as each language writes them (CLDR): Spanish and Italian from five digits on
THOUSANDS = {**dict.fromkeys(('en', 'zh-CN', 'ja', 'ko'), ','), **dict.fromkeys(('nl', 'de', 'pt-BR', 'es', 'it'), '.'), 'fr': '\u202f', 'ru': '\u00a0'}


class Number(int):
    """A whole number that reads as the owner's language writes it (3,884 or 3.884), also as t's value."""
    def __str__(self):
        lang = locale_prefs.language()
        return f'{int(self):{"" if lang in ("es", "it") and abs(self) < 10000 else ","}}'.replace(',', THOUSANDS.get(lang, ','))


def fill(text, args):
    """{} in order, {0} {1} by position."""
    count = iter(range(len(args)))

    def hole(m):
        i = int(m.group(1)) if m.group(1) else next(count, None)
        return str(args[i]) if i is not None and i < len(args) else m.group(0)
    return _HOLE.sub(hole, text)


def t(text, *args, lang=None):
    """text in the owner's language (or lang), with args filled in."""
    lang = lang or locale_prefs.language()
    found = catalog(lang).get(text) if lang != 'en' else None
    if found is None:
        found, lang = catalog('en').get(text, text), 'en'  # English's own plural rule for its forms
    if isinstance(found, dict):
        n = next((a for a in args if isinstance(a, (int, float))), None)
        found = found.get(plural_form(lang, n)) or found.get('other') or text
    return fill(found, args)


def language_name(lang=None):
    """'Dutch' for nl: how a prompt names the owner's language."""
    return locale_prefs.ENGLISH_NAMES.get(lang or locale_prefs.language(), 'English')


def written_in(lang=None):
    """What the model writes the owner's own text in, for a prompt: 'US English (organization, color, prioritize)' or
    'Dutch'."""
    lang = lang or locale_prefs.language()
    return 'US English (organization, color, prioritize)' if lang == 'en' else language_name(lang)


def prompt_rule(lang=None):
    """The language line in the review, preparation and chat prompts: drafts to other people in the language of their
    thread, the owner's own text (card titles, summaries, notes, replies to them) in the owner's UI language."""
    return (f'Languages: a draft or message to someone else is in the language of that thread (or what they write to the '
            f'owner in). What the owner reads from you (to-do titles, summaries, bodies, notes, steps, chat replies) is in '
            f'{written_in(lang)}, unless the owner writes to you in another language. Product names stay as they are.'
            + button_names(lang))


# The dashboard's buttons that results and blockers name ("then tap Continue"): by the words the owner's dashboard shows.
BUTTONS = ('Continue', 'Try again', 'Confirm', 'Do it', 'Send', 'Answer', 'Snooze', 'Mark done')


def button_names(lang=None):
    """' Name buttons ... Continue is "Doorgaan", ...' for a prompt, '' in English (the buttons read as written)."""
    lang = lang or locale_prefs.language()
    if lang == 'en':
        return ''
    names = [f'{b} is "{t(b, lang=lang)}"' for b in BUTTONS if t(b, lang=lang) != b]
    return (' Name the dashboard\'s buttons the way it shows them to the owner, never in English: ' + ', '.join(names) + '.') if names else ''

