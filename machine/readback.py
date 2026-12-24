"""Readback: whether the voice read a draft out as it goes out, judged on what matters, not on exact wording.

Talk live hands the voice all of a draft (Assistant.talk_spoken). Before a spoken yes can send it, Talk.unheard checks
the voice's own lines (talk_lines, role assistant) with missing():
- every To: by name, first name or address
- every Cc and Bcc in its own right, apart from the To and the text: a known contact (handed as "Name <address>") by
  name or first name; any other address with its domain and its ending ("dana at acme dot nl"), its separators said in any language
  ("apenstaartje", "arobase", "Punkt")
- every attached file in its own right: the words of its name; a name without words of its own (IMG_1234, scan.pdf)
  by its kind ("the photo"), when no other word names it
- every number in the subject and text: digits or number words (English, Dutch, French, German), thousands separators
  merged, decimals kept apart; a currency or percent sign as its word ("480 dollars", "15 percent")
- every negation lined up with one said in its place, no negation slipped in, no word said as its opposite
- the domain of every link
- the rest in order: no two content words in a row left out, and at most one in UNMATCHED; function words are free,
  and so are markdown, list numbers, Re:/Fw:, a greeting or sign-off line of only names, and common abbreviations
A doc change is checked on each before and after text (parts), not on the preview's English labels. Several drafts read
in one turn (Talk's "send all") are each checked within their own stretch of speech, in the order they were handed.
"""
from collections import Counter
from decimal import Decimal, InvalidOperation
import re
import unicodedata

LAYER = 0  # whether a draft was read out as it goes out: words in, what was left out (a leaf)

UNMATCHED = 20
# Words that carry little on their own, per language: left out or said otherwise, they never fail a reading
FUNCTION = {
    'the', 'an', 'to', 'of', 'and', 'or', 'in', 'on', 'at', 'for', 'is', 'are', 'was', 'were', 'be', 'been', 'it', 'its',
    'this', 'that', 'these', 'those', 'with', 'my', 'me', 'your', 'our', 'we', 'you', 'he', 'she', 'they', 'them', 'us',
    'his', 'her', 'their', 'by', 'from', 'as', 'so', 'if', 'but', 'then', 'than', 'there', 'here', 'will', 'would', 'shall',
    'should', 'can', 'could', 'do', 'does', 'did', 'have', 'has', 'had', 'am', 'just', 'also', 'very', 'too', 'up', 'out',
    'about', 'into', 'all', 'any', 'some', 'what', 'which', 'who', 'when', 'how', 'let', 'know', 'please', 'okay', 'ok', 'oh',
    'de', 'het', 'een', 'en', 'of', 'op', 'aan', 'voor', 'van', 'met', 'te', 'zijn', 'was', 'wij', 'ik', 'je', 'jij',
    'hij', 'zij', 'ze', 'ons', 'onze', 'mijn', 'jouw', 'uw', 'dat', 'die', 'dit', 'deze', 'er', 'hier', 'daar', 'om', 'tot',
    'bij', 'naar', 'als', 'dan', 'maar', 'ook', 'nog', 'al', 'wel', 'heel', 'zo', 'graag', 'even', 'wat', 'wie', 'jullie',
    'le', 'la', 'les', 'un', 'une', 'des', 'du', 'et', 'ou', 'au', 'aux', 'pour', 'par', 'sur', 'dans', 'avec',
    'ce', 'cet', 'cette', 'ces', 'que', 'qui', 'je', 'tu', 'il', 'elle', 'nous', 'vous', 'ils', 'elles', 'te', 'se', 'mon',
    'ma', 'mes', 'votre', 'vos', 'notre', 'nos', 'est', 'sont', 'etre', 'qu', 'ci', 'ici', 'bien', 'tres', 'aussi',
    'der', 'die', 'das', 'den', 'dem', 'des', 'ein', 'eine', 'einen', 'einem', 'einer', 'und', 'oder', 'im', 'an', 'am',
    'auf', 'fur', 'von', 'zu', 'zum', 'zur', 'mit', 'bei', 'ist', 'sind', 'war', 'wir', 'ich', 'du', 'sie', 'er', 'es',
    'uns', 'unser', 'mein', 'dein', 'ihr', 'ihre', 'dass', 'als', 'wie', 'auch', 'noch', 'da', 'um', 'bitte', 'gerne', 'sehr'}
