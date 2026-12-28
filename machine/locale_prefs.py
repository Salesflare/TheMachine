"""Language and region: how dates and times read on the dashboard, in cards, Telegram, the digest and Fleet messages
(Settings, General).

`locale` in config.json is a language-REGION tag like en-US, en-GB or nl-BE: the region sets the date order (Oct 24 or
24 Oct) and the default clock. `language` is the UI language (LANGUAGES, the catalogs in i18n/): what the dashboard,
Telegram, emails and the model's own notes read in. Without one, a non-English language in `locale` (from signup) counts,
else English; the dashboard's first load sets it from the browser's languages (Accept-Language), once. `clock` is '12h' or '24h' when the owner overrides the region's. A hosted Machine gets its first
`locale` from signup (ASSISTANT_LOCALE at install). A Machine without one (self-hosted) gets it the same way from the
dashboard's first load (guess: the country of the browser's time zone, else its language's region), and keeps US
dates and a 24-hour clock until then.

`todo_scope` is the To-dos filter (all, work or personal), kept here with the language so every device of the owner
shows the same list; None until it is first set (a dashboard then brings the one its browser kept, once).

The dashboard gets view() and formats with the same rules (dashboard.html, applyLocale)."""
from __future__ import annotations

import datetime as dt
import functools
import re
import unicodedata
import zoneinfo
from pathlib import Path

LAYER = 0  # language and region, from the config (a leaf)

# Every language the app speaks, one row each (i18n/<code>.json holds its strings): its name in itself (the language
# picker), its name in English (what a prompt calls it), and the language as speech knows it, an ISO 639-1 code and its
# English name (voice input and Talk), and the BCP-47 tag the browser's own speech recognition hears it by (voice input;
# None leaves the language out of voice input's languages, mic_languages()). The one table: the modules that name a
# language read it from here.
LANGUAGE_TABLE = {
    'en': ('English', 'English', 'en', 'English', 'en-US'),
    'nl': ('Nederlands', 'Dutch', 'nl', 'Dutch', 'nl-NL'),
    'fr': ('Français', 'French', 'fr', 'French', 'fr-FR'),
    'de': ('Deutsch', 'German', 'de', 'German', 'de-DE'),
    'es': ('Español', 'Spanish', 'es', 'Spanish', 'es-ES'),
    'it': ('Italiano', 'Italian', 'it', 'Italian', 'it-IT'),
    'pt-BR': ('Português (Brasil)', 'Brazilian Portuguese', 'pt', 'Portuguese', 'pt-BR'),
    'zh-CN': ('简体中文', 'Simplified Chinese', 'zh', 'Chinese', 'zh-CN'),
    'ja': ('日本語', 'Japanese', 'ja', 'Japanese', 'ja-JP'),
    'ko': ('한국어', 'Korean', 'ko', 'Korean', 'ko-KR'),
    'ru': ('Русский', 'Russian', 'ru', 'Russian', 'ru-RU'),
}
LANGUAGES = {code: row[0] for code, row in LANGUAGE_TABLE.items()}
ENGLISH_NAMES = {code: row[1] for code, row in LANGUAGE_TABLE.items()}  # 'Dutch' for nl
SPOKEN_NAMES = {row[2]: row[3] for row in LANGUAGE_TABLE.values()}  # 'Chinese' for zh


def _script(name):
    """0 for a name in Latin letters, 1 in Cyrillic, 2 in another script."""
    first = unicodedata.name(name[:1], '') if name else ''
    return 0 if first.startswith('LATIN') else 1 if first.startswith('CYRILLIC') else 2


def _folded(name):
    """'espanol' from 'Español': a name as A to Z sorts it."""
    return ''.join(c for c in unicodedata.normalize('NFD', name.casefold()) if not unicodedata.combining(c))


def mic_languages():
    """Voice input's languages (Settings, General, Voice input; the browser's own speech recognition; Whisper), from
    LANGUAGE_TABLE: [spoken code, name in itself, BCP-47 tag] for each spoken language with a tag. The name is the
    picker's without its region ('Português' for 'Português (Brasil)'). Names in Latin letters come first, A to Z, then
    Cyrillic ones, then the rest in the table's order."""
    rows, seen = [], set()
    for index, (name, _, spoken, _, tag) in enumerate(LANGUAGE_TABLE.values()):
        if tag and spoken not in seen:
            seen.add(spoken)
            rows.append((index, [spoken, name.split(' (')[0], tag]))
    key = lambda r: (_script(r[1][1]), _folded(r[1][1]) if _script(r[1][1]) < 2 else '', r[0])
    return [row for _, row in sorted(rows, key=key)]
