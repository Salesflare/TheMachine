"""The Machine's service: App, made of its domain mixins (machine/app/*, <domain>_app.py), and Store, the database made
of its Store mixins (machine/store/*). assistant.py is the entry point and re-exports them."""
import hashlib
import json
from pathlib import Path
import re
import threading

from machine.agents import jobs as agent_jobs
from machine.app.agents import AgentsApp
from machine.app.archive_on_done import ArchiveOnDoneApp
from machine.app.ai_access import AiApp
from machine.app.calendar import CalendarApp
import chat_model
from machine.todos import check_now
from machine.app.corrections import CorrectionsApp
from machine.fleet import core as fleet
from machine.fleet import reviews as fleet_reviews
from machine.sources import google_api
from machine.app.gbrain import GBrainApp
from machine import locale_prefs
from machine.app import prep_reads, same_item
from machine.actions import FAMILY_ACTIONS
from machine.app.action_runs import ActionRunsApp
from machine.app.send_later import SendLaterApp
from machine.app.bot import BotApp
from machine.app.browser import BrowserApp
from machine.app.calendar_clashes import CalendarClashesApp
from machine.app.consequences import ConsequencesApp
from machine.app.findings import FindingsApp
from machine.app.takeover import TakeoverApp
from machine.app.lookups_again import LookupsApp
from machine.app.plan_todos import PlanTodosApp
from machine.app.meeting_prep import MeetingPrepApp
from machine.app.admin import AdminApp
from machine.app.admin_reading import AdminReadingApp
from machine.app.admin_second import AdminSecondApp
from machine.app.trips import TripsApp
from machine.app.school_days import SchoolDaysApp
from machine.app.card_actions import CardActionsApp
from machine.app.shop_todos import ShopTodosApp
from machine.app.lasting import LastingApp
from machine.app.words_only import WordsOnlyApp
from machine.app.draft_language import DraftLanguageApp
from machine.app.card_chat import CardChatApp, save_hours
from machine.app.check_now import CheckNowApp
from machine.app.connect import ConnectApp
from machine.app.connection_data import ConnectionDataApp
from machine.app.conversation import ConversationApp
from machine.app.docs import DocsApp
from machine.app.live_reads import LiveReadsApp
from machine.app.backup_settings import BackupApp
from machine.app.export import ExportApp
from machine.app.family_questions import FamilyQuestionsApp
from machine.app.feedback import FeedbackApp
from machine.app.chatgpt_own import ChatGPTOwnApp
from machine.app.own_ai import OwnAiApp
from machine.app.telegram_own import TelegramOwnApp
from machine.app.main_chat import MainChatApp
from machine.app.show_there import ShowThereApp
from machine.app.telegram_shared import TelegramSharedApp
from machine.app.tool_sign_ins import ToolSignInsApp
from machine.app.draft_first import DraftFirstApp
from machine.app.draft_on_open import DraftOnOpenApp
from machine.app.first_look import FirstLookApp
from machine.app.ahead_hold import AheadHoldApp
from machine.app.first_pass import FirstPassApp
from machine.app.batch_review import BatchReviewApp
from machine.app.fleet import FleetApp
from machine.app.follow_ups import FollowUpsApp
from machine.app.graph_actions import GraphActionsApp
from machine.app.history import HistoryApp
from machine.app.inbox import InboxApp
from machine.app.message_reply import MessageReplyApp
from machine.app.knowledge_export import KnowledgeExportApp
from machine.app.linkedin_catch_up import CatchUpApp
from machine.app.linkedin_sequences import LinkedInSequencesApp
from machine.app.linkedin_welcome import LinkedInWelcomeApp
from machine.app.teammate_line import TeammateLineApp
from machine.app.mail import MailApp
from machine.app.meeting_writes import MeetingWritesApp
from machine.app.ai_test import AiTestApp
from machine.app.model_pacing import ModelPacingApp
from machine.app.new_cards import NewCardsApp
from machine.app.morning_story import MorningStoryApp
from machine.app.notifications import NotificationsApp
from machine.app.phone_notifications import PhoneNotificationsApp
from machine.app.browser_history import BrowserHistoryApp
from machine.experiments.app import ExperimentsApp
from machine.app.imessage import ImessageApp
from machine.app.try_next import TryNextApp
from machine.app.obsidian import ObsidianApp
from machine.app.own_records import OwnRecordsApp
from machine.app.page_watch import PageWatchApp
from machine.app.message_reads import MessageReadsApp
from machine.app.done_checks import DoneChecksApp
from machine.app.result_checks import ResultChecksApp
from machine.app.one_turn import OneTurnApp
from machine.app.one_turn_lookup import OneTurnLookupApp
from machine.app.one_turn_start import OneTurnStartApp
from machine.app.prep_context import PrepContextApp
from machine.app.start_lookups import StartLookupsApp
from machine.app.start_related import StartRelatedApp
from machine.app.preparation import PreparationApp
from machine.app.presses import PressesApp
from machine.app.profile import ProfileApp
from machine.app.handled_check import HandledCheckApp
from machine.app.done_elsewhere import DoneElsewhereApp
from machine.app.task_sync import TaskSyncApp
from machine.app.promise_checks import PromiseChecksApp
from machine.app.recap import RecapApp
from machine.app.recap_settings import RecapSettingsApp
from machine.app.review import ReviewApp
from machine.app.run_timing import RunTimingApp
from machine.app.start_status import StartStatusApp
from machine.app.review_saves import ReviewSavesApp
from machine.app.search_ask import SearchAskApp
from machine.app.serve import ServeApp
from machine.app.settings_actions import SettingsActionsApp
from machine.app.ai_asks import AiAsksApp
from machine.app.setup_card import SetupCardApp
from machine.app.signatures import SignaturesApp
from machine.app.siri import SiriApp
from machine.app.ai_silent import SilentApp
from machine.app.status import StatusApp
from machine.app.summaries import SummariesApp
from machine.app.sync import SyncApp
from machine.app.talk import TalkApp
from machine.app.voice import VoiceApp
from machine.app.wear import WearApp
from machine.app.workers import WorkersApp
from machine.config import LOG, WORKSPACE
from machine.sources.calendar import Calendar, calendar_event
from machine.sources.connectors import CONNECTOR_REPLACEMENTS, connector_services, intercom_link, intercom_own_event
from machine.sources.exclusions import calendar_title_excluded, default_exclusions
from machine.sources.gmail import Gmail, message_event
from machine.sources.slack import slack_event
from machine.sources.whatsapp import WhatsApp, whatsapp_event
from machine.store.cards import CardsStore
from machine.store.core import StoreCore
from machine.store.decisions import DecisionsStore
from machine.store.done_milestones import DoneMilestonesStore
from machine.store.done_tally import DoneTallyStore
from machine.store.events import EventsStore
from machine.store.facts import FactsStore
from machine.store.faults import FaultsStore
from machine.store.first_look import FirstLookStore
from machine.store.machine_cards import MachineCardsStore
from machine.store.profile import ProfileStore
from machine.store.promises import PromisesStore
from machine.store.reveals import RevealsStore
from machine.store.review import ReviewStore
from machine.store.views import ViewsStore
from machine.store.voices import VoicesStore
from machine.store.whats_new import WhatsNewStore
from machine.store import row_sides, todo_moves
from machine import openclaw_cli, openclaw_off, openclaw_use, todo_states
from machine.graph import asked as graph_asked
from machine.app.meet import MeetApp
from machine.app.mail_cleanup import CleanupTemplate
from machine.app.inbox_cleanup import InboxCleanupTemplate
from machine.app.reading_digest import DigestTemplate
from machine.app.subscriptions import SubscriptionsTemplate
from machine.app.utilities import UtilitiesTemplate
from machine.app.stay_in_touch import StayInTouch
from machine.app.secondhand import SecondhandTemplate
from machine.app.reorder import ReorderTemplate
from machine.app.connect_dots import ConnectDots
from machine.app.discoveries import DiscoverTemplate
from machine.app.birthdays import Birthdays
from machine.app.birthdays_facebook import BirthdaysFacebook
from machine.app.bring_in import BringInApp
from machine.app.goals import GoalsApp
from machine.app.history_notes import HistoryNotesApp
from machine.app.learn_older import LearnOlderApp
from machine.app.private_matters import PrivateMattersApp
from machine.app.memory_import import MemoryImportApp
from machine.app.missed_work import MissedWorkApp
import next_actions
from machine.app.learned_skills import LearnedSkillsApp
from machine.app.note_pages import NotesApp
from machine.app.connector_builds import ConnectorBuildsApp
from machine import notify
from machine.app.recurring import RecurringApp
from machine.routines import templates as routine_templates
from machine.app.routine_chat import RoutineChatApp
from machine.app.routines import RoutinesApp
from machine.shared_graph.app import SharedGraphApp
from machine.skills import core as skills
from machine.app.skills import SkillsApp
from machine.sources.reading import credential, owner_credential
from machine.app.support import SupportApp
from timeutil import now, set_timezone, set_work_hours, zone_name
from machine.app.whatsapp_images import WhatsAppImagesApp
from machine.app.picture_reads import PictureReadsApp

