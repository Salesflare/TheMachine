"""One name in another script or order: 김민준, Kim Min-jun and Minjun Kim; Иван Петров and Ivan Petrov; Jørgen and Joergen.

keys(name) are what two ways to write one name have in common. It says the names are alike, never that the people are: only with
something else that agrees are they one person (machine/graph/spellings.py). Plain functions: no database, no list of names. Letters
go to Latin ones by the Unicode data (the name of a Hangul syllable, the readings of Chinese characters in han_readings.txt) and one
table for Cyrillic and Greek; then what people write in two ways is made one way (Jung, Jeong; Yulia, Julia), which is only ever held
against a name in that other script: between two Latin names a "g" and a "k" stay two letters.

Not here: Cantonese and Taiwanese spellings of Chinese names, Japanese ones, and short forms (Sasha)."""
from __future__ import annotations

import functools
import re
import unicodedata
from pathlib import Path

from machine import folding, people_names

LAYER = 0  # names in Latin letters, compared (a leaf)

KOREAN, CHINESE, CYRILLIC, GREEK, LATIN = 'ko', 'zh', 'cy', 'el', 'la'
LETTERS = {CYRILLIC: str.maketrans({
    'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'ґ': 'g', 'д': 'd', 'е': 'e', 'ё': 'e', 'є': 'ye', 'ж': 'zh', 'з': 'z', 'и': 'i', 'і': 'i', 'ї': 'i', 'й': 'i',
    'к': 'k', 'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u', 'ў': 'u', 'ф': 'f', 'х': 'kh', 'ц': 'ts', 'ч': 'ch',
    'ш': 'sh', 'щ': 'shch', 'ъ': '', 'ы': 'y', 'ь': '', 'э': 'e', 'ю': 'yu', 'я': 'ya', 'ђ': 'dj', 'ј': 'j', 'љ': 'lj', 'њ': 'nj', 'ћ': 'c', 'џ': 'dz'}),
    GREEK: str.maketrans({
        'α': 'a', 'β': 'v', 'γ': 'g', 'δ': 'd', 'ε': 'e', 'ζ': 'z', 'η': 'i', 'θ': 'th', 'ι': 'i', 'κ': 'k', 'λ': 'l', 'μ': 'm', 'ν': 'n', 'ξ': 'x', 'ο': 'o',
        'π': 'p', 'ρ': 'r', 'σ': 's', 'ς': 's', 'τ': 't', 'υ': 'y', 'φ': 'f', 'χ': 'ch', 'ψ': 'ps', 'ω': 'o'})}
# What is one sound, written in several ways, in the order they are read
PLAIN = (('aa', 'a'), ('ae', 'a'), ('oe', 'o'), ('ue', 'u'))  # å, æ and ä, ø and ö, ü, in letters that every keyboard has
SAME = {
    LATIN: PLAIN,
    KOREAN: (('sh', 's'), ('ch', 'j'), ('c', 'j'), ('q', 'g'), ('k', 'g'), ('p', 'b'), ('t', 'd'), ('r', 'l'), ('ee', 'i'), ('oo', 'u'), ('ou', 'u'), ('weo', 'wo'),
             ('eo', 'u'), ('eu', 'u'), ('wu', 'u'), ('yi', 'i'), ('ui', 'i'), ('ae', 'e'), ('oi', 'oe'), (r'(?<=[aeiou])h(?![aeiouwy])', ''), (r'(.)\1+', r'\1')),
    CHINESE: (('lyu', 'lu'), ('nyu', 'nu'), ('v', 'u')),
    CYRILLIC: ((r's(?:h|ch|hch)', 's'), (r'tch|ch|t[sz]', 'c'), ('zh', 'z'), ('ph', 'f'), (r'[kgh]h|g', 'h'), ('x', 'ks'), ('w', 'v'), (r'of+$', 'ov'), (r'ef+$', 'ev'),
               (r'c(?=[kto])', 'k'), ('yo', 'e'), ('[yj]', 'i'), ('i+', 'i'), ('ie', 'e'), (r'(?<=[^aeiou])er$', 'r'), (r'(.)\1+', r'\1')),
    GREEK: (('ph', 'f'), ('oy', 'u'), (r'[ck]h', 'h'), ('x', 'ks'), ('ou', 'u'), (r'a[uyf]', 'av'), (r'e[uyf]', 'ev'), (r'^nt', 'd'), ('nd', 'nt'), ('^mp', 'b'), ('mb', 'mp'), ('gk', 'g'),
            ('gg', 'ng'), ('c', 'k'), ('y', 'i'), (r'gi(?=[aeou])', 'i'), ('[eo]i', 'i'), ('ai', 'e'), (r'(.)\1+', r'\1'))}
