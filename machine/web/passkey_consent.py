"""The consent page at a self-hosted Machine's address for AIs, https://<name>.mcp.themachine.computer/oauth/authorize,
for an owner with a passkey there (machine/web/passkey.py): an AI is let in from any browser, without Tailscale. The
dashboard's own consent page (machine.app.ai_access.ai_consent_page, behind the owner's sign-in) works as before, and is the
authorization endpoint for a Machine without a passkey.

Anyone can open the page: it shows only what their own request says, and the choices. Connect needs the passkey. The
page's one script sends the request and the choice (ASK) for a WebAuthn request, and then what the browser signed
(APPROVE). An approval works once, within five minutes, and only for the very request and choice it was asked for: the
AI, where it goes back to, its state and PKCE challenge, the address, the access, the area, how long, and Messages
(binding). Cancel needs no passkey: it sends the browser back with "access_denied", which whoever made the request can
do anyway. No form is posted, and nothing may embed the page.

Asking is limited per minute, for everyone together (no address is known: the cloud forwards); answering what was
asked is not, so a flood can delay the owner's Connect but not break it off halfway.

The limit is the address's own (docs/ai-connections.md): whoever controls the DNS of themachine.computer could stand in
for it. A passkey is bound to the address, so a page elsewhere can't use it."""
import base64
import hashlib
import json
import urllib.parse

from machine import ai_access
from machine import locale_prefs
from machine.owner_error import OwnerError
from machine.web import consent_page, passkey

SCRIPT, ASK, APPROVE = '/passkey/consent.js', '/passkey/ask', '/passkey/approve'
PUBLIC_GET, PUBLIC_POST = (ai_access.AUTHORIZE, SCRIPT), (ASK, APPROVE)
REQUEST = ('client_id', 'redirect_uri', 'state', 'code_challenge', 'scope', 'resource')
CHOICE = ('level', 'area', 'expiry', 'messages')
HEADERS = {**passkey.HEADERS,
           'Content-Security-Policy': "default-src 'none'; script-src 'self'; connect-src 'self'; style-src 'sha256-"
                                      + base64.b64encode(hashlib.sha256(consent_page.CONSENT_STYLE.encode()).digest()).decode()
                                      + "'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"}
PLAIN = {**HEADERS, 'Content-Security-Policy': "default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"}
JS = '''(() => {
  const form = document.querySelector('form'), said = document.getElementById('said');
  const say = what => { said.textContent = said.dataset[what]; said.hidden = false; };
  const text = bytes => btoa(String.fromCharCode(...new Uint8Array(bytes))).replace(/\\+/g, '-').replace(/\\//g, '_').replace(/=+$/, '');
  const bytes = given => Uint8Array.from(atob(given.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  const post = (path, body) => fetch(path, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body)});
  let busy = false;
  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (busy) return;
    busy = true;
    const asked = Object.fromEntries(new FormData(form));
    asked.choice = event.submitter ? event.submitter.value : 'connect';
    try {
      if (asked.choice === 'connect') say('working');
      const first = await post('/passkey/ask', asked);
      if (!first.ok) return say(first.status === 429 ? 'failed' : 'expired');
      const got = await first.json();
      if (got.to) return location.assign(got.to);
      const options = got.publicKey;
      options.challenge = bytes(options.challenge);
      options.allowCredentials = options.allowCredentials.map(c => ({...c, id: bytes(c.id)}));
      let made;
      try { made = await navigator.credentials.get({publicKey: options}); } catch (e) { return say('failed'); }
      const signed = made.response;
      const done = await post('/passkey/approve', {...asked, id: made.id, clientDataJSON: text(signed.clientDataJSON),
        authenticatorData: text(signed.authenticatorData), signature: text(signed.signature)});
      if (!done.ok) return say('failed');
      location.assign((await done.json()).to);
    } catch (e) { say('failed'); } finally { busy = false; }
  });
})();
'''


def allowed(method, path):
    return (method == 'GET' and path in PUBLIC_GET) or (method == 'POST' and path in PUBLIC_POST)


