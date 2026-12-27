"""A to-do's own steps by voice: what is ready, what went out, what a clear yes can do and what needs the screen. One
truth for todo_details, read_draft and ask_to_send. Every step goes the way its button does (Store.confirm_action),
with its exact revision; what the voice can't do is said before it is offered. A mixin of assistant.App through TalkApp."""
import functools
import json
import re
import threading
import time

from machine.sending import doc_writes
import model_service
import next_actions
from machine import talk_live
from machine import talk_question as ask
from machine import todo_states
from machine.cards import todo_state
from machine.chat import chat_name, chat_person
from machine.config import LOG
from machine.prompts.own_question import question_answer, question_prompt
from machine.sending import calendar_writes, linear_writes
from machine.text import _address, clamp
from models import small_model
from timeutil import clock, local_tz

# A clear yes does these. Not here, and why (SCREEN_ONLY): merge, handoff (a form), a last step in a browser (Submit, Book, Pay...:
# what the page then asks can't be told beforehand), open (a link). prepare is the to-do's Do it (do_it), equal to its button: it
# starts what the label says. Each reason is a whole one: it answers "why can't you do this by voice?" as it stands.
VOICE_KINDS = (*talk_live.SEND_KINDS, 'calendar', 'linear')
SCREEN_ONLY = {'merge': 'it changes The Machine’s own code, and they look through that change on the screen first',
               'handoff': 'they pick on the screen what the teammate gets to see',
               'finish': talk_live.LAST_STEP, 'email_demo': 'it is only an example, and it goes nowhere'}
# An event or an issue is asked about word for word (talk_question). Where that can't be, its button is on the screen
OLD_VOICE = 'the voice in use now can’t be checked word for word, so this one is approved on the screen'
CALIBRATED = ('gpt-6-luna', 'haiku')  # evals/own-question/check.py, without thinking: that was slower and no better
ASKED_SECONDS = 4  # the owner's yes waits this long at most for what the voice's last words meant; it was asked when the voice said them
WENT, GOING = ('sent', 'done'), ('queued', 'sending', 'local_preparation', 'uncertain', 'finish_uncertain')
TOLD = {'title', 'start', 'end', 'all_day', 'location', 'notes', 'guests', 'removed'}   # what an event's question says; a change of anything else is for the screen
NOTE_CHARS = 200   # an event's note is part of its question up to here
GUESTS = 5   # people invited or taken off by voice in one step; more are checked on the screen
NAMED = 6   # guests and events said by name; more are counted


def quoted(text):
    return '“%s”' % clamp(' '.join(str(text or '').split()), 120)


def many(names):
    return ', '.join(names[:-1]) + ' and ' + names[-1] if len(names) > 1 else ''.join(names)


def bare(person):
    """“Dana <dana@example.com>” as the voice says it: the name alone."""
    return person.partition('<')[0].strip() or person