# A browser language without its own catalog that reads one of these for now: Portuguese from Portugal reads Brazilian,
# any Chinese (zh-TW, zh-HK, zh-Hant) reads Simplified Chinese.
NEAREST = {'pt': 'pt-BR', 'zh': 'zh-CN'}
_CODES = {code.lower(): code for code in LANGUAGES}
_BASES = {code.split('-')[0] for code in LANGUAGES}
DEFAULT_REGION = 'US'  # dates without a locale
CLOCKS = ('auto', '12h', '24h')
SCOPES = ('all', 'work', 'personal')  # the To-dos filter
# Regions whose people mostly read a 12-hour clock (CLDR's preferred hour cycle "h"); the rest read 24-hour.
H12 = frozenset('US CA AU NZ IN PK BD PH MY SG HK TW KR EG SA AE JO KW QA BH OM IQ SY LB YE LY SD CO VE SV HN NI GT DO '
                'PR GU AS VI MP UM'.split())
# Regions that put the month first (Oct 24); the rest read the day first (24 Oct).
MONTH_FIRST = frozenset('US CA PH PR GU AS VI MP UM FM MH PW'.split())

_current = {'locale': None, 'clock': 'auto', 'language': None, 'todo_scope': None}


def normalize(value):
    """'en-BE' from 'en-BE' or 'en_be', 'nl-BE' from 'nl-be', 'en-TR' from 'tr-TR' (a language there is no catalog for),
    '' for no setting, None when it isn't a tag."""
    text = str(value or '').strip().replace('_', '-')
    if not text:
        return ''
    found = re.fullmatch(r'([A-Za-z]{2,3})-([A-Za-z]{2})', text)
    if not found:
        return None
    language = found.group(1).lower()
    return (language if language in _BASES else 'en') + '-' + found.group(2).upper()


def region(locale):
    """'BE' for en-BE; '' without a locale."""
    tag = normalize(locale)
    return tag.split('-')[1] if tag else ''


def hour12(locale, clock='auto'):
    """True when times read 2:00 PM: the owner's choice, else the region's; a Machine without a locale stays 24-hour."""
    if clock in ('12h', '24h'):
        return clock == '12h'
    return region(locale) in H12


def code(value):
    """The catalog code for a language setting: 'pt-BR' from 'pt-br' or 'pt_BR', 'it' from 'IT'; None for another."""
    return _CODES.get(str(value or '').strip().lower().replace('_', '-'))


def language():
    """The owner's UI language now ('en' until configured)."""
    return _current['language'] or 'en'


def language_of(config):
    """The UI language: the owner's choice, else a non-English language from the locale (signup), else English."""
    chosen = code((config or {}).get('language'))
    if chosen:
        return chosen
    tag = normalize((config or {}).get('locale'))
    return pick_language([tag]) if tag else 'en'


def date_locale(locale, language='en'):
    """The Intl locale the dashboard formats dates with: in English US order (Sat, Oct 24) or day first (Sat 24 Oct),
    in another language that language as the region writes it (nl-BE: za 24 okt.)."""
    if language and '-' in language:
        return language  # its own region's way (pt-BR), wherever the owner is
    if language and language != 'en':
        return f'{language}-{region(locale) or {"nl": "NL", "fr": "FR", "de": "DE", "es": "ES", "it": "IT", "ja": "JP", "ko": "KR", "ru": "RU"}.get(language, "US")}'
    return 'en-US' if (region(locale) or DEFAULT_REGION) in MONTH_FIRST else 'en-GB'


def pick_language(wanted):
    """The first UI language in a browser's list (navigator.languages, or an Accept-Language header): 'nl' from
    'nl-BE,nl;q=0.9,en;q=0.8', 'en' when none has a catalog."""
    if isinstance(wanted, str):
        ranked = []
        for i, part in enumerate(wanted.split(',')[:20]):
            tag, _, q = part.strip().partition(';q=')
            try:
                weight = float(q) if q else 1.0
            except ValueError:
                weight = 0.0
            ranked.append((-weight, i, tag.strip()))
        wanted = [tag for _, _, tag in sorted(ranked)]
    for tag in list(wanted or [])[:20]:
        tag = str(tag or '').strip().lower().replace('_', '-')
        base = tag.split('-')[0]
        found = _CODES.get(tag) or _CODES.get(base) or NEAREST.get(base)
        if found:
            return found
    return 'en'


