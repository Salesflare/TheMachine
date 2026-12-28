"""The owner's profile actions (App.action): finding their roles, the profile run with its status, evidence and save,
and the Find my skills turn's report. Moved out of assistant.App's action as is. A mixin of assistant.App
(APP_MIXINS)."""
import datetime as dt
import json
import re
import sqlite3
import time
import uuid

from machine.fleet import learnings as fleet_learnings
from machine.learning import loop as learning_loop
from machine import owner_name
from machine.app import start_message
from machine.app.workers import BACKGROUND_GAP_SECONDS
from machine.config import LOG, WORKSPACE
from machine.prompts.profile import (import_prompt, orgs_prompt, profile_prompt, PROFILE_ROOM, roles_prompt,
                                     share_history_prompt, skills_find_prompt, voices_prompt)
from machine.prompts.review import roles_backlog_prompt
from machine.store.profile import PROFILE_SESSION_PREFIX, SHARE_HISTORY_BATCH, SHARE_HISTORY_PAGE
from machine.store.review import REVIEW_TERMINAL, ROLE_BACKLOG
from machine.learning import team_learnings
from timeutil import local_tz, now
from machine.owner_error import OwnerError
import timeutil
from machine import journal_scrub
from machine.runs import preparation_state

SKILLS_SESSION_PREFIX = 'agent:main:assistant-review-skills-'  # the Find my skills turn: the browser, read-only, and its report


PROFILE_SECONDS = 900
WAITS = ('profile', 'voices', 'skills')  # what goes again by itself after the AI couldn't (profile_waits); the others come round on their own


# The first profile on an install without the interactive installer (hosted): tries, and the wait between them.
FIRST_PROFILE_TRIES, FIRST_PROFILE_RETRY_SECONDS = 3, 6 * 3600

# The roles run for who no review asked about (roles_backlog_step): at most every ROLES_BACKLOG_HOURS, after one that
# came back full (ROLE_BACKLOG) after ROLES_BACKLOG_SOON_HOURS. Until ROLES_BACKLOG_LATE_HOURS it waits for a background
# gap twice as long as other background work needs, so that work goes first; then it takes the next one.
ROLES_BACKLOG_HOURS, ROLES_BACKLOG_SOON_HOURS, ROLES_BACKLOG_LATE_HOURS = 6, 1, 12
ROLES_BACKLOG_CHECK_SECONDS = 3600  # how often it looks again when there was nobody to ask
ROLES_BACKLOG_RETRY_SECONDS = 600   # and after its turn could not start (the Gateway away or busy)
REVIEW_SOON_SECONDS = 120  # a review due this soon goes before a roles run's start, poll or stop
PROFILE_PROBE_SECONDS = 120  # a roles run this old is past the Gateway's queue (REVIEW_PROBE_SECONDS)


# What I've learned, Your profile: the lines of USER.md's profile section (onboarding.render_profile), the owner's own
# lines under its heading too: "- Title: value" on top, the items under What matters and Leave alone. Sounds like and
# Per channel stay out (How you write shows the voices). Each row keeps its exact line, which an edit looks for, and
# its label as USER.md says it (a catalog key: the page shows it in the owner's language).
PROFILE_LINES = ('Role', 'Languages', 'Tone', 'Greeting', 'Sign-off', 'Habits')
PROFILE_ITEMS = ('What matters', 'Leave alone')


def _profile_section(text):
    import onboarding
    return re.search(r'^' + re.escape(onboarding.PROFILE_HEADING) + r'\n(.*?)(?=^## |\Z)', text or '', re.M | re.S)


def profile_lines(text):
    """[{label, text, line}] of the profile section in USER.md, in its order; [] without one."""
    found, out, under = _profile_section(text), [], ''
    for line in (found[1] if found else '').split('\n'):
        if line.startswith('### '):
            under = line[4:].strip() if line[4:].strip() in PROFILE_ITEMS else None  # None: a list not shown (Per channel)
            continue
        item = re.fullmatch(r'- (.*\S)\s*', line)
        if not item or under is None:
            continue
        if under:
            out.append({'label': under, 'text': item[1], 'line': line})
        elif (pair := re.fullmatch(r'([A-Za-z-]+): *(.*\S)', item[1])) and pair[1] in PROFILE_LINES:
            out.append({'label': pair[1], 'text': pair[2], 'line': line})
    return out