TWO_LETTERS = re.compile('|'.join(a for a, _ in PLAIN), re.I)
RULES = {script: [(re.compile(a), b) for a, b in rules] for script, rules in SAME.items()}
# Last names that are never written as they are read: 이, 박, 임, 허, 노
KOREAN_LAST = {'lee': 'i', 'rhee': 'i', 'li': 'i', 'park': 'bag', 'lim': 'im', 'rim': 'im', 'hur': 'heo', 'roh': 'no'}
# ... and those that are read otherwise as a last name
CHINESE_LAST = {'曾': 'zeng', '单': 'shan', '單': 'shan', '仇': 'qiu', '解': 'xie', '查': 'zha', '区': 'ou', '區': 'ou', '盖': 'ge', '蓋': 'ge'}
_RANGES = (('\uac00', '\ud7a3', KOREAN), ('\u4e00', '\u9fff', CHINESE), ('\u0400', '\u04ff', CYRILLIC), ('\u0370', '\u03ff', GREEK), ('\u1f00', '\u1fff', GREEK))


def script(text):
    """The one script a name is in, None for one in two, or in another."""
    found = {next((s for a, b, s in _RANGES if a <= c <= b), LATIN if folding.latin(c) else None) for c in text if c.isalpha()}
    return found.pop() if len(found) == 1 else None


@functools.lru_cache(maxsize=1)
def _readings():
    out = {}
    for line in Path(__file__).with_name('han_readings.txt').read_text(encoding='utf-8').splitlines():
        reading, _, chars = line.partition(' ')
        out.update(dict.fromkeys(chars, reading))
    return out


def _one_way(word, script):
    for a, b in RULES[script]:
        word = a.sub(b, word)
    return word


def _latin(words, script):
    """The words of a name in another script in Latin letters: for Korean and Chinese a word for each syllable."""
    if script in LETTERS:
        return [w.translate(LETTERS[script]) for w in words]
    chars = ''.join(words)
    if script == KOREAN:
        return [unicodedata.name(c).rsplit(' ', 1)[1].lower() for c in unicodedata.normalize('NFC', chars)]
    known = _readings()
    return [CHINESE_LAST.get(c, known.get(c, c)) if n == 0 else known.get(c, c) for n, c in enumerate(chars)]


def _pairs(words, script):
    """A name's words in no order: its first and its last word, each with all others as one (Kim Min Jun, Minjun Kim), and, of more than
    two, as a set (Anh Thi Nguyen). Not in Korean and Chinese: Min-ji and Ji-min are two names."""
    if script == CYRILLIC:  # a rule there is about how a word ends
        words = [_one_way(w, script) for w in words]
    way = (lambda text: text) if script == CYRILLIC else lambda text: _one_way(text, script)
    last = (lambda w: way(KOREAN_LAST.get(w, w))) if script == KOREAN else way
    cuts = [(words[0], words[1:]), (words[-1], words[:-1])]
    if script in (KOREAN, CHINESE) and len(words) == 4:  # a last name of two syllables
        cuts.append((words[0] + words[1], words[2:]))
    out = {'|'.join(sorted((last(one), last(rest[0]) if len(rest) == 1 else way(''.join(rest))))) for one, rest in cuts}
    if len(words) > 2 and script not in (KOREAN, CHINESE):
        out.add(' '.join(sorted(map(way, words))))
    return frozenset(f'{script}:{pair}' for pair in out)


