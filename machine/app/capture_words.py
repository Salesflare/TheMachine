"""Which words of a line in Chat start hidden in a picture of it (machine/app/chat_capture.py), told by code alone: no model and nothing kept.

It works the other way round from a search for names: a word shows only when it is known to be an ordinary one, and everything else starts hidden. Known are
the words of The Machine's own help and screens, in the app's languages. So a name in small letters, in another alphabet or that nobody knows here is hidden too, at
the price of ordinary words that are hidden now and then; one tap shows those. In an alphabet no language of the app uses, every word starts hidden.

What The Machine wrote has its capitals right, so there a word in small letters shows unless the owner's own words had it hidden.

A piece is [text, state]: SHOWN, HIDDEN (a name, a number, an amount, an address, a link, or a word not known here) or OTHERS (words of somebody else, hidden
as a whole)."""
import functools
import json
import re
from pathlib import Path

from machine import locale_prefs
from machine.search.languages import SMALL

ROOT = Path(__file__).resolve().parents[2]
SHOWN, HIDDEN, OTHERS = 0, 1, 2
LATIN = {code: locale_prefs.SPOKEN_NAMES[code[:2]] for code in ('en', 'nl', 'de', 'fr', 'es', 'it', 'pt-BR')}
ENGLISH = ROOT / 'machine' / 'routines' / 'discover_words.txt'
PASTED = 700          # characters: an owner's line this long is mostly something they pasted, so somebody else's words
QUOTED, QUOTED_CJK = 3, 4  # words, or signs, between quotation marks from which they are somebody's words, not one word set apart
# First names that are also words: in small letters they are taken as the word, unless it is someone close (names.close)
WORDS_TOO = frozenset('will may hope grace joy faith guy page rich art bill grant rose frank summer dawn chase miles june april august drew gene dale lane star skip chance dean earl '
                      'wolf koch klein berg lange kaiser richter vogel stern winter sommer engel blanc petit roy roman soleil claire marine pierre fleur aurore luz paz sol flor rey cruz rosa '
                      'alba clara bruno marco franco serena gioia bianca bella vera надежда вера любовь роман мир слава лев майя'.split())
# and names that are hardly ever meant as a word, for who writes them without a capital
NAMES = frozenset('mark max jan tim tom ben sam dan ron rob bob jim joe ray pat sue lea leo eva ada ida ali amy ann anna anne lily iris ivy holly jack nick rick dick harry penny ruby amber daisy jade '
                  'heather carol robin sandy victor lance ward wade reed ross dirk bram daan sofie jana finn luca luna nina mila lena lara sara sarah emma eric erik paul john peter piet kim lee lin '
                  'mina omar sven olaf otto karl kurt hans jens lars nils uwe marc luc yves jean rene remy theo hugo noah adam david daniel diego juan jose luis pablo pilar carmen marta maria mario '
                  'марк иван пётр анна ирина олег игорь юля катя маша саша дима лена света костя'.split())
ALSO = {'nl': ('ben', 'dan'), 'de': ('dirk',), 'es': ('mina',), 'ru': ('света',)}  # of those, what is an everyday word of the language
TITLES = frozenset('mr mrs ms miss dr doctor prof sir madam herr frau meneer mevrouw dhr mevr mme mlle monsieur madame maître sr sra señor señora don doña sig signor signora senhor senhora '
                   'dokter tante oom uncle aunt auntie tía tío tia tio zia zio oncle tata onkel opa oma дядя тётя тетя господин госпожа доктор'.split())
PARTS = frozenset('van de der den het ten ter von und zu zum zur di da do dos das del della dello la le les el al du des bin ben ibn abu y e st san santa'.split())
# Written with a capital where nothing starts, and no name
CAPITALS = frozenset('i i’m i’ll i’ve i’d ok ai tv pdf vat faq sms usb gps wifi the machine '
                     'monday tuesday wednesday thursday friday saturday sunday january february march april june july september october november december '
                     'mondays tuesdays wednesdays thursdays fridays saturdays sundays montag dienstag mittwoch donnerstag freitag samstag sonntag januar februar märz juni juli oktober dezember'.split())
