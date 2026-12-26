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

from machine import locale_prefs

LAYER = 0  # the app's words in the owner's language (a leaf)

FOLDER = Path(__file__).resolve().parents[1] / 'i18n'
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


def prompt_rule(lang=None, reply=None):
    """The language line in the review, preparation and chat prompts: drafts to other people in the language of their
    thread, the owner's own text (card titles, summaries, notes, replies to them) in the owner's UI language. reply: the
    language they write to the assistant in ('Dutch'), when that is told for sure and is another one: its answer is in that."""
    lang = lang or locale_prefs.language()
    return (f'Languages: a draft or message to someone else is in the language of that thread (or what they write to the '
            f'owner in). What the owner reads from you (to-do titles, summaries, bodies, notes, steps'
            + (f') is in {written_in(lang)}, and your answer to them in the chat (reply, questions) in {reply}, the language they write to you in.'
               if other_language(reply, lang) else f', chat replies) is in {written_in(lang)}, unless the owner writes to you in another language.')
            + ' Product names stay as they are.'
            + button_names(lang))


# The last line of a to-do's run, in the owner's own language: said once in English far above, the smallest models follow the
# language of what they read last instead (2026-12: 6 of 10 results in English on a Dutch dashboard).
LAST_LINE = {
    'en': 'Write everything the owner reads (result, title, also a new one, steps, button labels, questions, answer in the chat) in US English{}.',
    'nl': 'Schrijf alles wat de eigenaar leest (resultaat, titel, ook een nieuwe, stappen, knopteksten, vragen, antwoord in de chat) in het Nederlands{}.',
    'fr': 'Écris tout ce que lit le propriétaire (résultat, titre, même nouveau, étapes, textes des boutons, questions, réponse dans le chat) en français{}.',
    'de': 'Schreibe alles, was der Besitzer liest (Ergebnis, Titel, auch ein neuer, Schritte, Schaltflächen, Fragen, Antwort im Chat), auf Deutsch{}.',
    'es': 'Escribe todo lo que lee el propietario (resultado, título, también uno nuevo, pasos, textos de los botones, preguntas, respuesta en el chat) en español{}.',
    'it': 'Scrivi tutto ciò che legge il proprietario (risultato, titolo, anche uno nuovo, passaggi, testi dei pulsanti, domande, risposta nella chat) in italiano{}.',
    'pt-BR': 'Escreva tudo o que o proprietário lê (resultado, título, também um novo, etapas, textos dos botões, perguntas, resposta no chat) em português do Brasil{}.',
    'zh-CN': '所有者看到的所有内容（结果、标题（包括新标题）、步骤、按钮文字、问题、聊天中的回复）都用简体中文书写{}。',
    'ja': '所有者が読むもの（結果、タイトル（新しいものも）、手順、ボタンの文字、質問、チャットでの返信）はすべて日本語で書いてください{}。',
    'ko': '소유자가 읽는 모든 내용(결과, 제목(새 제목도), 단계, 버튼 글자, 질문, 채팅 답변)은 한국어로 쓰세요{}.',
    'ru': 'Всё, что читает владелец (результат, заголовок, в том числе новый, шаги, надписи на кнопках, вопросы, ответ в чате), пиши по-русски{}.',
}
# Only where the owner wrote something themselves: it says what `prompt_rule` says about that
UNLESS = {
    'en': ', unless the owner writes to you in another language', 'nl': ', tenzij de eigenaar je in een andere taal schrijft',
    'fr': ', sauf si le propriétaire t’écrit dans une autre langue', 'de': ', außer der Besitzer schreibt dir in einer anderen Sprache',
    'es': ', salvo que el propietario te escriba en otro idioma', 'it': ', a meno che il proprietario non ti scriva in un’altra lingua',
    'pt-BR': ', a menos que o proprietário escreva para você em outro idioma', 'zh-CN': '，除非所有者用其他语言给你写信',
    'ja': '（所有者が別の言語で書いてきた場合を除く）', 'ko': '(소유자가 다른 언어로 쓴 경우는 제외)', 'ru': ', если только владелец не пишет тебе на другом языке',
}

# Said last of all when the owner writes in another language than the dashboard's, in the one they write in
ONLY_REPLY = {
    'English': 'Only your answer to the owner in the chat (reply, questions) is in English, the language they write to you in.',
    'Dutch': 'Alleen je antwoord aan de eigenaar in de chat (reply, questions) is in het Nederlands, de taal waarin die jou schrijft.',
    'French': 'Seule ta réponse au propriétaire dans le chat (reply, questions) est en français, la langue dans laquelle il t’écrit.',
    'German': 'Nur deine Antwort an den Besitzer im Chat (reply, questions) ist auf Deutsch, in der Sprache, in der er dir schreibt.',
    'Spanish': 'Solo tu respuesta al propietario en el chat (reply, questions) va en español, el idioma en que te escribe.',
    'Italian': 'Solo la tua risposta al proprietario nella chat (reply, questions) è in italiano, la lingua in cui ti scrive.',
    'Portuguese': 'Só a sua resposta ao proprietário no chat (reply, questions) é em português, o idioma em que ele escreve para você.',
    'Chinese': '只有你在聊天中给所有者的回复（reply、questions）用中文，也就是对方给你写信所用的语言。',
    'Japanese': 'チャットでの所有者への返信（reply、questions）だけは、所有者が書いてきた言語である日本語で書いてください。',
    'Korean': '채팅에서 소유자에게 하는 답변(reply, questions)만 소유자가 쓰는 언어인 한국어로 쓰세요.',
    'Russian': 'Только ответ владельцу в чате (reply, questions) пиши по-русски: на этом языке он тебе пишет.',
}


def other_language(reply, lang=None):
    """Whether the language the owner writes in ('Dutch') is another one than the dashboard's."""
    return bool(reply) and reply != language_name(lang).rpartition(' ')[2]  # 'Portuguese' for a Brazilian one


def last_line(noted=False, theirs=None, lang=None, reply=None):
    """The language rules once more, short, for the very end of a run's message: the owner's own text in their language, said in it. theirs:
    the language a draft of this to-do is in ('English'), when that is sure (machine/app/draft_language.py). reply: as in prompt_rule."""
    lang = lang or locale_prefs.language()
    lang = lang if lang in LAST_LINE else 'en'
    draft = f"The messages of this to-do are in {theirs}, so a draft that answers them is in {theirs} too, also when the notes on how the owner writes describe messages in another language.\n" if theirs else ''
    if other_language(reply, lang):
        only = ONLY_REPLY.get(reply) or f'Only your answer to the owner in the chat (reply, questions) is in {reply}, the language they write to you in.'
        return '\n\n' + draft + LAST_LINE[lang].format('') + '\n' + only
    return '\n\n' + draft + LAST_LINE[lang].format(UNLESS[lang] if noted else '')


# The dashboard's buttons that results and blockers name ("then tap Continue"): by the words the owner's dashboard shows.
BUTTONS = ('Continue', 'Try again', 'Confirm', 'Do it', 'Send', 'Answer', 'Snooze', 'Mark done')


def button_names(lang=None):
    """' Name buttons ... Continue is "Doorgaan", ...' for a prompt, '' in English (the buttons read as written)."""
    lang = lang or locale_prefs.language()
    if lang == 'en':
        return ''
    names = [f'{b} is "{t(b, lang=lang)}"' for b in BUTTONS if t(b, lang=lang) != b]
    return (' Name the dashboard\'s buttons the way it shows them to the owner, never in English: ' + ', '.join(names) + '.') if names else ''

