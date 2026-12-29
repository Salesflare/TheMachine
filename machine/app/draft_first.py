"""Do it shows its finished draft right away, also while Slack still reads the conversations with its people (`draft_before_slack`,
on unless false). Before, that save was held for those reads, up to 15 minutes (handled_check.hold_save). A draft made ahead
isn't held either: what comes in later is judged as for any to-do that shows (handled_step).

The draft is saved and shown as any result, with one quiet line that Slack is still being checked. Once Slack has read
them (or the hold's time is over), what came after the to-do's messages gets one short model turn, only when something came:
- it changes the draft: the draft is rewritten in place (draft_since), and the chat shows the new one with what changed;
- the owner edited it, has it open to send, or sent it: nothing changes under their hands, a short line says what came in;
- it is done already: the to-do looks done, as a later message always marks one. It is never closed under them.
Sending never waits for this check. The state is on the run (preparation_state.SHOWN), so a restart carries on.
A mixin of assistant.App (APP_MIXINS)."""
import datetime as dt
import json
import re

from machine.help import chat as help_chat
import i18n
import next_actions
from machine.runs import preparation_state
from machine import model_reply, todo_states
from machine.config import LOG
from machine.kinds import SENDS
from machine.owner_error import OwnerError
from machine.prompts import bias, draft_change, draft_since
from machine.store import decision_rows, judged_words
from models import openclaw_model
from timeutil import now

CONFIG = 'draft_before_slack'
TURN_SECONDS = 60
VOICE_CHARS = 2000
LINE = 'slack-check:'  # the decision that keeps the short line about what came in


class InHand(Exception):
    """The owner took the draft in hand meanwhile: it stays as it is."""