class TalkSteps:
    def talk_asked_it(self, question, said, names, draft, wait=True):
        """Whether what the voice said last asks for this very yes, as the small model reads it. False without a clear answer in time, or
        without a small model whose judgment was measured. names: who it goes to, draft: what was read out. wait False: only start asking."""
        given, kept = self.__dict__.get('own_question'), self.__dict__.setdefault('questions_asked', {})   # given: a test's own
        model = None if given else small_model(self.config)
        if not given and (not model or model[0].rpartition('/')[2] not in CALIBRATED):
            return False
        prompt = question_prompt(question, said)
        thread, got, at = kept.get((question, said)) or (None, [], 0)
        if not thread or time.monotonic() - at > 60:
            def ask():
                try:
                    got.append(given(prompt) if given else model_service.run(self.config, prompt, model[0], 'off', timeout=20, purpose='own_question', asked=True))
                except Exception as error:  # noqa: BLE001 - no answer is no yes
                    LOG.info('own question error=%s', type(error).__name__)
            thread, got, at = threading.Thread(target=ask, name='own-question', daemon=True), [], time.monotonic()
            while len(kept) >= 8:
                kept.pop(next(iter(kept)), None)
            kept[(question, said)] = thread, got, at
            thread.start()
        if not wait:
            return False
        waited = time.monotonic()
        thread.join(ASKED_SECONDS)
        LOG.info('own question %s waited_ms=%d', question_answer(got[0], names, draft) if got else 'no answer', (time.monotonic() - waited) * 1000)
        return bool(got) and question_answer(got[0], names, draft)

    def talk_steps(self, sid):
        """This to-do's steps as its buttons show them, numbered: {'step', 'action', 'state': ready, going or sent, 'why':
        why a yes can't do it ('' when it can)}. A step that went out is never ready, whatever list the to-do is on."""
        with self.store.connect() as db:
            row = db.execute('SELECT s.*,p.status preparation_status FROM suggestions s LEFT JOIN preparations p ON p.suggestion_id=s.id WHERE s.id=?', (sid,)).fetchone()
            jobs = {r['revision']: r['status'] for r in db.execute('SELECT revision,status FROM action_jobs WHERE suggestion_id=? ORDER BY created_at', (sid,))}
            state = todo_state(dict(row), db) if row else ''
        out = []
        for a in next_actions.visible_actions(row['next_action'], for_todo=True) if row and row['next_action'] else []:
            if a.get('kind') == 'open' or not a.get('revision'):
                continue
            job = jobs.get(a['revision'])
            why = SCREEN_ONLY.get(a['kind'], '')
            if not why and row['status'] != 'prepared':
                why = ('it is closed, so it has to be reopened first (todo_action reopen)' if row['status'] in todo_states.CLOSED
                       else 'it is snoozed, so it has to come back first (todo_action unsnooze)' if row['status'] == 'snoozed'
                       else 'The Machine is still working on this to-do' if state == 'preparing'
                       else 'the to-do is back on the list, so its work has to be started again first (do_it)')
            why = why or self.talk_turned(a) or self.talk_unsaid(a)
            out.append({'step': len(out) + 1, 'action': a, 'state': 'sent' if job in WENT else 'going' if job in GOING else 'ready', 'why': why})
        return out

    def talk_waiting(self, sid, talk_id=None):
        """The steps still waiting for the owner, numbered as the voice names them; the ones that start work are do_it's.
        talk_id: in this conversation, whose voice tells whether a step's question can be asked."""
        steps = [s for s in self.talk_steps(sid) if s['state'] == 'ready' and s['action']['kind'] != 'prepare'] if sid else []
        if talk_id and any(not s['why'] and s['action']['kind'] not in talk_live.SEND_KINDS for s in steps):
            why = OLD_VOICE if 'spans' not in self.talk.get(talk_id) else ''
            steps = [{**s, 'why': s['why'] or why} if s['action']['kind'] not in talk_live.SEND_KINDS else s for s in steps]
        return [{**s, 'step': n} for n, s in enumerate(steps, 1)]

    def talk_drafts(self, suggestion_id):
        """This to-do's drafts Talk may ask to send as they are, in the order the chat shows them."""
        return [s['action'] for s in self.talk_waiting(suggestion_id)
                if s['action']['kind'] in talk_live.SEND_KINDS and not s['why'] and not s['action'].get('to_options')]

    def talk_draft(self, suggestion_id, revision, to=None):
        """The step a yes may do now: this to-do's current one, ready, with who gets it (to: the owner's pick from the
        addresses the draft offers)."""
        found = next((s for s in self.talk_waiting(suggestion_id) if s['action']['revision'] == revision), None) if revision else None
        if not found or found['why'] or found['action']['kind'] not in VOICE_KINDS:
            return None
        action, offered = found['action'], found['action'].get('to_options') or []
        if bool(offered) != bool(to) or not set(to or ()) <= set(offered):
            return None
        return {**{k: v for k, v in action.items() if k != 'to_options'}, 'to': list(to)} if to else action

    def talk_went(self, sid):
        """What went out from this to-do, latest first: [{'action', 'at'}], at most three."""
        with self.store.connect() as db:
            rows = db.execute("SELECT payload,updated_at FROM action_jobs WHERE suggestion_id=? AND status IN ('sent','done') "
                              'ORDER BY updated_at DESC LIMIT 12', (sid,)).fetchall()
        out = []
        for r in rows:
            try:
                action = json.loads(r['payload'])
            except ValueError:
                continue
            if isinstance(action, dict) and action.get('kind') in (*VOICE_KINDS, 'finish'):
                out.append({'action': action, 'at': r['updated_at']})
        return out[:3]

    def talk_went_said(self, sid):
        """The same, as todo_details gives it."""
        return [{'what': self.talk_phrase(w['action']), 'at': self.talk_when(w['at'])} for w in self.talk_went(sid)]

    def talk_people(self, addresses):
        """Guests as the voice names them: by the name the owner knows them by, else their address."""
        known = self.talk_contacts(addresses)
        return [known.get(_address(str(x))) or chat_name(str(x), {}) for x in addresses]

    def talk_phrase(self, action):
        """What a step does, as words for a question: "Send this reply to Dana by email"."""
        kind = action['kind']
        if kind == 'calendar':
            guests = [bare(x) for x in self.talk_people(action.get('guests') or ())]
            verb = {'create': 'Add', 'update': 'Change', 'delete': 'Delete'}[action['op']]
            was = str((action.get('was') or {}).get('title') or action['title'])
            text = '%s %s on %s, %s' % (verb, quoted(was) + (' to ' + quoted(action['title']) if was != action['title'] else ''), action.get('calendar_name') or 'the calendar', self.talk_event_when(action))
            text += ', at ' + clamp(' '.join(action['location'].split()), 120) if action.get('location') else ''
            text += ', with the note: ' + quoted(action['notes']) if action.get('notes') else ''
            gone = [bare(x) for x in self.talk_people(action.get('removed') or ())]
            told = lambda who: many(who) if len(who) <= NAMED else '%d people' % len(who)  # noqa: E731
            return text + (', and send %s an invitation by email' % told(guests) if guests else '') + (', and take %s off the guest list, with a cancellation by email' % told(gone) if gone else '')
        if kind == 'linear':
            where = linear_writes.where(action)
            return {'comment': lambda: 'Post this comment on ' + where, 'state': lambda: 'Move %s to %s' % (where, quoted(action['state'])),
                    'assign': lambda: 'Assign %s to %s' % (where, action['assignee']),
                    'create': lambda: 'Create the issue %s in %s' % (quoted(action['title']), action['team']) + (' for ' + action['assignee'] if action.get('assignee') else '')}[action['op']]()
        if kind in ('finish', 'merge', 'handoff', 'prepare', 'email_demo'):
            return clamp(' '.join(str(next_actions.label(action) or 'Continue').split()), 120)
        return talk_live.question(action, self.talk_who(action)[1] or 'them').rstrip('?')

    @staticmethod
    def talk_event_when(action):
        """An event's day and time on the owner's clock, whatever zone it was written in; as it stands when that is for the screen."""
        at = calendar_writes.moments(action)
        if not at or at[2] or calendar_writes.away(action):
            return action.get('when') or ''
        return calendar_writes.when(at[0].isoformat(), at[1].isoformat(), False)

    def talk_unsaid(self, action):
        """Why a step's question can't be asked in full, so it needs the screen; else ''."""
        if action['kind'] == 'calendar':
            note = str(action.get('notes') or '')
            if not calendar_writes.moments(action):
                return 'its date can’t be checked by ear'
            if len(note) > NOTE_CHARS:
                return 'its note is too long to read out'
            if calendar_writes.away(action):
                return 'it is somewhere with a time zone of its own, so its times are checked on the screen'
            if action.get('busy') or 'busy' in (action.get('changed') or ()) or set(action.get('changed') or ()) - TOLD:
                return 'it changes more than can be said in one question, so it is checked on the screen'
            guests = [*(action.get('guests') or ()), *(action.get('removed') or ())]
            if len(guests) > GUESTS:
                return 'it has more than %d guests, so they are checked on the screen' % GUESTS
            if len({bare(x).casefold() for x in self.talk_people(guests)}) < len(guests):
                return 'two of its guests have the same name, so they are checked on the screen'
            if re.search(r'https?://|www\.', note + str(action.get('location') or '') + action['title']):
                return 'it has a link in it, which can’t be checked by ear'
        if action['kind'] == 'linear' and action['op'] in ('state', 'assign') and not action.get('identifier'):
            return 'the issue has no number to name it by'
        return ''

    @staticmethod
    def talk_told(action):
        """Whether a step's question says all of it: nothing to read out first."""
        return action['kind'] == 'calendar' or action['kind'] == 'linear' and action['op'] in ('state', 'assign')

    def talk_reads(self, action, everyone):
        """A step as the voice reads it out (talk_live's reading, readback.missing)."""
        if self.talk_told(action):
            return {'to': []}
        if action['kind'] == 'linear':
            made = action['op'] == 'create'
            about = 'Team: %s.%s' % (action['team'], ' Assignee: %s.' % action['assignee'] if action.get('assignee') else '') if made else ''
            return {'to': [], 'how': '', 'text': '\n\n'.join(x for x in ((action['title'], about, action.get('description') or '') if made else (action.get('body') or '',)) if x)}
        if action['kind'] == 'finish':   # one that went out, to hear again
            return {'to': [], 'how': '', 'text': '\n\n'.join(x for x in (str(action.get('preview') or ''), str(action.get('message') or '')) if x)}
        return self.talk_spoken(action, everyone)

    def talk_step_view(self, sid, talk_id=None):
        """The steps for todo_details: what each does, and whether a yes can do it or what it needs instead."""
        out = []
        for s in self.talk_waiting(sid, talk_id):
            a = s['action']
            other = (a.get('response_options') or {}).get('alternative') or {}
            out.append({'step': s['step'], 'what': self.talk_phrase({**a, 'to': []} if a.get('to_options') else a), 'by_voice': not s['why'],
                        **({'why_not': s['why']} if s['why'] else {}),
                        **({'choose_who': [self.talk_name(x) for x in a['to_options']]} if a.get('to_options') else {}),
                        **({'other_version': clamp(str(other.get('label') or 'another version'), 80)} if other.get('revision') else {})})
        return out

    def talk_name(self, address):
        return self.talk_people([address])[0]

    def talk_pick_to(self, action, named):
        """The offered addresses the owner named, [] when a name fits none or more than one."""
        offered, out = {x: _address(str(x)).lower() + ' ' + self.talk_name(x).lower() for x in action['to_options']}, []
        for name in [str(x).strip().lower() for x in named if str(x).strip()]:
            hits = [x for x, text in offered.items() if name == _address(str(x)).lower()] or [x for x, text in offered.items() if name in text]
            if len(hits) != 1:
                return []
            out.append(hits[0])
        return list(dict.fromkeys(out))

    def talk_nothing(self, sid):
        """No step is waiting: what is true instead, and what can be done."""
        steps, went = self.talk_steps(sid) if sid else [], self.talk_went_said(sid) if sid else []
        going = [self.talk_phrase(s['action']) for s in steps if s['state'] == 'going']
        if going:
            return {'error': 'Nothing is waiting for a yes: this is already on its way.', 'on_its_way': going, 'note': 'send_status has how it went.'}
        if went:
            return {'error': 'Nothing is waiting to be sent: it went out already.', 'sent': went,
                    'note': 'Tell them what went out and when. read_draft with sent reads it out. For another message, ask_chat.'}
        if any(s['action']['kind'] == 'prepare' for s in steps):
            return {'error': 'There is no draft yet, only work to start.', 'note': 'Offer to start it: do_it.'}
        return {'error': 'There is no draft on this to-do.', 'note': 'Offer to have one written: ask_chat.'}

    def talk_read_sent(self, sid):
        """What went out last, to read out: no question, since there is nothing left to send."""
        went = self.talk_went(sid)
        if not went:
            return {'error': 'Nothing was sent from this to-do.', 'note': 'Say so. A draft that is ready: read_draft.'}
        action = went[0]['action']
        left = next((s['action'] for s in self.talk_waiting(sid) if not s['why']), None)   # so a yes after it has something to answer
        return self.talk_only_read(action, 'This was sent: %s.' % self.talk_when(went[0]['at']) + (
            ' Still ready: %s. Want to hear it?' % self.talk_phrase({**left, 'to': []} if left.get('to_options') else left) if left else ''))

    def talk_only_read(self, action, then):
        """A text read out without a question after it, or its gist when it is too long to read."""
        everyone = self.talk_who(action)[0]
        draft = self.talk_reads(action, everyone)
        text = draft.get('text') or ''
        if not text:
            return {'note': 'Tell them in a sentence: %s. %s' % (self.talk_phrase(action), then)}
        if len(text) > talk_live.READ_CHARS or self.talk_turned(action):
            return {'text': clamp(text, 6000), 'note': 'Too long to read aloud. Say in two or three sentences what it says. The whole text is on the to-do. ' + then}
        return {'draft': draft, 'then': then, 'say': 'Read this out in full, word for word. Then say: ' + then}

    def talk_question(self, steps, names):
        """The question for drafts under one yes."""
        if len(steps) == 1:
            return talk_live.question(steps[0], names[0])
        return 'Do these %d together: %s?' % (len(steps), '; '.join(self.talk_phrase(a) for a in steps))

    def talk_language(self, talk_id):
        """The language they are speaking: the voice's and the owner's own last words tell which of the owner's it is."""
        spoken = self.talk.get(talk_id).get('languages') or ['en']
        with self.store.connect() as db:
            rows = db.execute('SELECT text FROM talk_lines WHERE talk_id=? ORDER BY id DESC LIMIT 6', (talk_id,)).fetchall()
        return talk_live.spoken_in(' '.join(r['text'] for r in rows), spoken)

    def talk_step_people(self, lang, people):
        """Everyone by name, or past NAMED how many they are."""
        return ask.listed(lang, [ask.own(lang, x) for x in people]) if len(people) <= NAMED else ask.sentence(lang, '{0} people', len(people))

    def talk_step_moment(self, lang, action):
        return ask.moment(lang, *calendar_writes.moments(action), clock(local_tz()).date())

    def talk_step_phrase(self, lang, action, together=False):
        """What one step does, in full, as its question says it. together: one of several new events, whose calendar and guests are said once."""
        say = functools.partial(ask.sentence, lang)
        if action['kind'] == 'calendar':
            title, was, calendar, when = action['title'], str((action.get('was') or {}).get('title') or action['title']), action.get('calendar_name') or '', self.talk_step_moment(lang, action)
            if action['op'] == 'delete':
                return say('Delete “{0}” from the “{1}” calendar, {2}', title, calendar, when)
            parts = [say('Add “{0}” to the “{1}” calendar, {2}', title, calendar, when) if action['op'] == 'create' else
                     say('Change “{0}” on the “{1}” calendar, {2}', title, calendar, when) if was == title else
                     say('Change “{0}” to “{1}” on the “{2}” calendar, {3}', was, title, calendar, when)]
            if together:
                parts = [say('“{0}”, {1}', title, when)]
            for key, full, none in (('location', 'at {0}', 'without a place'), ('notes', 'with the note: “{0}”', 'without a note')):
                if action.get(key):
                    parts.append(say(full, action[key]))
                elif key in (action.get('changed') or ()):
                    parts.append(say(none))
            for key, phrase in (('guests', 'and send {0} an invitation by email'), ('removed', 'and take {0} off the guest list, with a cancellation by email')):
                if action.get(key) and not together:
                    parts.append(say(phrase, self.talk_step_people(lang, [bare(x) for x in self.talk_people(action[key])])))
            return ask.together(lang, parts)
        where, who = linear_writes.where(action), action.get('assignee') or ''
        return (say('Post this comment on {0}', where) if action['op'] == 'comment' else say('Move {0} to “{1}”', where, action['state']) if action['op'] == 'state' else
                say('Assign {0} to {1}', where, who) if action['op'] == 'assign' else say('Create the issue “{0}” in {1}, for {2}', action['title'], action['team'], who) if who else
                say('Create the issue “{0}” in {1}', action['title'], action['team']))

    def talk_step_question(self, lang, steps, short=False):
        """One question for these steps, word for word (talk_question). Many events at once are summed up: how many, the first,
        the last, and everyone invited. short: asked again about the same new events, which were just asked about in full."""
        asked = lambda phrase: {**ask.asked(lang, phrase), 'adds': all(a['kind'] == 'calendar' and a['op'] == 'create' for a in steps)}  # noqa: E731
        if short:
            return ask.again(asked(ask.sentence(lang, 'Add both now') if len(steps) == 2 else ask.sentence(lang, 'Add all {0} now', len(steps))))
        first, alike = steps[0], lambda key: all((a.get(key) or '') == (steps[0].get(key) or '') for a in steps)  # noqa: E731
        if 1 < len(steps) <= NAMED and all(a['kind'] == 'calendar' and a['op'] == 'create' for a in steps) and alike('calendar_name') and alike('guests'):
            rows = ask.steps(lang, [self.talk_step_phrase(lang, a, together=True) for a in steps])
            who = [bare(x) for x in self.talk_people(first.get('guests') or ())]
            return asked(ask.sentence(lang, 'Add these {0} to the “{1}” calendar and send {2} an invitation to each by email: {3}', len(steps), first['calendar_name'], self.talk_step_people(lang, who), rows) if who else
                             ask.sentence(lang, 'Add these {0} to the “{1}” calendar: {2}', len(steps), first['calendar_name'], rows))
        if len(steps) <= NAMED:
            phrases = [self.talk_step_phrase(lang, a) for a in steps]
            return asked(phrases[0] if len(steps) == 1 else ask.sentence(lang, 'Do these {0} together: {1}', len(steps), ask.steps(lang, phrases)))
        rows = sorted(steps, key=lambda a: calendar_writes.moments(a)[0].isoformat())
        guests = list(dict.fromkeys(bare(x) for a in rows for x in self.talk_people(a.get('guests') or ())))
        whole = ask.sentence(lang, {'create': 'Add these {0} events to the “{1}” calendar: the first is “{2}”, {3}, the last is “{4}”, {5}',
                                    'update': 'Change these {0} events on the “{1}” calendar: the first is “{2}”, {3}, the last is “{4}”, {5}',
                                    'delete': 'Delete these {0} events from the “{1}” calendar: the first is “{2}”, {3}, the last is “{4}”, {5}'}[rows[0]['op']],
                             len(rows), rows[0].get('calendar_name') or '', rows[0]['title'], self.talk_step_moment(lang, rows[0]), rows[-1]['title'], self.talk_step_moment(lang, rows[-1]))
        return asked(ask.together(lang, [whole, ask.sentence(lang, 'and send {0} an invitation by email', self.talk_step_people(lang, guests))]) if guests else whole)

    @staticmethod
    def talk_too_many(steps):
        """Whether these are too many for one question that says all of them."""
        first = steps[0]
        return len(steps) > NAMED and not all(a['kind'] == 'calendar' and a['op'] == first['op'] and a.get('calendar_name') == first.get('calendar_name') and not a.get('notes') and not a.get('removed') and not a.get('location')
                                              and (a.get('was') or {}).get('title', a['title']) == a['title'] and (a.get('guests') or []) == (first.get('guests') or []) for a in steps)
