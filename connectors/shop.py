"""Shop MCP for shopping and Reorders. Checkout ends at the buyer handoff; no tool here submits payment."""
import http.client
import json
import re
import time
import urllib.parse
import uuid
from pathlib import Path

from machine import i18n
from machine import todo_areas
from machine import kinds

KINDS = {kind: row['name'] for kind, row in kinds.KINDS.items() if row['service'] == 'shop'}
VIEWS = dict.fromkeys(KINDS, 'card')
APP = ''  # an order's links are the store's own pages: "Open original"
SETUP = {
    'label': 'Shop',
    'learn': 'shop',
    'button': 'Sign in with Shop',
    'what': 'Your Shop orders, for Reorders. You pay at checkout.',
    'account': {'id': 'personal-shop', 'service': 'shop', 'transport': 'api', 'boundary': 'personal:me',
                'signals': False},
    'errors': {'shop_signin': ('Shop didn’t accept that sign-in', 'sign in with Shop again')},
}

MCP = 'https://mcp.shop.com'
ACCOUNTS = 'accounts.shop.app'
CLI_CLIENT = '5c733ab2-1903-400a-891e-7ba20c09e2a3'
SCOPE = 'personal_agent'
PROTOCOL = '2026-07-28'
OPTIONAL = {'search_catalog', 'lookup_catalog', 'get_product', 'create_cart', 'create_checkout'}
SIGNED = {'get_account', 'search_orders'}
MAX_RESPONSE = 2 * 1024 * 1024
TOKEN = re.compile(r'[A-Za-z0-9_.~+/=-]{1,8192}')


class ShopError(Exception):
    """Only fixed error codes escape the connector. Responses can contain credentials and private URLs."""


def client_id(config):
    """The public client is for local personal testing, never a default for a hosted Machine."""
    if config.get('shop_signin') is True and not config.get('manage_url'):
        return config.get('shop_client_id') or CLI_CLIENT
    return None


def enabled(config):
    return bool(client_id(config))


def personal_account(config):
    if not enabled(config):
        return None
    found = [a for a in config.get('accounts', []) if a.get('service') == 'shop' and not a.get('shared')
             and todo_areas.area_of_account(a) == todo_areas.PERSONAL]
    return found[0] if len(found) == 1 else None


def checkout_client(config, area, helpers):
    account = personal_account(config) if area == todo_areas.PERSONAL else None
    return Client(read_grant(config, account, helpers) if account else None)


def request(host, path, body, headers):
    """POST to a fixed HTTPS host, never following redirects with a bearer token or a device code."""
    conn = http.client.HTTPSConnection(host, timeout=5)
    try:
        conn.request('POST', path, body, headers)
        response = conn.getresponse()
        data = response.read(MAX_RESPONSE + 1)
        return response.status, obj(json.loads(data)) if data and len(data) <= MAX_RESPONSE else {}
    except (OSError, http.client.HTTPException, ValueError):
        raise ShopError('shop_unavailable') from None
    finally:
        conn.close()


def obj(value):
    return value if isinstance(value, dict) else {}


def rows(value):
    return (x for x in value if isinstance(x, dict)) if isinstance(value, list) else ()


def url(value):
    """An HTTPS URL with no credentials, unusual port, whitespace, or ambiguous authority."""
    if not isinstance(value, str) or len(value) > 8000 or re.search(r'[\x00-\x20\\\x7f]', value):
        return None
    try:
        parsed = urllib.parse.urlsplit(value)
        if (parsed.scheme == 'https' and parsed.netloc.lower() == parsed.hostname
                and re.fullmatch(r'(?:[a-z0-9-]+\.)+[a-z0-9-]+', parsed.hostname or '')):
            return parsed
    except ValueError:
        pass
    return None


def access(grant):
    grant = obj(grant)
    token, expires = grant.get('access_token'), grant.get('expires_at')
    if (type(expires) in (int, float) and expires > time.time() and isinstance(token, str) and TOKEN.fullmatch(token)
            and SCOPE in str(grant.get('scope', '')).split()):
        return token
    return None


