"""Microsoft's Teams and To Do setup checks: whether + Add offers each consent, and what is missing."""
import types


def offered(config, service='teams'):
    """A hosted Machine needs its consent flag; a self-hosted Machine needs to be paired."""
    if config.get('todo_consent' if service == 'ms_todo' else 'teams_consent'):
        return True
    return not config.get('manage_url') and bool((config.get('credentials') or {}).get('fleet'))


def missing(config, account, plugin, error):
    """What the Teams account still needs, or '': its address, the broker, and a Microsoft sign-in for that address
    (Outlook's, or its own). plugin: onboarding's connector loader; error: the SetupError its sign-in raises."""
    if not account.get('email'):
        return 'email is not set'
    if account.get('transport') == 'broker' and not (config.get('microsoft_broker') or {}).get('url'):
        return 'microsoft_broker url is not set'
    if account.get('service') == 'ms_todo':
        return ''
    teams = plugin('teams')
    try:
        teams and teams.signin(config, account, types.SimpleNamespace(SourceError=error))
    except error:
        return 'no Microsoft sign-in for this address yet'
    return ''