PRONOUNS = frozenset('i you we he she it they the this that there my your our their anyone someone everyone'.split())
SINGLE = frozenset('aioyeuàéóвискояуж')  # the letters that are a word by themselves
# What somebody does: an ordinary word with a capital right before one of these may be a name ("Baker said"), unless it is one of ANYONE
DOES = frozenset('said says wrote writes called calls asked asks answered replied replies wants thinks likes liked paid pays sent told lives owes agreed refused '
                 'zei zegt schreef belde vroeg vraagt antwoordde wil vindt betaalde stuurde woont komt sagte sagt schrieb fragte antwortete will meint zahlte schickte wohnt kommt '
                 'dit écrit demande répond veut pense paie habite vient dijo dice escribió preguntó quiere piensa pagó vive viene disse scrive chiede vuole pensa paga abita quer mora vem '
                 'сказал сказала написал написала спросил спросила ответил ответила хочет думает живёт придёт'.split())
ANYONE = frozenset('nobody everybody somebody anybody everyone someone one both neither either all who people others nothing everything something niemand iedereen iemand jemand jeder alle quelqu’un '
                   'personne tous alguien nadie todos qualcuno nessuno tutti alguém ninguém никто все кто which what '
                   'wat was wie wer who qui quoi que qué cosa chi что hij zij ze er sie man on il elle ella él lui lei ele ela он она они'.split())
# Amounts in words: a hundred or more in any of these, or a number word beside money
LARGE = re.compile(r'^(?:\w{0,40}(?:hundred|thousand|million|billion|honderd|duizend|miljoen|hundert|tausend|millionen|milliard|тысяч|миллион)\w{0,40}|cents?|mille|cien|ciento|cientos|mil|mila|cento|sto|сто|двести|триста|\w{1,40}cientos|\w{1,40}centos|\w{1,40}cento)$')
SPELLED = frozenset('one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety and a '
                    'een twee drie vier vijf zes zeven acht negen tien elf twaalf dertien veertien vijftien twintig dertig veertig vijftig zestig zeventig tachtig negentig en '
                    'ein eine zwei fünf sechs sieben neun zehn zwölf zwanzig dreißig vierzig fünfzig sechzig siebzig achtzig neunzig und '
                    'un une deux trois quatre cinq sept huit neuf dix onze douze quinze vingt trente quarante cinquante soixante et '
                    'uno dos tres cuatro cinco seis siete ocho nueve diez veinte treinta cuarenta cincuenta y due tre quattro cinque sette otto nove dieci venti trenta cinquanta '
                    'dois três quatro sete oito dez vinte cinquenta e один два три четыре пять шесть семь восемь девять десять двадцать тридцать сорок пятьдесят'.split())
MONEY = re.compile(r'^(?:euros?|dollars?|pounds?|cents?|pond|percent|procent|prozent|eur|usd|gbp|chf|livres?|pesos?|reais|рубл\w*|евро|доллар\w*|процент\w*)$')