class Client:
    def __init__(self, grant=None):
        self.grant = grant

    def call(self, name, args):
        if name not in OPTIONAL | SIGNED:
            raise ValueError('Unsupported Shop tool')
        token = access(self.grant)
        if name in SIGNED and not token:
            raise ShopError('shop_signin')
        headers = {'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream',
                   'MCP-Protocol-Version': PROTOCOL, 'Mcp-Method': 'tools/call', 'Mcp-Name': name}
        if token:
            headers['Authorization'] = 'Bearer ' + token
        body = json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call',
                           'params': {'name': name, 'arguments': args, '_meta': {
                               'io.modelcontextprotocol/protocolVersion': PROTOCOL,
                               'io.modelcontextprotocol/clientInfo': {'name': 'The Machine', 'version': '1.0.0'},
                               'io.modelcontextprotocol/clientCapabilities': {}}}})
        status, reply = request('mcp.shop.com', '/', body, headers)
        if status == 401 and token and name in OPTIONAL:
            # The authorization check happens before the tool runs.
            self.grant = None
            return self.call(name, args)
        if status in (401, 403) and token:
            raise ShopError('shop_signin')
        result = obj(reply.get('result'))
        document = result.get('structuredContent')
        if status != 200 or reply.get('error') or result.get('isError') or not isinstance(document, dict):
            raise ShopError('shop_unavailable')
        return document

    def write(self, name, **args):
        return self.call(name, {**args, 'meta': {'idempotency-key': str(uuid.uuid4())}})


def device_signin(config, show):
    """Show the owner the link and code; return only the verified email and private grant."""
    client = client_id(config)
    if not client:
        raise ShopError('shop_signin')

    def post(path, **values):
        return request(ACCOUNTS, path, urllib.parse.urlencode({'client_id': client, **values}),
                       {'Content-Type': 'application/x-www-form-urlencoded', 'Accept': 'application/json'})

    status, start = post('/oauth/device', resource=MCP, scope='openid email personal_agent', device_name='The Machine')
    link = start.get('verification_uri_complete') or start.get('verification_uri')
    target, code, device = url(link), start.get('user_code'), start.get('device_code')
    expires, interval = start.get('expires_in'), start.get('interval', 5)
    if (status != 200 or not target or target.hostname not in {ACCOUNTS, 'shop.app', 'shop.com'}
            or not isinstance(code, str) or not re.fullmatch(r'[A-Za-z0-9-]{1,32}', code)
            or not isinstance(device, str) or not device or type(expires) is not int or type(interval) is not int
            or expires <= 0 or interval <= 0):
        raise ShopError('shop_signin')
    until = time.monotonic() + min(expires, 900)
    try:
        show({'kind': 'shop', 'app': 'Shop', 'code': code, 'url': link})
        while time.monotonic() + interval < until:
            for _ in range(interval):
                time.sleep(1)
                if not show():
                    raise ShopError('shop_signin')
            status, answer = post('/oauth/token', grant_type='urn:ietf:params:oauth:grant-type:device_code', device_code=device)
            if status == 400 and answer.get('error') in ('authorization_pending', 'slow_down'):
                interval += 5 if answer['error'] == 'slow_down' else 0
                continue
            lifetime = answer.get('expires_in')
            grant = {'access_token': answer.get('access_token'), 'scope': answer.get('scope', 'openid email personal_agent'),
                     'expires_at': time.time() + lifetime} if type(lifetime) is int and lifetime > 0 else {}
            if status != 200 or not access(grant):
                break
            email = obj(Client(grant).call('get_account', {}).get('buyer')).get('email')
            if not isinstance(email, str) or not re.fullmatch(r'[^@\s<>]{1,128}@[^@\s<>]{1,128}', email):
                break
            if show():
                return email, grant
            break
        raise ShopError('shop_signin')
    finally:
        show(None)


def read_grant(config, account, helpers):
    if not enabled(config) or account.get('shared'):
        return None
    try:
        grant = json.loads(helpers.credential(config, account['credential']))
    except (OSError, KeyError, ValueError):
        return None
    return grant if access(grant) else None


def step(config, account, ui):
    """The Connections setup step, also used by `assistant connect shop`."""
    import onboarding

    def show(code=False):
        if code is not False:
            if getattr(ui, 'web', False):
                ui.show_code(code)
            elif code:
                ui.say(i18n.t('Enter code {} at {} to sign in to Shop.', code['code'], code['url']))
        return not getattr(ui, 'cancelled', False)

    try:
        email, grant = device_signin(config, show)
    except ShopError:
        raise onboarding.setup_problem('shop', 'shop_signin', account) from None
    if account.get('email') and email.casefold() != account['email'].casefold():
        raise onboarding.setup_problem('shop', 'account_identity_mismatch', account)
    account['email'], account['credential'] = email, account['id']
    path = config.setdefault('credentials', {}).setdefault(account['id'], str(onboarding.data_dir(config) / (account['id'] + '.env')))
    onboarding.write_private(Path(path).expanduser(), json.dumps(grant) + '\n')


def check(config, account, helpers):
    """Setup already called get_account; doctor checks the local grant without reading Shop in the background."""
    return None if read_grant(config, account, helpers) else 'shop_signin'