# Who a greeting or sign-off may name besides people
GROUP_WORDS = {'and', 'en', 'et', 'und', 'all', 'team', 'everyone', 'everybody', 'folks', 'allemaal', 'iedereen', 'tous', 'alle', 'zusammen', 'again',
               'you', 'so', 'much', 'vous', 'toi', 'jullie', 'u', 'dir', 'ihnen', 'euch'}
# A word said as its opposite: stems, matched from the start for four letters or more ("rejected" is "reject")
OPPOSITES = (('accept', 'reject'), ('accept', 'decline'), ('approve', 'deny'), ('approve', 'reject'), ('include', 'exclude'),
             ('allow', 'forbid'), ('allow', 'block'), ('agree', 'disagree'), ('able', 'unable'), ('with', 'without'),
             ('increase', 'decrease'), ('more', 'less'), ('before', 'after'), ('buy', 'sell'), ('add', 'remove'),
             ('start', 'stop'), ('open', 'close'), ('win', 'lose'), ('confirm', 'cancel'), ('possible', 'impossible'),
             ('always', 'never'), ('debit', 'credit'), ('above', 'below'), ('higher', 'lower'), ('earlier', 'later'),
             ('first', 'last'), ('legal', 'illegal'), ('valid', 'invalid'), ('correct', 'incorrect'),
             ('accepte', 'weiger'), ('goedkeur', 'afkeur'), ('goedgekeurd', 'afgekeurd'), ('met', 'zonder'),
             ('inclusief', 'exclusief'), ('toesta', 'verbied'), ('kopen', 'verkopen'), ('meer', 'minder'),
             ('bevestig', 'annuleer'), ('altijd', 'nooit'), ('mogelijk', 'onmogelijk'),
             ('accept', 'refus'), ('avec', 'sans'), ('inclu', 'exclu'), ('plus', 'moins'), ('autoris', 'interdi'),
             ('achet', 'vend'), ('confirm', 'annul'), ('toujours', 'jamais'),
             ('annehm', 'ablehn'), ('akzeptier', 'ablehn'), ('mit', 'ohne'), ('inklusive', 'exklusive'), ('mehr', 'weniger'),
             ('erlaub', 'verbiet'), ('kauf', 'verkauf'), ('bestatig', 'storn'), ('immer', 'nie'), ('moglich', 'unmoglich'))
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
GREETINGS = {'hi', 'hello', 'hey', 'dear', 'good', 'goede', 'bon', 'lieve', 'morning', 'afternoon', 'evening', 'hoi', 'hallo', 'dag', 'beste', 'geachte',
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
    ('januar', 'februar', 'marz', 'april', 'mai', 'juni', 'juli', 'august', 'september', 'oktober', 'november', 'dezember'),
    ('enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'),
    ('gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre'),
    ('janeiro', 'fevereiro', '', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'),   # no "marco": it is a name
    ('января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'))
    for n, m in enumerate(names) if m}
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
MD_LINK = re.compile(r'!?\[([^\]]*)\]\(([^)\s]*)\)')
LIST_MARK = re.compile(r'(?m)^\s*(?:[-*•+]|\d{1,3}[.)])\s+')
REPLY_MARK = re.compile(r'^\s*(?:(?:re|fw|fwd|aw|wg|tr|antw|sv|vs|r)\s*:\s*)+', re.I)
NUMBER = re.compile(r"\d{1,3}(?:(?P<sep>[,.   '])\d{3})(?:(?P=sep)\d{3})*(?!\d)(?:(?P<dec>[.,])\d+(?!\d))?"
                    r"|\d+(?:[.,]\d+(?!\d))?")
TWELVE = re.compile(r'\b(\d{1,2})(?::(\d{2}))?\s*([ap])\.?\s?m\b\.?')
CLOCK = re.compile(r'\b(\d{1,2}):(\d{2})\b')
# A date: with slashes, or dots with a year or a closing dot ("3.12." in German), never a decimal like 2.5
DATE = re.compile(r'\b(\d{1,2})([/.])(\d{1,2})(?:\2(\d{2,4}))?(?!\d)')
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
    if month > 12:   # 01/15/2027, month first
        day, month = month, day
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
    """_marked, a month as its plain number."""
    return [('#' + w[2:]) if w.startswith('#m') else w for w in _marked(text)]


