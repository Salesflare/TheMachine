"""Discoveries, the App's part: its routine template (routine_templates.Template), listed in machine/main.py's
ROUTINE_TEMPLATES (docs/code-map.md). discoveries.py has the rules.

Its run (run, from routines_app.routine_template_run): plain code reads what the owner works on; nothing there ends the
run as nothing new, without a model. Else, in a thread of its own once the usage budget allows like any background
turn (discover_pass): one small model call picks what to look up, at most discoveries.SEARCHES web searches through
the search meeting briefings use (MeetingPrepApp.meeting_prep_search: the provider set up in OpenClaw, else one search
on the owner's own sign-in), and, only when they found pages not read before, one more small call keeps what could
change what the owner does. Each find is an ordinary quiet to-do in its topic's area, its pages as its evidence. It
never notifies, never sends and never shares anything with a Fleet. A test run only shows its finds."""
import logging

import help_chat
import i18n
import model_service
import discoveries
import graph
import routine_templates
import routines
from machine import model_reply, openclaw_cli
from models import background_model
import timeutil

LOG = logging.getLogger('personal-assistant')
TIMEOUT = 120  # seconds a model call may take


class DiscoverTemplate(routine_templates.Template):
    KEYS = ('discover',)  # its finds are ordinary to-dos

    def run(self, run, key):
        """A Discoveries run (routine_template_run): always done here, never an agent turn (True)."""
        if run['id'] in self.app.__dict__.get('_routine_steps', ()):
            return True  # its pass is running
        with self.store.connect() as db:
            lines, _ = discoveries.context(db, self.config.get('accounts', []), timeutil.clock())
        if not lines:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                routines.report(db, run['id'], nothing=True, why=i18n.t('Nothing to go on yet'), stamp=self.routines_stamp())
            return True
        now_run = str(run['period']).startswith(('now:', 'test:'))  # the owner pressed it: only the usage limit holds it
        if self.background_pause(owner=now_run, job='routine') or not (now_run or self.background_spaced()):
            return True  # a next step
        self.background_started()
        self.routine_spawn(lambda _: self.discover_pass(run), run['id'])
        return True

    def discover_ask(self, prompt):
        """One small model call: its reply, or None when no model answered."""
        ask = getattr(self, 'discover_model', None)  # tests and the sandbox: (prompt) -> reply
        try:
            if ask:
                return ask(prompt)
            model = background_model(self.config)
            return model_service.run(self.config, prompt, '/'.join(model) if model else None, timeout=TIMEOUT)
        except help_chat.Unavailable:
            return None

    def discover_search(self, query):
        """One web search: [{'title', 'url', 'description', 'published'}], or None. Raises openclaw_cli.SlotBusy."""
        stand_in = getattr(self, 'discover_web_search', None)  # tests and the sandbox: (query)
        if stand_in:
            return stand_in(query)
        return self.meeting_prep_search({'about': 'topic', 'query': query, 'name': '', 'organization': '', 'domain': ''})

    def discover_end(self, run, why=None, text=None, error=None):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if error:
                routines.finish(db, run['id'], 'failed', self.routines_stamp(), error=error)
            else:
                routines.report(db, run['id'], text=text, nothing=text is None, why=why, stamp=self.routines_stamp())

    def discover_pass(self, run):
        """Plan, search, judge, keep (discoveries.py). A reply that isn't one: didn't work, and the next run tries again."""
        now, test = timeutil.clock(), routines.is_test(run)
        with self.store.connect() as db:
            discoveries.ensure(db)
            lines, less = discoveries.context(db, self.config.get('accounts', []), now)
            topics, titles = discoveries.memory(db, now)
            names = discoveries.person_names(db)
        prompt = discoveries.plan_prompt(lines, less, topics, now)
        while discoveries.tokens(prompt) + discoveries.REPLY_TOKENS > discoveries.RUN_TOKENS // 2 and len(lines) > 1:
            lines = lines[:-1]  # the run's budget: the oldest context goes first
            prompt = discoveries.plan_prompt(lines, less, topics, now)
        spent = discoveries.tokens(prompt) + discoveries.REPLY_TOKENS
        reply = self.discover_ask(prompt)
        try:
            picked = discoveries.plan(reply, lines, topics, names, now)
        except model_reply.Unreadable:
            return self.discover_end(run, error='no_result' if reply else 'runtime_error')
        if not picked:
            return self.discover_end(run, why=i18n.t('Nothing worth looking up this week'))
        stopped = False
        for topic in picked:  # nothing is fetched while the database is held
            topic['raw'] = []
            for query in topic['queries']:
                if stopped:
                    break
                try:
                    got = self.discover_search(query)
                except openclaw_cli.SlotBusy:
                    stopped = True  # another search runs: what was found is read, the rest waits for the next run
                    break
                topic['searched'] = True
                topic['raw'] += got or []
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
                        topic['id'] = discoveries.looked_up(db, topic['topic'], topic['area'], stamp, topics)
        picked = [t for t in picked if t['results']]
        LOG.info('discoveries topics=%d pages=%d', len(picked), sum(len(t['results']) for t in picked))
        if not picked:
            return self.discover_end(run, why=i18n.t('The searches found nothing new'))
        reasons = [r for t in topics for r in t['reasons']]
        prompt = discoveries.judge_prompt(lines, picked, titles, reasons, i18n.language_name())
        while discoveries.tokens(prompt) + discoveries.REPLY_TOKENS > discoveries.RUN_TOKENS - spent:
            last = max(picked, key=lambda t: len(t['results']))
            last['results'].pop()  # the run's budget: pages from the end, the topic with the most first
            picked = [t for t in picked if t['results']]
            if not picked:
                return self.discover_end(run, why=i18n.t('Stopped at this run’s budget'))
            prompt = discoveries.judge_prompt(lines, picked, titles, reasons, i18n.language_name())
        reply = self.discover_ask(prompt)
        try:
            kept = discoveries.finds(reply, picked, titles)
        except model_reply.Unreadable:
            return self.discover_end(run, error='no_result' if reply else 'runtime_error')
        if not test:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                discoveries.saw(db, [r for t in picked for r in t['results']], stamp)  # read: never read again
        if not kept:
            return self.discover_end(run, why=i18n.t('Nothing that would change what you do'))
        if test:  # Try it: the finds as its result, no to-do
            return self.discover_end(run, text='\n'.join(f"- **{f['title']}**: {f['why']} {f['sources'][0]['url']}" for f in kept))
        made = [f['title'] for f in kept if self.discover_todo(run, f)]
        if not made:  # no account of its area (a Work find on a Machine without Work)
            return self.discover_end(run, why=i18n.t('Nothing that would change what you do'))
        self.discover_end(run, text='\n'.join(f'- {t}' for t in made))

    def discover_account(self, area):
        """The account a find's to-do is filed on: one of its area's, else, for a Personal find on a Machine with only
        Work accounts, a Work one (the to-do is pinned Personal all the same); a Work find with no Work account: None."""
        accounts = [a for a in self.config.get('accounts', []) if a.get('id')]
        return next((a for a in accounts if graph.account_side(a) == area), None) or \
            (next((a for a in accounts if graph.account_side(a) == 'work'), None) if area == 'personal' else None)

    def discover_todo(self, run, find):
        """One find's quiet to-do in its topic's area, each page it rests on as its evidence; its id, or None."""
        topic = find['topic']
        account = self.discover_account(topic['area'])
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
        return saved['id']
