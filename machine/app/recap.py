"""The weekly recap in the service (refactor PR 26): the recap message with its Graph and sharing lines and its
buttons, the step that makes one and pushes it, and the owner's choices on it. Moved out of assistant.App as is. A
mixin of assistant.App (APP_MIXINS)."""
import collections
import datetime as dt
import hashlib
import json
import re
import secrets
import subprocess
import threading

from machine.people import bounces
from machine.routines import goals
from machine.graph import core as graph
from machine.meetings import calendar_busy
import i18n
from machine.cards import looks_done, waits_on_others
from machine.config import LOG
from machine.delivery.push import APP_EMPTY, app_wake, push_node, quick_web
from machine.delivery.telegram import DeliveryNotSent, telegram_request
from machine.model_usage import telegram_account, telegram_on
from machine.kinds import KINDS
from machine.mail_senders import chat_said
from machine.sources.android import android_app_shown
from machine.sources.calendar import calendar_keys, calendar_owned
from machine import feature_flags
from machine.sources.exclusions import default_exclusions
from machine.app.recap_settings import recap_settings
from machine.store.first_look import FirstLookStore
from machine.text import encoded
from machine import night_pause
from machine import notify
from machine import security_levels
from machine.todos import still_needed
import timeutil
from timeutil import local_tz, now
from machine import todo_states
from machine.owner_error import OwnerError
from machine.dashboard_link import dashboard_link


def recap_escape(text):
    """Owner data in the recap's Telegram markdown: shown as written, never as formatting or a link."""
    return re.sub(r'([\\`*_\[\]~])', r'\\\1', str(text))


def recap_clip(text, limit=70):
    text = ' '.join(str(text or '').split())
    return text if len(text) <= limit else text[:limit - 1].rstrip() + '…'


def recap_noise(db, since):
    """Automated sources that were busy this week and led to no card, each with the `exclude` rule that would filter it:
    {(account, where): {'n', 'rule'}}. Only automated sources are candidates, never people's own conversations: a group chat
    the owner writes in this week, or a small circle of people, is someone's own chat (friends, family), not noise."""
    used = set()
    for (ids,) in db.execute('SELECT event_ids FROM suggestions'):
        used |= set(json.loads(ids))
    noise, circle = {}, collections.defaultdict(lambda: {'mine': 0, 'people': set()})
    for i, account, kind, m in db.execute('SELECT id,account_id,kind,metadata FROM events WHERE ingested_at>=? AND history=0', (since,)):
        m = json.loads(m)
        if (kind == 'whatsapp.message' and str(m.get('chat_id', '')).endswith('@g.us')) or (kind in ('telegram.message', 'signal.message', 'imessage.message') and m.get('chat_kind') == 'group'):
            chat = circle[(account, m['chat_id'])]  # who takes part, from every message in it (cards or not)
            if m.get('from_me'):
                chat['mine'] += 1
            elif m.get('sender_id') or m.get('from'):
                chat['people'].add(m.get('sender_id') or m.get('from'))
        if i in used:
            continue
        sender = re.sub(r'.*<|>.*', '', str(m.get('from') or '')).strip()
        if kind == 'slack.message' and m.get('channel_name') and not str(m['channel_name']).startswith('DM '):
            where, rule = '#' + m['channel_name'], {'channels': [m['channel_name']]}
        elif kind == 'whatsapp.message' and str(m.get('chat_id', '')).endswith('@g.us'):
            where, rule = chat_said(m.get('chat_name') or 'WhatsApp group'), {'chats': [m['chat_id']]}
        elif kind in ('telegram.message', 'signal.message', 'imessage.message') and m.get('chat_kind') == 'group' and m.get('chat_id'):
            where, rule = chat_said(m.get('chat_name') or KINDS[kind]['via'] + ' group'), {'chats': [m['chat_id']]}
        elif kind == 'android.notification' and m.get('package_name'):
            app = android_app_shown(m['package_name'], m.get('app_name'))  # com.Slack → Slack, com.linkedin.android → LinkedIn
            if not app:
                continue  # an app with no name to say: no offer that reads " notifications"
            where, rule = app + ' notifications', {'packages': [m['package_name']]}
        elif kind in ('gmail.message', 'salesflare.email') and sender and (
                bounces.system_sender(sender) or re.search(r'(?i)no-?reply|notification|alert|digest|news|mailer|updates?@', sender)):
            where, rule = sender, {'senders': [sender.lower()]}
        else:
            continue
        noise.setdefault((account, where), {'n': 0, 'rule': rule})['n'] += 1
    own = lambda account, rule: any(c['mine'] or len(c['people']) <= RECAP_CIRCLE for c in [circle[(account, rule['chats'][0])]]) if 'chats' in rule else False
    return {k: v for k, v in noise.items() if not own(k[0], v['rule'])}


