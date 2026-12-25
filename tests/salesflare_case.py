"""What the Salesflare tests share (test_salesflare.py, test_salesflare_access.py): a made-up Salesflare and a store of their own."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('salesflare_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

ACCOUNT = {'id': 'work-crm', 'service': 'salesflare', 'email': 'owner@example.com', 'user_id': 1, 'team_id': 1,
           'boundary': 'work:Example', 'api_base': 'https://crm.example', 'app_base': 'https://app.example',
           'accounts_per_batch': 1}
NOW = a.dt.datetime.now(a.dt.timezone.utc)


def iso(hours_ago):
    return (NOW - a.dt.timedelta(hours=hours_ago)).isoformat().replace('+00:00', 'Z')


def listed(crm):
    """(field, offset) of each account list page asked."""
    return [(a.json.loads(q['q'])['rules'][0]['id'].removeprefix('account.'), q['offset'])
            for p, q in crm.calls if p == '/accounts']


class FakeCRM:
    def __init__(self, forbidden=(), opportunities=()):
        self.calls, self.forbidden, self.joined = [], set(forbidden), []
        self.opportunities = set(opportunities)  # (crm_id, pipeline)
        self.accounts = {
            10: {'id': 10, 'name': 'Acme', 'domain': 'acme.com', 'last_email_date': iso(2), 'last_meeting_date': None,
                 'customers': [{'id': 100, 'name': 'Ann Acme', 'email': 'ann@acme.example', 'role': 'CEO'},
                               {'id': 101, 'name': 'Bob Acme', 'email': 'bob@acme.example', 'role': 'CTO'}]},
            20: {'id': 20, 'name': 'Globex', 'domain': 'globex.com', 'last_email_date': iso(500), 'last_meeting_date': iso(5),
                 'customers': [{'id': 200, 'name': 'Gail Globex', 'email': 'gail@globex.example', 'role': 'Buyer'}]},
            30: {'id': 30, 'name': 'Old', 'domain': 'old.com', 'last_email_date': iso(900), 'last_meeting_date': iso(900), 'customers': []},
        }
        self.feeds = {
            (10, 'email'): [
                {'id': 'e1', 'time': iso(2), 'email': {'user_id': 7, 'date': iso(2), 'subject': 'Pricing question',
                    'body': [{'type': 'text/html', 'content': '<p>Can you send a quote?</p>'}],
                    'addresses': {'from': {'name': 'Ann Acme', 'email': 'ann@acme.example'},
                                  'to': [{'name': 'Rep', 'email': 'rep@example.com'}]}}},
                {'id': 'e2', 'time': iso(3), 'email': {'user_id': 7, 'date': iso(3), 'subject': 'Cc owner',
                    'body': [], 'addresses': {'from': {'email': 'bob@acme.example'}, 'to': [{'email': 'rep@example.com'}],
                                              'cc': [{'email': 'OWNER@example.com'}]}}},
                {'id': 'e3', 'time': iso(4), 'email': {'user_id': 1, 'date': iso(4), 'subject': 'Owner mailbox',
                    'body': [], 'addresses': {'from': {'email': 'ann@acme.example'}, 'to': [{'email': 'other@example.com'}]}}},
            ],
            (20, 'meeting-live'): [
                {'id': 7, 'time': iso(5), 'type': 'meeting-live', 'subject': 'Demo', 'notes': '<p>They want SSO by Q1.</p>',
                 'person': {'email': 'rep@example.com'},
                 'participants': [{'id': 200, 'name': 'Gail Globex', 'email': 'gail@globex.example', 'type': 'contact'},
                                  {'id': 3, 'name': 'Rep', 'type': 'user'}]},
                {'id': 8, 'time': iso(6), 'type': 'meeting-live', 'subject': 'No notes', 'notes': '  ', 'participants': []},
            ],
        }

    def profile(self):
        return {'id': 1}

    def get(self, path, params=None):
        self.calls.append((path, dict(params or {})))
        if path == '/accounts':
            # Filtered by one date rule and ordered by ID, as the sync asks; never sorted by the date (heavy on Salesflare).
            assert params['order_by'] == 'id', params
            [rule] = a.json.loads(params['q'])['rules']
            field, lowest = rule['id'].removeprefix('account.'), a.salesflare_time(rule['value'][0])
            assert rule['operator'] == 'greater_or_equal', rule
            rows = sorted(({**r, 'part_of': r['id'] not in self.forbidden} for r in self.accounts.values() if r.get(field)
                           and (a.salesflare_time_or_none(r[field]) or lowest) >= lowest), key=lambda r: r['id'])
            return rows[params['offset']:params['offset'] + params['limit']]
        if path == '/opportunities':
            return [{'id': 1}] if (params['account'], params['pipeline']) in self.opportunities else []
        if path == '/meetings':
            if not getattr(self, 'meetings_api', False):
                raise a.SourceError('salesflare', 404)  # a Salesflare without the list of meetings (production until it ships)
            return self.meetings_list(params)
        crm_id = int(path.split('/')[2])
        if crm_id in self.forbidden and path.endswith('/feed'):
            raise a.SourceError('salesflare', 403)
        if path.endswith('/feed'):
            # Several types: one list, oldest first, the newest `limit` kept (as Salesflare's accountFeed does)
            types = params['types'] if isinstance(params['types'], list) else [params['types']]
            rows = [row for kind in types for row in self.feeds.get((crm_id, kind), [])]
            return sorted(rows, key=lambda row: row.get('time') or '')[-params['limit']:]
        return {**self.accounts[crm_id], 'part_of': crm_id not in self.forbidden}

    def meetings_list(self, params):
        """GET /meetings as Salesflare answers it: the feed's meetings of every account in one list, by start date
        (`after`/`before`), with the accounts each belongs to and its modification date ('modified', else its time)."""
        assert a.json.loads(params['q'])['rules'] == [{'id': 'meeting.type', 'operator': 'in', 'value': ['meeting-live', 'meeting-phone']}]
        after, before = a.salesflare_time(params['after']), a.salesflare_time(params['before'])
        rows = {}
        for (crm_id, kind), items in self.feeds.items():
            for item in items if kind.startswith('meeting') else ():
                at = a.salesflare_time_or_none(item.get('time'))
                if at is None or not after <= at <= before:
                    continue
                row = rows.setdefault(item['id'], {
                    'id': item['id'], 'date': item['time'], 'type': item.get('type'), 'subject': item.get('subject'),
                    'notes': item.get('notes'), 'description': item.get('description'), 'owner': item.get('person'),
                    'modification_date': item.get('modified', item['time']), 'participants': item.get('participants'),
                    'account': []})
                row['account'].append({'id': crm_id, 'name': self.accounts[crm_id]['name']})
        ordered = sorted(rows.values(), key=lambda row: row['id'])
        return ordered[params['offset']:params['offset'] + params['limit']]

    def join_account(self, crm_id):
        self.joined.append(crm_id)
        self.forbidden.discard(crm_id)


class Connected(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')

    def run_to_completion(self, crm):
        for _ in range(40):
            if not a.sync_salesflare(self.store, {}, ACCOUNT, crm)['more']:
                return
        self.fail('sync did not finish')
