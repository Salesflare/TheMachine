"""Family Fleets: the Machines of the people someone lives or plans with help each other (docs/family.md).

A Family Fleet asks three things, all over the Network:

- availability: "when are we all free?" Each member's Machine answers from its owner's own calendars with busy blocks
  only (friends.free_busy): never what, where or with whom. The asking Machine finds the common free times by plain code.
- todo: "can you pick up Sam on Friday?" A to-do for one member. Their Machine shows it as a card to accept or decline;
  once accepted it is theirs, with a reminder on its due day, and the asker sees accepted, declined or done.
- event: "dinner at grandma's, Sunday 18:00?" A plan for some or all members. Each Machine shows it as a card to say
  yes or no. The owner's own "I'm in" tap adds it to their own Google calendar (no guests, nobody told; Undo removes
  it). Without a calendar The Machine may change, or when Always said yes by itself, the card has an "Add to my
  calendar" link the owner opens themselves.

Rules are per kind for the Family, the same choices as a Work Fleet (Ask me first, Always, Never), with friendlier
defaults: free/busy is answered by itself (busy blocks only), to-dos and plans wait for the owner. Work questions
(who knows someone, meeting context, intros, handoffs, follow-ups, the brief, free questions) never travel in a Family:
the Network refuses them and this Machine doesn't ask or answer them there.

A fourth, question ("any news about the carpet?" to one member's Machine), is machine/fleet/family_questions.py: the one ask whose
words a model ever reads, as data, in one turn without tools that can only draft an answer its owner sends.

Safety: a member's words are untrusted data, kept to fixed shapes (parse) and only shown, quoted. No model, tool or
Do it runs on the three above; nothing is written anywhere until the owner accepts."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import secrets
import urllib.parse

from machine.fleet import family_invites
from machine import locale_prefs
from machine import timeutil
from machine.i18n import t
from machine import todo_states
from machine.owner_error import OwnerError

KIND = 'family'
KINDS = ('availability', 'todo', 'event')
REQUESTS = ('todo', 'event')
DEFAULT_RULES = {'availability': 'always', 'todo': 'ask', 'event': 'ask'}
# done: "already did this". When a member closed a to-do as done that came from the same email (its Message-ID) or the
# same bill (IBAN and payment reference) as an open one here, the open one says who and when, never more: it goes as a
# keyed hash only a Machine holding the same email or bill can match (Fleet.handled_round). Not an ask: no question
# travels, so it is a rule only (Always or Never), on by default. Nothing closes by itself.
DONE = 'done'
RULE_ONLY = (DONE,)
DEFAULT_RULES[DONE] = 'always'
WORK_ONLY = ('relationships', 'meeting', 'handling', 'intro', 'handoff', 'followup', 'brief', 'anything')
LABELS = {'todo': 'to-dos', 'event': 'family plans', DONE: 'to-dos you already did'}
TITLE, NOTE, PLACE = 120, 300, 120
STAGES = {'accepted': 'accepted', 'declined': 'declined', 'done': 'done'}
FREE_FROM, FREE_UNTIL, FREE_MINUTES = 8, 21, 60  # common free times: within these local hours, at least this long
SHOWN_DAYS = 14
DAY = re.compile(r'\d{4}-\d{2}-\d{2}')
MOMENT = re.compile(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:\d{2})?')


def _text(value, chars):
    return ' '.join(value.split())[:chars] if isinstance(value, str) else ''


def _when(value):
    """A date (2026-10-24) or a moment to the minute (2026-10-24T18:00, with or without its offset), else None."""
    if not isinstance(value, str):
        return None
    value = value.strip()[:25]
    try:
        if DAY.fullmatch(value):
            dt.date.fromisoformat(value)
            return value
        if MOMENT.fullmatch(value):
            dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
            offset = re.search(r'(Z|[+-]\d{2}:\d{2})$', value)
            return value[:16] + (offset.group(1) if offset else '')
    except ValueError:
        return None
    return None


def parse(kind, question):
    """A member's to-do or plan in its fixed form, else None."""
    if not isinstance(question, dict):
        return None
    title, note = _text(question.get('title'), TITLE), _text(question.get('note'), NOTE)
    if not title:
        return None
    if kind == 'todo':
        due = _when(question.get('due'))
        return {'title': title, **({'note': note} if note else {}), **({'due': due} if due else {})}
    if kind == 'event':
        start, end, place = _when(question.get('start')), _when(question.get('end')), _text(question.get('place'), PLACE)
        if not start or (question.get('end') and not end):
            return None
        if end:
            if (len(start) == 10) != (len(end) == 10):
                return None
            a = dt.date.fromisoformat(start) if len(start) == 10 else dt.datetime.fromisoformat(start.replace('Z', '+00:00'))
            b = dt.date.fromisoformat(end) if len(end) == 10 else dt.datetime.fromisoformat(end.replace('Z', '+00:00'))
            if isinstance(a, dt.datetime) and bool(a.tzinfo) != bool(b.tzinfo):
                return None
            if b < a:
                return None
        return {'title': title, 'start': start, **({'end': end} if end else {}), **({'place': place} if place else {}),
                **({'note': note} if note else {})}
    return None