def recap_named(node):
    """Someone known by a name of their own: not an address or a domain, and not their organization's own name
    (a company's desk writing as the company, like a support team signing with the product's name)."""
    name = ' '.join(str(node.get('name') or '').split())
    if not name or '@' in name or re.search(r'\S\.[a-z]{2,}\b', name, re.I):
        return False
    org = str(node.get('org') or '').removeprefix('org:').casefold()
    labels = [label for label in org.split('.')[:-1] if label]
    return not (len(name.split()) == 1 and any(name.casefold() in label for label in labels))


RECAP_CIRCLE = 8  # a group chat with this many others or fewer is a circle of people, not a broadcast


RECAP_CHOICES = {'noise': ('filter', 'keep', 'undo'), 'snoozed': ('drop', 'now', 'keep'), still_needed.KIND: ('drop', 'keep')}


RECAP_DONE = {'filtered': 'No longer checked', 'kept': 'Kept', 'dropped': 'Not needed', 'started': 'Started'}


# Recaps sent before each choice had its own message: their buttons sit under the recap, numbered like its lines.
RECAP_DONE_NUMBERED = {**RECAP_DONE, 'filtered': 'Filtered'}


def recap_buttons(items, numbered=False):
    """One row per line still open: Stop reviewing / Keep reviewing for a busy source, Not needed / Do it / Keep for a
    card snoozed again and again; a filtered source keeps Undo. Each choice is its own message, so a label needs no
    number; numbered is for a recap sent before that, whose buttons sit under the whole recap."""
    rows = []
    for item in items:
        value = f"assistant:recap:{item['id']}:"
        label = (lambda text: f"{i18n.t(text)} {item['n']}") if numbered else i18n.t
        if item['status'] == 'open':
            choices = ([('Filter', 'filter'), ('Keep', 'keep')] if numbered else [('Stop checking', 'filter'), ('Keep checking', 'keep')]) \
                if item['kind'] == 'noise' else [('Not needed', 'drop'), ('Do it', 'now'), ('Keep', 'keep')]
            rows.append([{'text': label(text), 'value': value + choice} for text, choice in choices])
        elif item['status'] == 'filtered':
            rows.append([{'text': label('Undo'), 'value': value + 'undo'}])
    return rows


def recap_view(text, items):
    """A recap sent before each choice had its own message, as it stands now: each decided line says what was done,
    and only open lines keep their (numbered) buttons."""
    for item in items:
        if item['status'] in RECAP_DONE_NUMBERED:
            text = text.replace(item['line'], item['line'] + ' · **' + i18n.t(RECAP_DONE_NUMBERED[item['status']]) + '**', 1)
    return {'text': text, 'buttons': recap_buttons(items, numbered=True)}


def recap_choice_view(item):
    """One choice's own message as it stands now: its line, what was done once decided, and the buttons still open."""
    done = ' · **' + i18n.t(RECAP_DONE[item['status']]) + '**' if item['status'] in RECAP_DONE else ''
    return {'text': item['line'] + done, 'buttons': recap_buttons([item])}


def recap_presentation(buttons):
    """The same rows as Telegram presentation blocks for the message tool (send and edit)."""
    blocks = [{'type': 'buttons', 'buttons': [{'label': b['text'], 'action': {'type': 'callback', 'value': b['value']}} for b in row]} for row in buttons]
    return {'blocks': blocks or [{'type': 'buttons', 'buttons': []}]}