def _marked(text):
    """A text as the words and numbers compared: markdown and list marks gone, a link as its words and the words of its
    domain (where it goes, as people say it: "cal dot com"); numbers as '#value', a date as its day then month."""
    text = MD_LINK.sub(lambda m: ' %s %s ' % (m[1], ' '.join(_domain(_host(m[2])))), str(text or ''))
    text = URL.sub(lambda m: ' %s ' % ' '.join(_domain(_host(m[0]))), text)
    text = LIST_MARK.sub(' ', text)
    text = _plain(text)
    text = ORDINAL.sub('', text)
    text = TWELVE.sub(_twelve, text)
    text = CLOCK.sub(lambda m: ' %d %s ' % (int(m[1]), '' if m[2] == '00' else m[2]), text)
    text = DATE.sub(_date, text)
    text = NUMBER.sub(_number, text)
    words = [_word(w) for w in _number_words(re.findall(r"#[\d.]+|[^\W_]+(?:-[^\W_]+)*", text.replace("'", ' ')))]
    for n in range(len(words) - 1):   # "January 15th" as 15/01 writes it: the day, then the month
        if words[n].startswith('#m') and re.fullmatch(r'#\d{1,2}', words[n + 1]) and int(words[n + 1][1:]) <= 31:
            words[n], words[n + 1] = words[n + 1], words[n]
    return words


def _host(link):
    """A link's host: www.example.com for https://www.example.com/x."""
    found = re.match(r'(?:[a-z][\w+.-]*://)?(?:www\.)?([^/\s?#:]+)', link.strip(), re.I)
    return found[1] if found else ''


def _word(w):
    """One word as compared: a month or an ordinal as its number (a draft's 3.12. is "the third of December"), a
    currency or percent word as one unit word."""
    w = MONTH_SHORT.get(w, w)
    if w in MONTHS:
        return '#m%d' % MONTHS[w]
    if w in ORDINALS:
        return '#%d' % ORDINALS[w]
    return UNITS.get(w, 'ne' if w == 'n' else w)


def _row_words(row):
    """A line's words as written (their capitals kept), for telling a name from a word."""
    return re.findall(r"[^\W\d_]+(?:['’.-][^\W\d_]+)*", unicodedata.normalize('NFKC', row))


def _names_only(words):
    """Whether these words are only names ("Sam", "Mr. Lee") or say who as a group ("all", "team")."""
    return all(w[:1].isupper() or _plain(w) in GROUP_WORDS for w in words)


def _body_lines(text):
    """The text's lines without a greeting line at the top ("Hi Sam,") or a sign-off with the name under it at the end
    ("Best,\\nAlex"): only when the line's other words are names, and other lines are left. "Hi, cancel all orders" or
    "Thanks, cancel everything" is text like any other."""
    rows = [r for r in str(text or '').split('\n') if r.strip()]

    def greeting(row, first):
        words = _row_words(row)
        lead = next((n for n, w in enumerate(words) if _plain(w) not in first), len(words))
        return 0 < lead and len(words) <= 5 and not re.search(r'\d', row) and _names_only(words[lead:])
    if len(rows) > 1 and greeting(rows[0], GREETINGS):
        rows = rows[1:]
    elif rows:   # a greeting that opens the first line ("Hi Dana, Thursday works."): only up to its comma, names only
        found = re.match(r'\s*([^,!:;\n]{1,60})[,!:;]', rows[0])
        if found and greeting(found[1], GREETINGS):
            rows[0] = rows[0][found.end():]
    for back in range(1, min(3, len(rows) - 1) + 1):
        row, under = rows[-back], rows[len(rows) - back + 1:]
        if greeting(row, SIGN_OFFS) and all(len(_row_words(r)) <= 3 and not re.search(r'\d', r) and _names_only(_row_words(r))
                                            for r in under):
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
    """Longest common subsequence of want in got: (pairs of want and got indexes that match, earliest end in got)."""
    if not want or not got:
        return [], 0
    rows = [[0] * (len(got) + 1)]
    for w in want:
        prev, row = rows[-1], [0]
        for j, g in enumerate(got, 1):
            row.append(prev[j - 1] + 1 if w == g else max(prev[j], row[j - 1]))
        rows.append(row)
    i, j, pairs = len(want), len(got), []
    while i and j:
        if want[i - 1] == got[j - 1] and rows[i][j] == rows[i - 1][j - 1] + 1:
            pairs.append((i - 1, j - 1))
            i, j = i - 1, j - 1
        elif rows[i - 1][j] >= rows[i][j - 1]:
            i -= 1
        else:
            j -= 1
    best = rows[-1][-1]
    return sorted(pairs), next(j for j in range(len(got) + 1) if rows[-1][j] == best)


