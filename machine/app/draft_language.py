"""Which language a draft of a to-do's run is in, told to the run by name (2026-12): notes that describe someone's English emails
made small models answer a Dutch one in English, whatever the rules far above said. The language is that of the to-do's own
messages, told for sure (machine/search/languages.py) or not named at all.

The owner's rule goes first: when their notes set a language ("always write in English"), nothing is named and the notes speak for
themselves. That is asked of the small model (machine/prompts/draft_language.py), a few notes at a time and once for each: what it said is
kept (milestones, KEPT: hashes and yes or no, never a text), also over a restart. A start waits SECONDS for it at most and names nothing
without a clear no to all of them; answers that come later are kept for the next one. The log has counts, never a text."""
import concurrent.futures
import contextlib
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
    ACTIONS = {}  # no actions: a run's start asks it, and the preparation worker once the notes changed (preparation.py)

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
        model = small_model(self.config) if notes or rules else None
        if model and model[0].rpartition('/')[2] not in CALIBRATED:
            model = None
        key = lambda text: hashlib.sha256(f'{model and model[0]}\n{draft_language_prompt(text)}'.encode()).hexdigest()[:32]  # noqa: E731
        kept = self.languages_kept() | self.languages_told()
        single = {key(text) for text in notes + rules}
        still = [text for text in rules if kept.get(key(text)) is not False]  # a rule that got its no isn't asked again when another one changes
        groups = {key('\n'.join(some)): some for some in (*((note,) for note in notes), *itertools.batched(still, TOGETHER))}
        stale = set(kept) - single - set(groups)
        if (notes or rules) and not model:
            return None
        new = {k: some for k, some in groups.items() if k not in kept}
        waiting = self.ask_notes(new, {k: [key(text) for text in some] for k, some in new.items()}, model) if new else []
        if new or stale:
            threading.Thread(target=self.keep_languages, args=(waiting, single | set(groups)), name='draft-language-kept', daemon=True).start()
        if new:
            concurrent.futures.wait(waiting, SECONDS)
            kept |= self.languages_told()
            LOG.info('draft language groups=%d asked=%d rules=%d', len(groups), len(new), sum(kept.get(k) is True for k in groups))
        found = [True if kept.get(k) else False if all(kept.get(key(text)) is False for text in some) else None for k, some in groups.items()]
        return True if True in found else None if None in found else False

    def languages_step(self):
        """Once the notes on how the owner writes, or their rules for drafts, changed: they are asked about now, so that the next Do it finds the
        answer. An answer is kept by the words it was asked about, so an old one never stands for changed notes: a start that comes before
        the new one waits for it, as always. Not while they are still being changed, nor while background work waits."""
        with self.store.connect() as db:
            notes = [[v['channel'], v['text']] for v in self.store.voices(db)]
            notes += [r[0] for r in db.execute("SELECT text FROM facts WHERE kind='draft' AND removed_at IS NULL ORDER BY id")]
        stamp = hashlib.sha256(json.dumps(notes).encode()).hexdigest()
        before, self._languages_seen = self.__dict__.get('_languages_seen'), stamp
        if stamp != before or stamp == self.__dict__.get('_languages_done') or self.background_pause():
            return
        self._languages_done = stamp
        threading.Thread(target=self.languages_ahead, name='draft-language-ahead', daemon=True).start()

    def languages_ahead(self):
        try:
            self.notes_set_language()
        except Exception as error:  # noqa: BLE001 - the next start asks itself
            LOG.info('draft language not ready error=%s', type(error).__name__)

    def languages_kept(self, db=None):
        with contextlib.nullcontext(db) if db else self.store.connect() as db:
            row = db.execute('SELECT detail FROM milestones WHERE name=?', (KEPT,)).fetchone()
        return json.loads(row[0] or '{}') if row else {}

    def languages_told(self):
        """What the answers so far settle: a yes for the notes asked together, or a no for each of them after as many clear noes as TRIES."""
        with ASKING:
            told = {}
            for key, (each, answers) in self.__dict__.setdefault('languages_said', {}).items():
                if True in answers:
                    told[key] = True
                elif answers.count(False) >= TRIES:
                    told |= dict.fromkeys(each, False)
            return told

    def keep_languages(self, waiting, keys):
        """Written down once the last answer is in, off the start: a start never waits for the write lock. keys: the notes there are now;
        what was said about others goes."""
        concurrent.futures.wait(waiting)
        try:
            with ASKING:
                for key in [k for k in self.languages_said if k not in keys]:
                    del self.languages_said[key]
            told = self.languages_told()
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                note_draft_language(db, KEPT, {key: value for key, value in (self.languages_kept(db) | told).items() if key in keys})
        except Exception as error:  # noqa: BLE001 - asked again after a restart
            LOG.info('draft language not kept error=%s', type(error).__name__)

    def ask_notes(self, groups, each, model):
        """The answers under way for these groups of notes (each: the keys of the notes in one), a group asked until it has TRIES of them and never twice at the same time."""
        def ask(key, text):
            answer = None
            try:
                answer = draft_language_answer(model_service.run(self.config, draft_language_prompt(text), model[0], model[1], timeout=ANSWER_SECONDS, purpose='draft_language', work='do_it'))
            except Exception as error:  # noqa: BLE001 - no answer: nothing is named
                LOG.info('draft language error=%s', type(error).__name__)
            with ASKING:
                if answer is not None:
                    self.languages_said.setdefault(key, (each[key], []))[1].append(answer)

        with ASKING:
            said, asked = self.__dict__.setdefault('languages_said', {}), self.__dict__.setdefault('languages_asked', {})
            pool = concurrent.futures.ThreadPoolExecutor(AT_ONCE, thread_name_prefix='draft-language')
            for key, some in groups.items():
                under_way = [f for f in asked.get(key, ()) if not f.done()]
                missing = TRIES - len(under_way) - len(said.get(key, ((), ()))[1])
                asked[key] = under_way + [pool.submit(ask, key, '\n'.join(some)) for _ in range(missing)]
            pool.shutdown(wait=False)
            return [f for key in groups for f in asked[key]]
