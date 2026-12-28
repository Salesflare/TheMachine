"""Which settings are not as they came, by name only: so the team decides which ones people need, and which The Machine can
choose for them. A hosted Machine's agent asks for it for its health report; a self-hosted one sends it nowhere.

A name says that a setting differs from its default, never what it was set to. For a switch those are the same: one that is on by
default and named here is off. Compared by value: a choice that equals the default is not named, and neither is a time The Machine
moved by itself. Only names from NAMES, one each: never which connection, person or Fleet it is about. Left out are the ones that say
something about people or work (rules for a Fleet or Family, a connected AI's access, addresses, own words), and what only a
browser knows (light mode, the holiday look). Reads only."""
import json
import sqlite3

from machine import locale_prefs, notify, security_levels
from machine.app.recap_settings import RECAP_DEFAULT, recap_settings
from machine.fleet import meet
from machine.store import history
from machine.voice import voice_input
from timeutil import WORK_HOURS_DEFAULT, digest_floor, work_hours

DIGEST_DEFAULT = '08:30'  # App.hours
SECURITY = ('notify_text', 'save_logins', 'people_lookup', 'meet_asks', 'learnings', 'help_topics')
NAMES = (
    'work_days', 'work_from', 'work_until', 'snooze_time', 'digest_time', 'evening_time', 'recap', 'recap_time', 'time_format',
    *(f'notify_{kind}_{place}' for kind, places in notify.DEFAULTS.items() for place in places),
    'voice_engine', 'voice_accuracy', 'voice_language', 'talk_voice',
    'meet_minutes', 'meet_buffer', 'meet_prefer', 'meet_brand', 'take_line', 'history',
    'chat_model', 'chat_fast', 'codex_place', 'claude_place', 'try_next', 'family_invites', 'security_level',
    *SECURITY, 'learnings_auto', 'learnings_vote', 'error_reports')


def _rows(db, sql):
    """{key: value}, or {} without that table: this never makes one."""
    try:
        return dict(db.execute(sql).fetchall())
    except sqlite3.OperationalError:
        return {}


def _hours(config):
    hours = work_hours(config.get('work_hours'))
    digest = config.get('digest_at') or DIGEST_DEFAULT
    return {'work_days': hours['days'] != WORK_HOURS_DEFAULT['days'], 'work_from': hours['start'] != WORK_HOURS_DEFAULT['start'],
            'work_until': hours['end'] != WORK_HOURS_DEFAULT['end'], 'snooze_time': hours['morning'] != WORK_HOURS_DEFAULT['morning'],
            'digest_time': digest not in (DIGEST_DEFAULT, digest_floor(DIGEST_DEFAULT, hours)), 'evening_time': bool(config.get('evening_at'))}


def _from_config(config):
    recap, agents = recap_settings(config), config.get('agents') if isinstance(config.get('agents'), dict) else {}
    part = lambda name: agents.get(name) if isinstance(agents.get(name), dict) else {}  # noqa: E731
    return {'recap': not recap['enabled'], 'recap_time': any(recap[k] != RECAP_DEFAULT[k] for k in ('weekday', 'at')),
            'time_format': config.get('clock') in locale_prefs.CLOCKS and config['clock'] != 'auto',
            'chat_model': bool(config.get('chat_model')), 'chat_fast': bool(config.get('chat_fast')),
            'codex_place': bool(part('codex').get('env')), 'claude_place': bool(part('claude').get('session'))}


def _from_db(db, config):
    learnings = _rows(db, "SELECT key,value FROM team_learning_prefs WHERE key IN ('offer','auto','vote')")
    voice = _rows(db, 'SELECT key,value FROM voice_prefs')
    meets = _rows(db, 'SELECT key,value FROM meet_prefs')
    talk = [voice[k] for k in ('talk_voice', 'talk_voice_live') if k in voice]
    kept = notify.chosen(_rows(db, 'SELECT key,value FROM notify_prefs'))
    depths = _rows(db, 'SELECT account_id,depth_choice FROM history_backfill WHERE depth_choice IS NOT NULL')
    general = history.depth(config)
    return {**{f'notify_{kind}_{place}': kept[kind][place] != on for kind, places in notify.DEFAULTS.items() for place, on in places.items()},
            'voice_engine': voice.get('engine', 'auto') != 'auto', 'voice_language': bool(voice.get('language')),
            'voice_accuracy': voice.get('model', voice_input.default_model()) != voice_input.default_model(),
            'talk_voice': any(v != voice_input.TALK_VOICES[0] for v in talk),
            **{f'meet_{k}': k in meets and meets[k] != ({True: 'on'}.get(v) or str(v)) for k, v in meet.DEFAULTS.items()},
            'take_line': _rows(db, 'SELECT key,value FROM handoff_mail_prefs').get('take_line') == 'off',
            'history': any(history.depth(config, None, choice) != general for choice in depths.values()),
            'try_next': 'off' in _rows(db, 'SELECT name,value FROM try_state'),
            'family_invites': _rows(db, "SELECT key,value FROM fleet_meta WHERE key='family_invite_suggest'").get('family_invite_suggest') == 'false',
            'security_level': security_levels.label(db) == 'careful',  # its parts are named too; one changed alone is only named itself
            **{k: security_levels.pref(db, k) != security_levels.OWN[k][0] for k in SECURITY},
            # off along with the offer: that one is named, this one wasn't chosen
            'learnings_auto': learnings.get('auto', 'on') != 'on' and learnings.get('offer', 'on') != 'off',
            'learnings_vote': learnings.get('vote', 'on') in ('ask', 'off'),
            'error_reports': _rows(db, "SELECT key,value FROM error_feed_prefs WHERE key='on'").get('on') == 'off'}


def report(db, config):
    """The names of the settings that differ from their default, in the order of NAMES. `db`: a plain sqlite3 connection to the events
    database. A part that can't be read names nothing."""
    config, found = config if isinstance(config, dict) else {}, {}
    for read in (lambda: _hours(config), lambda: _from_config(config), lambda: _from_db(db, config)):
        try:
            found |= read()
        except (sqlite3.Error, ValueError, TypeError, KeyError, json.JSONDecodeError):
            continue
    return [name for name in NAMES if found.get(name) is True]