def clean_answer(kind, answer):
    if not isinstance(answer, dict) or answer.get('stage') not in STAGES:
        return None
    return {'stage': answer['stage']}


def _shown(value):
    try:
        if len(value) == 10:
            return locale_prefs.day_text(dt.date.fromisoformat(value))
        moment = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
        return locale_prefs.day_text(moment) + ' ' + locale_prefs.clock_text(moment)
    except (TypeError, ValueError):
        return str(value or '')


def question_text(kind, question):
    note = t(' (their note: “{}”)', question['note']) if question.get('note') else ''
    if kind == 'todo':
        return t('To-do: {}', question.get('title', '?')) + (t(', due {}', _shown(question['due'])) if question.get('due') else '') + note
    return (t('Plan: {}, {}', question.get('title', '?'), _shown(question.get('start'))) + (', ' + question['place'] if question.get('place') else '')
            + note)


def answer_text(kind, answer):
    stage = (answer or {}).get('stage')
    if kind == 'event':
        return t({'accepted': 'is in', 'declined': 'can’t make it', 'done': 'is in'}.get(stage, 'no answer'))
    return t(STAGES.get(stage, 'no answer'))


def calendar_link(question):
    """A Google Calendar "add event" link the owner opens themselves: nothing is written by this Machine."""
    def stamp(value, end=False):
        if len(value) == 10:
            day = dt.date.fromisoformat(value) + dt.timedelta(days=1 if end else 0)
            return day.strftime('%Y%m%d')
        moment = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
        if moment.tzinfo:
            return moment.astimezone(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        return moment.strftime('%Y%m%dT%H%M%S')
    start, end = question['start'], question.get('end')
    if not end and len(start) == 10:
        end = start
    elif not end:  # an hour, by default
        moment = dt.datetime.fromisoformat(start.replace('Z', '+00:00')) + dt.timedelta(hours=1)
        end = moment.isoformat()
    params = {'action': 'TEMPLATE', 'text': question['title'], 'dates': f'{stamp(start)}/{stamp(end, True)}'}
    if question.get('place'):
        params['location'] = question['place']
    if question.get('note'):
        params['details'] = question['note']
    return 'https://calendar.google.com/calendar/render?' + urllib.parse.urlencode(params)


def plan_request(ask_id):
    """The calendar write an "I'm in" makes, by the plan it answers (calendar_writes ids): one event per plan, ever."""
    return hashlib.sha256(('family-plan:' + str(ask_id)).encode()).hexdigest()[:32]


def calendar_change(question, tz):
    """A plan as a calendar change for the owner's own calendar (calendar_writes.validate): its title and place only, never
    guests. A time without its offset is the owner's local time; no end is an hour (as in calendar_link)."""
    start, end = question['start'], question.get('end')
    change = {'op': 'create', 'title': question['title'], **({'location': question['place']} if question.get('place') else {})}
    if len(start) == 10:
        return {**change, 'all_day': True, 'start': start, 'end': end or start}

    def moment(value):
        stamp = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
        return stamp if stamp.tzinfo else stamp.replace(tzinfo=tz)
    a = moment(start)
    b = moment(end) if end else a + dt.timedelta(hours=1)
    return {**change, 'all_day': False, 'start': a.isoformat(), 'end': (b if b > a else a + dt.timedelta(hours=1)).isoformat()}


def plan_body(sender, question, calendar=None):
    """An accepted plan's to-do: what it is, and where it went: the owner's calendar, or the link to add it themselves."""
    return (t('You said yes to {}’s plan: “{}”, {}', sender, question["title"], _shown(question["start"]))
            + (', ' + question["place"] if question.get('place') else '') + '.'
            + (' ' + t('Their note: “{}”', question["note"]) if question.get('note') else '')
            + ' ' + (t('Added to your calendar ({}). Nobody was invited.', calendar) if calendar
                     else t('Add it to your calendar yourself: {}', calendar_link(question))))


def common_free(busy_lists, start, days, tz, hours=(FREE_FROM, FREE_UNTIL), minutes=FREE_MINUTES):
    """The times everyone is free: within `hours` local time on each day, at least `minutes` long. busy_lists holds each
    member's busy blocks ([start, end] UTC slots, as friends.free_busy gives them), and the times one's calendar doesn't
    tell, which are never free. Plain code."""
    blocks = []
    for busy in busy_lists:
        for a, b in busy or []:
            try:
                blocks.append((dt.datetime.fromisoformat(a.replace('Z', '+00:00')), dt.datetime.fromisoformat(b.replace('Z', '+00:00'))))
            except (AttributeError, ValueError):
                continue
    blocks.sort()
    out = []
    first = dt.date.fromisoformat(start)
    for n in range(days):
        day = first + dt.timedelta(days=n)
        cursor = dt.datetime.combine(day, dt.time(hours[0]), tz)
        close = dt.datetime.combine(day, dt.time(hours[1]), tz)
        for a, b in blocks:
            if b <= cursor or a >= close:
                continue
            if (a - cursor).total_seconds() >= minutes * 60:
                out.append([cursor, a])
            cursor = max(cursor, b)
        if (close - cursor).total_seconds() >= minutes * 60:
            out.append([cursor, close])
    return [[a.astimezone(tz).isoformat(timespec='minutes'), b.astimezone(tz).isoformat(timespec='minutes')] for a, b in out]


def free_text(slot):
    a, b = (dt.datetime.fromisoformat(x) for x in slot)
    return locale_prefs.day_text(a) + ' ' + locale_prefs.range_text(a, b)


class Family:
    """Mixed into fleet.Fleet: the owner's Family Fleet on their own Machine."""

    def family_ref(self):
        return next((ref for ref, f in self.fleets().items() if f['kind'] == KIND), None)

    def _family(self):
        ref = self.family_ref()
        if not ref:
            raise OwnerError('You are not in a Family Fleet')
        if not self.teammates(ref):
            raise OwnerError('Nobody else in your Family yet')
        return ref

    def request_context(self, prefix, proposal):
        """Keep a group token across a failed ask; clear it only after the local receipt is saved."""
        key = 'pending_context:' + hashlib.sha256(json.dumps([prefix, proposal], sort_keys=True).encode()).hexdigest()
        with self.connect() as db:
            row = db.execute('SELECT value FROM fleet_meta WHERE key=?', (key,)).fetchone()
            token = json.loads(row[0]) if row else secrets.token_hex(8)
            if not row:
                db.execute('INSERT INTO fleet_meta(key,value) VALUES(?,?)', (key, json.dumps(token)))
        return key, prefix + token

    def ask_context(self, kind, question, prefix, ref, to=None):
        key, context = self.request_context(prefix, [ref, kind, question, sorted(to or [])])
        sent = self.ask(kind, question, context=context, fleet=ref, to=to, context_key=key)
        return sent, context

    def ask_family_free(self, start, days):
        """Ask everyone in the Family when they are busy; the common free times show once they answer."""
        from machine.fleet import friends
        ref = self._family()
        question = friends.parse_availability({'start': start, 'days': days, 'unknown': True})
        if not question:
            raise OwnerError(f'Pick a day and 1 to {friends.MAX_DAYS} days')
        sent, context = self.ask_context('availability', question, 'family-free:', ref)
        return {**sent, 'id': context.split(':', 1)[1]}

    def propose_todo(self, member_id, title, due=None, note=''):
        ref = self._family()
        if not self.member(ref, member_id):
            raise OwnerError('Not in your Family')
        question = parse('todo', {'title': title, 'due': due or None, 'note': note})
        if not question:
            raise OwnerError('Say what needs doing')
        if due and 'due' not in question:
            raise OwnerError('Due: a date, or a date and time')
        return self.ask_context('todo', question, 'family-todo:', ref, to=[member_id])[0]

    def propose_event(self, title, start, end=None, place='', note='', to=None):
        ref = self._family()
        question = parse('event', {'title': title, 'start': start, 'end': end or None, 'place': place, 'note': note})
        if not question:
            raise OwnerError('Give the plan a name and a start')
        wanted = [m for m in (to or []) if self.member(ref, m)] or None
        if to and not wanted:
            raise OwnerError('Not in your Family')
        return self.ask_context('event', question, 'family-event:', ref, to=wanted)[0]

    def family_card(self, row, question, sender):
        """The card for a to-do or plan the owner accepted: theirs now, made by plain code from the member's words."""
        if row['kind'] == 'todo':
            return self.make_card(kind='todo', ask_id=row['id'], name=sender, title=(question["title"] + t(' (for {})', sender))[:90],
                                  body=(t('{} asked you through your Family: “{}”', sender, question["title"])
                                        + (' ' + t('Their note: “{}”', question["note"]) if question.get('note') else '')
                                        + (' ' + t('Due {}.', _shown(question["due"])) if question.get('due') else '')),
                                  evidence=[], due=(question.get('due') or '')[:10] or None, family=True)
        return self.make_card(kind='event', ask_id=row['id'], name=sender, title=f'{question["title"]}, {_shown(question["start"])}'[:90],
                              body=plan_body(sender, question), evidence=[], due=timeutil.local_day_text(question['start']) or None, family=True)

    def family_plan(self, ask_id):
        """A plan from the Family the owner said yes to, with its to-do: what "I'm in" adds to their calendar. Else None."""
        with self.connect() as db:
            row = db.execute("SELECT r.fleet,r.member_id,r.name,r.card_id,i.question FROM fleet_requests r JOIN fleet_in i ON i.id=r.id "
                             "WHERE r.id=? AND r.kind='event' AND r.stage='accepted' AND r.card_id IS NOT NULL", (str(ask_id),)).fetchone()
        if not row or row['fleet'] != self.family_ref():
            return None
        from machine.fleet import core as fleet  # noqa: PLC0415 - fleet imports this module
        sender = fleet.clean((self.member(row['fleet'], row['member_id']) or {}).get('name') or row['name'], 80)  # as request_card
        return {'question': json.loads(row['question']), 'sender': sender, 'card_id': row['card_id']}

    def family_plan_text(self, ask_id, calendar=None):
        """(card id, text) for the plan's to-do: on the owner's calendar (its name), or back to the link after Undo."""
        plan = self.family_plan(ask_id)
        return (plan['card_id'], plan_body(plan['sender'], plan['question'], calendar)[:700]) if plan else None

    def family_reminders(self, today=None):
        """An accepted to-do, on its due day: one reminder on this Machine (phone and Telegram), once."""
        if not self.tell:
            return 0
        today = today or self.local_now().date().isoformat()
        told = 0
        with self.connect() as db:
            rows = db.execute("SELECT r.id,r.name,i.question,s.status AS card FROM fleet_requests r JOIN fleet_in i ON i.id=r.id "
                              "LEFT JOIN suggestions s ON s.id=r.card_id WHERE r.kind='todo' AND r.stage='accepted'").fetchall()
            due = [r for r in rows if (json.loads(r['question']).get('due') or '9999')[:10] <= today and r['card'] not in todo_states.CLOSED
                   and not db.execute('SELECT 1 FROM fleet_meta WHERE key=?', ('todo_reminded:' + r['id'],)).fetchone()]
            for r in due:
                db.execute('INSERT OR IGNORE INTO fleet_meta(key,value) VALUES(?,?)', ('todo_reminded:' + r['id'], json.dumps(today)))
        for r in due:
            q = json.loads(r['question'])
            try:
                self.tell(t('Reminder: {} (for {}) is due {}.', q['title'], r['name'], t('today') if (q.get('due') or '')[:10] == today else _shown(q['due'])), r['id'])
                told += 1
            except Exception:  # a reminder that can't go out now is not retried: the card still shows it
                pass
        return told

    # Inviting family at the right moment (machine/fleet/family_invites.py): the owner's switch, the to-do's line, and their tap.
    def family_invite_on(self):
        return self.meta(family_invites.SETTING, True) is not False

    def family_invite_set(self, on):
        self.set_meta(family_invites.SETTING, bool(on))
        return {'on': self.family_invite_on()}

    def _family_invite_where(self):
        from machine.fleet import core as fleet
        return self.fleets(), fleet.account_url(self.config)

    def family_invite_offer(self, card_id, node_id, work=False):
        """The review passed family_with on a to-do: put the suggestion on it when every check passes."""
        fleets, account = self._family_invite_where()
        with self.connect() as db:
            return family_invites.offer(db, card_id, node_id, fleets, account, self.family_invite_on(), work, self.own_domains())

    def family_invite_annotate(self, db, suggestions):
        fleets, account = self._family_invite_where()
        family_invites.annotate(db, suggestions, fleets, account, self.family_invite_on(), self.own_domains())

    def family_invite(self, card_id, do):
        fleets, account = self._family_invite_where()
        with self.connect() as db:
            return family_invites.act(db, card_id, do, account, fleets)

    def family_view(self):
        ref = self.family_ref()
        if not ref:
            return None
        from machine.meetings import calendar_busy
        from machine.fleet import friends
        tz = self.local_now().tzinfo
        since = (timeutil.clock() - dt.timedelta(days=SHOWN_DAYS)).isoformat(timespec='seconds')
        with self.connect() as db:
            rows = db.execute("SELECT * FROM fleet_out WHERE fleet=? AND context LIKE 'family-%' AND at>=? ORDER BY at DESC LIMIT 200",
                              (ref, since)).fetchall()
            groups = {}
            for r in rows:
                kind, token = r['context'].split(':', 1)
                group = groups.setdefault(r['context'], {'id': token, 'kind': kind[7:], 'at': r['at'], 'question': json.loads(r['question']), 'answers': []})
                answer = json.loads(r['answer']) if r['answer'] else None
                group['answers'].append({'member_id': r['member_id'], 'name': r['name'], 'status': r['status'], 'answer': answer,
                                         'told': friends.answered_at(r)})
        free, todos, plans = [], [], []
        for g in groups.values():
            q = g['question']
            if g['kind'] == 'free':
                with self.connect() as db:
                    calendars = [(None, friends.free_busy(db, self.config, q), timeutil.clock())]  # None: the owner's own
                    unread = calendar_busy.unread(db, self.config, timeutil.clock())  # whose name only the owner sees
                calendars += [(a['name'], a['answer'], a['told']) for a in g['answers'] if a['status'] == 'answered' and a['answer']]
                unknown, lists = [], []
                for name, answer, at in calendars:
                    spans, everything = friends.unknown_in(q, answer, at, tz)
                    if spans:  # not known, or not all of it: said, and never a free time
                        unknown.append(name)
                    if not everything:
                        lists += [answer.get('busy'), [[a.isoformat(), b.isoformat()] for a, b in spans]]
                slots = common_free(lists, q['start'], q['days'], tz) if lists else []
                free.append({'id': g['id'], 'at': g['at'], 'start': q['start'], 'days': q['days'], 'known': len(lists) // 2,
                             'asked': len(g['answers']), 'waiting': [a['name'] for a in g['answers'] if a['status'] in ('asked', 'waiting')],
                             'unknown': unknown, 'unread': unread,
                             'slots': [{'from': a, 'until': b, 'text': free_text([a, b])} for a, b in slots[:12]]})
            elif g['kind'] == 'todo':
                a = g['answers'][0]
                stage = (a['answer'] or {}).get('stage') or {'asked': 'asked', 'waiting': 'waiting for them'}.get(a['status'], a['status'])
                todos.append({'id': g['id'], 'at': g['at'], 'title': q['title'], 'due': q.get('due'), 'due_text': _shown(q['due']) if q.get('due') else '',
                              'name': a['name'], 'stage': stage})
            elif g['kind'] == 'event':
                yes = [a['name'] for a in g['answers'] if (a['answer'] or {}).get('stage') == 'accepted']
                no = [a['name'] for a in g['answers'] if a['status'] in ('declined', 'expired') or (a['answer'] or {}).get('stage') == 'declined']
                plans.append({'id': g['id'], 'at': g['at'], 'title': q['title'], 'start': q['start'], 'when': _shown(q['start']),
                              'place': q.get('place', ''), 'yes': yes, 'no': no,
                              'waiting': [a['name'] for a in g['answers'] if a['name'] not in yes and a['name'] not in no],
                              'link': calendar_link(q)})
        with self.connect() as db:
            incoming = [{'id': r['id'], 'name': r['name'], 'title': json.loads(r['question'])['title'], 'stage': r['stage'],
                         'due': json.loads(r['question']).get('due') or json.loads(r['question']).get('start')}
                        for r in db.execute("SELECT r.id,r.name,r.stage,i.question FROM fleet_requests r JOIN fleet_in i ON i.id=r.id "
                                            "WHERE r.kind='todo' AND r.fleet=? AND r.stage IN ('accepted','waiting') ORDER BY r.at DESC LIMIT 30", (ref,))]
        asked = self.questions_view([g for g in groups.values() if g['kind'] == 'question'])
        return {'id': ref, 'free': free[:5], 'todos': todos[:20], 'plans': plans[:10], 'mine': incoming,
                **({'ask': True} if self.question_fleet() else {}), **({'questions': asked} if asked else {})}
