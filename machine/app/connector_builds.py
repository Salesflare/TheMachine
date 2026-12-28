"""A connector someone asked for on their hosted Machine's Connectors page, written by our own engine (`own_connector_writer`, off by default) instead of
OpenClaw. The Machine's agent starts it and asks how it stands, both through the command line; nothing here is for the dashboard or a connected AI.

connector_build says 'cannot' when our engine can't do it here, and the agent goes on with OpenClaw."""
import logging
import time

from machine import feature_flags, locale_prefs
from machine.sources import connector_builds as builds

LOG = logging.getLogger('personal-assistant')
FLAG, KIND = 'own_connector_writer', 'connector'
WHY = {'usage_limited': 'The usage limit of your AI is reached. Try again later.', 'rate_limited': 'Your AI is too busy now. Try again later.',
       'auth_failed': 'Your AI needs to be connected again.', 'runtime_timeout': 'It took longer than an hour and was stopped.'}


class ConnectorBuildsApp:
    ACTIONS = {'connector_build': 'connector_build_action', 'connector_build_state': 'connector_state_action'}

    def connector_build_action(self, name, args, owner_dashboard=False):
        """Starts a build, or says how the same one stands."""
        loop = self.own_loop() if feature_flags.on(self.config, FLAG) else None
        if not loop or not loop.takes({'action': 'start', 'kind': KIND, 'job_id': 'x', 'background': False}):
            return {'state': 'cannot'}
        return self.connector_state(builds.begin(args))

    def connector_state_action(self, name, args, owner_dashboard=False):
        return self.connector_state(str(args.get('job') or ''))

    def connector_state(self, job):
        """{job, state: 'running', 'done', 'question' or 'failed', …}. Asked every few seconds, this is also what carries a build on after a restart."""
        ended, build = builds.result(job), builds.load(builds.folder(job) / 'build.json')
        if not build or not ended and build['job'] != job:
            raise ValueError('That build is no longer there.')
        if not ended:
            ended = self.connector_go_on(job, build)
        if not ended:
            return {'job': job, 'state': 'running', 'step': build['state']}
        builds.tidy(job)
        return {'job': job, **ended, **({'files': {path: text for path, text in builds.written(job).items() if path.endswith('.py')}} if ended['state'] in ('done', 'failed') else {})}

    def connector_go_on(self, job, build):
        """Carries it on. Returns how it ended, None while it goes on."""
        late = time.time() - build['at'] > builds.MOST
        if build['state'] == 'waiting' and not late:
            self.routine_spawn(self.connector_begin, 'connector:' + job)
            return builds.result(job)
        receipt = {} if build['state'] == 'waiting' else self.preparation_gateway({'action': 'stop' if late else 'status', 'kind': KIND, 'job_id': job, 'probe': True})
        if receipt.get('status') in ('pending', 'admitted', 'unavailable') and not late:
            return None
        if ended := builds.result(job):  # it put it in place while this was asked
            return ended
        error = 'runtime_timeout' if late else receipt.get('error')
        LOG.warning('connector build failed status=%s error=%s', receipt.get('status'), error)
        return builds.ended(job, state='failed', error=WHY.get(error, 'Your AI stopped before the connector was done.'), tests=builds.tests_said(job))

    def connector_begin(self, key):
        """The copy of the app, then its run."""
        job = key.partition(':')[2]
        build = builds.load(builds.folder(job) / 'build.json')
        if build['job'] != job or build['state'] != 'waiting':
            return
        try:
            builds.prepare(job)
        except ValueError as problem:
            builds.ended(job, state='failed', error=str(problem), tests='')
            return
        request = {'action': 'start', 'kind': KIND, 'background': False, 'job_id': job, 'session_job_id': builds.session_of_job(job),
                   'message': builds.message(job, locale_prefs.language_of(self.config))}
        loop = self.own_loop()
        if not loop or not loop.takes(request):
            builds.ended(job, state='cannot')  # also when our engine didn't start a moment ago: OpenClaw writes it
            return
        receipt = self.preparation_gateway(request)
        if receipt.get('status') == 'admitted':
            builds.update(job, state='writing')
        elif receipt.get('status') != 'unavailable':  # else the next question tries again
            builds.ended(job, state='failed', error=WHY.get(receipt.get('error'), 'Your AI didn’t start.'), tests='')
