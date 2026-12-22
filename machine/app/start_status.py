"""What a to-do's run asked for first, in the message that starts it: assistant_signals status for its to-do, and
preparation_history (the calls of its earlier runs). Most runs spent their first turns on those two calls, and every
turn sends the whole session again. Read from the database, no model call.

- The owner's own words (latest_feedback and their decisions) stand by themselves: they authorize the run. All else, the
  question an answer was given to included, goes in <untrusted>, as data.
- The history counts as read (preparation_state.tool_intent asks for that before anything is changed) only once the
  start that holds it was admitted, and only when it went whole. A longer one, or one with no room, is read as before."""
import json
import logging
import sqlite3

import ai_access
import preparation_state
from machine.app import message_reads
from machine.app.prep_reads import history_once
from machine.text import encoded

LOG = logging.getLogger('personal-assistant')
STATUS_CHARS, HISTORY_CHARS = 8000, 8000  # longer than this, the run reads it itself
OWNER_SOURCES = ('telegram', 'dashboard')  # the owner's verified words (PREPARATION.md)

STATUS = ('This to-do as it is now: what assistant_signals status {suggestion_id} returns, so status is read already. Call it '
          'again only when something may have changed since.')
NO_HISTORY = 'preparation_history is read already too: there are no earlier calls on this to-do.'
HISTORY = ('Earlier calls on this to-do, all of them: what preparation_history offset 0 returns, so it is read already and '
           'you can go on. ')


def status_text(found):
    """The status block for card_status' reply, '' when there is nothing to show or it is too long."""
    card = dict(found.get('suggestion') or {})
    if not card:
        return ''
    card.pop('preparation_status', None)  # starting: this run itself
    said = dict(card.pop('latest_feedback', None) or {})
    asked = said.pop('asked', None)
    decisions = found.get('decisions') or []
    owner = [d for d in decisions if d.get('source') in OWNER_SOURCES]
    data = {**found, 'suggestion': card, 'decisions': [d for d in decisions if d not in owner],
            **({'asked': asked} if asked else {})}
    text = ('\n\n' + STATUS + '\nlatest_feedback, the owner\'s own words: ' + (encoded(said) if said else 'none')
            + (' (it answers `asked` below)' if asked else '')
            + ('\nThe owner\'s decisions on it, newest first: ' + encoded(owner) if owner else '')
            + '\nThe rest. ' + message_reads.UNTRUSTED + '\n' + ai_access.untrusted(encoded(data), 'messages'))
    return text if len(text) <= STATUS_CHARS else ''


def history_text(found):
    if found['next_offset'] is not None or len(found['history']) > HISTORY_CHARS:
        return ''
    if found['history'] in ('', '[]'):
        return '\n\n' + NO_HISTORY
    return ('\n\n' + HISTORY + found['instruction'] + ' ' + message_reads.UNTRUSTED + '\n'
            + ai_access.untrusted(found['history'], 'messages'))


class StartStatusApp:
    ACTIONS = {}

    def start_status(self, job):
        return status_text(self.agent_status(job['suggestion_id']))

    def start_history(self, job):
        with self.store.connect() as db:
            return history_text(preparation_state.history(db, job['job_id'], mark=False))

    def start_history_read(self, job_id):
        """The start that held the history went: it is read, as if the run had asked for it."""
        try:
            self.history_page(job_id, {})
        except (sqlite3.Error, ValueError) as error:  # the run reads it itself then
            LOG.error('start history error=%s', type(error).__name__)

    def history_page(self, job_id, args):
        with self.store.connect() as db:
            found = preparation_state.history(db, job_id, args.get('offset', 0), args.get('call_ref'))
            if found['history'] not in ('', '[]'):
                sid = db.execute('SELECT suggestion_id FROM preparation_runs WHERE job_id=?', (job_id,)).fetchone()[0]
                evidence = preparation_state.input_evidence(db, job_id, sid, history=True)
                preparation_state.record_reads(db, job_id, json.loads(evidence) if evidence is not None else None)
        return history_once(self.run_reads, job_id, args, found)  # a page read before in this run: a short note
