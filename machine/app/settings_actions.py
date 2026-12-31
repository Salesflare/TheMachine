"""The dashboard's Settings actions (App.action): own addresses and domains, Look up work contacts, agents, tips,
region, work hours, security levels, how the owner writes, a connector's sync and model usage. Moved out of
assistant.App's action as is. A mixin of assistant.App (APP_MIXINS)."""
import datetime as dt
import json
import re
import sqlite3
import time

from machine.runs import activity
from machine.runs import activity_log
from machine.runs import todo_worth
from machine.agents import jobs as agent_jobs
from machine.sources import enrichment
from machine import error_feed
from machine.fleet import core as fleet
import help_topics
from machine import load_speed
from machine import locale_prefs
from machine import ai_training, fast_paths, openclaw_cli, openclaw_off, run_counts, speed_days, work_report
from machine.app.card_chat import save_hours
from machine.config import LOG
from machine.faults import code_version, running_release
from machine.delivery.push import setup_hints
from machine.sources.scope_check import scope_hints
from machine.store import review_missed
from machine.model_usage import telegram_on, usage_status, use_model_reset
from machine import notify
from machine import own_addresses
from machine import security_levels
from machine.learning import help_improve, team_learnings
from timeutil import hour_minute, digest_floor, local_tz, now, set_timezone, set_work_hours, WORK_HOURS, work_hours, WORK_HOURS_DEFAULT, zone, zone_name
from machine.owner_error import OwnerError


def hours_settings(config, changes):
    """`timezone`, `digest_at`, `evening_at` (None: 15 minutes before the end of the hours) and `work_hours` after
    `changes` (any of those,
    or the work_hours keys days/start/end/morning at the top level), checked; a ValueError says what is wrong."""
    current = {**WORK_HOURS_DEFAULT, **(config.get('work_hours') or {})}
    nested = changes.get('work_hours') if isinstance(changes.get('work_hours'), dict) else {}
    merged = {**current, **nested, **{k: changes[k] for k in WORK_HOURS_DEFAULT if changes.get(k) is not None}}
    asked = str(changes.get('timezone') or config.get('timezone') or getattr(local_tz(), 'key', '') or 'UTC').strip()
    zone = zone_name(asked)  # an old name (America/Buenos_Aires) by the zone it links to
    if not zone:
        raise ValueError(f'Unknown time zone {asked!r}; use a name like Europe/Brussels or America/New_York') from None
    digest = '%02d:%02d' % hour_minute(changes.get('digest_at') or config.get('digest_at') or '08:30', 'The digest time')
    evening = changes['evening_at'] if 'evening_at' in changes else config.get('evening_at')
    evening = '%02d:%02d' % hour_minute(evening, 'The evening digest time') if evening else None
    return {'timezone': zone, 'digest_at': digest, 'evening_at': evening, 'work_hours': work_hours(merged)}


def hours_to_save(config, changes):
    values = hours_settings(config, changes)
    values['digest_at'] = digest_floor(values['digest_at'], values['work_hours'])
    return values


def activity_report(db, timezone=None, current=None):
    """Per local day, the last 7 days: plain counts of what the owner did (to-dos shown and opened, Do it, Send,
    sent, Mark done, Not needed, snoozed, chat messages, visits, active hours, to-dos closed by itself and those opened again,
    to-dos closed or left open after the owner wrote there themselves), for the hosted health report next to
    first_cards_report, and `owner`: the hours the owner last used it and last handled a to-do. Counts and those two
    dates only, never content (machine/runs/activity.py). With them, `load`: how fast the dashboard opened per
    day and kind, as count, median and p90 (machine/load_speed.py), and `work`: how the background jobs went in the last 24
    hours (machine/work_report.py, for the cloud's daily check). `todo_runs`: how the to-do runs went and what the owner did
    with them, in whole numbers per engine (machine/run_counts.py). `speed`: how fast its own work went per day, and a rough
    size class (machine/speed_days.py). `fast_paths`: how often each quick way to a draft was tried and worked, and the fixed
    words for why not (machine/fast_paths.py). `review_missed`: one set of whole numbers, how many messages reviews missed while long
    answers were cut (machine/store/review_missed.py). `db`: a plain sqlite3 connection to the events database."""
    tz = zone(timezone, getattr(local_tz(), 'key', 'UTC')) if timezone else local_tz()
    current = current or now()
    return {**activity.report(db, tz, current), 'load': load_speed.report(db, activity.local(current, tz).date().isoformat()),
            'work': work_report.report(db, current), 'todo_runs': run_counts.report(db, tz, current),
            'speed': speed_days.report(db, current), 'fast_paths': fast_paths.days(db, (dt.date.fromisoformat(current[:10]) - dt.timedelta(days=speed_days.DAYS - 1)).isoformat()), 'review_missed': review_missed.counted(db)}


