"""What recurring messages are made of, by plain code over the earlier ones (machine/routines/takeover_replay.py learns from them): a number that is the same each time and the
words around it, a price that changed once, a sum that is right every time, a part that is only there at times, and which word of somebody's name they greet with.
A model is told these as counted facts, so none of it becomes a gap or a guess. Texts in, oldest first; nothing is read from or written to the database."""
from __future__ import annotations

import collections
import itertools
import re

WORD = re.compile(r'\d+(?:[.,:/]\d+)*|[^\W\d_]+|[^\w\s]')
LEAST = 3        # earlier ones, to call something the same each time
AGAIN = 2        # times a new price was used since it changed
AROUND = 3       # words on either side of a number
ALIKE = 0.6      # of the words, for two sentences to be the same part
SMALL = 1        # a factor of 1 is no price
SUMS, TIMES = 4, 6
VALUES = 4        # different prices a thing can have


def value(number):
    """'1.250,50' and '1,250.50' as one number; None for a date or a time."""
    if re.search(r'[:/]', number) or len(re.findall(r'[.,]', number)) > 1 and len(set(re.findall(r'[.,]', number))) == 1 and not re.fullmatch(r'\d{1,3}(?:[.,]\d{3})+', number):
        return None
    whole, cents = re.fullmatch(r'(.*?)(?:[.,](\d{1,2}))?', number).groups()
    digits = re.sub(r'\D', '', whole)
    return round(float(f"{digits}.{cents or '0'}"), 2) if digits and len(digits) < 12 else None


def written(number):
    return str(int(number)) if number == int(number) else f'{number:.2f}'


def _numbers(text):
    """[(its value, the word before, the word after, where it stands)]"""
    words = WORD.findall(text)
    plain = lambda w: w.casefold() if w[0].isalpha() else ''  # noqa: E731
    near = lambda some: next((plain(w) for w in some if plain(w)), '')  # noqa: E731
    return [(v, near(reversed(words[max(0, i - 3):i])), near(words[i + 1:i + 4]), i) for i, w in enumerate(words) if w[0].isdigit() and (v := value(w)) is not None]


def _phrase(texts, number):
    """The words around a number that are there every time, as the newest writes them."""
    split = [WORD.findall(t) for t in texts]
    at = [next(i for i, w in enumerate(words) if w[0].isdigit() and value(w) == number) for words in split]
    low = lambda words, i: words[i].casefold() if 0 <= i < len(words) else None  # noqa: E731
    left, right = 0, 0
    ends = lambda words, i: words[i] in '.!?;:' if 0 <= i < len(words) else True  # noqa: E731
    while left < AROUND and not ends(split[-1], at[-1] - left - 1) and len({low(w, i - left - 1) for w, i in zip(split, at)} | {None}) == 2:
        left += 1
    while right < AROUND and not ends(split[-1], at[-1] + right + 1) and len({low(w, i + right + 1) for w, i in zip(split, at)} | {None}) == 2:
        right += 1
    words, i = split[-1], at[-1]
    return re.sub(r'\s+([.,;:!?)])', r'\1', ' '.join(words[i - left:i + right + 1])).strip(' .,;:!?')


def fixed(texts):
    """({number: the words around it} that is in every one, {number: (the one before, how often since)} for a price that changed once and was used AGAIN since)."""
    if len(texts) < LEAST:
        return {}, {}
    found = [_numbers(t) for t in texts]
    same = {v: _phrase(texts, v) for v in sorted(set.intersection(*({n[0] for n in f} for f in found)))}
    changed = {}
    for key in {(n[1], n[2]) for n in found[-1] if n[1] and n[2]}:
        row = [next((n[0] for n in f if (n[1], n[2]) == key), None) for f in found]
        runs = [(v, len(list(g))) for v, g in itertools.groupby(row)]
        if len(runs) == 2 and None not in row and runs[1][1] >= AGAIN and runs[0][1] >= AGAIN and runs[1][0] not in same:
            changed[runs[1][0]] = (runs[0][0], runs[1][1])
    return same, changed


def by_word(texts, starts):
    """{price: the word it goes with} for a number with a few values, each of them used AGAIN and there every time one word is: a small one is 4, a big one 7. starts: what each answered."""
    found = [_numbers(t) for t in texts]
    for key in sorted({(n[1], n[2]) for n in found[-1] if n[1] and n[2]}) if found else ():
        row = [next((n[0] for n in f if (n[1], n[2]) == key), None) for f in found]
        often = collections.Counter(row)
        if None in often or not 2 <= len(often) <= VALUES or min(often.values()) < AGAIN:
            continue
        said = [{w.casefold() for w in re.findall(r'[^\W\d_]{3,}', t)} for t in texts]
        goes = {v: sorted(set.intersection(*(w for w, x in zip(said, row) if x == v)) - set().union(*(w for w, x in zip(said, row) if x != v))) for v in often}
        if all(goes.values()):
            return {v: max(w, key=len) for v, w in goes.items()}
    return {}


