"""Settings, Notifications (App.action): what reaches the owner and when, a page saying it is in use, a test
notification, and the phone's and browser's push subscriptions. Moved out of assistant.App's action as is. A mixin of
assistant.App (APP_MIXINS)."""
import datetime as dt
import re
import sqlite3
import subprocess

from machine.todos import clear_pace
import i18n
from machine import feature_flags, locale_prefs
from machine.app import morning_story
from machine.app.recap import recap_escape, recap_meetings
from machine.cards import looks_done, needs_owner, NOT_FOR_OWNER_SQL, snooze_choices, waits_on_others
from machine.config import LOG
from machine.delivery import desk, hand
from machine.delivery.push import (APP_GONE, app_wake, cloud_target, mail_ready, phone_app, push_reach, push_send, quick_web, reported,
                                   reply_waits, waiting_count, web_send)
from machine.delivery.telegram import DeliveryNotSent, telegram_request
from machine.model_usage import telegram_account, telegram_on
from machine.store.facts import suggestion_scope
from machine.store.promises import promise_text
from machine import notify
from machine import security_levels
from machine.todos import still_needed
from machine import todo_areas
from timeutil import hour_minute, in_hours, is_work_day, local_tz, next_work_day, now, WORK_HOURS
from machine import todo_states
from machine.owner_error import OwnerError
from machine.dashboard_link import dashboard_link
import timeutil
from machine import todo_kinds
from machine.routines import core as routines_core
from machine.routines import spam_auto


def done_today(db, start, current):
    """The to-dos closed as done between start and current (UTC ISO), by the owner or by The Machine (its closing
    decision, the one Undo takes back), not one that lapsed or was merged into another; the ones that matter first
    (urgent, then something went out for it, then the latest)."""
    rows = [dict(r) for r in db.execute(
        "SELECT s.id,s.title,s.urgent,s.account_ids,s.area,c.choice closed_by,coalesce(c.created_at,(SELECT max(d.created_at) FROM decisions d WHERE d.suggestion_id=s.id)) done_at,"
        "EXISTS(SELECT 1 FROM action_jobs j WHERE j.suggestion_id=s.id AND j.status IN ('sent','done')) went "
        "FROM suggestions s LEFT JOIN decisions c ON c.id=s.closed_decision_id WHERE s.status='completed' AND s.expired_at IS NULL "
        "AND s.id IN (SELECT suggestion_id FROM decisions WHERE created_at>=?)", (start,))]
    return sorted((r for r in rows if start <= str(r['done_at'] or '') <= current and r['closed_by'] != 'merge'),
                  key=lambda r: (int(r['urgent'] or 0), int(r['went'] or 0), str(r['done_at'])), reverse=True)


def to_read(db):
    """The ids of the to-dos that are something to read or sort, not to do (todo_kinds.reading_ids: a Daily digest's
    and a cleanup's). An area's digest leaves them out."""
    return todo_kinds.reading_ids(db)


class NotificationsApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'notify_set': 'notify_action', 'notify_active': 'notify_action', 'notify_preview': 'notify_action',
               'push_test': 'push_test_action', 'app_push_register': 'app_push_action_handler',
               'app_push_unregister': 'app_push_action_handler', 'push_subscribe': 'push_subscribe_action',
               'push_unsubscribe': 'push_subscribe_action', 'push_desk': 'push_desk_action',
               'area_digest': 'area_digest_action',
               'digest_sent': 'digest_sent_action', 'digest_row_hide': 'digest_row_hide_action'}

    def digest_row_hide_action(self, name, args, owner_dashboard=False):
        # To-dos, the Digest row opened or its × tapped: hidden on every device until the next digest goes out (or the
        # next day, for today's digest so far) (notify.digest_row, the status's digest_row). The owner's own dashboard only
        if not owner_dashboard:
            raise OwnerError('The digest is read in the dashboard')
        with self.store.connect() as db:
            notify.digest_row_hide(db, now())
        return {'digest_row': None}

    def digest_row_view(self):
        """What To-dos' Digest row shows, None when set aside (notify.digest_row): the status's digest_row."""
        with self.store.connect() as db:
            return notify.digest_row(db, dt.datetime.fromisoformat(now()), local_tz())

    def digest_sent_action(self, name, args, owner_dashboard=False):
        # A tapped digest notification, or its email's link: the last morning or evening digest as it went
        # (notify.digest_shown), {} when none is kept or the kind is neither. The owner's own dashboard only, as the
        # area digest
        if not owner_dashboard:
            raise OwnerError('The digest is read in the dashboard')
        with self.store.connect() as db:
            shown = notify.digest_shown(db, str(args.get('kind') or ''))
            if shown and not security_levels.notify_text(db, True):  # Careful since it went: no story
                shown['sections'] = [s for s in shown['sections'] if not s.get('story')]
            return shown

    def area_digest_action(self, name, args, owner_dashboard=False):
        # To-dos, Digest: each area's digest to read and copy (area_digests). The owner's own dashboard only: Personal
        # never reaches anyone else
        if not owner_dashboard:
            raise OwnerError('The digest is read in the dashboard')
        return self.area_digests()

    def notify_action(self, name, args, owner_dashboard=False):
        # Settings, Notifications (machine/notify.py)
        if not owner_dashboard:
            raise OwnerError('Notifications are set in the dashboard')
        if name == 'notify_active':  # a page says whether it is in use (visible, in focus, touched lately) or not
            client = str(args.get('client') or 'page')
            if not re.fullmatch(r'[a-z0-9]{1,16}', client):
                raise ValueError('Invalid page')
            # A headless browser (the web handler's automated, from its User-Agent) is never the owner in use
            on = args.get('active', True) is not False and not args.get('automated')
            try:
                idle = max(0, min(int(args.get('idle') or 0), 86400))
            except (TypeError, ValueError):
                idle = 0
            notify.mark_active(client=client, on=on, idle=idle)
            if on:
                with self.store.connect() as db:
                    notify.visited(db)  # kept: a few days without a visit and only the morning summary goes (notify.away)
            return {'active': notify.active()}
        if name == 'notify_preview':  # shown on the page only: nothing is sent
            digest = self.digest()
            return {'empty': not digest, 'text': digest['text'] if digest else '', 'push': digest['push'] if digest else None}
        with self.store.connect() as db:
            if args.get('kind') == 'digest' and args.get('channel') == 'story':  # Write it as a story, under the Morning digest
                notify.set_story(db, bool(args.get('on')))
            else:
                notify.set_pref(db, str(args.get('kind') or ''), str(args.get('channel') or ''), bool(args.get('on')))
        return self.notify_view()

    def push_test_action(self, name, args, owner_dashboard=False):
        # Settings or the nudge: one test notification to this device's own subscription
        if not owner_dashboard:
            raise OwnerError('Phone notifications are turned on in the dashboard app')
        if 'app_device' in args:  # the mobile app: a test wakeup to that phone only
            device = str(args.get('app_device') or '')
            with self.store.connect() as db:
                known = notify.APP_ID.fullmatch(device) and any(d['id'] == device for d in notify.app_devices(db))
            if known:
                if app_wake(self.store, self.config, 'test', 'push-test', device):
                    return {'sent': True}
                with self.store.connect() as db:  # app_wake forgets a registration the relay says is gone
                    if any(d['id'] == device for d in notify.app_devices(db)):
                        raise OwnerError('Couldn’t send a test notification. Try again.')
            raise OwnerError('Phone notifications are off. Turn them on in Settings, Notifications.')
        with self.store.connect() as db:
            row = db.execute('SELECT endpoint,p256dh,auth FROM push_subscriptions WHERE endpoint=?', (str(args.get('endpoint') or ''),)).fetchone()
        if not row:
            raise OwnerError('Notifications are off on this device. Turn them on first.')
        results = push_send(self.store, self.config, [dict(row)], {'title': i18n.t('Notifications are on'), 'body': i18n.t('This is how a new to-do shows up.'), 'url': '.', 'tag': 'push-test'}, 'test')
        if not any(200 <= r.get('status', 0) < 300 for r in results):
            raise OwnerError('The test didn’t go through. Turn notifications off and on again.')
        return {'sent': True}

    def app_push_action_handler(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Phone notifications are turned on in the dashboard app')
        return self.app_push_action(name, args)

    def push_subscribe_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Phone notifications are turned on in the dashboard app')
        endpoint = str(args.get('endpoint') or '')
        if not re.fullmatch(r'https://[^\s]{1,2000}', endpoint):
            raise ValueError('Invalid push subscription')
        with self.store.connect() as db:
            if name == 'push_unsubscribe':
                db.execute('DELETE FROM push_subscriptions WHERE endpoint=?', (endpoint,))
                return {'subscribed': False}
            keys = args.get('keys') or {}
            if not all(re.fullmatch(r'[A-Za-z0-9_-]{16,200}=*', str(keys.get(k) or '')) for k in ('p256dh', 'auth')):
                raise ValueError('Invalid push subscription')
            db.execute('''INSERT INTO push_subscriptions(endpoint,p256dh,auth,created_at,computer) VALUES(?,?,?,?,?)
                    ON CONFLICT(endpoint) DO UPDATE SET p256dh=excluded.p256dh,auth=excluded.auth,computer=excluded.computer''',
                       (endpoint, keys['p256dh'].rstrip('='), keys['auth'].rstrip('='), now(), args.get('computer') if args.get('computer') in desk.COMPUTERS else None))
            if notify.device_kind(args.get('computer')) == 'phone':  # a phone's browser is back
                notify.app_devices_back(db, 'web')
        return {'subscribed': True}

    def push_desk_action(self, name, args, owner_dashboard=False):
        # A page the desktop robot opened (?desk=): which browser is on that computer, and its push if it has one, so a
        # to-do's notification shows in one place there (machine/delivery/desk.py)
        if not owner_dashboard:
            raise OwnerError('Phone notifications are turned on in the dashboard app')
        endpoint = str(args.get('endpoint') or '')
        if endpoint and not re.fullmatch(r'https://[^\s]{1,2000}', endpoint):
            raise ValueError('Invalid push subscription')
        with self.store.connect() as db:
            desk.link(db, args.get('desk'), endpoint, now())
        return {'linked': True}

    def desk_look(self, ident, up, got=(), on='', none='', knows='', there=False):
        """What the desktop robot gets with its look at the status: the to-dos whose notifications wait for it, each with
        its snooze choices as the dashboard's, and a meeting about to start that has a briefing. {} for anything else,
        and while it may not speak. `browser`: it is quiet because a browser that may be on its computer has
        notifications on (desk.maybe), for an app that asks the person (none=). `call`: a video meeting going on now
        (desk.call), for its Record prompt, also while it may not speak. Each recording pilot gets its permission on
        every look and gets a call only while that permission is on."""
        for tag in desk.had(ident, got):  # it showed these: their waiting email goes (notify.reached)
            with self.store.connect() as db:
                notify.reached(db, tag, 'computer')
        found = desk.look(ident, up, got, on=on, none=none, hand=knows, there=there)
        if desk.ID.fullmatch(ident or '') and not self.__dict__.get('_desk_noted'):  # once a run: the setup to-do's row is done
            self.store.note_desktop_app()
            self._desk_noted = True
        if not desk.ID.fullmatch(ident or ''):
            return {}
        recording = desk.recording(on, self.config, getattr(self, 'config_path', None))
        with self.store.connect() as db:
            # also while it may not speak: Show me brings its own window to the front, and that look says what it showed
            raised = hand.look(db, ident, got) if feature_flags.on(self.config, hand.FLAG) else []
            current = dt.datetime.fromisoformat(now())
            if all(recording.values()):
                call = desk.call(db, current, self.config.get('accounts', []))
                if call:
                    recording['call'] = call
            if not up:
                return recording
            meeting = desk.meeting(db, current, lambda: self.meeting_prep_owner(db), (todo_states.REJECTED,))
            browser = desk.maybe(db, ident) if none else 0
        found = [{**n, 'snooze': snooze_choices(self.is_work_suggestion(n['id']))} for n in found] + raised
        return {'notices': found, **({'meeting': meeting} if meeting else {}), **({'browser': browser} if browser else {}),
                **recording}

    def hand_linked(self):
        """{'hand': the to-do whose own link opens Chat now} for the dashboard, or {} (hand.linked)."""
        if not feature_flags.on(self.config, hand.FLAG):
            return {}
        with self.store.connect() as db:
            todo = hand.linked(db)
        return {'hand': todo} if todo else {}

    def digest(self, current=None):
        """The morning digest as of `current` (notify.compose), or None when there is nothing to say."""
        current = current or dt.datetime.fromisoformat(now())
        digest = self.digest_composed(self.without_opened(self.digest_parts(current), current), self.spam_moved_lately(current), self.routines_ended_lately(current))
        if digest:
            # how many each area has open, numbers only (no titles): To-dos' Digest row says them (notify.digest_row).
            # Nothing done: the morning digest doesn't recap the day (the evening digest does)
            digest['counts'] = {a: {'done': 0, 'open': len(r[1])} for a, r in self.area_rows(current).items()}
        return digest

    def without_opened(self, parts, current):
        """The parts without the to-dos the owner opened by his raised hand since the last morning summary (hand.opened): they know of them.
        They still count among what waits, and one due today is still said."""
        if not feature_flags.on(self.config, hand.FLAG):
            return parts
        with self.store.connect() as db:
            notify.ensure(db)
            before = notify.digest_before(db, current.astimezone(local_tz()).date().isoformat())
            known = hand.opened_since(db, before or (current - dt.timedelta(days=1)).isoformat())
        return {**parts, **{k: [r for r in parts[k] if r.get('id') not in known] for k in ('overnight', 'top', 'ready')}}

    def digest_composed(self, parts, spam=0, ended=()):
        """The digest of these parts (digest_parts): all of them, or one area's for its own copy (machine/app/morning_story.py)."""
        meetings, due, overnight, top, ready, promised = (parts[k] for k in ('meetings', 'due', 'overnight', 'top', 'ready', 'promised'))
        root = dashboard_link(self.config)
        when = lambda iso: locale_prefs.clock_text(dt.datetime.fromisoformat(iso).astimezone(local_tz()))
        digest = notify.compose(meetings, due, overnight, root, parts['show'], when, total=parts['total'], top=top, ready=ready, promised=promised,
                                per=parts['per'], name=parts['name'], replies=[r['id'] for r in ready if reply_waits(r)], asking=parts['asking'],
                                own=[r['id'] for r in top if r.get('origin') == 'owner'], spam=spam, ended=ended, school=parts['school'])  # "Added by you": always named
        if digest:  # the to-dos it speaks of, listed or counted: their held email lines go with it (digest_step)
            digest['covers'] = sorted({r['id'] for r in due + overnight + top if r.get('id')} |
                                      {p['covers'] for p in promised if p.get('covers')})
        return digest

    def routines_ended_lately(self, current):
        """The routines whose last day passed since the last morning summary, at most a week back."""
        today, utc = current.astimezone(local_tz()).date().isoformat(), lambda days: (current - dt.timedelta(days=days)).astimezone(dt.timezone.utc).isoformat()
        with self.store.connect() as db:
            notify.ensure(db)
            return routines_core.ended_since(db, max(notify.digest_before(db, today) or utc(1), utc(7)), today)

    def spam_moved_lately(self, current):
        """How many mails Spam cleanup moved by itself since the last morning summary, at most a week back (machine/routines/spam_auto.py)."""
        if not spam_auto.on(self.config):
            return 0
        week = (current - dt.timedelta(days=7)).astimezone(dt.timezone.utc).isoformat()
        with self.store.connect() as db:
            notify.ensure(db)
            before = notify.digest_before(db, current.astimezone(local_tz()).date().isoformat())
            return spam_auto.count_since(db, max(before or (current - dt.timedelta(days=1)).astimezone(dt.timezone.utc).isoformat(), week))

    def digest_parts(self, current=None, keep=None):
        """What the morning digest is made of as of `current`, for the digest (digest) and the spoken brief a connected AI
        reads (machine.app.ai_access, get_spoken_brief): the day's meetings still to come, what is due, what came in overnight, the
        waiting to-dos in the dashboard's order (top), the ready ones, the owner's promises due today, and how many wait.
        school: the days without school and activities today and tomorrow. Each meeting has its account and each to-do its account_ids and area. keep(kind, row) -> bool narrows them to one
        area ('meeting', 'todo', 'promise' or 'school' rows; None: all), before the promises are matched to their to-dos; total
        then counts only what is kept."""
        current = current or dt.datetime.fromisoformat(now())
        local = current.astimezone(local_tz())
        start = local.replace(hour=0, minute=0, second=0, microsecond=0)
        end = start + dt.timedelta(days=1)
        # Overnight: since the end of the last work day's hours (or a day back)
        hour, minute = hour_minute(WORK_HOURS['end'])
        since = (local - dt.timedelta(days=1)).replace(hour=hour, minute=minute, second=0, microsecond=0)
        if since > local:
            since -= dt.timedelta(days=1)
        utc = lambda t: t.astimezone(dt.timezone.utc).isoformat()
        with self.store.connect() as db:
            meetings = recap_meetings(db, utc(start), utc(end), {}, config=self.config)
            meetings = [m for m in meetings if m['at'] >= utc(local)] or []
            open_states = todo_states.sql(todo_states.OPEN_NOT_SNOOZED)
            due = [dict(r) for r in db.execute(
                f"SELECT id,title,status,account_ids,area FROM suggestions WHERE (status IN {open_states} AND due=? AND NOT {NOT_FOR_OWNER_SQL}) OR (status='snoozed' AND snoozed_until>=? AND snoozed_until<? "
                "AND NOT EXISTS(SELECT 1 FROM scheduled_sends w WHERE w.suggestion_id=suggestions.id AND w.state='waiting')) "  # Send later: it goes by itself
                "ORDER BY created_at LIMIT 20", (local.date().isoformat(), utc(local), utc(end)))]
            overnight = [dict(r) for r in db.execute(
                "SELECT id,title,account_ids,area FROM suggestions WHERE status='pending' AND handled_hint IS NULL AND created_at>=? AND (due IS NULL OR due!=?) "
                "AND (deliver_after IS NULL OR deliver_after<=?) ORDER BY urgent DESC,created_at DESC LIMIT 20", (utc(since), local.date().isoformat(), utc(current)))]
            # What waits for the owner (waiting_count, the app's badge), in the dashboard's order (notify.open_order): the
            # ready ones (prepared, the dashboard's Ready) lead the digest; the rest is its "Waiting for you", without
            # what an earlier part already listed (notify.compose), so a pile still gets one
            later = still_needed.folded(db, utc(current), local_tz())  # a Still needed? left unanswered waits in Later
            top = notify.open_order([dict(r) for r in db.execute(
                f"SELECT id,title,status,due,due_at,created_at,event_ids,next_action,outcome,origin,body,handled_hint,account_ids,area FROM suggestions WHERE status IN {todo_states.sql(todo_states.WAITING_ON_OWNER)} AND NOT " + NOT_FOR_OWNER_SQL + " "
                "AND (deliver_after IS NULL OR deliver_after<=?) LIMIT 2000", (utc(current),)) if r['id'] not in later], local)
            stuck = {r[0] for r in db.execute("SELECT suggestion_id FROM preparations WHERE status='blocked'")}
            # Ready for their OK: prepared with something to approve. One whose run ended with nothing ready, only a need
            # of the owner's (needs_owner), isn't: it waits on them like a question
            needing = {r['id'] for r in top if r['status'] == 'prepared' and r['id'] not in stuck and needs_owner(r, db)}
            ready = [r for r in top if r['status'] == 'prepared' and r['id'] not in needing]
            # The ones that wait on the owner's answer (a run that stopped to ask, a result that asks): in the count, not
            # in the time to clear, as in the dashboard's header (crKind)
            asking = [r['id'] for r in top if r['id'] in stuck or r['id'] in needing or notify.asks(r.get('outcome'))]
            total = waiting_count(db)
            per = clear_pace.seconds(db, current)  # the owner's pace: "12 more can wait, about 5 min to clear."
            show = security_levels.notify_text(db, False)
        promises, school = self.store.promises(), self.school_soon(local)
        if keep:  # one area: what waits there (the badge's count is every area's)
            meetings = [m for m in meetings if keep('meeting', m)]
            due, overnight, top, ready = ([r for r in rows if keep('todo', r)] for rows in (due, overnight, top, ready))
            promises = [p for p in promises if keep('promise', p)]
            school = [d for d in school if keep('school', d)]
            total = len(top)
        promised = notify.promised_today(promises, top, local.date().isoformat(), lambda p: promise_text(p)[0])
        return {'meetings': meetings, 'due': due, 'overnight': overnight, 'top': top, 'ready': ready, 'promised': promised,
                'school': school, 'asking': asking, 'total': total, 'per': per, 'show': show, 'name': notify.first_name(self.owner_full_name())}

    def area_digests(self, current=None):
        """Each area's digest as of `current` (notify.area_digest): {'work': text, 'personal': text}, '' for an area with
        nothing worth listing."""
        return {a: notify.area_digest(*r) for a, r in self.area_rows(current).items()}

    def area_rows(self, current=None):
        """What each area's digest is made from: {area: (done, open, today)}. An area as the To-dos filter places a to-do
        (suggestion_scope); one only about the Machine itself is in neither. Done: the to-dos closed as done today
        (done_today). Open: the ones still open in the dashboard's order, without what waits on others or looks done, one
        set aside by Still needed?, and a Daily digest or cleanup to-do (to read, not to do)."""
        current = current or dt.datetime.fromisoformat(now())
        local = current.astimezone(local_tz())
        start = local.replace(hour=0, minute=0, second=0, microsecond=0)
        utc = lambda t: t.astimezone(dt.timezone.utc).isoformat()
        accounts = self.config.get('accounts', [])
        with self.store.connect() as db:
            skip = to_read(db) | still_needed.folded(db, utc(current), local_tz())
            done = [r for r in done_today(db, utc(start), utc(current)) if r['id'] not in skip]
            open_rows = notify.open_order([dict(r) for r in db.execute(
                f"SELECT id,title,status,due,due_at,created_at,account_ids,area FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN_NOT_SNOOZED)} "
                "AND NOT " + NOT_FOR_OWNER_SQL + " AND (deliver_after IS NULL OR deliver_after<=?) LIMIT 2000", (utc(current),)) if r['id'] not in skip], local)

        def area(r):
            if not accounts or r.get('account_ids') is None or todo_areas.machine_own(r['account_ids'], accounts, r.get('area')):
                return None
            return suggestion_scope(r['account_ids'], accounts, r.get('area'))
        today = local.date().isoformat()
        return {a: ([r for r in done if area(r) == a], [r for r in open_rows if area(r) == a], today) for a in notify.AREAS}

    def digest_step(self, current=None, push=None, telegram_send=None, mail=None):
        """Send the morning digest once on a work day, at its time, on the channels the owner picked."""
        current = current or dt.datetime.fromisoformat(now())
        local, stamp = current.astimezone(local_tz()), current.astimezone(dt.timezone.utc).isoformat()
        day = local.date().isoformat()
        with self.store.connect() as db:
            notify.ensure(db)
            prefs = notify.prefs(db)['digest']
            if not any(prefs.values()):
                return None
            sent = notify.digest_sent(db, day, stamp)
        due = lambda at: notify.digest_due(at, self.config.get('digest_at', '08:30'), WORK_HOURS['start'], WORK_HOURS['end'], is_work_day, sent, WORK_HOURS['morning'])  # noqa: E731
        if not due(local):
            if due(local + morning_story.AHEAD):  # its story is written ahead (machine/app/morning_story.py)
                self.story_ready(day, current + morning_story.AHEAD)
            return None
        if not self.story_ready(day, current):
            return None
        with self.store.connect() as db:
            if not notify.digest_claim(db, day, stamp):
                return None
        digest = self.digest(current)
        digest = digest and self.story_into(digest, day, current)
        went, status = self.digest_send(digest, prefs, 'digest', day, push, telegram_send, mail) if digest else ([], 'empty')
        with self.store.connect() as db:
            notify.digest_done(db, day, status, went, digest)
        LOG.info('digest day=%s channels=%s', day, ','.join(went) or '-')
        return went

    def digest_send(self, digest, prefs, label, day, push=None, telegram_send=None, mail=None):
        """One digest (the morning's or the evening's; day: its row in notify_digests) on the channels the owner picked
        for the digest (prefs). Returns the channels it went on and its status: 'sent' on any, 'failed' when each one
        tried surely failed (it is tried again), else 'not_sent': no channel to try, or one that may have it."""
        went, failed, unsure = [], False, False
        to = tuple(d for d in notify.DEVICES if prefs.get(d))  # Phone and Desktop, each its own
        if to:
            subscriptions, phones = push_reach(self.store, self.config)
            if subscriptions or phones:
                payload = {**digest['push'], **({'silent': True} if notify.active() else {}),  # at the dashboard: no buzz
                           '_line': digest['push']['title'], '_body': digest['push']['body'].replace('\n', ' · '),  # the mobile app asks for these
                           'actions': quick_web('view')}
                results = push_send(self.store, self.config, subscriptions, payload, label, push, wake='digest', devices=to)
                if any(200 <= r['status'] < 300 and r.get('app') != 0 for r in results):
                    went.append('push')
                else:
                    unsure = unsure or any(r['status'] == 504 for r in results)  # no answer in time (helpers/push-send.mjs)
                    failed = failed or not notify.active()  # at the dashboard a phone isn't woken: nothing failed
        if prefs.get('telegram') and telegram_on(self.config):
            try:
                text, button = notify.digest_telegram(digest, dt.date.fromisoformat(day.rpartition(':')[2]), label == 'evening')
                (telegram_send or (lambda text: telegram_request(self.config, {'action': 'send', 'channel': 'telegram', 'accountId': telegram_account(self.config),
                                                                              'target': self.config.get('telegram_owner'), 'message': recap_escape(text),
                                                                              'presentation': {'blocks': [{'type': 'buttons', 'buttons': [button] if button else []}]}})))(text)
                went.append('telegram')
            except (DeliveryNotSent, subprocess.TimeoutExpired, ValueError) as error:
                failed, unsure = True, unsure or not isinstance(error, DeliveryNotSent)
                LOG.warning('%s telegram error=%s', label, type(error).__name__)
        target = prefs.get('email') and self.notify_mail_target()
        if prefs.get('email') and not target:
            LOG.info('%s email skipped reason=not_paired', label)
        mailed = target and (mail(*target, digest['subject'], digest['text']) if mail else
                             notify.mail(*target, digest['subject'], digest['text'], delivery=notify.digest_delivery(day)))
        failed = failed or bool(target) and not mailed
        if mailed:
            went.append('email')
            if digest.get('covers'):
                with self.store.connect() as db:  # the hourly waiting-for-you email doesn't list them again
                    dropped = notify.drop_covered(db, ['suggestion:' + i for i in digest['covers']], notify.wall())
                if dropped:
                    LOG.info('notify email dropped digest=%d', dropped)
        return went, 'sent' if went else 'failed' if failed and not unsure else 'not_sent'

    def evening_digest(self, current=None, day=None):
        """The evening digest of the work day `day` (a date, default today) as of `current` (notify.evening_compose),
        or None when the day had nothing. Done: the to-dos closed as done today, by the owner or by The Machine (its
        closing decision, the one Undo takes back, made today), not one that lapsed or was merged into another; the ones
        that matter first (urgent, then something went out for it, then the latest). Meetings: today's with other people
        until now, the routine ones counted but not named. Open: the next work day's first meetings, what is due then
        (to-dos and the owner's own promises), and how many to-dos still need the owner."""
        current = current or dt.datetime.fromisoformat(now())
        tz = local_tz()
        day = day or current.astimezone(tz).date()
        start = dt.datetime.combine(day, dt.time(), tz)
        following = next_work_day(start + dt.timedelta(days=1))
        ahead_end = following + dt.timedelta(days=1)
        utc = lambda t: t.astimezone(dt.timezone.utc).isoformat()
        with self.store.connect() as db:
            done = done_today(db, utc(start), utc(current))
            named = {(m['at'], m['title']) for m in recap_meetings(db, utc(start), utc(current), {}, config=self.config)}
            held = [{**m, 'named': (m['at'], m['title']) in named} for m in recap_meetings(db, utc(start), utc(current), {}, routine=True, config=self.config)]
            ahead = recap_meetings(db, utc(following), utc(ahead_end), {}, config=self.config)[:2]
            due = [dict(r) for r in db.execute(
                f"SELECT id,title,account_ids,area FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN_NOT_SNOOZED)} AND due=? AND NOT " + NOT_FOR_OWNER_SQL + " "
                "ORDER BY urgent DESC,created_at LIMIT 20", (following.date().isoformat(),))]
            waiting = waiting_count(db)
            show = security_levels.notify_text(db, False)
        listed = {r['id'] for r in due}
        due += [{'id': p.get('suggestion_id'), 'title': promise_text(p)[0], 'area': p.get('area'),  # where its to-do goes (promise_card)
                 'account_ids': todo_areas.placed(p.get('area'), self.config.get('accounts')) or [p.get('account_id')]} for p in self.store.promises()
                if p['direction'] == 'mine' and p.get('due') == following.date().isoformat() and p['state'] in ('open', 'card')
                and p.get('suggestion_id') not in listed]
        # Work or Personal, the way the to-do's own label says (todo_areas.current); a meeting by its calendar's account
        accounts = self.config.get('accounts', [])
        unsure = 'work' if any(todo_areas.area_of_account(a) not in (None, todo_areas.PERSONAL) for a in accounts) else 'personal'
        side = lambda area: 'personal' if area == todo_areas.PERSONAL else 'work' if area else unsure
        by_id = {a.get('id'): a for a in accounts}
        # One only about the Machine itself (a program that crashed) is neither, as in area_rows and the To-dos filter
        done, due = ([r for r in rows if not todo_areas.machine_own(r.get('account_ids'), accounts, r.get('area'))] for rows in (done, due))
        for r in done + due:
            r['area'] = side(todo_areas.current(r.get('account_ids'), accounts, r.get('area')))
        for m in held + ahead:
            m['area'] = side(todo_areas.area_of_account(by_id[m['account']]) if m.get('account') in by_id else None)
        root = dashboard_link(self.config)
        when = lambda iso: locale_prefs.clock_text(dt.datetime.fromisoformat(iso).astimezone(tz))
        tomorrow = following.date() == day + dt.timedelta(days=1)
        return notify.evening_compose(done, held, waiting, due, ahead, root, show, when, name=notify.first_name(self.owner_full_name()),
                                      next_day=None if tomorrow else locale_prefs.day_text(following), tomorrow=tomorrow)

    def evening_step(self, current=None, push=None, telegram_send=None, mail=None):
        """Send the evening digest once on a work day at its time (notify.evening_time: evening_at, or 15 minutes before
        the end of the hours), on the channels the owner picked for it (Settings, Notifications, Evening digest), unless
        the day had nothing or the owner wasn't there that day (notify.there_since). Its row in notify_digests (evening:<day>) is taken before it is made, so a restart never
        sends it twice."""
        current = current or dt.datetime.fromisoformat(now())
        local, stamp = current.astimezone(local_tz()), current.astimezone(dt.timezone.utc).isoformat()
        with self.store.connect() as db:
            notify.ensure(db)
            prefs = notify.prefs(db)['evening']
            if not any(prefs.values()):
                return None
            at = notify.evening_time(self.config.get('evening_at'), WORK_HOURS['start'], WORK_HOURS['end'])
            day = notify.evening_due(local, at, WORK_HOURS['start'], WORK_HOURS['end'], is_work_day,
                                     lambda d: notify.digest_sent(db, notify.evening_key(d), stamp))
        if not day:
            return None
        key = notify.evening_key(day)
        with self.store.connect() as db:
            if not notify.digest_claim(db, key, stamp):
                return None
        digest = self.evening_digest(current, day)
        # Only on a day the owner was there (a visit or a decision of theirs): what The Machine closed by itself alone
        # sends nothing, so someone who drifted away doesn't get two digests a day. The row is kept: no retry.
        with self.store.connect() as db:
            there = notify.there_since(db, dt.datetime.combine(day, dt.time(), local_tz()).timestamp())
        if digest and not there:
            with self.store.connect() as db:
                notify.digest_done(db, key, 'not_there', [])
            LOG.info('evening digest skipped reason=not_there day=%s', day)
            return []
        went, status = self.digest_send(digest, prefs, 'evening', key, push, telegram_send, mail) if digest else ([], 'empty')
        with self.store.connect() as db:
            notify.digest_done(db, key, status, went, digest)
        LOG.info('evening digest day=%s channels=%s', day, ','.join(went) or '-')
        return went

    def notify_step(self, current=None, push=None, mail=None):
        """Held notifications (notify.take_due): a push a minute after the owner left the dashboard, and one email for
        what nothing reached the owner about and is still unseen and waiting a while later. Within work hours only; a
        held push outside them is dropped."""
        local = (current or timeutil.clock()).astimezone(local_tz())
        for subscriptions, payload in desk.late():  # the robot didn't get it: that computer's browser after all
            web_send(self.store, self.config, subscriptions, payload, 'late', push)
        with self.store.connect() as db:
            notify.ensure(db)
            if not in_hours(local):
                notify.drop_pushes(db)
                return None
            pushes, lines = notify.take_due(db, self.notify_open)
            handoffs = notify.take_handoffs(db)
            news = notify.take_fleet(db)
        for text, anchor in news:  # it came at night
            self.fleet_tell(text, anchor)
        subscriptions, phones = push_reach(self.store, self.config) if pushes else ([], 0)
        went = []
        if pushes and not subscriptions and not phones and not desk.up():
            with self.store.connect() as db:
                notify.delivered(db, pushes)  # nowhere to push to: dropped, not kept to go off later
            pushes = []
        for item in pushes:
            if push_send(self.store, self.config, subscriptions, item['payload'], 'held', push, kind=item['kind'], held=True):
                with self.store.connect() as db:
                    notify.delivered(db, [item])
                went.append('push')
        target = (lines or handoffs) and self.notify_mail_target()
        if target:
            root = dashboard_link(self.config)
            for item in handoffs:  # each its own email, once
                message = notify.handoff_mail(item, root)
                if (mail(*target, message['subject'], message['text']) if mail else notify.mail(*target, message['subject'], message['text'], delivery=item['delivery'])):
                    with self.store.connect() as db:
                        notify.delivered(db, [item])
                    went.append('email')
            message = notify.waiting_mail(lines, root) if lines else None
            if message and (mail(*target, message['subject'], message['text']) if mail else notify.mail(*target, message['subject'], message['text'], delivery=lines[0]['batch'])):
                with self.store.connect() as db:
                    notify.delivered(db, lines)
                    notify.mailed(db)
                went.append('email')
        if went:
            LOG.info('notify held channels=%s', ','.join(went))
        return went

    def app_push_action(self, name, args):
        """The mobile app's phones (app_push_register, app_push_unregister): the control plane keeps the push token and
        sends the wakeups (app_wake); this Machine keeps the phone's id, platform and name for Settings, never the token."""
        if name == 'app_push_unregister':
            device = str(args.get('id') or '')
            if not notify.APP_ID.fullmatch(device):
                raise ValueError('Invalid phone')
            with self.store.connect() as db:
                gone = any(d['id'] == device for d in notify.app_devices_gone(db))
            target = None if gone else cloud_target(self.config)
            answer = notify.app_push(*target, {'action': 'unregister', 'id': device}) if target else {'missing': True}
            if not answer:
                raise OwnerError('Couldn’t remove this phone. Try again.')
            with self.store.connect() as db:
                notify.app_device_remove(db, [device])
            return {'removed': True}
        platform, token = args.get('platform'), args.get('token')
        if platform not in ('fcm', 'apns') or not isinstance(token, str) or not re.fullmatch(r'[A-Za-z0-9_:.-]{16,4096}', token):
            raise ValueError('Invalid phone')
        label = ' '.join(re.sub(r'[\x00-\x1f\x7f<>]', ' ', str(args.get('label') or '')).split())[:60]
        label = label or ('iPhone' if platform == 'apns' else 'Android')
        target = cloud_target(self.config)
        if not target:  # self-hosted off The Machine Network: the relay doesn't know it. The app works without them.
            return {'registered': False, 'reason': 'network'}
        # fetch: the app shows the notification itself, with what it asks this Machine for (GET /api/notice): the Android
        # app, and the iPhone's Notification Service extension
        answer = notify.app_push(*target, {'action': 'register', 'platform': platform, 'token': token, 'label': label,
                                           'sandbox': args.get('sandbox') is True, 'fetch': args.get('fetch') is True})
        device = str((answer or {}).get('id') or '')
        if not notify.APP_ID.fullmatch(device):
            raise OwnerError('Couldn’t turn on notifications for this phone. Try again.')
        with self.store.connect() as db:
            notify.app_device_add(db, device, platform, label, now())
        LOG.info('app push registered platform=%s', platform)
        return {'registered': True, 'id': device, 'platform': platform, 'label': label}

    # -- notifications (machine/notify.py): Settings, Notifications and the morning digest
    def notify_on(self, kind, channel):
        with self.store.connect() as db:
            return notify.allowed(db, kind, channel)

    def notify_mail_target(self):
        """(url, token) for the digest email through the control plane, or None (not hosted or paired)."""
        return cloud_target(self.config)

    def notify_open(self, ref):
        """Whether a held notification's to-do or Fleet question still waits for the owner."""
        what, _, key = ref.partition(':')
        with self.store.connect() as db:
            if what == 'push':  # by its tag: only a to-do's can be over, done, snoozed or solved meanwhile (as app_notice)
                row = db.execute('SELECT * FROM suggestions WHERE id=?', (key,)).fetchone()
                return not row or reported(dict(row)) or not (row['status'] in APP_GONE or row['handled_hint'])
            if what == 'suggestion':
                row = db.execute('SELECT s.status,s.handled_hint,s.outcome,p.status prep FROM suggestions s LEFT JOIN preparations p ON p.suggestion_id=s.id '
                                 'WHERE s.id=?', (key,)).fetchone()
                return bool(row) and not looks_done(dict(row)) and not waits_on_others(dict(row)) and (row['status'] in (todo_states.PENDING, todo_states.PREPARED, todo_states.INSTRUCTIONS)
                                                                  or (row['status'] == 'accepted' and row['prep'] == 'blocked'))
            if what == 'fleet':
                try:
                    return bool(db.execute("SELECT 1 FROM fleet_in WHERE id=? AND status='waiting'", (key,)).fetchone())
                except sqlite3.OperationalError:
                    return False
        return True

    def notify_view(self):
        with self.store.connect() as db:
            prefs = notify.prefs(db)
            browsers = [notify.device_kind(r[0]) for r in db.execute('SELECT computer FROM push_subscriptions')]
            gone = notify.app_devices_gone(db)
            phones = notify.app_devices(db)  # the mobile app's phones count as devices too, and are listed to remove
            robot = desk.seen(db)  # the desktop app: a desktop device, also without a browser's push
            story = notify.story_on(db) if feature_flags.on(self.config, morning_story.FLAG) else None  # None: no row for it
        # Phone and Desktop's columns: how many of each kind can get a push (none: its switches wait for one)
        kinds = {'phone': browsers.count('phone') + len(phones), 'desktop': browsers.count('desktop') + (1 if robot else 0)}
        return {'prefs': prefs, 'story': story, 'telegram': telegram_on(self.config), 'telegram_own': self.telegram_own_view(), 'email': mail_ready(self.config),
                'push_devices': len(browsers) + len(phones), 'app_devices': phones, 'gone_devices': gone, 'device_kinds': kinds,
                'app_push_ready': bool(cloud_target(self.config)), 'phone_app': phone_app(self.config),
                'push_ready': bool(self.config.get('dashboard_host')), 'digest_at': self.config.get('digest_at', '08:30'),
                'weekly_recap': self.recap_switch_view()}

    def waiting_handoffs_text(self):
        """Teammates' handoffs waiting for the owner, for the review (silent acceptance); nothing when off the Network."""
        try:
            return self.fleet.waiting_handoffs_text() if getattr(self, 'fleet', None) else ''
        except Exception as error:  # the review goes on without them
            LOG.warning('waiting handoffs error=%s', type(error).__name__)
            return ''
