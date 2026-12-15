"""propose_routine and propose_setting: a connected AI proposes a routine or one of a few settings, and the owner's press
makes it so (docs/ai-connections.md, Proposing a routine or a setting). Off until the ai_setup flag is true.

Neither changes anything. Each makes an ask (machine/store/ai_asks.py): its page says in plain words what would happen and has one
button, which does what the owner could do in The Machine themselves, through the same action and its checks.

SETTINGS is the whole list of what can be proposed. Never on it: a connected AI's access or expiry, Messages, the
security level, sending, sharing, the AI model, billing, and deleting or disconnecting anything."""
import datetime as dt
import json

import i18n
import locale_prefs
import notify
import recurring
import routine_offers
import routine_templates
import routine_triggers
import routines
import timeutil
from machine.app import ai_connect
from machine.app.settings_actions import hours_settings
from machine.store import ai_asks

# name -> (what + hours_settings and set_hours call it, its words on the page)
HOURS = {'timezone': ('timezone', lambda: i18n.t('Time zone')), 'morning_summary': ('digest_at', lambda: i18n.t('Morning summary')),
         'evening_summary': ('evening_at', lambda: i18n.t('Evening summary')), 'work_days': ('days', lambda: i18n.t('Work days')),
         'work_start': ('start', lambda: i18n.t('Work hours start')), 'work_end': ('end', lambda: i18n.t('Work hours end')),
         'day_start': ('morning', lambda: i18n.t('Morning starts'))}
KIND_WORDS = {'todo': lambda: i18n.t('New to-dos'), 'result': lambda: i18n.t('Results'), 'reminder': lambda: i18n.t('Reminders'),
              'digest': lambda: i18n.t('Morning summary'), 'evening': lambda: i18n.t('Evening summary')}
CHANNEL_WORDS = {'phone': lambda: i18n.t('Phone'), 'desktop': lambda: i18n.t('Desktop'), 'telegram': lambda: 'Telegram', 'email': lambda: i18n.t('Email')}
NOTIFY = {f'notify_{kind}_{channel}': (kind, channel) for kind, channels in notify.DEFAULTS.items() for channel in channels}
SETTINGS = (*HOURS, 'language', *NOTIFY)
STEP = 'The page shows exactly what would change, with one button.'


# --- settings ------------------------------------------------------------------------------------------------------------

def _hours(config, changes):
    """The hours' settings after these changes, as set_hours would save them."""
    values = hours_settings(config, changes)
    values['digest_at'] = timeutil.digest_floor(values['digest_at'], values['work_hours'])
    return values


def _hour_value(config, values, key):
    if key == 'evening_at':
        return notify.evening_time(values['evening_at'], values['work_hours']['start'], values['work_hours']['end'])
    if key == 'days':
        return ', '.join(timeutil.DAY_NAMES[d - 1].capitalize() for d in sorted(values['work_hours']['days']))
    return values[key] if key in values else values['work_hours'][key]


def change_of(app, db, name, value):
    """(label, now, to, the action that does it, its args) for a setting; a ValueError says what is wrong."""
    value = ' '.join(str(value).split())
    if name in HOURS:
        key, label = HOURS[name]
        args = {key: value}
        return label(), _hour_value(app.config, _hours(app.config, {}), key), _hour_value(app.config, _hours(app.config, args), key), 'set_work_hours', args
    if name == 'language':
        code = locale_prefs.settings({'language': value})['language']
        return i18n.t('Language'), locale_prefs.LANGUAGES[locale_prefs.language()], locale_prefs.LANGUAGES[code], 'set_locale', {'language': code}
    if name in NOTIFY:
        kind, channel = NOTIFY[name]
        if value.lower() not in ('on', 'off'):
            raise ValueError('value is on or off')
        words = {True: i18n.t('On'), False: i18n.t('Off')}
        on = value.lower() == 'on'
        return (f'{KIND_WORDS[kind]()}, {CHANNEL_WORDS[channel]()}', words[notify.prefs(db)[kind][channel]], words[on], 'notify_set',
                {'kind': kind, 'channel': channel, 'on': on})
    raise ValueError('setting is one of: ' + ', '.join(SETTINGS))


class Setting:
    """Change one setting. what: {'setting', 'value'}."""

    @staticmethod
    def check(app, connection, what):
        if connection['level'] != 'draft' or what['setting'] not in SETTINGS:
            raise ValueError('Not a setting an AI can propose')

    @staticmethod
    def view(app, connection, what):
        with app.store.connect() as db:
            label, now, to, _, _ = change_of(app, db, what['setting'], what['value'])
        return {'title': i18n.t('Change a setting?'), 'lines': [label, i18n.t('Now: {}', now), i18n.t('New: {}', to)], 'button': i18n.t('Change it')}

    @staticmethod
    def act(app, connection, what):
        with app.store.connect() as db:
            _, _, _, action, args = change_of(app, db, what['setting'], what['value'])
        app.action(action, args, owner_dashboard=True)


