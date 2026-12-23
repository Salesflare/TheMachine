"""A run's result that says a file or list was made while nothing is there to open (2026-12): sent back to the run, once.

Facts first, from the save and the run's own steps: it ends the work, in words alone (no step, link or question), and no
run of this to-do did anything but read and save. Most such results are right (an answer, three ideas), so the small
model is asked one yes or no (machine/prompts/words_only.py) about those only. At most one question and one send-back a
run, kept with the run (preparation_runs.words_asked) so a restart asks nothing again. No small model, one the prompt is
not measured on, no answer in SECONDS or an unclear one: the result is saved as it is. The log has counts, never a text."""
import json
import re
import threading

import model_service
import preparation_state
from machine.config import LOG
from machine.prompts.words_only import words_only_answer, words_only_prompt
from models import small_model
from timeutil import now

SECONDS = 3  # the run waits for its save meanwhile
CALIBRATED = ('gpt-6-luna',)  # evals/regeneration/words_only_calibrate.py: no right result sent back
READS = {'read', 'ls', 'find', 'grep', 'tool_search', 'skills_search', 'skills_read'}
SIGNAL_READS = {'status', 'events', 'preparation_history', 'related', 'graph', 'read_around', 'prepare'}
LINK = re.compile(r'\]\(|https?://|(?:^|[\s(`"])(?:~|\.{1,2})?/[\w.-]+/', re.M)
# Arguments of a save that are work of their own: the text may speak of what they do
WORK_ARGS = ('rename', 'routine_change', 'method', 'procedure', 'done_when', 'finish_state', 'send_now', 'do_now')
SEND_BACK = ('This result says something was made, but this to-do has no file, link or draft, and the text does not hold it: the owner '
             'would find nothing. Make it now and link it, or write it out in body. If it can\'t be made, say so plainly with '
             "outcome:'needs_you'. If the text already is the whole result, save it again as it is.")


def worked(db, suggestion_id):
    """Whether any run of this to-do did more than read and save."""
    for tool, params in db.execute('SELECT c.tool,c.params FROM preparation_calls c JOIN preparation_runs r USING(job_id) WHERE r.suggestion_id=?',
                                   (suggestion_id,)):
        if tool == 'assistant_signals':
            try:
                action = preparation_state.call_action(json.loads(params))
            except (TypeError, ValueError):
                action = None
            if action not in SIGNAL_READS:
                return True
        elif tool not in READS:
            return True
    return False


def in_words(args, outcome, actions):
    """The save's own facts: it ends the work with a text and nothing else."""
    needs = str((outcome or {}).get('needs') or '').strip()
    text = '\n'.join(str(args.get(k) or '') for k in ('body', 'reply'))
    return bool((outcome or {}).get('state') in ('done', 'needs_you') and not actions and not needs.endswith('?')
                and not any(args.get(k) for k in WORK_ARGS) and not LINK.search(text + '\n' + needs))


class WordsOnlyApp:
    ACTIONS = {}  # no actions: a save asks it (card_actions.py)

    def words_only(self, args, outcome, actions, turn):
        """What the run is told when its result speaks of something that isn't there; None to save it."""
        sid, job = args['suggestion_id'], args.get('job_id')
        if not job or not in_words(args, outcome, actions):
            return None
        with self.store.connect() as db:
            if worked(db, sid):
                return None
            card = db.execute('SELECT title,body FROM suggestions WHERE id=?', (sid,)).fetchone()
            model = small_model(self.config)
            asks = bool(model and model[0].rpartition('/')[2] in CALIBRATED)
            if asks:  # claimed before the question: never a second one for this run
                asks = db.execute('UPDATE preparation_runs SET words_asked=? WHERE job_id=? AND words_asked IS NULL', (now(), job)).rowcount == 1
        text = '\n'.join(str(x) for x in (args.get('body'), args.get('reply'), outcome.get('needs') and 'Needs: ' + outcome['needs']) if x)
        todo = '\n'.join([card['title'], card['body'] or ''] + (['Then they said: ' + turn['feedback']] if turn else []))
        back = asks and self.words_only_ask(words_only_prompt(todo, text), model)
        LOG.info('words only check flagged=1 asked=%d sent_back=%d', asks, back)
        return SEND_BACK if back else None

    def words_only_ask(self, prompt, model):
        """The small model's yes, within SECONDS whatever way the turn goes; False for anything else."""
        said = []

        def ask():
            try:
                said.append(model_service.run(self.config, prompt, model[0], model[1], timeout=SECONDS, purpose='words_only', work='do_it'))
            except Exception as error:  # noqa: BLE001 - no answer: the result is saved as it is
                LOG.info('words only check error=%s', type(error).__name__)
        thread = threading.Thread(target=ask, name='words-only', daemon=True)
        thread.start()
        thread.join(SECONDS)
        return bool(said) and words_only_answer(said[0])
