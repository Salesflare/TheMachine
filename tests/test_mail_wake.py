"""Outlook new-mail wakes (machine/fleet/mail_wake.py): a mailbox's Graph subscription at the control plane's address, renewed in
time, made anew when gone, and a wake that checks that mailbox now. Made-up mailboxes; nothing reaches Microsoft or the
Network."""
import datetime as dt
import unittest

from machine.fleet import core as fleet
from machine.fleet import mail_wake
from machine.sources import ms_graph
import machine.main as machine_main

NOW = dt.datetime(2026, 12, 8, 10, 0, tzinfo=dt.timezone.utc)
BOX = {'id': 'work-outlook', 'service': 'outlook', 'transport': 'broker', 'email': 'riley@studio.example'}
URL = 'https://cp.example/microsoft/notify'


class Relay:
    def __init__(self):
        self.calls, self.routes, self.made = [], set(), 0

    def call(self, method, path, body=None, timeout=40):
        self.calls.append((path, dict(body or {})))
        if body['op'] == 'route':
            self.made += 1
            route = f'mw_{self.made:016x}'
            self.routes.add(route)
            return {'route': route, 'client_state': f'{route}.secret{self.made}', 'url': URL}
        if body['route'] not in self.routes:
            raise fleet.Off()
        if body['op'] == 'drop':
            self.routes.discard(body['route'])
        return {'ok': True}


class Graph:
    def __init__(self):
        self.calls, self.fail, self.made = [], {}, 0

    def __call__(self, account, method, params=None, body=None):
        self.calls.append((method, params, body))
        if method in self.fail:
            raise self.fail[method]
        if method == 'subscriptions.create':
            self.made += 1
            return {'id': f'sub-{self.made}', 'expirationDateTime': body['expirationDateTime']}
        return {'expirationDateTime': (body or {}).get('expirationDateTime')} if body else {}