def configure(config):
    """Use the owner's setting from config.json; a bad value is ignored (the defaults stand)."""
    tag = normalize((config or {}).get('locale'))
    clock = (config or {}).get('clock')
    scope = (config or {}).get('todo_scope')
    _current.update(locale=tag or None, clock=clock if clock in CLOCKS else 'auto', language=language_of(config),
                    chosen=code((config or {}).get('language')) is not None, todo_scope=scope if scope in SCOPES else None)


def view(config=None):
    """What Settings shows and the dashboard formats with."""
    if config is not None:
        tag, clock = normalize(config.get('locale')) or None, config.get('clock') if config.get('clock') in CLOCKS else 'auto'
        language, chosen = language_of(config), code(config.get('language')) is not None
        scope = config.get('todo_scope') if config.get('todo_scope') in SCOPES else None
    else:
        tag, clock, language, chosen = _current['locale'], _current['clock'], _current['language'] or 'en', _current.get('chosen', False)
        scope = _current.get('todo_scope')
    return {'locale': tag, 'region': region(tag), 'language': language, 'language_set': chosen, 'clock': clock, 'todo_scope': scope,
            'hour12': hour12(tag, clock), 'auto_hour12': hour12(tag), 'date_locale': date_locale(tag, language), 'languages': LANGUAGES}


@functools.lru_cache(maxsize=1)
def zone_countries():
    """{'Europe/Brussels': 'BE', ...} from the system's zone.tab (as the control plane does at signup)."""
    text = ''
    for folder in zoneinfo.TZPATH:
        path = Path(folder) / 'zone.tab'
        if path.exists():
            text = path.read_text(encoding='utf-8', errors='replace')
            break
    else:
        try:
            import importlib.resources
            text = (importlib.resources.files('tzdata') / 'zoneinfo' / 'zone.tab').read_text(encoding='utf-8')
        except Exception:  # noqa: BLE001 - no tz database: the language's region alone
            return {}
    out = {}
    for line in text.splitlines():
        parts = line.split('\t')
        if len(parts) >= 3 and not line.startswith('#') and re.fullmatch(r'[A-Z]{2}', parts[0]):
            out[parts[2].strip()] = parts[0]
    return out


def guess(zone, language=''):
    """'en-BE' from a browser's time zone (Europe/Brussels), else the region of its language (en-GB); None when neither
    says (UTC and a bare 'en')."""
    country = zone_countries().get(str(zone or '').strip(), '')
    if not country:
        found = re.fullmatch(r'[A-Za-z]{2,3}[-_]([A-Za-z]{2})', str(language or '').strip()[:20])
        country = found.group(1).upper() if found else ''
    return 'en-' + country if country else None


def settings(changes):
    """{'language', 'locale', 'clock', 'todo_scope'} from the dashboard, checked; a ValueError says what is wrong."""
    out = {}
    if 'language' in changes:
        if not code(changes.get('language')):
            raise ValueError('Pick a language: ' + ', '.join(LANGUAGES))
        out['language'] = code(changes['language'])
    if 'locale' in changes:
        tag = normalize(changes.get('locale'))
        if not tag:
            raise ValueError('Pick a region, like en-US or en-GB')
        out['locale'] = tag
    if 'clock' in changes:
        if changes.get('clock') not in CLOCKS:
            raise ValueError('The time format is auto, 12h or 24h')
        out['clock'] = changes['clock']
    if 'todo_scope' in changes:
        if changes.get('todo_scope') not in SCOPES:
            raise ValueError('Show all, work or personal to-dos')
        out['todo_scope'] = changes['todo_scope']
    if not out:
        raise ValueError('Nothing to change')
    return out


def is_h12():
    return hour12(_current['locale'], _current['clock'])


def clock_text(moment, seconds=False):
    """'2:05 PM' or '14:05' (with seconds: '2:05:09 PM', '14:05:09'), as the owner reads times."""
    if is_h12():
        hour = moment.hour % 12 or 12
        return f'{hour}:{moment:%M}' + (f':{moment:%S}' if seconds else '') + (' AM' if moment.hour < 12 else ' PM')
    return moment.strftime('%H:%M:%S' if seconds else '%H:%M')


