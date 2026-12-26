"""Read card-related board actions with GET only; never mark a board viewed.

One board per account. Signed in with Trello: the hosting control plane's Trello app "The Machine" asks Trello for
scope read, expiration never (its cloud/trello.py), and the owner picks the board on the way back. Hosted Machines
start it on their account page or the dashboard; a paired self-hosted one from its dashboard (machine/fleet/core.py connect_start),
the token then sealed for it alone. The credential file holds {"key", "token"}: the app's API key (public by Trello's
design) and the token, loaded exclusively through helpers.credential. A token alone with the key in the account's
api_key, as connected before sign-in, still works.
The initial import is bounded by bootstrap_days (default seven).
"""
import copy
import datetime as dt
import html
import http.client
import json
import re
import urllib.error
import urllib.parse
import urllib.request

from machine import i18n
from machine.text import without_tags

KINDS = {'trello.action': 'Trello'}
# How each kind reads in the message viewer (email, chat, notification or card) and the app its link opens in
# (machine/store/message_view.py; docs/adding-a-source.md, "How a message reads")
VIEWS = {'trello.action': 'card'}
APP = 'Trello'
SETUP = {
    'label': 'Trello',
    'account': {'id': 'trello', 'service': 'trello', 'transport': 'api',
                'boundary': 'work', 'credential': 'trello', 'poll_seconds': 300},
    'ask': [('board', 'Trello board URL or board ID (one board per connection)')],
    # What Sign in with Trello answers with: the app's key and the read-only token, as JSON. Never typed by the owner.
    'secret': 'Trello token',
    # Signed in at the hosting control plane (hosted: its account page; self-hosted: paired, from Connections, + Add)
    'account_page': 'source-trello',
    'note': 'Sign in with Trello from Connections, + Add, then pick the board. It only reads.',
    'what': 'Card changes, comments and activity on one Trello board.',
    'hints': {'trello_http:HTTP_401': 'Trello turned the sign-in down; sign in with Trello again',
              'trello_credential_unavailable': 'Trello needs a sign-in; sign in with Trello again'}}
LIMIT = 1000
PAGES = 5
ID = r'[0-9a-f]{24}'


def timestamp(value, helpers):
    try:
        parsed = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
        if parsed.tzinfo is None:
            raise ValueError
        return parsed.astimezone(dt.timezone.utc)
    except (ValueError, TypeError, AttributeError):
        raise helpers.SourceError('trello_invalid_timestamp') from None


def board_id(value, helpers):
    if isinstance(value, str):
        match = re.fullmatch(r'https://trello\.com/b/([A-Za-z0-9]{8})(?:/[^?#]*)?/?(?:\?[^#]*)?(?:#.*)?', value)
        value = match[1] if match else value
        if re.fullmatch(ID + r'|[A-Za-z0-9]{8}', value):
            return value
    raise helpers.SourceError('trello_invalid_board')


class Source:
    def __init__(self, config, account, helpers):
        self.helpers = helpers
        self.board = board_id(account.get('board'), helpers)
        try:
            raw = helpers.credential(config, account.get('credential', 'trello'))
            if raw.lstrip().startswith('{'):
                secret = json.loads(raw)
                key, token = secret['key'], secret['token']
            else:
                key, token = account.get('api_key'), raw.strip()
            if not all(isinstance(v, str) and re.fullmatch(r'[A-Za-z0-9_-]+', v) for v in (key, token)):
                raise ValueError
        except (ValueError, TypeError, KeyError):
            raise helpers.SourceError('trello_credential_unavailable') from None
        self.headers = {'Accept': 'application/json', 'User-Agent': 'TheMachine/1',
                        'Authorization': f'OAuth oauth_consumer_key="{key}", oauth_token="{token}"'}

    def get(self, actions=False, params=None):
        # No configurable host or arbitrary paths: credentials only go to Trello.
        url = 'https://api.trello.com/1/boards/' + self.board + ('/actions' if actions else '')
        if params:
            url += '?' + urllib.parse.urlencode(params)
        try:
            request = urllib.request.Request(url, headers=self.headers, method='GET')
            with urllib.request.urlopen(request, timeout=30) as response:
                raw = response.read(10_000_001)
            if len(raw) > 10_000_000:
                raise self.helpers.SourceError('trello_response_too_large')
            return json.loads(raw)
        except urllib.error.HTTPError as error:
            retry = error.headers.get('Retry-After', '') if error.headers else ''
            delay = min(3600, max(1, int(retry))) if retry.isdigit() else (60 if error.code == 429 else None)
            raise self.helpers.SourceError('trello_http', error.code, retry_after=delay) from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            raise self.helpers.SourceError('trello_network') from None
        except (ValueError, UnicodeError):
            raise self.helpers.SourceError('trello_invalid_json') from None

    def verify(self):
        board = self.get(params={'fields': 'id,name,shortLink'})
        if not isinstance(board, dict) or not re.fullmatch(ID, str(board.get('id', ''))):
            raise self.helpers.SourceError('trello_invalid_board_response')
        if self.board not in (board['id'], board.get('shortLink')):
            raise self.helpers.SourceError('account_identity_mismatch')
        return board