URLS = r"(?:https?://|www\.)\S+|[^\s<>()«»“”\"@]{1,120}@[^\s<>()«»“”\",;!?]+|(?<!\w)[@#][\w.-]+|[^\W_]{1,80}(?:[-_][^\W_]{1,80}){0,9}(?:\.[^\W_]{1,80}(?:[-_][^\W_]{1,80}){0,9}){1,12}(?:/\S*)?(?<![.,])|\w*_\w+|(?<!\w)[~.]?/[\w./-]+"
NUMBERS = r"[(+#№]{0,4}[€$£¥₹₩]?[ \u00a0]?[-−]?\w*\d(?:[\w%°€$£¥₹₩()+]|[.,:/’'\-–](?=\w)|[ \u00a0\u202f-]*(?=[(]?\d))*(?:[ \u00a0]?(?:[€$£¥₹₩%]|EUR|USD|GBP)(?!\w))?|[€$£¥₹₩]"
CJK = r'\u3005\u3006\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff'
KANA = r'\u3041-\u309f\u30a1-\u30ff\uff66-\uff9f'
TOKEN = re.compile(rf'(?P<link>{URLS})|(?P<number>{NUMBERS})|(?P<cjk>[{CJK}{KANA}]+)|(?P<word>[^\W\d_{CJK}{KANA}]+(?:[’\'\-·][^\W\d_{CJK}{KANA}]+)*)')
MARK = re.compile(r'[\u0300-\u036f\u0591-\u05c7\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0900-\u0903\u093a-\u094f\u0e31\u0e34-\u0e4e]')
QUOTES = re.compile(r'“([^“”]+)”|„([^„“”]+)[“”]|«([^«»]+)»|「([^「」]+)」|『([^『』]+)』|(?<!\w)"([^"\n]+)"(?!\w)|(?<!\w)[‘\']([^‘’\'\n]+(?:[’\']\w[^‘’\'\n]*)*)[’\'](?!\w)')
STARTS = re.compile(r'(?:^|[.!?…。!?:\n•—–]|[.!?]["”’)»])[\s"“„«(\'‘*¿¡-]{0,12}$')
# In Chinese, Japanese and Korean: who somebody is stands right after or before a name
JA_NAME = re.compile(rf'((?:[{CJK}]{{1,5}}|[ァ-ヿ]{{2,10}}|[ぁ-ゟ]{{2,6}}?))(?=さん|さま|様|くん|君|ちゃん|先生|社長|部長|課長|氏)')
ZH_TITLE = re.compile(rf'([{CJK}])(?=先生|女士|小姐|太太|老师|医生|经理|总)|(?<=[小老阿])([{CJK}])(?![{CJK}]{{3}})')
SURNAMES = ('王李张刘陈杨黄赵吴周徐孙马朱胡郭何林高罗郑梁谢宋唐许邓冯韩曹曾彭肖蔡潘田董袁于余叶蒋杜苏魏程吕丁沈任姚卢傅钟姜崔谭廖范汪陆金石戴贾韦夏邱方侯邹熊孟秦白江阎薛尹段雷黎史龙陶贺顾毛郝龚邵万钱严武洪')
ZH_PERSON = re.compile(rf'[{SURNAMES}][{CJK}]{{1,2}}')
CJK_NUMBER = re.compile(r'[〇零一二三四五六七八九十百千万萬亿億两兩]*[百千万萬亿億][〇零一二三四五六七八九十百千万萬亿億两兩]*|[〇零一二三四五六七八九十两兩]{2,}|[〇零一二三四五六七八九十两兩]+(?=[点點时時分元円圆块塊号號日月年人%])')
KO_NUMBER = re.compile(r'^[일이삼사오육칠팔구십백천만억]{2,}$')
KO_NAME = re.compile(r'^(?:씨|님|씨가|씨는|씨의|씨에게|님이|님은|님의|님께|선생님\w*|부장님\w*|대표님\w*)$')
ZH_SMALL = frozenset('的是了我你他她它们在有不这那也都和就说要会能去来到见还没很太吗呢吧啊把被给从对让为与或但而因所以如果再又才只已经什么谁哪怎多少几个次天年月日周上下中里外前后大小好新老今明昨早晚午时分点')
# The ones of those that stand between words, never in a name cut short
ZH_BETWEEN = frozenset('的是了我你他她它们在有不这那也都和就说要会能去来到见还没很太吗呢吧啊把被给从对让为与或但而因所以如果再又才只已什么谁哪怎多少几个次')
BESIDE = ZH_BETWEEN | frozenset('一二三四五六七八九十')  # makes no word with the sign before it that would tell that sign apart from a name
HANGUL = re.compile(r'[가-힣]')


