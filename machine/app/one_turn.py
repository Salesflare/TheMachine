"""A Do it that is a plain reply, in one model turn: no Gateway session, no tools, no reading what the start already holds.

Off unless `one_turn_replies` is true. Only when code can tell that the turn has what it needs (one_turn_ask): a first run on a to-do whose messages all came
whole in its start (prep_reads.inline_block), with nothing newer in their conversations (or, with lookups on, only what is whole there too), without files on them, that a reply can answer
(machine/reply_target.py), and with nothing special about the job: no confirmed step, scheduled check, earlier session,
routine, skill, follow-up, automation or agent work. With lookups on it also takes a to-do with more messages, earlier
work, the owner's words on it or a skill that is only instructions, when all of that fits whole (one_turn_start.py); an
earlier session stays the to-do's, and its next turn is told what this one saved (one_turn_left). Then files on a message
and a meeting or a message elsewhere since are no reason either: they are named or read whole, and the turn weighs them. The turn itself then says so when a right result needs more (a
calendar, a lookup, another recipient): the full run takes over with the start that was already put together, so a
handover costs only that turn.

With `one_turn_lookups` on, the turn may ask once for a few fixed, read-only lookups (one_turn_lookup.py), and a second
turn answers with what they found. What they found goes along when the full run takes over after all.

The result goes through the same save as a run's (card_actions.prepare_action): every check on a draft, the newer
messages and Slack's reads (handled_check), the hold, the proposal log. A save that is refused goes to the full run too.
Nothing is ever sent from here. It works on every model route (model_service)."""
import datetime as dt
import json
import sqlite3
import threading
import time

from machine import ai_access, fast_paths
from machine.help import chat as help_chat
import i18n
from machine import mail_senders
import model_service
import next_actions
from machine.runs import preparation_state
from machine.search import languages
from machine.runs import run_record
from machine.runs import run_stamp
from machine import chatgpt_plan, model_reply, owner_name, reply_target
from machine.app import booking_link, days_ahead, one_turn_lookup, quick_try, start_message
from machine.app.start_status import OWNER_SOURCES
from machine.chat import owner_time_line
from machine.config import LOG
from machine.kinds import KINDS, SENDS
from machine.learning import memory_use
from machine.owner_error import OwnerError
from machine.prompts import bias, one_turn as prompts
from machine.store import open_drafts, voices
from machine.store.voices import NOTE_KINDS
from machine.store.decisions import HANDED_BACK
from models import openclaw_model
from timeutil import local_tz, now

TURN_SECONDS = 60
PROFILE_CHARS = 12000
# The start's blocks the turn reads as they are; one it has no place for sends the to-do to the full run
READS = ('sources', 'brief', 'records', 'newer', 'team', 'related', 'related_whole', 'notes', 'files', 'results', 'days', 'inline', 'private_context', 'private')
IGNORES = ('area', 'evidence', 'learn', 'hint', 'skill_reads', 'tool_servers', 'files_late', 'related_late', 'notes_late', 'searched',  # how to use tools it doesn't have
           'status', 'no_history')  # its own card and no feedback, which it checks itself (one_turn_ask)
TOLD = ('history', 'draft', 'skills', 'inline')  # told in its own way, with more room (one_turn_start.py; only with lookups)
CHAT_OWN = ('private_context', 'lost_hold', 'agent', 'talk')  # what preparation_gateway adds to any start after it is made
QUESTION_MARKS = '?？؟'
CONFIG, CHANGES, NOTE_CHARS = 'one_turn_replies', 'one_turn_changes', 2000
# What a run that goes on from an earlier one is called in its timing line, by its decision's id
STEPS = {'newer': 'handed_back', 'slack-continue': 'slack_read', 'slack-unread': 'slack_read', 'after': 'after_step'}
SPECIAL = ('finish', 'next_step', 'scheduled_check', 'ai_answer', 'redo', 'redo_fix', 'owner_step')  # a step the owner confirmed, a check they planned, their answer to an AI, a redo
ANSWERED = ('needs_more', 'needs_lookup', 'looks_done')  # the turn's own answer; anything else that stops it is a fault, ours or the provider's