def plain(value):
    text = html.unescape(without_tags(str(value), ''))
    # Do not collect explicitly labeled passwords or one-time codes in comments.
    return re.sub(r'(?i)\b(password|passcode|one[- ]time code|verification code|otp)\s*[:=]\s*\S+',
                  r'\1: [omitted]', text)


def stored_fields(body):
    """The fields of a stored action (event's lines): {'Action', 'Board', 'text', 'listAfter': {...}, ...}."""
    found, last = {}, None
    for line in str(body or '').split('\n'):
        field = re.match(r'([A-Za-z]+): ?(.*)', line)
        # after a comment's text only Trello's own data starts a field: "Note: call them" is still the comment
        if field and field[1] not in found and (last != 'text' or field[2][:1] in ('{', '[') or field[1] == 'dateLastEdited'):
            last = field[1]
            found[last] = field[2]
        elif last:  # a comment of several lines
            found[last] += '\n' + line
    for key, value in found.items():
        if value[:1] == '{':
            try:
                found[key] = json.loads(value)
            except ValueError:
                found[key] = {}
    return found


def read_as(kind, title, body, metadata):
    """How an action reads in the message viewer: what happened in plain words, on which board. Never Trello's own action
    name, its ids or its data."""
    f = stored_fields(body)
    if 'Action' not in f:
        return {}
    name = lambda key: str((f.get(key) if isinstance(f.get(key), dict) else {}).get('name') or '').strip()
    action, old = str(f['Action']).strip(), f.get('old') if isinstance(f.get('old'), dict) else {}
    if action == 'commentCard':
        said = str(f.get('text') or '')
    elif name('listBefore') and name('listAfter'):
        said = i18n.t('Moved from {} to {}', name('listBefore'), name('listAfter'))
    elif action == 'createCard':
        said = i18n.t('Added to {}', name('list')) if name('list') else i18n.t('Added to the board')
    elif action == 'updateCheckItemStateOnCard' and name('checkItem'):
        done = f['checkItem'].get('state') == 'complete'
        said = i18n.t('Checked off: {}', name('checkItem')) if done else i18n.t('Unchecked: {}', name('checkItem'))
    elif action == 'addAttachmentToCard' and name('attachment'):
        said = i18n.t('Attached: {}', name('attachment'))
    elif action == 'addMemberToCard' and name('member'):
        said = i18n.t('Added {}', name('member'))
    elif action == 'removeMemberFromCard' and name('member'):
        said = i18n.t('Removed {}', name('member'))
    elif action == 'addChecklistToCard' and name('checklist'):
        said = i18n.t('Checklist added: {}', name('checklist'))
    elif action == 'deleteCard':
        said = i18n.t('Deleted')
    elif 'closed' in old:
        said = i18n.t('Back on the board') if old['closed'] else i18n.t('Archived')
    elif 'due' in old:
        said = i18n.t('The due date changed')
    elif 'desc' in old:
        said = i18n.t('The description changed')
    elif old.get('name'):
        said = i18n.t('Renamed from {}', str(old['name']))
    else:
        said = i18n.t('Changed')
    board = str(f.get('Board') or '').strip()
    return {'body': said.strip(), **({'card': {'ref': board}} if board else {})}


