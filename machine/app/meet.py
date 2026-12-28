"""Scheduling between Machines, the App's part: a domain mixin of App (only assistant.py composes it; docs/code-map.md).

The protocol is machine/fleet/meet.py (on the Fleet); this wires it to the app: a meeting request the review marks on a to-do
(suggest with `meet`) asks the other person's Machine, the other side's to-do (meet_card), Book it as the owner's own
calendar write with the invite (meet_book), and the owner's taps and setting from the dashboard (meet_decide,
meet_setting). Design: docs/scheduling-between-machines.md."""
import hashlib
import json
import logging
import re
import threading

from machine.sending import calendar_writes
from machine.sources.connectors import writable_calendars
from machine.graph import core as graph
import i18n
from machine import locale_prefs, owner_name
from machine.fleet import meet
from machine.fleet import meet_link
import next_actions
from machine.owner_error import OwnerError

LOG = logging.getLogger('personal-assistant')
EMAIL = re.compile(r'[^@\s<>(),;:"\[\]]{1,64}@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+')

REFUSED = (400, 401, 403, 404)  # Google's answers that another tap doesn't change


class MeetApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {
        'meet_decide': 'meet_decide_action',
        'meet_setting': 'meet_setting_action',
    }

    def meet_attach(self, hours, tz):
        """The Fleet's hooks for machine/fleet/meet.py: on once this Machine is on the Network (fleet_attach)."""
        box = self.fleet
        box.meet_card, box.meet_book, box.meet_close = self.meet_card, self.meet_book, self.meet_close
        box.meet_link_draft, box.meet_email = self.meet_link_draft, self.meet_email
        box.meet_hours, box.meet_tz = hours, tz
        box.meet_on = True

    # -- the dashboard
    def meet_decide_action(self, name, args, owner_dashboard):
        """Book it, Other time or Not needed on a scheduling to-do: the owner's own tap, from the dashboard only."""
        if not owner_dashboard:
            raise OwnerError('Book it, Other time and Not needed are your own taps, in the dashboard')
        if not getattr(self, 'fleet', None):
            raise OwnerError('This Machine is not on The Machine Network')
        return self.fleet.meet_decide(str(args.get('suggestion_id') or ''), str(args.get('choice') or ''))

    def meet_setting_action(self, name, args, owner_dashboard):
        """What other Machines may ask this one, and the meeting preferences. Read with no args; set from the dashboard."""
        if not getattr(self, 'fleet', None):
            raise OwnerError('This Machine is not on The Machine Network')
        change = {k: args[k] for k in ('allow', 'minutes', 'buffer', 'prefer', 'brand') if args.get(k) is not None}
        if change and not owner_dashboard:
            raise OwnerError('This setting is changed in the dashboard')
        return self.fleet.meet_set(**change) if change else self.fleet.meet_setting()

    # -- the review's meeting request (suggest with `meet`)
    def meet_begin(self, card_id, request, event_ids):
        """A to-do the review marked as a meeting request: ask the other person's Machine, in the background. Only an
        address from the to-do's own evidence (its sender or recipients), so a review can't make this Machine look
        anyone else up. Without a calendar to book on, or without a Machine there, the to-do stays as it is. With a
        sign-in that can only read calendars no Machine is asked: the email draft gets a booking link (meet_start)."""
        fleet = getattr(self, 'fleet', None)
        if not fleet or not fleet.meet_on or not isinstance(request, dict):
            return None
        email = str(request.get('with') or '').strip().lower()
        if not EMAIL.fullmatch(email) or email in {e.lower() for e in self.owner_emails()} or email not in self.meet_evidence_addresses(event_ids):
            return None
        if not self.meet_calendar():
            return None
        minutes = request.get('minutes') if request.get('minutes') in meet.LENGTHS else None
        days = request.get('days') if isinstance(request.get('days'), int) and not isinstance(request.get('days'), bool) else None
        start = str(request.get('start') or '')[:10] or None
        name = ' '.join(str(request.get('name') or '').split())[:80]

        def run():
            try:
                able = any(c['invite'] for c in writable_calendars(self.config))
                fleet.meet_start(card_id, email, name, minutes=minutes, start=start, days=days, **({} if able else {'book': False}))
            except Exception as error:  # noqa: BLE001 - the to-do keeps its email draft
                LOG.warning('meet start error=%s', type(error).__name__)
        threading.Thread(target=run, name='meet-start', daemon=True).start()
        return 'asking'

    def meet_evidence_addresses(self, event_ids):
        """The addresses on these events: senders and recipients."""
        if not event_ids:
            return set()
        with self.store.connect() as db:
            rows = db.execute("SELECT metadata FROM events WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(list(event_ids)),)).fetchall()
        found = set()
        for (meta,) in rows:
            try:
                meta = json.loads(meta or '{}')
            except ValueError:
                continue
            for key in ('from', 'to', 'cc', 'reply-to'):
                found |= {m.group(0).lower() for m in EMAIL.finditer(str(meta.get(key) or ''))}
        return found

    def meet_calendar(self, request_id=None):
        """The owner's own Google calendar that sends invites, or None (then the email draft does it): with request_id
        the one this booking was tried on before (another one would be a second invite), else one that may be changed."""
        found = [c for c in calendar_writes.calendars(self.config) if c['invite']]
        if not request_id or not found:
            return found[0] if found else None
        with self.store.connect() as db:
            tried = db.execute('SELECT account_id FROM calendar_writes WHERE id=?', (request_id,)).fetchone()
        if tried:
            return next((c for c in found if c['id'] == tried['account_id']), None)
        if len(found) > 1:
            able = {c['id'] for c in writable_calendars(self.config)}
            return next((c for c in found if c['id'] in able), found[0])
        return found[0]

    # -- the Fleet's hooks
    def meet_card(self, session):
        """The other side's to-do for a time another Machine proposed: Book it, Other time, Not needed. Its evidence
        is an event on one of the owner's accounts, marked reviewed so no review or preparation reads it by itself."""
        accounts = self.config.get('accounts', [])
        account = next((a for a in accounts if a.get('service') == 'calendar'), accounts[0] if accounts else None)
        if not account:
            raise OwnerError('No account here for this')
        name = session.get('name') or session.get('email') or i18n.t('someone')
        key = 'meet:' + str(session['id'])
        body = session.get('body') or i18n.t('{}’s Machine found a time that suits you both. The invite goes out once you both tap Book it.', name)
        meta = {'sender_display': i18n.t('{} (The Machine Network)', name), 'meet_session': session['id']}
        event_id = self.store.reviewed_event(account['id'], key, 'meet.request', session['title'], body, meta)
        card = self.store.suggest(key, session['title'][:90], body[:700], [event_id], when='now', work=graph.account_side(account) == 'work')
        return card['id']

    def meet_book(self, session):
        """Both owners tapped Book it: the event on the owner's own calendar, with an invite to the other person
        (Google sends it). The same session books once (its request id). 'refused': that calendar can't be changed from
        here, now or on another tap, and nothing went out: the email draft does it (meet_email)."""
        start, end = json.loads(session['slot'])
        request_id = hashlib.sha256(('meet:' + session['id'] + ':' + start).encode()).hexdigest()[:32]
        calendar = self.meet_calendar(request_id)
        if not calendar:
            return {'status': 'refused', 'error': 'no calendar'}
        name = session.get('name') or session['email']
        video = meet.VIDEO.get(session.get('video'))
        args = {'request_id': request_id, 'op': 'create',
                'calendar': calendar['id'], 'title': i18n.t('Meeting with {}', name), 'start': meet.parse_slot(start).isoformat(),
                'end': meet.parse_slot(end).isoformat(), 'guests': [session['email']], 'invite': 1}
        if video:
            args['notes'] = i18n.t('Video: {}', video)
        try:
            result = self.calendar_write(args)
        except calendar_writes.ReadOnly as error:
            return {'status': 'refused', 'error': str(error)}
        if result.get('status') == 'failed' and result.get('code') in REFUSED:
            return {**result, 'status': 'refused'}
        return result

    def meet_email(self, card_id, session):
        """The calendar refused the booking: an email draft that names the agreed time, for the owner to read and send.
        In the to-do's own draft to that person while it has one (it answers their thread), else as this to-do's draft,
        else on a to-do of its own. True once there is one. Nothing is sent here."""
        start, end = (meet.parse_slot(x) for x in json.loads(session['slot']))
        name, local = session.get('name') or session['email'], start.astimezone(self.fleet._meet_tz())
        when = locale_prefs.day_text(local) + ' ' + locale_prefs.clock_text(local) + f' ({local.tzname()})'
        first = meet_link.first_name(session.get('name'))
        me = meet_link.first_name(owner_name.full_name(self.config))
        body = '\n\n'.join([i18n.t('Hi {},', first) if first else i18n.t('Hi,'),
                            i18n.t('Let’s meet on {}, for {} minutes.', when, int((end - start).total_seconds() // 60)), *([me] if me else [])])
        row, draft = self.meet_open_draft(card_id, session['email'])
        if draft:
            self.store.revise_draft(str(card_id), draft['revision'], 'agent', None, body, by='agent_edit')
            return True
        if not row or row['status'] != 'pending':
            card_id = self.meet_card({**session, 'id': session['id'] + '-email', 'title': meet.todo_title(name), 'body': body})
            if self.meet_open_draft(card_id, session['email'])[1]:
                return True  # made on an earlier tap
        with self.store.connect() as db:
            accounts = json.loads(db.execute('SELECT account_ids FROM suggestions WHERE id=?', (str(card_id),)).fetchone()[0] or '[]')
        account = next_actions.sending_account(self.config, accounts)
        if not account:
            return False
        action = next_actions.validate({'kind': 'email', 'label': 'Send', 'account_id': account['id'], 'to': [session['email']],
                                        'subject': i18n.t('Our meeting'), 'body': body}, self.config, [account['id']])
        return 'skipped' not in self.store.code_draft(card_id, action)

    def meet_open_draft(self, card_id, email):
        """(the to-do's row, its email draft to that address while it is still a draft, or None)."""
        with self.store.connect() as db:
            row = db.execute('SELECT status,next_action FROM suggestions WHERE id=?', (str(card_id),)).fetchone()
        if not row or row['status'] != 'prepared' or not row['next_action']:
            return row, None
        current = json.loads(row['next_action'])
        return row, next((a for a in (current.get('actions') if current.get('kind') == 'menu' else [current]) if a.get('kind') == 'email'
                          and email in {f.group(0).lower() for x in a.get('to') or [] for f in EMAIL.finditer(str(x))}), None)

    def meet_link_draft(self, card_id, email, lines):
        """A booking link into the to-do's email draft to that address, while it is still a draft (machine/fleet/meet_link.py): the
        owner sees it before Send. False when there is no such draft (yet)."""
        draft = self.meet_open_draft(card_id, email)[1]
        if not draft:
            return False
        body = next_actions.draft_text(draft) or ''
        revised = meet_link.with_lines(body, lines)
        if revised != body:
            self.store.revise_draft(str(card_id), draft.get('revision'), 'agent', None, revised)
        return True

    def meet_close(self, card_id, why):
        try:
            self.store.decide(card_id, 'complete', why, 'meet-close-' + hashlib.sha256((card_id + why).encode()).hexdigest()[:12], 'assistant')
        except (ValueError, KeyError) as error:
            LOG.info('meet close error=%s', type(error).__name__)