def edit_profile_line(text, line, new=None):
    """USER.md with one line of its profile section (as profile_lines gave it) changed to new, or removed when new
    is None; a list left empty loses its heading. Every other byte stays. None when the line is no longer there
    (the owner changed the file since): nothing is overwritten."""
    item = next((i for i in profile_lines(text) if i['line'] == line), None)
    if not item:
        return None
    found = _profile_section(text)
    lines = found[1].split('\n')
    at = lines.index(line)
    if new is not None:
        lines[at] = f'- {item["label"]}: {new}' if item['label'] in PROFILE_LINES else f'- {new}'
        return text[:found.start(1)] + '\n'.join(lines) + text[found.end(1):]
    del lines[at]
    # a ### heading with no item left goes, and so does the blank line that set it apart
    section = '\n'.join(lines)
    kept = '\n'.join(b for b in re.split(r'\n(?=### )', section) if not b.startswith('### ') or re.search(r'^- ', b, re.M))
    tail = section[len(section.rstrip('\n')):]
    return text[:found.start(1)] + re.sub(r'\n{3,}', '\n\n', kept.rstrip('\n') + tail) + text[found.end(1):]


class ProfileApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'roles_start': 'roles_start_action', 'profile_start': 'profile_start_action',
               'profile_status': 'profile_status_action', 'profile_evidence': 'profile_evidence_action',
               'save_profile': 'save_profile_action', 'skills_found': 'skills_found_action',
               'profile_line_edit': 'profile_line_action', 'profile_line_remove': 'profile_line_action'}

    def profile_lines_view(self):
        """What I've learned's profile rows: the lines of USER.md's profile section (profile_lines), [] without one. The
        owner's own: only their dashboard's status has it, nothing shares it."""
        try:
            return profile_lines(self.user_md().read_text(encoding='utf-8'))
        except (OSError, ValueError):
            return []

    def profile_line_action(self, name, args, owner_dashboard=False):
        """The owner edits or removes one line of their profile in USER.md, from What I've learned. Only that line
        changes, found by its exact text: when the file no longer has it (they edited it since), nothing is written."""
        import onboarding
        if not owner_dashboard:
            raise OwnerError('Only the owner can edit what was learned, on the dashboard')
        line, text = args.get('line'), None
        if not isinstance(line, str) or not line:
            raise ValueError('line is required')
        if name == 'profile_line_edit':
            text = ' '.join(str(args.get('text') or '').split())
            if not text:
                raise OwnerError('Write something, or remove it.')
            text = text[:250]
        path = self.user_md()
        try:
            before = path.read_text(encoding='utf-8')
        except OSError:
            before = ''
        changed = edit_profile_line(before, line, text)
        if changed is None:
            raise OwnerError('USER.md changed since. Reload to see it.')
        if path.read_text(encoding='utf-8') != before:  # changed while this one was made: theirs stays
            raise OwnerError('USER.md changed since. Reload to see it.')
        workspace = path.parent
        self.store.note_notes_files(workspace, self.config)  # the version this edit replaces (machine/runs/note_history.py)
        onboarding.write_private(path, changed)
        self.store.note_notes_files(workspace, self.config, 'owner')  # and theirs
        LOG.info('profile line %s', 'edited' if text else 'removed')
        return {'profile': self.profile_lines_view()}

    def roles_start_action(self, name, args, owner_dashboard=False):
        return self.store.roles_start(bool(args.get('again')))

    def profile_start_action(self, name, args, owner_dashboard=False):
        room = args.get('room')
        return self.store.profile_start(args.get('again') is True, room if isinstance(room, int) and not isinstance(room, bool) else None)

    def profile_status_action(self, name, args, owner_dashboard=False):
        return self.store.profile_status(args['run_id'])

    def profile_evidence_action(self, name, args, owner_dashboard=False):
        return self.store.profile_evidence(args.get('page', 1), args.get('_profile_session'))

    def save_profile_action(self, name, args, owner_dashboard=False):
        return self.store.save_profile(args.get('profile'), args.get('_profile_session'))

    def skills_found_action(self, name, args, owner_dashboard=False):
        # the Find my skills turn's report; its run is the one bound to its own session
        session = str(args.get('_skills_session') or '')
        if not session.startswith(SKILLS_SESSION_PREFIX):
            raise OwnerError('Only the Find my skills turn reports skills')
        return self.skills_found({**args, 'run': session[len(SKILLS_SESSION_PREFIX):]})

    def profile_waits(self, db, run, receipt):
        """A turn the AI didn't do (a usage limit, a sign-in that ended, a service that is away) waits in its place and goes again, under
        a new id: with room again or once the AI answers, or a minute later and five times at most. Those that come round by themselves don't. True when it does."""
        rests = receipt.get('error') == 'usage_limited' or bool(self.plan_waits()) or self.ai_away(db)
        if run['kind'] not in WAITS or run['draft'] or not rests and receipt.get('reason') not in preparation_state.PROVIDER_REASONS:
            return False
        db.execute("UPDATE profile_runs SET run_id=?,status='starting',attempts=CASE WHEN ? THEN 0 ELSE attempts END,started_at=?,updated_at=? WHERE run_id=? AND draft IS NULL",
                   (uuid.uuid4().hex, rests, now(), now(), run['run_id']))
        return True

    def profile_step(self, runner=None):
        """Start and follow the one profile turn `assistant profile` asked for (reviews may be off)."""
        runner = runner or self.preparation_gateway
        self.roles_backlog_yield(runner)
        with self.store.connect() as db:
            # A roles run is started by roles_backlog_step only; one left in 'starting' (the service stopped as it went
            # out) is never started late, and frees whoever it asked about
            stale = (dt.datetime.fromisoformat(now()) - dt.timedelta(minutes=2)).isoformat()
            db.execute("UPDATE profile_runs SET status='error',error='not_started',finished_at=?,updated_at=? "
                       "WHERE kind='roles_backlog' AND status='starting' AND updated_at<?", (now(), now(), stale))
            # The one being followed first, then what the owner asked for, then The Machine's own
            run = db.execute("SELECT * FROM profile_runs WHERE status IN ('starting','running') AND NOT (kind='roles_backlog' AND status='starting') "
                             "ORDER BY status='running' DESC,coalesce(auto,0),started_at LIMIT 1").fetchone()
            ready = run and run['status'] == 'starting' and (not run['auto'] or self.store.first_magic_done(db))
        if not run or (run['kind'] == 'roles_backlog' and self.review_comes_first()):
            return None  # a roles run's poll waits while a review runs or is due: it never holds the review worker
        run, stamp = dict(run), dt.datetime.fromisoformat(now())
        if run['status'] == 'starting':
            # One usage check before every background turn (model_budget); The Machine's own turns (profile, voices, roles,
            # organizations) wait for the first card and a briefing that is due, and start one per BACKGROUND_GAP_SECONDS; other background work waits
            # behind them (background_spaced). A usage limit holds all.
            if self.background_pause(owner=not run['auto'], job='profile:' + run['run_id']) or self.ai_away() or (run['auto'] and not (ready and self.background_gap() and not self.briefing_waits())):
                return None
        age = (stamp - dt.datetime.fromisoformat(run['started_at'])).total_seconds()
        if run['status'] == 'starting' and run['attempts'] and run['updated_at'] > (stamp - dt.timedelta(minutes=1)).isoformat():
            return None
        if run['status'] == 'starting' and run['attempts'] >= 5:
            with self.store.connect() as db:
                db.execute("UPDATE profile_runs SET status='error',error='openclaw_unavailable',finished_at=?,updated_at=? WHERE run_id=?", (now(), now(), run['run_id']))
            if run.get('kind') == 'skills':
                self.skills_find_done(run, 'error')
            return 'error'
        # A turn's time runs from when it first went out (started_at, set then), never from when it was queued: The
        # Machine's own turns wait for the first look and for each other, and one that waited longer than a turn may take
        # was stopped before it ever ran (a first look's profile, roles and voices, all three).
        unsent = run['status'] == 'starting' and not run['attempts']
        action = 'start' if unsent else 'stop' if age > PROFILE_SECONDS + 300 else 'start' if run['status'] == 'starting' else 'status'
        skills_run = run.get('kind') == 'skills'
        request = {'kind': 'skills' if skills_run else 'profile', 'job_id': run['run_id'], 'action': action}
        if action == 'status' and run.get('kind') == 'roles_backlog' and age >= PROFILE_PROBE_SECONDS:
            # past the Gateway's queue: the runner also checks it is still in its session, so one a Gateway restart
            # ended is lost now, not after PROFILE_SECONDS and the stop
            request['probe'] = True
        accounts = None
        if action == 'start' and skills_run:
            started = self.skills_find_begin(run)
            if started is None:
                return None  # the browser is busy with another task: try again on the next step
            if started is False:
                return 'ok'  # nothing to read: every account asked for is signed out
            accounts = started
        if action == 'start':
            first = self.store.profile_evidence(1, PROFILE_SESSION_PREFIX + run['run_id']) if not skills_run else None
            request['message'] = (skills_find_prompt(run['run_id'], {**json.loads(run['evidence']), 'items': accounts['items']}, self.config) if skills_run else
                                  roles_prompt(run['run_id'], first['pages']) if run.get('kind') == 'roles' else
                                  roles_backlog_prompt(run['run_id'], first['roles']) if run.get('kind') == 'roles_backlog' else
                                  import_prompt(run['run_id']) if run.get('kind') == 'import' else
                                  orgs_prompt(run['run_id'], first['pages']) if run.get('kind') == 'orgs' else
                                  share_history_prompt(run['run_id'], first['pages'], self.share_groups()) if run.get('kind') == 'share' else
                                  voices_prompt(run['run_id'], first['counts'], first['pages']) if run.get('kind') == 'voices' else
                                  team_learnings.prompt(run['run_id'], json.loads(run['evidence'])) if run.get('kind') == 'learnings' else
                                  learning_loop.prompt(run['run_id'], json.loads(run.get('evidence') or '{}')) if run.get('kind') == 'tune' else
                                  fleet_learnings.prompt(run['run_id']) if run.get('kind') == 'fleet_learn' else
                                  team_learnings.vote_prompt(run['run_id'], json.loads(run['evidence'])) if run.get('kind') == 'team_votes' else
                                  profile_prompt(run['run_id'], first['counts'], run.get('room') or PROFILE_ROOM))
            with self.store.connect() as db:
                sent = now()
                db.execute('UPDATE profile_runs SET attempts=attempts+1,started_at=CASE WHEN attempts=0 THEN ? ELSE started_at END,updated_at=? WHERE run_id=?',
                           (sent, sent, run['run_id']))
        receipt = runner(request)
        result = receipt.get('status', 'unavailable')
        # These turns end with exactly NO_REPLY as told: on a CLI runtime (Claude Code) OpenClaw fails that silent ending
        # as an empty response after the turn's work ran (silent_end, preparation-run.mjs). It ended as asked; what it
        # saved decides, as for a review (review_step), so a roles turn that named people is not an error.
        if result == 'error' and receipt.get('silent_end'):
            result = 'ok'
        with self.store.connect() as db:
            if result == 'admitted':
                if run['auto']:
                    self.background_started()
                db.execute("UPDATE profile_runs SET status='running',error=NULL,updated_at=? WHERE run_id=?", (now(), run['run_id']))
            elif result == 'error' and self.profile_waits(db, run, receipt):
                pass
            elif result == 'lost' and action == 'stop' and run['status'] == 'starting' and run['kind'] in WAITS and not run['draft']:
                # Held here longer than a turn may take (the AI was away for hours) and nothing runs under its id: it goes now, as a new one
                db.execute("UPDATE profile_runs SET run_id=?,started_at=?,updated_at=? WHERE run_id=? AND draft IS NULL",
                           (uuid.uuid4().hex, now(), (stamp - dt.timedelta(minutes=2)).isoformat(), run['run_id']))
            elif result in REVIEW_TERMINAL or (action == 'stop' and age > PROFILE_SECONDS + 900):
                draft = db.execute('SELECT draft FROM profile_runs WHERE run_id=?', (run['run_id'],)).fetchone()[0]
                if run.get('kind') in ('roles', 'roles_backlog', 'orgs'):  # done is done: a person left without one was unclear
                    draft = draft or (result == 'ok')
                status = 'ok' if draft else 'error'
                error = None if draft else 'no_draft' if result == 'ok' else receipt['error'] if receipt.get('error') in start_message.REFUSED else result
                db.execute('UPDATE profile_runs SET status=?,error=?,finished_at=?,updated_at=? WHERE run_id=?', (status, error, now(), now(), run['run_id']))
                if run.get('kind') == 'skills':
                    self.skills_find_done(run, status)
        if run.get('kind') == 'learnings':  # asks the owner only once the run is ok
            with self.store.connect() as db:
                batch = team_learnings.finish(db, run['run_id'])
            if batch:
                LOG.info('learnings ready')
                self.learnings_auto_send()  # sent at once when the owner chose Send automatically
        if run.get('kind') == 'tune':  # applies only once the run is ok; each change can be undone
            changed = self.store.apply_tune(run['run_id'])
            if changed:
                LOG.info('learning pass changes=%s', changed)
        if run.get('kind') == 'fleet_learn' and getattr(self, 'fleet', None):  # kept only once the run is ok, each one checked
            with self.store.connect() as db:
                kept = fleet_learnings.finish(db, run['run_id'], team_learnings.known_names(db, self.config), log=self.fleet.log)
            if kept:
                LOG.info('team learnings kept=%s', len(kept))
        if run.get('kind') == 'team_votes':  # sends only the votes, once the run is ok
            self.team_votes_send(run['run_id'])
        if run.get('kind') == 'voices':  # applies only once the run is ok
            written = self.store.apply_voice_study(run['run_id'])
            if written:
                LOG.info('voice study channels=%s', written)
        if run.get('auto') and run.get('kind') == 'profile':  # saves only once the run is ok
            self.first_profile_save(run['run_id'])
        return result

    def owner_full_name(self):
        """The owner's name as what greets them says it (machine/owner_name.py). The database is asked only when neither
        the config nor USER.md gives one."""
        name = owner_name.full_name(self.config)
        if owner_name.first_name(name):
            return name
        try:
            with self.store.connect() as db:
                return owner_name.full_name(self.config, db)
        except sqlite3.Error:
            return name

    def owner_first_names(self):
        """The owner's first name, as the config and USER.md give it ("- Name: …", "# USER.md - About …"): for
        Learning's older why lines that name them (learning_loop.to_you)."""
        return sorted({owner_name.first_name(n) for n in (self.config.get('owner_name'), *owner_name.noted(self.config))} - {''})

    def learning_changes_shown(self, changes):
        """Learning, Changes: an older why line that names the owner reads "You corrected …" (the stored one stays)."""
        names = self.owner_first_names()
        return [{**c, 'why': learning_loop.to_you(c.get('why'), names)} for c in changes]

    def owner_role(self):
        """The Role line of USER.md ('' when there is none): only for Help's guess at how technical the owner is."""
        try:
            found = re.search(r'(?m)^- Role: *(.+)$', self.user_md().read_text(encoding='utf-8'))
        except (OSError, ValueError):
            return ''
        return found[1].strip()[:200] if found else ''

    def user_md(self):
        import onboarding
        return onboarding.user_md_path(self.config.get('openclaw_workspace') or WORKSPACE)

    @staticmethod
    def user_md_says_how(path):
        """OpenClaw's own USER.md template has no Tone line either, yet says nothing about the owner."""
        import onboarding
        return not onboarding.user_md_is_template(path) and onboarding.says_how_you_write(path)

    def first_profile_step(self, current=None):
        """Installs set up without the interactive installer (hosted Machines) never ran `assistant profile`, so reviews
        and drafts knew neither who the owner is nor how they write. Once reviews are on and USER.md still says nothing
        about how they write, one profile turn starts by itself (and names the closest people after it). Tried a few
        times at most; `first_profile: false` in the config turns it off."""
        import onboarding
        if not (self.config.get('review_worker') or {}).get('enabled') or self.config.get('first_profile') is False:
            return None
        current = current or dt.datetime.fromisoformat(now())
        if getattr(self, '_first_profile_wait', None) and self._first_profile_wait > current:
            return None
        path = self.user_md()
        if self.user_md_says_how(path):
            return None
        with self.store.connect() as db:
            runs = db.execute("SELECT status,auto,finished_at FROM profile_runs WHERE kind='profile' ORDER BY started_at").fetchall()
        if (any(not r['auto'] or r['status'] in ('starting', 'running', 'ok') for r in runs) or len(runs) >= FIRST_PROFILE_TRIES
                or (runs and (runs[-1]['finished_at'] or '') > (current - dt.timedelta(seconds=FIRST_PROFILE_RETRY_SECONDS)).isoformat())):
            return None  # the owner ran their own, one is running or done, or tried enough
        try:
            text = path.read_text() if path.exists() else onboarding.starter_user_md(self.config)
        except OSError:
            return None
        if onboarding.user_md_is_template(path):
            text = text.rstrip() + '\n\n' + onboarding.starter_user_md(self.config)
        try:
            return self.store.profile_start(room=max(onboarding.profile_room(text), 0), auto=True)
        except ValueError:  # too few of the owner's own messages yet: look again later
            self._first_profile_wait = current + dt.timedelta(seconds=FIRST_PROFILE_RETRY_SECONDS)
            return None

    def share_history_step(self):
        """The Shared Graph's history pass, when reviews are on: Work client threads from before (as far back as the
        Machine has mail) go through the same review labels, a batch per turn, one turn at a time, until none is left.
        Stops after three turns in a row that judged nothing."""
        if not (self.config.get('review_worker') or {}).get('enabled') or not getattr(self, 'fleet', None):
            return None
        with self.store.connect() as db:
            if db.execute("SELECT 1 FROM profile_runs WHERE status IN ('starting','running') LIMIT 1").fetchone():
                return None  # one turn at a time
            runs = db.execute("SELECT status,error,finished_at FROM profile_runs WHERE kind='share' ORDER BY started_at DESC LIMIT 3").fetchall()
        if len(runs) == 3 and all(r['status'] == 'error' for r in runs):
            return None
        if runs and runs[0]['finished_at'] and runs[0]['finished_at'] > (dt.datetime.fromisoformat(now()) - dt.timedelta(minutes=10)).isoformat():
            return None
        threads = self.fleet.graph_unjudged(SHARE_HISTORY_BATCH)
        if not threads:
            return None
        run_id, started = uuid.uuid4().hex, now()
        with self.store.connect() as db:
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto) VALUES(?,'starting',?,?,?,'share',1)",
                       (run_id, started, started, journal_scrub.dumps(db, {'threads': threads, 'page_size': SHARE_HISTORY_PAGE})))
        return {'run_id': run_id, 'threads': len(threads)}

    def orgs_backfill_step(self):
        """Once per install, when reviews are on: one organizations turn over the people already in the graph, from
        the signals already stored. Later people get theirs from reviews. Retried when OpenClaw couldn't start it."""
        if not (self.config.get('review_worker') or {}).get('enabled'):
            return None
        with self.store.connect() as db:
            if db.execute("SELECT 1 FROM profile_runs WHERE status IN ('starting','running') LIMIT 1").fetchone():
                return None  # one turn at a time: the owner's own profile or roles first
            runs = db.execute("SELECT status,error FROM profile_runs WHERE kind='orgs'").fetchall()
            if not db.execute("SELECT 1 FROM graph_state").fetchone():
                return None  # no graph yet
        if any(r['status'] == 'ok' or r['error'] != 'openclaw_unavailable' for r in runs) or len(runs) >= 3:
            return None
        return self.store.orgs_start(auto=True)

    def roles_backlog_step(self, runner=None):
        """A few times a day, when reviews are on: one roles turn (kind roles_backlog, followed by profile_step) for who
        no review asked about (Store.role_backlog_text): the strongest people with no role yet, organizations, roles that
        may be out of date and where people work. A review asks only about people on open cards (role_text), so its roles
        part no longer keeps it from going as batched calls. Lowest priority: only once the first look is done, with no
        other profile turn queued, starting or running (the review worker looks after its other background turns), when
        background work may go (background_pause) and in a background gap other background work left free
        (ROLES_BACKLOG_LATE_HOURS). Started here, so its row never waits in 'starting'; one that could not start leaves
        nothing behind. A turn the owner starts makes it give way (roles_backlog_yield), and owner turns don't wait for it.
        It never holds a review or Do it. Bounded: one run at a time, at most ROLE_BACKLOG asks each, and a look for who
        is due at most once per ROLES_BACKLOG_CHECK_SECONDS while nobody is."""
        if not (self.config.get('review_worker') or {}).get('enabled') or time.monotonic() < getattr(self, 'roles_backlog_at', 0):
            return None
        with self.store.connect() as db:
            if db.execute("SELECT 1 FROM profile_runs WHERE status IN ('starting','running') LIMIT 1").fetchone() or \
                    not db.execute('SELECT 1 FROM graph_state').fetchone() or not self.store.first_magic_done(db):
                return None
            last = db.execute("SELECT started_at,evidence FROM profile_runs WHERE kind='roles_backlog' ORDER BY started_at DESC LIMIT 1").fetchone()
        hours = (dt.datetime.fromisoformat(now()) - dt.datetime.fromisoformat(last['started_at'])).total_seconds() / 3600 if last else None
        full = bool(last and (json.loads(last['evidence'] or '{}') or {}).get('full'))
        if hours is not None and hours < (ROLES_BACKLOG_SOON_HOURS if full else ROLES_BACKLOG_HOURS):
            return None
        gap = BACKGROUND_GAP_SECONDS * (1 if hours is None or hours >= ROLES_BACKLOG_LATE_HOURS else 2)
        if time.time() - getattr(self, 'background_at', 0) < gap or self.briefing_waits() or self.own_turn_waits() or self.review_comes_first() or \
                self.background_pause(job='roles-backlog'):
            return None
        run_id, started, counts = uuid.uuid4().hex, now(), {}
        with self.store.connect() as db:
            text = self.store.role_backlog_text(db, run_id, counts)  # reads the whole Graph, then writes who it asks about: only that takes the lock
            if db.execute("SELECT 1 FROM profile_runs WHERE status IN ('starting','running') LIMIT 1").fetchone():
                db.rollback()  # another started meanwhile: nobody counts as asked
                return None
            if not text:
                self.roles_backlog_at = time.monotonic() + ROLES_BACKLOG_CHECK_SECONDS
                return {'asked': 0}
            # people close through older history alone never make it full: they fill the runs there are, and add none
            full = any(counts.get(key, 0) >= ROLE_BACKLOG[kind] for key, kind in (('recent', 'people'), ('orgs', 'orgs'), ('stale', 'stale'), ('no_org', 'no_org')))
            # Its row exists only while its turn goes out (started here, never queued for profile_step to start, so it
            # never waits in 'starting' where owner and other background turns would wait behind it)
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto,attempts) VALUES(?,'starting',?,?,?,'roles_backlog',1,1)",
                       (run_id, started, started, journal_scrub.dumps(db, {'role_asks': text, 'full': full})))
        receipt = (runner or self.preparation_gateway)({'kind': 'profile', 'job_id': run_id, 'action': 'start', 'message': roles_backlog_prompt(run_id, text)})
        with self.store.connect() as db:
            if receipt.get('status') != 'admitted':  # not started: no run, and nobody counts as asked
                for table in ('profile_runs', 'graph_role_asks', 'graph_org_asks'):
                    db.execute(f'DELETE FROM {table} WHERE run_id=?', (run_id,))
                self.roles_backlog_at = time.monotonic() + ROLES_BACKLOG_RETRY_SECONDS
                LOG.info('roles backlog not started status=%s', receipt.get('status'))
                return None
            db.execute("UPDATE profile_runs SET status='running',updated_at=? WHERE run_id=?", (now(), run_id))
        LOG.info('roles backlog run people=%s orgs=%s stale=%s no_org=%s', counts.get('people'), counts.get('orgs'), counts.get('stale'), counts.get('no_org'))
        return {'run_id': run_id, **counts}

    def review_comes_first(self):
        """A review runs or is due within REVIEW_SOON_SECONDS: the roles run's start, poll and stop wait for a later
        round, so they never hold the review worker (one thread for reviews and these turns). Unknown: it waits too."""
        try:
            with self.store.connect() as db:
                if db.execute("SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering') LIMIT 1").fetchone():
                    return True
                queue = self.review_queue(db)
        except Exception as error:  # noqa: BLE001 (it only decides whether the roles run waits)
            LOG.info('roles backlog review check error=%s', type(error).__name__)
            return True
        starts = queue and queue.get('starts_at')
        return bool(starts) and dt.datetime.fromisoformat(starts) <= dt.datetime.fromisoformat(now()) + dt.timedelta(seconds=REVIEW_SOON_SECONDS)

    def roles_backlog_yield(self, runner):
        """A roles run gives way to a turn the owner started (a CSV import's check, Find my skills, `assistant profile`):
        it is stopped and ends as an error, so whoever it asked about is asked again by the next one (ROLE_ASKED)."""
        with self.store.connect() as db:
            if not db.execute("SELECT 1 FROM profile_runs WHERE status='starting' AND coalesce(auto,0)=0 LIMIT 1").fetchone():
                return None
            run = db.execute("SELECT run_id FROM profile_runs WHERE kind='roles_backlog' AND status='running' LIMIT 1").fetchone()
        if not run or self.review_comes_first():  # the stop waits while a review runs or is due
            return None
        try:
            runner({'kind': 'profile', 'job_id': run['run_id'], 'action': 'stop'})
        except Exception as error:  # noqa: BLE001 (it ends here either way; the owner's turn goes next)
            LOG.info('roles backlog stop error=%s', type(error).__name__)
        with self.store.connect() as db:
            db.execute("UPDATE profile_runs SET status='error',error='yielded',finished_at=?,updated_at=? WHERE run_id=? AND status='running'",
                       (now(), now(), run['run_id']))
        LOG.info('roles backlog yielded to an owner turn')
        return run['run_id']

    def first_profile_save(self, run_id):
        """The first profile's draft goes into USER.md as its own section (marked, so the owner can edit or delete
        it), never over anything that already says how the owner writes."""
        import onboarding
        with self.store.connect() as db:
            row = db.execute("SELECT draft FROM profile_runs WHERE run_id=? AND status='ok'", (run_id,)).fetchone()
        path = self.user_md()
        if not row or not row['draft'] or self.user_md_says_how(path):
            return False
        text = path.read_text() if path.exists() else onboarding.starter_user_md(self.config)
        if onboarding.user_md_is_template(path):
            text = text.rstrip() + '\n\n' + onboarding.starter_user_md(self.config)
        merged, _ = onboarding.fit_profile(text, json.loads(row['draft']), timeutil.clock(local_tz()).date().isoformat())
        if not merged:
            return False
        path.parent.mkdir(parents=True, exist_ok=True)
        onboarding.write_private(path, merged)
        LOG.info('first profile saved to USER.md chars=%s', len(merged))
        return True