def event(account, item, board, helpers):
    data = item['data']
    card = data.get('card')
    if not isinstance(card, dict) or not card.get('id'):
        return None  # Board/list-only activity is not a card update.
    actor = item.get('memberCreator') or {}
    kind = item['type']
    lines = [f"Action: {kind}", f"Board: {board.get('name', '')}"]
    for field, value in data.items():
        if field not in ('board', 'card'):
            lines.append(f'{field}: ' + (json.dumps(value, ensure_ascii=False, sort_keys=True)
                                         if isinstance(value, (dict, list)) else str(value)))
    member = data.get('member') if isinstance(data.get('member'), dict) else {}
    if kind == 'addMemberToCard' and member.get('name'):  # Trello's way to assign a card, which its own words don't say
        lines.insert(0, f"Assigned: this card was given to {member['name']}: a to-do for them, what its title says")
    link = card.get('shortLink')
    url = 'https://trello.com/c/' + (link if isinstance(link, str) and re.fullmatch(r'[A-Za-z0-9]{8}', link)
                                    else urllib.parse.quote(str(card['id']), safe=''))
    return {'account_id': account['id'], 'source_id': item['id'], 'kind': 'trello.action',
            'occurred_at': timestamp(item['date'], helpers).isoformat(),
            'title': plain(card.get('name') or 'Card update')[:1000],
            'body': plain('\n'.join(lines))[:40000], 'deleted': False,
            'metadata': {'source_url': url, 'board_id': board['id'], 'card_id': card['id'],
                         'action_type': kind, 'card_deleted': kind == 'deleteCard',
                         'from': actor.get('id', ''), 'sender_display': plain(actor.get('fullName') or actor.get('username') or '')}}


def page(source, window, helpers):
    items = source.get(True, {'filter': 'all', 'limit': LIMIT, 'since': window['since'],
                              'before': window.get('cursor') or window['until']})
    if not isinstance(items, list) or len(items) > LIMIT:
        raise helpers.SourceError('trello_invalid_page')
    previous = None
    for item in items:
        if (not isinstance(item, dict) or not re.fullmatch(ID, str(item.get('id', '')))
                or not isinstance(item.get('data'), dict) or not isinstance(item.get('type'), str)):
            raise helpers.SourceError('trello_invalid_action')
        stamp = timestamp(item.get('date'), helpers)
        if (previous and stamp > previous) or not (timestamp(window['since'], helpers) <= stamp <= timestamp(window['until'], helpers)):
            raise helpers.SourceError('trello_invalid_page')
        previous = stamp
    if items and window.get('cursor') and items[-1]['id'] >= window['cursor']:
        raise helpers.SourceError('trello_invalid_cursor')
    return items


def sync(store, config, account, helpers):
    source = Source(config, account, helpers)
    board = source.verify()
    state = copy.deepcopy(store.checkpoint(account['id']) or {})
    now = timestamp(helpers.now(), helpers)

    def fresh(since=None):
        start = timestamp(since, helpers) - dt.timedelta(seconds=1) if since else now - dt.timedelta(days=int(config.get('bootstrap_days', 7)))
        return {'since': start.isoformat(), 'until': now.isoformat()}

    window = state.get('catchup') or fresh(state.get('since'))
    count = read = 0
    reset = False
    for _ in range(PAGES):
        try:
            items = page(source, window, helpers)
        except helpers.SourceError as error:
            if error.status == 400 and window.get('cursor') and not reset:
                # A rejected continuation must not strand the source indefinitely.
                window, reset = {k: v for k, v in window.items() if k != 'cursor'}, True
                items = page(source, window, helpers)
            else:
                raise
        events = [e for e in (event(account, item, board, helpers) for item in reversed(items)) if e]
        read += len(items)
        count += len(events)
        more = len(items) == LIMIT
        if more:
            window['cursor'] = items[-1]['id']
            state['catchup'] = window
        else:
            state['since'] = window['until']
            state.pop('catchup', None)
        state.update(coverage_complete=not more,
                     coverage='Older Trello actions are still being collected.' if more else 'Trello board actions caught up.')
        store.commit_page(account['id'], state, events)
        if not more:
            break
    return {'mode': 'incremental', 'events': count, 'read': read, 'more': more}


def check(config, account, helpers):
    """Probe board access and parse a recent page, without storing anything. Names the connection after its board
    (display_name, kept once set) so its card reads like the others, never the account id."""
    source = Source(config, account, helpers)
    board = source.verify()
    if not account.get('display_name'):
        account['display_name'] = plain(board.get('name') or '')[:200] or 'Trello board'
    now = timestamp(helpers.now(), helpers)
    window = {'since': (now - dt.timedelta(days=int(config.get('bootstrap_days', 7)))).isoformat(),
              'until': now.isoformat()}
    for item in page(source, window, helpers):
        event(account, item, board, helpers)
