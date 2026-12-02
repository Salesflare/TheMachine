"""Readback: whether the voice read a draft out as it goes out, judged on what matters, not on exact wording.

Talk live hands the voice all of a draft (Assistant.talk_spoken). Before a spoken yes can send it, Talk.heard checks
the voice's own lines (talk_lines, role assistant) with missing():
- every To, Cc and Bcc: by name, first name or address; an address's separators said in any language ("dana at acme
  dot nl", "apenstaartje", "arobase", "Punkt"), or its name part ("Dana in copy")
- every attached file, loosely: the main words of its name, or its kind ("the quote PDF")
- every number in the subject and text: digits or number words (English, Dutch, French, German), thousands separators
  merged, decimals kept apart; a currency or percent sign as its word ("480 dollars", "15 percent")
- every negation in the text, and no negation it doesn't have
- the rest of the subject and text in order, at least SIMILAR of its words, leaving out what is said differently by
  nature: markdown, link addresses (the link's words count), list numbers, Re:/Fw:, a greeting or sign-off line, and
  common abbreviations
A doc change is checked on each before and after text (parts), not on the preview's English labels. Several drafts read
in one turn (Talk's "send all") are each checked within their own stretch of speech, in the order they were handed.
"""
from collections import Counter
from decimal import Decimal, InvalidOperation
import re
import unicodedata

SIMILAR = 0.85
# Characters that turn text around on screen: a draft with one is never read by voice (its order can't be heard)
BIDI = re.compile('[‪-‮⁦-⁩]')

# How an address's separators are said, in the owner's languages
ADDRESS_WORDS = {'at', 'dot', 'dash', 'hyphen', 'minus', 'underscore', 'slash', 'period', 'point', 'sign',
                 'punt', 'apenstaartje', 'apestaart', 'apenstaart', 'streepje', 'koppelteken', 'liggend', 'laag', 'min',
                 'arobase', 'arrobase', 'arobas', 'tiret', 'trait', 'union', 'bas', 'souligne', 'arroba',
                 'punkt', 'klammeraffe', 'bindestrich', 'strich', 'unterstrich'}
# Said in another way by nature: left out of the words compared (their spoken forms are extra words, which are fine)
ABBREVIATIONS = {'etc', 'asap', 'excl', 'incl', 'approx', 'vs', 'fyi', 'aka', 'eta', 'eod', 'cc', 'bcc', 'ps', 'pps',
                 'bijv', 'evt', 'ca', 'mvg', 'btw', 'resp', 'mbt', 'ivm', 'tav', 'nvt', 'zsm', 'oa', 'dwz', 'tzt',
                 'bzw', 'usw', 'ggf', 'inkl', 'zzgl', 'exkl', 'mfg', 'lg', 'vg', 'evtl', 'zb', 'ua', 'dh',
                 'ht', 'ttc', 'cad', 'env', 'svp', 'stp', 'pex', 'nb', 'cf', 'tva'}
GREETINGS = {'hi', 'hello', 'hey', 'dear', 'morning', 'afternoon', 'evening', 'hoi', 'hallo', 'dag', 'beste', 'geachte',
             'goedemorgen', 'goedemiddag', 'goedenavond', 'bonjour', 'bonsoir', 'salut', 'cher', 'chere', 'madame',
             'monsieur', 'liebe', 'lieber', 'sehr', 'guten', 'moin', 'servus', 'gruezi', 'hej', 'yo'}
SIGN_OFFS = {'best', 'regards', 'kind', 'warm', 'warmly', 'thanks', 'thank', 'cheers', 'sincerely', 'yours', 'talk',
             'groetjes', 'groeten', 'groet', 'vriendelijke', 'hartelijke', 'met', 'mvg', 'tot', 'cordialement', 'bien',
             'amities', 'bisous', 'merci', 'bonne', 'viele', 'liebe', 'lg', 'vg', 'mfg', 'gruss', 'grusse', 'herzliche',
             'freundliche', 'beste'}
