"""Discoveries, the App's part: its routine template (routine_templates.Template), listed in machine/main.py's
ROUTINE_TEMPLATES (docs/code-map.md). machine/routines/discoveries.py has the rules.

Its run (run, from machine.app.routines.routine_template_run, also once the owner edited its words: routine_templates.BOUND):
plain code reads what the owner works on; nothing there ends the run as nothing new, without a model. Else, in a
thread of its own once the usage budget allows like any background turn (discover_pass), for each area on its own:
one small model call picks what to look up, at most discoveries.SEARCHES web searches in all through the search
meeting briefings use (MeetingPrepApp.meeting_prep_search: the provider set up in OpenClaw, else one search on the
owner's own sign-in), each query put together by discoveries.search_query, and, only when they found pages not read
before, one more small call keeps what could change what the owner does. Each find is an ordinary quiet to-do in its
area, its pages as its evidence. It never notifies, never sends and never shares anything with a Fleet. A test run
only shows its finds. A pass that fails in any way ends its run as didn't work, once."""
import logging

from machine.help import chat as help_chat
import i18n
import model_service
from machine.routines import defaults, discoveries, opportunities
from machine.graph import core as graph
from machine.routines import templates as routine_templates
from machine.routines import core as routines
from machine import feature_flags, model_reply, openclaw_cli, signin_search
from machine.store import findings
from machine.sources import enrichment
from models import background_model
import timeutil

LOG = logging.getLogger('personal-assistant')
TIMEOUT = 120  # seconds a model call may take


class OverBudget(Exception):
    """The run's budget (discoveries.RUN_TOKENS) can't cover the next paid call."""


