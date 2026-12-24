"""Someone who has OpenClaw may start a Machine that works without it, with the model and keys they set up there, after one yes
(./install.sh). OpenClaw's files are only read, and OpenClaw goes on as it is. A sign-in never comes along: two programs can't
share one, so a ChatGPT plan is signed in to here, and a Claude plan stays with its own `claude` program."""
import dataclasses

import chat_model
import model_fallback
from machine.credentials import openclaw_side
from machine.engine import own_ai, route


@dataclasses.dataclass
class Found:
    """What own_ai.choose() takes. entry: the settings of a provider the owner added themselves, without its key."""
    provider: str
    model: str
    key: str | None = dataclasses.field(default=None, repr=False)
    entry: dict | None = None

    def name(self):
        return own_ai.NAMES.get(self.provider, self.provider)


def there(config=None):
    """The main model of OpenClaw here and then its fallbacks, those that can come along. To be asked before own_place.enter()."""
    config = {**(config or {}), 'openclaw_config': str(openclaw_side.settings_file(config))}
    main, more = model_fallback.configured(config)
    first = one(config, main)
    return [first, *(found for ref in more if (found := one(config, ref)) and found.provider not in ('claude', 'chatgpt'))] if first else []


def one(config, ref):
    provider, _, model = ref.partition('@')[0].partition('/')
    if not provider or not model:
        return None
    if chat_model.claude_code(config, f'{provider}/{model}'):
        return Found('claude', model)
    settings = route.settings(config)
    entry = ((settings.get('models') or {}).get('providers') or {}).get(provider)
    if isinstance(entry, dict) and entry.get('baseUrl'):
        if entry.get('headers') or not route.own_entry(config, settings, entry, provider, model):  # a header may be a key as well
            return None
        rows = [row for row in entry.get('models') or [] if isinstance(row, dict) and row.get('id') == model]
        if any(row.get('headers') for row in rows):
            return None
        return Found(provider, model, route.secret(config, settings, entry.get('apiKey')) or None, {**{k: v for k, v in entry.items() if k != 'apiKey'}, 'models': rows})
    if provider == 'ollama':
        return Found(provider, model)
    if provider not in route.PROVIDERS:
        return None
    key = route.stored(config, settings, provider, route.PROVIDERS[provider][2])
    return Found(provider, model, key) if key else Found('chatgpt', model) if provider == 'openai' else None


def bring(config, found, ui, choose=None):
    """Tries each and uses it from now on: the first as the model, the others for when that one gives no answer. True when the first works."""
    choose = choose or own_ai.choose
    for at, this in enumerate(found):
        if this.provider == 'chatgpt':
            ui.say('\nYour ChatGPT plan needs a sign-in of its own here: in the dashboard, under Settings, Model.')
            return False
        ui.say(f'  Trying {this.name()} with one short question...')
        try:
            ui.say(f'  ✓ {this.name()} ({choose(config, this.provider, this.key, this.model, entry=this.entry, beside=at > 0)})')
        except own_ai.Refused as refused:
            ui.say(f'  ✗ {refused}')
            if not at:
                return False
    return bool(found)