NEGATIONS = {'not', 'no', 'never', 'nor', 'none', 'nothing', 'nobody', 'niet', 'geen', 'nooit', 'niets', 'niemand',
             'nicht', 'kein', 'keine', 'keinen', 'keinem', 'keiner', 'keines', 'nie', 'niemals', 'nichts', 'ne', 'pas',
             'jamais', 'rien', 'aucun', 'aucune'}
# Currency and percent: the sign and its words are one token
UNITS = {'euro': 'euro', 'euros': 'euro', 'eur': 'euro', 'dollar': 'dollar', 'dollars': 'dollar', 'usd': 'dollar',
         'pound': 'pound', 'pounds': 'pound', 'gbp': 'pound', 'percent': 'percent', 'procent': 'percent',
         'pourcent': 'percent', 'prozent': 'percent', 'pct': 'percent'}
SIGNS = {'€': ' euro ', '$': ' dollar ', '£': ' pound ', '%': ' percent ', '‰': ' permille '}
CONTRACTIONS = ((r"\bwon't\b", 'will not'), (r"\bcan't\b", 'can not'), (r'\bcannot\b', 'can not'), (r"\bshan't\b", 'shall not'),
                (r"n't\b", ' not'), (r"'ll\b", ' will'), (r"'re\b", ' are'), (r"'ve\b", ' have'), (r"'m\b", ' am'),
                (r"'d\b", ' would'), (r"'s\b", ''))

# Number words (accents taken off), English, Dutch, French and German
_UNIT = {'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9,
         'ten': 10, 'eleven': 11, 'twelve': 12, 'thirteen': 13, 'fourteen': 14, 'fifteen': 15, 'sixteen': 16,
         'seventeen': 17, 'eighteen': 18, 'nineteen': 19,
         'nul': 0, 'een': 1, 'twee': 2, 'drie': 3, 'vier': 4, 'vijf': 5, 'zes': 6, 'zeven': 7, 'acht': 8, 'negen': 9,
         'tien': 10, 'elf': 11, 'twaalf': 12, 'dertien': 13, 'veertien': 14, 'vijftien': 15, 'zestien': 16,
         'zeventien': 17, 'achttien': 18, 'negentien': 19,
         'un': 1, 'une': 1, 'deux': 2, 'trois': 3, 'quatre': 4, 'cinq': 5, 'sept': 7, 'huit': 8, 'neuf': 9, 'dix': 10,
         'onze': 11, 'douze': 12, 'treize': 13, 'quatorze': 14, 'quinze': 15, 'seize': 16,
         'null': 0, 'eins': 1, 'ein': 1, 'eine': 1, 'zwei': 2, 'drei': 3, 'funf': 5, 'sechs': 6, 'sieben': 7,
         'neun': 9, 'zehn': 10, 'zwolf': 12, 'dreizehn': 13, 'vierzehn': 14, 'funfzehn': 15, 'sechzehn': 16,
         'siebzehn': 17, 'achtzehn': 18, 'neunzehn': 19}
_TENS = {'twenty': 20, 'thirty': 30, 'forty': 40, 'fifty': 50, 'sixty': 60, 'seventy': 70, 'eighty': 80, 'ninety': 90,
         'twintig': 20, 'dertig': 30, 'veertig': 40, 'vijftig': 50, 'zestig': 60, 'zeventig': 70, 'tachtig': 80,
         'negentig': 90, 'vingt': 20, 'vingts': 20, 'trente': 30, 'quarante': 40, 'cinquante': 50, 'soixante': 60,
         'septante': 70, 'huitante': 80, 'octante': 80, 'nonante': 90, 'zwanzig': 20, 'dreissig': 30, 'dreißig': 30,
         'vierzig': 40, 'funfzig': 50, 'sechzig': 60, 'siebzig': 70, 'achtzig': 80, 'neunzig': 90}