def _numbers(words):
    return Counter(w for w in words if w.startswith('#'))


def _said_numbers(words):
    """The numbers said: digits and number words, and "een", "un" or "ein" also as 1 (they are "a" as well)."""
    found = _numbers(words)
    for w in words:
        if w in _ARTICLES:
            found['#1'] += 1
    return found


def _runs(want, got, taken, skip=()):
    """Every place in got where want is said as one run (words in skip between them don't count), none of its words
    taken yet: lists of indexes."""
    seq = [(n, w) for n, w in enumerate(got) if w not in skip and n not in taken]
    for start in range(len(seq) - len(want) + 1):
        part = seq[start:start + len(want)]
        if want and [w for _, w in part] == want and part[-1][0] - part[0][0] <= 2 * len(want) + 2:
            yield [n for n, _ in part]


def _run(want, got, taken, skip=()):
    """The first place want is said as one run (_runs), or None."""
    return next(_runs(want, got, taken, skip), None)


def _domain(host, ending=False):
    """The words of an address's or link's domain that say whose it is: "acme corp" for mail.acme-corp.co.uk; with
    ending, its ending too ("acme corp co uk"), so acme.co isn't acme.com."""
    labels = [x for x in _plain(host).split('.') if x]
    main = len(labels) - 1
    if main > 0 and labels[main - 1] in ('co', 'com', 'org', 'net', 'ac', 'gov', 'edu') and main > 1:
        main -= 1
    main = max(main - 1, 0) if len(labels) > 1 else 0
    return [w for x in labels[main:] if ending or x == labels[main] for w in re.split(r'[^\w]+|_', x) if w] if labels else []


def _person(label, got, taken, own):
    """Indexes in got that say this To, Cc or Bcc, or None. A name ("Dana", "Dana Reyes <dana@acme.example>", a known
    contact): the name or first name. An address: all of it, or its name part and its domain ("dana at acme"). own: it
    must be said in its own right, apart from what the To and the text already took."""
    label = str(label or '').strip()
    found = re.fullmatch(r'(.*?)\s*<([^<>\s]+@[^<>\s]+)>', label)
    name, address = (found[1], found[2]) if found else (('', label) if '@' in label else (label, ''))
    free = taken if own else set()
    if name:
        words = [w for w in tokens(name) if w]
        for want in (words, words[:1]):
            hit = _run(want, got, free)
            if hit:
                return hit
    if address:
        local, _, host = address.rpartition('@')
        whole = _run([w for w in tokens(address.replace('_', ' ')) if w not in ADDRESS_WORDS], got, free, ADDRESS_WORDS)
        if whole:
            return whole
        mine, domain = [w for w in re.split(r'[^a-z0-9]+', _plain(local)) if w], _domain(host, ending=True)
        for said in _runs(mine, got, free, ADDRESS_WORDS):   # its name part, then its domain a few words on ("dana from acme")
            for where in _runs(domain, got, free | set(said), ADDRESS_WORDS):
                if 0 < where[0] - said[-1] <= 4:
                    return said + where
    return None


