"""Which model Admin reads with, and what that costs on a key the owner pays by use.

Nobody's own key pays more than about ALONE for something that came on by itself. So on such a key Admin reads by itself only with a small model whose
answers evals/admin-papers has: OpenAI's (models.small_model) and KEY_SMALL's. On any other the page says what it would cost and has a button, for the first
reading and for new mail alike (agree); choosing another main model asks again. A plan, Included AI and a model at home cost nothing per word."""
import ipaddress
import re
import urllib.parse

import chat_model
import models
from machine import model_prices
from machine.admin import pace, papers

ALONE = 1.5    # dollars, for all of papers.TOKENS_ALL
AGREED = 'agreed'
DEAR = 'dear'  # the small model that another one answered for
# The main model's name on that key: the small one of the same maker. Dollars per million tokens, in and out: 0.10 and 0.50 for each (2026-12-31).
# Not Google's: gemini-3.5-flash-lite at 0.30 and 2.50 comes to more than ALONE
KEY_SMALL = (('anthropic/', 'anthropic/claude-haiku-5-5', 'off'), ('openrouter/anthropic/', 'openrouter/anthropic/claude-haiku-5.5', 'off'), ('openrouter/openai/', 'openrouter/openai/gpt-6-luna', 'low'))
# The dearest of each family, beside the list the app passes in (machine/model_prices.py)
PRICES = [(re.compile(name), price) for name, price in ((r'claude-opus-', (5, 25)), (r'claude-sonnet-', (3, 15)), (r'claude-haiku-', (1, 5)), (r'claude-fable-', (10, 50)))]
A_MONTH = 300_000  # tokens new mail takes, about: ten thousand a day


def _home(config, ref):
    """Whether this model runs on the owner's own network."""
    provider = ref.partition('/')[0]
    entry = ((models._openclaw_json(config).get('models') or {}).get('providers') or {}).get(provider)
    host = urllib.parse.urlsplit(str((entry or {}).get('baseUrl') or '')).hostname if isinstance(entry, dict) else None
    if not host:
        return provider == 'ollama'
    try:
        return ipaddress.ip_address(host).is_private
    except ValueError:
        return host == 'localhost' or host.endswith('.local')


at_home = _home


def free(config, usage, ref):
    """Whether words cost nothing: a plan, Included AI, a model at home."""
    return models.included(config) or chat_model.claude_code(config, ref) or pace.own_plan(config, usage) or models.oauth_configured(config, ref) or _home(config, ref)


def reader(config, usage, agreed='', dear='', asked=False):
    """(model, thinking) Admin reads with, or None: it would cost the owner too much without their word. agreed: the main model they said yes to; dear: a
    small one that isn't what answers; asked: the owner wants this one call."""
    main = models.openclaw_model(config) or ''
    small = models.small_model(config) or next(((ref, think) for of, ref, think in KEY_SMALL if main.startswith(of) and chat_model.allowed(config, ref)), None)
    if small and small[0] != dear:
        return small
    if asked or agreed and agreed == main or main and free(config, usage, main):
        return '/'.join(models.background_model(config) or ()) or None, None
    return None


def other(used, ref):
    """Whether another model than this one answered: a fallback of the provider's."""
    name = ref.rpartition('/')[2]
    return any(u.get('model') and name not in str(u['model']) for u in used)


def listed(config, ref, prices=()):
    """(in, out) in dollars per million tokens of this model: what the owner's settings say, else its family's; None when nobody says."""
    name = ref.rpartition('/')[2].replace('.', '-') if '/claude-' in ref else ref.rpartition('/')[2]
    entry = models._provider_model(config, ref) or {}
    own = entry.get('cost') if isinstance(entry.get('cost'), dict) else {}
    price = tuple(own.get(k) or 0 for k in ('input', 'output'))  # OpenClaw writes 0 where nobody filled it in
    return price if all(price) else next((p for of, p in (*prices, *PRICES) if of.match(name)), None)


def price(config, ref):
    """The same, for a purse: Included AI's two at their list price, and the dearest people usually pick for one nobody has a price of."""
    if models.included(config) or any(ref == small for _, small, _ in KEY_SMALL):
        return (0.1, 0.5) if 'luna' in ref or 'haiku' in ref else (1, 5)
    return listed(config, ref, model_prices.PRICES) or model_prices.UNKNOWN


def offer(config, left, prices=()):
    """What reading on the main model costs, in whole dollars at most: {'first', 'month'}; without them when nobody says its price. left: tokens the first
    reading may still take, 0 once it is over ('over'). Half of the tokens are answers in evals/admin-papers."""
    main = models.openclaw_model(config) or ''
    if not main:
        return None
    ref = '/'.join(models.background_model(config) or ()) or main
    price = listed(config, ref, prices)
    over = {} if left else {'over': True}
    if not price:
        return over
    dollars = lambda tokens: max(1, -(-tokens * sum(price) // 2_000_000))  # noqa: E731
    return {**over, 'first': int(dollars(left)), 'month': int(dollars(A_MONTH))}


def agree(db, config, stamp):
    """The owner's yes, for the main model of now. In a write transaction."""
    papers.state(db, AGREED, models.openclaw_model(config) or '')
    papers.state(db, 'begins', f'{stamp} {stamp}')