def sums(texts, starts):
    """[(price, what is added)]: what made an amount of every one of them, out of a number of that time. starts: what each began with."""
    same, changed = fixed(texts)
    several, out = by_word(texts, starts), []
    each = [[p] for p in (*same, *changed)] + ([list(several)] if several else [])
    for prices in each:
        for plus in (0, *(v for v in same if v not in prices)):
            if min(prices) > SMALL and all(_made(t, s, prices, plus, changed) for t, s in zip(texts, starts)):
                out += [(p, plus) for p in prices]
                break
    return out[:SUMS]


def _made(text, start, prices, plus, changed):
    here = {n[0] for n in _numbers(text)}
    had = here | {n[0] for n in _numbers(start)}
    for price in prices:
        at = price if price in here else changed.get(price, (None,))[0]  # what it was then
        if at and any(round(a * at + plus, 2) in here - {a, at, plus} for a in had - {at, 0, 1, plus}):
            return True
    return False


def worked_out(prices, start):
    """Those sums for what came in now: ['12 × 45 = 540'], so no model has to work them out."""
    had = [a for a in dict.fromkeys(n[0] for n in _numbers(start)) if a and a < 100000 and not any(a in p for p in prices)][-TIMES:]
    return [f"{written(a)} × {written(p)}{f' + {written(plus)}' if plus else ''} = {written(round(a * p + plus, 2))}" for p, plus in prices for a in had]


FILES, NAME = 3, 80  # files named to a model, and how much of each name
FILE_KINDS = ({'photo': 'jpg jpeg png heic heif webp gif tif tiff bmp', 'spreadsheet': 'xls xlsx xlsm ods csv tsv numbers', 'voice': 'ogg opus m4a mp3 wav aac amr', 'video': 'mp4 mov webm avi mkv',
               'slides': 'ppt pptx odp key', 'document': 'pdf doc docx odt rtf txt md pages'})
MEDIA = {'image': 'photo', 'photo': 'photo', 'sticker': 'photo', 'gif': 'photo', 'audio': 'voice', 'voice': 'voice', 'ptt': 'voice', 'video': 'video', 'document': 'document', 'file': 'file'}


def file_kind(name):
    ending = name.rpartition('.')[2].casefold() if '.' in name else ''
    return next((kind for kind, endings in FILE_KINDS.items() if ending in endings.split()), 'file')


def came_with(names, media=(), most=FILES):
    """The files of a message as a prompt shows them, names as data: '"Quote 12.pdf" (document), 2 more'. media: what came without a name, like ['photo']."""
    clean = [' '.join(re.sub(r'["\x00-\x1f]', ' ', str(n)).split()) for n in names]
    shown = [f'"{n if len(n) <= NAME else n[:NAME - 9].rstrip() + "…" + n[-8:]}" ({file_kind(n)})' for n in clean[:most]] + [f'a {m}' for m in media[:most - len(clean[:most])]]
    return ', '.join(shown) + (f', {len(clean) - most} more' if len(clean) > most else '')


def file_name(said, names):
    """A file as a model named it, as the one it was shown: without its kind, and whole again when it was cut short."""
    said = re.sub(r'\s*\((?:photo|spreadsheet|voice|video|slides|document|file)\)$', '', said.strip()).strip('"')
    start, cut, end = said.partition('…')
    return next((n for n in names if n.casefold() == said.casefold() or cut and n.startswith(start) and n.endswith(end)), said)


def _sentences(text, split):
    return [s.strip() for s in split.split(text) if s.strip()]


def _bag(sentence):
    return {w.casefold() for w in re.findall(r'[^\W\d_]{2,}', sentence)}


def _like(one, other):
    return bool(one and other) and len(one & other) >= ALIKE * min(len(one), len(other)) and len(one & other) >= 0.4 * max(len(one), len(other))


def at_times(texts, split):
    """The sentences that are only there some times, when at least one message does without any of that kind: [(the newest one of it, how often)]. Another wording of the same
    part is no such thing: then every message has one of them. split: how a text falls into sentences."""
    said = [_sentences(t, split) for t in texts]
    groups = []  # [words, {message}, its newest words]
    for n, sentences in enumerate(said):
        for s in sentences:
            bag = _bag(s)
            group = next((g for g in groups if _like(g[0], bag) or not bag and not g[0]), None)
            if group:
                group[1].add(n)
                group[2] = s
            else:
                groups.append([bag, {n}, s])
    some = [g for g in groups if len(g[1]) < len(texts)]
    if len(texts) < LEAST or not some or len(set().union(*(g[1] for g in some))) == len(texts):
        return []
    return [(g[2], len(g[1])) for g in some]


def without(texts, some, split):
    """The texts without those sentences: what is there every time."""
    bags = [_bag(s) for s, _ in some]
    return [' '.join(s for s in _sentences(t, split) if not any(_like(b, _bag(s)) for b in bags)) for t in texts] if some else texts


def greeted(text, name):
    """Which word of the name stands in the first line they wrote: 0 for the first, -1 for the last; None when it can't be told."""
    words = re.findall(r'[^\W\d_]{2,}', re.sub(r'<[^>]*>', '', name).casefold())
    begin = set(re.findall(r'[^\W\d_]{2,}', text.strip().split('\n')[0][:60].split(',')[0].casefold()))
    used = [i for i, w in enumerate(words) if w in begin]
    return None if len(words) < 2 or len(used) != 1 else 0 if used[0] == 0 else -1 if used[0] == len(words) - 1 else None