def _file(name, got, taken):
    """Indexes in got that name this file in its own right, or None: the words of its name (at least half of them, in
    any order); a file whose name has no words of its own (IMG_1234, scan.pdf) by its kind ("the photo", "the PDF"),
    when no other word names it."""
    stem, _, ext = str(name).rpartition('.') if re.search(r'\.[A-Za-z0-9]{1,5}$', str(name)) else (str(name), '', '')
    own = list(dict.fromkeys(w for w in tokens(stem.replace('_', ' ')) if len(w) >= 2 and not w.startswith('#') and w not in GENERIC_FILE_WORDS))
    if own:
        hits = [n for w in own for n in [next((n for n, g in enumerate(got) if g == w and n not in taken), None)] if n is not None]
        return hits if len(hits) * 2 >= len(own) else None
    kinds = FILE_KINDS.get(ext.lower(), set()) | (GENERIC_FILE_WORDS - FUNCTION)
    for n, g in enumerate(got):
        before = got[n - 1] if n else ''
        if g in kinds and n not in taken and (not before or before in FUNCTION or before in GENERIC_FILE_WORDS or before in kinds):
            return [n]
    return None


def _side(word, pair):
    """Which stem of an opposite pair a word is (the longer one when both fit: "without" is "without", not "with")."""
    fits = [stem for stem in pair if word == stem or (len(stem) >= 4 and word.startswith(stem))]
    return max(fits, key=len) if fits else None


def _opposite(a, b):
    """Whether word a, from the draft, was said as its opposite b ("reject" as "accept", "unable" as "able")."""
    return any(_side(a, pair) and _side(b, pair) and _side(a, pair) != _side(b, pair) for pair in OPPOSITES)


def _links(text):
    """The domain words of every link in a text: a link's own words don't say where it goes."""
    text = str(text or '')
    return [_domain(_host(m[2])) for m in MD_LINK.finditer(text)] + [_domain(_host(m[0])) for m in URL.finditer(MD_LINK.sub(' ', text))]


def _text_problems(words, got, start):
    """Matched indexes in got, problems, and where the match ended, for one text: no two unmatched content words in a
    row, at most one in UNMATCHED of them, each negation lined up with one said, no negation or opposite slipped in."""
    pairs, end = _align(words, got[start:])
    pairs = [(i, start + j) for i, j in pairs]
    matched = {i for i, _ in pairs}
    content = [i for i, w in enumerate(words) if w not in FUNCTION]
    misses = [i not in matched for i in content]
    problems = []
    if any(a and b for a, b in zip(misses, misses[1:])) or sum(misses) > len(content) // UNMATCHED:
        problems.append('part of the text')
    if any(w in NEGATIONS and i not in matched for i, w in enumerate(words)):
        problems.append('a "%s"' % next(w for i, w in enumerate(words) if w in NEGATIONS and i not in matched))
    hit = {j for _, j in pairs}
    span = range(min(hit), max(hit) + 1) if hit else range(0)
    extra = [got[j] for j in span if j not in hit]
    if any(w in NEGATIONS for w in extra):
        problems.append('a "%s" that isn’t in the draft' % next(w for w in extra if w in NEGATIONS))
    lost = [w for i, w in enumerate(words) if i not in matched]
    if any(_opposite(a, b) for a in lost for b in extra):
        problems.append('a word said as its opposite')
    return hit, problems, end