LAYER = 4


class Store(CardsStore, DecisionsStore, DoneMilestonesStore, DoneTallyStore, EventsStore, FactsStore, FaultsStore, FirstLookStore,
            ProfileStore, PromisesStore, MachineCardsStore, RevealsStore, ReviewStore, StoreCore, ViewsStore, VoicesStore, WhatsNewStore):
    """The service's database: every table, through the Store mixins it is made of (machine/store/*)."""


# App's domain mixins (<domain>_app.py): each holds a domain's App methods and the actions it handles (its ACTIONS).
APP_MIXINS = (SupportApp, CalendarApp, SkillsApp, AgentsApp, GBrainApp, SharedGraphApp, RecurringApp, CorrectionsApp, AiApp, MeetApp, MissedWorkApp, BringInApp, HistoryNotesApp,
              MemoryImportApp, WhatsAppImagesApp, CheckNowApp, SetupCardApp, HistoryApp, RoutinesApp, RoutineChatApp, GoalsApp, AiAsksApp)
# App's mixins in machine/app/: methods moved out of App as is (docs/code-map.md)
APP_MIXINS += (AiTestApp, FollowUpsApp, GraphActionsApp, KnowledgeExportApp, MeetingWritesApp, ModelPacingApp, PromiseChecksApp, SignaturesApp, SummariesApp,
               VoiceApp, LearnOlderApp, PrivateMattersApp)