# Short day and month names in the other UI languages (English uses strftime's, in the C locale)
NAMES = {
    'nl': ('ma di wo do vr za zo'.split(), 'jan feb mrt apr mei jun jul aug sep okt nov dec'.split()),
    'fr': ('lun. mar. mer. jeu. ven. sam. dim.'.split(), 'janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.'.split()),
    'de': ('Mo. Di. Mi. Do. Fr. Sa. So.'.split(), 'Jan. Feb. März Apr. Mai Juni Juli Aug. Sep. Okt. Nov. Dez.'.split()),
    'es': ('lun mar mié jue vie sáb dom'.split(), 'ene feb mar abr may jun jul ago sept oct nov dic'.split()),
    'it': ('lun mar mer gio ven sab dom'.split(), 'gen feb mar apr mag giu lug ago set ott nov dic'.split()),
    'pt-BR': ('seg. ter. qua. qui. sex. sáb. dom.'.split(), 'jan. fev. mar. abr. mai. jun. jul. ago. set. out. nov. dez.'.split()),
    'zh-CN': ('周一 周二 周三 周四 周五 周六 周日'.split(), [f'{m}月' for m in range(1, 13)]),
    'ja': ('月 火 水 木 金 土 日'.split(), [f'{m}月' for m in range(1, 13)]),
    'ko': ('월 화 수 목 금 토 일'.split(), [f'{m}월' for m in range(1, 13)]),
    'ru': ('пн вт ср чт пт сб вс'.split(), 'янв. февр. мар. апр. мая июн. июл. авг. сент. окт. нояб. дек.'.split()),
}
AT = {'en': ' at ', 'nl': ' om ', 'fr': ' à ', 'de': ' um ', 'es': ' a las ', 'it': ' alle ', 'pt-BR': ' às ',
      'zh-CN': ' ', 'ja': ' ', 'ko': ' ', 'ru': ' в '}


def weekday_name(moment):
    """'Sat', 'za', 'sam.': the short weekday in the owner's language."""
    names = NAMES.get(language())
    return names[0][moment.weekday()] if names else f'{moment:%a}'


def day_text(moment, weekday=True, year=False, lang=None):
    """'Sat, Oct 24' or 'Sat 24 Oct' (as the dashboard's Intl en-US and en-GB write them), with ', 2026' or ' 2026'. In
    another language day first with its names: 'za 24 okt', 'sam. 24 oct.', 'Sa. 24. Okt.', 'sáb. 24 de out.'. lang='en'
    for text that is stored and read later in whatever language the owner has then (a card's source line): the region
    still decides the order, the words are English and the dashboard writes them again in the UI language."""
    lang = lang or language()
    names = NAMES.get(lang)
    if names and lang in ('zh-CN', 'ja', 'ko'):  # month first, the weekday after, as Intl writes them: 10月24日周六, 10月24日(土), 10월 24일 (토)
        day = names[1][moment.month - 1] + (f' {moment.day}일' if lang == 'ko' else f'{moment.day}日')
        text = (f'{moment.year}年' if year and lang != 'ko' else f'{moment.year}년 ' if year else '') + day
        wd = names[0][moment.weekday()]
        return text + ({'zh-CN': wd, 'ja': f'({wd})', 'ko': f' ({wd})'}[lang] if weekday else '')
    if names and lang == 'ru':  # сб, 24 окт.
        return (names[0][moment.weekday()] + ', ' if weekday else '') + f'{moment.day} {names[1][moment.month - 1]}' + (f' {moment.year}' if year else '')
    if names:
        text = f'{moment.day}{"." if lang == "de" else " de" if lang == "pt-BR" else ""} {names[1][moment.month - 1]}'
        return (names[0][moment.weekday()] + ' ' if weekday else '') + text + (f' {moment.year}' if year else '')
    us = (region(_current['locale']) or DEFAULT_REGION) in MONTH_FIRST
    text = (f'{moment:%b} {moment.day}' if us else f'{moment.day} {moment:%b}')
    if weekday:
        text = f'{moment:%a}' + (', ' if us else ' ') + text
    if year:
        text += (', ' if us else ' ') + str(moment.year)
    return text


