"""The owner's Change on a drafted message, in one model turn (`one_turn_changes`, off by default).

The turn rewrites the text of the draft that is on the to-do, or hands over (MORE:) to the full run: it has no tools. It
runs while the full run's start is put together, so handing over costs that run nothing. Who the message goes to, its
subject, copies and thread come from the draft as it was, never from the turn; nothing is sent here.

What the note teaches is a second, small turn after the new draft is saved, so nobody waits for it: it goes through
remember_fact like a run's does. Until that is done the note's kind is kept as PENDING (note_kinds.source), and
change_lessons tries again, also after a restart."""
import datetime as dt
import json
import sqlite3
import threading
import time

from machine.help import chat as help_chat
import i18n
from machine.learning import memory_use, private_matters
import model_service
import next_actions
from machine import model_reply, owner_name
from machine.app import booking_link, one_turn_lookup, quick_try
from machine.app.one_turn import PROFILE_CHARS, TURN_SECONDS
from machine.app.prep_reads import inline_block
from machine.app.recall import recall
from machine.app.start_status import OWNER_SOURCES
from machine.chat import owner_time_line
from machine.config import LOG
from machine.kinds import DRAFT_TAKES, SENDS
from machine.owner_error import OwnerError
from machine.prompts import bias, one_turn_change as prompts
from machine.store import voices
from models import openclaw_model
from timeutil import now

CONFIG = 'one_turn_changes'
MORE_TO_IT = ('attachments', 'delegate', 'wait_days', 'still_owed', 'files')  # parts that may have to change with the text
ITS_OWN = {'body', 'revision', 'response_options'}  # the old text's; all else of the new draft has to be as it was (its suggested changes go: they were about the old one)
MESSAGES, MESSAGE_CHARS, NOTE_CHARS = 40, 24000, 2000
PROMPT_CHARS = 60000
WAIT = 25           # seconds a start that is ready still waits for the turn
NO_CHANGE = 'not_a_change'
NO_DRAFT = 'no_draft'  # nothing to rewrite: a first draft may still be one turn's
PENDING = voices.LESSON_PENDING
LESSON_DAYS, LESSON_TRIES, LESSON_EVERY = 3, 3, 120


class ChangeTurn:
    """One turn under way: it saves, or it is given up, never both."""

    def __init__(self):
        self.lock, self.ended = threading.Lock(), threading.Event()
        self.given_up = self.saving = self.saved = False
        self.why = ''
        self.begun = time.monotonic()

    def may_save(self):
        with self.lock:
            self.saving = not self.given_up
            return self.saving

    def result(self, wait=WAIT):
        """Whether it saved the new draft. Waits for it, but a save that has begun is always waited for."""
        if not self.ended.wait(max(0.0, wait)):
            with self.lock:
                self.given_up = not self.saving and not self.ended.is_set()
            if self.saving:
                self.ended.wait()
        return self.saved

    def tell(self, say, *args):
        """Say this of the turn, unless it was given up: then the full run goes, and nothing of this one is shown or counts."""
        with self.lock:
            if not self.given_up:
                say(*args)


