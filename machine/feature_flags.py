"""Defaults for features that can be switched on or off in config."""
LAYER = 0

ON_BY_DEFAULT = frozenset({'ai_apps', 'ai_calendar', 'ai_setup', 'ai_skills_mcp', 'ai_spoken_brief', 'goals',
                           'linkedin_reactions', 'linkedin_sequences', 'linkedin_welcome', 'review_handled_next', 'review_who_next',
                           'robot_at_work', 'whatsapp_voice_included'})


def on(config, flag):
    """An explicit boolean overrides the default."""
    return (config or {}).get(flag, flag in ON_BY_DEFAULT) is True


def linkedin_welcome_on(config):
    """The welcome can run under either flag, but an unset flag must not undo an explicit opt-out."""
    flags = ('linkedin_welcome', 'linkedin_sequences')
    explicit = [flag for flag in flags if flag in (config or {})]
    return any(on(config, flag) for flag in explicit or flags)