class DiscoverTemplate(routine_templates.Template):
    KEYS = ('discover',)  # its finds are ordinary to-dos

    def run(self, run, key):
        """A Discoveries run (routine_template_run): always done here, never an agent turn (True)."""
        if run['id'] in self.app.__dict__.get('_routine_steps', ()):
            return True  # its pass is running
        with self.store.connect() as db:
            lines, _ = discoveries.context(db, self.config.get('accounts', []), timeutil.clock())
        why = i18n.t('Nothing to go on yet') if not lines else self.discover_no_search()
        if not why and not routines.is_test(run) and self.discover_most() == 0:
            why = i18n.t('Enough new to-dos for this week')
        if why:  # before any model call
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                routines.report(db, run['id'], nothing=True, why=why, stamp=self.routines_stamp())
            return True
        if self.routine_held(run):  # the usage budget, or another wait of its (App.routine_held)
            return True  # a next step
        self.background_started()
        self.routine_spawn(lambda _: self.discover_pass(run), run['id'])
        return True

    def ready(self):
        """There is something to go on, and a search can really run."""
        with self.store.connect() as db:
            lines, _ = discoveries.context(db, self.config.get('accounts', []), timeutil.clock())
        return bool(lines) and self.discover_missing() == ''

    def discover_missing(self):
        """Why no search can run (signin_search.missing); '' when one can."""
        if getattr(self, 'discover_web_search', None):
            return ''
        with self.store.connect() as db:
            lookups = enrichment.people_on(db)
        return signin_search.missing(self.config, lookups)

    def discover_no_search(self):
        """What the run says when no search can run, with what turns it on; None when one can, or may."""
        missing = self.discover_missing()
        if missing == 'ai':
            return i18n.t('Nothing was looked up. The AI you use here can’t search the web for this. Choose ChatGPT or Claude under Settings, Model to turn it on.')
        if missing == 'lookups':
            return i18n.t('Nothing was looked up. Turn on Look up work contacts in Settings: it also allows web searches.')
        return i18n.t('Nothing was looked up. Web search is off in this Machine’s configuration (meeting_prep_signin_search).') if missing else None

    def discover_most(self):
        """How many finds this run may make: discoveries.FINDS, within what the weekly routines have left (defaults.week_left)."""
        with self.store.connect() as db:
            discoveries.ensure(db)
            opportunities.ensure(db)
            left = defaults.week_left(db, timeutil.clock(), feature_flags.on(self.config, findings.FLAG))
        return discoveries.FINDS if left is None else min(discoveries.FINDS, left)

    def discover_spend(self, budget, cost):
        """Takes cost from the run's budget, or raises OverBudget when what is left can't cover it."""
        if cost > budget['left']:
            raise OverBudget()
        budget['left'] -= cost

    def discover_ask(self, prompt, budget):
        """One small model call within the run's budget: its reply, or None when no model answered. Counted at what the
        model says it used, else at its length; raises OverBudget before a call the rest can't cover."""
        need = discoveries.tokens(prompt) + discoveries.REPLY_TOKENS
        self.discover_spend(budget, need)
        ask = getattr(self, 'discover_model', None)  # tests and the sandbox: (prompt) -> reply
        used, reply = [], None
        try:
            if ask:
                reply = ask(prompt)
            else:
                model = background_model(self.config)
                reply = model_service.run(self.config, prompt, '/'.join(model) if model else None, timeout=TIMEOUT, purpose='discoveries', usage=used)
        except help_chat.Unavailable:
            return None
        said = sum(u.get('input', 0) + u.get('output', 0) for u in used)
        spent = said or discoveries.tokens(prompt) + discoveries.tokens(reply or '')
        budget['left'] += need - spent  # what it really took; can go below zero, and the next call then stops
        return reply

    def discover_paid_search(self):
        """Whether a search runs on the owner's own sign-in (a model turn, counted at discoveries.SEARCH_TOKENS)."""
        if getattr(self, 'discover_web_search', None):
            return bool(getattr(self, 'discover_search_paid', False))  # tests: a stand-in says
        return signin_search.on(self.config) and signin_search.provider_set_up(self.config) is False

    def discover_search(self, query):
        """One web search: [{'title', 'url', 'description', 'published'}], or None. Raises openclaw_cli.SlotBusy."""
        stand_in = getattr(self, 'discover_web_search', None)  # tests and the sandbox: (query)
        if stand_in:
            return stand_in(query)
        with self.store.connect() as db:
            lookups = enrichment.people_on(db)
        return self.meeting_prep_search({'about': 'topic', 'query': query, 'name': '', 'organization': '', 'domain': '', 'lookups': lookups})

    def discover_end(self, run, why=None, text=None, error=None):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if error:
                routines.finish(db, run['id'], 'failed', self.routines_stamp(), error=error)
            else:
                routines.report(db, run['id'], text=text, nothing=text is None, why=why, stamp=self.routines_stamp())

    def discover_pass(self, run):
        """The run's pass (discover_run); anything that goes wrong ends it as didn't work, once, so it never starts again."""
        try:
            self.discover_run(run)
        except Exception as error:  # noqa: BLE001 - a run that failed is finished, never left to start again
            LOG.error('discoveries run error=%s', type(error).__name__)
            self.discover_end(run, error='runtime_error')

    def discover_run(self, run):
        """Plan, search, judge, keep (machine/routines/discoveries.py), each area on its own with only its own lines, topics and finds."""
        now, test = timeutil.clock(), routines.is_test(run)
        accounts = self.config.get('accounts', [])
        with self.store.connect() as db:
            discoveries.ensure(db)
            lines, less = discoveries.context(db, accounts, now)
            topics, titles = discoveries.memory(db, now)
            private = discoveries.private_words(db, lines)
        words = self.routine_words(run)
        wish = '' if routine_templates.is_own('discover', words) else words
        areas = [a for a in ('work', 'personal') if any(x['area'] == a for x in lines)] or ['personal']
        budget = {'left': discoveries.RUN_TOKENS}
        state = {'searches': discoveries.SEARCHES, 'busy': False, 'paid': None, 'topics': [], 'finds': 0, 'most': discoveries.FINDS if test else self.discover_most()}
        made, shown, why = [], [], None
        for area in areas:
            try:
                found, said = self.discover_area(run, area, lines, less, topics, titles, private, wish, now, budget, state)
            except OverBudget:
                why = i18n.t('Stopped at this run’s budget')
                break
            if found is None:  # its model gave no answer: what an earlier area found still counts
                if shown or made:
                    break
                return self.discover_end(run, error=said)
            state['finds'] += len(found)
            why = why or said
            if test:
                shown += [f"- **{f['title']}**: {f['why']} {f['sources'][0]['url']}" for f in found]
            else:
                made += [f['title'] for f in found if self.discover_todo(run, f)]
        if shown or made:
            return self.discover_end(run, text='\n'.join(shown or [f'- {t}' for t in made]))
        self.discover_end(run, why=why or i18n.t('Nothing that would change what you do'))

    def discover_area(self, run, area, lines, less, topics, titles, private, wish, now, budget, state):
        """One area's plan, searches and judging: (finds, why) with finds [] and why the reason when there are none, or
        (None, error) when its model gave no answer. state: what the run's areas share (searches left, topics picked,
        finds made), never put in a prompt."""
        mine = [x for x in lines if x['area'] in (area, None)]
        if not any(x['area'] == area for x in mine) and area == 'work':
            return [], None
        topics = [t for t in topics if t['area'] == area]
        earlier = [x['title'] for x in titles if x['area'] == area]
        test = routines.is_test(run)
        prompt = discoveries.plan_prompt(mine, less, topics, now, wish)
        while discoveries.tokens(prompt) + discoveries.REPLY_TOKENS > discoveries.RUN_TOKENS // 4 and len(mine) > 1:
            mine = mine[:-1]  # the run's budget: the oldest context goes first
            prompt = discoveries.plan_prompt(mine, less, topics, now, wish)
        reply = self.discover_ask(prompt, budget)
        try:
            picked = discoveries.plan(reply, area, mine, topics, private, now, state['searches'], state['topics'])
        except model_reply.Unreadable:
            return None, 'no_result' if reply else 'runtime_error'
        if not picked:
            return [], i18n.t('Nothing worth looking up this week')
        state['topics'] += [t['topic'] for t in picked]
        for topic in picked:  # nothing is fetched while the database is held
            topic['raw'] = []
            for query in topic['queries']:
                if state['busy'] or state['searches'] <= 0:
                    break
                if state['paid'] is None:
                    state['paid'] = self.discover_paid_search()
                if state['paid']:
                    self.discover_spend(budget, discoveries.SEARCH_TOKENS)
                try:
                    got = self.discover_search(query)
                except openclaw_cli.SlotBusy:
                    state['busy'] = True  # another search runs: what was found is read, the rest waits for the next run
                    break
                state['searches'] -= 1
                if got is None:  # it failed: this topic wasn't looked up
                    continue
                topic['searched'] = True
                topic['raw'] += [r for r in got or () if isinstance(r, dict)]
        if not any(t.get('searched') for t in picked) and not state['busy']:
            return [], i18n.t('The web search didn’t work this time')
        taken = set()
        with self.store.connect() as db:
            for topic in picked:
                topic['results'] = discoveries.fresh(db, topic.pop('raw'), now, taken)
                taken.update(r['url'] for r in topic['results'])
        stamp = self.routines_stamp()
        if not test:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for topic in picked:
                    if topic.get('searched'):
                        topic['id'] = discoveries.looked_up(db, topic['topic'], area, stamp, topics)
        picked = [t for t in picked if t['results']]
        LOG.info('discoveries area=%s topics=%d pages=%d', area, len(picked), sum(len(t['results']) for t in picked))
        if not picked:
            return [], i18n.t('The searches found nothing new')
        reasons = [r for t in topics for r in t['reasons']]
        prompt = discoveries.judge_prompt(mine, picked, earlier, reasons, i18n.language_name())
        while discoveries.tokens(prompt) + discoveries.REPLY_TOKENS > budget['left']:
            last = max(picked, key=lambda t: len(t['results']))
            last['results'].pop()  # the run's budget: pages from the end, the topic with the most first
            picked = [t for t in picked if t['results']]
            if not picked:
                raise OverBudget()
            prompt = discoveries.judge_prompt(mine, picked, earlier, reasons, i18n.language_name())
        reply = self.discover_ask(prompt, budget)
        try:
            kept = discoveries.finds(reply, picked, earlier)
        except model_reply.Unreadable:
            return None, 'no_result' if reply else 'runtime_error'
        if not test:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                discoveries.saw(db, [r for t in picked for r in t['results']], stamp)  # read: never read again
        kept = kept[:max(0, state['most'] - state['finds'])]
        return kept, None if kept else i18n.t('Nothing that would change what you do')

    def discover_account(self, area, cited=()):
        """The account a find's to-do is filed on: the first of the accounts of the to-dos it came from (cited) that is
        of its area, so it stays with that company; else one of its area's; else, for a Personal find on a Machine with
        only Work accounts, a Work one (the to-do is pinned Personal all the same); a Work find with no Work account: None."""
        accounts = [a for a in self.config.get('accounts', []) if a.get('id')]
        return next((a for i in cited for a in accounts if a['id'] == i and graph.account_side(a) == area), None) or \
            next((a for a in accounts if graph.account_side(a) == area), None) or \
            (next((a for a in accounts if graph.account_side(a) == 'work'), None) if area == 'personal' else None)

    def discover_todo(self, run, find):
        """One find's quiet to-do in its topic's area, each page it rests on as its evidence; its id, or None."""
        topic = find['topic']
        account = self.discover_account(topic['area'], topic.get('accounts') or ())
        if not account:
            return None
        events = []
        for r in find['sources']:
            events.append(self.store.reviewed_event(account['id'], f"{discoveries.KEY}{discoveries.url_hash(r['url'])}", discoveries.KIND,
                                                    r['title'] or r['url'], r['text'],
                                                    {'sender_display': run.get('name') or i18n.t('Discoveries'), 'routine': run['routine_id'],
                                                     'source_url': r['url']}))
        body = find['why'] + '\n\n' + i18n.t('Looked up for: {}', topic['topic'])
        try:
            saved = self.store.suggest(discoveries.KEY + discoveries.url_hash(find['sources'][0]['url']), find['title'], body, events,
                                       'now', work=topic['area'] == 'work', personal=topic['area'] == 'personal', quiet=True)
        except ValueError as error:
            LOG.info('discovery to-do not saved error=%s', type(error).__name__)
            return None
        with self.store.connect() as db:
            discoveries.ensure(db)
            discoveries.found(db, saved['id'], topic.get('id'), find['title'], self.routines_stamp())
            defaults.first(db, run['routine_id'], saved['id'])
        return saved['id']