def missing(draft, said):
    """What the voice left out of this draft, in plain words ([] when it read all that matters). draft: as
    Assistant.talk_spoken hands it (to, cc, bcc, subject, files, text), with parts for a doc change. said: the voice's
    words (tokens()), only its own stretch."""
    out = []
    got = said if isinstance(said, list) else tokens(said)
    texts = [(t, False) for t in draft.get('parts') or ([draft.get('text')] if draft.get('text') is not None else [])]
    texts += [(draft.get('subject'), True)] if draft.get('subject') else []
    taken, want_numbers, start = set(), Counter(), 0
    for text, subject in texts:
        words = compared(text, subject)
        # a doc change's parts in their order (what was before, then what comes after), each after the one before
        start = start if draft.get('parts') and not subject else 0
        hit, problems, end = _text_problems(words, got, start)
        taken |= hit
        start += end
        out += ['the subject' if subject and p == 'part of the text' else p for p in problems]
        full = tokens(REPLY_MARK.sub('', str(text or '')) if subject else text)
        want_numbers += _numbers(full)
        units = Counter(w for w in full if w in UNITS.values())
        if units - Counter(w for w in got if w in UNITS.values()):
            out.append('a currency or percent')
        out += ['where a link goes (%s)' % ' '.join(d) for d in _links(text) if d and not _run(d, got, set(), ADDRESS_WORDS)]
    numbers = want_numbers - _said_numbers(got)
    out += ['the number ' + n[1:] for n in sorted(numbers)]
    for key, what in (('to', 'who it goes to'), ('cc', 'the Cc'), ('bcc', 'the Bcc')):
        for who in draft.get(key) or ():
            if str(who).strip() == 'them':   # a chat handle with no name (Assistant.talk_who): the question names them
                continue
            hit = _person(who, got, taken, key != 'to')
            if hit is None:
                out.append('%s %s' % (what, who))
            else:
                taken |= set(hit)
    for name in draft.get('files') or ():
        hit = _file(name, got, taken)
        if hit is None:
            out.append('the file ' + str(name))
        else:
            taken |= set(hit)
    return list(dict.fromkeys(out))


HOUR = {'uur', 'uhr', 'h', 'heures', 'heure', 'hour', 'hours', 'o', 'oclock', '時', '시', '点', '點'}
AT = {'at', 'om', 'um', 'from', 'van', 'von', 'des', 'between', 'tussen', 'zwischen', 'entre', 'around', 'rond', 'gegen', 'las', 'la', 'alle', 'dalle', 'as', 'das'}
TO = {'to', 'tot', 'until', 'till', 'bis', 'a', 'au', 'hasta', 'ate', 'fino'}   # after a time, the next one is its end
AND = {'and', 'en', 'und', 'et'}   # "between three and four"
PAST, BEFORE = {'past', 'after', 'over', 'nach'}, {'to', 'before', 'of', 'voor', 'vor'}
HALF = {'half', 'halb'}
QUARTER = {'quarter', 'kwart', 'viertel', 'quart'}
NOON = {'noon': 12, 'midday': 12, 'mittag': 12, 'midi': 12, 'midnight': 0, 'middernacht': 0, 'mitternacht': 0, 'minuit': 0}


