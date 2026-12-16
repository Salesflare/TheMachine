"""Defaults for features that can be switched on or off in config."""

LAYER = 0

ON_BY_DEFAULT = frozenset({'ai_apps', 'ai_setup', 'ai_skills_mcp', 'goals', 'linkedin_reactions'})


def on(config, flag):
    """An explicit boolean overrides the default."""
    return (config or {}).get(flag, flag in ON_BY_DEFAULT) is True
