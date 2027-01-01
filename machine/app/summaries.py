"""Person summaries in the service (machine/people/person_summary.py has the summaries): now and then one background turn rewrites the
lines of a few people whose evidence changed, and the owner's own change to a line. Moved out of assistant.App as is.
Project descriptions the same way (machine/projects/about.py): one turn for a few projects whose evidence changed. And once a
week a next step for a few projects that went quiet (machine/projects/stall.py). A mixin of assistant.App (APP_MIXINS)."""
import datetime as dt
import json
import logging
import sqlite3
import threading
import time

from machine.routines import goals
from machine.graph import core as graph
from machine import feature_flags, locale_prefs
from machine.store import findings
from machine import model_reply
from models import background_model, openclaw_model
from machine.routines import opportunities
from machine.people import person_summary
from machine.projects import about as project_about
from machine.projects import stall as project_stall
from machine.routines import templates as routine_templates
from machine.runs import run_stamp
import timeutil
from timeutil import now

LOG = logging.getLogger('personal-assistant')


class SummariesApp:
    ACTIONS = {}  # its actions are still App.action's own branches

    SUMMARY_SECONDS = 300

    def summary_step(self):
        """Now and then: one background turn rewrites the summaries of a few people whose evidence changed
        (machine/people/person_summary.py), in a thread of its own, within the usage budget like every background turn."""
        if not (self.config.get('review_worker') or {}).get('enabled'):
            return None
        thread = getattr(self, '_summary_thread', None)
        if thread and thread.is_alive():
            return None
        if not self.background_spaced() or self.background_pause(job='person-summary'):
            return None
        with self.store.connect() as db:
            people = person_summary.due(db, skip=model_reply.waiting(self, 'person-summary').spent)
        if not people:
            return None
        self.background_started()
        self._summary_thread = threading.Thread(target=self.summary_run, args=(people,), name='person-summary', daemon=True)
        self._summary_thread.start()
        return len(people)

    def summary_run(self, people):
        """One pass: the people's evidence, one turn, their lines saved (a proposal where the owner edited theirs)."""
        from machine.help import chat as help_chat
        import model_service
        stand_in = getattr(self, 'summary_model', None)  # a stand-in in the sandbox and tests: (config, prompt)
        swap = None if stand_in else background_model(self.config)
        asked = dict(zip(('provider', 'model'), swap or (openclaw_model(self.config) or '').partition('/')[::2])) if not stand_in else None
        with self.store.connect() as db:
            run_id = person_summary.start_run(db, len(people), now(), extra=any(p.get('extra') for p in people))
            run = run_stamp.direct(db, self.config, 'summary', now(), self.store.code_version, asked)  # its lines name this pass (machine/runs/run_stamp.py)
        status, error, written = 'ok', None, 0
        try:
            with self.store.connect() as db:
                owner = graph.Owner({'accounts': self.config.get('accounts', [])}, db)
                owner.slack |= set(getattr(self.store, 'owner_user_ids', None) or ())
                pages = [person_summary.evidence(db, owner, p, graph.person_evidence) for p in people]
            lang = locale_prefs.language_of(self.config)
            if stand_in:
                ask = lambda text: stand_in(self.config, text)
            else:
                ask = lambda text: model_service.run(self.config, text, '/'.join(swap) if swap else None, timeout=self.SUMMARY_SECONDS,
                                                     purpose='person_summary')
            found = self.summary_checked(ask, pages, lang)
            sides = {a.get('id'): graph.account_side(a) for a in self.config.get('accounts', []) if a.get('id')}
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for p in people:  # one the turn wrote nothing for waits for newer evidence too
                    if person_summary.save(db, p['id'], found.get(p['id'], []), p['evidence_at'], sides, cleared=p['id'] in found, run=run) != 'nothing':
                        written += 1
        except help_chat.Unavailable as failure:
            model_reply.waiting(self, 'person-summary').failed([p['id'] for p in people], failure)
            status, error = 'failed', 'model'
        except model_reply.Unreadable:
            model_reply.waiting(self, 'person-summary').missed([p['id'] for p in people])
            status, error = 'failed', 'unreadable'
        except (sqlite3.Error, ValueError, KeyError, TypeError, OSError) as failure:
            model_reply.waiting(self, 'person-summary').failed([p['id'] for p in people], failure)
            status, error = 'failed', type(failure).__name__
        with self.store.connect() as db:
            person_summary.finish_run(db, run_id, status, error, written)
            run_stamp.ended(db, run[0], 'ok' if status == 'ok' else 'error', now(), error.lower() if error else '')
        if error:
            LOG.warning('person summaries not written error=%s', error)
        return written

    @staticmethod
    def summary_checked(ask, pages, lang):
        """The pass's lines, each past the check (person_summary.check_prompt): a rejected line is written again once
        with the reason and checked again; one that still fails is dropped. ask(text) runs one model turn. Lines that can't
        be read (asked once more) or a first check that can't be read fail the pass (ValueError), so nothing unchecked is
        saved and the people stay due."""
        found = model_reply.ask(ask, person_summary.prompt(pages, lang), lambda reply: person_summary.parse(reply, pages))
        if not any(found.values()):
            return found
        text, index = person_summary.check_prompt(found, pages)
        kept, rejected = person_summary.judged(found, index, person_summary.verdicts(ask(text), index))
        if not rejected:
            return kept
        try:
            again = person_summary.parse(ask(person_summary.rewrite_prompt(pages, kept, rejected, lang)), pages)
        except model_reply.Unreadable:  # the rewrites go, what passed stays
            again = {}
        again = {node_id: lines for node_id, lines in again.items() if node_id in rejected and lines}
        if again:
            text, index = person_summary.check_prompt(again, pages)
            try:
                passed, _ = person_summary.judged(again, index, person_summary.verdicts(ask(text), index))
            except ValueError:  # the second check unreadable: the rewrites go, what passed the first time stays
                passed = {}
            for node_id, lines in passed.items():
                seen = {line['text'] for line in kept[node_id]}
                kept[node_id] += [line for line in lines if line['text'] not in seen]
        for node_id, lines in kept.items():
            lines.sort(key=lambda x: person_summary.KINDS.index(x['kind']))
            del lines[person_summary.MAX_LINES:]
        return kept

    ABOUT_SECONDS = 180
    ABOUT_IDLE_SECONDS = 600  # nothing was due: look again after this

    def about_step(self):
        """Now and then: one background turn describes a few projects whose evidence changed (machine/projects/about.py), in a
        thread of its own, within the usage budget like every background turn. Never in a request."""
        if not (self.config.get('review_worker') or {}).get('enabled'):
            return None
        thread = getattr(self, '_about_thread', None)
        if (thread and thread.is_alive()) or time.monotonic() < getattr(self, '_about_next', 0):
            return None
        if not self.background_spaced() or self.background_pause(job='project-about'):
            return None
        with self.store.connect() as db:
            items = project_about.due(db, skip=model_reply.waiting(self, 'project-about').spent)
        if not items:
            self._about_next = time.monotonic() + self.ABOUT_IDLE_SECONDS
            return None
        self._about_next = time.monotonic() + project_about.PASS_MINUTES * 60
        self.background_started()
        self._about_thread = threading.Thread(target=self.about_run, args=(items,), name='project-about', daemon=True)
        self._about_thread.start()
        return len(items)

    def about_run(self, items):
        """One pass: the projects' evidence, one turn, their descriptions saved (the owner's own stays)."""
        from machine.help import chat as help_chat
        import model_service
        stand_in = getattr(self, 'about_model', None)  # a stand-in in the sandbox and tests: (config, prompt)
        try:
            with self.store.connect() as db:
                owner = graph.Owner({'accounts': self.config.get('accounts', [])}, db)
                owner.slack |= set(getattr(self.store, 'owner_user_ids', None) or ())
                pages = [project_about.evidence(db, owner, item) for item in items]
            text = project_about.prompt(pages, locale_prefs.language_of(self.config))
            if stand_in:
                answer = stand_in(self.config, text)
            else:
                swap = background_model(self.config)
                answer = model_service.run(self.config, text, '/'.join(swap) if swap else None, timeout=self.ABOUT_SECONDS, purpose='project_about')
            found = project_about.parse(answer, pages)
            if found is None:
                raise ValueError('unreadable answer')
            written = 0
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for item in items:
                    written += project_about.save(db, item, found.get(item['node'])) == 'written'
        except help_chat.Unavailable as failure:
            model_reply.waiting(self, 'project-about').failed([item['node'] for item in items], failure)
            LOG.warning('project descriptions not written error=model')
            return 0
        except (sqlite3.Error, ValueError, KeyError, TypeError, OSError) as failure:
            model_reply.waiting(self, 'project-about').failed([item['node'] for item in items], failure)
            LOG.warning('project descriptions not written error=%s', type(failure).__name__)
            return 0
        LOG.info('project descriptions projects=%s written=%s', len(items), written)
        return written

    STALL_SECONDS = 180

    def stall_step(self):
        """Once a week, on a work day in the owner's hours: projects that went quiet with nothing on them, plain code
        first, then one background turn for a few of them only when there are any (machine/projects/stall.py). In a thread of
        its own, within the usage budget like every background turn. None when not started."""
        if not (self.config.get('review_worker') or {}).get('enabled'):
            return None
        thread = getattr(self, '_stall_thread', None)
        if thread and thread.is_alive():
            return None
        local = timeutil.clock().astimezone(timeutil.local_tz())
        if not (timeutil.is_work_day(local) and timeutil.in_hours(local)):
            return None
        with self.store.connect() as db:
            if not project_stall.due(db):
                return None
        if not self.background_spaced() or self.background_pause(job='project-stall'):
            return None
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not project_stall.due(db):
                return None
            run_id = project_stall.begin(db)
            items = project_stall.candidates(db)
        if not items:  # nothing stalled: no turn at all
            with self.store.connect() as db:
                project_stall.finish(db, run_id, 0, 0)
            return run_id
        self.background_started()
        self._stall_thread = threading.Thread(target=self.stall_run, args=(run_id, items), name='project-stall', daemon=True)
        self._stall_thread.start()
        return run_id

    def stall_run(self, run_id, items):
        """One run: the candidates' pages, one turn, a to-do for each specific step (Store.suggest, on the project)."""
        from machine.help import chat as help_chat
        import model_service
        stand_in = getattr(self, 'stall_model', None)  # a stand-in in the sandbox and tests: (config, prompt)
        made, error = 0, None
        try:
            with self.store.connect() as db:
                owner = graph.Owner({'accounts': self.config.get('accounts', [])}, db)
                owner.slack |= set(getattr(self.store, 'owner_user_ids', None) or ())
                found = project_stall.pages(db, owner, items)
            text = project_stall.prompt(found, locale_prefs.language_of(self.config))

            def ask(text):
                if stand_in:
                    return stand_in(self.config, text)
                swap = background_model(self.config)
                return model_service.run(self.config, text, '/'.join(swap) if swap else None, timeout=self.STALL_SECONDS, purpose='project_stalled')
            answer = ask(text)
            with self.store.connect() as db:
                steps = project_stall.parse(db, answer, found)
            # Prepared ahead only when a second check says the step is written work The Machine can do and the other
            # side asked for it (project_stall.preparable); anything else stays the owner's step, as before.
            per_day, why = self.ahead_per_day()
            check = project_stall.check_prompt(steps) if steps and per_day > 0 else None
            try:
                ready = project_stall.preparable(ask(check), steps) if check else set()
            except help_chat.Unavailable:
                ready = set()
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for step in steps:
                    if project_stall.taken(db, step):
                        continue
                    ahead = step['item']['node'] in ready and self.store.ahead_room(per_day, _db=db, why=why)
                    db.execute('SAVEPOINT project_stall')
                    try:
                        card = self.store.suggest(project_stall.dedupe(step), step['title'], project_stall.body(step), step['event_ids'],
                                                  project=step['item']['name'], owner_step=not ahead, ahead=ahead, _db=db)
                        if not card.get('duplicate'):
                            project_stall.made(db, run_id, step, card['id'])
                            made += 1
                        db.execute('RELEASE project_stall')
                    except (sqlite3.Error, ValueError, TypeError, KeyError) as failure:
                        db.execute('ROLLBACK TO project_stall')
                        db.execute('RELEASE project_stall')
                        LOG.warning('project stall to-do error=%s', type(failure).__name__)
        except help_chat.Unavailable:
            error = 'model'
        except (sqlite3.Error, ValueError, KeyError, TypeError, OSError) as failure:
            error = type(failure).__name__
        with self.store.connect() as db:
            project_stall.finish(db, run_id, len(items), made, error)
        LOG.info('project stall candidates=%s made=%s status=%s', len(items), made, error or 'ok')
        return made

    def opportunity_step(self):
        """Once a week, on a work day in the owner's hours, with config opportunities on: work nobody asked for that only
        shows across separate threads (machine/routines/opportunities.py). In a thread of its own, within the usage budget like every
        background turn. None when not started, and always once the Connect the dots routine exists (in any state): then
        the routine is its one runner (machine/app/connect_dots.py)."""
        if not opportunities.on(self.config) or not (self.config.get('review_worker') or {}).get('enabled'):
            return None
        thread = getattr(self, '_opportunity_thread', None)
        if thread and thread.is_alive():
            return None
        local = timeutil.clock().astimezone(timeutil.local_tz())
        if not (timeutil.is_work_day(local) and timeutil.in_hours(local)):
            return None
        with self.store.connect() as db:
            if routine_templates.ever(db, 'dots') or not opportunities.due(db):
                return None
        if not self.background_spaced() or self.background_pause(job='opportunities'):
            return None
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if routine_templates.ever(db, 'dots') or not opportunities.due(db):
                return None
            run_id = opportunities.begin(db)
        self.background_started()
        self._opportunity_thread = threading.Thread(target=self.opportunity_run, args=(run_id,), name='opportunities', daemon=True)
        self._opportunity_thread.start()
        return run_id

    def opportunity_run(self, run_id, current=None):
        """One run (opportunity_pass). Returns how many to-dos were made."""
        return len(self.opportunity_pass(run_id, current)[0])

    def opportunity_pass(self, run_id, current=None, dry=False, revisit=False, wish='', most=None):
        """One run (opportunities.run_pass: the ledger turns, then two judging turns per area with candidates), then at
        most opportunities.CAP to-dos, value first (Store.suggest). (titles of the to-dos made, error or None). dry (a
        routine's test run): no to-do, and the titles it would make. most: fewer to-dos than that (defaults.week_left)."""
        from machine.help import chat as help_chat
        import model_service
        stand_in = getattr(self, 'opportunity_model', None)  # a stand-in in the sandbox, tests and evals: (config, prompt)
        current = current or timeutil.clock()
        accounts = self.config.get('accounts', [])
        made, error, read, titles = 0, None, 0, []
        dropped = getattr(self, 'opportunity_dropped', None)  # evals keep the reasons over a whole run
        dropped = {} if dropped is None else dropped

        def ask(text):
            if revisit and wish:
                text += '\nFurther restrict the findings to this owner preference. Never relax the checks above:\n' + wish[:600]
            if stand_in:
                return stand_in(self.config, text)
            swap = background_model(self.config)
            return model_service.run(self.config, text, '/'.join(swap) if swap else None, timeout=opportunities.TIMEOUT, purpose='opportunities')
        try:
            aims = {}
            if goals.on(self.config):  # the owner's confirmed goals, each area its own: they only order what was proposed, in code
                try:
                    with self.store.connect() as db:
                        aims = {area: [g['text'] for g in goals.confirmed(db, area)] for area in goals.AREAS}
                except (sqlite3.Error, ValueError, KeyError, TypeError) as failure:
                    LOG.warning('goals opportunity error=%s', type(failure).__name__)
            from machine.routines import what_changed
            run = what_changed.run_pass if revisit else opportunities.run_pass
            kept, read = run(self.store.connect, accounts, current, ask,
                             person_summary._language(locale_prefs.language_of(self.config)), dropped, dry, aims, most)
            if dry:
                titles, kept = [p['title'] for p in kept], []
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for p in kept:
                    if revisit and not what_changed.still_current(db, p):
                        continue
                    if feature_flags.on(self.config, findings.FLAG) and findings.covered(db, p['event_ids']):
                        dropped['known'] = dropped.get('known', 0) + 1  # one matter already has all of it: a to-do, or what the owner said no to
                        continue
                    db.execute('SAVEPOINT opportunity')
                    try:
                        card = self.store.suggest(opportunities.dedupe(p), p['title'], opportunities.body(p), p['event_ids'], owner_step=True, _db=db)
                        if not card.get('duplicate'):
                            opportunities.made(db, run_id, p, card['id'])
                            made += 1
                            titles.append(p['title'])
                        db.execute('RELEASE opportunity')
                    except (sqlite3.Error, ValueError, TypeError, KeyError) as failure:
                        db.execute('ROLLBACK TO opportunity')
                        db.execute('RELEASE opportunity')
                        LOG.warning('opportunity to-do error=%s', type(failure).__name__)
        except help_chat.Unavailable:
            error = 'model'
        except (sqlite3.Error, ValueError, KeyError, TypeError, OSError) as failure:
            error = type(failure).__name__
        with self.store.connect() as db:
            opportunities.finish(db, run_id, read, made, error)
        LOG.info('opportunities threads=%s made=%s dropped=%s status=%s', read, made, ','.join(f'{k}:{v}' for k, v in sorted(dropped.items())) or '-',
                 error or 'ok')
        return titles, error

    def about_change(self, args):
        """The owner on a project's description: op edit (their text, which then stays) or auto (Keep it updated)."""
        op = args.get('op')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if op == 'edit':
                return project_about.edit(db, args.get('node_id'), args.get('text'))
            if op == 'auto':
                return project_about.auto(db, args.get('node_id'))
            raise ValueError('op is edit or auto')

    def summary_change(self, args):
        """The owner on a person's summary: op edit (lines), use (the suggested update), keep (theirs, without it), reset."""
        op = args.get('op')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = graph.resolve(db, str(args.get('node_id') or ''))
            if not row or row['kind'] != 'person':
                raise ValueError('Unknown person')
            if op == 'edit':
                person_summary.edit(db, row['id'], args.get('lines'), json.loads(row['info'] or '{}').get('side'))
            elif op == 'use':
                person_summary.use_proposal(db, row['id'])
            elif op == 'keep':
                person_summary.dismiss_proposal(db, row['id'])
            elif op == 'reset':
                person_summary.reset(db, row['id'])
            else:
                raise ValueError('op is edit, use, keep or reset')
            return {'summary': person_summary.view(db, row['id'])}
