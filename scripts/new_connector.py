"""Start a connector: writes connectors/<service>.py, tests/test_connector_<service>.py and docs/help/<service>.md from a
small read-only template, then lists what is left to do. See docs/submitting-a-connector.md.

    python3 scripts/new_connector.py acme --name "Acme"
"""
import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent

CONNECTOR = '''"""{name} connector: reads {name} items as events. Made with scripts/new_connector.py: replace every TODO.

Config: {{"id": "{service}", "service": "{service}", "transport": "api", "boundary": "work", "credential": "{service}",
         "poll_seconds": 900}}

The credential is an access token. When {name} has OAuth, a maintainer registers The Machine's app and its hosted
sign-in hands the token in as this same credential (docs/submitting-a-connector.md). It only reads.
"""
import hashlib
import json
import urllib.error
import urllib.parse
import urllib.request

API = 'https://api.example.com/v1'  # TODO: {name}'s API
KINDS = {{'{service}.item': '{name}'}}
VIEWS = {{'{service}.item': 'card'}}
APP = '{name}'
SETUP = {{'label': '{name}', 'what': 'TODO: one short line on what it reads.',
         'account': {{'id': '{service}', 'service': '{service}', 'transport': 'api', 'boundary': 'work',
                     'credential': '{service}', 'poll_seconds': 900}},
         'secret': '{name} access token',
         'hints': {{'{service}_unauthorized': '{name} did not accept that token'}}}}


def get(path, token, SourceError):
    """One read-only GET of the API, as JSON. Errors carry a short label and the HTTP status, never content."""
    request = urllib.request.Request(API + path, headers={{'Authorization': 'Bearer ' + token, 'Accept': 'application/json'}})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read(5_000_000) or b'null')
    except urllib.error.HTTPError as error:
        if error.code in (401, 403):
            raise SourceError('{service}_unauthorized', error.code) from None
        raise SourceError('{service}_http', error.code, retry_after=3600 if error.code == 429 else None) from None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        raise SourceError('{service}_network') from None


def item_event(account, item, helpers):
    """One API item as an event. TODO: map {name}'s fields."""
    if not item.get('id') or not item.get('updated_at'):
        raise helpers.SourceError('{service}_invalid_item')
    return {{'account_id': account['id'],
            'source_id': hashlib.sha256(str(item['id']).encode()).hexdigest(),
            'kind': '{service}.item',
            'occurred_at': item['updated_at'],
            'title': str(item.get('title') or 'Untitled')[:1000],
            'body': str(item.get('text') or '')[:40000],
            'metadata': {{'source_url': item.get('url') or ''}},
            'deleted': bool(item.get('deleted'))}}


def sync(store, config, account, helpers):
    state = store.checkpoint(account['id']) or {{}}
    token = helpers.credential(config, account.get('credential', '{service}'))
    # TODO: the first read takes only a recent window; page with a cursor when there is more (docs/adding-a-source.md)
    page = get('/items?' + urllib.parse.urlencode({{'updated_since': state.get('since', '')}}), token, helpers.SourceError)
    skipped = helpers.Skips('{service}_invalid_item')
    events = [event for event, _ in skipped.every((page or {{}}).get('items') or [], lambda item: item_event(account, item, helpers))]
    skipped.check().note(state)
    if events:
        state['since'] = max(event['occurred_at'] for event in events)
    state.update(mode='incremental', coverage_complete=True)
    store.commit_page(account['id'], state, events)
    return {{'mode': 'incremental', 'events': len(events), 'skipped': sum(skipped.values())}}


def check(config, account, helpers):
    """Setup's read-only probe: one read, no events, no checkpoint. TODO: the call that says whose account it is."""
    get('/me', helpers.credential(config, account.get('credential', '{service}')), helpers.SourceError)
'''

