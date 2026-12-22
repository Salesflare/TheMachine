"""Experiments on goals, the App's part (config `goal_experiments`, off by default; ledger.py says how they work). The
owner's presses, from their dashboard only, and the notice every approval gives."""
import logging

import activity_log
import i18n
from machine import todo_kinds
from machine.actions import OWNER_ACTIONS
from machine.dashboard_link import dashboard_link
from machine.experiments import ledger
from machine.owner_error import OwnerError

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
        """experiment_approve: {id, digest}. experiment_change: {op: 'on', 'pause', 'resume' or 'stop', goal} for a goal, or
        {op: 'end', id} for one experiment."""
        if not owner_dashboard:
            raise OwnerError('Only the owner starts or changes experiments, on the dashboard')
        if not ledger.on(self.config):
            raise OwnerError('Experiments are off on this Machine')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if name == 'experiment_approve':
                started = ledger.approve(db, self.config, args.get('id'), args.get('digest'))
            elif args.get('op') == 'end':
                row, started = ledger.get(db, args.get('id')), None
                ledger.end(db, row['id'], ledger.STOPPED if row['state'] == ledger.RUNNING else ledger.DECLINED)
            else:
                started = None
                ledger.change(db, args.get('goal'), args.get('op'))
        if started:
            self.experiment_notice(started)
        return {'status': 'started' if started else 'saved'}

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
        """The ten-minute step: proposals that grew old go, all of them when experiments were turned off."""
        with self.store.connect() as db:
            if ledger.has(db):
                db.execute('BEGIN IMMEDIATE')
                ledger.step(db, self.config)