class OneTurnChangeApp:
    ACTIONS = {}

    def change_turn(self, job, request, card):
        """The turn, begun on a thread of its own, or None when this isn't a Change one turn may do."""
        if self.config.get(CONFIG) is not True:
            return None
        try:
            asked = self.change_asked(job, request)
        except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
            LOG.warning('change turn not asked error=%s', type(error).__name__)
            return None
        if isinstance(asked, str):
            if asked not in (NO_CHANGE, NO_DRAFT):  # else the reply turn says why it isn't one (one_turn.py)
                self._timed(job['job_id'])['why'] = asked
            return None
        turn = ChangeTurn()
        self.one_turn_shown[job['job_id']] = ''
        self.change_turns.add(job['job_id'])
        threading.Thread(target=self._change_turn, args=(turn, dict(job), dict(request), card, *asked), name='change-turn', daemon=True).start()
        return turn

    def change_done(self, job, turn):
        """Whether no full run is needed: the turn saved, the owner pressed Stop, or their ChatGPT plan is at its limit (the full run would use the same one)."""
        seconds = quick_try.waits(self.config, job)
        if turn.result(WAIT if seconds is None else seconds):
            return True
        if turn.given_up:
            self._change_over(turn, job, 'too_slow')
            LOG.info('change turn handed over job=%s why=too_slow after=%.1fs', job['job_id'], time.monotonic() - turn.begun)
        if turn.why == 'plan_limit':
            return self.one_turn_waits(job)
        return not self.still_starting(job)

    @property
    def change_turns(self):
        """The jobs whose draft is being rewritten now, for their page's line (card_chat.py, preparation_progress)."""
        return self.__dict__.setdefault('_change_turns', set())

    def change_asked(self, job, request):
        """(the owner's note, the draft as it is) or one fixed word for why the full run does this."""
        sid = job['suggestion_id']
        if any(job.get(k) for k in ('finish', 'next_step', 'scheduled_check', 'ai_answer', 'redo', 'redo_fix', 'owner_step', 'ahead')):
            return NO_CHANGE
        if self.unread_before(job):
            return 'more_words'  # said just before this one: this turn reads one message
        with self.store.connect() as db:
            note = db.execute(f"SELECT id,feedback FROM decisions WHERE id=? AND choice='other' AND source IN ({','.join('?' * len(OWNER_SOURCES))})",
                              (job.get('decision_id'), *OWNER_SOURCES)).fetchone()
            if not note or not str(note['feedback'] or '').strip():
                return NO_CHANGE
            if len(note['feedback']) > NOTE_CHARS:
                return 'too_long'
            if db.execute('SELECT 1 FROM decision_asks WHERE decision_id=?', (note['id'],)).fetchone():
                return 'answers'
            if db.execute('SELECT 1 FROM chat_files WHERE decision_id=? LIMIT 1', (note['id'],)).fetchone():
                return 'owner_files'
            row = db.execute('SELECT next_action FROM suggestions WHERE id=?', (sid,)).fetchone()
        actions = next_actions.actions(row['next_action']) if row and row['next_action'] else []
        if len(actions) != 1 or actions[0].get('kind') not in DRAFT_TAKES or not str(actions[0].get('body') or '').strip():
            return NO_DRAFT
        if any(actions[0].get(k) for k in MORE_TO_IT) or actions[0]['kind'] == 'email' and actions[0].get('quote'):
            return 'draft_with_more'
        return note['feedback'].strip(), actions[0]

    def _change_over(self, turn, job, why):
        """The turn ended, or was given up: nothing of it shows any more, and without a save the full run says what the note was."""
        if why:
            turn.why = why
            self._timed(job['job_id']).update(why=why, tried_for=time.monotonic() - turn.begun)
        if not turn.saved:
            self.change_untagged(job)
        self.one_turn_shown.pop(job['job_id'], None)
        self.change_turns.discard(job['job_id'])

    def _change_turn(self, turn, job, request, card, note, draft):
        why, usage, timed = '', [], self._timed(job['job_id'])
        timed['tried'] = 'change'
        try:
            with self.store.connect() as db:
                side = self.lookup_area(db, job['suggestion_id'])
            text, model, channel, who, memory = self.change_prompt(job, request, card, note, draft, turn)
            if turn.given_up:
                raise ChangeNotWhole('too_slow')
            answer = prompts.parse(self.change_call(job, text, model, request.get('thinking'), usage, turn))
            took = time.monotonic() - turn.begun
            if answer[0] == 'more':
                why = 'needs_more'
            elif not self.still_starting(job):
                why = 'stopped'
            elif answer[1] == str(draft['body']).strip():
                why = 'unchanged'  # nothing was done with their note
            elif not turn.may_save():
                why = 'too_slow'
            else:
                self.change_save(job, card, draft, answer, side)
                turn.saved = True
                timed.update(path='one_turn', turns=1, model=took, one_turn=took)
                memory_use.record(self.store, 'preparation', memory.rows(), job['job_id'], job['suggestion_id'])
                self.one_turn_end(job, {**request, 'message': text, '_parts': []}, model, usage)
                LOG.info('change turn job=%s kind=%s all=%.1fs', job['job_id'], answer[3], time.monotonic() - turn.begun)
        except one_turn_lookup.SideMoved:
            why = 'moved'
        except help_chat.Unavailable as error:
            why = 'plan_limit' if error.reason == 'plan_limit' else 'no_answer'
        except model_reply.Unreadable:
            why = 'unreadable'
        except ChangeNotWhole as error:
            why = str(error)
        except Exception as error:  # noqa: BLE001 - whatever stops it, the full run does this
            why = 'save_refused' if isinstance(error, ValueError) else type(error).__name__
        finally:
            try:
                turn.tell(self._change_over, turn, job, why)  # given up: change_done did it, and the full run is under way
            finally:
                turn.ended.set()
        if turn.saved:
            self.change_lesson(job['decision_id'], str(draft['body']), answer[1])
            return
        if not turn.given_up:
            LOG.info('change turn handed over job=%s why=%s after=%.1fs', job['job_id'], why, time.monotonic() - turn.begun)

    def change_prompt(self, job, request, card, note, draft, turn):
        """(the text, the model, the channel, who it goes to, the memory it read)."""
        sid = job['suggestion_id']
        with self.store.connect() as db:
            todo = db.execute('SELECT title,body,event_ids FROM suggestions WHERE id=?', (sid,)).fetchone()
            own = json.loads(todo['event_ids'] or '[]')
            newer = [r['id'] for r in self.handled_since(db, own, self.handled_people(db, own, todo['title']))]
        # what came since elsewhere on this side too: a chat with the same person, a meeting with them (one_turn_start.one_turn_messages)
        messages, views = inline_block(self, sid, newer, chars=MESSAGE_CHARS, most=MESSAGES, sources=True, side=self.lookup_side(sid))
        if own and not (messages and set(newer) <= {v['id'] for v in views}):
            raise ChangeNotWhole('messages')
        earlier = self.one_turn_earlier(job)
        if earlier is None:
            raise ChangeNotWhole('earlier')
        memory = recall(self, 'preparation', {'todo': sid}, PROMPT_CHARS)
        rules, facts, retained = (memory.text(k) for k in ('rules', 'facts', 'retained'))
        skills = self.one_turn_skills(job, rules, False)
        if skills is None:
            raise ChangeNotWhole('skills')
        model = '/'.join(x for x in (request.get('provider'), request.get('model')) if x) or None
        channel = SENDS[draft['kind']]['name'] if draft['kind'] != 'email' else 'email'
        who = str(draft.get('to_name') or ', '.join(draft.get('to') or []) or 'them')
        profile = self.batch_owner_md() if hasattr(self, 'batch_owner_md') else ''
        text = prompts.prompt(owner_name.told(self.config), todo['title'], todo['body'], note, draft['body'], channel, who, [earlier, skills, messages],
                              facts='\n\n'.join(filter(None, (facts, retained))), rules=rules, style=self.store.style_text(sid),
                              plain=bias.plain_writing(model or openclaw_model(self.config)), languages=i18n.prompt_rule(reply=self.owner_writes(sid)), clock=owner_time_line(),
                              profile='\n'.join(filter(None, (profile[:PROFILE_CHARS], booking_link.line(self)))))
        if len(text) > PROMPT_CHARS:
            raise ChangeNotWhole('too_long')
        turn.tell(self.run_reads.mark, job['job_id'], [{'id': v['id'], 'version': v.get('version')} for v in views])
        return text, model, channel, who, memory

    def change_call(self, job, text, model, thinking, usage, turn):
        """The turn, on whatever route the owner's model has. A stand-in in tests: self.one_turn_model."""
        self.model_asked(job['job_id'])
        stand_in = getattr(self, 'one_turn_model', None)
        if stand_in:
            return stand_in(text)
        return model_service.run(self.config, text, model, thinking, timeout=TURN_SECONDS, usage=usage, purpose='one_turn_change', asked=True,
                                 on_text=lambda so_far: turn.tell(self.one_turn_shown.__setitem__, job['job_id'], so_far))

    def change_save(self, job, card, draft, answer, side):
        """Saved as the run's own prepare call is, with only the text of the draft new."""
        _, body, said, kind = answer
        with self.store.connect() as db:
            row = db.execute('SELECT account_ids,event_ids,body,outcome FROM suggestions WHERE id=?', (job['suggestion_id'],)).fetchone()
        needs = json.loads(row['outcome'] or '{}').get('needs') or 'check the draft and send it'
        action = {**{k: draft[k] for k in ('kind', 'label', 'account_id', *DRAFT_TAKES[draft['kind']]) if k in draft}, 'body': body}
        args = {'suggestion_id': job['suggestion_id'], 'job_id': job['job_id'], 'outcome': 'needs_you', 'needs': needs, 'needs_first': False,
                'body': row['body'] or said, 'reply': said, 'note_kind': kind, 'next_actions': [action]}
        checked = next_actions.actions(self.draft_checked(row, args)[1])
        if [{k: v for k, v in a.items() if k not in ITS_OWN} for a in checked] != [{k: v for k, v in draft.items() if k not in ITS_OWN}]:
            raise ChangeNotWhole('draft_moved')  # it would go somewhere else than the draft they read
        with self.store.connect() as db:  # before the save: a stop between the two would leave the note as learned from
            voices.lesson_pending(db, job['decision_id'], job['suggestion_id'], kind)
        self.one_turn_journaled(job, args, side)

    def change_untagged(self, job):
        """The turn saved nothing: the full run says what kind of note it was, and keeps what it teaches."""
        with self.store.connect() as db:
            voices.lesson_dropped(db, job['decision_id'])

    # What the note teaches

    def change_lesson(self, decision_id, before=None, after=None):
        """Keep what this note teaches, if anything. True when that is settled; False: tried again later."""
        with self.store.connect() as db:
            row = db.execute("SELECT d.feedback,d.suggestion_id,s.title,s.next_action FROM decisions d JOIN suggestions s ON s.id=d.suggestion_id JOIN note_kinds k ON k.decision_id=d.id "
                             "WHERE d.id=? AND k.source=?", (decision_id, PENDING)).fetchone()
            if not row:
                return True
            if row['suggestion_id'] in private_matters.apart(db):  # its draft may say something private: nothing is learned from it
                voices.lesson_dropped(db, decision_id)
                return True
            earlier = [r[0] for r in db.execute(f"SELECT feedback,suggestion_id FROM decisions WHERE choice='other' AND feedback!='' AND id!=? AND source IN ({','.join('?' * len(OWNER_SOURCES))}) "
                                                'AND suggestion_id IN (SELECT suggestion_id FROM note_kinds WHERE kind=\'style\') ORDER BY created_at DESC LIMIT 10', (decision_id, *OWNER_SOURCES)) if r[1] not in private_matters.apart(db)]
        draft = next(iter(next_actions.actions(row['next_action']) if row['next_action'] else []), {})
        channel = SENDS[draft['kind']]['name'] if draft.get('kind') in SENDS and draft['kind'] != 'email' else 'Email'
        try:
            memory = recall(self, 'preparation', {'todo': row['suggestion_id']}, PROMPT_CHARS)
            text = prompts.learn(row['feedback'], before if before is not None else '(not kept)', after if after is not None else str(draft.get('body') or ''), row['title'],
                                 channel, str(draft.get('to_name') or ', '.join(draft.get('to') or []) or 'them'), self.store.voices(),
                                 '\n\n'.join(filter(None, (memory.text('facts'), memory.text('rules')))), [e[:300] for e in earlier])
            for lesson in prompts.lessons(self.lesson_call(text)):
                self.lesson_save(text, lesson, decision_id)
        except Exception as error:  # noqa: BLE001 - it stays pending
            LOG.info('change lesson not kept yet error=%s', getattr(error, 'reason', '') or type(error).__name__)
            return False
        self.lesson_settled(decision_id)
        return True

    def lesson_save(self, text, lesson, decision_id):
        """One save, asked once more with what was wrong when the store refuses it; refused twice, it is left."""
        try:
            if (self.action('remember_fact', {**lesson, 'decision_id': decision_id}) or {}).get('later'):
                raise RuntimeError('not saved now')  # the note stays pending
        except (OwnerError, ValueError) as error:
            again = prompts.lessons(self.lesson_call(f'{text}\n\n## Your last answer was refused\n{json.dumps(lesson, ensure_ascii=False)}\n{error}\nAnswer again with only this one put right, or an empty save.'))
            for fixed in again[:1]:
                try:
                    self.action('remember_fact', {**fixed, 'decision_id': decision_id})
                except (OwnerError, ValueError):
                    LOG.info('change lesson refused twice')

    def lesson_call(self, text):
        stand_in = getattr(self, 'lesson_model', None)
        if stand_in:
            return stand_in(text)
        return model_service.run(self.config, text, timeout=TURN_SECONDS, purpose='change_lesson')

    def lesson_settled(self, decision_id):
        with self.store.connect() as db:
            voices.lesson_settled(db, decision_id)

    def change_lessons(self):
        """The notes whose lesson isn't kept yet: a failed turn, or the service stopped in between. One a round."""
        last = self.__dict__.get('_lessons_at', 0.0)
        if time.monotonic() - last < LESSON_EVERY:
            return
        self._lessons_at = time.monotonic()
        stamp = dt.datetime.fromisoformat(now())
        tries = self.__dict__.setdefault('_lesson_tries', {})
        with self.store.connect() as db:
            rows = db.execute('SELECT decision_id FROM note_kinds WHERE source=? AND created_at BETWEEN ? AND ? ORDER BY created_at',
                              (PENDING, (stamp - dt.timedelta(days=LESSON_DAYS)).isoformat(), (stamp - dt.timedelta(seconds=LESSON_EVERY)).isoformat())).fetchall()
        for row in rows:
            if tries.get(row[0], 0) < LESSON_TRIES:
                tries[row[0]] = tries.get(row[0], 0) + 1
                self.change_lesson(row[0])
                return


class ChangeNotWhole(Exception):
    """Something the turn needs doesn't fit whole; its text is the fixed word for the log."""