def setting(app, connection, name, value):
    """(propose_setting's answer, the words for its Activity line)."""
    if not str(value or '').strip():
        raise ValueError('Give the value it should get')
    current = timeutil.clock()
    with app.store.connect() as db:
        label, now, to, _, args = change_of(app, db, str(name or ''), value)
        if now == to:
            late = ' The morning summary never goes before the morning starts (day_start).' if name == 'morning_summary' else ''
            raise ValueError(f'It is {now} already.{late}')
        out = ai_connect.made(app, connection, 'setting', {'setting': name, 'value': str(value)}, db, current, STEP, back='', setting=label, now=now, to=to)
    return out, label


# --- routines ------------------------------------------------------------------------------------------------------------

def rhythm(rule, anchor, at):
    """When a routine runs, in words: every 3 hours, weekly on Monday at 09:00."""
    rule = routines.clean_rule(rule)
    if routines.hourly(rule):
        n = routines.hours(rule)
        return i18n.t('Every hour') if n == 1 else i18n.t('Every {} hours', n)
    words = recurring.describe(rule, recurring.anchor_for(rule, anchor))
    return i18n.t('{} at {}', words[:1].upper() + words[1:], at)


def read(app, words):
    """What a routine in these words does and when, as + New routine reads them, without making it."""
    today = app.routines_now().date()
    got = app.routine_trigger_read(words) or routines.read(words, today)
    if got.get('trigger'):
        return got['instructions'], i18n.t('When {}', routine_triggers.describe(got['trigger']))
    return got['instructions'], rhythm(got['rule'], got.get('anchor') or today, got.get('at') or routines.DEFAULT_AT)


def suggested(app, db, key):
    """(what it does, when) of one of The Machine's own suggestions (offers.py's routine:<id>), or None when it is gone."""
    name = str(key or '').removeprefix('routine:')
    if name in routine_offers.KEYS:
        view = routine_offers.view(db)
        return (f"{view['name']}: {view['what']}", rhythm(routine_templates.rule(name), app.routines_now().date(), routine_templates.AT)) if view and view['key'] == name else None
    row = db.execute("SELECT name,instructions,rule,anchor,at,trigger FROM routines WHERE id=? AND state='suggested'", (name,)).fetchone()
    if not row:
        return None
    if row['trigger']:
        return f"{row['name']}: {row['instructions']}", i18n.t('When {}', routine_triggers.describe(json.loads(row['trigger'])))
    return f"{row['name']}: {row['instructions']}", rhythm(json.loads(row['rule']), dt.date.fromisoformat(row['anchor']), row['at'])


class Routine:
    """Add a routine. what: {'words'}, as typed under New routine, or {'suggestion'}, one The Machine suggested."""

    @staticmethod
    def check(app, connection, what):
        if connection['level'] != 'draft':
            raise ValueError('Needs Read & edit')
        app.ai_routines_seen(connection)  # only a connection that sees Work and Personal

    @staticmethod
    def parts(app, what):
        if 'words' in what:
            return read(app, what['words'])
        with app.store.connect() as db:
            found = suggested(app, db, what['suggestion'])
        if not found:
            raise ValueError('No such suggestion any more')
        return found

    @staticmethod
    def view(app, connection, what):
        try:
            does, when = Routine.parts(app, what)
        except ValueError:
            return {}  # gone meanwhile: the page says the link no longer works
        return {'title': i18n.t('Add this routine?'), 'lines': [when, does], 'button': i18n.t('Add routine')}

    @staticmethod
    def act(app, connection, what):
        if 'words' in what:
            app.action('routine_new', {'words': what['words']}, owner_dashboard=True)
            return
        name = what['suggestion'].removeprefix('routine:')
        if name in routine_offers.KEYS:
            app.action('routine_template', {'key': name}, owner_dashboard=True)
        else:
            app.action('routine_accept', {'id': name}, owner_dashboard=True)


def routine(app, connection, words=None, suggestion=None):
    """(propose_routine's answer, the words for its Activity line)."""
    words = ' '.join(str(words or '').split())
    if bool(words) == bool(suggestion):
        raise ValueError("Give words (what it does and when, as the owner said it) or suggestion (a suggestion's id)")
    if len(words) > routines.INSTRUCTIONS_MAX:
        raise ValueError(f'At most {routines.INSTRUCTIONS_MAX} characters')
    app.ai_routines_seen(connection)
    what = {'words': words} if words else {'suggestion': str(suggestion)}
    does, when = Routine.parts(app, what)
    with app.store.connect() as db:
        out = ai_connect.made(app, connection, 'routine', what, db, timeutil.clock(), STEP, back='', does=does, when=when)
    return out, i18n.t('“{}”', does[:80])


ai_asks.KINDS.update(setting=Setting, routine=Routine)
