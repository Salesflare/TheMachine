"""A phone that sends through The Machine app (machine/sources/phone_app.py) has no OpenClaw: its own words for the codes
the OpenClaw path also gives (onboarding.setup_problem and hint, which show onboarding.ERRORS and HINTS for the rest).
Imports nothing: the installer loads onboarding before it checks the time zone."""

TRANSPORT = 'app-feed'  # an Android account whose notifications come from The Machine's own app
ERRORS = {'android_offline': ('Your phone isn’t sending', 'open The Machine app on it and check that notification access is on',
                              'android#phone-not-connected')}


def own_errors(account, errors):
    return ERRORS if (account or {}).get('transport') == TRANSPORT else errors


def own_hints(account, hints):
    return tuple((code, words[1]) for code, words in own_errors(account, {}).items()) + tuple(hints)
