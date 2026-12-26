"""Experiments on goals, the App's part (config `goal_experiments`, off by default; ledger.py says how they work). The
owner's presses, from their dashboard only, and the notice every approval gives."""
import datetime as dt
import logging
import sqlite3
import sys
import threading

from machine.runs import activity_log
from machine.models import claude_print
from machine.help import chat as help_chat
from machine import i18n
from machine import timeutil
from machine import todo_kinds
from machine.actions import OWNER_ACTIONS
from machine.dashboard_link import dashboard_link
from machine.experiments import build, ledger, questions, repository, results, think, turns
from machine.model_reply import Unreadable
from machine.owner_error import OwnerError
from models import background_model, has_model

LOG = logging.getLogger('personal-assistant')
activity_log.register('agents', ledger.activity)


class ExperimentsApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'experiment_approve': 'experiment_action', 'experiment_change': 'experiment_action'}

    def agents_call(self, name, args, owner_dashboard):
        """Raises when an agent's call names a to-do agents leave alone, whatever the call is for (App.action, first thing)."""
        named = [] if owner_dashboard or name in OWNER_ACTIONS else todo_kinds.named(args)
        if named:
            with self.store.connect() as db:
                todo_kinds.hands_off(db, *named)

    def experiment_action(self, name, args, owner_dashboard):
        """experiment_approve: {id, digest}. experiment_change: {op: 'on', 'pause', 'resume', 'stop' or 'repo', goal} for a goal, or
        {op: 'end', 'another', 'live' (its merged change is online) or 'seen' (its result), id} for one experiment. A goal is turned on in its own form too (GoalsApp.goal_action)."""
        if not owner_dashboard:
            raise OwnerError('Only the owner starts or changes experiments, on the dashboard')
        if not ledger.on(self.config):
            raise OwnerError('Experiments are off on this Machine')
        if args.get('op') == 'repo' and args.get('repo'):
            self.experiment_repo(args['repo'])
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            going = ledger.going_live(db, *(('id', args.get('id')) if args.get('op') == 'end' else ('goal_id', args.get('goal')))) if args.get('op') in ('end', 'stop', 'pause') else None
            if name == 'experiment_approve':
                started = ledger.approve(db, self.config, args.get('id'), args.get('digest'))
            elif args.get('op') == 'end':
                row, started = ledger.get(db, args.get('id')), None
                ledger.end(db, row['id'], ledger.STOPPED if row['state'] in ledger.GOING else ledger.DECLINED)
            elif args.get('op') == 'seen':
                started = None
                ledger.read_result(db, args.get('id'))
            elif args.get('op') == 'live':
                started = None
                ledger.begin(db, args.get('id'))
            elif args.get('op') == 'another':
                started = None
                ledger.another(db, args.get('id'))
            else:
                started = None
                ledger.change(db, args.get('goal'), args.get('op'), args.get('budget'), args.get('repo'))
        if started:
            self.experiment_notice(started)
        return {'status': 'started' if started else 'saved', 'goals': {**(self.goals_view() or {}), **({'going': going} if going else {})}}

    def experiment_notice(self, row):
        """Tell the owner on their phone and Telegram that a test started, as for a result, also while a dashboard is open:
        an approval they didn't give is seen at once. Best effort: the test started whatever happens here."""
        from machine.delivery.push import ai_send_channels, push_reach, push_send
        from machine.delivery.telegram import fleet_telegram
        title, url = i18n.t('Test started: {}', row['design']['title']), dashboard_link(self.config, '#card=' + row['suggestion_id'])
        with self.store.connect() as db:
            channels = ai_send_channels(self.config, db)
        for channel in ('telegram', 'push'):
            if not channels[channel]:
                continue
            try:
                if channel == 'telegram':
                    fleet_telegram(self.config, {'text': title, 'buttons': [[{'text': i18n.t('Open'), 'url': url}]] if url else []})
                else:
                    push_send(self.store, self.config, push_reach(self.store, self.config, 'result')[0],
                              {'title': title, 'body': i18n.t('Not you? Stop it on your goal.'), 'url': url, 'tag': row['id']}, row['id'], kind='result', held=True)
            except Exception as error:  # noqa: BLE001
                LOG.warning('experiment notice %s error=%s', channel, type(error).__name__)

    def experiments_step(self):
        """The ten-minute step: proposals that grew old go, all of them when experiments were turned off. Then one look for a
        new experiment, in a thread of its own, when a goal is due and background work may run."""
        with self.store.connect() as db:
            if ledger.has(db):
                db.execute('BEGIN IMMEDIATE')
                ledger.step(db, self.config)
        if not ledger.on(self.config):
            return None
        self.experiment_results()
        self.experiments_landing()
        running = self.__dict__.get('_experiments_thread')
        if running and running.is_alive():
            return None
        local = timeutil.clock().astimezone(timeutil.local_tz())
        if not (timeutil.is_work_day(local) and timeutil.in_hours(local)):
            return None
        with self.store.connect() as db:
            job = self.experiment_due(db)
        if not job:
            return None
        if not self.__dict__.get('experiments_model'):
            if not has_model(self.config, wait=False) or self.background_pause(job='experiments') or not self.background_spaced():
                return None
            self.background_started()
        self._experiments_thread = threading.Thread(target=self.experiment_look, args=(job,), name='experiments', daemon=True)
        self._experiments_thread.start()
        return job['goal']['id']

    def experiment_repo(self, repo):
        """The repository the owner names for a goal: one the GitHub sign-in here may push to."""
        if not repository.REPO.fullmatch(str(repo)):
            raise OwnerError('Name it as GitHub does: owner/repository.')
        try:
            may = (repository.here(self.experiment_hub(repo)).get('permissions') or {}).get('push')
        except repository.Halt:
            raise OwnerError('GitHub doesn’t have that repository under this name. Copy its name from its page there.') from None
        except repository.Wait:
            raise OwnerError('I can’t reach GitHub from here. Sign in with GitHub’s own tool (gh) first.') from None
        if not may:
            raise OwnerError('The GitHub sign-in here can’t change that repository.')

    def experiment_builds(self):
        """Whether a proposal can bring its website change here: GitHub connected, and Claude Code as the AI (build.hands)."""
        swap = background_model(self.config)
        return sys.platform.startswith('linux') and any(a.get('service') == 'github' for a in self.config.get('accounts') or ()) \
            and bool(claude_print.ref(self.config, '/'.join(swap) if swap else None))

    def experiment_code(self, job, found):
        """The proposal with its change to the repository on the goal, when one was built; and the tokens that took."""
        repo = job['choice'].get('repo')
        if not repo or not self.experiment_builds():
            return found, 0
        try:
            hub = self.experiment_hub(repo)
            into = repository.here(hub).get('default_branch') or 'main'
        except (repository.Wait, repository.Halt):
            return found, 0
        swap = background_model(self.config)
        code, used = build.build(self.config, hub, into, found['change'], claude_print.ref(self.config, '/'.join(swap) if swap else None), self.__dict__.get('experiments_work'))
        return ({**found, 'code': code, 'steps': ['merge', 'start']} if code else found), used

    def experiment_hub(self, repo):
        return (self.__dict__.get('experiments_hub') or repository.Hub)(self.config, repo)

    def experiments_landing(self):
        """Approved changes on their way into the owner's repository, in a thread of its own: each as far as it can go now."""
        with self.store.connect() as db:
            busy = ledger.landing(db) or ledger.left_open(db)
        thread = self.__dict__.get('_landing_thread')
        if busy and not (thread and thread.is_alive()):
            self._landing_thread = threading.Thread(target=self.experiments_land, name='experiments-landing', daemon=True)
            self._landing_thread.start()

    def experiments_land(self):
        with self.store.connect() as db:
            rows, over = ledger.landing(db), ledger.left_open(db)
        for row in rows:
            try:
                self.experiment_land(row)
            except repository.Wait as wait:
                LOG.info('experiment landing waits for=%s', wait)
            except repository.Halt as halt:
                LOG.info('experiment landing halted why=%s', halt)
                ledger.halt(self.store, self.config, row['id'], str(halt))
            except Exception as error:  # noqa: BLE001 - one that fails never keeps another waiting
                LOG.warning('experiment landing error=%s', type(error).__name__)
        for experiment_id, repo, number in over:
            try:
                repository.close(self.experiment_hub(repo), number)
            except repository.Wait:
                continue
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                ledger.closed(db, experiment_id)

    def experiment_land(self, row):
        hub = self.experiment_hub(row['design']['code']['repo'])

        def claim(step):
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                ledger.claim(db, self.config, row['id'], step)

        def receipt(step, **said):
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                ledger.receipt(db, row['id'], step, **said)

        def free(now=False):
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                ledger.free(db, row['id'], now)
        with self.store.connect() as db:
            have = ledger.receipts(db, row['id'])
        if repository.deployed(hub, repository.land(hub, row, claim, receipt, have, free)):
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                if ledger.get(db, row['id'])['state'] == ledger.LANDING:
                    ledger.begin(db, row['id'])

    def experiment_results(self):
        """Once a day: what a running experiment told, when its days are over, or that it does harm."""
        today = timeutil.clock().astimezone(timeutil.local_tz()).date()
        if self.__dict__.get('_experiments_read') == today:
            return
        with self.store.connect() as db:
            told = [(row['id'], results.read(db, row, today)) for row in ledger.running(db)]
        for experiment_id, result in told:
            if result:
                ledger.finish(self.store, self.config, experiment_id, result)
        self._experiments_read = today

    def experiment_goals(self, db, view):
        """What each goal shows of its experiments, on goals_view's answer; `experiments` on the whole says they are on here."""
        if ledger.on(self.config):
            view['experiments'] = True
            view['builds'] = self.experiment_builds()
            for item in view['items']:
                found = results.goal_view(db, db.execute('SELECT * FROM goals WHERE id=?', (item['id'],)).fetchone())
                if found:
                    item['experiments'] = found
        return view

    def experiment_due(self, db):
        """The goal to look at now, with its brand and what it was based on: a week after the last look, and only when its
        words or the numbers changed since. A goal nothing can count gets its reason here, without a model."""
        week = (timeutil.clock() - dt.timedelta(days=think.EVERY_DAYS)).isoformat(timespec='seconds')
        for goal, choice in ledger.looks(db):
            waits = choice.get('why') in ('which_brand', 'no_site')  # for the owner's words or their service: no turn, so asked each time
            if (choice.get('looked') or '') > week and not waits:
                continue
            found = questions.brands(db, self.config, goal['area'])
            at = timeutil.stamp()
            if not found:
                ledger.note(db, goal['id'], looked=at, why='nothing_counts')
                continue
            words = goal['text'] + ' ' + (goal['success'] or '')
            named = sorted((b for b in found if b[1].casefold() in words.casefold()), key=lambda b: -len(b[1]))
            if not named and len({b[1].casefold() for b in found}) > 1:  # several companies' brands: never a guess at which
                if choice.get('why') != 'which_brand':
                    ledger.note(db, goal['id'], looked=at, why='which_brand', facts={'brands': sorted({b[1] for b in found})[:5]})
                continue
            account_id, brand = (named or found)[0]
            site = think.site(brand, *questions.site(db, self.config, account_id, brand), words, {r for q in questions.of(db, account_id, brand) for r in q['rivals']})
            if choice.get('why') == 'no_site' and not site:
                continue
            seen = think.seen(goal, questions.fingerprint(db, account_id, brand))
            if seen == choice.get('seen') and not waits:
                ledger.note(db, goal['id'], looked=at)
                continue
            left = think.WEEK_TOKENS[choice.get('budget') or 'normal'] - sum(n for when, n in choice.get('used') or () if when > week)
            if left <= 0:
                continue
            return {'goal': goal, 'choice': choice, 'account': account_id, 'brand': brand, 'site': site, 'seen': seen, 'left': left}
        return None

    def experiment_look(self, job):
        """One look: a proposal, or the reason there is none. Its turns stop at the goal's budget, and when the owner paused
        or stopped meanwhile. Returns the experiment's id or the reason."""
        goal, brand, spent = job['goal'], job['brand'], [0]
        stand_in = self.__dict__.get('experiments_model')  # tests and the sandbox: (prompt) -> the answer

        def ask(text):
            if spent[0] >= job['left']:
                raise think.Stop('budget')
            with self.store.connect() as db:
                now = db.execute("SELECT * FROM goals WHERE id=? AND status='active'", (goal['id'],)).fetchone()
                if not now or (ledger.option(now) or {}).get('state') != 'on' or not ledger.on(self.config):
                    raise think.Stop('off')
            usage = []
            if stand_in:
                answer = stand_in(text)
            else:
                swap = background_model(self.config)
                answer = turns.ask(self.config, text, '/'.join(swap) if swap else None, usage=usage)
            counted = sum(u.get('input', 0) + u.get('output', 0) for u in usage)
            spent[0] += counted or (len(text) + len(str(answer))) // 4
            return answer
        why, facts, found, kept = None, {}, None, {}
        try:
            if not stand_in:
                swap = background_model(self.config)
                turns.shown(self.config, '/'.join(swap) if swap else None)
            of = think.seen(goal, brand)  # the goal's own words
            about = (job['choice'].get('fits') or {}).get(of)
            if about is None:
                about = think.fits(goal, brand, ask)
                kept = {'fits': {of: about}}
            if not about:
                raise think.Stop('other_goal')
            if not job['site']:
                raise think.Stop('no_site', brand=brand)
            with self.store.connect() as db:
                asked, read = questions.of(db, job['account'], brand), questions.readings(db, job['account'], brand)
                others = list(questions.compared(db, job['account'], brand).values())
                before = ledger.earlier(db, f"ai_visibility:{job['account']}:{brand}")
                aside = ledger.set_aside(db, goal['id'])
            if aside and job['choice'].get('of') == of and think.same_again(aside['design'], aside['created_at'], read):
                raise think.Stop('declined')
            found = think.design(goal, job['account'], brand, asked, read, others, job['site'], self.experiment_page, ask, facts,
                                 timeutil.stamp()[:10], before=before)
        except think.Stop as stop:
            why = stop.why
            facts.update(stop.facts)
        except turns.NotShown as route:
            LOG.warning('experiments: no turn, this route was not shown to come without tools route=%s', route)
            why = 'model'
        except (help_chat.Unavailable, Unreadable, sqlite3.Error, ValueError, KeyError, TypeError) as error:
            LOG.warning('experiments look error=%s', type(error).__name__)
            why = 'error'
        # Kept before anything can refuse the design, so its turns always count and the next look is a week away
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            at = timeutil.stamp()
            week = (timeutil.clock() - dt.timedelta(days=think.EVERY_DAYS)).isoformat(timespec='seconds')
            used = [u for u in job['choice'].get('used') or () if u[0] > week] + ([[at, spent[0]]] if spent[0] else [])
            # An error or a spent budget is tried again next week; anything else waits until what was read changes
            ledger.note(db, goal['id'], looked=at, used=used, why='error' if found else why, facts=facts, **kept, **({} if found or why in ('error', 'budget', 'off', 'model') else {'seen': job['seen']}))
        made = None
        if found:
            found, used = self.experiment_code(job, found)
            if used:
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    now = ledger.option(db.execute('SELECT * FROM goals WHERE id=?', (goal['id'],)).fetchone() or {}) or {}
                    ledger.note(db, goal['id'], used=[*(now.get('used') or ()), [timeutil.stamp(), used]])
            try:
                made = ledger.propose(self.store, self.config, goal['id'], found)
            except ValueError as error:  # OwnerError too
                LOG.warning('experiments design refused error=%s', type(error).__name__)
                why = 'error'
        if made:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                ledger.note(db, goal['id'], why=None, seen=job['seen'], of=of)
        LOG.info('experiments look made=%s why=%s tokens=%s', bool(made), why or '-', spent[0])
        return made or why

    def experiment_page(self, url):
        """A public page's text lines (done_checks.read_page: robots.txt asked, public addresses only)."""
        from machine.app.done_checks import read_page
        return (self.__dict__.get('experiments_read') or read_page)(url)