APP_MIXINS += (CardChatApp, ConversationApp, ExportApp, FirstLookApp, FleetApp, PreparationApp, RecapApp, ReviewApp, TalkApp)
APP_MIXINS += (RunTimingApp,)
APP_MIXINS += (StartStatusApp,)
APP_MIXINS += (FirstPassApp, AheadHoldApp, BatchReviewApp, PressesApp)
APP_MIXINS += (PrepContextApp, StartLookupsApp, StartRelatedApp, OneTurnApp, OneTurnLookupApp, OneTurnStartApp, DraftOnOpenApp, DraftFirstApp, ChatGPTOwnApp, OwnAiApp, ToolSignInsApp, TelegramOwnApp, TelegramSharedApp)
APP_MIXINS += (ServeApp,)
APP_MIXINS += (MainChatApp, ShowThereApp)
APP_MIXINS += (NewCardsApp, PictureReadsApp)
APP_MIXINS += (MailApp,)
APP_MIXINS += (SyncApp,)
APP_MIXINS += (ActionRunsApp, SendLaterApp)
APP_MIXINS += (WorkersApp,)
APP_MIXINS += (StatusApp, SilentApp)
APP_MIXINS += (DocsApp, LiveReadsApp)
APP_MIXINS += (CardActionsApp, ShopTodosApp, WordsOnlyApp, DraftLanguageApp, LastingApp)
APP_MIXINS += (FeedbackApp,)
APP_MIXINS += (HandledCheckApp,)
APP_MIXINS += (DoneElsewhereApp,)
APP_MIXINS += (ProfileApp,)
APP_MIXINS += (BrowserApp,)
APP_MIXINS += (NotificationsApp, MorningStoryApp, SettingsActionsApp)
APP_MIXINS += (RecapSettingsApp,)
APP_MIXINS += (SearchAskApp, FamilyQuestionsApp)
APP_MIXINS += (InboxApp, ArchiveOnDoneApp)
APP_MIXINS += (MessageReplyApp,)
APP_MIXINS += (ReviewSavesApp,)
APP_MIXINS += (CalendarClashesApp, PlanTodosApp)
APP_MIXINS += (MeetingPrepApp,)
APP_MIXINS += (TripsApp, SchoolDaysApp, AdminApp, AdminReadingApp, AdminSecondApp)
APP_MIXINS += (ConnectApp, ConnectionDataApp)
APP_MIXINS += (PageWatchApp, DoneChecksApp, ResultChecksApp)
APP_MIXINS += (NotesApp,)
APP_MIXINS += (ConnectorBuildsApp,)
APP_MIXINS += (LearnedSkillsApp,)
APP_MIXINS += (BackupApp,)
APP_MIXINS += (SiriApp,)
APP_MIXINS += (PhoneNotificationsApp,)
APP_MIXINS += (BrowserHistoryApp,)
APP_MIXINS += (ObsidianApp,)
APP_MIXINS += (OwnRecordsApp,)
APP_MIXINS += (ImessageApp,)
APP_MIXINS += (ExperimentsApp,)
APP_MIXINS += (MessageReadsApp,)
APP_MIXINS += (TaskSyncApp,)
APP_MIXINS += (WearApp,)
APP_MIXINS += (LinkedInWelcomeApp, CatchUpApp)
APP_MIXINS += (TeammateLineApp,)
APP_MIXINS += (LinkedInSequencesApp,)
APP_MIXINS += (BotApp,)
APP_MIXINS += (TryNextApp,)
APP_MIXINS += (FindingsApp, ConsequencesApp, TakeoverApp, LookupsApp)