class Rounds(unittest.TestCase):
    def setUp(self):
        self.relay, self.graph, self.kept = Relay(), Graph(), {}
        self.config = {'accounts': [BOX, {'id': 'home-gmail', 'service': 'gmail', 'email': 'r@example.com'}]}

    def run_at(self, when):
        return mail_wake.round(self.relay, lambda key: self.kept.get(key), self.kept.__setitem__, self.config, now=when, graph=self.graph)

    def test_a_mailbox_subscribes_once_then_renews_in_time(self):
        state = self.run_at(NOW)['work-outlook']
        self.assertEqual([c[1]['op'] for c in self.relay.calls], ['route'])
        method, _, body = self.graph.calls[0]
        self.assertEqual(method, 'subscriptions.create')
        self.assertEqual(body, {'changeType': 'created', 'resource': "me/mailFolders('inbox')/messages", 'notificationUrl': URL,
                                'lifecycleNotificationUrl': URL, 'expirationDateTime': '2026-12-11T08:00:00Z',
                                'clientState': state['state']})
        self.assertEqual(state['subscription'], 'sub-1')
        self.run_at(NOW + dt.timedelta(hours=40))
        self.assertEqual(len(self.graph.calls), 1)  # more than a day left: nothing
        self.run_at(NOW + dt.timedelta(hours=47))
        self.assertEqual(self.graph.calls[-1][:2], ('subscriptions.update', {'id': 'sub-1'}))
        self.assertEqual(self.relay.calls[-1], ('/mail-wake', {'op': 'touch', 'route': state['route']}))
        self.assertEqual(set(self.kept[mail_wake.KEY]), {'work-outlook'})  # only Graph mailboxes

    def test_a_lifecycle_notice_renews_and_a_subscription_graph_dropped_is_made_anew(self):
        first = self.run_at(NOW)['work-outlook']
        meta = lambda key: self.kept.get(key)  # noqa: E731
        mail_wake.renew_soon(meta, self.kept.__setitem__, 'work-outlook')
        self.graph.fail['subscriptions.update'] = ms_graph.GraphError('outlook', 404)
        again = self.run_at(NOW + dt.timedelta(minutes=5))['work-outlook']
        self.assertEqual([c[0] for c in self.graph.calls], ['subscriptions.create', 'subscriptions.update', 'subscriptions.create'])
        self.assertEqual((again['route'], again['subscription'], again['renew']), (first['route'], 'sub-2', False))
        self.relay.routes.clear()  # the control plane dropped the route (a week unused)
        self.kept[mail_wake.KEY]['work-outlook']['renew'] = True
        newest = self.run_at(NOW + dt.timedelta(minutes=10))['work-outlook']
        self.assertNotEqual(newest['route'], first['route'])
        self.assertIn(('subscriptions.delete', {'id': 'sub-2'}, None), self.graph.calls)

    def test_a_failure_waits_quietly_and_a_removed_mailbox_drops_its_route(self):
        self.graph.fail['subscriptions.create'] = ms_graph.GraphError('outlook', 403)
        with self.assertLogs('personal-assistant', 'INFO') as logged:
            self.assertIn('retry_at', self.run_at(NOW)['work-outlook'])
        self.assertIn('mail wake account=work-outlook error=outlook', '\n'.join(logged.output))
        self.run_at(NOW + dt.timedelta(hours=1))
        self.assertEqual(len(self.graph.calls), 1)  # backing off: no new try yet
        del self.graph.fail['subscriptions.create']
        first = self.kept[mail_wake.KEY]['work-outlook']['route']
        self.relay.routes.clear()  # meanwhile the control plane dropped it
        route = self.run_at(NOW + dt.timedelta(hours=7))['work-outlook']['route']
        self.assertNotEqual(route, first)  # checked before subscribing: a new route, not a dead one
        self.assertEqual(self.graph.calls[-1][2]['clientState'].split('.')[0], route)
        self.config['accounts'] = []
        self.assertEqual(self.run_at(NOW + dt.timedelta(hours=8)), {})
        self.assertEqual(self.relay.calls[-1], ('/mail-wake', {'op': 'drop', 'route': route}))

    def test_the_worker_drops_the_last_mailbox_s_route_too(self):
        self.run_at(NOW)
        route = self.kept[mail_wake.KEY]['work-outlook']['route']
        self.config['accounts'] = []
        app = object.__new__(machine_main.App)
        app.config, app.stop = self.config, type('Stop', (), {'calls': 0})()
        app.stop.wait = lambda seconds, s=app.stop: setattr(s, 'calls', s.calls + 1) or s.calls > 1  # one round, then stop
        app.fleet = type('F', (), {'relay': self.relay, 'meta': lambda _, key: self.kept.get(key),
                                   'set_meta': lambda _, key, value: self.kept.__setitem__(key, value)})()
        app.mail_wake_worker()
        self.assertEqual(self.relay.calls[-1], ('/mail-wake', {'op': 'drop', 'route': route}))
        self.assertEqual(self.kept[mail_wake.KEY], {})

    def test_graph_allows_the_subscription_calls_only_as_writes(self):
        self.assertEqual(ms_graph.url_for('subscriptions.create', {}, write=True)[:2], ('POST', 'Mail.Read'))
        self.assertEqual(ms_graph.url_for('subscriptions.update', {'id': 'sub/1'}, write=True)[2],
                         ms_graph.GRAPH + '/subscriptions/sub%2F1')
        with self.assertRaises(ms_graph.GraphError):
            ms_graph.url_for('subscriptions.create', {})


class Woken(unittest.TestCase):
    def test_a_wake_checks_that_mailbox_now_and_asks_for_a_renewal(self):
        app = object.__new__(machine_main.App)
        kept = {mail_wake.KEY: {'work-outlook': {'route': 'mw_00000000000000a1', 'subscription': 'sub-1'}}}
        app.fleet = type('F', (), {'meta': lambda self, key: kept.get(key), 'set_meta': lambda self, key, value: kept.__setitem__(key, value)})()
        woken = []
        app.collector_wake = woken.append
        app.fleet_woken([{'source': 'outlook', 'route': 'mw_00000000000000a1'}, {'source': 'outlook', 'route': 'mw_00000000000000ff'}])
        self.assertEqual(woken, ['work-outlook'])
        self.assertNotIn('renew', kept[mail_wake.KEY]['work-outlook'])
        app.fleet_woken([{'source': 'outlook', 'route': 'mw_00000000000000a1', 'renew': '1'}])
        self.assertTrue(kept[mail_wake.KEY]['work-outlook']['renew'])


if __name__ == '__main__':
    unittest.main()