TEST = '''"""{name} connector: made-up fixtures only, never the network."""
import io
from pathlib import Path
import tempfile
import unittest
import urllib.error
from unittest.mock import patch

from connectors import {service}
from machine import main
from machine.sources.connectors import CONNECTOR_HELPERS
from machine.sources import reading as sources

ACCOUNT = {{'id': '{service}', 'service': '{service}', 'transport': 'api', 'boundary': 'work', 'credential': '{service}'}}
PAGE = {{'items': [{{'id': 'item-1', 'title': 'Example item', 'text': 'Made-up text.',
                    'updated_at': '2026-12-01T09:00:00+00:00', 'url': 'https://example.com/items/1'}}]}}


class Connector(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = main.Store(Path(self.tmp.name) / 'test.sqlite3')
        token = Path(self.tmp.name) / 'token'
        token.write_text('fake-token')
        self.config = {{'credentials': {{'{service}': str(token)}}}}

    def read(self, page):
        with patch.object({service}, 'get', return_value=page):
            return {service}.sync(self.store, self.config, ACCOUNT, CONNECTOR_HELPERS)

    def test_items_are_stored_once_and_rereads_add_nothing(self):
        self.assertEqual(self.read(PAGE)['events'], 1)
        self.read(PAGE)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*), max(version) FROM events').fetchone()[:], (1, 1))
        self.assertEqual(self.store.checkpoint('{service}')['since'], '2026-12-01T09:00:00+00:00')

    def test_an_item_it_cannot_take_is_counted_not_fatal(self):
        result = self.read({{'items': [*PAGE['items'], {{'id': 'item-2'}}]}})
        self.assertEqual((result['events'], result['skipped']), (1, 1))

    def test_a_refused_token_is_a_source_error_with_a_safe_label(self):
        refused = urllib.error.HTTPError({service}.API, 401, 'Unauthorized', {{}}, io.BytesIO(b''))
        with patch('urllib.request.urlopen', side_effect=refused), self.assertRaises(sources.SourceError) as caught:
            {service}.sync(self.store, self.config, ACCOUNT, CONNECTOR_HELPERS)
        self.assertEqual((caught.exception.category, caught.exception.status), ('{service}_unauthorized', 401))
'''

HELP = '''---
title: {name}
area: connections
summary: TODO one line on what it brings in.
covers: connector:{service}
code: connectors/{service}.py
---
## What it reads

TODO: what it reads, and how often.

## What it can do

Nothing. It only reads.

## Connect it

1. In the dashboard, open **Connections**, then **+ Add**, and pick {name}. On your own computer, you can also run `assistant connect {service}`.
2. TODO: the steps.

## Remove it

In the dashboard: **Connections**, open {name}, **Details**, then **Disconnect**.
'''

LEFT = '''Written:
  {files}

Left to do (docs/submitting-a-connector.md has the checklist):
  - Fill in the TODOs, then read docs/adding-a-source.md for paging, history and the event fields.
  - machine/services.py and machine/kinds.py: a row for '{service}' and '{service}.item'.
  - tests/test_message_view.py: a made-up '{service}.item' message in SAMPLES.
  - dashboard/logos/mono/{service}.svg, its key in MONO (dashboard/todos-logos.js) and a line in its NOTICE.md.
  - error_words.py: '{service}' in SERVICES (and new error labels, as test_error_codes.py says).
  - docs/sources.md: a row and a section; docs/architecture.md: the name in the diagram's plugin list.
  - i18n: python3 scripts/i18n_extract.py --add, then --sort.
  - Run the checks: see "Run the checks" in docs/submitting-a-connector.md.'''


def files(service, name):
    return {f'connectors/{service}.py': CONNECTOR, f'tests/test_connector_{service}.py': TEST,
            f'docs/help/{service.replace("_", "-")}.md': HELP}


def main(argv=None, root=ROOT):
    parser = argparse.ArgumentParser(description='Start a read-only connector from the template.')
    parser.add_argument('service', help="the service's name as a Python module: lowercase letters, digits and _")
    parser.add_argument('--name', help='its name on screen (default: the service, capitalized)')
    args = parser.parse_args(argv)
    if not re.fullmatch(r'[a-z][a-z0-9_]{1,30}', args.service):
        parser.error('the service is lowercase letters, digits and _, starting with a letter (up to 31)')
    name = (args.name or args.service.replace('_', ' ').title()).strip()
    if not re.fullmatch(r'[\w .&+-]{1,40}', name):  # nothing that could end a string in the template
        parser.error('the name is a plain name of up to 40 characters')
    planned = files(args.service, name)
    there = [path for path in planned if (root / path).exists()]
    if there:
        parser.error('already there: ' + ', '.join(there))
    for path, template in planned.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(template.format(service=args.service, name=name), encoding='utf-8')
    print(LEFT.format(files='\n  '.join(planned), service=args.service))
    return 0


if __name__ == '__main__':
    sys.exit(main())