class BirthdaysTemplate(BirthdaysFacebook, Birthdays):
    """Birthdays (machine/app/birthdays.py) with its one Import birthdays from Facebook to-do (machine/app/birthdays_facebook.py): two
    modules, one template. Composed here, where *_app modules may be imported."""
    ACTIONS = {**Birthdays.ACTIONS, **BirthdaysFacebook.ACTIONS}


# Routine templates: each one's code is a routine_templates.Template, not an App mixin. The routines worker, the
# service's start and App.action load them from this list (App.template)
ROUTINE_TEMPLATES = (CleanupTemplate, InboxCleanupTemplate, DigestTemplate, BirthdaysTemplate, SubscriptionsTemplate, StayInTouch, SecondhandTemplate, ReorderTemplate, ConnectDots, DiscoverTemplate, UtilitiesTemplate)


def heal_timezone(config, config_path=None):
    """config.json's `timezone` under the name it loads by here (timeutil.zone_name): an old name a browser gave at
    setup (America/Buenos_Aires) becomes the zone it links to, in config.json too, so Settings can save Work hours."""
    stored = config.get('timezone')
    found = zone_name(stored) if stored else None
    if not found or found == stored:
        return
    config['timezone'] = found
    if config_path:
        try:
            save_hours(config_path, {'timezone': found}, by='system')
        except (OSError, ValueError) as error:
            LOG.warning('timezone not saved as %s: %s', found, error)


def upgrade_accounts(config, config_path=None):
    """Every account in today's form (google_api.upgrade: its service named, an earlier `mailbox` field moved), in
    config.json too, so every reader of the file sees the same services and addresses."""
    before = json.dumps(config.get('accounts'))
    if json.dumps(google_api.upgrade(config).get('accounts')) != before and config_path:
        import onboarding
        try:
            onboarding.save(config_path, onboarding.load(config_path), by='system')  # load upgrades it
        except (OSError, ValueError, onboarding.SetupError) as error:
            LOG.warning('accounts not saved in their new form: %s', type(error).__name__)


