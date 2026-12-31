"""Learned skills, the App's part: a domain mixin of App (only machine/main.py composes it; docs/code-map.md).

A run's procedure on prepare (learned_check before the save, learned_saved after it), the skills a run opened and what it
says of them (learned_used, after either save), and the check turn for what runs handed in (learned_step, learned_run),
which writes what it kept as skills of origin 'learned' (skills.Skills.learn). The rules are in machine/skills/learned.py; the
skills table is machine/skills/core.py's."""
import logging
import threading

import json

from machine.help import chat as help_chat
import model_service
from machine.learning import private_apart
from machine.skills import learned as learned_skills
from machine.runs import preparation_state
from machine.skills import reads as skill_reads
from machine import answer_size, cards, model_reply
from machine.app import words_rest
from machine.app.prep_reads import ALREADY_READ
from machine.store.review import REVIEW_PAGE_CHARS
from machine.learning import memory_use
from models import background_model
from machine.learning import team_learnings

LOG = logging.getLogger('personal-assistant')
TESTS_KEPT = 500  # one-call reads' test results kept in memory (skill_reads_replay)
MORE = 'A read with remaining_event_ids matched more than fit: read those with events (its account_ids and event_ids) when they matter.'
NOT_RUN = 'These reads were not run for this to-do (an input it lacks, a read that failed, or too long): make them yourself if you need them.'


