"""The ChatGPT sign-in's refresh: when, how, and what a failure means.

OpenAI's ChatGPT refresh tokens are single-use: each refresh returns a new one and the old one stops working. So:
- one refresher (the broker, under the vault lock), and the new pair is on disk (vault.write) before anything uses it;
- a failure that may be passing (no network, a timeout, a 429 or 5xx, an answer that can't be read) never drops the
  refresh token: the same token is tried again with backoff. If the first try did reach OpenAI, the retry gets
  invalid_grant and that is then a real sign-out, which is no worse than giving up; if it did not, the sign-in
  survives. (OpenClaw fences the sign-in after any lost answer and asks to sign in again: docs/credential-broker.md.)
- only OpenAI's own words for a dead grant (REVOKED) count as signed out, with a clear "sign in again" line;
- the request carries no `scope`: the grant keeps exactly the scope it was given (never widened, never narrowed);
- the client id is the one the grant was issued to (the access token's `client_id` claim), never a new one.

When: half way through the access token's life (LEAD), and at the latest MIN_LEFT before it ends, and an idle sign-in
at least every IDLE seconds so its refresh token never lapses unused. Times are corrected for the server's clock
(`skew`, from the Date header of each answer), so a wrong local clock neither refreshes too late nor every minute."""
from __future__ import annotations

import base64
import email.utils
import json
import random
import urllib.error
import urllib.request

TOKEN_URL = 'https://auth.openai.com/oauth/token'
LEAD = 0.5  # refresh once this share of the access token's life has passed
MIN_LEFT = 2 * 86400  # and at the latest this long before it ends (or half its life, when that is shorter)
IDLE = 7 * 86400  # an unused sign-in is refreshed at least this often (Codex itself does every 8 days)
TIMEOUT = 30
BACKOFF = (30, 1800)  # seconds: the first retry, and the longest wait between retries
REVOKED = {'invalid_grant', 'refresh_token_reused', 'refresh_token_expired', 'refresh_token_invalidated',
           'token_revoked', 'access_denied'}  # OpenAI's words for a grant that will never work again
SKEW_TRUST = 30  # seconds of clock difference ignored (network time)


class RefreshError(RuntimeError):
    """kind: 'transient' (try the same token again later), 'revoked' (sign in again), 'rejected' (a request the server
    refused for another reason: not retried quickly, never dropped). The message never holds a token."""

    def __init__(self, kind, code, status=None):
        super().__init__(f'{kind}: {code}' + (f' (HTTP {status})' if status else ''))
        self.kind, self.code, self.status = kind, code, status


def jwt_claims(token):
    """The claims of a JWT, unverified (only for its expiry, account and client id), or {}."""
    try:
        part = token.split('.')[1]
        return json.loads(base64.urlsafe_b64decode(part + '=' * (-len(part) % 4)))
    except (AttributeError, IndexError, ValueError):
        return {}


def account_id(claims):
    auth = claims.get('https://api.openai.com/auth')
    return auth.get('chatgpt_account_id') if isinstance(auth, dict) else None


def record_from_tokens(access, refresh, id_token=None, account=None, now=0, skew=0):
    """A credential record from a token answer (or from OpenClaw's store at the move)."""
    claims = jwt_claims(access)
    expires = claims.get('exp')
    issued = claims.get('iat') or (now + skew)
    if not isinstance(expires, (int, float)):
        raise RefreshError('rejected', 'access_token_without_expiry')
    return {'kind': 'oauth', 'provider': 'openai', 'access_token': access, 'refresh_token': refresh, 'id_token': id_token,
            'account_id': account or account_id(claims) or account_id(jwt_claims(id_token or '')),
            'client_id': claims.get('client_id'), 'expires_at': int(expires), 'issued_at': int(issued),
            'refreshed_at': int(now), 'state': 'ok', 'failures': 0, 'retry_at': 0, 'last_error': None}


