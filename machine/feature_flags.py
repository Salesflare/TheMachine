"""Defaults for features that can be switched on or off in config."""
import importlib

LAYER = 0

ON_BY_DEFAULT = frozenset({'admin', 'ai_apps', 'ai_calendar', 'ai_setup', 'ai_skills_mcp', 'ai_spoken_brief', 'android_assistant', 'careful_names', 'chat_reactions', 'chat_sticker_pick', 'chat_stretches',
                           'departures', 'detail_sources', 'do_it_quicker', 'goals', 'linkedin_reactions', 'linkedin_sequences', 'linkedin_welcome', 'main_chat',
                           'pdf_again', 'people_doubles', 'people_known', 'related_area', 'review_handled_next', 'review_who_next', 'robot_at_work', 'robot_moods',
                           'routines_by_default', 'search_time', 'signatures', 'steering', 'telegram_shared', 'voice_codex', 'whatsapp_voice_included'})


# Ask, a to-do's run and the live voice also look where they didn't yet: chats with other AIs, Admin, browsing (docs/configuration.md)
ALL_DATA = 'all_data'


# Our own engine (machine/engine) on a self-hosted Machine that says nothing about it, for every kind of work; OpenClaw stays for what it can't
# do. The same two in openclaw-plugin/route/model-route.ts (tests/test_own_engine_default.py)
EVERYONE = False  # until then only where FIRST is true
FIRST = 'own_loop_first'
OURS = frozenset({'own_loop', 'own_loop_browser', 'own_loop_through_openclaw'})


def first(config):
    """Whether this is a self-hosted Machine where our own engine is the default, whatever config.json says of `own_loop`."""
    config = config or {}
    return bool(config.get('database')) and not config.get('manage_url') and (EVERYONE or config.get(FIRST) is True)


def ours_by_default(config):
    """Whether our own engine works here because we chose so. False where config.json has `own_loop`: that is somebody's own choice."""
    return first(config) and 'own_loop' not in config


def voice_own(config):
    """Whether voice works here without OpenClaw (machine/voice/own_voice.py): only on a self-hosted Machine, a hosted one has its own way."""
    return on(config, 'voice_own') and not (config or {}).get('manage_url')


def waits(config):
    """Whether Chat isn't on by itself yet: on a hosted Machine with Included AI but without our own engine it would run on the small model only."""
    config = config or {}
    return bool(config.get('manage_url')) and not on(config, 'own_loop') and importlib.import_module('models').included(config)  # far above this one


def on(config, flag):
    """An explicit boolean overrides the default."""
    if flag == 'main_chat' and flag not in (config or {}) and waits(config):
        return False
    return (config or {}).get(flag, flag in ON_BY_DEFAULT or flag in OURS and ours_by_default(config)) is True


def linkedin_welcome_on(config):
    """The welcome can run under either flag, but an unset flag must not undo an explicit opt-out."""
    flags = ('linkedin_welcome', 'linkedin_sequences')
    explicit = [flag for flag in flags if flag in (config or {})]
    return any(on(config, flag) for flag in explicit or flags)
