"""Nothing left out of what was said. gpt-4o-transcribe now and then skips a whole sentence after a pause, and gives no sign of it
(docs/voice.md, Nothing left out). The small speech model on this Machine (tiny.py) hears the same clip meanwhile and says when each
word was: where it heard a stretch that isn't in the text, only that stretch is asked again. Without it the clip goes cut at its
pauses (pauses.py): nothing gets lost then either, with a few more words wrong. Asked about silence, such as the seconds before someone presses
Done, it makes a word up: sound without anything that stands out, in which the model here hears nothing either, isn't sent."""
from __future__ import annotations

import difflib
import logging
import re
import unicodedata
from concurrent.futures import ThreadPoolExecutor

from machine.voice import pauses

LOG = logging.getLogger('personal-assistant')
MISSING = 18       # letters it heard more than the text has in one place: under a short sentence, above any other spelling of a word
SURE = 8           # letters in a row both have, to be the same place in both
AIR = 0.15         # seconds around a stretch
MOST = 6           # stretches asked again of one clip
_UNIT = re.compile(r'[぀-ヿ㐀-鿿가-힯]|[^\W_]+')  # a word, or one sign where they are written without spaces


def _units(text):
    """[(as compared, from, to)] of a text."""
    return [(unicodedata.normalize('NFKC', m.group()).lower(), m.start(), m.end()) for m in _UNIT.finditer(text)]


def _size(units):
    """About how many letters of speech: a digit is a word, and one sign of Chinese, Japanese or Korean is a syllable."""
    return sum(4 * len(u) if u.isdigit() else 3 * len(u) if u > '\u3040' else len(u) for u in units)


def gaps(text, words):
    """Where words ([[word, from, to, …]], in order) has a stretch the text lacks: [(start and end in the text, first and last word)]."""
    there = _units(text)
    heard = [(unit, n) for n, word in enumerate(words) for unit, _, _ in _units(str(word[0]))]
    a, b = [u for u, _, _ in there], [u for u, _ in heard]
    same = [m for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks() if _size(a[m.a:m.a + m.size]) >= SURE]
    found, at, by = [], 0, 0
    for i, j, size in [*same, (len(a), len(b), 0)]:
        if _size(b[by:j]) - _size(a[at:i]) >= MISSING:
            start = there[at][1] if at < len(there) else len(text)
            found.append((start, there[i - 1][2] if i > at else start, heard[by][1], heard[j - 1][1]))
        at, by = i + size, j + size
    return found


def _spoken(words):
    return ''.join(('' if n == 0 or len(w) > 3 and w[3] else ' ') + str(w[0]) for n, w in enumerate(words))


def _with(text, start, end, said):
    """said, with what stood in its place when that isn't in it: the words next to a gap that the model here heard otherwise."""
    old = [unit for unit, _, _ in _units(text[start:end])]
    if not old or len(set(old) & {unit for unit, _, _ in _units(said)}) * 2 >= len(set(old)):
        return said
    old = text[start:end].strip()
    return f'{said} {old}' if text[:start].rstrip()[-1:] in tuple('.?!…。？！') or not start else f'{old} {said}'


def filled(frames, text, words, ask):
    """The text with each stretch it lacks put in: ask(that piece of the sound), or the words heard here when that lacks it again."""
    places = gaps(text, words)
    if not places:
        return text
    LOG.info('voice: %d stretches were left out, asked again', len(places))

    def again(place):
        _, _, first, last = place
        lines = words[first:last + 1]
        start, end = (max(0, int(at * pauses.RATE)) * 2 for at in (lines[0][1] - AIR, lines[-1][2] + AIR))
        said = ''
        if end > start:
            try:
                said = pauses.joined(frames[start:end], ask).strip()  # cut: else it may skip the same sentence again
            except Exception:  # noqa: BLE001 (whatever it was, the words heard here are there)
                LOG.info('voice: a stretch wasn’t answered again')
        return said if said and not gaps(said, lines) else _spoken(lines)
    with ThreadPoolExecutor(pauses.AT_ONCE, thread_name_prefix='voice') as pool:
        texts = list(pool.map(again, places[:MOST])) + [_spoken(words[p[2]:p[3] + 1]) for p in places[MOST:]]
    for (start, end, _, _), said in reversed(list(zip(places, texts, strict=True))):
        said, after = _with(text, start, end, said), text[end:].lstrip(' ')
        text = ' '.join(part for part in (text[:start].rstrip(), said) if part) + (' ' if after and after[0].isalnum() else '') + after
    return text


def _worded(ask):
    """ask, with an answer that has no letter or digit in it (a lone pair of quotes) as no words."""
    def asked(sound):
        text = str(ask(sound) or '').strip()
        return text if _UNIT.search(text) else ''
    return asked


def written(frames, ask, hear=None):
    """ask(sound) as text, with nothing left out. hear(sound): {'text', 'words'} from the model on this Machine, or None; without `hear` the
    sound goes cut at its pauses. What `ask` raises goes on."""
    if pauses.still(frames):  # soft speech in a noisy room looks like this too, so the model here has a say (alone it misses single words)
        try:
            heard = hear and hear(frames)
        except Exception:  # noqa: BLE001 (as below)
            heard = None
        if heard is not None and not heard.get('words'):
            return ''
    ask = _worded(ask)
    if hear is None:
        return pauses.joined(frames, ask)
    with ThreadPoolExecutor(1, thread_name_prefix='voice-check') as pool:
        checking = pool.submit(hear, frames)
        text = ask(frames)
        try:
            heard = checking.result()
        except Exception:  # noqa: BLE001 (a check that broke never costs the text)
            heard = None
    if heard is None:
        pieces = pauses.cut(frames)
        return text if len(pieces) == 1 else pauses.joined(frames, ask)
    return filled(frames, text, heard.get('words') or [], ask)