class DraftFirstApp:
    ACTIONS = {'draft_touched': 'draft_touched_action'}

    def draft_touched_action(self, name, args, owner_dashboard=False):
        """The owner opened this to-do's draft to edit or send it: a check of Slack still under way no longer changes it."""
        if not owner_dashboard:
            raise OwnerError('Open the dashboard for this')
        sid = str(args.get('id') or '')
        if not re.fullmatch(r'[a-f0-9]{16}', sid):
            raise ValueError('Unknown suggestion')
        with self.store.connect() as db:
            return {'kept': preparation_state.touched(db, sid)}

    def draft_first(self, suggestion_id, job_id):
        """Whether this run's draft shows before Slack is read: the owner pressed for it themselves and waits."""
        if self.config.get(CONFIG) is False:
            return False
        with self.store.connect() as db:
            return bool(db.execute("SELECT 1 FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id JOIN decisions d ON d.id=p.decision_id "
                                   "WHERE p.suggestion_id=? AND p.job_id=? AND s.early=0 AND d.source IN ('dashboard','telegram')",
                                   (suggestion_id, str(job_id))).fetchone())

    def draft_checks(self):
        """Each shown draft whose check is open, oldest first; one that fails ends, so it never stands in the others' way."""
        with self.store.connect() as db:
            rows = preparation_state.checking(db)
        out = []
        for row in rows:
            try:
                end = self.draft_check(row)
            except Exception as error:  # noqa: BLE001: one check's failure never stops the others or the worker
                LOG.error('draft check error=%s job=%s', type(error).__name__, row['job_id'])
                end = 'failed'
            if end:
                with self.store.connect() as db:
                    preparation_state.end_check(db, row['job_id'], end)  # a change ended it with its own save already
                LOG.info('draft check job=%s end=%s', row['job_id'], end)
            out.append(end or 'checking')
        return out

    def draft_check(self, row):
        """How this check ended, or None while it goes on."""
        from machine.app.handled_check import HELD_GRACE, HOLD_SECONDS
        sid, job_id, key = row['suggestion_id'], row['job_id'], 'job:' + row['job_id']
        shown_at = dt.datetime.fromisoformat(row['held_at']).timestamp()
        with self.store.connect() as db:
            card = db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone()
            prep = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
            if not card or not prep or prep['job_id'] != job_id:
                return 'replaced'
            sent = self.draft_sent(db, sid, row['held_at'])
            if card['status'] not in todo_states.OPEN and not sent or card['handled_hint']:
                return 'over'
            actions = next_actions.actions(card['next_action']) if card['next_action'] else []
            ids = [i for i in json.loads(card['event_ids'] or '[]') if isinstance(i, int)]
            self.__dict__.setdefault('_handled_waits', {}).setdefault(key, shown_at)
            if self.handled_wait(db, key, ids, card['title'], actions):
                return None
            people = self.handled_people(db, ids, card['title'], actions)
            told = self.__dict__.setdefault('_handled_shown', {}).get(key, set())
            found = [x for x in self.handled_since(db, ids, people) if x['id'] not in told]
            found = self.without_linked_replies(db, sid, found) if found else []
        if not found:
            return 'nothing'
        age = dt.datetime.fromisoformat(now()).timestamp() - shown_at
        if self.draft_check_waits():
            return None if age < HOLD_SECONDS + HELD_GRACE else 'unjudged'
        return self.draft_judged(row, card, actions, found, sent)

    def draft_check_waits(self):
        """No turn now: no model, or its usage limit is reached."""
        if getattr(self, 'draft_since_model', None):
            return False
        return not openclaw_model(self.config) or bool(self.background_pause(owner=True, job='draft-check'))

    @staticmethod
    def draft_sent(db, sid, since):
        """The owner sent it, is sending it or picked a time for it since it showed."""
        return bool(db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND created_at>=?", (sid, since)).fetchone()
                    or db.execute("SELECT 1 FROM scheduled_sends WHERE suggestion_id=? AND approved_at>=?", (sid, since)).fetchone())

    def draft_in_hand(self, db, row):
        """The owner edited it, has it open, sent it or decided on it since it showed."""
        sid, since = row['suggestion_id'], row['held_at']
        return bool(self.draft_sent(db, sid, since)
                    or not db.execute('SELECT 1 FROM preparation_runs WHERE job_id=? AND held_end=?', (row['job_id'], preparation_state.SHOWN)).fetchone()
                    or db.execute('SELECT 1 FROM draft_edits WHERE suggestion_id=? AND created_at>=?', (sid, since)).fetchone()
                    or db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND source IN ('dashboard','telegram') AND created_at>=?", (sid, since)).fetchone())

    def draft_judged(self, row, card, actions, found, sent):
        """One turn on what came in, and what it means for the draft."""
        sid = row['suggestion_id']
        drafts = [a for a in actions if a.get('kind') in SENDS and a.get('body')]
        with self.store.connect() as db:
            free = not self.draft_in_hand(db, row)
            said = judged_words.judged(db, [x['id'] for x in found])
        editable = free and len(actions) == 1 and len(drafts) == 1 and not actions[0].get('to_options')
        since = [f"- event {x['id']}: {x['channel']}, {x['at'][:16].replace('T', ' ')} UTC, from {x['who']}"
                 + (', on another channel' if x['where'] == 'elsewhere' else '') + f": {said.get(x['id'], '<<<>>>')}" for x in found]
        model = openclaw_model(self.config)
        voice = self.store.voice_text([SENDS[drafts[0]['kind']]['name'] or 'Email'], VOICE_CHARS) if editable else ''
        text = draft_since.prompt(card['title'], card['body'], [(a.get('label') or a.get('kind'), next_actions.draft_text(a)) for a in actions], since, judged_words.RULE,
                                  editable=editable, voice=voice, plain=bias.plain_writing(model), languages=i18n.prompt_rule())
        try:
            state, reason, event_id, draft = model_reply.ask(self.draft_since_turn, text, lambda reply: draft_since.parse(reply, {x['id'] for x in found}))
        except (help_chat.Unavailable, model_reply.Unreadable) as error:
            LOG.info('draft check: no answer error=%s', type(error).__name__)
            return 'unjudged'
        judged = self.__dict__.setdefault('_handled_judged', {})  # handled_step doesn't read these again
        judged[sid] = max([judged.get(sid, 0)] + [x['id'] for x in found])
        if state == 'stands':
            return 'stands'
        if state == 'done' and not sent and self.store.mark_looks_handled(sid, reason, [event_id], since=row['held_at']):
            return 'looks_done'
        if state == 'changes' and draft and editable:
            try:
                if self.draft_changed(row, card, actions[0], draft, reason):
                    return 'changed'
            except (InHand, OwnerError, ValueError):
                pass  # taken in hand, sent or changed during the turn: it stays as it is
        with self.store.connect() as db:  # what came in, said once; the draft stays as it is
            decision_rows.write(db, LINE + row['job_id'], sid, 'update', reason, 'assistant', now(), who=decision_rows.BY_MODEL, ignore=True)
        return 'told'

    def draft_since_turn(self, text):
        stand_in = getattr(self, 'draft_since_model', None)  # tests and the sandbox
        if stand_in:
            return stand_in(text)
        import model_service
        return model_service.run(self.config, text, timeout=TURN_SECONDS, purpose='draft_check', asked=True)  # part of the Do it they pressed

    def draft_changed(self, row, card, action, draft, reason):
        """The draft rewritten in place, in one transaction with the check that nobody took it in hand, and kept with the run
        as its newest save, so the chat shows it under the earlier one."""
        sid, job_id = row['suggestion_id'], row['job_id']

        def check(db):
            if self.draft_in_hand(db, row):
                raise InHand()

        def then(db, before, after, edit):
            call = {'job_id': job_id, 'call_id': 'draft-check', 'tool': 'assistant_signals'}
            kept = {k: v for k, v in after.items() if k != 'revision'}
            preparation_state.insert_call(db, {**call, 'params': {'action': 'prepare', 'args': {
                'suggestion_id': sid, 'job_id': job_id, 'body': i18n.t('Updated the draft: {}', reason), 'outcome': 'needs_you', 'next_actions': [kept]}}}, now())
            preparation_state.tool_result(db, {**call, 'result': {'status': 'prepared'}}, now())
            preparation_state.end_check(db, job_id, 'changed')
        body = draft_change.restore_name(next_actions.draft_text(action), '', draft)
        done = self.store.revise_draft(sid, action['revision'], 'agent', None, body, by='agent_edit', check=check, then=then)
        return done['status'] == 'revised'


def chat_line(row):
    """The to-do chat's short line about what came in while its draft was in the owner's hands; '' for any other decision."""
    return i18n.t('New since this draft: {}', row['feedback']) if row['id'].startswith(LINE) and row['feedback'] else ''
