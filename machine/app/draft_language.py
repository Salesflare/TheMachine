"""Which language a draft of a to-do's run is in, told to the run by name (2026-12): notes that describe someone's English emails
made small models answer a Dutch one in English, whatever the rules far above said. The language is that of the to-do's own
messages, told for sure (machine/search/languages.py) or not named at all.

The owner's rule goes first: when their notes set a language ("always write in English"), nothing is named and the notes speak for
themselves. That is asked of the small model (machine/prompts/draft_language.py), a few notes at a time and once for each, kept in memory.
Without a clear no to all of them in SECONDS nothing is named either. The log has counts, never a text."""
import concurrent.futures
import hashlib
import itertools
import json

import model_service
from machine.config import LOG
from machine.prompts.draft_language import draft_language_answer, draft_language_prompt
from machine.search import languages
from models import small_model

SECONDS = 3  # a start waits for it, the first time after the notes changed
TRIES = 2    # asked at once: either yes counts, as a rule that is missed is worse than a language not named
CALIBRATED = ('gpt-6-luna',)  # evals/regeneration/draft_language_calibrate.py
TOGETHER = 8  # rules for drafts in one question; a note on a channel goes alone: between rules it is taken for one
AT_ONCE = 6


class DraftLanguageApp:
    ACTIONS = {}  # no actions: a run's start asks it (preparation.py)

    def to_do_messages(self, suggestion_id):
        """The messages a to-do came from, newest first: {'body', 'who' (the addresses on it)}. Never logged or stored."""
        with self.store.connect() as db:
            rows = db.execute("SELECT body,metadata FROM events WHERE deleted=0 AND kind!='calendar.event' AND id IN (SELECT value FROM json_each("
                              '(SELECT event_ids FROM suggestions WHERE id=?))) ORDER BY occurred_at DESC LIMIT 20', (suggestion_id,)).fetchall()
        return [{'body': r['body'], 'who': ' '.join(str(json.loads(r['metadata'] or '{}').get(k) or '') for k in ('from', 'to', 'cc', 'reply-to')).lower()} for r in rows]

    def owner_writes(self, suggestion_id):
        """The language the owner writes to the assistant in on this to-do ('Dutch'), by the newest of their last messages there that tells; else None."""
        with self.store.connect() as db:
            rows = db.execute("SELECT feedback FROM decisions WHERE suggestion_id=? AND choice='other' AND source IN ('telegram','dashboard') AND feedback!='' "
                              'ORDER BY created_at DESC,rowid DESC LIMIT 3', (suggestion_id,)).fetchall()
        return next(filter(None, (languages.written(r[0]) for r in rows)), None)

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
        kept = self.__dict__.setdefault('languages_set', {})
        keys = {hashlib.sha256(text.encode()).hexdigest(): text for text in groups}
        new = {key: text for key, text in keys.items() if key not in kept}
        model = small_model(self.config) if new else None
        if model and model[0].rpartition('/')[2] in CALIBRATED:
            said = self.ask_notes(new, model)
            for key, answers in said.items():  # one without a clear answer is asked again at the next start
                if True in answers or answers.count(False) == TRIES:
                    kept[key] = True in answers
            LOG.info('draft language groups=%d asked=%d rules=%d', len(keys), len(new), sum(kept.get(k) is True for k in keys))
        for key in [k for k in kept if k not in keys]:
            kept.pop(key, None)
        found = [kept.get(key) for key in keys]
        return True if True in found else None if None in found else False

    def ask_notes(self, groups, model):
        """{key: what it said each time}, within SECONDS in all."""
        said = {key: [] for key in groups}

        def ask(key, text):
            try:
                said[key].append(draft_language_answer(model_service.run(self.config, draft_language_prompt(text), model[0], model[1], timeout=SECONDS, purpose='draft_language', work='do_it')))
            except Exception as error:  # noqa: BLE001 - no answer: nothing is named
                LOG.info('draft language error=%s', type(error).__name__)
        pool = concurrent.futures.ThreadPoolExecutor(AT_ONCE, thread_name_prefix='draft-language')
        concurrent.futures.wait([pool.submit(ask, *group) for group in groups.items() for _ in range(TRIES)], SECONDS)
        pool.shutdown(wait=False, cancel_futures=True)
        return {key: list(answers) for key, answers in said.items()}