def script(text):
    """The alphabet of a word's first letter: 'latin', 'cyrillic', 'hangul', or '' for one the app has no words of."""
    c = text[0]
    return 'latin' if c < '\u0250' or '\u1e00' <= c <= '\u1eff' else 'cyrillic' if '\u0400' <= c <= '\u052f' else 'hangul' if HANGUL.match(c) else ''


def low(word):
    return word.replace("'", '’').casefold()


# ---------------------------------------------------------------- the ordinary words
@functools.lru_cache(maxsize=16)
def corpus(lang):
    """What The Machine's own screens and help say in this language."""
    said = []
    try:
        said = [s for s in json.loads((ROOT / 'i18n' / f'{lang}.json').read_text(encoding='utf-8')).values() if isinstance(s, str)]
    except (OSError, ValueError):
        pass
    for path in sorted((ROOT / 'docs' / 'help' / ('' if lang == 'en' else lang)).glob('*.md')):
        said.append(path.read_text(encoding='utf-8'))
    return re.sub(r'https?://\S+|\]\([^)]*\)|`[^`]*`', ' ', '\n'.join(said))


@functools.lru_cache(maxsize=16)
def words(lang):
    """The ordinary words of a language with capitals: those it writes in small letters, and for English the list Discoveries has too."""
    found = {low(w) for w in re.findall(r"(?<![\w@./#-])[^\W\d_]+(?:[’'][^\W\d_]+)*(?![\w@/])", corpus(lang)) if w == w.lower()}
    if lang == 'en':
        found |= {line.strip() for line in ENGLISH.read_text(encoding='utf-8').splitlines() if line and line[0] != '#'}
    return frozenset(found | {low(w) for w in SMALL.get(LATIN.get(lang, 'Russian'), ())} | (set('тебя тебе меня мной нас вас нам вам им ей ему её их него неё'.split()) if lang == 'ru' else set()) - NAMES)


@functools.lru_cache(maxsize=16)
def capital(lang):
    """The words written with a capital where no sentence starts."""
    return frozenset(re.findall(r'(?<=[^\W\d_][ ,] )[^\W\d_]+|(?<=[a-zß-ÿ,] )[^\W\d_]+', corpus(lang))) - words(lang)


@functools.lru_cache(maxsize=1)
def nouns():
    """The German ones, which all have a capital. One that other languages have with a capital too is a name or a product."""
    other = {w for lang in ('en', 'fr', 'it') for w in capital(lang)}
    return frozenset(w for w in capital('de') if w[0].isupper() and not w.isupper() and w not in other and low(w) not in NAMES)


@functools.lru_cache(maxsize=4)
def signs(lang):
    """Runs of two and three signs as Chinese and Japanese texts of ours have them."""
    text, out = corpus(lang), set()
    for run in re.findall(rf'[{CJK}{KANA}]+', text):
        out.update(run[i:i + n] for n in (2, 3) for i in range(len(run) - n + 1))
    return frozenset(out)


@functools.lru_cache(maxsize=1)
def loans():
    """Whole words in katakana in our own texts: a part of one may be a name."""
    return frozenset(re.findall(r'[ァ-ヿー]{2,}', corpus('ja')))


def known(word, langs):
    """Whether it is an ordinary word of these languages, also with an ending of its own."""
    w = low(word)
    if w in NAMES:
        return w in ALSO.get(langs[0], ())
    for lang in langs:
        have = words(lang)
        if w in have:
            return True
        if lang == 'en':
            for end, back in (('’s', ''), ('n’t', ''), ('’ll', ''), ('’ve', ''), ('’re', ''), ('’d', ''), ('s', ''), ('es', ''), ('ed', ''), ('ed', 'e'), ('d', ''), ('ing', ''), ('ing', 'e'), ('ly', ''), ('ies', 'y'), ('ied', 'y')):
                if w.endswith(end) and len(w) - len(end) > 2 and w[:-len(end)] + back in have:
                    return True
        elif lang == 'ru' and len(w) > 5 and w[:max(5, len(w) - 3)] in _stems(lang):
            return True
        elif lang == 'de' and word[0].isupper() and word in nouns():
            return True
        if lang in ('fr', 'it') and '’' in w and all(len(p) < 3 or p in have for p in w.split('’')):
            return True
    return False


