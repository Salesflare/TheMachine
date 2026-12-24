"""Defaults for features that can be switched on or off in config."""
from machine import services

LAYER = 0

ON_BY_DEFAULT = frozenset({'ai_apps', 'ai_calendar', 'ai_setup', 'ai_skills_mcp', 'ai_spoken_brief', 'goals',
                           'linkedin_reactions', 'linkedin_sequences', 'linkedin_welcome', 'review_who_next', 'whatsapp_voice_included'})


def on(config, flag):
    """An explicit boolean overrides the default."""
    return (config or {}).get(flag, flag in ON_BY_DEFAULT) is True


def service_on(config, service):
    """Whether a service may be added: True unless its row names a flag that is off (machine/services.py `flag`)."""
    flag = (services.SERVICES.get(service) or {}).get('flag')
    return not flag or on(config, flag)


def linkedin_welcome_on(config):
    """The welcome can run under either flag, but an unset flag must not undo an explicit opt-out."""
    flags = ('linkedin_welcome', 'linkedin_sequences')
    explicit = [flag for flag in flags if flag in (config or {})]
    return any(on(config, flag) for flag in explicit or flags)