_SCALE = {'hundred': 100, 'honderd': 100, 'cent': 100, 'cents': 100, 'hundert': 100, 'thousand': 1000, 'duizend': 1000,
          'mille': 1000, 'tausend': 1000, 'million': 10 ** 6, 'millions': 10 ** 6, 'miljoen': 10 ** 6, 'millionen': 10 ** 6,
          'billion': 10 ** 9, 'miljard': 10 ** 9, 'milliard': 10 ** 9, 'milliards': 10 ** 9, 'milliarde': 10 ** 9,
          'milliarden': 10 ** 9}
_JOIN = {'en', 'und', 'et', 'and'}
_ARTICLES = {'een', 'un', 'une', 'ein', 'eine'}   # alone they are "a", not 1
_MORPHEMES = {**{w: ('unit', v) for w, v in _UNIT.items()}, **{w: ('tens', v) for w, v in _TENS.items()},
              **{w: ('scale', v) for w, v in _SCALE.items()}, 'en': ('join', 0), 'und': ('join', 0), 'et': ('join', 0)}
_LONGEST = max(map(len, _MORPHEMES))
# Months, as a spoken date says them ("January 15th" for 15/01)
MONTHS = {m: n + 1 for names in (
    ('january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december'),
    ('januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december'),
    ('janvier', 'fevrier', 'mars', 'avril', 'mai', 'juin', 'juillet', 'aout', 'septembre', 'octobre', 'novembre', 'decembre'),
    ('januar', 'februar', 'marz', 'april', 'mai', 'juni', 'juli', 'august', 'september', 'oktober', 'november', 'dezember'))
    for n, m in enumerate(names)}
# Ordinal words for a spoken date ("the third", "derde", "troisième", "am dritten"), 1 to 12; 1st and the like are digits
ORDINALS = {w: n + 1 for names in (
    ('first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth'),
    ('eerste', 'tweede', 'derde', 'vierde', 'vijfde', 'zesde', 'zevende', 'achtste', 'negende', 'tiende', 'elfde', 'twaalfde'),
    ('premier', 'deuxieme', 'troisieme', 'quatrieme', 'cinquieme', 'sixieme', 'septieme', 'huitieme', 'neuvieme', 'dixieme', 'onzieme', 'douzieme'),
    ('erste', 'zweite', 'dritte', 'vierte', 'funfte', 'sechste', 'siebte', 'achte', 'neunte', 'zehnte', 'elfte', 'zwolfte'))
    for n, w in enumerate(names)}
ORDINALS.update({w + end: n for w, n in list(ORDINALS.items()) if w.endswith('te') for end in ('n', 'r', 'm', 's')})
ORDINALS.update({'premiere': 1, '1er': 1, '1re': 1})
DECIMAL_WORDS = {'point', 'komma', 'virgule', 'comma'}
MONTH_SHORT = {'jan': 'january', 'feb': 'february', 'mar': 'march', 'apr': 'april', 'jun': 'june', 'jul': 'july',
               'aug': 'august', 'sep': 'september', 'oct': 'october', 'nov': 'november', 'dec': 'december'}
FILE_KINDS = {'pdf': {'pdf'}, 'xlsx': {'spreadsheet', 'excel', 'sheet', 'xlsx', 'rekenblad', 'tableur', 'tabelle'},
              'xls': {'spreadsheet', 'excel', 'sheet', 'xls'}, 'csv': {'csv', 'spreadsheet', 'sheet'},
              'docx': {'document', 'word', 'doc', 'docx', 'dokument'}, 'doc': {'document', 'word', 'doc', 'dokument'},
              'pptx': {'deck', 'slides', 'presentation', 'presentatie', 'powerpoint', 'prasentation'},
              'png': {'image', 'photo', 'picture', 'screenshot', 'foto', 'afbeelding', 'bild'},
              'jpg': {'image', 'photo', 'picture', 'foto', 'afbeelding', 'bild'}, 'jpeg': {'image', 'photo', 'picture', 'foto', 'bild'},
              'heic': {'image', 'photo', 'picture', 'foto', 'bild'}, 'zip': {'zip', 'archive'}, 'ics': {'invite', 'invitation', 'calendar'}}