def times(text):
    """The clock times said, as (minutes since midnight, exact, whether it is the end of the one before). "Half vier" and
    "15:30" are both half past three. Not exact is an hour to 12 without am or pm: it stands for either half of the day.
    A number that is no time (a day, a street number) needs a word or a place that makes it one."""
    coded = lambda minutes, q='': ' ztime%s%s ' % (''.join('abcdefghij'[int(c)] for c in str(minutes)), q)   # one word, no number

    def clock(m):
        hour, minute = int(m[1]), int(m[2] or 0)
        if len(m.groups()) > 2 and m[3]:
            return coded((hour % 12 + (12 if m[3] == 'p' else 0)) * 60 + minute)
        return coded(hour * 60 + minute, '' if hour > 12 or not hour else 'q') if hour < 24 and minute < 60 else m[0]
    plain = re.sub(r'\b([a-z]+) ([ap])\.? ?m\b', lambda m: '%s ztwelve%s' % (m[1], m[2]), _plain(text))
    plain = CLOCK.sub(clock, re.sub(r'\b(\d{1,2})(?:[:.](\d{2}))?\s*([ap])\.?\s?m\b\.?', clock, plain))
    plain = re.sub(r'\b(\d{1,2})(?:[.](\d{2})(?!\.?\d)|\s?h\s?(\d{2})\b)', lambda m: clock(re.match(r'(\d+) (\d+)', '%s %s' % (m[1], m[2] or m[3]))), plain)
    # a comma ends a number: "twenty twenty-seven, three to four" is the year, then three
    words, dated = [w for w in _marked(re.sub(r'(?<!\d)[,;](?!\d)|(?<=\d)[,;](?=\s)|(?<!\d)[,;](?=\d)', ' zz ', plain)) if w != 'zz'], set()
    for n, w in enumerate(words):   # a date's numbers are no time
        if w.startswith('#m'):
            dated |= {n, *([n - 1] if n and re.fullmatch(r'#\d{1,2}', words[n - 1]) else []),
                      *([n + 1] if n + 1 < len(words) and re.fullmatch(r'#\d{4}', words[n + 1]) else []),
                      *([n + 1, n + 2] if words[n + 1:n + 2] == ['#20'] and re.fullmatch(r'#\d\d', ''.join(words[n + 2:n + 3])) else [])}   # "twenty twenty-seven"
    word = lambda n: words[n] if 0 <= n < len(words) else ''
    number = lambda n, top: int(words[n][1:]) if 0 <= n < len(words) and n not in dated and re.fullmatch(r'#\d{1,2}', words[n]) and int(words[n][1:]) <= top else None
    out, last, n = [], -9, 0

    def add(first, end, minutes, exact=False):
        """A time said in words first to end."""
        nonlocal last
        out.append((minutes % 1440, exact, bool(out) and first - last <= 3 and (
            word(first - 1) in AND or any(word(i) in TO for i in range(last + 1, first)))))
        last = end
    while n < len(words):
        w, hour, start = words[n], number(n, 23), n
        digital = re.fullmatch(r'ztime([a-j]+)(q?)', w)
        if digital:
            add(n, n, int(''.join(str('abcdefghij'.index(c)) for c in digital[1])), not digital[2])
        elif w in NOON and word(n - 1) != 'apres':
            add(n, n, NOON[w] * 60, True)
        elif w in HALF:
            past = word(n + 1) in PAST
            if (h := number(n + 1 + past, 12)) is not None:
                add(n, n + 1 + past, h * 60 + (30 if past else -30))
                n += 1 + past
        elif (part := 15 if w in QUARTER else number(n, 29)) and word(n + 1) in PAST | BEFORE and (
                h := number(n + 2 + (word(n + 2) in HALF), 12)) is not None and (w in QUARTER or word(n + 2) in HALF or part in (5, 10, 20, 25)):
            half = word(n + 2) in HALF
            if word(n + 1) == 'to' and w not in QUARTER:   # "5 to 6" is also from five to six
                add(n, n, part * 60)
                out.append(((h * 60 - part) % 1440, False, False))
            else:
                add(n, n + 2 + half, h * 60 - 30 * half + (part if word(n + 1) in PAST else -part))
                n += 2 + half
        elif hour is not None and n not in dated:
            unit, end = word(n + 1) in HOUR, n + (word(n + 1) in HOUR) + (word(n + 1) == 'o' and word(n + 2) == 'clock')
            minute, exact, day = 0, hour > 12 or not hour, 0
            if (m := number(end + 1, 59)) is not None and (unit or m > 9) and not word(end + 2).startswith('min'):
                minute, unit, end = m, True, end + 1
            elif word(end + 1) == 'et' and word(end + 2) in ('demie', 'demi', 'quart'):
                minute, unit, end = 15 if word(end + 2) == 'quart' else 30, True, end + 2
            elif word(end + 1) == 'moins' and (word(end + 2) == 'le' and word(end + 3) == 'quart' or number(end + 2, 29)):
                minute, end = (-15, end + 3) if word(end + 3) == 'quart' else (-number(end + 2, 29), end + 2)
            if word(end + 1) in ('ztwelvea', 'ztwelvep'):
                hour, exact, unit, end = hour % 12 + (12 if word(end + 1) == 'ztwelvep' else 0), True, True, end + 1
            after = word(end + 1) in TO and (number(end + 2, 23) is not None or word(end + 2) in QUARTER | HALF or word(end + 2).startswith('ztime'))
            if unit or word(n - 1) in AT or n - 1 in dated or after or bool(out) and n - last <= 2 and word(n - 1) in TO | AND:
                add(start, end, hour * 60 + minute, exact)
                n = end
        n += 1
    return out


def _at(minutes, said):
    """Whether this time of day is among the times said."""
    return any(t == minutes or not exact and t % 720 == minutes % 720 for t, exact, _ in said)


# Deleting is never told as something else: a word for it in each of the app's languages
DELETES = re.compile('delet|remov|cancel|verwijder|schrap|annul|lösch|entfern|absag|supprim|retir|elimin|borr|quit|apag|exclu|remuov|удал|отмен|削除|取り消|キャンセル|삭제|취소|删除|刪除|取消')