def long_day_text(moment):
    """'Tuesday, January 12' or 'Tuesday 12 January', in words so that a wrong day is easy to see; 'dinsdag 12 januari', '1月12日火曜日'."""
    from machine.talk_question import MONTHS, WEEKDAYS  # it reads this module
    lang = language().partition('-')[0]
    weekday = WEEKDAYS.get(lang, WEEKDAYS['en']).split()[moment.weekday()]
    if lang in ('zh', 'ja', 'ko'):
        return f'{moment.month}월 {moment.day}일 {weekday}' if lang == 'ko' else f'{moment.month}月{moment.day}日{weekday}'
    month = MONTHS.get(lang, MONTHS['en']).split()[moment.month - 1]
    if lang == 'en' and (region(_current['locale']) or DEFAULT_REGION) in MONTH_FIRST:
        return f'{weekday}, {month} {moment.day}'
    return {'de': f'{weekday}, {moment.day}. {month}', 'es': f'{weekday} {moment.day} de {month}', 'pt': f'{weekday}, {moment.day} de {month}',
            'ru': f'{weekday}, {moment.day} {month}'}.get(lang, f'{weekday} {moment.day} {month}')


def span_text(start, end):
    """'Oct 19–23' or '19–23 Oct'; across months 'Oct 30 – Nov 5' or '30 Oct – 5 Nov'."""
    if (start.month, start.year) == (end.month, end.year) and language() in ('zh-CN', 'ja', 'ko'):
        return f'{day_text(start, weekday=False)}–{end.day}' + ('일' if language() == 'ko' else '日')
    if (start.month, start.year) == (end.month, end.year) and language() in NAMES:
        return f'{start.day}–{day_text(end, weekday=False)}'
    if (start.month, start.year) == (end.month, end.year):
        us = (region(_current['locale']) or DEFAULT_REGION) in MONTH_FIRST
        return f'{end:%b} {start.day}–{end.day}' if us else f'{start.day}–{end.day} {end:%b}'
    return day_text(start, weekday=False) + ' – ' + day_text(end, weekday=False)


def at_text(moment, year=False):
    """'Sat, Oct 24 at 2:05 PM' or 'Sat 24 Oct at 14:05'."""
    return day_text(moment, year=year) + AT.get(language(), ' at ') + clock_text(moment)


def short_text(moment):
    """'Sat 2:05 PM' or 'Sat 14:05': a moment this week."""
    return weekday_name(moment) + ' ' + clock_text(moment)


# How amounts are written (as the dashboard's Intl does): the thousands and decimal marks by language, English and the
# rest '1,234.50'; the languages that put the sign after ('240 €'), and before it with a space ('€ 240'). Spaces never break.
MARKS = {'nl': '.,', 'de': '.,', 'es': '.,', 'it': '.,', 'pt-BR': '.,', 'fr': '\u202f,', 'ru': '\u00a0,'}
SIGN_AFTER, SIGN_SPACED = frozenset(('de', 'es', 'fr', 'it', 'ru')), frozenset(('nl', 'pt-BR'))
SIGNS = {'EUR': '€', 'GBP': '£', 'JPY': '¥', 'INR': '₹', 'KRW': '₩'}


def money_text(amount, currency):
    """'€240', '€1,234.50', 'CHF 12' in English; '€ 1.234,50' in Dutch, '1.234,50 €' in German: whole amounts without
    decimals. amount: a Decimal in whole units (240), currency its code."""
    lang, text = language(), f'{amount:,f}' if amount != amount.to_integral() else f'{amount:,.0f}'
    group, point = MARKS.get(lang, ',.')
    text = text.translate({ord(','): group, ord('.'): point})
    dollar = '$' if lang in ('de', 'ja', 'ru') or lang == 'en' and (region(_current['locale']) or DEFAULT_REGION) in MONTH_FIRST else 'US$'
    sign = dollar if currency == 'USD' else SIGNS.get(currency)
    if lang in SIGN_AFTER:
        return f'{text}\u00a0{sign or currency}'
    return f'{sign}{text}' if sign and lang not in SIGN_SPACED else f'{sign or currency}\u00a0{text}'


def range_text(start, end):
    """'2:00 PM–3:00 PM' or '14:00–15:00'."""
    return clock_text(start) + '–' + clock_text(end)