GENERIC_FILE_WORDS = {'file', 'files', 'document', 'doc', 'final', 'copy', 'scan', 'draft', 'version', 'new', 'img', 'image',
                      'attachment', 'bijlage', 'fichier', 'datei', 'the', 'and'}

URL = re.compile(r'(?:https?://|www\.)\S+')
MD_LINK = re.compile(r'!?\[([^\]]*)\]\([^)\s]*\)')
LIST_MARK = re.compile(r'(?m)^\s*(?:[-*•+]|\d{1,3}[.)])\s+')
REPLY_MARK = re.compile(r'^\s*(?:(?:re|fw|fwd|aw|wg|tr|antw|sv|vs|r)\s*:\s*)+', re.I)
NUMBER = re.compile(r"\d{1,3}(?:(?P<sep>[,.   '])\d{3})(?:(?P=sep)\d{3})*(?!\d)(?:(?P<dec>[.,])\d+(?!\d))?"
                    r"|\d+(?:[.,]\d+(?!\d))?")
TWELVE = re.compile(r'\b(\d{1,2})(?::(\d{2}))?\s*([ap])\.?\s?m\b\.?')
CLOCK = re.compile(r'\b(\d{1,2}):(\d{2})\b')
# A date: with slashes, or dots with a year or a closing dot ("3.12." in German), never a decimal like 2.5
DATE = re.compile(r'\b(\d{1,2})([/.])(\d{1,2})(?:\2(\d{2,4}))?(?!\d)')
SIGNATURE = re.compile(r'(?m)^-- ?$')
ORDINAL = re.compile(r'(?<=\d)(?:st|nd|rd|th|e|er|eme|ieme|de|ste|te|ten|sten)\b')


def _plain(text):
    """Lowercase, accents off, compatibility forms folded (fullwidth digits are digits), English contractions spelled out."""
    text = unicodedata.normalize('NFKC', str(text or ''))
    text = ''.join(c for c in unicodedata.normalize('NFKD', text) if not unicodedata.combining(c)).lower()
    text = text.replace('’', "'").replace('‘', "'").replace('ß', 'ss')
    for pattern, spelled in CONTRACTIONS:
        text = re.sub(pattern, spelled, text)
    text = re.sub(r'\b(?:pour|per) ?cent\b', ' percent ', text)
    for sign, word in SIGNS.items():
        text = text.replace(sign, word)
    return text


def _twelve(match):
    """'2:30 pm' as '14 30', '9 am' as '9': a time the way a draft writes it."""
    hour = int(match[1]) % 12 + (12 if match[3] == 'p' else 0)
    return ' %d %s ' % (hour, '' if match[2] in (None, '00') else match[2])


def _date(match):
    """'15/01/2027' or '3.12.' as its day, month and year, each a number (a spoken month name counts as its number).
    Dots make a date only with a year or a closing dot, so 2.5 stays a decimal."""
    day, sep, month, year = int(match[1]), match[2], int(match[3]), match[4]
    after = match.string[match.end():match.end() + 2]
    if sep == '.' and not year and not re.match(r'\.(?!\d)', after):
        return match[0]
    if not (1 <= min(day, month) and min(day, month) <= 12 and max(day, month) <= 31):
        return match[0]
    return ' %d %d %s ' % (day, month, year or '')


