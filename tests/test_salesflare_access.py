"""Salesflare when it answers too slowly or refuses: accounts without access, a team without the feed, a changed key. The rest:
test_salesflare.py."""
import unittest
from unittest.mock import patch
from salesflare_case import a, ACCOUNT, NOW, iso, FakeCRM, Connected


class SalesflareAccess(Connected):
    def run_through_hiccups(self, crm, account):
        for _ in range(12):
            try:
                if not a.sync_salesflare(self.store, {}, account, crm)['more']:
                    return
            except a.SourceError:
                pass
        self.fail('sync did not finish')

    def test_account_that_keeps_timing_out_is_set_aside_after_three_tries(self):
        crm = FakeCRM()
        original = crm.get
        def slow_acme(path, params=None):
            if path == '/accounts/10/feed':
                crm.calls.append((path, dict(params or {})))
                raise a.SourceError('network:TimeoutError:salesflare_read')
            return original(path, params)
        crm.get = slow_acme
        self.run_through_hiccups(crm, {**ACCOUNT, 'accounts_per_batch': 5})  # third failure: set aside, Globex still imported
        state = self.store.checkpoint('work-crm')
        self.assertEqual(state['skipped_accounts'], [10])
        self.assertEqual({r['source_id'] for r in self.store.events(['work-crm'])}, {'meeting:7'})
        self.assertEqual(sum(p == '/accounts/10/feed' for p, _ in crm.calls), 3)

    def test_a_gateway_timeout_moves_the_account_to_the_back_and_the_batch_goes_on(self):
        # Salesflare's feed now and then hangs until its gateway answers 504 after two minutes, and the same read a
        # minute later answers at once (report s_f0d5d0200384ed92). The accounts before it stay read, the ones after
        # it are read in the same sync, and the slow one is asked again only at the back of the round.
        crm = FakeCRM()
        crm.accounts[40] = {'id': 40, 'name': 'Initech', 'domain': 'initech.com', 'last_email_date': iso(1),
                            'last_meeting_date': None, 'customers': []}
        original = crm.get
        hangs = {'/accounts/10/feed': 1}
        def gateway(path, params=None):
            if hangs.get(path):
                hangs[path] -= 1
                crm.calls.append((path, dict(params or {})))
                raise a.SourceError('salesflare', 504, route='/accounts/{id}/feed')
            return original(path, params)
        crm.get = gateway
        batch = {**ACCOUNT, 'accounts_per_batch': 2}
        with self.assertLogs(a.LOG, 'WARNING') as logged:
            self.assertTrue(a.sync_salesflare(self.store, {}, batch, crm)['more'])  # no failed sync, no quick refire
        self.assertIn('salesflare slow account error=salesflare:HTTP_504 route=/accounts/{id}/feed try=1 in_a_row=1', '\n'.join(logged.output))
        window = self.store.checkpoint('work-crm')['window']
        self.assertEqual(window['pending'], [20, 10])  # Initech (40) read, Acme (10) at the back
        self.assertEqual(sum(p == '/accounts/10/feed' for p, _ in crm.calls), 1)
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        self.assertEqual({r['source_id'] for r in self.store.events(['work-crm'])}, {'email:e1', 'meeting:7'})
        self.assertEqual((state['skipped_accounts'], state['last_round']['read'], state['last_round']['set_aside']), ([], 3, 0))

    def test_a_repeat_offender_is_set_aside_and_two_in_a_row_back_off(self):
        crm = FakeCRM()
        original = crm.get
        def gateway(path, params=None):
            if path == '/accounts/20':
                raise a.SourceError('salesflare', 504)
            return original(path, params)
        crm.get = gateway
        batch = {**ACCOUNT, 'accounts_per_batch': 5}
        self.assertTrue(a.sync_salesflare(self.store, {}, batch, crm)['more'])  # Acme read, Globex to the back
        self.assertEqual(self.store.checkpoint('work-crm')['window']['pending'], [20])
        with self.assertRaises(a.SourceError):  # Globex again, with no answer in between: back off
            a.sync_salesflare(self.store, {}, batch, crm)
        self.assertEqual(self.store.checkpoint('work-crm')['window']['pending'], [20])
        self.assertEqual({r['source_id'] for r in self.store.events(['work-crm'])}, {'email:e1'})
        self.run_through_hiccups(crm, batch)  # third time: set aside, the round ends
        state = self.store.checkpoint('work-crm')
        self.assertEqual((state['skipped_accounts'], state['last_round']['read'], state['last_round']['set_aside']), ([20], 1, 1))
        view = a.salesflare_progress(ACCOUNT, state)
        self.assertEqual((view['slow_accounts'], view['no_access'], view['no_access_all']), (1, 0, False))

    def test_without_access_counts_one_round_never_more_than_its_accounts(self):
        state = {'watermark': iso(1), 'inaccessible_accounts': list(range(136)),
                 'window': {'accounts': 128, 'pending': list(range(123)), 'until': iso(0)}}
        # An older Machine's list only grew: its running round counts its own, and the list is replaced when it ends
        self.assertEqual(a.salesflare_progress(ACCOUNT, state)['no_access'], 0)
        self.assertEqual(a.salesflare_progress(ACCOUNT, {**state, 'window': {**state['window'], 'no_access': [5]}})['no_access'], 1)
        self.assertEqual(a.salesflare_progress(ACCOUNT, {**state, 'window': None})['no_access'], 136)  # no round to go by
        crm = FakeCRM(forbidden={10})
        self.store.commit_page('work-crm', {'inaccessible_accounts': list(range(500, 636))}, [], record_sync=False)
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        self.assertEqual(state['inaccessible_accounts'], [10])
        self.assertEqual(state['last_round'] | {'at': None}, {'at': None, 'accounts': 2, 'read': 1, 'no_access': 1, 'refused': 1, 'set_aside': 0})
        view = a.salesflare_progress(ACCOUNT, state)
        self.assertEqual((view['no_access'], view['no_access_all'], view['last_round']['read']), (1, False, 1))

    def test_an_account_that_becomes_readable_drops_out(self):
        crm = FakeCRM(forbidden={10, 20})
        self.run_to_completion(crm)
        self.assertEqual(self.store.checkpoint('work-crm')['inaccessible_accounts'], [10, 20])
        crm.forbidden = {20}  # the owner was added to Acme
        self.store.commit_page('work-crm', {**self.store.checkpoint('work-crm'), 'next_full': 0}, [], record_sync=False)
        with self.assertLogs(a.LOG, 'INFO') as logged:
            self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        self.assertEqual((state['inaccessible_accounts'], state['last_round']['no_access']), ([20], 1))
        self.assertEqual(a.salesflare_progress(ACCOUNT, state)['no_access'], 1)
        batches = [line.split('salesflare ')[1] for line in logged.output if 'salesflare batch' in line]
        self.assertEqual(sorted(batches), ['batch read=0 no_access=1 left=0', 'batch read=1 no_access=0 left=1'])

    def test_without_access_during_a_round_adds_new_ones_to_the_last_round(self):
        last = {'at': iso(2), 'accounts': 128, 'read': 120, 'no_access': 8, 'refused': 8, 'set_aside': 0}
        state = {'watermark': iso(1), 'inaccessible_accounts': list(range(8)), 'last_round': last,
                 'window': {'accounts': 128, 'pending': list(range(100)), 'until': iso(0), 'read': 20, 'no_access': [3, 50]}}
        self.assertEqual(a.salesflare_progress(ACCOUNT, state)['no_access'], 9)  # 3 was already counted
        self.assertEqual(a.salesflare_progress(ACCOUNT, {**state, 'window': None})['no_access'], 8)
        state['inaccessible_accounts'] = list(range(500, 636))
        self.assertEqual(a.salesflare_progress(ACCOUNT, state)['no_access'], 128)  # never more than the round has

    def test_a_key_that_opens_no_account_says_so(self):
        crm = FakeCRM(forbidden={10, 20})
        with self.assertLogs(a.LOG, 'WARNING') as logged:
            self.run_to_completion(crm)
        self.assertIn('salesflare round opened no account account=work-crm accounts=2 refused=2 missing=0', '\n'.join(logged.output))
        view = a.salesflare_progress(ACCOUNT, self.store.checkpoint('work-crm'))
        self.assertTrue(view['no_access_all'])
        self.assertEqual((view['no_access'], view['last_round']['read']), (2, 0))
        # During a first round: after 10 accounts, all refused
        window = {'accounts': 128, 'pending': list(range(118)), 'until': iso(0), 'no_access': list(range(10)), 'refused': 10}
        self.assertTrue(a.salesflare_progress(ACCOUNT, {'window': window})['no_access_all'])
        self.assertFalse(a.salesflare_progress(ACCOUNT, {'window': {**window, 'read': 1}})['no_access_all'])
        self.assertFalse(a.salesflare_progress(ACCOUNT, {'window': {**window, 'pending': list(range(123)), 'no_access': list(range(5))}})['no_access_all'])

    def test_a_refused_round_logs_part_of_route_and_message_as_counts(self):
        class Refusing(FakeCRM):
            def get(self, path, params=None):
                try:
                    answer = super().get(path, params)
                except a.SourceError as error:
                    error.route, error.reason = '/accounts/{id}/feed', 'Forbidden'
                    raise
                if path == '/accounts/20':
                    answer['part_of'] = True  # a member, refused all the same
                return answer
        with self.assertLogs(a.LOG, 'WARNING') as logged:
            self.run_to_completion(Refusing(forbidden={10, 20}))
        refused = sorted(line.split('salesflare ')[1] for line in logged.output if 'salesflare refused ' in line)
        self.assertEqual(refused, ['refused account=work-crm count=1 part_of=false route=/accounts/{id}/feed message=Forbidden',
                                   'refused account=work-crm count=1 part_of=true route=/accounts/{id}/feed message=Forbidden'])
        self.assertNotRegex(' '.join(refused), r'\b(10|20)\b')
        self.assertIn('salesflare round opened no account', '\n'.join(logged.output))
        self.assertNotIn('refused_detail', str(self.store.checkpoint('work-crm')))  # gone with the round

    def team_off(self, **more):
        """A CRM whose team has the feed off: every feed read answers 403, though the key's user is part of each account."""
        class TeamOff(FakeCRM):
            off, outsider = True, ()

            def get(self, path, params=None):
                self.calls.append((path, dict(params or {})))
                if path.endswith('/feed') and (self.off or int(path.split('/')[2]) in self.outsider):
                    error = a.SourceError('salesflare', 403, route='/accounts/{id}/feed')
                    error.reason = 'API key access to account feed is not enabled for this team'
                    raise error
                self.calls.pop()
                answer = super().get(path, params)
                if isinstance(answer, dict):
                    answer['part_of'] = answer['id'] not in self.outsider
                return answer
        crm = TeamOff()
        for key, value in more.items():
            setattr(crm, key, value)
        return crm

    def feeds_asked(self, crm):
        return [path for path, _ in crm.calls if path.endswith('/feed')]

    def later(self, **passed):
        """Time passes while the feed is off: every stamp it keeps moves that far back."""
        state = self.store.checkpoint('work-crm')
        for key, value in state['feed_off'].items():
            state['feed_off'][key] = (a.dt.datetime.fromisoformat(value) - a.dt.timedelta(**passed)).isoformat()
        self.store.commit_page('work-crm', state, [], record_sync=False)

    def an_hour_later(self):
        self.later(minutes=61)

    def recheck(self, crm):
        """One sync round while the feed is off: how many accounts it asked, and the level it logged the re-check at."""
        crm.calls.clear()
        with self.assertLogs(a.LOG, 'INFO') as logged:
            a.LOG.info('round')  # so a silent round passes assertLogs
            result = a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        self.assertEqual((result['feed_off'], result['more']), (True, False))
        levels = [record.levelname for record in logged.records if 'recheck=1' in record.getMessage()]
        return len(self.feeds_asked(crm)), levels

    def test_a_feed_refused_for_the_whole_team_goes_slow_and_says_so(self):
        crm = self.team_off()
        with self.assertLogs(a.LOG, 'WARNING') as logged:
            self.run_to_completion(crm)
        self.assertIn('salesflare feed off for team account=work-crm accounts=2: one account is re-checked every 10 min for a day, then every 60 min', '\n'.join(logged.output))
        view = a.salesflare_progress(ACCOUNT, self.store.checkpoint('work-crm'))
        self.assertEqual((view['feed_off'], view['no_access_all']), (True, False))  # not the key's fault: another key changes nothing
        # The next rounds ask no account at all, log nothing, and still count as a sync that worked
        crm.calls.clear()
        with self.assertNoLogs(a.LOG, 'WARNING'):
            for _ in range(5):
                self.assertEqual(a.sync_salesflare(self.store, {}, ACCOUNT, crm), {'mode': 'incremental', 'events': 0, 'feed_off': True, 'more': False})
        self.assertEqual(crm.calls, [])
        with self.store.connect() as db:
            row = db.execute('SELECT last_success,error FROM checkpoints WHERE account_id=?', ('work-crm',)).fetchone()
        self.assertTrue(row['last_success'] and not row['error'])
        # About an hour later: one account is asked, one line is logged, and it waits again
        self.an_hour_later()
        with self.assertLogs(a.LOG, 'WARNING') as logged:
            result = a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        self.assertEqual((result['feed_off'], result['more']), (True, False))
        self.assertEqual(len(self.feeds_asked(crm)), 1)
        self.assertEqual(len(logged.output), 1)
        self.assertRegex(logged.output[0], r'salesflare feed off for team account=work-crm since=\S+ recheck=1 route=/accounts/\{id\}/feed '
                                           r'message=API key access to account feed is not enabled for this team$')
        self.assertNotIn('window', self.store.checkpoint('work-crm'))
        crm.calls.clear()
        a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        self.assertEqual(crm.calls, [])

    def test_on_the_first_day_one_account_is_asked_every_ten_minutes_and_the_warning_stays_hourly(self):
        crm = self.team_off()
        self.run_to_completion(crm)
        self.later(minutes=9)
        self.assertEqual(self.recheck(crm), (0, []))  # not yet
        self.later(minutes=2)
        self.assertEqual(self.recheck(crm), (1, ['INFO']))  # one account, and no warning so soon after the first one
        self.assertEqual(self.recheck(crm), (0, []))
        levels = []
        for _ in range(12):  # every 11 minutes for over two hours
            self.later(minutes=11)
            asked, logged = self.recheck(crm)
            self.assertEqual(asked, 1)
            levels += logged
        self.assertEqual(len(levels), 12)
        self.assertEqual(levels.count('WARNING'), 2)
        self.assertNotIn('window', self.store.checkpoint('work-crm'))

    def test_after_a_day_one_account_is_asked_hourly(self):
        crm = self.team_off()
        self.run_to_completion(crm)
        self.later(days=1, minutes=1)
        self.assertEqual(self.recheck(crm), (1, ['WARNING']))
        self.later(minutes=11)
        self.assertEqual(self.recheck(crm), (0, []))  # ten minutes no longer does it
        self.later(minutes=48)
        self.assertEqual(self.recheck(crm), (0, []))
        self.later(minutes=2)
        self.assertEqual(self.recheck(crm), (1, ['WARNING']))

    def test_a_feed_off_from_before_the_warning_was_timed_still_warns(self):
        crm = self.team_off()
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        state['feed_off'].pop('warned')
        self.store.commit_page('work-crm', state, [], record_sync=False)
        self.later(minutes=11)
        self.assertEqual(self.recheck(crm), (1, ['WARNING']))
        self.later(minutes=11)
        self.assertEqual(self.recheck(crm), (1, ['INFO']))

    def test_a_quick_recheck_that_reads_clears_it(self):
        crm = self.team_off()
        self.run_to_completion(crm)
        crm.off = False  # Salesflare support switched it on
        self.later(minutes=11)
        with self.assertLogs(a.LOG, 'INFO') as logged:
            self.run_to_completion(crm)
        self.assertIn('salesflare feed on again account=work-crm', ' '.join(logged.output))
        self.assertNotIn('feed_off', self.store.checkpoint('work-crm'))
        self.assertEqual({r['source_id'] for r in self.store.events(['work-crm'])}, {'email:e1', 'meeting:7'})

    def test_it_goes_by_route_status_and_part_of_not_by_the_message(self):
        class Reworded(FakeCRM):
            def get(self, path, params=None):
                if path.endswith('/feed'):
                    error = a.SourceError('salesflare', 403, route='/accounts/{id}/feed')
                    error.reason = 'other'
                    raise error
                answer = super().get(path, params)
                return {**answer, 'part_of': True} if isinstance(answer, dict) else answer
        self.run_to_completion(Reworded())
        self.assertTrue(a.salesflare_progress(ACCOUNT, self.store.checkpoint('work-crm'))['feed_off'])

    def test_a_round_with_some_refused_and_some_read_goes_on_as_before(self):
        crm = self.team_off(off=False)  # 20 says the key's user is part of it, and its feed is refused all the same
        refusing = crm.get

        def get(path, params=None):
            if path == '/accounts/20/feed':
                crm.calls.append((path, dict(params or {})))
                raise a.SourceError('salesflare', 403, route='/accounts/{id}/feed')
            return refusing(path, params)
        crm.get = get
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        self.assertNotIn('feed_off', state)
        self.assertEqual((state['last_round']['read'], state['last_round']['no_access']), (1, 1))
        self.assertEqual({r['source_id'] for r in self.store.events(['work-crm'])}, {'email:e1'})
        view = a.salesflare_progress(ACCOUNT, state)
        self.assertEqual((view['feed_off'], view['no_access_all'], view['no_access']), (False, False, 1))
        crm.calls.clear()
        self.run_to_completion(crm)  # the next round asks the refused account again, not the one it read
        self.assertEqual(set(self.feeds_asked(crm)), {'/accounts/20/feed'})

    def test_accounts_the_key_is_not_part_of_stay_a_per_account_refusal(self):
        crm = self.team_off(off=False, outsider={10, 20})
        with self.assertLogs(a.LOG, 'WARNING') as logged:
            self.run_to_completion(crm)
        self.assertIn('salesflare round opened no account', logged.output[-1])
        self.assertNotIn('feed off for team', ' '.join(logged.output))
        state = self.store.checkpoint('work-crm')
        self.assertNotIn('feed_off', state)
        view = a.salesflare_progress(ACCOUNT, state)
        self.assertEqual((view['feed_off'], view['no_access_all']), (False, True))  # the card asks for another key, as before
        crm.calls.clear()
        self.run_to_completion(crm)
        self.assertEqual({path for path in self.feeds_asked(crm)}, {'/accounts/10/feed', '/accounts/20/feed'})
        # One the key is part of and one it isn't, both refused: not every account says "team", so nothing changes
        mixed = self.team_off(off=True, outsider={20})
        self.run_to_completion(mixed)
        self.assertNotIn('feed_off', self.store.checkpoint('work-crm'))

    def refuses(self, crm, *closed, status=403):
        """crm, with the feed of these accounts refused though the key's user is part of them (not about the team)."""
        answers = crm.get

        def get(path, params=None):
            if path.endswith('/feed') and int(path.split('/')[2]) in closed:
                crm.calls.append((path, dict(params or {})))
                raise a.SourceError('salesflare', status, route='/accounts/{id}/feed')
            return answers(path, params)
        crm.get = get
        return crm

    def more_accounts(self, crm, count, first=1000):
        for n in range(count):
            crm.accounts[first + n] = {'id': first + n, 'name': f'Co {n}', 'domain': f'co{n}.example',
                                       'last_email_date': iso(1 + n / 100), 'last_meeting_date': None, 'customers': []}
        return range(first, first + count)

    def test_a_round_of_one_refused_account_is_not_a_key_that_opens_none(self):
        # What the card showed: a lean round of one account, refused, then a full round that opens 19 of its first 20
        state = {'watermark': iso(1), 'inaccessible_accounts': [999], 'seen': {'last_email_date': {str(n): iso(1) for n in range(19)}},
                 'last_round': {'at': iso(1), 'accounts': 1, 'read': 0, 'no_access': 1, 'refused': 1, 'set_aside': 0},
                 'window': {'accounts': 276, 'pending': list(range(256)), 'until': iso(0), 'full': True, 'read': 19,
                            'no_access': [999], 'refused': 1}}
        view = a.salesflare_progress(ACCOUNT, state)
        self.assertEqual((view['no_access_all'], view['feed_off'], view['no_access'], view['accounts_read']), (False, False, 1, 19))
        # Between the rounds too, and while the next one has opened nothing yet: what opened lately proves the key
        self.assertFalse(a.salesflare_progress(ACCOUNT, {**state, 'window': None})['no_access_all'])
        unread = {**state['window'], 'read': 0, 'no_access': list(range(12)), 'pending': list(range(264))}
        self.assertFalse(a.salesflare_progress(ACCOUNT, {**state, 'window': unread})['no_access_all'])
        # Nothing ever opened: it stays a key that opens none, until this round opens one
        never = {**state, 'seen': {}}
        self.assertTrue(a.salesflare_progress(ACCOUNT, {**never, 'window': None})['no_access_all'])
        self.assertTrue(a.salesflare_progress(ACCOUNT, {**never, 'window': unread})['no_access_all'])
        self.assertFalse(a.salesflare_progress(ACCOUNT, never)['no_access_all'])

    def test_a_refused_account_asked_again_on_its_own_changes_nothing(self):
        # A refused account keeps its place in the list, so the next round is that one account: refused again. Unless the
        # key's user isn't on it (part_of false): then it isn't asked again until the list says they are, or a full round.
        for crm in (FakeCRM(forbidden={20}), self.refuses(self.team_off(off=False), 20), self.refuses(FakeCRM(), 20, status=404)):
            self.store.commit_page('work-crm', {}, [], record_sync=False)
            self.run_to_completion(crm)
            for _ in range(3):
                crm.calls.clear()
                with self.assertLogs(a.LOG, 'INFO') as logged:
                    self.run_to_completion(crm)
                outsider = bool(crm.forbidden)
                self.assertEqual(set(self.feeds_asked(crm)), set() if outsider else {'/accounts/20/feed'})  # never the whole week
                self.assertNotIn('/accounts/20', {p for p, _ in crm.calls} if outsider else set())
                self.assertNotIn('opened no account', ' '.join(logged.output))
                self.assertNotIn('feed off', ' '.join(logged.output))
                state = self.store.checkpoint('work-crm')
                self.assertNotIn('feed_off', state)
                view = a.salesflare_progress(ACCOUNT, state)
                self.assertEqual((view['no_access_all'], view['feed_off'], view['no_access'], view['accounts_read']), (False, False, 1, 1))

    def test_many_accounts_without_access_stay_without_access(self):
        crm = FakeCRM()
        crm.forbidden = set(self.more_accounts(crm, 12))
        self.run_to_completion(crm)
        crm.calls.clear()
        self.run_to_completion(crm)  # the key's user isn't on the 12: not asked again until they are
        self.assertEqual(self.feeds_asked(crm), [])
        state = self.store.checkpoint('work-crm')
        self.assertEqual((state['last_round']['accounts'], state['last_round']['read']), (14, 2))  # the round that read them
        view = a.salesflare_progress(ACCOUNT, state)
        self.assertEqual((view['no_access_all'], view['no_access'], view['accounts_read']), (False, 12, 2))
        crm.forbidden.discard(min(crm.forbidden))  # the owner was added to one: the list says so, and it is read
        crm.calls.clear()
        self.run_to_completion(crm)
        self.assertEqual(len(set(self.feeds_asked(crm))), 1)
        state = self.store.checkpoint('work-crm')
        state['next_full'] = 0  # the weekly round asks all the others again
        self.store.commit_page('work-crm', state, [], record_sync=False)
        crm.calls.clear()
        self.run_to_completion(crm)
        self.assertEqual(len({p for p in self.feeds_asked(crm)} & {f'/accounts/{i}/feed' for i in crm.forbidden}), 11)

    def test_without_access_outlives_a_round_that_did_not_ask_them(self):
        crm = FakeCRM(forbidden={20})
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        state['marks'] = {field: {'at': iso(1.5), 'id': None} for field in state['marks']}  # Globex dropped below the list
        self.store.commit_page('work-crm', state, [], record_sync=False)
        crm.accounts[10]['last_email_date'] = iso(0)
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        self.assertEqual(state['last_round']['no_access'], 0)
        self.assertEqual(a.salesflare_progress(ACCOUNT, state)['no_access'], 1)

    def test_a_full_round_that_opens_nothing_says_so_whatever_opened_before(self):
        for crm, feed_off in ((FakeCRM(), False), (self.team_off(off=False), True)):
            self.store.commit_page('work-crm', {}, [], record_sync=False)
            self.run_to_completion(crm)
            crm.forbidden, crm.off = ({10, 20}, True) if not feed_off else (set(), True)
            self.store.commit_page('work-crm', {**self.store.checkpoint('work-crm'), 'next_full': 0}, [], record_sync=False)
            with self.assertLogs(a.LOG, 'WARNING') as logged:
                self.run_to_completion(crm)
            self.assertIn('salesflare round opened no account', ' '.join(logged.output))
            view = a.salesflare_progress(ACCOUNT, self.store.checkpoint('work-crm'))
            self.assertEqual((view['no_access_all'], view['feed_off']), (not feed_off, feed_off))
            if not feed_off:
                self.run_to_completion(crm)  # and the small rounds after it keep saying so
                self.assertTrue(a.salesflare_progress(ACCOUNT, self.store.checkpoint('work-crm'))['no_access_all'])

    def test_a_key_that_stops_opening_accounts_is_seen_before_the_weekly_round(self):
        crm = FakeCRM()
        ids = self.more_accounts(crm, 12)
        self.run_to_completion(crm)
        shut = list(ids)[:9]
        crm.forbidden = set(ids) | {10, 20}
        for n, crm_id in enumerate(ids):  # one changed account a round
            crm.accounts[crm_id]['last_email_date'] = iso(0.5 - n / 100)
            self.run_to_completion(crm)
            view = a.salesflare_progress(ACCOUNT, self.store.checkpoint('work-crm'))
            self.assertEqual(view['no_access_all'], n >= 9, n)  # ten that opened before, none opened in between
        crm.forbidden = set(shut)
        self.run_to_completion(crm)
        view = a.salesflare_progress(ACCOUNT, self.store.checkpoint('work-crm'))
        self.assertEqual((view['no_access_all'], view['no_access']), (False, 9))  # one opened again: the key works

    def test_a_team_feed_switched_off_is_seen_before_the_weekly_round(self):
        crm = self.team_off(off=False)
        ids = self.more_accounts(crm, 10)
        self.run_to_completion(crm)
        crm.off = True
        for n, crm_id in enumerate(ids):
            crm.accounts[crm_id]['last_email_date'] = iso(0.5 - n / 100)
            self.run_to_completion(crm)
        self.assertTrue(a.salesflare_progress(ACCOUNT, self.store.checkpoint('work-crm'))['feed_off'])

    def test_a_feed_off_saved_for_one_refused_account_comes_right_by_itself(self):
        # What an earlier version left: one account's round switched the feed off, while others were read before it
        crm = self.refuses(self.team_off(off=False), 20)
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        state.pop('opened', None)  # a state from before this was kept
        state['feed_off'] = {field: a.now() for field in ('since', 'checked', 'warned')}
        state['last_round'] = {'at': iso(0), 'accounts': 1, 'read': 0, 'no_access': 1, 'refused': 1, 'set_aside': 0}
        self.store.commit_page('work-crm', state, [], record_sync=False)
        view = a.salesflare_progress(ACCOUNT, state)
        self.assertEqual((view['feed_off'], view['no_access_all']), (False, False))
        crm.accounts[10]['last_email_date'] = iso(0)
        crm.calls.clear()
        self.run_to_completion(crm)  # right away, not at a re-check
        self.assertIn('/accounts/10/feed', self.feeds_asked(crm))
        state = self.store.checkpoint('work-crm')
        self.assertNotIn('feed_off', state)
        # One that was real: the round it starts asks them all, and the card says it again
        crm.off = True
        self.store.commit_page('work-crm', {**state, 'feed_off': {field: a.now() for field in ('since', 'checked', 'warned')}}, [], record_sync=False)
        self.run_to_completion(crm)
        self.assertTrue(a.salesflare_progress(ACCOUNT, self.store.checkpoint('work-crm'))['feed_off'])
        crm.calls.clear()
        self.run_to_completion(crm)
        self.assertEqual(crm.calls, [])

    def test_a_changed_key_starts_afresh(self):
        crm = FakeCRM()
        crm.key_fingerprint = lambda: 'a' * 64
        self.run_to_completion(crm)
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        self.assertGreater(state['next_full'], 0)
        self.assertNotIn('a' * 9, a.json.dumps(state))  # a mark, not the fingerprint
        crm.key_fingerprint, crm.forbidden = (lambda: 'b' * 64), {10, 20}  # another key, which opens none
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        self.assertTrue(a.salesflare_progress(ACCOUNT, state)['no_access_all'])
        crm.key_fingerprint, crm.forbidden = (lambda: 'c' * 64), set()  # and one that opens them
        a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        self.assertFalse(a.salesflare_progress(ACCOUNT, self.store.checkpoint('work-crm'))['no_access_all'])
        # A state from before the mark: the key it is first seen with is the one it has
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        state.pop('key_mark')
        self.store.commit_page('work-crm', state, [], record_sync=False)
        crm.calls.clear()
        self.run_to_completion(crm)
        self.assertEqual(self.feeds_asked(crm), [])

    def test_one_read_after_a_team_refusal_clears_it_and_the_round_goes_on(self):
        crm = self.team_off()
        self.run_to_completion(crm)
        self.assertTrue(self.store.checkpoint('work-crm')['feed_off'])
        crm.off = False  # Salesflare support switched it on
        a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        self.assertEqual(self.store.events(['work-crm']), [])  # not asked before the next re-check
        self.an_hour_later()
        with self.assertLogs(a.LOG, 'INFO') as logged:
            self.run_to_completion(crm)
        self.assertIn('salesflare feed on again account=work-crm', ' '.join(logged.output))
        self.assertNotIn('feed off for team', ' '.join(logged.output))
        state = self.store.checkpoint('work-crm')
        self.assertNotIn('feed_off', state)
        self.assertEqual({r['source_id'] for r in self.store.events(['work-crm'])}, {'email:e1', 'meeting:7'})
        view = a.salesflare_progress(ACCOUNT, state)
        self.assertEqual((view['feed_off'], view['no_access_all'], view['no_access'], view['last_round']['read']), (False, False, 0, 2))
        asked = len(self.feeds_asked(crm))
        crm.accounts[10]['last_email_date'] = iso(0)  # a new email
        self.run_to_completion(crm)  # and the next round reads as usual, without waiting an hour
        self.assertGreater(len(self.feeds_asked(crm)), asked)

    def test_a_recheck_reads_the_whole_week_so_nothing_from_the_gap_is_missed(self):
        crm = self.team_off()
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        self.assertTrue(state['watermark'])  # an incremental round would start six hours before this
        crm.off = False
        self.an_hour_later()
        a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        window = self.store.checkpoint('work-crm')['window']
        self.assertTrue(window['full'])
        self.assertLess(a.dt.datetime.fromisoformat(window['since']), NOW - a.dt.timedelta(days=6))

    def test_restart_sync_rechecks_a_team_refusal_right_away_once(self):
        crm = self.team_off()
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        state['next_full'] = 0  # what Restart sync on the card leaves (connector_sync)
        self.store.commit_page('work-crm', state, [], record_sync=False)
        crm.calls.clear()
        a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        self.assertEqual(len(self.feeds_asked(crm)), 1)
        crm.calls.clear()
        a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        self.assertEqual(crm.calls, [])  # still off: back to the slow pace

    def test_a_403_body_message_is_kept_only_as_plain_words(self):
        from machine.sources import salesflare as sf
        import io

        def refused(body):
            return sf.refusal_message(sf.urllib.error.HTTPError('https://crm.example/x', 403, 'Forbidden', {}, io.BytesIO(body)))
        self.assertEqual(refused(b'{"statusCode":403,"error":"Forbidden","message":"Forbidden"}'), 'Forbidden')
        self.assertEqual(refused(b'{"message":"User 42 is not part of account"}'), 'other')
        self.assertEqual(refused(b'{"message":"someone@example.com"}'), 'other')
        self.assertEqual(refused(b'{}'), 'none')
        self.assertEqual(refused(b'<html>'), 'unreadable')
        source = sf.Salesflare({}, {**ACCOUNT, 'credential': 'salesflare', 'credential_variable': 'K'})
        error = sf.urllib.error.HTTPError('https://crm.example/accounts/7/feed', 403, 'Forbidden', {},
                                          io.BytesIO(b'{"message":"Forbidden"}'))
        with patch('machine.sources.salesflare.credential', return_value='K=secret'), \
                patch('machine.sources.salesflare.urllib.request.urlopen', side_effect=error), \
                self.assertRaises(sf.SourceError) as raised:
            source.get('/accounts/7/feed', {'types': 'email'})
        self.assertEqual((raised.exception.status, raised.exception.route, raised.exception.reason),
                         (403, '/accounts/{id}/feed', 'Forbidden'))


if __name__ == '__main__':
    unittest.main()