@functools.lru_cache(maxsize=4)
def _stems(lang):
    return frozenset(w[:n] for w in words(lang) for n in range(5, len(w) + 1))


def spoken(text):
    """The languages a text with capitals is in, the likeliest first, by the small words they can't do without; English goes along."""
    said = [low(w) for w in re.findall(r"[^\W\d_]+(?:[’'][^\W\d_]+)*", text)]
    if any('\u0400' <= w[0] <= '\u052f' for w in said):
        return ('ru', 'en')
    score = {lang: 2 * sum(w in SMALL[name] for w in said) + sum(w in words(lang) for w in said) for lang, name in LATIN.items()}
    best = max(score, key=lambda lang: (score[lang], lang == 'en'))
    return (best, 'en') if best != 'en' else ('en',)


# ---------------------------------------------------------------- the names this Machine knows
class Names:
    """Who and what it knows here (the Graph). people: names of persons, the closest first; others: of organizations, projects and places."""
    CLOSE = 300

    def __init__(self, people=(), others=()):
        self.all, self.close, self.cjk = set(), set(), set()
        for n, name in enumerate(people):
            for w in re.findall(r'[^\W\d_]{2,}', str(name or '')):
                w = low(w)
                if w in PARTS:
                    continue
                self.all.add(w)
                if n < self.CLOSE:
                    self.close.add(w)
            self.signs(name)
        for name in others:
            self.all.update(w for w in map(low, re.findall(r'[^\W\d_]{3,}', str(name or ''))) if not any(w in words(lang) for lang in LATIN))
            self.signs(name)

    def signs(self, name):
        run = ''.join(re.findall(rf'[{CJK}{KANA}가-힣]+', str(name or '')))
        if len(run) > 1:
            self.cjk.add(run)
            if len(run) in (3, 4) and not re.search(f'[{KANA}]', run):
                self.cjk.update({run[1:], run[:2]} if len(run) == 3 else {run[:2], run[2:]})


# ---------------------------------------------------------------- one text
def pieces(text, names=None, *, own=False, seen=(), label=False):
    """[[text, state], ...], together the whole text. own: the owner wrote it. seen: words hidden in the other lines. label: a name in a row or a table, where every capital counts."""
    names, out, at = names or Names(), [], 0
    if own and len(text) > PASTED:
        return [[text, OTHERS]]
    for m in QUOTES.finditer(text):
        inside = next(g for g in m.groups() if g is not None)
        if len(re.findall(r'\w+', inside)) < QUOTED and len(re.findall(rf'[{CJK}{KANA}가-힣]', inside)) < QUOTED_CJK:
            continue
        a = m.start() + m[0].index(inside)
        out += _plain(text[at:a], names, own, seen, label, text[:at]) + [[inside, OTHERS]]
        at = a + len(inside)
    return joined(out + _plain(text[at:], names, own, seen, label, text[:at]))


def _plain(text, names, own, seen, label, before):
    """The pieces of a text without quotations."""
    if not text:
        return []
    langs, out, at = spoken(before + text), [], 0
    shouted = len(re.findall(r'[^\W\d_]', text)) > 3 and text == text.upper() and text != text.lower()
    found = list(TOKEN.finditer(text))
    titled = False  # a title just before: what follows is a name
    for n, m in enumerate(found):
        what, word = m.lastgroup, m[0]
        if m.start() > at:
            out.append([text[at:m.start()], SHOWN])
        at = m.end()
        if what in ('link', 'number'):
            if what == 'number' and word[0] in ' \u00a0':
                out.append([word[0], SHOWN])
                word = word[1:]
            body = word.rstrip(' \u00a0\u202f.,-–(')
            out += [[body, HIDDEN]] + ([[word[len(body):], SHOWN]] if body != word else [])
            titled = False
            continue
        if what == 'cjk':
            out += _signs(word, names, seen, text)
            titled = False
            continue
        start = bool(STARTS.search((before + text)[:len(before) + m.start()]))
        following = found[n + 1][0] if n + 1 < len(found) else ''
        state = _word(word, langs, names, own, seen, label, start, shouted, titled, following)
        out.append([word, state])
        titled = low(word) in TITLES
    if at < len(text):
        out.append([text[at:], SHOWN])
    return _amounts(out)