def _number(match):
    """A number as one token, '#' and its value: 1,250.00 and 1.250 and 1 250 are #1250, 2.5 is #2.5."""
    text, sep, dec = match.group(0), match.group('sep'), match.group('dec')
    if sep:
        whole, rest = text.rsplit(dec, 1) if dec and dec != sep else (text, '')
        text = re.sub(r'\D', '', whole) + ('.' + rest if rest else '')
    else:
        text = text.replace(',', '.')
    try:
        value = Decimal(text)
    except InvalidOperation:
        return ' ' + text + ' '
    value = value.quantize(Decimal(1)) if value == value.to_integral() else value.normalize()
    return ' #%s ' % format(value, 'f')


def _segment(word):
    """A word made only of number words ("vijfentwintig", "quatrevingtdix", "zweitausend"): its parts, else None."""
    best = {0: []}
    for start in range(len(word)):
        if start not in best:
            continue
        for end in range(min(len(word), start + _LONGEST), start, -1):
            part = word[start:end]
            if part in _MORPHEMES and end not in best:
                best[end] = best[start] + [(part, *_MORPHEMES[part])]
    found = best.get(len(word))
    if not found or found[-1][1] == 'join' or found[0][1] == 'join':
        return None
    return found


def _value(parts):
    total, current, last = 0, 0, None
    for word, kind, value in parts:
        if kind == 'join':
            last = 'join'
            continue
        if kind == 'scale':
            if value == 100:
                current = (current or 1) * 100
            else:
                total, current = total + (current or 1) * value, 0
        elif word.startswith('vingt') and last == 'unit' and current == 4:   # quatre-vingt(s)
            current = 80
        else:
            current += value
        last = kind
    return total + current


def _number_words(tokens):
    """Runs of number words as one '#value' token: "twenty five" and "vingt-cinq" are #25, "two thousand" #2000."""
    out, run = [], []

    def close():
        if run and not (len(run) == 1 and run[0][0][0] in _ARTICLES and len(run[0]) == 1):
            out.append('#%d' % _value([p for parts in run for p in parts]))
        elif run:
            out.append(run[0][0][0])
        run.clear()
    for n, token in enumerate(tokens):
        parts = _segment(token.replace('-', '')) if not token.startswith('#') else None
        if token in _JOIN and run and run[-1][-1][1] in ('scale', 'tens') and n + 1 < len(tokens) and _segment(tokens[n + 1].replace('-', '')):
            continue   # "one hundred and five", "vingt et un"
        if parts:
            previous = run[-1][-1] if run else None
            if previous and not (parts[0][1] == 'scale' or parts[0][2] < previous[2] or previous[1] == 'scale'):
                close()
            run.append(parts)
            continue
        close()
        out.extend(token.split('-'))
    close()
    merged = []   # "twelve point five" is 12.5
    for t in out:
        if len(merged) >= 2 and merged[-1] in DECIMAL_WORDS and merged[-2].startswith('#') and '.' not in merged[-2] and t.startswith('#'):
            merged[-2:] = ['%s.%s' % (merged[-2], t[1:])]
        else:
            merged.append(t)
    return [t for t in merged if t]


def tokens(text):
    """A text as the words and numbers compared: markdown, links and list marks gone; numbers as '#value'."""
    text = MD_LINK.sub(r' \1 ', str(text or ''))
    text = URL.sub(' ', text)
    text = LIST_MARK.sub(' ', text)
    text = _plain(text)
    text = ORDINAL.sub('', text)
    text = TWELVE.sub(_twelve, text)
    text = CLOCK.sub(lambda m: ' %d %s ' % (int(m[1]), '' if m[2] == '00' else m[2]), text)
    text = DATE.sub(_date, text)
    text = NUMBER.sub(_number, text)
    words = re.findall(r"#[\d.]+|[^\W_]+(?:-[^\W_]+)*", text.replace("'", ' '))
    return [_word(w) for w in _number_words(words)]


def _word(w):
    """One word as compared: a month or an ordinal as its number (a draft's 3.12. is "the third of December"), a
    currency or percent word as one unit word."""
    w = MONTH_SHORT.get(w, w)
    if w in MONTHS or w in ORDINALS:
        return '#%d' % (MONTHS.get(w) or ORDINALS[w])
    return UNITS.get(w, 'ne' if w == 'n' else w)


