"""Speech cut at its pauses, for a model that does better with one stretch at a time (docs/voice.md): the small one here (tiny.py) writes one
language at a time."""
from __future__ import annotations

import array
import math
from concurrent.futures import ThreadPoolExecutor

RATE = 16000
FRAME = RATE // 50        # 20 ms
PAUSE = 0.4               # seconds of quiet that count as a pause
SHORTEST = 2.5            # seconds: no piece shorter, a model gets more words wrong with little around them
LONGEST = 25              # seconds without a pause: cut where it is quietest
AT_ONCE = 3


def _loudness(sound):
    return [math.sqrt(sum(x * x for x in sound[at:at + FRAME:2]) * 2 / FRAME) for at in range(0, len(sound) - FRAME + 1, FRAME)]


def still(frames):
    """Whether nothing in it stands out from the room: under 80 ms, in all, clearly louder than its quietest tenth. A click isn't speech."""
    loud = _loudness(array.array('h', frames))
    floor = sorted(loud)[len(loud) // 10] if loud else 0
    return sum(level > max(60, floor * 3) for level in loud) < 4


def cut(frames, pause=PAUSE):
    """The pieces of 16 kHz mono 16-bit sound, in order, with nothing left out: cut in the middle of each pause (seconds of quiet)."""
    sound = array.array('h', frames)
    loud = _loudness(sound)
    if len(sound) < 2 * SHORTEST * RATE or not loud:
        return [frames]
    by_level = sorted(loud)
    low, high = by_level[len(loud) // 10], by_level[len(loud) * 95 // 100]
    # Above this room's own noise and well below the speech; hardly any quiet in it: `low` is speech as well
    quiet = max(min(low * 2.5, high * 0.35), min(high * 0.12, low * 8), 30)
    cuts, since = [], None
    for at, level in enumerate([*loud, math.inf]):
        if level < quiet:
            since = at if since is None else since
            continue
        if since and at < len(loud) and (at - since) * FRAME >= pause * RATE:
            middle = (since + at) // 2 * FRAME
            if middle - (cuts[-1] if cuts else 0) >= SHORTEST * RATE and len(sound) - middle >= SHORTEST * RATE:
                cuts.append(middle)
        since = None
    pieces = []
    for start, end in zip([0, *cuts], [*cuts, len(sound)], strict=True):
        while end - start > (LONGEST + 5) * RATE:
            first = (start + (LONGEST - 10) * RATE) // FRAME
            best = min(range(first, (start + LONGEST * RATE) // FRAME), key=lambda n: sum(loud[n:n + 10]))
            pieces.append((start, (best + 5) * FRAME))
            start = (best + 5) * FRAME
        pieces.append((start, end))
    return [sound[start:end].tobytes() for start, end in pieces]


def joined(frames, ask):
    """ask(piece) for each piece, a few at once: their texts as one. One that fails fails the whole clip (its error goes on)."""
    pieces = cut(frames)
    if len(pieces) == 1:
        return ask(frames)
    with ThreadPoolExecutor(AT_ONCE, thread_name_prefix='voice') as pool:
        return ' '.join(text for text in (str(said or '').strip() for said in pool.map(ask, pieces)) if text)
