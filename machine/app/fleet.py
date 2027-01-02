"""The Fleet in the service (refactor PR 22; machine/fleet/core.py has the Fleet itself): attaching it to this Machine, its pings and
notices, the to-dos and briefs it makes, team votes and shared learnings, shared connectors and device grants, and the
view Settings shows. Moved out of assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
import copy
import datetime as dt
import json
import re
import secrets
import sqlite3
import threading
import time
import types
import uuid

from machine.app import emoji_ask
from machine.fleet import family
from machine.fleet import core as fleet
from machine.fleet import brief_todos as fleet_brief_todos
from machine.fleet import learnings as fleet_learnings
from machine.sources import gog_docs
from machine.sources import google_api
from machine.graph import core as graph
from machine.fleet import handoff_mail
import i18n
from machine import locale_prefs
from machine.fleet import mail_wake
import next_actions
from machine.actions import CONTACT_ACTIONS
from machine.bot import adding, jobs as bot_jobs
from machine.cards import card_task, plain
from machine.config import LOG
from machine.delivery.deliver import fleet_notice_push, fleet_push
from machine.delivery.push import hold_handoff, hold_mail, mail_ready, push_reach, push_send, quick_web
from machine.delivery.telegram import fleet_telegram
from machine.faults import code_version, restart_self, running_release
from machine.model_usage import telegram_on
from machine.sources.connectors import CONNECTOR_HELPERS, load_connector, writable_calendars
from machine.store.review import own_message
from machine import notify
from machine import security_levels
from machine.fleet.shared_connectors import INTERCOM_READ
from machine.shared_graph import core as shared_graph
from machine.shared_graph import kept as shared_graph_kept
from machine.sources.reading import credential, SourceError
from machine.learning import team_learnings
from timeutil import in_hours, is_work_day, local_tz, now, WORK_HOURS
from machine import work_removal
from machine.learning import kept_lessons
from machine import todo_states, update_watch
from machine.owner_error import OwnerError
from machine.dashboard_link import dashboard_link
import timeutil
from machine import journal_scrub


# The sign-ins a connection signed in from this Machine's dashboard keeps here (onboarding.connect_grant), which a
# Disconnect forgets (FleetApp.forget_device_grant) and the start's sweep forgets when no connection uses them
# (FleetApp.grant_sweep). Google Docs' own sign-in (a hosted Machine's) is not one of them.
SWEPT_SIGNINS = ('google', 'microsoft', 'zoom', 'stripe', 'slack', 'google_meet', 'google_tasks', 'search_console', 'salesforce')
GRANT_SWEEP_GRACE = 3600  # seconds a sign-in kept here is left alone by the sweep: a setup in another process may still save its account
GRANT_SWEEP_EVERY = 6 * 3600  # the sweep after the start's: one left alone for its grace goes at a later one


def signin_key(config, account):
    """(provider, key) of the sign-in this connection reads with, as mail_grants keeps it: Stripe's account id, Slack's
    team and user, else the address; None for one that has no such sign-in. Its transport is not looked at: a
    connection of that service and address keeps the sign-in, as it always did. config: the accounts a Docs
    connection's provider is told from (connectors/docs.provider)."""
    from machine.sources import slack_api
    if gog_docs.reads_here(account):
        return None  # gog's own sign-in, never one kept here
    if account.get('service') == 'docs':
        # Docs reads with its address's Google or Microsoft sign-in (connectors/docs.signin); Google Docs' own one is
        # kept apart (google_docs) and not swept
        docs = load_connector('docs')
        provider = docs.provider(config, account)
        if provider == 'google' and account.get('own_grant') and account.get('transport') == 'broker':
            provider = docs.GOOGLE_DOCS
    else:
        provider = fleet.SIGNIN_OF.get(account.get('service'))
        # Teams and To Do for a Microsoft address keep the same sign-in as its Outlook mail and calendar.
        provider = {'microsoft_teams': 'microsoft', 'microsoft_todo': 'microsoft'}.get(provider, provider)
    if provider not in SWEPT_SIGNINS:
        return None
    key = slack_api.key(account) if provider == 'slack' else account.get('stripe_account') if provider == 'stripe' else account.get('signin') or account.get('email')
    key = str(key or '').strip().lower()
    return (provider, key) if key else None


def fleet_served(config):
    """The tailnet address `tailscale serve` proxies to this dashboard (onboarding.dashboard_served), or None: which of
    its Tailscale names answers, for the phone app's address (fleet.app_address)."""
    import onboarding
    return onboarding.dashboard_served(config)


def own_or_joined(event, owner_slack_ids=()):
    """Whether an event is the owner's own doing: a message they sent (own_message), or a call that started, with others
    in it, that they didn't decline. A message they only received never is."""
    if str(event['kind']).endswith('calendar.event'):
        m = event['metadata'] if isinstance(event['metadata'], dict) else json.loads(event['metadata'] or '{}')
        people = [a for a in m.get('attendees') or [] if isinstance(a, dict)]
        me = next((a for a in people if a.get('self')), None)
        joined = (me.get('responseStatus') != 'declined') if me else bool((m.get('organizer') or {}).get('self'))
        started = dt.datetime.fromisoformat(event['occurred_at']) <= timeutil.clock()
        return joined and started and any(not a.get('self') for a in people)
    return own_message(event, owner_slack_ids)


class FleetApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'learning_undo': 'learning_undo_action', 'kept_lessons_decide': 'kept_lessons_action'}

    def fleet_attach(self):
        """Builds self.fleet with the App's hooks: at start, and again when the Machine pairs from its dashboard
        (fleet_live). None while it isn't paired."""
        config = self.config
        self.fleet = fleet.Fleet(self.store.connect, config, lambda: credential(config, 'fleet')) if fleet.settings(config) and config.get('credentials', {}).get('fleet') else None
        if self.fleet:
            self.fleet.notify = self.fleet_notify
            self.bot_attach()  # messages to the bot (machine/app/bot.py)
            self.telegram_shared_attach()
            self.fleet.can_ping = self.fleet_can_ping
            self.fleet.served = fleet_served  # the phone app's address: the tailnet one that answers (fleet.app_address)
            self.fleet.soon = lambda fn: threading.Thread(target=fn, name='graph-after-ok', daemon=True).start()  # Share: the heavy round after the tap
            self.fleet.retell = lambda message_id: threading.Thread(target=self.fleet_retell, args=(message_id,), daemon=True).start()
            self.fleet.notify_notice = self.fleet_notify_notice
            self.fleet.release = running_release  # said when it asks whether a bug the owner reported is fixed here
            self.fleet.language = lambda: locale_prefs.language_of(self.config)
            # for the email that a release with a fix they reported is out: does it come tonight, which steps fit here, and
            # this Machine's time zone (an IANA name) for when they reported it
            self.fleet.device = lambda: {'auto_update': 'on' if update_watch.wanted(self.config, next_actions.app_dir(self.config)) else 'off',
                                         'os': update_watch.platform(), 'tz': getattr(local_tz(), 'key', '') or ''}
            self.fleet.make_card, self.fleet.tell = self.fleet_card, self.fleet_tell  # Fleet requests (machine/fleet/requests.py)
            self.fleet.notes_set_language = self.notes_set_language  # an intro's draft
            # Ask to review (machine/fleet/reviews.py): what a review of a to-do shows, accepted changes into the owner's own draft
            # (a new revision: Send stays theirs), and a review to-do closed once its reviewer answered
            self.fleet.review_subject, self.fleet.review_write = self.review_subject, self.review_write
            self.fleet.done_card = lambda card_id, choice, why, key: self.store.decide(card_id, choice, why, key, 'fleet')
            self.fleet.task_pages = self.email_handoff_round
            self.fleet.mail_files = self.share_files  # a shared client thread's attachments, read-only (machine/shared_graph/core.py)
            # A handoff the teammate accepted is theirs now: the owner's card is done, saying to whom (Undo brings it back).
            self.fleet.close_card = lambda card_id, why, key: self.store.decide_handoff(card_id, 'complete', why, key, key.removeprefix('fleet-handoff-'))
            # One with a done when (outcomes.py) waits for that result instead, until it shows or their Machine says done
            self.fleet.wait_result = self.store.handoff_result_wait
            # Handed off and not answered yet: the card waits under Later and comes back to check in if their Machine stays
            # quiet: within hours when due today, before a near deadline, the next work morning when urgent, else in 3 work
            # days (handoff_checkin); an answer, a decline or a done brings it back at once;
            # a decline brings it back to Ready, also when the owner closed it after handing it off.
            self.fleet.wait_card = lambda card_id, why, key, expected: self.store.wait_handoff(card_id, why, key, expected)
            self.fleet.wake_card = lambda card_id, key, handed_at: self.store.handoff_back(card_id, key, key.removeprefix('fleet-handoff-back-'), handed_at)
            self.fleet.retell_notice = lambda message_id, message: threading.Thread(
                target=self.fleet_retell, args=(message_id, message), daemon=True).start()
            # Briefs and free questions keep to the owner's hours; a free question is searched with the Machine's own search.
            self.fleet.hours = {'local_now': lambda: timeutil.clock(local_tz()), 'work_day': is_work_day, 'in_hours': in_hours,
                                'morning': lambda: WORK_HOURS['morning']}
            self.fleet.search = lambda accounts, query, limit: self.related(accounts, query=query, limit=limit)[0]
            self.fleet.card_task = card_task  # a handoff leads with what the teammate is asked to do, never a chat reply
            # A card made for a request that goes again: a silent acceptance not told, or a handoff its sender took back
            self.fleet.drop_card = lambda card_id, why=None, key=None: self.store.decide(
                card_id, 'reject', why or i18n.t('Teammate not reached'), key or 'fleet-silent-undo-' + secrets.token_hex(6), 'fleet')
            self.fleet.own_event = lambda event: own_or_joined(event, self.store.owner_user_ids)  # silent acceptance: only what the owner did
            self.fleet.notify_brief = self.fleet_notify_brief
            self.fleet.brief_card = fleet_brief_todos.card_maker(self.store)  # a brief line's to-do (machine/fleet/brief_todos.py)
            self.fleet.brief_reword = self.store.brief_reword  # and in its line's newer words
            self.fleet.remove_work = self.fleet_remove_work
            # Shared connectors (machine/fleet/shared_connectors.py): kept in config.json, checked with the connector's own profile read
            self.fleet.save_config = self.fleet_save_config
            self.fleet.connector_profile = self.shared_connector_profile
            self.fleet.share_token = self.shared_connector_token  # Stripe signed in: a fresh access token to send
            self.fleet.connect_delivered = self.fleet_connect_delivered  # Sign in with Intercom for this Machine (machine/fleet/core.py)
            self.fleet.draft_answer = self.question_soon  # a family member's question: its draft, apart from the Fleet's loop (machine/fleet/family_questions.py)
            self.fleet.notify_hold, self.fleet.hold_moved = self.question_notify_hold, self.question_moved  # an answer that goes by itself
            self.fleet.watch_connects = True  # and picked up a moment after consent, apart from the Fleet's loop (connects_watch)
            self.fleet.support_read = self.support_read  # Support access: the team's read, while the owner allows it (machine/fleet/core.py)
            self.fleet.woken = self.fleet_woken  # a source with news for this Machine: read it now
            self.meet_attach(lambda: dict(WORK_HOURS), local_tz)  # scheduling with Machines outside the Fleets (machine/app/meet.py)

    def fleet_woken(self, items):
        """Wakes from the control plane (its cloud/wakes.py): a source's own notice that it has news for this Machine,
        with no content. Each goes to its source's handler (slack_woken, outlook_woken), which reads that now."""
        for item in items[:50]:
            source = item.get('source') if isinstance(item, dict) else None
            handler = getattr(self, f'{source}_woken', None) if source in ('slack', 'outlook') else None
            try:
                if handler:
                    handler(item)
            except (ValueError, OSError, KeyError, TypeError, AttributeError, sqlite3.Error) as error:
                LOG.error('wake source=%s error=%s', source, type(error).__name__)

    def outlook_woken(self, item):
        """Graph told the control plane of new mail in an Outlook inbox (machine/fleet/mail_wake.py): that mailbox is checked now.
        A lifecycle notice (renew) has its subscription renewed at the next mail wake round (mail_wake_worker)."""
        account_id = mail_wake.account_for(self.fleet.meta, item.get('route'))
        if account_id is None:
            return
        if item.get('renew'):
            mail_wake.renew_soon(self.fleet.meta, self.fleet.set_meta, account_id)
        else:
            self.collector_wake(account_id)

    def mail_wake_worker(self):
        """Outlook new-mail wakes (mail_wake.round): every few minutes, while this Machine is on the Network (hosted, or
        paired). A lifecycle notice's renewal waits for the next round: Graph sends it well before the end."""
        while not self.stop.wait(mail_wake.EVERY_SECONDS):
            fleet_now = getattr(self, 'fleet', None)
            # also with no mailbox left: the last one's route is dropped then
            if fleet_now is not None and (mail_wake.mailboxes(self.config) or fleet_now.meta(mail_wake.KEY)):
                try:
                    mail_wake.round(fleet_now.relay, fleet_now.meta, fleet_now.set_meta, self.config)
                except (ValueError, OSError, KeyError, TypeError, sqlite3.Error) as error:
                    LOG.error('mail wake round error=%s', type(error).__name__)

    def fleet_live(self):
        """Paired just now from the dashboard (machine/fleet/pairing.py): the Fleet starts without a restart, with everything that
        hangs on it at start (skills, agent results, bug reports)."""
        if getattr(self, 'fleet', None) is not None:
            return self.fleet
        self.fleet_attach()
        if not self.fleet:
            return None
        self.fleet.set_meta('me_sent', None)  # a new pairing hears its addresses again (fleet.directory)
        if getattr(self, 'skills', None):
            self.skills.fleet = self.fleet
            self.fleet.skills = self.skills
        self.fleet.graph_build = self.graph_later
        self.fleet.about_you = self.about_you
        if getattr(self, 'agents', None) is not None:
            self.agents._network = lambda body: self.fleet.relay.call('POST', '/agent-results', body)
        self.fleet_stop = stop = threading.Event()  # a new one: a loop from before Unpair never wakes up again
        threading.Thread(target=self.fleet.run, args=(stop,), name='fleet', daemon=True).start()
        threading.Thread(target=self.bug_queue_worker, name='bug-queue', daemon=True).start()
        self.ai_reach_start(stop)  # its own address for AIs (machine/ai/reach.py)
        LOG.info('fleet started after pairing')
        return self.fleet

    def fleet_drop(self):
        """Unpaired from the dashboard: the Fleet's loop stops and nothing uses its token any more."""
        stop = self.__dict__.get('fleet_stop')
        if stop is not None:
            stop.set()
        self.fleet = None
        if getattr(self, 'skills', None):
            self.skills.fleet = None
        if getattr(self, 'agents', None) is not None:
            self.agents._network = None

    def fleet_can_ping(self):
        """Whether fleet_notify reaches the owner at all: a phone or computer with notifications, Telegram, or email,
        each on for results. With none, a Fleet question only waits on the dashboard (fleet.notify_round)."""
        push = any(push_reach(self.store, self.config, 'result'))  # a phone or computer it is on for
        with self.store.connect() as db:
            mail = mail_ready(self.config) and notify.allowed(db, 'result', 'email')
        return push or mail or (telegram_on(self.config) and self.notify_on('result', 'telegram'))

    def fleet_notify(self, rows):
        """Questions waiting for the owner: a phone notification, a Telegram message with quick buttons when Telegram is
        on, and an email if neither reached them (notify.reached) and it is still unanswered and unseen later. A
        teammate's handoff gets an email only when neither a phone nor Telegram reaches the owner, one of its own
        (hold_handoff). Returns the Telegram message id, which binds those buttons to these questions."""
        pings, tag = None, 'fleet-' + rows[0]['id']  # what arrived together goes as one notification (fleet.push_payload)
        for row in rows:
            try:
                if row['kind'] != 'handoff':
                    hold_mail(self.store, self.config, 'result', fleet.asks_line(row), 'fleet:' + row['id'], True, tag=tag)
                    continue
                pings = self.fleet_pings() if pings is None else pings
                if not pings:  # a teammate's handoff and nothing else reaches the owner: its own email
                    hold_handoff(self.store, self.config, row)
            except Exception as error:  # noqa: BLE001 - the notification goes on without its email
                LOG.warning('fleet mail hold error=%s', type(error).__name__)
        fleet_push(self.store, self.config, rows)
        if not telegram_on(self.config) or not self.notify_on('result', 'telegram'):
            return None
        result = fleet_telegram(self.config, fleet.telegram_message(rows, dashboard_link(self.config)))
        message_id = str(result.get('messageId') or '')
        if not re.fullmatch(r'\d+', message_id):
            return None
        with self.store.connect() as db:
            notify.reached(db, tag, 'telegram')
        return message_id

    def fleet_pings(self):
        """A Fleet question reaches the owner on their phone or in Telegram: an app to push to with push on for
        results, or Telegram on for them."""
        push = any(push_reach(self.store, self.config, 'result'))
        return push or (telegram_on(self.config) and self.notify_on('result', 'telegram'))

    def fleet_notify_notice(self, view, message):
        """A Fleet notice: a phone notification, and a Telegram message when Telegram is on (Confirm and Decline on a
        seat request, Open on the rest). Returns the Telegram message id, which binds those buttons to this notice."""
        fleet_notice_push(self.store, self.config, view)
        if not telegram_on(self.config) or not self.notify_on('result', 'telegram'):
            return None
        result = fleet_telegram(self.config, message)
        message_id = str(result.get('messageId') or '')
        return message_id if re.fullmatch(r'\d+', message_id) else None

    def fleet_notify_brief(self, text, url, titles=None):
        """The team brief is ready: a phone notification, and the brief itself in Telegram when Telegram is on (with
        Open only). Returns the Telegram message id. titles (its items, as the brief shows them) make the
        notification's body (notify.brief_line); with Text in notifications off, only how many."""
        subscriptions, phones = push_reach(self.store, self.config)
        if subscriptions or phones:
            # the tag names the Fleet: a tapped phone notification opens that brief (the dashboard's pushRoute)
            which = re.search(r'#fleet-brief=(fl_[0-9a-f]{16})$', url or '')
            tag = 'fleet-brief-' + which[1] if which else 'fleet-brief'
            with self.store.connect() as db:
                show = security_levels.notify_text(db, True)
            line = notify.brief_line(titles, show) if titles is not None else notify.clip(text.split('\n', 2)[-1], notify.APP_BODY) if show else ''
            push_send(self.store, self.config, subscriptions, {'title': i18n.t('What your Fleet saw'), 'body': line,
                                                               'url': url, 'tag': tag, '_body': line, 'actions': quick_web('view')},
                      'fleet-brief', kind='result', wake='fleet')
        if not telegram_on(self.config) or not self.notify_on('result', 'telegram'):
            return None
        result = fleet_telegram(self.config, {'text': text, 'buttons': [[{'text': i18n.t('Open the brief'), 'url': url}]] if url else []})
        message_id = str(result.get('messageId') or '')
        return message_id if re.fullmatch(r'\d+', message_id) else None

    def fleet_tell(self, text, anchor):
        """How the owner's own Fleet request went (an intro, a handoff): a phone notification, and a
        plain Telegram line with Open when Telegram is on. No buttons to act on: it only tells. Outside the owner's hours
        it waits for them (notify_step)."""
        if not timeutil.in_hours(timeutil.clock(timeutil.local_tz())):
            with self.store.connect() as db:
                notify.hold(db, 'fleet', 'result', '', 0, payload={'text': text, 'anchor': anchor})
            return
        about = re.fullmatch(r'(?:task-page|review)-([a-f0-9]{16})', anchor)  # about a to-do: that one; else what it is on the Fleet
        root = dashboard_link(self.config, '#card=' + about[1] if about else '#fleet=' + anchor)
        subscriptions, phones = push_reach(self.store, self.config)
        if subscriptions or phones:
            with self.store.connect() as db:
                show = security_levels.notify_text(db, True)
            body = text[:200] if show else ''
            push_send(self.store, self.config, subscriptions, {'title': i18n.t('Fleet update'), 'body': body, 'url': root, 'tag': 'fleet-' + anchor,
                                                               '_body': notify.clip(plain(body), notify.APP_BODY), 'actions': quick_web('view')},
                      'fleet=' + anchor, kind='result', wake='fleet')
        if telegram_on(self.config) and self.notify_on('result', 'telegram'):
            fleet_telegram(self.config, {'text': text, 'buttons': [[{'text': i18n.t('Open in To-dos'), 'url': root}]] if root else []})

    def fleet_retell(self, message_id, message=None, config=None):
        """config: in the bot of before (Fleet.bot_changed), where the message is `message_id` and here 'web-' and that."""
        try:
            message = message or self.fleet.telegram_view(f'web-{message_id}' if config else message_id)
            if message and telegram_on(self.config):
                fleet_telegram(config or self.config, message, message_id)
        except Exception as error:
            LOG.warning('fleet telegram edit error=%s', type(error).__name__)

    def fleet_action(self, name, args, owner_dashboard):
        """The owner's Fleet controls. From the owner's own dashboard; the one exception is a tap on the Telegram
        message sent for that very question (the plugin's owner key). Never an agent or a teammate."""
        if not owner_dashboard and not (name in ('fleet_decide', 'fleet_notice_decide') and args.get('source') == 'telegram'):
            raise OwnerError('The Fleet is set from the dashboard')
        if not getattr(self, 'fleet', None):
            raise OwnerError('This Machine is not in a Fleet')
        if not owner_dashboard and name == 'fleet_notice_decide':
            return self.fleet.decide_notice_from_telegram(str(args.get('id') or ''), args.get('choice'), args.get('message_id'))
        if not owner_dashboard:
            done = self.fleet.decide_from_telegram(str(args.get('id') or ''), args.get('choice'), args.get('message_id'))
            if done.get('status') == 'answered':  # the owner's own tap on "I'm in" just now: on their calendar too
                self.family_plan_add(str(args.get('id') or ''))
            return done
        if name == 'fleet_notice_decide':  # Confirm or Decline on the Fleet tab, on the terms that card showed
            return self.fleet.decide_notice(str(args.get('id') or ''), args.get('choice'), str(args.get('key') or ''), via='dashboard')
        if name == 'fleet_ask':
            kind = args.get('kind')
            question = fleet.parse_question(kind, args.get('question'))
            if not question:
                raise OwnerError('Ask about a company, a domain, an email address or a name')
            return self.fleet.ask(kind, question, fleet=args.get('fleet') or 'work')
        if name == 'fleet_decide':  # text: a free question's answer as the owner edited it
            done = self.fleet.decide(args.get('id'), args.get('choice'), text=args.get('text') if isinstance(args.get('text'), str) else None,
                                     note=args.get('note') if isinstance(args.get('note'), str) else None)
            added = done.get('card_id') and self.family_plan_add(str(args.get('id') or ''))
            return {**done, 'calendar': added} if added else done
        if name == 'family_plan_undo':  # Undo on "Added to your calendar": the event goes, the to-do gets its link back
            return self.family_plan_undo(str(args.get('id') or ''))
        if name == 'fleet_free':
            return self.fleet.ask_free(str(args.get('text') or ''), args.get('fleet') or 'work')
        if name == 'fleet_brief':
            return self.fleet.set_brief(args.get('every'), args.get('tell'))
        if name == 'fleet_slack_add':  # Add to Slack, Allow files or Allow reactions, The Machine in Slack's row in Connections
            return adding.start(self.fleet, self.config, args.get('fleet'), files=args.get('files'), desktop=args.get('desktop'))
        if name == 'fleet_slack_state':
            return adding.state(self.fleet, self.config)
        if name == 'fleet_share':  # share a connected Intercom with a Work Fleet: the members ticked, and every confirmed admin
            members = args.get('members') if isinstance(args.get('members'), list) else []
            return self.fleet.share(str(args.get('account') or ''), str(args.get('fleet') or ''), [str(m) for m in members][:200])
        if name == 'fleet_share_state':
            return self.fleet.signin_state(INTERCOM_READ)
        if name == 'fleet_share_ok':
            return self.fleet.share_ok(str(args.get('id') or ''), args.get('choice'))
        if name == 'fleet_share_replace':
            return self.fleet.share_replace(str(args.get('fleet') or ''), str(args.get('service') or ''), args.get('token'))
        if name == 'fleet_share_stop':
            return self.fleet.share_stop(str(args.get('fleet') or ''), str(args.get('service') or ''))
        if name == 'fleet_brief_hide':  # Not needed on one line of the team brief (its to-do closes too)
            return self.fleet.hide_brief_item(str(args.get('fleet') or ''), args.get('key'))
        if name == 'fleet_brief_todo':  # Ask or Not needed on a team brief line's to-do (machine/fleet/brief_todos.py)
            card = str(args.get('suggestion_id') or '')
            if args.get('do') == 'ask':
                return self.fleet.brief_todo_ask(card, str(args.get('text') or ''))
            if args.get('do') != 'skip':
                raise OwnerError('Pick Ask or Not needed')
            done = self.fleet.brief_todo_skip(card)
            if done['close']:  # the brief's own to-do: closed as the owner's Not needed; one it only joined stays
                self.store.decide(card, 'reject', i18n.t('Not needed'), 'fleet-brief-skip-' + secrets.token_hex(6), 'dashboard')
            return done
        if name == 'fleet_intro':  # ask one teammate who knows someone there for an intro
            return self.fleet.ask_intro(str(args.get('fleet') or ''), str(args.get('member_id') or ''), str(args.get('about') or ''),
                                        str(args.get('note') or ''))
        if name == 'fleet_handoff_draft':  # what a handoff of this card would send, to read and edit first
            return self.fleet.handoff_draft(str(args.get('suggestion_id') or ''))
        if name == 'fleet_handoff_email':  # someone not on the Network: an email draft on the card, sent by the owner
            return self.handoff_email(str(args.get('suggestion_id') or ''), str(args.get('email') or ''), str(args.get('title') or ''),
                                      str(args.get('summary') or ''), keep=args['keep'] if isinstance(args.get('keep'), list) else None,
                                      take=args.get('take') if isinstance(args.get('take'), bool) else None, name=str(args.get('name') or ''))
        if name in handoff_mail.ACTIONS:  # By email in the Hand off sheet: what can go, and the take line's setting
            return self.handoff_mail.action(name, args)
        if name == 'fleet_handoff_checkin':  # Check in now, on a to-do a teammate still has
            return self.handoff_checkin(str(args.get('suggestion_id') or ''), str(args.get('note') or ''))
        if name == 'fleet_handoff':
            card = str(args.get('suggestion_id') or '')
            with self.fleet.connect() as db:
                held = self.fleet.open_handoffs(db, card)
            if any((r['fleet'], r['member_id']) == (str(args.get('fleet') or ''), str(args.get('member_id') or '')) for r in held):
                # Handed to someone who still has it: a check-in on that handoff, not a second one
                return {**self.handoff_checkin(card, str(args.get('note') or '')), 'checkin': True}
            return self.fleet.hand_off(str(args.get('suggestion_id') or ''), str(args.get('fleet') or ''), str(args.get('member_id') or ''),
                                       str(args.get('title') or ''), str(args.get('summary') or ''), str(args.get('contact') or '') or None,
                                       sources=args['sources'] if isinstance(args.get('sources'), list) else args.get('sources') is not False,  # all, none or those kept
                                       replace=args.get('replace') is True)  # instead of whoever still has it
        if name == 'fleet_handoff_not_mine':  # Not mine, on a card that became the owner's by what they did: undone, the teammate told
            card = str(args.get('suggestion_id') or '')
            done = self.fleet.handoff_not_mine(card)
            if not done['joined']:  # a card made for it goes; one the owner already had stays, with its drafts and history
                self.store.decide(card, 'reject', i18n.t('Not mine'), 'fleet-not-mine-' + secrets.token_hex(6), 'dashboard')
            return done
        if name == 'fleet_handoff_mine':  # Do it myself, on a card a teammate handed back
            card = str(args.get('suggestion_id') or '')
            done = self.fleet.handoff_mine(card)
            self.store.handoff_mine_card(card)  # out of Waiting on others, without the handoff step: its own buttons lead
            return done
        if name == 'fleet_handoff_take_back':  # Take it back, while a teammate still has it: the owner's again, back from Later
            card = str(args.get('suggestion_id') or '')
            done = self.fleet.take_back(card)
            with self.store.connect() as db:
                row = db.execute('SELECT status FROM suggestions WHERE id=?', (card,)).fetchone()
            if row and row['status'] == 'snoozed':
                self.store.decide(card, 'accept', '', 'fleet-take-back-' + secrets.token_hex(6), 'dashboard')
            return done
        if name == 'fleet_review_options':  # Ask to review: who can review this to-do, and what goes
            return self.fleet.review_options(str(args.get('suggestion_id') or ''))
        if name == 'fleet_review_ask':  # one person in the matching Fleet: Work to Work, Personal to the Family
            return self.fleet.ask_review(str(args.get('suggestion_id') or ''), str(args.get('fleet') or ''), str(args.get('member_id') or ''),
                                         str(args.get('note') or ''), args['sources'] if isinstance(args.get('sources'), list) else args.get('sources') is not False)
        if name == 'fleet_review_withdraw':
            return self.fleet.withdraw_review(str(args.get('suggestion_id') or ''))
        if name == 'fleet_review_view':  # the tracked changes: who, when, the comment and each change
            return self.fleet.review_view(str(args.get('suggestion_id') or ''))
        if name == 'fleet_review_apply':  # 'all', a list of change ids, or 'ignore'; the owner's Send stays theirs
            picks = args.get('picks')
            return self.fleet.apply_review(str(args.get('suggestion_id') or ''), picks if picks in ('all', 'ignore') or isinstance(picks, list) else None)
        if name == 'fleet_review_reply':  # the reviewer: approved, changes, commented or declined; never a send
            return self.fleet.reply_review(str(args.get('suggestion_id') or ''), str(args.get('stage') or ''), str(args.get('comment') or ''),
                                           args.get('subject') if isinstance(args.get('subject'), str) else None,
                                           args.get('body') if isinstance(args.get('body'), str) else None)
        if name == 'fleet_rule':
            return self.fleet.set_rule(args.get('fleet') or 'work', str(args.get('member_id') or ''), args.get('kind'),
                                       args.get('rule'), args.get('details'), args.get('scope'), bool(args.get('clear')))
        if name == 'fleet_learning_remove':  # a team learning, gone for the whole Fleet (machine/fleet/learnings.py)
            return self.fleet.remove_learning(args.get('fleet') or 'work', str(args.get('fp') or ''))
        if name == 'fleet_take':
            return self.fleet.take_over(str(args.get('suggestion_id') or ''))
        if name in CONTACT_ACTIONS:  # node: a person's node id, or 'me' for the owner's own card
            source, pick, note = str(args.get('node') or ''), args.get('pick'), str(args.get('note') or '')
            if name == 'fleet_contact_options':
                return {**self.fleet.contact_options(source), 'sent': self.fleet.contact_sent(source)}
            if name == 'fleet_contact_preview':
                return self.fleet.contact_preview(source, pick, note, str(args.get('fleet') or ''), str(args.get('member_id') or ''))
            if name == 'fleet_contact_send':  # shown: the preview's digest; confirmed: the extra OK for a Personal or private contact
                return self.fleet.contact_send(source, pick, note, str(args.get('fleet') or ''), str(args.get('member_id') or ''),
                                               str(args.get('shown') or ''), args.get('confirmed') is True)
            return self.fleet.contact_decide(str(args.get('id') or ''), str(args.get('choice') or ''))
        if name == 'fleet_friend':  # add by username; withdraw, accept, decline or block a request; remove, block or unblock a friend
            return self.fleet.friend_action(str(args.get('do') or ''), str(args.get('username') or ''), str(args.get('id') or ''),
                                            str(args.get('member_id') or ''))
        if name == 'fleet_network':  # find people I know, be findable, connect, not now, never, leave the Network
            return self.fleet.network_action(str(args.get('do') or ''), str(args.get('email') or ''), str(args.get('relation') or ''))
        if name == 'fleet_availability':  # ask one friend's Machine when they are busy (busy blocks only)
            return self.fleet.ask_availability(str(args.get('member_id') or ''), str(args.get('start') or ''), args.get('days'))
        if name == 'family_still_needed':  # a member already did it, but the owner still needs it: the line goes
            return self.fleet.keep_done_elsewhere(str(args.get('suggestion_id') or ''))
        if name == 'family_free':  # ask everyone in the Family when they are busy; the common free times show here
            return self.fleet.ask_family_free(str(args.get('start') or ''), args.get('days'))
        if name == 'family_todo':  # a to-do for one member, who accepts or declines it on their Machine
            return self.fleet.propose_todo(str(args.get('member_id') or ''), str(args.get('title') or ''), str(args.get('due') or '') or None,
                                           str(args.get('note') or ''))
        if name == 'family_question':  # a question to one member's Machine, answered by its owner (machine/fleet/family_questions.py)
            return self.fleet.ask_question(str(args.get('member_id') or ''), str(args.get('text') or ''))
        if name == 'family_question_ask_first':  # Activity: Ask me first again for whoever an answer went to by itself
            return self.fleet.question_ask_first(str(args.get('id') or ''))
        if name == 'family_invite':  # Invite (the account page's form, prefilled; nothing is sent here) or Not now (machine/fleet/family_invites.py)
            return self.fleet.family_invite(str(args.get('suggestion_id') or ''), str(args.get('do') or ''))
        if name == 'family_invite_setting':  # Settings, Fleet: Suggest inviting family
            return self.fleet.family_invite_set(args.get('on') is True)
        if name == 'family_event':  # a plan for the Family (or some of it): each says yes or no; nothing is written to a calendar
            return self.fleet.propose_event(str(args.get('title') or ''), str(args.get('start') or ''), str(args.get('end') or '') or None,
                                            str(args.get('place') or ''), str(args.get('note') or ''),
                                            [str(m) for m in args.get('to') or [] if isinstance(m, str)] or None)
        if name == 'fleet_meetings':
            self.fleet.set_meta('ask_meetings', bool(args.get('on')))
            return {'ask_meetings': self.fleet.meetings_on()}
        raise ValueError('Unknown Fleet action')

    def handoff_checkin(self, card_id, note=''):
        """Check in now, on a to-do a teammate still has (also Hand off again to that same teammate): a short nudge to them
        on the channel the to-do was asked on, drafted on the to-do for the owner to read, edit and Send, like any Do it.
        Nothing goes out from here, and their answer to the handoff still settles the to-do (CHECKIN_PREFIX). With no
        channel the Machine can send on: {'chat': True, 'why': ...}, and the chat opens instead. A to-do no longer with
        them (they answered meanwhile): {'gone': True}, nothing to do."""
        from machine.people import follow_ups
        from machine.store.decisions import CHECKIN_PREFIX, handoff_wait
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (card_id,)).fetchone()
            if not row:
                raise ValueError('Unknown suggestion')
            still = handoff_wait(db, dict(row)) or handoff_wait(db, dict(row), awake=True)
            if row['status'] in todo_states.CLOSED or not still:
                return {'gone': True}
            events = db.execute('SELECT account_id FROM events WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0 '
                                'ORDER BY occurred_at,id', (row['event_ids'] or '[]',)).fetchall()
        accounts = {a.get('id'): a for a in self.config.get('accounts') or [] if a.get('id')}
        # Where it was asked: the first of its messages on an account that can send (a Fleet-shared one only reads)
        channel = None
        for e in events:
            account = accounts.get(e['account_id'])
            can = follow_ups.sendable([account]) if account else set()
            if can:
                channel = sorted(can)[0]
                break
        name = still['name']
        if not channel:
            return {'chat': True, 'why': i18n.t('Nothing connected here can message {}. Check in from the chat.', name)}
        where = {'email': i18n.t('email'), 'slack': 'Slack', 'whatsapp': 'WhatsApp', 'telegram': 'Telegram', 'linkedin': 'LinkedIn',
                 'signal': 'Signal', 'imessage': 'iMessage', 'intercom': 'Intercom'}.get(channel, channel)
        ask = i18n.t('Check in with {} on {}: a short, specific nudge about this to-do, where it was asked. Draft it for me to read and send.', name, where)
        note = ' '.join(str(note or '').split())[:600]
        if note:
            ask += '\n' + note
        self.decide_action('decide', {'suggestion_id': card_id, 'choice': 'other', 'decision_id': CHECKIN_PREFIX + uuid.uuid4().hex,
                                      'feedback': ask}, owner_dashboard=True)
        return {'card': card_id, 'channel': channel, 'name': name}

    def fleet_save_config(self, change, restart):
        """A shared connector changed (machine/fleet/shared_connectors.py): the same change to config.json, then a restart when asked.
        Not take_accounts: the change is in the running config already, so nothing would look new to it."""
        if not getattr(self, 'config_path', None):
            raise OwnerError('This service cannot save its settings')
        import onboarding
        saved = onboarding.load(self.config_path)
        change(saved)
        onboarding.save(self.config_path, saved, by='unknown')  # the owner's own share or an admin's: not told here
        if restart:
            restart_self(5)

    def shared_connector_profile(self, service, account, token):
        """Reads a token's own profile once (Intercom: GET /me), as connecting does; ValueError when it doesn't work."""
        plugin = load_connector(service)
        if not plugin or not hasattr(plugin, 'Source'):
            raise OwnerError('That connector cannot be checked here')
        helpers = types.SimpleNamespace(**{**vars(CONNECTOR_HELPERS), 'credential': lambda config, name: token})
        try:
            plugin.Source(self.config, account, helpers).connect()
        except SourceError as error:
            raise OwnerError('account_identity_mismatch' in str(error) and 'That token is for another workspace'
                             or 'That token does not work: ' + str(error)) from None
        return account

    def shared_connector_token(self, service, account, min_left=0):
        """The token a Fleet admin's Machine sends for its shared account: (token, seconds it works, None: lasts). A
        signed-in Stripe account's is an access token for an hour, never the sign-in (connectors/stripe.py share_token)."""
        plugin = load_connector(service)
        if not plugin or not callable(getattr(plugin, 'share_token', None)):
            return None, None
        try:
            return plugin.share_token(self.config, account, CONNECTOR_HELPERS, min_left=min_left)
        except SourceError as error:
            LOG.info('shared connector token unavailable service=%s error=%s', service, error)
            return None, None

    def fleet_remove_work(self, item):
        """The control plane, through the Network: remove a Work Fleet's company data (machine/work_removal.py), then restart."""
        if not getattr(self, 'config_path', None):
            raise OwnerError('This service cannot save its settings')
        result = work_removal.remove(self.config_path, item.get('domains') or [], item.get('companies') or [], store=self.store,
                                     fleet_id=item.get('fleet_id'),  # the Fleet left: another Work Fleet's history stays
                                     stays=item.get('stays'), unsure=item.get('unsure') or [])
        with self.store.connect() as db:  # also when no account was the Fleet's: what was said to the bot through it
            bot_jobs.forget(db, work_removal.fleet_ids(item.get('fleet_id')))
        LOG.info('work removal accounts=%s kept=%s past=%s events=%s cards=%s', len(result['accounts']), len(result.get('kept') or []), len(result.get('past') or []), result['events'], result['cards'])
        if result['accounts']:
            result['restarting'] = restart_self(5)
        return result

    def kept_lessons_action(self, name, args, owner_dashboard=False):
        """The owner's own lessons that wait after leaving a Work Fleet (machine/learning/kept_lessons.py): keep or remove."""
        if not owner_dashboard:
            raise OwnerError('Only the owner keeps or removes these, on the dashboard')
        return kept_lessons.decide(self.store, args.get('keep'), args.get('remove'))

    def forget_device_grant(self, account, grant=True):
        """A Google, Microsoft, Zoom, Stripe or Slack account signed in from this paired Machine's dashboard (onboarding.connect_grant),
        disconnected: once no account on that sign-in is left, the access tokens kept in memory for it go (a Disconnect
        no longer restarts the app, which dropped them), and with grant (not on a hosted Machine, whose control plane
        keeps the sign-in) its refresh token is forgotten here (Google's revoked) and the control plane forgets this
        Machine had it, so nothing refreshes it again."""
        signin = signin_key(self.config, account)
        if account.get('transport') != 'broker' or signin is None:
            return
        provider, email = signin
        if any(a.get('id') != account['id'] and signin_key(self.config, a) == signin for a in self.config.get('accounts', [])):
            if grant and account.get('service') == 'ms_todo':
                self.tell_grant_forget(provider, email, service='ms_todo')
            return
        if provider == 'slack':
            from machine.sources import slack_api
            slack_api.forget_token(account)
        elif provider in ('google', 'google_meet', 'google_tasks', 'search_console'):
            from machine.sources import google_api
            google_api.forget_tokens(provider, email)
        elif provider in ('zoom', 'stripe', 'salesforce'):
            getattr(load_connector(provider), 'forget_token', lambda key: None)(email)
        if grant:
            self.forget_signin(provider, email)

    def forget_signin(self, provider, email, older_than=None):
        """A sign-in no account uses any more, forgotten here (mail_grants) and at the control plane. older_than: only
        one kept here at least that many seconds (grant_sweep), checked under the sign-ins' own lock. True if forgotten."""
        from machine.sources import mail_grants
        try:
            gone = mail_grants.forget(self.config, provider, email, older_than=older_than) if older_than is not None \
                else (mail_grants.forget(self.config, provider, email) or True)
        except (mail_grants.GrantError, OSError) as error:
            LOG.warning('sign-in not forgotten provider=%s error=%s', provider, type(error).__name__)
            gone = older_than is None  # a Disconnect still tells the control plane; the sweep tries at the next start
        if gone:
            self.tell_grant_forget(provider, email)
        return bool(gone)

    def tell_grant_forget(self, provider, email, service=None):
        if getattr(self, 'fleet', None) is not None:
            try:
                self.fleet.relay.call('POST', '/grant-forget', {'provider': provider, 'email': email,
                                     **({'service': service} if service else {})}, timeout=30)
            except Exception as error:  # noqa: BLE001 - the local connection is already removed
                LOG.warning('grant forget not sent provider=%s error=%s', provider, type(error).__name__)

    def grant_sweep(self):
        """Once after a start, on a self-hosted Machine: a sign-in kept here that no connection uses any more is
        forgotten, as Disconnect does (forget_device_grant), and the control plane is told while it is paired. Disconnect saves config.json first and forgets after, so a
        stop between the two left the sign-in kept for good. Never one a setup may still be adding: not while a setup
        runs here (under connect_lock, which a setup's start and Disconnect take), never one kept in the last
        GRANT_SWEEP_GRACE (a terminal's `assistant connect` keeps the sign-in before it saves the account), and an
        account in either the running config or config.json keeps it. Not on a hosted Machine: its control plane keeps
        its sign-ins. Returns how many it forgot."""
        from machine.sources import mail_grants
        manage = str(self.config.get('manage_url') or '')
        if manage.startswith('https://') or not self.config.get('database'):
            return 0
        with self.__dict__.setdefault('connect_lock', threading.Lock()):
            if any(v.get('state') == 'running' for v in self.__dict__.setdefault('connect_sessions', {}).values()):
                return 0
            accounts = list(self.config.get('accounts') or [])
            try:
                saved = google_api.upgrade(json.loads(self.config_path.read_text())).get('accounts') if getattr(self, 'config_path', None) else []
            except (OSError, ValueError, AttributeError):
                return 0  # a file being written, or unreadable: nothing is known to be unused
            accounts += [a for a in saved or [] if isinstance(a, dict)]
            both = {'accounts': accounts}  # a Docs connection's provider is told from either's Outlook (docs.provider)
            used = {signin_key(both, a) for a in accounts} - {None}
            try:
                held = mail_grants.held(self.config)
            except mail_grants.GrantError:
                return 0
            forgot = 0
            for provider, email in held:
                if provider in SWEPT_SIGNINS and (provider, email) not in used:
                    forgot += self.forget_signin(provider, email, older_than=GRANT_SWEEP_GRACE)
        if forgot:
            LOG.info('sign-ins no connection uses forgotten: %d', forgot)
        return forgot

    def grant_sweep_worker(self):
        """grant_sweep a minute after the start (the start's own work first), then every GRANT_SWEEP_EVERY. Never stops
        the service."""
        wait = 60
        while not self.stop.wait(wait):
            wait = GRANT_SWEEP_EVERY
            try:
                self.grant_sweep()
            except Exception as error:  # noqa: BLE001 - tried again at the next round
                LOG.warning('sign-in sweep error=%s', type(error).__name__)

    def fleet_connect_delivered(self, body):
        """A sign-in sealed for this paired Machine (machine/fleet/core.py connects_round): connected the way the dashboard's
        Connections, Add does (onboarding.connect_delivered), then the running app reads it. Only the `connect` command."""
        import onboarding
        if not isinstance(body, dict) or body.get('command') != 'connect' or not isinstance(body.get('args'), dict):
            return {'ok': False, 'error': 'Not something this Machine connects this way.'}
        if not getattr(self, 'config_path', None):
            return {'ok': False, 'error': 'This Machine cannot save its settings.'}
        if body['args'].get('source') == INTERCOM_READ:
            try:
                return self.fleet.share_read_delivered(body['args'].get('ref'), body['args'].get('token'))
            except OwnerError as error:
                return {'ok': False, 'error': str(error)}
        grant = body['args'].get('grant') if isinstance(body['args'].get('grant'), dict) else {}
        if body['args'].get('source') == 'slack' and (other := emoji_ask.refused(self, str(grant.get('email') or '').strip().lower())):
            return {'ok': False, 'error': other}
        lock = self.__dict__.setdefault('connect_lock', threading.Lock())
        with lock:
            if any(v['state'] == 'running' for v in self.__dict__.setdefault('connect_sessions', {}).values()):
                return {'ok': False, 'error': 'Another source is being added on this Machine. Sign in again once that is done.'}
            try:
                team = self.team_domains() if body['args'].get('source') in ('google', 'microsoft') and hasattr(self, 'team_domains') else ()
                result = onboarding.connect_delivered(self.config_path, body['args'], team)
            except onboarding.SetupError as error:  # its words name the step, never what it carried
                if error.code:  # the redacted label behind those words, for a later look
                    LOG.warning('connect delivered source=%s failed code=%s', body['args'].get('source'), error.code)
                return {'ok': False, 'error': error.message, **({'code': error.code} if error.code else {})}
        LOG.info('connect delivered source=%s replies=%s', body['args'].get('source'), result.get('replies'))
        # the running app reads it now (follow_config), a connection signed in again too, whose config.json may be as it was; else a restart
        sign = (grant.get('provider'), str(grant.get('email') or '').strip().lower())
        again = [a['id'] for a in self.config.get('accounts') or [] if not a.get('shared') and signin_key(self.config, a) == sign]
        result['restarting'] = self.take_accounts(account_ids=again)[1]
        return result

    def fleet_circles(self):
        """Which of the people in the owner's Fleets are in a Work Fleet, Family or Friends, by address (graph.circles):
        someone only in Family or Friends is a Personal contact."""
        if not getattr(self, 'fleet', None):
            return {}
        try:
            return graph.circles(self.fleet.fleets())
        except (fleet.Off, ValueError, OSError, sqlite3.Error, KeyError, TypeError, AttributeError):
            return {}

    def fleet_addresses(self):
        """The addresses of the people in the owner's Fleets (Work, Family, Friends): one they use too is never the
        owner's own (machine/own_addresses.py)."""
        if not getattr(self, 'fleet', None):
            return set()
        try:
            return {str(e).strip().lower() for f in self.fleet.fleets().values() for m in f.get('members') or ()
                    if isinstance(m, dict) and not m.get('me') for e in m.get('emails') or ()}
        except (fleet.Off, ValueError, OSError, sqlite3.Error, KeyError, TypeError):
            return set()

    def team_accounts(self):
        """The accounts whose messages a Work Fleet's Shared Graph may carry (the connections each owner shares, graph_accounts)."""
        if not getattr(self, 'fleet', None):
            return []
        try:
            return sorted({a for ref in self.fleet.work_fleets() for a in self.fleet.graph_accounts(ref)})
        except (ValueError, KeyError, TypeError, sqlite3.Error):
            return []

    def share_groups(self):
        """The groups unsure threads already have (shared_graph.groups), for the history pass to reuse."""
        try:
            with self.store.connect() as db:
                shared_graph.ensure(db)
                return shared_graph.groups(db)
        except sqlite3.Error:
            return []

    def family_plan_calendar(self, wait=True):
        """The calendar "I'm in" adds a Family plan to: the owner's own Google calendar, on a sign-in that may write to it
        and a connection that can do things. None: the plan's to-do keeps its "Add to my calendar" link."""
        return next((c for c in writable_calendars(self.config, wait=wait) if c['own']), None)

    def family_plan_add(self, ask_id, transport=None):
        """The owner tapped "I'm in" on a Family plan: it goes on their own calendar with nobody invited (sendUpdates
        none, no guests: calendar_write without guests), once per plan. Any failure leaves the yes as it is and the
        to-do with its link. Returns {name, id} for the toast's Undo, else None."""
        plan = self.fleet.family_plan(ask_id) if getattr(self, 'fleet', None) else None
        target = plan and self.family_plan_calendar()
        if not target:
            return None
        change = family.calendar_change(plan['question'], local_tz())
        try:
            done = self.calendar_write({**change, 'calendar': target['id'], 'request_id': family.plan_request(ask_id)}, transport)
        except Exception as error:  # noqa: BLE001 - the yes stands; the link is the way to add it
            LOG.info('family plan calendar error=%s', type(error).__name__)
            return None
        if done.get('status') != 'done' and not done.get('duplicate'):
            return None
        self.family_plan_on(ask_id, target['name'])
        return {'name': target['name'], 'id': ask_id}

    def family_plan_on(self, ask_id, calendar=None):
        """The plan's to-do says where it went (family.plan_body); a to-do closed since keeps its text."""
        found = self.fleet.family_plan_text(ask_id, calendar)
        if found:
            try:
                self.store.review_body(*found)
            except ValueError:
                pass

    def family_plan_undo(self, ask_id, transport=None):
        """Undo on a Family plan "I'm in" added: its event goes from the owner's calendar (nobody told), their yes stays,
        and the to-do shows the "Add to my calendar" link again. Only the event that tap made; not one with guests now."""
        if not self.calendar_write_undo(family.plan_request(ask_id), transport):
            raise OwnerError(i18n.t('That plan isn’t on your calendar.'))
        self.family_plan_on(ask_id)
        return {'removed': True}

    def fleet_view(self):
        """The Fleet tab, with each member who is in the graph linked to their person there."""
        view = self.fleet.view()
        if any(f.get('kind') == family.KIND for f in view.get('fleets') or ()):  # "I'm in" says where a plan goes; no grant check inline
            view['plan_calendar'] = (self.family_plan_calendar(wait=False) or {}).get('name')
        if (view.get('network') or {}).get('ask'):  # not on the first day: a day after the first messages came in, the first look done
            day = (timeutil.clock() - dt.timedelta(days=1)).astimezone(dt.timezone.utc).isoformat()
            with self.store.connect() as db:
                view['network']['ask'] = self.first_look_over(db) and bool(
                    db.execute("SELECT 1 FROM sync_activity WHERE status='success' AND at<=? LIMIT 1", (day,)).fetchone())
        try:
            view['shared'] = self.fleet.shared_view()  # shared connectors: what this Machine shares or holds, and OKs to give
        except (ValueError, OSError, KeyError, TypeError, fleet.Off) as error:
            LOG.info('shared connectors view error=%s', type(error).__name__)
        try:
            with self.store.connect() as db:
                found = {(x['fleet'], x['member_id']): node for node, m in self.graph_fleet_marks(db).items() for x in m['in']}
        except sqlite3.Error:
            found = {}
        for f in view.get('fleets') or ():
            for p in f.get('people') or ():
                if found.get((f.get('id'), p.get('member_id'))):
                    p['graph_node'] = found[(f['id'], p['member_id'])]
        return view

    def team_votes_due(self):
        """Once a day, with voting on: fetch other Machines' learnings, send votes judged earlier, and start one small
        judging turn when some wait (machine/learning/team_learnings.py). The turn waits for the usage budget like every background turn."""
        try:
            call = self.fleet.relay.call
            with self.store.connect() as db:
                due = team_learnings.votes_due(db)
            if due:
                with self.store.connect() as db:
                    team_learnings.set_pref(db, 'votes_fetched_at', now())  # tried today, also when the call fails
                answer = call('POST', '/learnings', {'action': 'candidates'})
                with self.store.connect() as db:
                    team_learnings.take_candidates(db, answer)
            team_learnings.send_votes(self.store.connect, call)
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                if not team_learnings.vote_on(db) or db.execute("SELECT 1 FROM profile_runs WHERE status IN ('starting','running')").fetchone():
                    return None
                evidence = team_learnings.vote_evidence(db)
                if not evidence:
                    return None
                run_id, started = uuid.uuid4().hex, now()
                db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto) VALUES(?,'starting',?,?,?,'team_votes',1)",
                           (run_id, started, started, journal_scrub.dumps(db, evidence)))
            return run_id
        except Exception as error:  # the Network or the control plane is away: next time
            LOG.warning('learning votes error=%s', type(error).__name__)
            return None

    def fleet_learn_due(self, current=None):
        """At most once a day, in a Standard Work Fleet that shares its Team Graph: one small background turn reads a few
        threads the Team Graph already shares with the team and writes general team learnings (machine/fleet/learnings.py).
        Nothing is asked per learning; the owner's learnings switch turns it off. It waits for the usage budget like
        every background turn. When too little is new, it looks again an hour later."""
        current = current or timeutil.clock()
        if time.monotonic() - getattr(self, '_fleet_learn_tried', -3600) < 3600:
            return None
        self._fleet_learn_tried = time.monotonic()
        try:
            with self.store.connect() as db:
                fleet_learnings.ensure(db)
                if not fleet_learnings.due(db, current):
                    return None
                names = team_learnings.known_names(db, self.config)
                for ref in self.fleet.work_fleets():
                    inputs = self.fleet.learn_inputs(db, ref)
                    evidence = inputs and fleet_learnings.evidence(db, ref, inputs['gate'], inputs['accounts'], inputs['team_side'],
                                                                   inputs['company'], names, current)
                    if not evidence:
                        continue
                    db.execute('BEGIN IMMEDIATE')
                    if db.execute("SELECT 1 FROM profile_runs WHERE status IN ('starting','running')").fetchone():
                        return None
                    run_id, started = uuid.uuid4().hex, now()
                    db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto) VALUES(?,'starting',?,?,?,'fleet_learn',1)",
                               (run_id, started, started, journal_scrub.dumps(db, evidence)))
                    return run_id
        except Exception as error:  # noqa: BLE001 - a Fleet directory or Graph not ready yet: next time
            LOG.warning('team learnings error=%s', type(error).__name__)
        return None

    def team_votes_send(self, run_id):
        with self.store.connect() as db:
            judged = team_learnings.finish_votes(db, run_id)
        if judged and getattr(self, 'fleet', None):
            try:
                team_learnings.send_votes(self.store.connect, self.fleet.relay.call)
            except Exception as error:
                LOG.warning('learning votes error=%s', type(error).__name__)

    def learnings_share(self, args):
        if not getattr(self, 'fleet', None):
            raise OwnerError('Sharing needs The Machine Network. Nothing was sent.')
        if args.get('auto') is True:  # "Send automatically from now on", ticked in the offer: checked before anything goes
            with self.store.connect() as db:
                if team_learnings.careful_floor(db):
                    raise OwnerError('A Careful Work Fleet keeps asking each time.')
        result = team_learnings.share(self.store.connect, self.config, str(args.get('id') or ''), args.get('items'), args.get('named') is True,
                                      self.fleet.relay.call, code_version())
        if args.get('auto') is True:
            with self.store.connect() as db:
                team_learnings.set_auto(db, True)
        return result

    def learnings_auto_send(self):
        """Send learnings automatically (team_learnings.auto_send), when the owner chose it; quiet when the Network is away."""
        if not getattr(self, 'fleet', None):
            return None
        try:
            result = team_learnings.auto_send(self.store.connect, self.config, self.fleet.relay.call, code_version())
        except Exception as error:  # noqa: BLE001 - the next step tries again
            LOG.warning('learnings auto send error=%s', type(error).__name__)
            return None
        if result:
            LOG.info('learnings sent automatically count=%s', result.get('count'))
        return result

    def learnings_take_back(self):
        """What went to The Machine team from a note found too private since is withdrawn (team_learnings.take_back)."""
        try:
            gone = team_learnings.take_back(self.store.connect, self.config, self.fleet.relay.call)
        except Exception as error:  # noqa: BLE001 - the next step tries again
            LOG.warning('learnings take back error=%s', type(error).__name__)
            return None
        if gone:
            LOG.info('learnings taken back count=%s', gone)
        return gone

    def learnings_withdraw(self, args):
        if not getattr(self, 'fleet', None):
            raise OwnerError('Withdrawing needs The Machine Network.')
        return team_learnings.withdraw(self.store.connect, self.config, str(args.get('id') or ''), args.get('n'), self.fleet.relay.call)

    def graph_fleet_marks(self, db):
        """Who in the graph is in the owner's Fleets, Family or Friends: from the Network directory this Machine keeps,
        never by asking their Machine (graph.fleet_marks). Nothing without a Fleet."""
        if not getattr(self, 'fleet', None):
            return {}
        try:
            return copy.deepcopy(shared_graph_kept.fleet_marks(db, self.fleet.fleets()))  # kept between requests (stamps.py)
        except (sqlite3.Error, ValueError, TypeError, KeyError, AttributeError):
            return {}

    def learning_undo_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner undoes a learned change, on the dashboard')
        done = self.store.undo_learning(args.get('id'))
        if done.pop('graph', False):  # a fix in the Graph put back (machine/learning/corrections.py)
            self.correction_refresh()
        return done
