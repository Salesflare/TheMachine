"""What a model costs when nobody says: list prices by family, only for limits (machine/engine/trial_price.py, machine/admin/cost.py). Never shown."""
import re

LAYER = 0  # a leaf
UNKNOWN = (10, 50)  # dollars per million tokens, in and out, for a model whose price nobody says: as dear as the dearest one people usually pick
# List prices read on 2026-12-27, the dearest of each family
PRICES = [(re.compile(name), price) for name, price in (
    (r'gpt-5[.\d]*-pro', (30, 180)), (r'gpt-.*astra', (10, 50)), (r'gpt-5\.[56](-sol.*)?$', (5, 30)), (r'gpt-6[.\d]*-sol', (2, 10)), (r'gpt-.*(terra|luna|mini|nano)', (2, 12)),
    (r'claude-opus-5-[56]', (4, 20)), (r'gemini-.*flash', (1.5, 9)), (r'gemini-', (4, 20)), (r'(mistral|ministral|codestral|magistral|devstral)-', (2, 8)))]
