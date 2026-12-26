"""Which language a draft of a to-do's run is in, told to the run by name (2026-12): notes that describe someone's English emails
made small models answer a Dutch one in English, whatever the rules far above said. The language is that of the to-do's own
messages, told for sure (machine/search/languages.py) or not named at all.

The owner's rule goes first: when their notes set a language ("always write in English"), nothing is named and the notes speak for
themselves. That is asked of the small model (machine/prompts/draft_language.py), a few notes at a time and once for each: what it said is
kept (milestones, KEPT: hashes and yes or no, never a text), also over a restart. A start waits SECONDS for it at most and names nothing
without a clear no to all of them; answers that come later are kept for the next one. The log has counts, never a text."""
import concurrent.futures
import hashlib
import itertools
import json
import threading

import model_service
from machine.config import LOG
from machine.prompts.draft_language import draft_language_answer, draft_language_prompt
from machine.search import languages
from machine.store.first_look import note_draft_language
from models import small_model

SECONDS = 3  # a start waits for it, the first time after the notes changed
TRIES = 2    # asked at once: either yes counts, as a rule that is missed is worse than a language not named
CALIBRATED = ('gpt-6-luna',)  # evals/regeneration/draft_language_calibrate.py
TOGETHER = 8  # rules for drafts in one question; a note on a channel goes alone: between rules it is taken for one
AT_ONCE = 6
ANSWER_SECONDS = 20  # for one answer: a start is long gone by then, the next one has it
KEPT = 'draft-language'  # milestones: {hash of the question and its model: whether those notes set a language}
ASKING = threading.Lock()  # around what is asked and answered (languages_said, languages_asked)


class DraftLanguageApp:
    ACTIONS = {}  # no actions: a run's start asks it (preparation.py)

    def to_do_messages(self, suggestion_id):
        """The messages a to-do came from, newest first: {'body', 'who' (the addresses on it)}. Never logged or stored."""
        with self.store.connect() as db:
            rows = db.execute("SELECT body,metadata FROM events WHERE deleted=0 AND kind!='calendar.event' AND id IN (SELECT value FROM json_each("
                              '(SELECT event_ids FROM suggestions WHERE id=?))) ORDER BY occurred_at DESC LIMIT 20', (suggestion_id,)).fetchall()
        return [{'body': r['body'], 'who': ' '.join(str(json.loads(r['metadata'] or '{}').get(k) or '') for k in ('from', 'to', 'cc', 'reply-to')).lower()} for r in rows]

    def draft_language(self, suggestion_id):
        """'English' when a draft of this to-do is to be in it; None when that can't be told, or the owner's notes set one."""
        try:
            theirs = languages.told_newest(m['body'] for m in self.to_do_messages(suggestion_id))
            return theirs if theirs and self.notes_set_language() is False else None
        except Exception as error:  # noqa: BLE001 - the run starts without it
            LOG.error('draft language error=%s', type(error).__name__)
            return None

    def notes_set_language(self):
        """Whether the notes on how the owner writes, or their rules for drafts, say which language to write in; None when nobody could tell."""
        with self.store.connect() as db:
            notes = [f"{v['channel']}: {v['text']}" for v in self.store.voices(db)]
            rules = [r[0] for r in db.execute("SELECT text FROM facts WHERE kind='draft' AND removed_at IS NULL ORDER BY id")]
        groups = ['\n'.join(some) for some in (*((note,) for note in notes), *itertools.batched(rules, TOGETHER))]
        if not groups:
            return False
        model = small_model(self.config)
        if not model or model[0].rpartition('/')[2] not in CALIBRATED:
            return None
        texts = {hashlib.sha256(f'{model[0]}\n{draft_language_prompt(text)}'.encode()).hexdigest()[:32]: text for text in groups}
        kept = self.languages_kept() | self.languages_told()
        new = {key: text for key, text in texts.items() if key not in kept}
        if new:
            waiting = self.ask_notes(new, model)
            threading.Thread(target=self.keep_languages, args=(waiting, set(texts)), name='draft-language-kept', daemon=True).start()
            concurrent.futures.wait(waiting, SECONDS)
            kept |= self.languages_told()
            LOG.info('draft language groups=%d asked=%d known=%d rules=%d', len(texts), len(new), sum(k in kept for k in texts), sum(kept.get(k) is True for k in texts))
        found = [kept.get(key) for key in texts]
        return True if True in found else None if None in found else False

    def languages_kept(self):
        with self.store.connect() as db:
            row = db.execute('SELECT detail FROM milestones WHERE name=?', (KEPT,)).fetchone()
        return json.loads(row[0] or '{}') if row else {}

    def languages_told(self):
        """What the answers so far settle: a yes, or as many clear noes as TRIES."""
        with ASKING:
            said = self.__dict__.setdefault('languages_said', {})
            return {key: True in answers for key, answers in said.items() if True in answers or answers.count(False) >= TRIES}

    def keep_languages(self, waiting, keys):
        """Written down once the last answer is in, off the start: a start never waits for the write lock. keys: the notes there are now."""
        concurrent.futures.wait(waiting)
        try:
            kept = {key: value for key, value in (self.languages_kept() | self.languages_told()).items() if key in keys}
            with self.store.connect() as db:
                note_draft_language(db, KEPT, kept)
        except Exception as error:  # noqa: BLE001 - asked again after a restart
            LOG.info('draft language not kept error=%s', type(error).__name__)

    def ask_notes(self, groups, model):
        """The answers under way for these notes, each asked until it has TRIES of them and never twice at the same time."""
        def ask(key, text):
            answer = None
            try:
                answer = draft_language_answer(model_service.run(self.config, draft_language_prompt(text), model[0], model[1], timeout=ANSWER_SECONDS, purpose='draft_language', work='do_it'))
            except Exception as error:  # noqa: BLE001 - no answer: nothing is named
                LOG.info('draft language error=%s', type(error).__name__)
            with ASKING:
                if answer is not None:
                    self.languages_said.setdefault(key, []).append(answer)

        with ASKING:
            said, asked = self.__dict__.setdefault('languages_said', {}), self.__dict__.setdefault('languages_asked', {})
            pool = concurrent.futures.ThreadPoolExecutor(AT_ONCE, thread_name_prefix='draft-language')
            for key, text in groups.items():
                under_way = [f for f in asked.get(key, ()) if not f.done()]
                missing = TRIES - len(under_way) - len(said.get(key, ()))
                asked[key] = under_way + [pool.submit(ask, key, text) for _ in range(missing)]
            pool.shutdown(wait=False)
            return [f for key in groups for f in asked[key]]