def upgrade_connectors(config, store, config_path=None):
    """Take over active local connections in place. A removed connection is never recreated."""
    shipped = set(connector_services())
    changed = False
    for account in config.get('accounts', ()):
        service = account.get('service')
        new = CONNECTOR_REPLACEMENTS.get(service)
        if new not in shipped or account.get('replaced_by'):
            continue
        if service == 'ticktic':
            store.migrate_ticktick_events(account['id'])
            account.update(actions=False, ticktick_taken_over=True)
        paths = config.get('credentials') or {}
        name = account.get('credential') or next((n for n in (service, account['id']) if n in paths), service)
        account.update(service=new, transport='api', credential=name, poll_seconds=300)
        changed = True
    if changed and config_path:
        import onboarding
        try:
            onboarding.save(config_path, config, by='system')
        except (OSError, ValueError, onboarding.SetupError) as error:
            LOG.warning('connector upgrade not saved: %s', type(error).__name__)


class App(*APP_MIXINS):
    # action name -> method, from the mixins' ACTIONS; App.action calls it as method(name, args, owner_dashboard). Who
    # may call an action is still the reviewed sets above (OWNER_ACTIONS, DASHBOARD_ACTIONS, SUPPORT_ACTIONS, ...).
    ACTION_HANDLERS = {name: method for mixin in APP_MIXINS for name, method in mixin.ACTIONS.items()}
    TEMPLATE_ACTIONS = routine_templates.actions(ROUTINE_TEMPLATES)  # action name -> the Template that handles it
    HISTORY_SOURCES = {'mail': (Gmail, message_event), 'calendar': (Calendar, calendar_event, calendar_title_excluded), 'whatsapp': (WhatsApp, whatsapp_event),
                       'slack': (None, slack_event)}  # Slack's client is the collector's own (SyncApp.slack_source)

    def __init__(self, config, config_path=None):
        openclaw_cli.closed, openclaw_cli.gateway = openclaw_off.on(config), config
        openclaw_use.start(config)
        heal_timezone(config, config_path)
        upgrade_accounts(config, config_path)
        set_timezone(config.get('timezone'))
        locale_prefs.configure(config)
        try:
            set_work_hours(config.get('work_hours'))
        except ValueError as error:
            LOG.warning('work_hours ignored, using the defaults: %s', error)
            set_work_hours(None)
        self.config = config
        self.config_path = Path(config_path) if config_path else None  # where Work hours are saved
        self.digest_follows_snoozes()  # a digest set before the morning's snoozes: saved at 5 minutes after them
        try:  # what the app starts with: changes after it are followed (follow_config)
            self.config_stamp = self.config_path.stat().st_mtime_ns if self.config_path else None
        except OSError:
            self.config_stamp = None
        self.store = Store(config['database'], protect=self.protection_now(config))
        upgrade_connectors(config, self.store, config_path)
        with self.store.connect() as db:  # the first view reads these: made at start, never by a view waiting behind an import
            notify.ensure(db)
        self.store.exclusions = {a['id']: rules for a in config['accounts'] if (rules := (a.get('exclude') or []) + default_exclusions(config, a))}
        self.store.owner_user_ids = self.store.own_slack_ids(config['accounts'])
        self.store.accounts = config['accounts']
        self.store.config = config
        self.store.same_item = same_item.checker(lambda: self.config)  # Forget and Not needed hold in other words too
        self.note_connections()
        self.token = credential(config, 'api-token')
        self.owner_token = owner_credential(config)
        self.stop = threading.Event()
        self.graph_dirty = graph_asked.Asked()
        # Check now (machine/todos/check_now.py): the one check, and each collector's early wake and its last finished read
        self.check, self.collector_wakes, self.collector_reads, self.collector_resting = check_now.Check(), {}, {}, set()
        self.store.phone_read = self.phone_read
        self.model_usage = None
        self.chat_catalog = chat_model.Catalog()  # the models a chat can pick, from the Gateway (chat_model.py)
        # The Fleet (machine/fleet/core.py): only when the control plane put this Machine in one.
        self.fleet_attach()
        # Skills (machine/skills/core.py): the owner's how-tos, written to the OpenClaw workspace; shared ones come in through the Fleet.
        self.skills = skills.Skills(self.store.connect, config.get('openclaw_workspace') or WORKSPACE, self.fleet, config=config)
        self.skills.finder = self.skills_find_start
        # Hand to Claude Code / Hand to Codex on a card (machine/agents/jobs.py): only where the tool is there to hand to.
        self.agents = agent_jobs.AgentJobs(self.store.connect, config, Path(config['database']).parent / 'agent-jobs',
                                           card=self.agent_card, revise=self.agent_revise, changed=self.store.card_message_changed,
                                           network=(lambda body: self.fleet.relay.call('POST', '/agent-results', body)) if self.fleet else None,
                                           ) if agent_jobs.settings(config) is not None else None
        if self.fleet:
            self.fleet.skills = self.skills
            self.fleet.graph_build = self.graph_later  # a shared contact the owner adds (machine/people/contact_share.py): on its page at once
            self.fleet.about_you = self.about_you  # Share my contact: the owner's own addresses and numbers

    MESSAGE_CACHE = 40  # source emails kept in memory for the dashboard, newest used last
    MESSAGE_TTL = 600  # seconds

    MAILBOX_LOOKUP_MAX = 10  # messages per mailbox one search keeps

    NO_DOC_CONNECTION = 'No Docs connection in this to-do’s area can do things. Give what you need in the to-do instead.'

    def action(self, name, args, owner_dashboard=False):
        self.agents_call(name, args, owner_dashboard)  # one that names a to-do agents leave alone goes no further
        self.routine_closed(name, args)  # a routine's run a message started reads only that message's area
        if name in self.ACTION_HANDLERS:  # an action a domain mixin handles (APP_MIXINS)
            result = getattr(self, self.ACTION_HANDLERS[name])(name, args, owner_dashboard)
            if not owner_dashboard and (args.get('_prep_run') or args.get('job_id')):
                prep_reads.record_reply(self.store, name, args, result)
                result = self.late_parts(name, args, result)  # what its start went without (prep_context.py)
            return result
        if name in self.TEMPLATE_ACTIONS:  # an action on a routine template's to-do (ROUTINE_TEMPLATES)
            cls = self.TEMPLATE_ACTIONS[name]
            return getattr(self.template(cls.KEYS[0]), cls.ACTIONS[name])(name, args, owner_dashboard)
        if name.startswith('fleet_') or name in FAMILY_ACTIONS:
            return self.fleet_action(name, args, owner_dashboard)
        raise ValueError('Unknown operation')

    def template(self, key):
        """The routine template that runs this TEMPLATES key, or None. Made on first use, one of each per App."""
        found = self.__dict__.get('_templates')
        if found is None:
            found = self.__dict__.setdefault('_templates', routine_templates.load(self, ROUTINE_TEMPLATES))
        return found.get(key)

    def templates(self):
        """Every routine template, in ROUTINE_TEMPLATES' order."""
        return [self.template(cls.KEYS[0]) for cls in ROUTINE_TEMPLATES]

    def fleet_card(self, kind, ask_id, name, title, body, evidence, action=None, due=None, into=None, family=False, via=None, carried=()):
        """A card for a Fleet request the owner accepted (machine/fleet/requests.py), made from this Machine's own data. Its
        first evidence is a Fleet event on one of the owner's work accounts, marked reviewed so no model reads it by
        itself; an intro also gets its double-opt-in draft, which goes out only with the owner's own Send. A Family's
        to-do or plan (machine/fleet/family.py) is a personal card on any of the owner's accounts, never a work one by necessity."""
        accounts = fleet.work_accounts(self.config)
        if family:  # a personal account first
            accounts = [a['id'] for a in self.config.get('accounts', []) if a['id'] not in accounts] + accounts
        elif via and not accounts:  # a task by email can land on an install with only personal accounts
            accounts = [a['id'] for a in self.config.get('accounts', [])]
        with self.store.connect() as db:
            own = [r['account_id'] for r in db.execute("SELECT account_id FROM events WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(list(evidence)),))]
        account = next((a for a in own if a in accounts), accounts[0] if accounts else None)
        if not account:
            raise ValueError('this Machine has no account' if family else 'this Machine has no work account')
        stamp, source_id = now(), 'fleet:' + str(ask_id)
        meta = {'sender_display': f"{name} ({via or ('your Family' if family else 'your Fleet')})", 'fleet_kind': kind}
        with self.store.connect() as db:
            db.execute('INSERT OR IGNORE INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,version,analyzed_version,ingested_at,'
                       "side,side_by) VALUES(?,?,'fleet.request',?,?,?,?,0,?,1,1,?,?,?)",
                       (account, source_id, stamp, title, body, json.dumps(meta), hashlib.sha256((title + body).encode()).hexdigest(), stamp,
                        *row_sides.event(db, account)))
            event_id = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, source_id)).fetchone()[0]
            # A handoff's sources (fleet_requests.parse_sources): copies of the emails or messages the card was built from,
            # saved here so they read like any card's sources, offline. Marked reviewed: no model reads them by itself.
            copies = []
            first = name.split()[0] if name else 'a teammate'
            for n, src in enumerate(carried):
                cid = source_id + ':' + str(n)
                where = src.get('intercom')
                own = where and intercom_own_event(db, self.config, where)
                if own:  # this Machine reads that workspace too: the card is on the conversation itself (its link, reply)
                    copies.append(own)
                    continue
                db.execute('INSERT OR IGNORE INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,version,analyzed_version,ingested_at,'
                           'side,side_by) VALUES(?,?,?,?,?,?,?,0,?,1,1,?,?,?)',
                           (account, cid, 'fleet.email' if src['kind'] == 'email' else 'fleet.intercom' if where else 'fleet.message', src['when'],
                            src['subject'] or '(no subject)', src['body'],
                            json.dumps({'sender_display': f"{src['from']}, via {first}", 'from': src['from'], 'carried_by': name,
                                        'fleet_kind': kind, **({'truncated': True} if src.get('clipped') else {}),
                                        **({'intercom': where, 'conversation_id': where['conversation_id'], 'source_url': intercom_link(where),
                                            **({'contact_email': where['contact'], 'contact_name': re.sub(r'\s*<[^>]*>', '', src['from']).strip()[:100]}
                                               if where.get('contact') else {})} if where else {})}),
                            hashlib.sha256((src['subject'] + src['body']).encode()).hexdigest(), stamp, *row_sides.event(db, account)))
                copies.append(db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, cid)).fetchone()[0])
        if into:  # a handoff on something the owner already has a card on: it joins that card, with their summary
            with self.store.connect() as db:
                row = db.execute('SELECT event_ids,body FROM suggestions WHERE id=?', (into,)).fetchone()
                ids = json.loads(row['event_ids'] or '[]')
                if event_id not in ids:
                    db.execute('UPDATE suggestions SET event_ids=?,body=? WHERE id=?',
                               (json.dumps([*ids, *[c for c in copies if c not in ids], event_id]), ((row['body'] or '') + '\n\n' + body[:700])[:2400], into))
                    self.store.wake_snoozed_todo(db, into, now(), incoming=True)  # the owner just took it on: not hidden until their old snooze ends
            return into
        # A review to-do has its own key: confirm_action refuses any send from it (machine/fleet/reviews.py)
        card = self.store.suggest(('fleet-review:' if kind == fleet_reviews.KIND else 'fleet:') + str(ask_id), title[:90], body[:700], [*copies, event_id, *[e for e in evidence if e != event_id]], when='now',
                                  work=not family and account in fleet.work_accounts(self.config), due=due)
        if action and not card.get('duplicate'):
            with self.store.connect() as db:
                row = db.execute('SELECT account_ids FROM suggestions WHERE id=?', (card['id'],)).fetchone()
                todo_moves.transition(db, card['id'], todo_states.ACCEPTED, 'intro_draft', only=todo_states.PENDING)
            draft = next_actions.validate(action, self.config, json.loads(row['account_ids']))
            self.store.prepare(card['id'], f"A double-opt-in email to {action['to'][0]}: it asks them first whether they want the "
                                           f"introduction. Read it, change it if you like, and send it yourself.", next_action=draft,
                               outcome={'state': 'needs_you', 'needs': 'read and send the intro email'})
        return card['id']

    BUG_SHOT_BYTES = 2 * 1024 * 1024
    BUG_TEXT = 4000

    HELP_TOPICS_SECONDS = 6 * 3600