class LearnedSkillsApp:
    ACTIONS = {}  # no actions of its own: learned skills show, change and go in the Skills list (machine/skills/core.py)

    def learned_used(self, suggestion_id, job_id, failed=None):
        """A run saved its result or its blocker: the skills it opened go in the log (memory_use: opened), and the learned
        ones of them it says no longer work (failed: skill_failed on its save, a slug or a list) as failed. RETIRE to-dos
        in a row turn one off. Returns the slugs turned off. Never raises: a save is never lost over it."""
        off = []
        try:
            with self.store.connect() as db:
                seen = learned_skills.opened(db, job_id)
                if not seen:
                    return off
                learned = {r['slug']: dict(r) for r in db.execute("SELECT id,slug,updated_at FROM skills WHERE origin='learned' AND status='on'")}
                said = {str(x).strip() for x in (failed if isinstance(failed, list) else [failed]) if x} & set(seen) & set(learned)
                had = {tuple(r) for r in db.execute("SELECT row_id,how FROM memory_use WHERE purpose='run' AND kind='skill' AND run_id=? AND suggestion_id=?", (str(job_id), str(suggestion_id)))}
            rows = [(slug, 'failed' if slug in said else 'opened') for slug in seen]
            memory_use.record(self.store, 'run', [['skill', slug, how, None, 0, 0] for slug, how in rows if (slug, how) not in had],
                              job_id, suggestion_id)
            for slug in said:
                with self.store.connect() as db:
                    n = learned_skills.failed_in_a_row(db, slug, learned[slug]['updated_at'])
                if n >= learned_skills.RETIRE and self.skills.retire(learned[slug]['id'], n):
                    off.append(slug)
        except Exception as error:  # noqa: BLE001 - a result or a blocker is saved whatever happens here
            LOG.error('learned skill use error=%s', type(error).__name__)
        return off

    def learned_check(self, args, outcome, early):
        """Before the save: the run's procedure in its fixed form (ValueError says what to fix), or (None, why it isn't
        kept) for one handed in by a run prepared ahead or one that didn't get its task done."""
        if args.get('procedure') is None:
            return None, None
        item = learned_skills.clean(args['procedure'])
        if early:
            return None, 'not kept: only a run the owner started teaches a skill'
        if (outcome or {}).get('state') not in learned_skills.SUCCESS:
            return None, 'not kept: only a run that got its task done teaches a skill'
        return item, None

    def learned_saved(self, suggestion_id, item, outcome, job_id=None):
        """After the save: the procedure of a run that got its task done, with personal details out, waits for the
        check (learned_drafts). One that ends on a question to the owner isn't there yet. Returns what the run is told,
        or None."""
        if not item or (outcome or {}).get('state') not in learned_skills.SUCCESS:
            return None
        with self.store.connect() as db:
            if str(suggestion_id) in private_apart.apart(db):  # it may say something private: no procedure is made of it
                return None
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (str(suggestion_id),)).fetchone()
            if row and cards.result_ask({**dict(row), 'outcome': outcome}, db):
                return 'not kept: the task still waits for the owner\'s answer; give it again when it is done'
            names = self.learned_names(db, suggestion_id)
            task = learned_skills.scrub_text(row['title'] if row else '', item.get('site') or '', names)
            evidence = preparation_state.input_evidence(db, job_id, suggestion_id)
            learned_skills.keep(db, suggestion_id, task, learned_skills.scrub(item, names), evidence)
        return 'kept: after a check it becomes a skill for later tasks on this site or workflow'

    def learned_names(self, db, suggestion_id):
        return sorted(set(team_learnings.known_names(db, self.config)) | set(learned_skills.people_on(db, suggestion_id)), key=lambda n: -len(n[0]))

    def learned_step(self):
        """Start the check of what runs handed in, when there is some and the budget allows; it runs in its own thread.
        True when started."""
        running = getattr(self, 'learned_thread', None)
        if running and running.is_alive():
            return False
        with self.store.connect() as db:
            if not learned_skills.waiting(db):
                return False
        if self.background_pause(job='learned_skills') or not self.background_spaced():
            return False
        self.background_started()
        self.learned_thread = threading.Thread(target=self.learned_run, daemon=True, name='learned-skills')
        self.learned_thread.start()
        return True

    def learned_run(self, ask=None):
        """One check turn over the oldest drafts: a model turn of its own, no tools, that never saw the runs
        (learned_skills.check_page), then what it kept becomes a skill, unless one of the owner's covers it."""
        ask = ask or getattr(self, 'learned_model', None)  # tests and the sandbox: (page) -> reply
        with self.store.connect() as db:
            drafts = learned_skills.claim(db)
            for d in drafts:
                d['names'] = self.learned_names(db, d['id'])  # who is known now, not when the run handed it in
        if not drafts:
            return {}
        try:
            with self.store.connect() as db:
                page = learned_skills.check_page(learned_skills.with_owners(db, drafts))
            if ask:
                reply = ask(page)
            else:
                model = background_model(self.config)
                reply = model_service.run(self.config, page, '/'.join(model) if model else None, timeout=learned_skills.TIMEOUT, purpose='learned_skills')
        except help_chat.Unavailable as error:
            with self.store.connect() as db:
                for d in drafts:
                    learned_skills.back(db, d, spent=model_reply.tried(error))  # no model there: no try spent
            return {'error': 'unavailable'}
        except Exception as error:  # noqa: BLE001 - an unreadable turn is a try without an answer
            LOG.info('learned skills check error=%s', type(error).__name__)
            reply = None
        written, mine, waiting, dropped = [], 0, 0, 0
        for d in drafts:
            kept, unanswered, _ = learned_skills.conclude([d], reply, d['names'])
            with self.store.connect() as db:
                if unanswered:
                    waiting += 1
                    learned_skills.back(db, d)
                    continue
                replaces, covered = learned_skills.place(db, kept[0]) if kept else (None, False)
                if not kept or covered:  # nothing left of it, or one of the owner's own skills covers it: theirs is never changed
                    dropped, mine = dropped + (not kept), mine + bool(covered)
                    learned_skills.take(db, d)
                    continue
            saved = None
            try:  # written and gone from what waits in one transaction: a restart between the two can't write it twice
                saved = self.skills.learn(*learned_skills.as_skill(kept[0]), replaces=replaces, task=d['id'], evidence=d.get('evidence'),
                                          once=lambda db, d=d: learned_skills.take(db, d))
            except Exception as error:  # noqa: BLE001 - one that doesn't fit a skill's shape is left out
                LOG.info('learned skill not written error=%s', type(error).__name__)
            if saved:
                written.append(saved)
                continue
            with self.store.connect() as db:
                learned_skills.take(db, d)
        LOG.info('learned skills check written=%s dropped=%s mine=%s waiting=%s', len(written), dropped, mine, waiting)
        return {'written': written, 'dropped': dropped, 'mine': mine, 'waiting': waiting}

    # -- one-call reads (machine/skills/reads.py), behind skill_reads (off)
    def skill_reads_on(self):
        return (getattr(self, 'config', None) or {}).get('skill_reads') is True

    def skill_reads_of(self, slug):
        """A skill's reads that passed their tests and aren't retired: [{read, limit}]."""
        with self.store.connect() as db:
            runs = skill_reads.history(db, slug)
            named = lambda word: db.execute("SELECT 1 FROM graph_nodes WHERE kind IN ('person','org') AND ' '||lower(name)||' ' LIKE ? LIMIT 1",
                                            ('% ' + word + ' %',)).fetchone() is not None  # a word of a name the Graph knows
            reads = skill_reads.ready(runs, self.skill_reads_replay, named)
        return reads if reads and skill_reads.misses_in_a_row(runs, reads) < skill_reads.RETIRE else []

    def skill_reads_replay(self, args):
        """A test's read made again as a run makes it, marking nothing: the event ids it finds. Kept for this service's
        life (at most TESTS_KEPT), so a prompt doesn't run every test again."""
        kept = self.__dict__.setdefault('_skill_reads_tests', {})
        key = json.dumps(args, sort_keys=True)
        if key not in kept:
            if len(kept) >= TESTS_KEPT:
                kept.clear()
            kept[key] = [v['id'] for v in self.events_action('events', dict(args)).get('events') or ()]
        return kept[key]

    def skill_reads_lines(self):
        """For a to-do's run: the skills on whose reads are ready (skill_reads.PROMPT), or ''."""
        if not self.skill_reads_on():
            return ''
        with self.store.connect() as db:
            rows = db.execute("SELECT slug,name FROM skills WHERE status='on' ORDER BY name COLLATE NOCASE").fetchall()
        lines = [f"- {r['slug']}: {r['name']}" for r in rows if self.skill_reads_of(r['slug'])]
        return skill_reads.PROMPT.format(lines='\n'.join(lines)) if lines else ''

    def skill_reads_action(self, args):
        """events with skill_reads:<slug> in a to-do's run: that skill's reads, filled in from the run's own to-do and
        made through the same events path and gates as its own call, in one result; or why not, and it reads as usual."""
        slug, job = str(args.get('skill_reads') or '').strip(), args.get('_prep_run')
        if not job:
            raise ValueError("skill_reads is for a to-do's own run")
        fallback = lambda why: {'skill_reads': slug, 'events': [], 'note': skill_reads.FALLBACK.format(why=why)}
        if not self.skill_reads_on():
            return fallback('they are off on this Machine')
        with self.store.connect() as db:
            run = db.execute('SELECT suggestion_id FROM preparation_runs WHERE job_id=?', (str(job),)).fetchone()
            on = db.execute("SELECT 1 FROM skills WHERE slug=? AND status='on'", (slug,)).fetchone()
            inputs = skill_reads.inputs_of(db, run['suggestion_id']) if run else {}
        reads = self.skill_reads_of(slug) if run and on else []
        if not reads:
            return fallback('this skill has none ready')
        done, views, left, size, rest = [], {}, [], 0, []
        for r in reads:
            filled = skill_reads.fill(r['read'], inputs, r['limit'])
            if not filled:  # its input isn't on this to-do
                left.append(skill_reads.describe(r['read']))
                continue
            try:
                got = self.events_action('events', {**filled, '_prep_run': job})
            except (OSError, ValueError):
                left.append(skill_reads.describe(r['read']))
                continue
            new = [v for v in got.get('events') or () if v['id'] not in views]
            also = {k: got[k] for k in ('also_match', 'some_words') if got.get(k)}
            if size + answer_size.size([new, also]) > answer_size.room(REVIEW_PAGE_CHARS):  # too long: not shown, so not read
                self.run_reads.unmark(job, new)
                left.append(skill_reads.describe(r['read']))
                continue
            size += answer_size.size([new, also])
            views.update((v['id'], v) for v in new)
            rest.append((len(done), also, got))
            done.append({'read': skill_reads.describe(r['read']), 'event_ids': [v['id'] for v in got.get('events') or ()],
                         **({'already_read': got['already_read']} if got.get('already_read') else {}),
                         # more matched than one page holds: the rest, never dropped (event_page's continuation)
                         **({'remaining_event_ids': got['remaining_event_ids'], 'account_ids': filled['account_ids']} if got.get('remaining_event_ids') else {})})
        named = set(views)  # what matched but isn't shown: each once, and none that another read shows
        for n, also, got in rest:
            for key, lines in also.items():
                lines = [x for x in lines if words_rest.id_of(x) not in named]
                named |= {words_rest.id_of(x) for x in lines}
                done[n] |= {key: lines, key + '_note': got[key + '_note']} if lines else {}
        if not done:
            return fallback('none of its reads fit this to-do')
        memory_use.record(self.store, 'run', [['skill', slug, 'ran', None, size, 0]], job, run['suggestion_id'])
        note = skill_reads.NOTE + (' ' + ALREADY_READ if any('already_read' in d for d in done) else '') + \
            (' ' + MORE if any('remaining_event_ids' in d for d in done) else '')
        return {'skill_reads': slug, 'note': note,
                'reads': done, 'events': list(views.values()), **({'not_run': left, 'not_run_note': NOT_RUN} if left else {})}
