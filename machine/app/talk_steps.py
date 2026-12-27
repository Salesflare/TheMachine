"""A to-do's own steps by voice: what is ready, what went out, what a clear yes can do and what needs the screen. One
truth for todo_details, read_draft and ask_to_send. Every step goes the way its button does (Store.confirm_action),
with its exact revision; what the voice can't do is said before it is offered. A mixin of assistant.App through TalkApp."""
import json
import re
import threading
import time

from machine.sending import doc_writes
import model_service
import next_actions
from machine import readback
from machine import talk_live
from machine import todo_states
from machine.cards import todo_state
from machine.chat import chat_name, chat_person
from machine.config import LOG
from machine.prompts.own_question import question_answer, question_prompt
from machine.sending import calendar_writes, linear_writes
from machine.text import _address, clamp
from models import small_model

# A clear yes does these. Not here, and why (SCREEN_ONLY): merge (a code change to look through), handoff (a form: what
# the teammate gets to see), finish (docs/talk-live.md has what it takes), open (a link). prepare is the to-do's Do it
# (do_it), equal to its button: it starts what the label says.
VOICE_KINDS = (*talk_live.SEND_KINDS, 'calendar', 'linear')
SCREEN_ONLY = {'merge': 'a code change to look through first', 'handoff': 'choosing what the teammate gets to see',
               'finish': 'the last step, which they review and press on the screen',
               'email_demo': 'an example that goes nowhere'}