def _word(word, langs, names, own, seen, label, start, shouted, titled, following):
    w, kind, upper = low(word), script(word), word != word.lower()
    bare = re.sub(r'’s$', '', w)
    if MARK.match(word) or not kind:
        return HIDDEN
    if kind == 'hangul':
        return _hangul(word, names, following)
    if w in seen or bare in seen:
        return HIDDEN
    if '-' in word or '·' in word:
        every = [p for p in re.split('[-·]', word) if p]
        return max(_word(p, langs, names, own, seen, label, start and p == every[0], shouted, titled, '') for p in every)
    if label and upper and w not in CAPITALS:
        return HIDDEN
    if titled and upper and w not in CAPITALS:
        return HIDDEN
    ordinary = known(word, langs)
    if shouted:
        return HIDDEN if not ordinary or bare in WORDS_TOO or bare in names.all else SHOWN
    if not upper:
        small = any(bare in SMALL[name] for name in (*LATIN.values(), 'Russian'))
        if bare in NAMES and not small and not ordinary or bare in names.close and not small:
            return HIDDEN
        return SHOWN if ordinary or not own and bare not in names.all else HIDDEN
    if w in CAPITALS:
        return SHOWN
    if len(word) == 1 and not (start and w in SINGLE and following):
        return HIDDEN  # an initial
    if bare in names.all or bare in NAMES:
        return HIDDEN
    if bare in WORDS_TOO:
        return SHOWN if start and low(following) in PRONOUNS else HIDDEN
    if start:
        return HIDDEN if not ordinary or low(following) in DOES and w not in PRONOUNS | ANYONE and not any(w in SMALL[name] for name in (*LATIN.values(), 'Russian')) else SHOWN
    return SHOWN if langs[0] == 'de' and word in nouns() else HIDDEN


def _hangul(word, names, following):
    """A Korean word has its endings on it: it shows when its first two signs begin a word of ours, and no name does."""
    if KO_NAME.match(following) or KO_NUMBER.match(word) or any(n in word for n in names.cjk):
        return HIDDEN
    return SHOWN if KO_NAME.match(word) or word[:2] in _korean() and (len(word) < 4 or word[:3] in _korean()) else HIDDEN


@functools.lru_cache(maxsize=1)
def _korean():
    return frozenset(w[:n] for w in re.findall(r'[가-힣]+', corpus('ko')) for n in (1, 2, 3))