def binding(form):
    """What an approval is for: the request and the choice, as one digest."""
    return hashlib.sha256(json.dumps([str(form.get(name) or '') for name in (*REQUEST, *CHOICE)]).encode()).hexdigest()


def _page(status, page):
    """The consent page, or (any other status) a line of text with its own style and no script."""
    return status, {**(HEADERS if status == 200 else PLAIN), 'Content-Type': 'text/html; charset=utf-8'}, page.encode()


def _json(status, value):
    return status, {**HEADERS, 'Content-Type': 'application/json'}, json.dumps(value).encode()


def _to(where):
    if not ai_access.location_ok(where):
        raise passkey.Refused  # not an address a browser may go to
    return _json(200, {'to': where})


def http(app, method, path, query, headers, body, host):
    """(status, headers, bytes) for PUBLIC_GET and PUBLIC_POST, at the address for AIs only."""
    passkeys, lang = passkey.of(app), locale_prefs.language()
    issuer = 'https://' + host  # as this address's metadata says, also when the AI named no resource
    if method == 'GET' and path == SCRIPT:
        return 200, {**HEADERS, 'Content-Type': 'text/javascript; charset=utf-8'}, JS.encode()
    if method == 'GET' and path == ai_access.AUTHORIZE:
        if not passkeys.keys(host):  # none (any more): the metadata names the dashboard's page, and here is nothing
            return _json(404, {'error': 'Not found'})
        with app.store.connect() as db:
            try:
                req = ai_access.authorize_request(db, urllib.parse.parse_qs(query), app.ai_resources(''))
            except ai_access.OAuthError as error:
                return _page(400, ai_access.error_page(error.description, lang))
        if req.get('error'):  # the client's own mistake: back to it, as OAuth says
            where, known = ai_access.deny(req, issuer), ai_access.label({'name': req['name']}, req['redirect_uri'])[1]
            if known and ai_access.location_ok(where):
                return 303, {**HEADERS, 'Location': where}, b''
            return _page(400, ai_access.error_page(req['error'][1], lang))  # anyone may register: a link here leads nowhere by itself
        return _page(200, consent_page.page(req, issuer, '', app.ai_areas() or ['both'], lang=lang, script=SCRIPT))
    if method != 'POST' or path not in PUBLIC_POST:
        return _json(404, {'error': 'Not found'})
    if path == ASK and passkeys.busy():
        return _json(429, {'error': 'Too many requests'})
    try:
        if headers.get('Origin') != 'https://' + host or headers.get('Sec-Fetch-Site') not in (None, 'same-origin') or len(body or b'') > passkey.BODY_MAX:
            raise passkey.Refused  # another page
        form = json.loads(body or b'null')
        if not isinstance(form, dict) or not all(isinstance(form.get(name, ''), str) for name in (*REQUEST, *CHOICE, 'choice')):
            raise passkey.Refused  # not the page's form
        params = {name: [form.get(name) or ''] for name in REQUEST} | {'response_type': ['code'], 'code_challenge_method': ['S256']}
        with app.store.connect() as db:
            req = ai_access.authorize_request(db, params, app.ai_resources(''))
            if form.get('choice') != 'connect' or req.get('error'):
                return _to(ai_access.deny(req, issuer))
            level, expiry, area = form.get('level'), form.get('expiry'), app.ai_area_given(form.get('area'))
            if level not in ('read', 'draft') or expiry not in ai_access.EXPIRY_DAYS:
                raise passkey.Refused  # not a choice the page offers
            if path == ASK:
                asked = passkeys.ask(host, binding(form))
                if not asked:
                    raise passkey.Refused  # no passkey here
                return _json(200, {'publicKey': asked})
            passkeys.approve(host, binding(form), form)
            return _to(ai_access.approve(db, req, level, area, expiry, issuer, messages=form.get('messages') == 'on'))
    except (passkey.Refused, ValueError, OwnerError):  # ValueError: not JSON, and ai_access.OAuthError
        return _json(403, {'error': 'Unauthorized'})
