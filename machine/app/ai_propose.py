"""propose_routine and propose_setting: a connected AI proposes a routine or one of a few settings, and the owner's press
makes it so (docs/ai-connections.md, Proposing a routine or a setting). On unless ai_setup is false.

Neither changes anything. Each makes an ask (machine/store/ai_asks.py): its page says in plain words what would happen and has one
button, which does what the owner could do in The Machine themselves, through the same action and its checks.

SETTINGS is the whole list of what can be proposed. Never on it: a connected AI's access or expiry, Messages, the
security level, sending, sharing, the AI model, billing, and deleting or disconnecting anything."""
import datetime as dt

import i18n
from machine import locale_prefs
from machine import notify
from machine.todos import recurring
from machine.routines import lookups_again, offers as routine_offers
from machine.routines import templates as routine_templates
from machine.routines import triggers as routine_triggers
from machine.routines import core as routines
import timeutil
from machine.app import ai_connect
from machine.app.settings_actions import hours_settings, hours_to_save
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
STEP = 'The page shows exactly what would change, with one button. If they say no, call decline_suggestion with this id.'


# --- settings ------------------------------------------------------------------------------------------------------------

def _hour_value(values, key):
    if key == 'evening_at':
        return notify.evening_time(values['evening_at'], values['work_hours']['start'], values['work_hours']['end'])
    if key == 'days':
        return ', '.join(timeutil.DAY_NAMES[d - 1].capitalize() for d in sorted(values['work_hours']['days']))
    return values[key] if key in values else values['work_hours'][key]


def change_of(app, db, name, value):
    """(list of (label, now, to), owner action, args); the proposed setting first, then any changes it causes."""
    value = ' '.join(str(value).split())
    if name in HOURS:
        key, title = HOURS[name]
        args = {key: value}
        before, after = hours_settings(app.config, {}), hours_to_save(app.config, args)
        rows = [(title(), _hour_value(before, key), _hour_value(after, key))]
        for other, (k, label) in HOURS.items():
            old, new = _hour_value(before, k), _hour_value(after, k)
            if other != name and old != new:
                rows.append((label(), old, new))
        return rows, 'set_work_hours', args
    if name == 'language':
        code = locale_prefs.settings({'language': value})['language']
        return [(i18n.t('Language'), locale_prefs.LANGUAGES[locale_prefs.language()], locale_prefs.LANGUAGES[code])], 'set_locale', {'language': code}
    if name in NOTIFY:
        kind, channel = NOTIFY[name]
        if value.lower() not in ('on', 'off'):
            raise ValueError('value is on or off')
        words = {True: i18n.t('On'), False: i18n.t('Off')}
        on = value.lower() == 'on'
        return ([(f'{KIND_WORDS[kind]()}, {CHANNEL_WORDS[channel]()}', words[notify.prefs(db)[kind][channel]], words[on])], 'notify_set',
                {'kind': kind, 'channel': channel, 'on': on})
    raise ValueError('setting is one of: ' + ', '.join(SETTINGS))


class Setting:
    """Change one setting. what: {'setting', 'value'}."""

    @staticmethod
    def check(app, connection, what):
        if connection['level'] != 'draft' or what['setting'] not in SETTINGS:
            raise ValueError('Not a setting an AI can propose')

    @staticmethod
    def view(app, connection, what, db):
        rows, _, _ = change_of(app, db, what['setting'], what['value'])
        return {'title': i18n.t('Change a setting?'), 'changes': [[label, i18n.t('Now: {}', now), i18n.t('New: {}', to)]
                                                                 for label, now, to in rows], 'button': i18n.t('Change it')}

    @staticmethod
    def act(app, connection, what):
        with app.store.connect() as db:
            _, action, args = change_of(app, db, what['setting'], what['value'])
        app.action(action, args, owner_dashboard=True)


def setting(app, connection, name, value):
    """(propose_setting's answer, the words for its Activity line)."""
    if not str(value or '').strip():
        raise ValueError('Give the value it should get')
    current = timeutil.clock()
    with app.store.connect() as db:
        rows, _, _ = change_of(app, db, str(name or ''), value)
        label, now, to = rows[0]
        if now == to and len(rows) == 1:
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
    """(what it does, when, Routines preview if present), or None when the suggestion is gone."""
    name = key.removeprefix('routine:')
    if name in routine_offers.KEYS:
        view = routine_offers.view(db, app.config)
        if view and view['key'] == name:
            return f"{view['name']}: {view['what']}", rhythm(routine_templates.rule(name), app.routines_now().date(), routine_templates.AT), None
        return None
    rows = routines.view(db, ('suggested',), routine_id=name)
    if not rows or lookups_again.is_ours(rows[0]['origin']):
        return None
    row = rows[0]
    app.routine_view_words(row)
    when = (i18n.t('When {}', routine_triggers.describe(row['trigger'])) if row['trigger']
            else rhythm(row['rule'], dt.date.fromisoformat(row['anchor']), row['at']))
    preview = {k: row[k] for k in ('name', 'instructions', 'rule', 'anchor', 'at', 'trigger', 'why', 'steps')}
    preview['preview'] = row['test'] or next(iter(row['runs']), None)
    return f"{row['name']}: {row['instructions']}", when, preview


class Routine:
    """Add a routine. what: {'words'}, as typed under New routine, or {'suggestion'}, one The Machine suggested."""

    @staticmethod
    def check(app, connection, what):
        if connection['level'] != 'draft':
            raise ValueError('Needs Read & edit')
        app.ai_routines_seen(connection)  # only a connection that sees Work and Personal

    @staticmethod
    def parts(app, db, what):
        if 'words' in what:
            return (*read(app, what['words']), None)
        found = suggested(app, db, what['suggestion'])
        if not found:
            raise ValueError('No such suggestion any more')
        return found

    @staticmethod
    def view(app, connection, what, db):
        try:
            does, when, preview = Routine.parts(app, db, what)
        except ValueError:
            return {}  # gone meanwhile: the page says the link no longer works
        return {'title': i18n.t('Add this routine?'), **({'routine': preview} if preview else {'lines': [when, does]}),
                'button': i18n.t('Add routine')}

    @staticmethod
    def act(app, connection, what):
        if 'words' in what:
            app.action('routine_new', {'words': what['words']}, owner_dashboard=True)
            return
        name = what['suggestion'].removeprefix('routine:')
        if name in routine_offers.KEYS:
            app.action('routine_offer', {'key': name, 'choice': 'yes'}, owner_dashboard=True)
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
    with app.store.connect() as db:
        does, when, _ = Routine.parts(app, db, what)
        out = ai_connect.made(app, connection, 'routine', what, db, timeutil.clock(), STEP, back='', does=does, when=when)
    return out, i18n.t('“{}”', does[:80])


ai_asks.KINDS.update(setting=Setting, routine=Routine)