# Relative day words, which go stale once the day they were written on has passed ("Today at 13:30" read a day later).
# Text that is stored and read later (a to-do's title and summary) names the day instead: undated() rewrites these.
# French "hier" is left out: it is also Dutch and German for "here".
RELATIVE_DAYS = {
    'en': {'today': 0, 'tomorrow': 1, 'yesterday': -1},
    'nl': {'vandaag': 0, 'morgen': 1, 'gisteren': -1},
    'fr': {"aujourd'hui": 0, 'aujourd’hui': 0, 'demain': 1},
    'de': {'heute': 0, 'morgen': 1, 'gestern': -1},
    'es': {'hoy': 0, 'mañana': 1, 'ayer': -1},
    'it': {'oggi': 0, 'domani': 1, 'ieri': -1},
    'pt-BR': {'hoje': 0, 'amanhã': 1, 'ontem': -1},
    'zh-CN': {'今天': 0, '明天': 1, '昨天': -1},
    'ja': {'今日': 0, '明日': 1, '昨日': -1},
    'ko': {'오늘': 0, '내일': 1, '어제': -1},
    'ru': {'сегодня': 0, 'завтра': 1, 'вчера': -1},
}
CJK_DAYS = ('zh-CN', 'ja', 'ko')  # written without spaces around (今天下午, 오늘은): matched inside a run of text
# "mañana" and "Morgen" also mean the morning: after these words they stay ("esta mañana", "am Morgen", "goede morgen").
MORNING_BEFORE = frozenset('la esta cada una media toda am den jeden guten heute diesen dem der einen goede iedere elke'.split())
# Small words that tell Dutch from German when "morgen" alone could be either.
_HINTS = {'nl': frozenset('om de het en met van een op voor naar is'.split()), 'de': frozenset('um der die das und mit von ein für nach ist'.split())}
_WORDS = sorted({w for words in RELATIVE_DAYS.values() for w in words}, key=len, reverse=True)
_CJK_WORDS = {w for code in CJK_DAYS for w in RELATIVE_DAYS[code]}
_RELATIVE = re.compile(r"(?<![\w'’])(" + '|'.join(re.escape(w) for w in _WORDS if w not in _CJK_WORDS) + r")(?![\w'’-])|("
                       + '|'.join(re.escape(w) for w in _WORDS if w in _CJK_WORDS) + ')', re.I)
_QUOTED = re.compile(r'“[^”]*”|"[^"]*"|„[^“”]*[“”]|«[^»]*»')


def _language_of(word, text, hint):
    langs = [code for code, words in RELATIVE_DAYS.items() if word in words]
    if len(langs) == 1:
        return langs[0]
    if hint in langs:
        return hint
    tokens = re.findall(r'\w+', text.lower())
    return max(langs, key=lambda code: sum(t in _HINTS.get(code, ()) for t in tokens))


# A date as a computer writes it, on its own in the text: not part of a file name, path, link, id or code
_ISO_DAY = re.compile(r'(?<![\w./:@#=&`-])(\d{4}-\d\d-\d\d)(?![\w/`-]|[.:]\w)')


def spelled_days(text, moment):
    """text with each date like 2027-02-01 written as the app writes dates, in the owner's language, with the year when
    it isn't moment's. Quoted words stay as they are."""
    quoted = [m.span() for m in _QUOTED.finditer(text)]

    def spelled(m):
        try:
            day = dt.date.fromisoformat(m.group(1))
        except ValueError:
            return m.group(0)
        return m.group(0) if any(a <= m.start() < b for a, b in quoted) else day_text(day, year=day.year != moment.year)
    return _ISO_DAY.sub(spelled, text)


def undated(text, moment, hint=None):
    """(text, found): stored text with its relative day words ("today", "morgen", "domani") replaced by that day as a
    date in the same language ('Vandaag om 13:30' written on Wed Oct 28 -> 'Wo 28 okt om 13:30'), so it stays true on
    later days. moment is when it was written, in the owner's time zone. Quoted words ("see you tomorrow") and a
    possessive ("today's") stay as they are. found lists the words that were replaced. A date like 2027-02-01 is
    written out too (spelled_days)."""
    text = spelled_days(str(text or ''), moment)
    quoted = [m.span() for m in _QUOTED.finditer(text)]
    found, out, last = [], [], 0
    for m in _RELATIVE.finditer(text):
        word, start = m.group(1) or m.group(2), m.start()
        lower = word.lower()
        before = re.findall(r'\w+', text[:start].lower())[-1:]
        if any(a <= start < b for a, b in quoted) or text[m.end():m.end() + 2] in ("'s", '’s'):
            continue
        if lower in ('mañana', 'morgen') and before and before[0] in MORNING_BEFORE:
            continue
        lang = _language_of(lower, text, hint)
        day = day_text(moment + dt.timedelta(days=RELATIVE_DAYS[lang][lower]), lang=lang)
        if word[0].isupper():
            day = day[0].upper() + day[1:]
        out.append(text[last:start] + day)
        last = m.end()
        found.append(word)
    return ''.join(out) + text[last:], found