class OneTurnApp:
    ACTIONS = {}

    def one_turn_ask(self, job, request, start, card):
        """(prompt, targets, model) for a to-do one turn can do, else the reason it goes to the full run: one fixed word, for
        the run's timing line (run_timing.py)."""
        more = self.config.get(one_turn_lookup.CONFIG) is True
        if job['job_id'] in self.__dict__.get('_one_turn_not', ()):
            return 'moved'  # it started over on another side: the full run
        if self.config.get(CONFIG) is not True:
            return 'off'
        in_chat = str(job.get('decision_id') or '').startswith('chat-')
        if str(job.get('decision_id') or '').startswith('talk') or in_chat and not more:
            return 'chat'
        if not more and request['session_job_id'] != job['job_id']:
            return 'session'
        if request.get('attachments'):
            return 'owner_files'
        if self.unread_before(job):
            return 'feedback'  # they said more than the one message this turn reads
        again = self.one_turn_again(job) if more else ()
        if special := next((k for k in (*SPECIAL, *(() if more else ('done_when', 'chase'))) if job.get(k) and not (k == 'next_step' and again)), ''):
            return STEPS.get(str(job.get('decision_id') or '').partition(':')[0], special) if special == 'next_step' else special
        if start.tail if not more else job.get('told_more'):
            return 'told_more'
        names = {name for name, *_ in start.blocks}
        parts = getattr(start, 'parts', None)
        if not parts:
            return 'chat'  # a session that goes on: only what is new since
        if not more and 'inline' not in names:
            return 'not_inline'
        if strange := sorted(names - {*READS, *IGNORES, *(TOLD if more else ())}):
            return 'part_' + strange[0]  # a block's own name, never text
        blocks = [f'(Part: {name})\n{block}' if name == 'records' else block for name, block, *_ in start.blocks if name in READS and name != 'days' and not (more and name in TOLD)]
        views = request.get('_inline_reads') or ()
        # Everything here is in the turn's text whole, so once that is over the limit it stays over: the reads that are left are not done
        over = lambda *more: sum(len(str(t or '').strip()) for t in (*blocks, *more, parts['facts'], parts['rules'], parts['style'])) > start.limit
        if over():
            return 'too_long'
        after = []
        if more:
            messages = self.one_turn_messages(job, start)
            if isinstance(messages, str):
                return messages
            if over(messages[0]):
                return 'too_long'
            earlier = self.one_turn_earlier(job)
            if earlier is None:
                return 'earlier'
            if over(messages[0], earlier):
                return 'too_long'
            skills = self.one_turn_skills(job, parts['rules'], True)
            if skills is None:
                return 'skills'
            after = [earlier, skills, messages[0]]
            if over(*after):
                return 'too_long'
        # without a side: only when the owner is taken, never with what. One answer, that nothing reads again before it is saved, has no use for it
        days = days_ahead.lines(self, [v['id'] for v in views], None, dt.datetime.fromisoformat(now()), local_tz()) if 'days' in names else ''
        blocks += [days] if days else []
        if more:
            blocks += after
            views = [{'id': v['id'], 'version': v.get('version')} for v in messages[1]]
        whole = {v['id'] for v in views}
        own = set(json.loads(card['event_ids'] or '[]'))
        if not own:
            return 'no_messages'
        if not (more or own <= whole) or not ({*start.newer, *again} <= whole if more else not start.newer):
            return 'newer'  # something came after it that isn't here whole: what changed is weighed by the full run (evals/one-turn, t04)
        with self.store.connect() as db:
            if not more and db.execute(f"SELECT 1 FROM decisions WHERE suggestion_id=? AND feedback!='' AND source IN ({','.join('?' * len(OWNER_SOURCES))}) LIMIT 1",
                                       (job['suggestion_id'], *OWNER_SOURCES)).fetchone():
                return 'feedback'  # the owner said something about it: the full run reads and answers that
            note = self.one_turn_note(db, job) if more else None
            if in_chat and not (note and self.may_be_one_message(note)):
                return 'chat'  # a question, or their word on more than a first draft: the chat's own run answers it
            if not note and db.execute("SELECT 1 FROM decisions WHERE id=? AND choice='other'", (job.get('decision_id'),)).fetchone():
                return 'change'  # a Change of what is there (one_turn_change.py), or an answer to a question: what it teaches is the full run's to keep
            todo = db.execute('SELECT title,body FROM suggestions WHERE id=?', (job['suggestion_id'],)).fetchone()
            rows = db.execute('SELECT id,kind,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id DESC',
                              (json.dumps(sorted(whole)),)).fetchall()
        targets, files, own_last = {}, [], False
        for row in rows:
            meta = json.loads(row['metadata'] or '{}')
            if meta.get('attachments') or meta.get('media_type'):
                if not more:
                    return 'attachment'
                files.append(row['id'])  # named in its message; the turn hands over when what is in one matters (prompts.FILES)
            if not (KINDS.get(row['kind']) or {}).get('send'):
                if more:
                    continue  # a meeting or a notification: read, never answered
                return 'not_a_reply'
            try:
                _, view, found = self.message_reply_target({'event': row['id']})
            except (OwnerError, ValueError):
                continue
            if view['reply'] == 'reply' or job.get('chase') and view['reply'] == 'follow_up':  # a nudge also goes after the owner's own last message
                targets[row['id']] = found
            own_last = own_last or view['reply'] == 'follow_up'
        if not targets:
            return 'own_message' if own_last else 'not_a_reply'  # own_message: only the owner wrote, so there is nothing to answer yet
        model = '/'.join(x for x in (request.get('provider'), request.get('model')) if x) or None
        profile = self.batch_owner_md() if hasattr(self, 'batch_owner_md') else ''
        text = prompts.prompt(
            owner_name.told(self.config), todo['title'], todo['body'],
            [(i, SENDS[found['kind']]['name'] if found['kind'] != 'email' else 'email', found['name'] or 'them') for i, found in targets.items()],
            blocks,
            facts=parts['facts'], rules=parts['rules'], style=parts['style'], plain=bias.plain_writing(model or openclaw_model(self.config)),
            options=prompts.options_rule(start.options), languages=i18n.prompt_rule(), clock=owner_time_line(), profile='\n'.join(filter(None, (profile[:PROFILE_CHARS], booking_link.line(self)))),
            calendar=days_ahead.CALENDAR in days, lookups=more, spoken=languages.named(languages.of_area(self, self.lookup_side(job['suggestion_id']))) if more else '', mailbox=more and bool(self.lookup_mailboxes((self.lookup_side(job['suggestion_id']) or ((), ()))[1])), done_when=job.get('done_when') or '', chase=job.get('chase') or '', files=sorted(files), note=note or '', in_chat=in_chat)
        if len(text) > start.limit:
            return 'too_long'  # never longer than a full run's first message
        request['_one_turn_reads'] = list(views)
        if note:
            job['one_turn_note'] = True
        return text, targets, model

    def one_turn_note(self, db, job):
        """What the owner typed on a to-do that has nothing on it yet ("tell them Friday works"): their words for the
        first draft, else None. With a draft there it is a Change; a file with it is a full run's. In the to-do's chat an
        answer to what the last run asked counts too: the turn reads what that was (one_turn_earlier)."""
        if self.config.get(CHANGES) is not True:
            return None
        row = db.execute(f"SELECT d.feedback,s.next_action FROM decisions d JOIN suggestions s ON s.id=d.suggestion_id WHERE d.id=? AND d.choice='other' AND trim(d.feedback)!='' "
                         f"AND d.source IN ({','.join('?' * len(OWNER_SOURCES))}) "
                         "AND (d.id LIKE 'chat-%' OR NOT EXISTS(SELECT 1 FROM decision_asks WHERE decision_id=d.id)) "
                         'AND NOT EXISTS(SELECT 1 FROM chat_files WHERE decision_id=d.id)', (job.get('decision_id'), *OWNER_SOURCES)).fetchone()
        if not row or len(row['feedback']) > NOTE_CHARS or row['next_action'] and next_actions.actions(row['next_action']):
            return None
        return row['feedback'].strip()

    @staticmethod
    def may_be_one_message(note):
        """False for a chat message with a question mark: mostly one for the run itself, so it doesn't wait for a turn that
        would only hand it over. What the others mean is the turn's to say (prompts.NOTE)."""
        return not any(mark in note for mark in QUESTION_MARKS)

    def no_chat_note(self, db, job):
        """The fixed word for why one_turn_note has nothing for a chat message."""
        if self.config.get(CHANGES) is not True:
            return 'off'
        row = db.execute('SELECT d.choice,d.feedback,s.next_action,EXISTS(SELECT 1 FROM chat_files WHERE decision_id=d.id) files '
                         'FROM decisions d JOIN suggestions s ON s.id=d.suggestion_id WHERE d.id=?', (job.get('decision_id'),)).fetchone()
        if not row or row['choice'] != 'other' or not str(row['feedback'] or '').strip():
            return 'chat'
        return 'owner_files' if row['files'] else 'too_long' if len(row['feedback']) > NOTE_CHARS else 'draft' if row['next_action'] else 'chat'

    def chat_one_turn(self, job, request, start, card, begun):
        """True when a message in a to-do's chat was one draft, done in one turn. `start` is the chat's own short one, for the
        session that goes on; that session isn't here, so the turn gets a full start of its own, mostly read ahead as the
        to-do was opened. Handed over, the chat's run goes as always, with what was looked up."""
        timed, quick = self._timed(job['job_id']), quick_try.Try(quick_try.waits(self.config, job))
        if self.config.get(CONFIG) is not True or self.config.get(one_turn_lookup.CONFIG) is not True:
            timed['why'] = 'off'
            return False
        try:
            with self.store.connect() as db:
                note = self.one_turn_note(db, job)
                why = 'question' if note and not self.may_be_one_message(note) else '' if note else self.no_chat_note(db, job)
            if why == 'draft':
                timed.setdefault('why', why)  # why it wasn't a Change either says more (one_turn_change.change_turn)
                return False
            if why:
                timed['why'] = why
                return False
            timed.pop('why', None)  # from here on this turn's own
            own, asked, its = start_message.StartMessage(start.limit), dict(request), dict(job)
            asked['_memory'] = (memory := quick.run(self.full_start, its, asked, own, '')).rows()
            job.update(its)
        except quick_try.TooSlow:
            timed.update(path='handed_over', tried='reply', why='too_slow', tried_for=quick_try.WAIT)
            start.mark('one_turn')
            return not self.still_starting(job)  # stopped meanwhile: no run either
        except Exception as error:  # noqa: BLE001 - the chat's own run is ready: it goes
            LOG.warning('chat turn not begun error=%s', type(error).__name__)
            timed['why'] = 'error'
            return False
        for block in start.blocks:
            if block[0] in CHAT_OWN:
                own.blocks.append(block)
        asked['message'] = own.text()
        asked['_parts'] = run_record.parts(own, asked['message'])
        if self.one_turn(job, asked, own, card, time.monotonic() - begun, quick):
            memory_use.record(self.store, memory.purpose, asked['_memory'], job['job_id'], job['suggestion_id'])
            return True
        for name, text, *more in own.blocks:
            if name == 'looked_up' and len(text) <= start.room():
                start.add(name, text, *more)
                request['message'] = start.text()
                request['_parts'] = run_record.parts(start, request['message'])
        start.mark('one_turn')
        return False

    def one_turn_again(self, job):
        """A held one-turn reply that came back because its people wrote meanwhile (Store.hand_back_held): the ids of what
        they wrote. No session has that reply, so it is written again here, with those in it. () for any other step: a run
        with a session goes on in it, and after a restart nobody can tell which ones they were."""
        decision = str(job.get('decision_id') or '')
        if not decision.startswith(HANDED_BACK):
            return ()
        with self.store.connect() as db:
            if not db.execute("SELECT 1 FROM preparation_calls WHERE job_id=? AND call_id='one-turn'", (decision[len(HANDED_BACK):],)).fetchone():
                return ()
        return tuple((self.__dict__.get('_handled_shown') or {}).get('job:' + job['job_id']) or ())

    def one_turn_left(self, job):
        """For the first run after a one-turn reply, in a session of its own or the one the to-do has: what that turn left
        on the to-do. No session has it."""
        with self.store.connect() as db:
            last = db.execute('SELECT job_id FROM preparation_runs WHERE suggestion_id=? AND job_id!=? ORDER BY rowid DESC LIMIT 1',
                              (job['suggestion_id'], job['job_id'])).fetchone()
            if not last or not db.execute("SELECT 1 FROM preparation_calls WHERE job_id=? AND call_id='one-turn'", (last[0],)).fetchone():
                return ''
            row = db.execute('SELECT next_action FROM suggestions WHERE id=?', (job['suggestion_id'],)).fetchone()
        left = [{k: v for k, v in a.items() if k != 'revision'} for a in next_actions.actions(row['next_action'])] if row['next_action'] else []
        return ('\n\nThe draft on the to-do now, written earlier (its saved next_actions; save them again with what you change):\n'
                + ai_access.untrusted(json.dumps(left, ensure_ascii=False), 'messages')) if left else ''

    def one_turn(self, job, request, start, card, build=None, quick=None):
        """True when this to-do's Do it was done in one turn, its result saved (or it was stopped); False: the full run goes, as always.
        quick: the time it has (quick_try.py), when that began before."""
        begun, quick = time.monotonic(), quick or quick_try.Try(quick_try.waits(self.config, job))
        try:
            ask = self.one_turn_ask(job, request, start, card)
            if not isinstance(ask, str) and not self.one_turn_worth(job):
                ask = 'rarely_works'
            if not isinstance(ask, str) and self.files_now(job, start):
                ask = self.one_turn_ask(job, request, start, card)
                request['message'] = start.text()
                request['_parts'] = run_record.parts(start, request['message'])
            if not isinstance(ask, str) and (came := self.related_now(job, start)) is not None:  # nothing comes after this turn's start
                ask = self.one_turn_ask(job, request, start, card) if came else 'related_late'
                request['message'] = start.text()
                request['_parts'] = run_record.parts(start, request['message'])
        except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
            LOG.warning('one turn not asked error=%s', type(error).__name__)
            self._timed(job['job_id'])['why'] = 'error'
            job['turn_failed'] = True
            return False
        if isinstance(ask, str):
            if job.get('one_turn_note'):
                self.change_untagged(job)
            self._timed(job['job_id']).setdefault('why', ask)  # a Change's own reason stays (one_turn_change.change_turn)
            return False
        text, targets, model = ask
        usage, why, found, side = [], '', None, self.lookup_side(job['suggestion_id'])
        timed = self._timed(job['job_id'])  # the run's timing line says which way it went (run_timing.py)
        timed.update(path='handed_over', tried='reply', **({'build': build} if build is not None else {}))
        try:
            self.one_turn_same_side(job, start)  # what the start holds is from the side the to-do was on when it was put together
            turns, answer = 1, prompts.parse(self.one_turn_call(job, text, model, request.get('thinking'), usage, quick))
            if answer[0] == 'look' and self.still_starting(job):
                found = self.one_turn_found(job, answer[1], side, quick.left())
                if found is None and quick.left() == 0:
                    raise quick_try.TooSlow
                if found is not None and self.still_starting(job):  # stopped or changed meanwhile: nobody waits for a second turn
                    turns, answer = 2, prompts.parse(self.one_turn_call(job, prompts.second(text, one_turn_lookup.text(found)), model, request.get('thinking'), usage, quick))
            took = timed['one_turn'] = time.monotonic() - begun
            if answer[0] == 'more':
                why = 'needs_more'
            elif not self.still_starting(job):
                why = 'stopped'
            elif answer[0] == 'done' and self.open_draft_alone(job):  # opening a to-do never says it is done
                why = 'looks_done'
            elif answer[0] == 'look':  # a lookup that failed, was too slow or found too much, or a second one
                why = 'needs_lookup'
            elif answer[0] == 'draft' and self.one_turn_other_language(answer):
                why = 'other_language'
            else:
                saved = self.one_turn_save(job, request, start, answer, targets)
                timed.update(path='one_turn', turns=turns, model=took)
                self.one_turn_end(job, request, model, usage)
                if job.get('one_turn_note'):  # what their words teach for later: a small turn after it, that nobody waits for
                    threading.Thread(target=self.change_lesson, args=(job['decision_id'], ''), name='change-turn', daemon=True).start()
                LOG.info('one turn reply job=%s result=%s turns=%s turn=%.1fs all=%.1fs', job['job_id'], saved.get('status'), turns, took, time.monotonic() - begun)
                return True
        except quick_try.TooSlow:
            why = 'too_slow' if self.still_starting(job) else 'stopped'
        except one_turn_lookup.SideMoved:
            why = 'moved'
        except help_chat.Unavailable as error:
            why = 'plan_limit' if error.reason == 'plan_limit' else 'no_answer'
        except model_reply.Unreadable:
            why = 'unreadable'
        except (OwnerError, ValueError, KeyError, TypeError) as error:
            why = 'save_refused' if isinstance(error, ValueError) else type(error).__name__
        finally:
            self.one_turn_shown.pop(job['job_id'], None)
        if job.get('one_turn_note'):
            self.change_untagged(job)
        timed.update(why=why, tried_for=time.monotonic() - begun)
        LOG.info('one turn handed over job=%s why=%s after=%.1fs', job['job_id'], why, time.monotonic() - begun)
        if open_drafts.mine(job.get('decision_id')):
            job['turn_failed'] = why not in ANSWERED  # one that failed may be tried again (open_draft_ended)
        if why == 'stopped':
            return True  # nothing is wanted anymore: no full run either
        if why == 'plan_limit' and not open_drafts.mine(job.get('decision_id')):
            return self.one_turn_waits(job)
        return self.one_turn_handed(job, request, start, found, why)

    def one_turn_worth(self, job):
        """Whether this to-do's draft may wait for the turn. A draft ahead or on opening always: nobody waits for it. A press only
        while such turns work out often enough on this Machine (fast_paths.worth_a_press): one that passes on costs it seconds."""
        if job.get('ahead') or open_drafts.mine(job.get('decision_id')):
            return True
        with self.store.connect() as db:
            return fast_paths.worth_a_press(db)

    def one_turn_waits(self, job):
        """The owner's ChatGPT plan is at its limit: a full run would use the same plan. The to-do says so, and this turn is
        asked again once OpenAI may be (chatgpt_plan.LIMIT_REST)."""
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            preparation_state.wait_for_limit(db, job['job_id'], now(), chatgpt_plan.LIMIT_REST)
        return True

    def one_turn_never(self, job_id):
        """This run goes the full way (one_turn_ask leaves it alone)."""
        self.__dict__.setdefault('_one_turn_not', set()).add(job_id)

    def one_turn_same_side(self, job, start):
        with self.store.connect() as db:
            self.lookup_guard(db, job['suggestion_id'], start.side)

    def one_turn_found(self, job, given, side, seconds=None):
        """What the turn asked to look up, read now, in `seconds` when it has a limit; None when it can't be had here: the full run then reads for itself."""
        wanted = one_turn_lookup.asked(given) if self.config.get(one_turn_lookup.CONFIG) is True else []
        found = self.one_turn_lookups(job, wanted, side, seconds) if wanted and side else None
        if found is not None and one_turn_lookup.text(found) is None:
            self.lookups_unread(job, found.marked)
            return None
        return found

    def one_turn_handed(self, job, request, start, found, why):
        """The full run gets what was looked up already, when its start has the room; else it may read it again itself.
        True when the to-do moved to another side since its start was put together: nothing of this run is used, and it
        starts over there, as a full run (one_turn_ask leaves it alone)."""
        with self.store.connect() as db:
            moved = why == 'moved' or start.side is not None and self.lookup_area(db, job['suggestion_id']) != start.side
            if moved:
                again = preparation_state.start_over(db, job['job_id'], now())
                self.one_turn_never(again)
        if moved:
            LOG.info('one turn starts over job=%s why=moved', job['job_id'])
            return True
        if not found:
            return False
        text = '\n\n' + prompts.HANDED + ' ' + one_turn_lookup.text(found)
        if len(text) > start.room():
            self.lookups_unread(job, found.marked)
            return False
        start.add('looked_up', text, start_message.NEWER, lambda: self.lookups_unread(job, found.marked))
        request['message'] = start.text()
        request['_parts'] = run_record.parts(start, request['message'])
        return False

    def one_turn_call(self, job, text, model, thinking, usage, quick):
        """The turn, on whatever route the owner's model has (model_service), in the time it has. A stand-in in tests: self.one_turn_model."""
        self.model_asked(job['job_id'])
        self.one_turn_shown[job['job_id']] = ''  # its page says it is thinking, until there is a draft to show
        stand_in = getattr(self, 'one_turn_model', None)
        if stand_in:
            return quick.run(stand_in, text)
        pressed, work, used = self.owner_pressed(job), self.run_purpose(job), []
        answer = quick.run(lambda: model_service.run(self.config, text, model, thinking, timeout=TURN_SECONDS, usage=used, purpose='one_turn', asked=pressed, work=work,
                                                     on_text=lambda so_far: quick.tell(self.one_turn_shown.__setitem__, job['job_id'], so_far)))
        usage += used
        return answer

    def owner_pressed(self, job):
        """Whether the owner pressed for this run and waits, not a draft the Machine makes ahead or as a to-do opens."""
        with self.store.connect() as db:
            return bool(db.execute("SELECT 1 FROM suggestions s JOIN decisions d ON d.id=? WHERE s.id=? AND s.early=0 AND d.source IN ('dashboard','telegram')",
                                   (job.get('decision_id'), job['suggestion_id'])).fetchone())

    @property
    def one_turn_shown(self):
        """{job id: the turn's reply so far}, in memory only and while the turn runs."""
        return self.__dict__.setdefault('_one_turn_text', {})

    def one_turn_draft(self, job_id):
        """The draft as far as it is written, for the to-do's page (preparation_progress); '' when there is none."""
        return prompts.so_far(self.one_turn_shown.get(job_id))

    @staticmethod
    def one_turn_result(answer, targets, note=False):
        """The save's arguments for the turn's answer: where the draft goes comes from the message it answers, never from the turn."""
        if answer[0] == 'done':
            return {'outcome': 'already_done', 'body': answer[1], **({'note_kind': 'continue', 'reply': answer[1]} if note else {})}
        _, draft, details = answer
        said = ' '.join(str(details.get('reply') or '').split())
        if note and (not said or details.get('kind') not in NOTE_KINDS):
            raise ValueError('note_unanswered')
        found = targets.get(details['reply_to'])
        if not found:
            raise ValueError('reply_to_unlisted')
        action = {**reply_target.fields(found), 'label': 'Send reply' if found.get('in_reply_to') or found['kind'] != 'email' else 'Send', 'body': draft}
        if found['kind'] == 'email' and (found.get('people') or {}).get('all'):
            action['cc'] = [a for _, a in mail_senders.addresses(found['people']['cc'])]
        options = details.get('response_options')
        owed = details.get('still_owed')
        if isinstance(owed, dict) and owed.get('what'):
            action['still_owed'] = {k: str(owed[k]) for k in ('what', 'due') if owed.get(k)}
        needs = ' '.join(str(details.get('needs') or '').split()) or 'check the draft and send it'
        return {'outcome': 'needs_you', 'needs': needs, 'needs_first': False, 'body': ' '.join(str(details['body']).split()), 'next_actions': [action],
                **({'response_options': options} if isinstance(options, dict) and options else {}), **({'reply': said[:1000], 'note_kind': details['kind']} if note else {})}

    def one_turn_other_language(self, answer):
        """Whether a draft is clearly in another language than the message it answers, as happens when what it needed was in that
        other one: the full run writes it then. With `other_languages` on; False when either could be two."""
        if self.config.get(languages.CONFIG) is not True:
            return False
        with self.store.connect() as db:
            asked = db.execute('SELECT body FROM events WHERE id=?', (answer[2]['reply_to'],)).fetchone()
        there, here = languages.told(asked['body'] if asked else ''), languages.told(answer[1])
        return bool(there and here and there != here)

    def one_turn_save(self, job, request, start, answer, targets):
        """Admit the run as the Gateway's would be, then save as its prepare call does, journaled."""
        args = {'suggestion_id': job['suggestion_id'], 'job_id': job['job_id'], **self.one_turn_result(answer, targets, bool(job.get('one_turn_note')))}
        if args.get('note_kind'):  # before the save: a stop between the two would leave the note as learned from (one_turn_change.change_save)
            with self.store.connect() as db:
                voices.lesson_pending(db, job['decision_id'], job['suggestion_id'], args['note_kind'])
        reads = request.get('_one_turn_reads') or ()
        self.run_reads.mark(job['job_id'], reads)
        self.handled_told(job['job_id'], [v['id'] for v in reads if v['id'] in set(start.newer)])
        return self.one_turn_journaled(job, args, start.side)

    def one_turn_journaled(self, job, args, side):
        saved = self.action('prepare', {**args, **({'_side': side} if side else {})})  # the side all it was given is from (lookup_guard)
        call = {'job_id': job['job_id'], 'call_id': 'one-turn', 'tool': 'assistant_signals'}
        with self.store.connect() as db:
            preparation_state.insert_call(db, {**call, 'params': {'action': 'prepare', 'args': args}}, now())
        with self.store.connect() as db:
            preparation_state.tool_result(db, {**call, 'result': saved}, now())
        return saved

    def one_turn_end(self, job, request, model, usage):
        """The run on record: its start, its result, what it ran on. The to-do has no session with it: the owner's next word
        on it starts one with everything in it (preparations.session_job_id '': none; NULL is filled in as the service starts)."""
        stamp, spent = now(), usage[0] if usage else {}
        provider, _, name = (model or openclaw_model(self.config) or '').partition('/')
        with self.store.connect() as db:
            preparation_state.start_settled(db, job['job_id'])
            run_record.capture(db, self.config, request, {'status': 'admitted'}, self.store.code_version, stamp)
            run_stamp.started(db, request, {'status': 'admitted'}, stamp)
            run_record.report(db, job['job_id'], stamp, spent.get('provider') or provider, spent.get('model') or name, spent.get('input'), spent.get('output'))
            preparation_state.end_run(db, job['job_id'], 'ok', stamp)
            run_record.capture(db, self.config, request, {'status': 'ok'}, self.store.code_version, stamp)
            preparation_state.no_session(db, job['job_id'])
        self.run_timed(job['job_id'], 'ok')