WENT, GOING = ('sent', 'done'), ('queued', 'sending', 'local_preparation', 'uncertain', 'finish_uncertain')
CALIBRATED = ('gpt-6-luna',)  # evals/own-question/check.py: without thinking, which was slower and no better
ASKED_SECONDS = 4  # the owner's yes waits this long at most for what the voice's last words meant; it was asked when the voice said them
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

    def talk_waiting(self, sid):
        """The steps still waiting for the owner, numbered as the voice names them; the ones that start work are do_it's."""
        steps = [s for s in self.talk_steps(sid) if s['state'] == 'ready' and s['action']['kind'] != 'prepare'] if sid else []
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
            text = '%s %s on %s, %s' % (verb, quoted(was) + (' to ' + quoted(action['title']) if was != action['title'] else ''), action.get('calendar_name') or 'the calendar', action.get('when') or '')
            text += ', at ' + clamp(' '.join(action['location'].split()), 120) if action.get('location') else ''
            text += ', with a note' if action.get('notes') else ''
            return text + (', and invite ' + (many(guests) if len(guests) <= NAMED else '%d people' % len(guests)) if guests else '')
        if kind == 'linear':
            where = linear_writes.where(action)
            return {'comment': lambda: 'Post this comment on ' + where, 'state': lambda: 'Move %s to %s' % (where, quoted(action['state'])),
                    'assign': lambda: 'Assign %s to %s' % (where, action['assignee']),
                    'create': lambda: 'Create the issue %s in %s' % (quoted(action['title']), action['team']) + (' for ' + action['assignee'] if action.get('assignee') else '')}[action['op']]()
        if kind in ('finish', 'merge', 'handoff', 'prepare', 'email_demo'):
            return clamp(' '.join(str(next_actions.label(action) or 'Continue').split()), 120)
        return talk_live.question(action, self.talk_who(action)[1] or 'them').rstrip('?')

    def talk_facts(self, action):
        """What must have been said before a yes counts, for a step told in the owner's language instead of read out word
        for word (readback.facts); None for one that is read out."""
        if action['kind'] == 'calendar':
            guests = self.talk_people(action.get('guests') or ())
            return {'title': action['title'], **self.talk_when_of(action), **({'place': action['location']} if action.get('location') else {}),
                    **({'delete': True} if action['op'] == 'delete' else {}), **self.talk_guest_facts(guests)}
        if action['kind'] == 'linear' and action['op'] in ('state', 'assign'):
            number = re.search(r'\d{1,9}$', str(action.get('identifier') or ''))
            return {'numbers': [int(number[0])] if number else [], **({'people': [action['assignee']]} if action['op'] == 'assign' else {'words': action['state']})}
        return None

    def talk_guest_facts(self, guests):
        """Everyone invited has to be named, or, past NAMED, how many they are: as the question has them."""
        return {'people': guests} if len(guests) <= NAMED else {'people': [], 'numbers': [len(guests)]}

    def talk_when_of(self, action):
        """An event's date and times to check (readback.facts): its own, else, for one that keeps them, those of its line."""
        start, end = [str(action.get(k) or '') for k in ('start', 'end')]
        found = re.match(r'\d{4}-(\d\d)-(\d\d)', start)
        if not found:
            return readback.when(action.get('when')) or {}
        clock = lambda text: int(text[11:13]) * 60 + int(text[14:16])  # noqa: E731
        timed = not action.get('all_day') and len(start) > 15 and len(end) > 15
        return {'dates': [(int(found[2]), int(found[1]))], 'times': [(clock(start), clock(end) if start[:10] == end[:10] else None)] if timed else []}

    def talk_unsaid(self, action):
        """Why a step can't be checked by ear, so it needs the screen; else ''."""
        if action['kind'] == 'calendar' and not self.talk_when_of(action).get('dates'):
            return 'its date can’t be checked by ear'
        if action['kind'] == 'linear' and action['op'] in ('state', 'assign') and not self.talk_facts(action)['numbers']:
            return 'the issue has no number to name it by'
        return ''

    def talk_reads(self, action, everyone):
        """A step as the voice reads it out (talk_live's reading, readback.missing)."""
        if (facts := self.talk_facts(action)) is not None:
            return {'to': [], 'facts': facts}
        if action['kind'] == 'linear':
            made = action['op'] == 'create'
            about = 'Team: %s.%s' % (action['team'], ' Assignee: %s.' % action['assignee'] if action.get('assignee') else '') if made else ''
            return {'to': [], 'how': '', 'text': '\n\n'.join(x for x in ((action['title'], about, action.get('description') or '') if made else (action.get('body') or '',)) if x)}
        if action['kind'] == 'finish':   # one that went out, to hear again
            return {'to': [], 'how': '', 'text': '\n\n'.join(x for x in (str(action.get('preview') or ''), str(action.get('message') or '')) if x)}
        return self.talk_spoken(action, everyone)

    def talk_step_view(self, sid):
        """The steps for todo_details: what each does, and whether a yes can do it or what it needs instead."""
        out = []
        for s in self.talk_waiting(sid):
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

    def talk_words(self, steps):
        """Words of the question a yes may repeat: adding events, and who is invited."""
        if not all(a['kind'] == 'calendar' and a['op'] == 'create' for a in steps):
            return ()
        return (*talk_live.ADD_WORDS, *(bare(x).split()[0] for a in steps for x in self.talk_people(a.get('guests') or ())))

    def talk_question(self, steps, names):
        """One question for these steps together, naming each. Many of one kind on the calendar are summed up: how many,
        the first and the last, and everyone invited."""
        if len(steps) == 1:
            a = steps[0]
            return talk_live.question(a, names[0]) if a['kind'] in talk_live.SEND_KINDS else self.talk_phrase(a) + '?'
        if len(steps) > NAMED and all(a['kind'] == 'calendar' and a['op'] == steps[0]['op'] for a in steps):
            rows = sorted(steps, key=lambda a: str(a.get('start') or ''))
            guests = list(dict.fromkeys(bare(x) for a in rows for x in self.talk_people(a.get('guests') or ())))
            return '%s these %d events: the first is %s, %s, the last is %s, %s%s?' % (
                {'create': 'Add', 'update': 'Change', 'delete': 'Delete'}[rows[0]['op']], len(rows), quoted(rows[0]['title']), rows[0].get('when') or '',
                quoted(rows[-1]['title']), rows[-1].get('when') or '',
                '. Invitations go to ' + (many(guests) if len(guests) <= NAMED else '%d people' % len(guests)) if guests else '')
        return 'Do these %d together: %s?' % (len(steps), '; '.join(self.talk_phrase(a) for a in steps))

    def talk_group_facts(self, steps):
        """The facts of steps under one question: each its own up to NAMED, else how many, the first and last day, everyone."""
        facts = [self.talk_facts(a) for a in steps]
        if len(steps) <= NAMED or None in facts:
            return facts
        if not all(a['kind'] == 'calendar' and a['op'] == steps[0]['op'] for a in steps):
            return facts
        rows = sorted(range(len(steps)), key=lambda n: str(steps[n].get('start') or ''))
        ends = [facts[rows[0]], facts[rows[-1]]]
        who = self.talk_guest_facts(list(dict.fromkeys(x for a in steps for x in self.talk_people(a.get('guests') or ()))))
        whole = {**who, 'numbers': [len(steps), *who.get('numbers', ())], **{k: [x for f in ends for x in f.get(k) or ()] for k in ('dates', 'times')},
                 **({'delete': True} if facts[0].get('delete') else {})}
        return [whole for _ in steps]