def _body_lines(text):
    """The text's lines without a greeting line of its own at the top ("Hi Sam,") or a sign-off (and the name under it)
    at the end: only when other lines are left, so a one-line text is always compared whole."""
    rows = [r for r in SIGNATURE.split(str(text or ''))[0].split('\n') if r.strip()]

    def short(row, most=4):   # a few words, no number and no negation: nothing that matters is left out with it
        words = tokens(row)
        return 0 < len(words) <= most and not re.search(r'\d', row) and not NEGATIONS & set(words)
    if len(rows) > 1 and short(rows[0]) and tokens(rows[0])[0] in GREETINGS:
        rows = rows[1:]
    for back in range(1, min(3, len(rows) - 1) + 1):
        row, under = rows[-back], rows[len(rows) - back + 1:]
        if short(row) and tokens(row)[0] in SIGN_OFFS and all(short(r, 4) for r in under):
            rows = rows[:-back]
            break
    return rows


def compared(text, subject=False):
    """The words a text is compared on: tokens() without single letters, abbreviations and currency or percent words."""
    if subject:
        text = REPLY_MARK.sub('', str(text or ''))
    else:
        text = '\n'.join(_body_lines(text))
    return [w for w in tokens(text) if (len(w) > 1 or w.startswith('#')) and w not in ABBREVIATIONS and w not in UNITS.values()]


def _align(want, got):
    """Longest common subsequence of want in got: (how many matched, the indexes in got they matched, earliest end)."""
    if not want or not got:
        return 0, [], 0
    rows = [[0] * (len(got) + 1)]
    for w in want:
        prev, row = rows[-1], [0]
        for j, g in enumerate(got, 1):
            row.append(prev[j - 1] + 1 if w == g else max(prev[j], row[j - 1]))
        rows.append(row)
    i, j, hits = len(want), len(got), []
    while i and j:
        if want[i - 1] == got[j - 1] and rows[i][j] == rows[i - 1][j - 1] + 1:
            hits.append(j - 1)
            i, j = i - 1, j - 1
        elif rows[i - 1][j] >= rows[i][j - 1]:
            i -= 1
        else:
            j -= 1
    best = rows[-1][-1]
    end = next(j for j in range(len(got) + 1) if rows[-1][j] == best)
    return best, sorted(hits), end


def _numbers(words):
    return Counter(w for w in words if w.startswith('#'))


def _said_numbers(words):
    """The numbers said: digits and number words, and "een", "un" or "ein" also as 1 (they are "a" as well)."""
    found = _numbers(words)
    for n, w in enumerate(words):
        if w in _ARTICLES:
            found['#1'] += 1
    return found


def _recipient(label, said, plain):
    """Whether a To, Cc or Bcc was said: its name or first name, its address (separators in any words), or the name
    part of its address."""
    label = str(label or '').strip()
    if label == 'them':   # a chat handle with no name (Assistant.talk_who): the question names the to-do's person
        return True
    if '@' in label:
        address = [w for w in tokens(label.replace('_', ' ')) if w not in ADDRESS_WORDS]
        local = [w for w in re.split(r'[^a-z]+', _plain(label.split('@')[0])) if len(w) > 1]
        return _within(address, plain) or bool(local) and _within(local, said)
    words = [w for w in tokens(label) if w]
    return bool(words) and (_within(words, said) or _within(words[:1], said))


def _within(want, got):
    return bool(want) and any(got[n:n + len(want)] == want for n in range(len(got) - len(want) + 1))


