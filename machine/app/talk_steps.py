"""A to-do's own steps by voice: what is ready, what went out, what a clear yes can do and what needs the screen. One
truth for todo_details, read_draft and ask_to_send. Every step goes the way its button does (Store.confirm_action),
with its exact revision; what the voice can't do is said before it is offered. A mixin of assistant.App through TalkApp."""
import functools
import json
import queue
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
from machine.prompts.spoken_yes import agreed, yes_means, yes_prompt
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
# Where a step's question can't be asked, its button is on the screen
OLD_VOICE = 'the voice in use now can’t be checked word for word, so this one is approved on the screen'
CALIBRATED = ('gpt-6-luna', 'haiku')  # evals/spoken-yes/check.py, without thinking
ASKED_AGAIN_SECONDS = 3  # mostly a reading takes one to two: after this one more is asked for
ASKED_SECONDS = 8  # the owner's answer waits this long at most for what it meant
WENT, GOING = ('sent', 'done'), ('queued', 'sending', 'local_preparation', 'uncertain', 'finish_uncertain')
TOLD = {'title', 'start', 'end', 'all_day', 'location', 'notes', 'guests', 'removed'}   # what an event's question says; a change of anything else is for the screen
NOTE_CHARS = 200   # an event's note is part of its question up to here; a longer one has to be seen on the screen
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
    def talk_means(self, action, details, said):
        """What the owner's last words meant for this action, as the small model reads the end of the call (prompts/spoken_yes). It is read twice at once, and a yes takes
        two readings that agree: one alone now and then takes "yes Tom, the red mug" for one. None without a clear answer in time, or without a small model whose judgment was measured."""
        given = self.__dict__.get('spoken_yes')   # a test's own
        model = None if given else small_model(self.config)
        if not given and (not model or model[0].rpartition('/')[2] not in CALIBRATED):
            return None
        prompt, got = yes_prompt(action, dict(enumerate(details, 1)), said, clock(local_tz()).strftime('%A, %B %-d, %Y')), queue.SimpleQueue()

        def ask():
            try:
                got.put(given(prompt) if given else model_service.run(self.config, prompt, model[0], 'off', timeout=20, purpose='spoken_yes', asked=True))
            except Exception as error:  # noqa: BLE001 - no answer is no yes
                LOG.info('spoken yes error=%s', type(error).__name__)
                got.put('')
        waited, readings, asked = time.monotonic(), [], 0
        while (means := agreed(readings)) is None and (left := ASKED_SECONDS - (time.monotonic() - waited)) > 0:
            if asked < 2 or asked < 3 and (len(readings) == 2 or left <= ASKED_SECONDS - ASKED_AGAIN_SECONDS):
                threading.Thread(target=ask, name='spoken-yes', daemon=True).start()
                asked += 1
            elif len(readings) == asked:
                break
            else:
                try:
                    readings.append(yes_means(got.get(timeout=left if asked == 3 else max(.01, left - ASKED_SECONDS + ASKED_AGAIN_SECONDS))))
                except queue.Empty:
                    continue
        means = means or next((x for x in readings if x and not x['yes']), None)
        LOG.info('spoken yes %s waited_ms=%d', ','.join(str(means[k]) for k in ('asked', 'owner', 'differs')) if means else 'no answer', (time.monotonic() - waited) * 1000)
        return means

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
        return ask.listed(lang, [x if isinstance(x, ask.Phrase) else ask.own(lang, x) for x in people]) if len(people) <= NAMED else ask.sentence(lang, '{0} people', len(people))

    def talk_step_moment(self, lang, action):
        return ask.moment(lang, *calendar_writes.moments(action), clock(local_tz()).date())

    def talk_calendar(self, action):
        """The calendar's name when it has to be said: they have several, and it isn't the first of their own."""
        mine = calendar_writes.calendars(self.config)
        usual = next((c for c in mine if c['own']), None)
        name = action.get('calendar_name') or ''
        return name if name and len(mine) > 1 and usual and action.get('account_id') != usual['id'] else ''

    def talk_step_phrase(self, lang, action, told, together=False, looked=()):
        """(what one step does, in a few words, the facts a yes needs, what is only said once it changes). told: what was said aloud in this talk
        already, which isn't said again. together: one of several new events, whose guests are said once. looked: the steps that were on their screen in this talk, whose notes aren't read out."""
        say, sid = functools.partial(ask.sentence, lang), action.get('_sid', '')
        if action['kind'] == 'calendar':
            op, title, was = action['op'], action['title'], str((action.get('was') or {}).get('title') or action['title'])
            key = lambda *x: (sid, *([title] if together else []), *x)  # noqa: E731
            when = self.talk_step_moment(lang, action)
            parts = ask.parts(lang, *calendar_writes.moments(action), clock(local_tz()).date())   # the day and the hours, each known on its own
            facts, shown = [ask.fact(key('what'), ask.own(lang, title)), *(ask.fact(key('when', n), x) for n, x in enumerate(parts))], []
            people = {k: [(x, ask.own(lang, bare(n))) for x, n in zip(action.get(k) or (), self.talk_people(action.get(k) or ()))] for k in ('guests', 'removed')}
            if not together:
                facts += [ask.fact(key(k, x), named, True) for k, who in people.items() for x, named in who]
            extra = []
            for field, full, none in (('location', 'at {0}', 'without a place'), ('notes', 'with the note: “{0}”', 'without a note')):
                text = ' '.join(str(action.get(field) or '').split())
                before = told.get(key(field))
                shown.append({'key': key(field), 'text': text})
                if field in (action.get('changed') or ()) or before is not None and before != text:
                    words = say(full, text) if text else say(none)
                elif field == 'notes' and text and op == 'create' and action.get('guests'):   # it goes out with the invitation
                    words = say(full, text)
                else:
                    if field == 'notes' and text and op == 'create' and before is None:
                        extra.append((say('with a note'), None))
                    continue
                long = field == 'notes' and len(text) > NOTE_CHARS
                facts.append(ask.for_screen(ask.fact(key(field, 'changed'), words)) if long else ask.fact(key(field, 'changed'), words))
                extra.append((say('with a note') if long or field == 'notes' and text and action.get('revision') in looked else words, facts[-1]))
            if together:
                return ask.together(lang, [say('“{0}”, {1}', title, when), *(x for x, _ in extra)]), facts, shown
            shown.append({'key': key('guests'), 'text': ' '.join(x for x, _ in people['guests'])})
            new = [f for f in facts if told.get(f['key']) != f['text']]
            fresh = lambda *x: any(f['key'] == key(*x) for f in new)  # noqa: E731
            listed = lambda k: self.talk_step_people(lang, [named for _, named in people[k]])  # noqa: E731
            off = [say('and take {0} off the guest list', listed('removed'))] if people['removed'] else []
            if fresh('what'):
                calendar = self.talk_calendar(action)
                head = (say('Delete “{0}”, {1}', title, when) if op == 'delete' else say('Add “{0}”, {1}', title, when) if op == 'create' else
                        say('Change “{0}”, {1}', title, when) if was == title else say('Change “{0}” to “{1}”, {2}', was, title, when))
                return ask.together(lang, [head, *([say('on the “{0}” calendar', calendar)] if calendar else []), *(x for x, _ in extra), *([say('and invite {0}', listed('guests'))] if people['guests'] else []), *off]), facts, shown
            # Asked about before: only what is new, then the rest in a word
            lead = [*(x for n, x in enumerate(parts) if fresh('when', n)), *(x for x, f in extra if f in new)]
            guests = people['guests']
            unsaid, same = [named for x, named in guests if fresh('guests', x)], told.get(key('guests')) in (None, ' '.join(x for x, _ in guests))
            anew = bool(unsaid) or len(guests) == 1 or not same
            short = (say('Delete it now') if op == 'delete' else say('Change it now') if op != 'create' else say('Add it') if not guests else
                     say('Add it and invite {0} too', self.talk_step_people(lang, unsaid)) if same and 0 < len(unsaid) < len(guests) else   # the others were named already
                     say('Add it and invite {0}', listed('guests')) if anew else say('Add it and invite them both' if len(guests) == 2 else 'Add it and invite them all'))
            tail = [say('and invite {0}', listed('guests'))] if guests and op != 'create' else []
            return (ask.together(lang, [short, *tail, *off]), ask.together(lang, lead) if lead else None), facts, shown
        where, who = linear_writes.where(action), action.get('assignee') or ''
        fact = lambda n, text: ask.fact((sid, n), ask.own(lang, text))  # noqa: E731
        if action['op'] == 'comment':
            return say('Post this comment on {0}', where), [fact('where', where)], []
        if action['op'] == 'state':
            return say('Move {0} to “{1}”', where, action['state']), [fact('where', where), fact('state', action['state'])], []
        if action['op'] == 'assign':
            return say('Assign {0} to {1}', where, who), [fact('where', where), fact('assignee', who)], []
        facts = [fact('what', action['title']), fact('team', action['team'])]
        return (say('Create the issue “{0}” in {1}, for {2}', action['title'], action['team'], who), [*facts, fact('assignee', who)], []) if who else (say('Create the issue “{0}” in {1}', action['title'], action['team']), facts, [])

    def talk_looked(self, found, sid, steps):
        """The revisions of these steps that were on their screen, in full, in this talk."""
        with self.store.connect() as db:
            return [a['revision'] for a in steps if talk_live.seen_since(db, sid, a['revision'], talk_live.digest(a), found.get('since') or 0)]

    def talk_look(self, found, sid, question, steps):
        """For a question with something only the screen tells that they haven't seen in this talk: its step is brought in view (look), or why it can't be asked here."""
        if not any(f.get('screen') for f in (question or {}).get('facts', ())) or len(self.talk_looked(found, sid, steps)) == len(steps):
            return {}
        if found.get('surface') == 'wear':
            return {'error': 'This is more than can be said aloud, so it is approved on the screen, in the app.', 'on_screen': True}
        return {'look': sid}

    def talk_step_question(self, lang, sid, steps, told=None, looked=()):
        """One short question for these steps, and the facts a yes to it needs (talk_question). Many events at once are summed up: how many, the
        first, the last, and everyone invited; each of them has to have been on their screen. told: what was said aloud in this talk. looked: see talk_step_phrase."""
        told, steps = told or {}, [{**a, '_sid': sid} for a in steps]
        what = '; '.join(self.talk_phrase(a) for a in steps[:NAMED])

        def asked(phrase, facts, shown=(), lead=None):
            if any(f.get('screen') for f in facts) and not {a['revision'] for a in steps} <= set(looked):
                there = ask.sentence(lang, 'It’s on your screen')
                lead = ask.together(lang, [there, lead]) if lead else there
            made = ask.asked(lang, phrase, lead)
            return {**made, 'facts': facts, 'shown': list(shown), 'what': what, 'verbs': [re.sub(r'\{\d\}', ' ', ask.sentence(lang, x, *['{0}'] * x.count('{')).text)
                                                                                     for x in (('Add it and invite {0}', 'Add it and invite them both') if steps[0]['kind'] == 'calendar' and steps[0]['op'] == 'create' else ('Change it now',) if steps[0].get('op') == 'update' else ())]}
        events = all(a['kind'] == 'calendar' and a['op'] == 'create' for a in steps)
        guests = lambda rows: list(dict.fromkeys((x, bare(n)) for a in rows for x, n in zip(a.get('guests') or (), self.talk_people(a.get('guests') or ()))))  # noqa: E731
        who = guests(steps)
        named = [ask.fact((sid, 'guests', x), ask.own(lang, n), True) for x, n in who]
        if len(steps) == 1:
            phrase, facts, shown = self.talk_step_phrase(lang, steps[0], told, looked=looked)
            phrase, lead = phrase if isinstance(phrase, tuple) and not isinstance(phrase, ask.Phrase) else (phrase, None)
            return asked(phrase, facts, shown, lead)
        alike = all((a.get('guests') or []) == (steps[0].get('guests') or []) for a in steps)
        if events and alike and len(steps) <= NAMED:
            rows = [self.talk_step_phrase(lang, a if who else {**a, 'guests': []}, told, together=True, looked=looked) for a in steps]
            facts = [*(f for _, x, _ in rows for f in x), *named]
            left = [p for p, x, _ in rows if any(told.get(f['key']) != f['text'] for f in x)]
            if len(left) < len(rows):   # asked about before: only what they didn't hear yet
                unsaid = [n for f, (_, n) in zip(named, who) if told.get(f['key']) != f['text']]
                now = ask.sentence(lang, 'Add both now') if len(steps) == 2 else ask.sentence(lang, 'Add all {0} now', len(steps))
                return asked(ask.together(lang, [now, ask.sentence(lang, 'and invite {0}', self.talk_step_people(lang, unsaid))]) if unsaid else now, facts, [x for _, _, more in rows for x in more],
                             ask.steps(lang, left) if len(left) > 1 else left[0] if left else None)
            listed = ask.steps(lang, [p for p, _, _ in rows])
            return asked(ask.sentence(lang, 'Add these {0} and invite {1} to each: {2}', len(steps), self.talk_step_people(lang, [n for _, n in who]), listed) if who else
                         ask.sentence(lang, 'Add these {0}: {1}', len(steps), listed), facts, [x for _, _, more in rows for x in more])
        if len(steps) <= NAMED:
            rows = [self.talk_step_phrase(lang, {**a, '_sid': (sid, n)}, {}, looked=looked) for n, a in enumerate(steps)]
            return asked(ask.sentence(lang, 'Do these {0} together: {1}', len(steps), ask.steps(lang, [p for p, _, _ in rows])), [{**f, 'key': (sid, *f['key'])} for _, x, _ in rows for f in x])
        rows = sorted(steps, key=lambda a: calendar_writes.moments(a)[0].isoformat())
        ends = [x for a in (rows[0], rows[-1]) for x in (ask.own(lang, a['title']), self.talk_step_moment(lang, a))]
        whole = ask.sentence(lang, {'create': 'Add these {0} events to the “{1}” calendar: the first is “{2}”, {3}, the last is “{4}”, {5}',
                                    'update': 'Change these {0} events on the “{1}” calendar: the first is “{2}”, {3}, the last is “{4}”, {5}',
                                    'delete': 'Delete these {0} events from the “{1}” calendar: the first is “{2}”, {3}, the last is “{4}”, {5}'}[rows[0]['op']],
                             len(rows), rows[0].get('calendar_name') or '', *ends)
        facts = [ask.fact((sid, 'many'), ask.own(lang, str(len(rows)))), *(ask.fact((sid, 'end', n), x) for n, x in enumerate(ends)), *named, ask.for_screen(ask.fact((sid, 'all'), whole))]   # the days in between are only on the screen
        return asked(ask.together(lang, [whole, ask.sentence(lang, 'and invite {0}', self.talk_step_people(lang, [n for _, n in who]))]) if who else whole, facts)

    @staticmethod
    def talk_too_many(steps):
        """Whether these are too many for one question that says all of them."""
        first = steps[0]
        return len(steps) > NAMED and not all(a['kind'] == 'calendar' and a['op'] == first['op'] and a.get('calendar_name') == first.get('calendar_name') and not a.get('notes') and not a.get('removed') and not a.get('location')
                                              and (a.get('was') or {}).get('title', a['title']) == a['title'] and (a.get('guests') or []) == (first.get('guests') or []) for a in steps)