def when(text):
    """An event's date and times as its line on the to-do has them: {'dates': [(day, month)], 'times': [(start, end)]} in
    minutes, or None without a date."""
    words, heard = _marked(re.sub(r'\b(\d{1,2}):(\d{2})\b', ' ', str(text or ''))), times(text)
    dates = [(int(words[n - 1][1:]), int(w[2:])) for n, w in enumerate(words) if w.startswith('#m') and n and re.fullmatch(r'#\d{1,2}', words[n - 1])]
    return {'dates': dates[:1], 'times': [(heard[0][0], heard[1][0] if len(heard) > 1 and len(dates) < 2 else None)] if heard else []} if dates else None


def _half(text, got):
    """Whether at least half of the words of a title or a place were said."""
    words = [w for w in compared(text, True) if w not in FUNCTION and not w.startswith('#')]
    return sum(w in got for w in words) * 2 >= len(words)


def facts(wanted, said, among=()):
    """What the voice left out of a step it told in its own words (Assistant.talk_facts), in plain words. title and place
    count when half of their words were said; numbers, dates (day and month), when it starts, words (a status) and people
    must all be. When it ends has to be said when that isn't half an hour or an hour later, and is never said wrong.
    among: the facts of every step under the same question: what differs between them is said in their order."""
    got, marked, out = tokens(said), _marked(said), []
    if not _half(wanted.get('title'), got):
        out.append('what it is: %s' % wanted['title'])
    if not _half(wanted.get('place'), got):
        out.append('where it is: %s' % wanted['place'])
    if wanted.get('words') and not set(compared(wanted['words'], True)) <= set(got):
        out.append(wanted['words'])
    numbers = _said_numbers(got)
    out += ['the number %d' % n for n in (*(wanted.get('numbers') or ()), *(wanted.get('day') or ())) if not numbers['#%d' % n]]
    month = lambda m: '#m%d' % m in marked or any(w == '#%d' % m and marked[n + 1:n + 2] and marked[n + 1] in ('月', '월') for n, w in enumerate(marked))
    pair = lambda d, m: any(marked[n:n + 2] == ['#%d' % d, '#%d' % m] for n in range(len(marked)))   # 5/1
    out += ['the date %d/%d' % (d, m) for d, m in wanted.get('dates') or () if not (numbers['#%d' % d] and month(m) or pair(d, m))]
    if wanted.get('times'):
        heard, clock = times(said), lambda t: '%02d:%02d' % divmod(t, 60)
        ends = [t for t in heard if t[2]]
        for start, end in wanted['times']:
            if not _at(start, [t for t in heard if not t[2]]):
                out.append('the time %s' % clock(start))
            elif end is not None and not _at(end, ends) and (ends or (end - start not in (30, 60) and '#%d' % (end - start) not in got)):
                out.append('until %s' % clock(end))
    out += ['who is in it: %s' % p for p in wanted.get('people') or () if _person(p, got, set(), False) is None]
    if wanted.get('delete') and not DELETES.search(str(said).lower()):
        out.append('that it is deleted')
    if not out and len(among) > 1 and not _apart(among, said):
        out.append('which is which')
    return out


def _apart(among, said):
    """Whether what differs between these steps was said one step after the other: no two of them mixed up."""
    if len({m for f in among for _, m in f.get('dates') or ()}) == 1:   # "on January 5th at three and the 6th at four"
        among = [{**{k: v for k, v in f.items() if k != 'dates'}, 'day': [d for d, _ in f.get('dates') or ()]} for f in among]
    keys = [k for k in {k for f in among for k in f} if any(f.get(k) != among[0].get(k) for f in among)]
    parts, at = re.split(r'(?<=[;,.!?])\s|\s(?=(?:and|en|und|et|then|y|e)\s)', said), 0
    for one in among:
        own = {k: one.get(k) for k in keys}
        found = next((n for n in range(at, len(parts)) if not facts(own, ' '.join(parts[at:n + 1]))), None) if own else at
        if found is None:
            return False
        at = found + 1 if own else at
    return True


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
        _, end = _align(words, got[start:])
        out.append(got[start:start + end])
        start += end
    return out