def _signs(run, names, seen, text):
    """A run of Chinese or Japanese, which has no spaces: a sign shows when our own texts have it beside the next or the one before it."""
    japanese = bool(re.search(f'[{KANA}]', text))
    have, hidden = signs('ja' if japanese else 'zh-CN'), [False] * len(run)
    covered = [False] * len(run)
    for i in range(len(run) - 1):
        if run[i:i + 2] in have:
            covered[i] = covered[i + 1] = True
    for i, c in enumerate(run):
        if not covered[i] and not (c in ZH_SMALL and not japanese) and not 'ぁ' <= c <= 'ゟ' and c not in '一二三四五六七八九十两兩半':
            hidden[i] = True

    def cover(a, b):
        hidden[a:b] = [True] * (b - a)
    for m in re.finditer(r'[ァ-ヿー]{2,}', run):  # a word from another language, or a name from one
        if m[0] not in loans():
            cover(*m.span())
    for name in (*names.cjk, *(s for s in seen if re.match(f'[{CJK}{KANA}]', s))):
        for m in re.finditer(re.escape(name), run):
            cover(*m.span())
    for m in CJK_NUMBER.finditer(run):
        cover(*m.span())
    if japanese:
        for m in JA_NAME.finditer(run):
            cover(*m.span(1))
    else:
        for m in ZH_TITLE.finditer(run):
            cover(*m.span())
        for m in ZH_PERSON.finditer(run):
            if m[0][:2] not in have or any(hidden[m.start():m.end()]):
                cover(m.start(), m.end() if len(m[0]) > 2 and m[0][1:] not in have else m.start() + 2)
    told = list(hidden)  # no sign of a name stays beside its bar: one next to it shows only as part of a word with the sign on its other side
    for i, c in enumerate(run):
        if not told[i] and re.match(f'[{CJK}]', c) and (japanese or c not in ZH_BETWEEN):
            for side, other, pair in ((i - 1, i + 1, run[i:i + 2]), (i + 1, i - 1, run[max(0, i - 1):i + 1])):
                if 0 <= side < len(run) and told[side] and not (0 <= other < len(run) and not told[other] and re.match(f'[{CJK}]', run[other]) and run[other] not in BESIDE and pair in have):
                    hidden[i] = True
    return [[c, HIDDEN if h else SHOWN] for c, h in zip(run, hidden)]


def _amounts(out):
    """Amounts in words, which a spoken answer has, and what stands between two names ("van den")."""
    told = [i for i, (s, state) in enumerate(out) if re.match(r'[^\W\d_]', s)]
    at, n = [low(out[i][0]) for i in told], 0
    while n < len(told):
        end = n
        while end < len(told) and (at[end] in SPELLED or LARGE.match(at[end])) and (end == n or not re.search(r'[.!?;:\n]', ''.join(s for s, _ in out[told[end - 1] + 1:told[end]]))):
            end += 1
        run = at[n:end]
        if any(map(LARGE.match, run)) or end > n and end < len(told) and MONEY.match(at[end]):
            for i in told[n:end]:
                out[i][1] = HIDDEN
        n = max(end, n + 1)
    for n, i in enumerate(told):
        if out[i][1] != SHOWN or at[n] not in PARTS:
            continue
        stop = n
        while stop < len(told) and at[stop] in PARTS:
            stop += 1
        if n and stop < len(told) and out[told[n - 1]][1] == out[told[stop]][1] == HIDDEN and not ''.join(s for s, _ in out[told[n - 1] + 1:told[stop]] if s not in PARTS and not s.isalpha()).strip():
            for j in told[n:stop]:
                out[j][1] = HIDDEN
    return out


def joined(out):
    """Neighbors in the same state as one piece. Two hidden ones with only a space, a dot or a dash between them too: how many words a name has says something."""
    done = []
    for text, state in out:
        if not text:
            continue
        if done and done[-1][1] == state and state != OTHERS:
            done[-1][0] += text
        elif state == HIDDEN and len(done) > 1 and done[-2][1] == HIDDEN and (re.fullmatch(r'[ \u00a0’\'&/-]{1,3}', done[-1][0]) or re.fullmatch(r'\.[ \u00a0-]?', done[-1][0]) and re.search(r'(?<!\w)[^\W\d_]{1,2}$', done[-2][0])):
            gap = done.pop()[0]
            done[-1][0] += gap + text
        else:
            done.append([text, state])
    return done


def hidden_words(found):
    """The words of these pieces that were hidden, for the other lines (seen). Not the everyday ones among them: a row called "Music" hides no music elsewhere."""
    every = (*LATIN, 'ru')
    return {low(w) for text, state in found if state == HIDDEN for w in re.findall(r'[^\W\d_]{2,}', text) if low(w) not in PARTS and (low(w) in WORDS_TOO or not known(low(w), every))}


def whole(text, state=HIDDEN):
    """A text that is hidden in one go, or nothing for an empty one."""
    return [[text, state]] if text else []


def shown(found):
    return ''.join(text if state == SHOWN else '▇' for text, state in found)