def due(record, now, skew=0):
    """Whether to refresh now: half its life passed, near its end, or idle for IDLE. `skew` = server time - local."""
    if record.get('state') == 'revoked':
        return False
    if now < record.get('retry_at', 0):
        return False
    server_now = now + skew
    life = max(60, record['expires_at'] - record['issued_at'])
    left = record['expires_at'] - server_now
    return (server_now - record['issued_at'] >= life * LEAD or left <= min(MIN_LEFT, life / 2)
            or now - record.get('refreshed_at', now) >= IDLE)


def next_due(record, now, skew=0):
    """Seconds until `due` turns true (0 when it is), for the refresher's sleep."""
    if record.get('state') == 'revoked':
        return None
    life = max(60, record['expires_at'] - record['issued_at'])
    at = min(record['issued_at'] + life * LEAD, record['expires_at'] - min(MIN_LEFT, life / 2)) - skew
    at = min(at, record.get('refreshed_at', now) + IDLE)
    return max(0, max(at, record.get('retry_at', 0)) - now)


def backoff(failures, rand=random.random):
    first, longest = BACKOFF
    return min(longest, first * 2 ** max(0, failures - 1)) * (0.8 + 0.4 * rand())


def _error_code(body):
    try:
        data = json.loads(body)
    except ValueError:
        return None
    error = data.get('error') if isinstance(data, dict) else None
    if isinstance(error, dict):
        return error.get('code') or error.get('type')
    return error if isinstance(error, str) else None


def server_skew(headers, local_now):
    """Server time minus local time from a Date header, 0 when small or missing."""
    try:
        server = email.utils.parsedate_to_datetime(headers.get('Date')).timestamp()
    except (TypeError, ValueError, AttributeError):
        return 0
    diff = server - local_now
    return int(diff) if abs(diff) > SKEW_TRUST else 0


def exchange(record, url=TOKEN_URL, opener=urllib.request.urlopen, now=0):
    """One refresh request with the record's refresh token. Returns (answer dict, skew) or raises RefreshError."""
    body = {'grant_type': 'refresh_token', 'refresh_token': record['refresh_token']}
    if record.get('client_id'):
        body['client_id'] = record['client_id']
    request = urllib.request.Request(url, data=json.dumps(body).encode(), method='POST',
                                     headers={'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with opener(request, timeout=TIMEOUT) as response:
            raw, headers = response.read(1_000_000), response.headers
    except urllib.error.HTTPError as error:
        status = error.code
        with_body = b''
        try:
            with_body = error.read(100_000)
        except OSError:
            pass
        finally:
            error.close()
        code = _error_code(with_body) or f'http_{status}'
        if status == 429 or status >= 500:
            raise RefreshError('transient', code, status) from None
        if code in REVOKED or status == 401:
            raise RefreshError('revoked', code if code in REVOKED else 'unauthorized', status) from None
        raise RefreshError('rejected', code, status) from None
    except (urllib.error.URLError, OSError, TimeoutError) as error:
        reason = getattr(error, 'reason', error)
        raise RefreshError('transient', type(reason).__name__) from None
    try:
        answer = json.loads(raw)
    except ValueError:
        raise RefreshError('transient', 'unreadable_answer') from None  # may have rotated: the retry tells
    if not isinstance(answer, dict) or not isinstance(answer.get('access_token'), str):
        raise RefreshError('transient', 'answer_without_access_token')
    return answer, server_skew(headers, now)


def rotated(record, answer, now, skew):
    """The record after a good answer: the new access token, and the new refresh token when one came (else the same)."""
    fresh = record_from_tokens(answer['access_token'], answer.get('refresh_token') or record['refresh_token'],
                               answer.get('id_token') or record.get('id_token'), record.get('account_id'), now, skew)
    fresh['client_id'] = fresh.get('client_id') or record.get('client_id')
    fresh['generation'] = record.get('generation', 0) + 1
    return fresh
