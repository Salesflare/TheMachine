"""What a trial (trial.py) costs, and the one rule on it: a trial that runs by itself costs at most LIMIT by its own estimate.

Purse keeps that count. Before each call it says how long the answer may be with what is left, and refuses a call that no longer fits
(`dear`); after each it counts what the provider says was used. So on a dear model the look on the web is left out, and the long
text is halved until it fits. A trial the owner starts has no limit, and neither has one on a plan or on a model on their own network,
which cost nothing per word."""
from __future__ import annotations

import re

LIMIT = 0.10  # dollars
UNKNOWN = (10, 50)  # dollars per million tokens, in and out, for a model whose price nobody says: as dear as the dearest one people usually pick
# List prices read on 2026-12-27, the dearest of each family. Only for a limit: never shown
PRICES = [(re.compile(name), price) for name, price in (
    (r'gpt-5[.\d]*-pro', (30, 180)), (r'gpt-.*astra', (10, 50)), (r'gpt-5\.[56](-sol.*)?$', (5, 30)), (r'gpt-6[.\d]*-sol', (2, 10)), (r'gpt-.*(terra|luna|mini|nano)', (2, 12)),
    (r'claude-opus-5-[56]', (4, 20)), (r'gemini-.*flash', (1.5, 9)), (r'gemini-', (4, 20)), (r'(mistral|ministral|codestral|magistral|devstral)-', (2, 8)))]
WEB = (9_000, 500, 0.01)  # tokens in and out of one look on the web, and what the look itself costs
MOST = 8_000  # tokens of one answer
FEWEST = 300  # tokens an answer needs, some thinking included


def _pair(price):
    price = price if isinstance(price, dict) else {}
    pair = price.get('input'), price.get('output')
    return pair if all(type(n) in (int, float) and n > 0 for n in pair) else None  # OpenClaw writes 0 where nobody filled it in


def rate(way, found, settings, at_home, plan=False):
    """(in, out) in dollars per token, or None where words cost nothing. found: trial.server's, with `price` where the provider's list has
    it and `here` when it is a program people run themselves. settings: openclaw.json, whose entry of a model may have its `cost`."""
    if plan or at_home and (way.api == 'ollama' or found.get('api') == 'ollama' or found.get('here')):
        return None
    entry = ((settings.get('models') or {}).get('providers') or {}).get(way.provider)
    listed = next((m for m in (entry or {}).get('models') or () if isinstance(m, dict) and m.get('id') == way.model), {}) if isinstance(entry, dict) else {}
    price = _pair(found.get('price')) or _pair(listed.get('cost')) or (way.kind() and next((p for name, p in PRICES if name.match(way.model)), None)) or UNKNOWN
    return price[0] / 1e6, price[1] / 1e6


class Purse:
    """rate None: without a limit."""

    def __init__(self, rate=None, limit=LIMIT):
        self.rate, self.left = rate, limit

    def answer(self, tokens, rounds=1):
        """How long an answer may be after this many tokens in each round, 0 when it doesn't fit any more."""
        if not self.rate:
            return MOST
        room = int((self.left - tokens * rounds * self.rate[0]) / rounds / self.rate[1])
        return min(MOST, room) if room >= FEWEST else 0

    def used(self, tokens_in, tokens_out):
        if self.rate:
            self.left -= tokens_in * self.rate[0] + tokens_out * self.rate[1]

    def looks(self):
        """Whether one look on the web still fits; what the look itself costs is taken off here."""
        if self.rate and self.left < WEB[0] * self.rate[0] + WEB[1] * self.rate[1] + WEB[2]:
            return False
        self.left -= WEB[2]
        return True

    def text(self, most, keep):
        """The longest text, `most` tokens halved as often as it takes, that leaves `keep` (tokens in, tokens out) for what comes after it."""
        while self.rate and most and self.left - keep[0] * self.rate[0] - keep[1] * self.rate[1] < most * self.rate[0] + FEWEST * self.rate[1]:
            most //= 2
        return most