def _file(name, said):
    stem, _, ext = str(name).rpartition('.') if re.search(r'\.[A-Za-z0-9]{1,5}$', str(name)) else (str(name), '', '')
    words = [w for w in tokens(stem) if len(w) > 1 or w.startswith('#')]
    main = [w for w in words if not w.startswith('#') and len(w) >= 3 and w not in GENERIC_FILE_WORDS]
    if words and _align(words, said)[0] >= SIMILAR * len(words):
        return 'name'
    if any(w in said for w in main):
        return 'name'
    return ext.lower()


def missing(draft, said):
    """What the voice left out of this draft, in plain words ([] when it read all that matters). draft: as
    Assistant.talk_spoken hands it (to, cc, bcc, subject, files, text), with parts for a doc change. said: the voice's
    words (tokens()), only its own stretch."""
    out = []
    got = said if isinstance(said, list) else tokens(said)
    plain = [w for w in got if w not in ADDRESS_WORDS]
    for key, what in (('to', 'who it goes to'), ('cc', 'the Cc'), ('bcc', 'the Bcc')):
        out += ['%s %s' % (what, who) for who in draft.get(key) or () if not _recipient(who, got, plain)]
    kinds = Counter(w for w in got if any(w in words for words in FILE_KINDS.values()))
    for name in draft.get('files') or ():
        found = _file(name, got)
        if found == 'name':
            continue
        spoken = FILE_KINDS.get(found, set())
        if spoken and sum(kinds[w] for w in spoken) > 0:
            kinds[next(w for w in spoken if kinds[w] > 0)] -= 1
            continue
        out.append('the file ' + str(name))
    texts = [(t, False) for t in draft.get('parts') or ([draft.get('text')] if draft.get('text') is not None else [])]
    texts += [(draft.get('subject'), True)] if draft.get('subject') else []
    hits, want_numbers, want_neg, start = [], Counter(), Counter(), 0
    for text, subject in texts:
        words = compared(text, subject)
        # a doc change's parts in their order (what was before, then what comes after), each after the one before
        start = start if draft.get('parts') and not subject else 0
        matched, where, end = _align(words, got[start:])
        hits += [start + n for n in where]
        start += end
        if words and matched < SIMILAR * len(words):
            out.append('the subject' if subject else 'part of the text')
        full = tokens(REPLY_MARK.sub('', str(text or '')) if subject else SIGNATURE.split(str(text or ''))[0])
        want_numbers += _numbers(full)
        want_neg += Counter(w for w in words if w in NEGATIONS)
        units = Counter(w for w in full if w in UNITS.values())
        if units - Counter(w for w in got if w in UNITS.values()):
            out.append('a currency or percent')
    numbers = want_numbers - _said_numbers(got)
    out += ['the number ' + n[1:] for n in sorted(numbers)]
    span = got[min(hits):max(hits) + 1] if hits else []
    said_neg = Counter(w for w in span if w in NEGATIONS)
    if want_neg - said_neg:
        out.append('a "%s"' % sorted(want_neg - said_neg)[0])
    if said_neg - want_neg:
        out.append('a "%s" that isn’t in the draft' % sorted(said_neg - want_neg)[0])
    return list(dict.fromkeys(out))


def stretches(drafts, said, question=None):
    """The voice's words split per draft, for several read in one turn, in the order they were handed: each runs from
    where the one before ended to where its own text (or subject) was read; the last runs to the confirm question,
    which names everyone and so is left out when it can be found."""
    got, out, start = tokens(said), [], 0
    asked = tokens(question) if question and len(drafts) > 1 else []
    ends = [n for n in range(len(got) - len(asked) + 1) if asked and got[n:n + len(asked)] == asked]
    if ends:
        got = got[:ends[-1]]
    for n, draft in enumerate(drafts):
        if n == len(drafts) - 1:
            out.append(got[start:])
            break
        words = [w for t in draft.get('parts') or [draft.get('text')] for w in compared(t)] or compared(draft.get('subject'), True)
        _, _, end = _align(words, got[start:])
        out.append(got[start:start + end])
        start += end
    return out