def todo_worth_report(db, timezone=None, current=None):
    """Per week, how many to-dos were made, worth it and dismissed, by where they came from and what made them: counts only
    (machine/runs/todo_worth.py). Apart from activity_report: a hosted Machine's agent asks for it only once the control plane says so.
    `db`: a plain sqlite3 connection to the events database."""
    return todo_worth.report(db, zone(timezone, getattr(local_tz(), 'key', 'UTC')) if timezone else local_tz(), current or now())


class SettingsActionsApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'set_voice': 'set_voice_action', 'security_level': 'security_action',
               'security_setting': 'security_action', 'own_address': 'own_address_action',
               'own_domain': 'own_domain_action', 'set_people_lookup': 'set_people_lookup_action',
               'set_agents': 'set_agents_action', 'tip_done': 'tip_done_action', 'whats_new_seen': 'whats_new_seen_action', 'done_milestone_seen': 'done_milestone_seen_action',
               'load_speed': 'load_speed_action',
               'set_locale': 'set_locale_action',
               'connector_sync': 'connector_sync_action', 'connector_contact_sync': 'connector_sync_action', 'set_work_hours': 'set_work_hours_action',
               'model_usage_refresh': 'model_usage_action', 'model_reset': 'model_usage_action',
               'ai_training_done': 'ai_training_done_action',
               # LEARNING_ACTIONS less missed_work_label (MissedWorkApp)
               **dict.fromkeys(('learnings_share', 'learnings_withdraw', 'learnings_later', 'learnings_never',
                                'set_learnings_vote', 'learnings_votes_decide', 'set_help_improve', 'set_help_topics', 'set_error_reports',
                                'set_learnings_auto', 'set_learnings_offer'), 'learnings_action')}

    def set_voice_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner edits how they write, in Settings')
        self.store.save_voice(args.get('channel'), args.get('text'), 'owner')
        return {'voices': self.store.voices()}

    def security_action(self, name, args, owner_dashboard=False):
        # Settings, Security (machine/security_levels.py)
        if not owner_dashboard:
            raise OwnerError('Only the owner changes security settings, in Settings on the dashboard')
        with self.store.connect() as db:
            if name == 'security_level':
                rules = security_levels.apply(db, str(args.get('level') or ''))
            else:
                rules = []
                security_levels.set_pref(db, str(args.get('key') or ''), str(args.get('value') or ''))
        for ref, kind, rule in rules:
            if ref and self.fleet:
                self.fleet.set_rule(ref, security_levels.ALL, kind, rule)
        if name == 'security_level' and self.fleet:  # the Network switches follow the level now, not on the next round
            try:
                self.fleet.network_defaults()
            except Exception as error:  # noqa: BLE001 - the next Network round sets them
                LOG.info('network defaults after a level change failed error=%s', type(error).__name__)
        return {'security': self.security_view(), 'lookups': self.lookups_view(), 'team_learnings': self.learnings_view()}

    def own_address_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner confirms or removes their addresses, in Settings')
        with self.store.connect() as db:
            own_addresses.choose(db, args.get('address'), str(args.get('choice') or ''), now(), self.config)
        self.graph_dirty.set()  # who counts as the owner changed: the graph follows within a minute
        return {'own_addresses': self.own_addresses_view()}

    def own_domain_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner changes their company’s domains, in Settings')
        with self.store.connect() as db:
            own_addresses.set_domain(db, args.get('domain'), args.get('on') is not False, now(), self.config)
        self.graph_dirty.set()  # its people become colleagues and its organization folds into the owner's: within a minute
        return {'own_addresses': self.own_addresses_view()}

    def set_people_lookup_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner turns Look up work contacts on or off, in Settings')
        with self.store.connect() as db:
            enrichment.set_people(db, args.get('on') is not False)
        return self.lookups_view()

    def set_agents_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner changes this, on the dashboard (Settings)')
        return self.set_agents(args)

    def tip_done_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner closes a tip, on the dashboard')
        return self.store.tip_done(args.get('tip'))

    def whats_new_seen_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner closes What’s new, on the dashboard')
        left = args.get('unshown')
        return self.store.whats_new_seen(config=self.config, unshown=left if isinstance(left, list) else ())

    def load_speed_action(self, name, args, owner_dashboard=False):
        """How fast the owner's dashboard opened, a few loads at a time (machine/load_speed.py). Only the owner's own dashboard
        counts; anything else is dropped without a word, as a measure never costs a page."""
        if not owner_dashboard:
            return {'kept': 0}
        version = running_release() or code_version()
        with self.store.connect() as db:
            load_speed.ensure(db)
            day = activity.local(now(), local_tz()).date().isoformat()
            return {'kept': load_speed.note(db, (args or {}).get('loads'), day, version)}

    def done_milestone_seen_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner closes a milestone, on the dashboard')
        return self.store.done_milestone_seen((args or {}).get('count'))

    def set_locale_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner changes region and time format, on the dashboard (Settings, General)')
        return self.set_locale(args)

    def connector_sync_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner stops or restarts a sync, on the dashboard (Connections)')
        return self.connector_contact_sync(args) if name == 'connector_contact_sync' else self.connector_sync(args)

    def set_work_hours_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner changes work hours, on the dashboard or with: assistant hours')
        return self.set_hours(args)

    def model_usage_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner can do this, on the dashboard')
        if name == 'model_reset':
            reply = getattr(self, 'model_usage_reply', None) or (self.plan_usage() if openclaw_off.on(self.config) else usage_status(self.config, openclaw_cli.run))  # the owner waits
            key = str(args.get('key') or '')
            if not re.fullmatch(r'[A-Za-z0-9-]{8,80}', key):
                raise ValueError('Invalid request')
            outcome = use_model_reset(self.config, reply, key)
            LOG.info('model usage reset outcome=%s', outcome)
        self.refresh_model_usage()
        status = getattr(self, 'model_status', None)
        return {'model_status': status, 'model_usage': getattr(self, 'model_usage', None),
                **({'outcome': outcome} if name == 'model_reset' else {})}

    def ai_training_done_action(self, name, args, owner_dashboard=False):
        """Done on Settings, Model's line about training: the owner turned it off at the provider (or chose not to),
        kept in config.json for good. The provider's own setting is never read or changed from here."""
        if not owner_dashboard:
            raise OwnerError('Only the owner can do this, on the dashboard')
        provider = str(args.get('provider') or '')
        if provider not in ai_training.SETTINGS:
            raise ValueError('Unknown choice')
        done = ai_training.done_for(self.config, getattr(self, 'config_path', None)) | {provider}
        value = sorted(done)
        if getattr(self, 'config_path', None):
            save_hours(self.config_path, {'ai_training_off': value})
        self.config['ai_training_off'] = value
        self.ai_training = ai_training.state(getattr(self, 'model_status', None), done)
        return {'ai_training': self.ai_training}

    def hours(self):
        """Work hours as the dashboard shows and edits them."""
        return {**WORK_HOURS, 'timezone': getattr(local_tz(), 'key', str(local_tz())), 'digest_at': self.config.get('digest_at', '08:30'),
                'evening_at': self.config.get('evening_at') or None,
                'evening_time': notify.evening_time(self.config.get('evening_at'), WORK_HOURS['start'], WORK_HOURS['end']),
                'saveable': bool(getattr(self, 'config_path', None))}

    def digest_follows_snoozes(self):
        """At start: a morning digest set before the morning's snoozes come back (or less than 5 minutes after) moves to
        5 minutes after them (digest_floor), saved in config.json as Work hours would save it. Without a file to save
        in, nothing changes here; the stored time stays."""
        digest = self.config.get('digest_at', '08:30')
        try:
            later = digest_floor(digest)
            if hour_minute(later) == hour_minute(digest) or not getattr(self, 'config_path', None):
                return None
            save_hours(self.config_path, {'digest_at': later})
        except (ValueError, OSError) as error:
            LOG.warning('digest time kept: %s', type(error).__name__)
            return None
        self.config['digest_at'] = later
        LOG.info('digest time moved after the snoozes: %s', later)
        return later

    def set_hours(self, args):
        """The owner's Work hours from the dashboard: checked, saved in config.json and in use at once."""
        if not getattr(self, 'config_path', None):
            raise OwnerError('This can’t be changed on this Machine.')
        values = hours_to_save(self.config, args)
        save_hours(self.config_path, values)
        self.config.update(values)
        set_timezone(values['timezone'])
        set_work_hours(values['work_hours'])
        return self.hours()

    def locale_view(self):
        """Language and region as Settings shows them and the dashboard formats dates and times (locale_prefs)."""
        return {**locale_prefs.view(), 'saveable': bool(getattr(self, 'config_path', None))}

    def set_locale(self, args):
        """The owner's language, region, time format and To-dos filter from the dashboard: checked, saved in config.json and in use at once."""
        if not getattr(self, 'config_path', None):
            raise OwnerError('This can’t be changed on this Machine.')
        if 'browser' in args:  # the dashboard's first load on a Machine without a region: the browser's, never over a choice
            browser = args['browser'] if isinstance(args['browser'], dict) else {}
            found = locale_prefs.guess(browser.get('zone'), browser.get('language'))
            if self.config.get('locale') or not found:
                return self.locale_view()
            args = {'locale': found}
        values = locale_prefs.settings(args)
        save_hours(self.config_path, values)
        self.config.update(values)
        locale_prefs.configure(self.config)
        return self.locale_view()

    def setup_hints_view(self):
        """setup_hints, worked out at most every 10 minutes: the dashboard asks for its state every few seconds."""
        # a source, Telegram or Codex connected just now drops its hint at once
        key = (tuple(sorted(str(a.get('service')) for a in self.config.get('accounts') or [] if isinstance(a, dict))),
               tuple(sorted(str(a.get('boundary')) for a in self.config.get('accounts') or [] if isinstance(a, dict) and a.get('scope_check'))),
               telegram_on(self.config), json.dumps(self.config.get('agents'), sort_keys=True, default=str))
        cached = getattr(self, '_setup_hints', None)
        if cached and cached[1] == key and time.monotonic() - cached[0] < 600:
            return cached[2]
        try:
            hints = setup_hints(self.store, self.config)
        except (sqlite3.Error, OSError, ValueError):
            hints = []
        try:  # Work or Personal, when its mail says the other (scope_check.py): on every Machine, hosted or not
            team = self.team_domains() if key[1] and hasattr(self, 'team_domains') else ()
            hints = scope_hints(self.store, self.config, team) + hints
        except (sqlite3.Error, OSError, ValueError):
            pass
        self._setup_hints = (time.monotonic(), key, hints)
        return hints

    def set_agents(self, args):
        from machine.agents import remote as agent_remote
        if not getattr(self, 'config_path', None):
            raise OwnerError('This can’t be changed on this Machine.')
        session = str(args.get('claude_session') or '').strip()
        found = agent_remote.session_id(session) if session else ''
        if session and not found:
            raise OwnerError('Paste the session link from claude.ai/code')
        env, branch = str(args.get('codex_env') or '').strip(), str(args.get('codex_branch') or '').strip()
        if env and not re.fullmatch(r'[A-Za-z0-9_-]{1,80}', env):
            raise OwnerError('That is not a Codex environment id')
        if branch and not re.fullmatch(r'[A-Za-z0-9._/-]{1,120}', branch):
            raise OwnerError('That is not a branch name')
        own = dict(agent_jobs.settings(self.config) or {})
        claude = {k: v for k, v in (own.get('claude') if isinstance(own.get('claude'), dict) else {}).items() if k not in ('session', 'device')}
        codex = {k: v for k, v in (own.get('codex') if isinstance(own.get('codex'), dict) else {}).items() if k not in ('env', 'branch')}
        if found:
            claude.update(place='remote', session=found, **({'device': str(args['device']).strip()[:60]} if str(args.get('device') or '').strip() else {}))
        if env:
            codex.update(place='cloud', env=env, **({'branch': branch} if branch else {}))
        for part, key, place in ((claude, 'session', 'remote'), (codex, 'env', 'cloud')):
            if not part.get(key) and part.get('place') == place:
                part.pop('place')
        own.update(claude=claude, codex=codex)
        save_hours(self.config_path, {'agents': own})
        self.config['agents'] = own
        return self.agents_view()

    def account_view(self):
        """Settings, Account on a self-hosted Machine paired with the Network: its owner's account in short, from the
        control plane (fleet.Fleet.account). A hosted Machine's dashboard asks the control plane itself, with the owner's
        sign-in on that host (/_machine/account), so this Machine never holds what opens the account's pages."""
        if not getattr(self, 'fleet', None):
            return {'on': False}
        try:
            return {'on': True, **self.fleet.account()}
        except (fleet.Off, ValueError, OSError) as error:
            LOG.info('account summary unavailable error=%s', type(error).__name__)
            return {'on': True, 'error': 'Can’t reach your account right now.'}

    def security_view(self):
        """Settings, Security: the owner's level (Standard, Careful or Custom) and each Work Fleet's."""
        try:
            with self.store.connect() as db:
                return security_levels.view(db)
        except sqlite3.Error:
            return None

    def learnings_view(self):
        """Feedback, Share learnings with The Machine team, and its Settings switch (machine/learning/team_learnings.py)."""
        try:
            with self.store.connect() as db:
                # and Help topics, error reports, and the one switch over them all (machine/learning/help_improve.py)
                return {**team_learnings.view(db, network=bool(getattr(self, 'fleet', None))), 'help_topics': help_topics.on(db), 'errors': error_feed.on(db),
                        'improve': help_improve.view(db)}
        except sqlite3.Error:
            return None

    def activity_view(self, kind='', cursor=0, outcome='', actor=''):
        """Settings, Activity: one page of everything The Machine did, newest first (activity_log.page). Read-only."""
        self.note_connections()
        with self.store.connect() as db:
            return activity_log.page(db, self.config, kind, cursor, outcome=outcome, actor=actor)

    def note_connections(self):
        """Activity: remember the connections there are now, so one added or removed since shows (machine/runs/activity_log.py).
        Never stops the service: a failed note only costs that line."""
        try:
            with self.store.connect() as db:
                activity_log.note_accounts(db, self.config.get('accounts') or [], now())
        except sqlite3.Error as error:
            LOG.warning('activity connections not noted error=%s', type(error).__name__)

    def learnings_action(self, name, args, owner_dashboard=False):
        # team learnings, Help topics and error reports, from Settings (LEARNING_ACTIONS)
        if not owner_dashboard:
            raise OwnerError('Only the owner shares learnings, from the dashboard')
        if name == 'learnings_share':
            return {**self.learnings_share(args), 'team_learnings': self.learnings_view()}
        if name == 'learnings_withdraw':
            return {**self.learnings_withdraw(args), 'team_learnings': self.learnings_view()}
        with self.store.connect() as db:
            if name == 'learnings_later':
                team_learnings.later(db, str(args.get('id') or ''))
            elif name == 'learnings_never':
                team_learnings.never(db, str(args.get('id') or '') or None)
            elif name == 'set_learnings_vote':  # On, Ask first or Off ({mode}); {on} from an older dashboard
                team_learnings.set_vote(db, args['mode'] if 'mode' in args else args.get('on') is not False)
            elif name == 'learnings_votes_decide':  # Ask first: these votes may go, or never will
                team_learnings.decide_votes(db, args.get('ids'), args.get('send') is True)
            elif name == 'set_help_improve':  # the one switch in Settings; the ones below are an older dashboard's
                help_improve.set_on(db, args.get('on') is True, everything=args.get('all') is True)
            elif name == 'set_help_topics':
                help_topics.set_on(db, args.get('on') is not False)
            elif name == 'set_error_reports':
                error_feed.set_on(db, args.get('on') is not False)
            elif name == 'set_learnings_auto':  # Send learnings automatically, off unless chosen
                team_learnings.set_auto(db, args.get('on') is True)
            else:
                team_learnings.set_offer(db, args.get('on') is not False)
        return {'team_learnings': self.learnings_view(), **({'security': self.security_view()} if name == 'set_help_improve' else {})}