@functools.lru_cache(maxsize=8192)
def words(name):
    """(the script of a person's full name, its words), or None when it isn't one in a script known here."""
    if name.isascii() and '-' not in name:
        return (LATIN, tuple(plain.split())) if (plain := people_names.plain_name(name)) else None
    said = people_names.person_name(name).replace('-', '')  # Min-jun is one word
    found = re.findall(r'[^\W\d_]+', folding.fold(said))
    in_ = script(said)
    if in_ in (KOREAN, CHINESE):  # mostly written as one word
        return (in_, tuple(found)) if 2 <= len(''.join(found)) <= 4 else None
    return (in_, tuple(found)) if in_ and people_names.plain_name(name) else None


def own(name):
    """The keys of a name among those in its own script."""
    if not (said := words(name)):
        return frozenset()
    in_, found = said
    if in_ == LATIN and len(found) == 2 and not TWO_LETTERS.search(name):  # most names, and there are many
        return frozenset({f'{LATIN}:' + '|'.join(sorted(found))})
    if in_ in (KOREAN, CHINESE):
        return frozenset({f'{in_}={"".join(found)}'})
    return _pairs(found, LATIN)


def other(name, script):
    """The keys of a name held against those of another script: of a Latin name and one in that script."""
    if not (said := words(name)) or said[0] not in (LATIN, script):
        return frozenset()
    return _pairs(said[1] if said[0] == LATIN else _latin(said[1], script), script)


@functools.lru_cache(maxsize=32768)  # a search asks for everyone's again: only filled by a search in another script
def _held(name, script):
    return other(name, script)


def plain(text):
    """A text in Latin letters as every keyboard writes it: Müller, Mueller and Muller are one."""
    text = folding.fold(text)
    for a, b in PLAIN:
        text = text.replace(a, b)
    return text


def _one_word(one, names):
    """Cyrillic and Greek are written in words, as Latin is: a last name alone finds them too."""
    in_, out = script(one), []
    if in_ in LETTERS:
        one = _one_way(one.translate(LETTERS[in_]), in_)
    elif in_ != LATIN:
        return out
    for x, name in names:
        at = LATIN if name.isascii() else script(name)
        if in_ == at == LATIN:
            found = one in (way := plain(name)) and one in re.findall(r'\w+', way)
        elif in_ == at or in_ != LATIN and at != LATIN or not {in_, at} & LETTERS.keys():
            found = False  # in one script their own letters say it
        elif in_ == LATIN:
            found = _one_way(one, at) in {_one_way(w.translate(LETTERS[at]), at) for w in folding.words(name)}
        else:
            found = one in {_one_way(w, in_) for w in folding.words(name)}
        if found:
            out.append(x)
    return out


def among(said, names):
    """Of [(anything, name)], those whose name is what was said in another script, order or spelling. One word: who has it as a word of
    their name in other letters."""
    asked = words(said)
    if asked and asked[0] != LATIN:
        mine, theirs = own(said), other(said, asked[0])
        return [x for x, name in names if (own(name) & mine if not name.isascii() and script(name) == asked[0] else _held(name, asked[0]) & theirs)]
    text = plain(said)
    if not asked:
        return _one_word(text, names) if text.isalpha() and len(text) > 2 else []
    ends, out = {plain(asked[1][0]), plain(asked[1][-1])}, []
    for x, name in names:
        if not name.isascii() and (at := script(name)) != LATIN:
            found = at and other(said, at) & other(name, at)
        else:  # one of its ends is a word of the other: that is seen at once
            found = any(end in way for end in ends) and own(said) & own(name) if (way := plain(name)) else None
        if found:
            out.append(x)
    return out