def recap_meetings(db, start, end, cards, routine=False, config=None):
    """The week ahead's meetings worth a line: the owner's own (calendar_owned: on a shared calendar, only those they
    organize or are invited to), with other people, said yes or not answered, and either a one-off or one with a card on
    it (a weekly one-on-one is routine, unless something is prepared for it). A meeting on two calendars shows once.
    routine: the routine ones too (the evening digest counts every meeting held). config: its accounts, so a calendar that is
    not read any more says nothing (calendar_busy.stopped)."""
    seen, out = set(), []
    for r in db.execute("SELECT id,account_id,title,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 AND occurred_at>=? AND occurred_at<? "
                        'ORDER BY occurred_at,id LIMIT 300', (start, end)):
        m = json.loads(r['metadata'])
        if not calendar_owned(m) or calendar_busy.stopped(config, r['account_id']):
            continue
        people = [x for x in m.get('attendees') or [] if isinstance(x, dict)]
        if m.get('access') == 'shared_read_only':  # 'self' there is the calendar's owner: the Machine's owner is by address
            mine = str(m.get('credential_account') or '').lower()
            is_me = lambda x: str(x.get('email') or '').lower() == mine
        else:
            is_me = lambda x: bool(x.get('self'))
        me = next((x for x in people if is_me(x)), {})
        card = cards.get(r['id'])
        if m.get('all_day') or me.get('responseStatus') == 'declined' or m.get('status') == 'cancelled':
            continue
        others = [x for x in people if not is_me(x)]
        if not others or (m.get('recurring_event_id') and not card and not routine):
            continue
        keys = calendar_keys(m, r['title'], r['occurred_at'], None)
        if keys & seen:
            continue
        seen |= keys
        out.append({'at': r['occurred_at'], 'title': r['title'], 'guests': len(others), 'card': card, 'account': r['account_id'], 'id': r['id']})
    return out


def weekly_recap_message(store, config, current=None):
    """The weekly recap (machine/app/recap_week.py: what is in it, and how each place writes it). Returns {'text', 'view',
    'items', 'nudge'}: text is the Telegram message, view what the others are written from, and each item one choice on
    the dashboard's page (not stored yet)."""
    from machine.app import recap_week
    view = recap_week.compose(store, config, current)
    return {'text': recap_week.telegram_text(view, dashboard_link(config)), 'view': view, 'items': view['items'], 'nudge': view['nudge']}


RECAP_MAIL_FLAG = 'recap_email'  # config.json, off by default (machine/feature_flags.py)


def recap_delivery(week):
    """The recap's id for the control plane's mailer, which sends one id once for this Machine: another try in the same
    week never mails it twice. As the digest's (notify.digest_delivery)."""
    return hashlib.sha256(('recap:' + week).encode()).hexdigest()[:32]


def weekly_recap(store, config, current=None):
    """The recap as the owner reads it on Telegram (nothing stored)."""
    return weekly_recap_message(store, config, current)['text']


class RecapApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'recap_decide': 'recap_decide_action', 'recap_page': 'recap_page_action', 'recap_tap': 'recap_tap_action'}

    def recap_push(self, view, week):
        """Without Telegram the recap goes to the dashboard app and the phone as a notification: how the week went and what
        needs the owner. It opens the page (#recap)."""
        from machine.app import recap_week
        with self.store.connect() as db:
            subscriptions = [dict(r) for r in db.execute('SELECT endpoint,p256dh,auth FROM push_subscriptions')]
            show = security_levels.notify_text(db)
        body = recap_week.push_text(view) if show else i18n.t(APP_EMPTY)
        if subscriptions and self.config.get('dashboard_host'):
            try:
                push_node(self.config, {'action': 'send', 'subscriptions': subscriptions,
                                        'payload': {'title': i18n.t('Your week'), 'body': body, 'url': dashboard_link(self.config, '#recap'),
                                                    'tag': 'recap-' + week, 'actions': quick_web('view')}})
            except (subprocess.TimeoutExpired, ValueError, KeyError) as error:
                LOG.warning('push recap error=%s', type(error).__name__)
        try:
            app_wake(self.store, self.config, 'digest', 'recap-' + week, line=i18n.t('Your week'),  # the app asks for both
                     detail=notify.clip(view['lead'], notify.APP_BODY) if show else '')
        except Exception as error:  # noqa: BLE001 - best effort, like the web push
            LOG.warning('app push recap error=%s', type(error).__name__)
        return {'messageId': 'web-recap-' + week}

    def recap_mail(self, view, week, mail=None):
        """The recap by email too, on a Machine with the `recap_email` flag, when the owner's email notifications for the
        digest are on (Settings, Notifications), through the control plane's mailer like the digest. Not with Careful or
        notification text off: the text would pass the mailer in the clear. True when the mailer took it."""
        if not feature_flags.on(self.config, RECAP_MAIL_FLAG):
            return False
        with self.store.connect() as db:
            notify.ensure(db)
            on, show = notify.allowed(db, 'digest', 'email'), security_levels.notify_text(db)
        target = on and show and self.notify_mail_target()
        if not target:
            if on:
                LOG.info('recap email skipped reason=%s', 'careful' if not show else 'not_paired')
            return False
        if view['empty']:  # a week with nothing to tell: an email of only a button is no use
            LOG.info('recap email skipped reason=nothing_to_tell')
            return False
        from machine.app import recap_week
        took = bool((mail or notify.mail)(target[0], target[1], *recap_week.mail(view, dashboard_link(self.config)), delivery=recap_delivery(week)))
        if not took:  # why is in notify.mail's own line just above
            LOG.warning('recap email not sent week=%s', week)
        return took

    def recap_step(self, sender=None, current=None, mail=None):
        """Send the weekly recap once, Fridays from 16:00 (on unless the owner turned it off: recap_settings): one short
        message on Telegram, else a push to the dashboard app and the phone, and also an email where that is on (recap_mail).
        The whole week and its choices are kept with it for the dashboard's page. sender(message, buttons) and mail stand in
        for the delivery (tests)."""
        settings = recap_settings(self.config)
        if not settings.get('enabled'):
            return None
        current = current or dt.datetime.fromisoformat(now())
        local = current.astimezone(local_tz())
        if local.isoweekday() != settings.get('weekday', 5) or local.strftime('%H:%M') < settings.get('at', '16:00'):
            return None
        hour, minute = timeutil.hour_minute(settings.get('at', '16:00'))
        if not timeutil.in_hours(local) and timeutil.in_hours(local.replace(hour=hour, minute=minute)):
            return None  # late (a Machine that was off) and night by now
        week = local.strftime('%G-W%V')
        with self.store.connect() as db:
            since = (db.execute("SELECT at FROM milestones WHERE name='tracking_since'").fetchone() or [''])[0]
            if (current - dt.timedelta(hours=night_pause.NEW_INSTALL_HOURS)).isoformat() < since <= current.isoformat():
                return None  # set up today, still reading: "No to-dos done this week" says nothing true yet
            db.execute('BEGIN IMMEDIATE')
            if db.execute('SELECT 1 FROM recaps WHERE week=?', (week,)).fetchone():
                return None
            db.execute("INSERT INTO recaps(week,status,created_at) VALUES(?,'sending',?)", (week, now()))
        recap = weekly_recap_message(self.store, self.config, current)
        from machine.app import recap_week
        text, view, items = recap['text'], recap['view'], recap['items']
        on_telegram = sender is not None or telegram_on(self.config)
        with self.store.connect() as db:
            db.execute('UPDATE recaps SET text=?,page=? WHERE week=?', (text, encoded(recap_week.page(view)), week))
            for item in items:
                db.execute("INSERT INTO recap_items(id,week,n,kind,ref,line,data,status) VALUES(?,?,?,?,?,?,?,'open')",
                           (item['id'], week, item['n'], item['kind'], item['ref'], item['line'], encoded(item['data'])))
        if sender is None and not on_telegram:
            sender = lambda message, buttons: self.recap_push(view, week)
        sender = sender or (lambda message, buttons: telegram_request(self.config, {
            'action': 'send', 'channel': 'telegram', 'accountId': telegram_account(self.config), 'target': self.config.get('telegram_owner'),
            'message': message, 'presentation': recap_presentation(buttons)}))
        status, message_id, error = 'uncertain', None, None
        try:
            receipt = sender(text, [])
            message_id = receipt.get('messageId') or receipt.get('message_id')
            status = 'sent' if message_id else 'uncertain'
        except DeliveryNotSent as failure:
            status, error = 'not_sent', str(failure)
        except (subprocess.TimeoutExpired, ValueError):
            error = 'delivery_outcome_unknown'  # never resend blindly
        try:
            emailed = self.recap_mail(view, week, mail)
        except Exception as failure:  # noqa: BLE001 - best effort, like the push
            LOG.warning('recap email error=%s', type(failure).__name__)
            emailed = False
        if emailed and status == 'not_sent':  # the email went: no second try next round
            status = 'sent'
        with self.store.connect() as db:
            if status == 'not_sent':
                db.execute('DELETE FROM recap_items WHERE week=?', (week,))
                db.execute('DELETE FROM recaps WHERE week=?', (week,))  # nothing went out; try again later
            else:
                db.execute('UPDATE recaps SET status=?,message_id=?,error=? WHERE week=?', (status, message_id, error, week))
        if status != 'not_sent' and recap.get('nudge'):
            try:
                with self.store.connect() as db:
                    goals.nudged(db, recap['nudge'])  # mentioned: not again for a while
            except Exception as failure:
                LOG.warning('goals recap write error=%s', type(failure).__name__)
        return status

    def recap_view(self, item_id):
        """What a tap's message shows now, and that message: a choice's own message, or for a recap sent before each
        choice had one, the whole recap with its numbered buttons."""
        with self.store.connect() as db:
            item = db.execute('SELECT * FROM recap_items WHERE id=?', (item_id,)).fetchone()
            row = item and db.execute('SELECT text,message_id,page FROM recaps WHERE week=?', (item['week'],)).fetchone()
            if item and item['message_id']:
                return recap_choice_view(dict(item)), item['message_id']
            if row and row['page']:  # its choices are on the dashboard's page: the message stays as it went
                return None, None
            items = [dict(r) for r in db.execute('SELECT * FROM recap_items WHERE week=? ORDER BY n', (item['week'],))] if row else []
        return (recap_view(row['text'] or '', items), row['message_id']) if row else (None, None)

    def recap_bot_changed(self, db):
        """The recap's messages in the bot of before are no longer ours to change. The ids of those still open: [(item, message)]."""
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=60)).strftime('%G-W%V')
        found = db.execute("SELECT id,message_id FROM recap_items WHERE status IN ('open','filtered') AND message_id GLOB '[0-9]*' AND week>=? ORDER BY week DESC LIMIT 40",
                           (since,)).fetchall()
        for table in ('recap_items', 'recaps'):
            db.execute(f"UPDATE {table} SET message_id='web-'||message_id WHERE message_id GLOB '[0-9]*'")
        return [tuple(row) for row in found]

    def recap_retell(self, item_id, config=None, message_id=None):
        """The message a tap came from brought up to date: the line says what was done, its buttons go. config, message_id: in the bot of
        before (recap_bot_changed)."""
        try:
            view, kept = self.recap_view(item_id)
            message_id, config = message_id or kept, config or self.config
            if view and message_id and telegram_on(config) and not str(message_id).startswith('web-'):
                telegram_request(config, {'action': 'edit', 'channel': 'telegram', 'accountId': telegram_account(config),
                                               'target': config.get('telegram_owner'), 'messageId': str(message_id),
                                               'message': view['text'], 'presentation': recap_presentation(view['buttons'])})
        except Exception as error:
            LOG.warning('recap edit error=%s', type(error).__name__)

    def telegram_links(self):
        """Where OpenClaw reads the bot for the owner alone: the choices and Fleet questions still open in Telegram get a link in place of their
        buttons, as the to-dos do (openclaw_switch.new_buttons). What already has one stays as it is."""
        with self.store.connect() as db:
            since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=60)).strftime('%G-W%V')
            choices = [r[0] for r in db.execute("SELECT id FROM recap_items WHERE status IN ('open','filtered') AND message_id IS NOT NULL AND week>=? ORDER BY week DESC LIMIT 40", (since,))]
            asked = [r[0] for r in db.execute("SELECT DISTINCT telegram_message_id FROM fleet_in WHERE status='waiting' AND telegram_message_id IS NOT NULL LIMIT 40")] \
                if getattr(self, 'fleet', None) else []
        for item_id in choices:
            self.recap_retell(item_id)
        for message_id in asked:
            self.fleet_retell(message_id)

    def recap_filter(self, data, add):
        """Add (or, for Undo, take out) one `exclude` rule on one of the owner's own accounts, in config.json and at
        once for new signals. Signals already stored stay; only new ones are skipped."""
        import onboarding
        if not getattr(self, 'config_path', None):
            raise OwnerError('This can’t be changed on this Machine.')
        config = onboarding.load(self.config_path)
        account = next((x for x in config.get('accounts', []) if x.get('id') == data.get('account')), None)
        if not account or not isinstance(data.get('rule'), dict):
            raise OwnerError('That source is no longer connected')
        rules = account.setdefault('exclude', [])
        if add and data['rule'] not in rules:
            rules.append(data['rule'])
        elif not add:
            account['exclude'] = [r for r in rules if r != data['rule']]
        onboarding.save(self.config_path, config)
        live = next((x for x in self.config.get('accounts', []) if x.get('id') == account['id']), None)
        if live is not None:
            live['exclude'] = account['exclude']
            self.store.exclusions[account['id']] = (live.get('exclude') or []) + default_exclusions(self.config, live)

    def recap_decide(self, args, owner_dashboard=False):
        """A tap on the weekly recap: Filter, Keep or Undo on a busy source; Not needed, Do it or Keep on a card snoozed
        again and again. Also Keep or Drop on a to-do's own "Still needed?" (machine/todos/still_needed.py), from the dashboard only.
        Only the owner's own filters and cards change; nothing is sent to anyone. From Telegram only on the recap
        message that offered it."""
        item_id, choice = str(args.get('id') or ''), str(args.get('choice') or '')
        if not owner_dashboard and args.get('source') != 'telegram':
            raise OwnerError('Recap choices come from the recap message')
        with self.store.connect() as db:
            item = db.execute('SELECT i.*,r.message_id recap_message_id,r.week recap_week FROM recap_items i LEFT JOIN recaps r ON r.week=i.week WHERE i.id=?',
                              (item_id,)).fetchone()
        if not item or (item['kind'] != still_needed.KIND and item['recap_week'] is None):  # a recap's line needs its recap
            raise OwnerError('That recap line is no longer known')
        item = dict(item)
        on_todo = item['kind'] == still_needed.KIND  # asked on the to-do, not in a recap message
        if on_todo and not owner_dashboard:
            raise OwnerError('Still needed? is answered on the to-do')
        offered_in = item['message_id'] or item['recap_message_id']  # its own message, or the whole recap (sent before each choice had one)
        if not owner_dashboard and str(offered_in or '') != str(args.get('message_id') or ''):
            raise OwnerError('That Telegram message is not the recap this line was sent in')
        if choice not in RECAP_CHOICES[item['kind']]:
            raise ValueError('Unknown choice')
        decision = str(args.get('decision_id') or '') or 'recap:' + secrets.token_hex(8)
        if item['decision_id'] == decision:
            return {'status': item['status'], 'duplicate': True}
        if (choice == 'undo') != (item['status'] == 'filtered') or (choice != 'undo' and item['status'] != 'open'):
            return {'status': item['status'], 'reason': i18n.t('Already done: {}.', i18n.t(RECAP_DONE.get(item['status'], 'Open')).lower())}
        data, status = json.loads(item['data']), {'filter': 'filtered', 'keep': 'kept', 'undo': 'open', 'drop': 'dropped', 'now': 'started'}[choice]
        source = 'dashboard' if owner_dashboard else 'telegram'
        if choice in ('filter', 'undo'):
            self.recap_filter(data, choice == 'filter')
            with self.store.connect() as db:
                db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,'filter',?,?)",
                           (now(), ('Filter: ' if choice == 'filter' else 'Removed filter: ') + data.get('label', ''), item['id']))
        elif choice in ('drop', 'now'):
            card = item['ref']
            with self.store.connect() as db:
                row = db.execute('SELECT status FROM suggestions WHERE id=?', (card,)).fetchone()
            if not row or row['status'] in todo_states.CLOSED:
                status = 'dropped' if row and row['status'] == 'rejected' else 'kept'
                reason = 'That to-do is already closed.'
            else:
                reason = None
                if choice == 'drop':  # the dashboard's own Not needed
                    self.store.decide(card, 'reject', 'No longer needed' if on_todo else i18n.t('Marked not needed in the weekly recap'), decision + ':drop', source)
                else:  # Unsnooze, then Do it: preparing never sends anything without the owner's own tap on the card
                    result = self.store.decide(card, 'accept', '', decision + ':back', source) if row['status'] == 'snoozed' else {'status': row['status']}
                    if result.get('status') == 'pending':
                        self.store.decide(card, 'accept', '', decision + ':do', source)
            if reason:
                with self.store.connect() as db:
                    db.execute('UPDATE recap_items SET status=?,decision_id=?,decided_at=? WHERE id=?', (status, decision, now(), item['id']))
                if not on_todo:
                    threading.Thread(target=self.recap_retell, args=(item['id'],), daemon=True).start()
                return {'status': status, 'reason': reason}
        with self.store.connect() as db:
            db.execute('UPDATE recap_items SET status=?,decision_id=?,decided_at=? WHERE id=?', (status, decision, now(), item['id']))
        if not on_todo:  # a recap message shows what was done; a to-do just redraws
            threading.Thread(target=self.recap_retell, args=(item['id'],), daemon=True).start()
        return {'status': status}

    def recap_page_action(self, name, args, owner_dashboard=False):
        # the dashboard's page (#recap): the last recap as it went, with its choices as they stand now
        if not owner_dashboard:
            raise OwnerError('The recap is read in the dashboard')
        with self.store.connect() as db:
            row = db.execute("SELECT week,created_at,page FROM recaps WHERE page IS NOT NULL AND status!='sending' ORDER BY week DESC LIMIT 1").fetchone()
            items = [dict(r) for r in db.execute('SELECT id,kind,ref,data,status FROM recap_items WHERE week=? ORDER BY n', (row['week'],))] if row else []
        if not row:
            return {}
        choices = []
        for item in items:
            data = json.loads(item['data'])
            choices.append({'id': item['id'], 'kind': item['kind'], 'status': item['status'], 'title': data.get('title', ''), 'where': data.get('where', ''),
                            'said': data.get('said', ''), 'note': data.get('note', ''), **({'card': item['ref']} if item['kind'] == 'snoozed' else {})})
        return {**json.loads(row['page']), 'week': row['week'], 'at': row['created_at'], 'choices': choices}

    def recap_tap_action(self, name, args, owner_dashboard=False):
        # a line of the recap opened, wherever it was read: one more of its kind this week, on this Machine only
        from machine.app import recap_week
        if not owner_dashboard:
            raise OwnerError('The recap is read in the dashboard')
        with self.store.connect() as db:
            recap_week.tap(db, str(args.get('kind') or ''))
        return {'ok': True}

    def recap_decide_action(self, name, args, owner_dashboard=False):
        # a tap on the weekly recap's Filter, Keep, Undo, Not needed or Do it
        return self.recap_decide(args, owner_dashboard)

    def still_needed_step(self, current=None):
        """Still needed? (machine/todos/still_needed.py): asks once on each open to-do nobody touched for a week, and ends the question
        of one that closed. current: an ISO time (tests)."""
        asked = current or now(), lambda row: looks_done(row) or waits_on_others(row), local_tz()
        with self.store.connect() as db:  # read first: on a cold disk these reads took seconds, and every write waited
            if not FirstLookStore.still_needed_news(db, *asked):
                return []
        with self.store.connect() as db:  # the same again, now with the lock: whatever changed in between counts
            return FirstLookStore.still_needed_ask(db, *asked)
