"""Google Docs read with the owner's own gog sign-in (connectors/docs.py), on a Machine on their own computer: a Docs
connection beside a Gmail account whose sign-in already covers reading Drive (drive.readonly or drive).

- Nothing new is asked of Google: no scope, no sign-in, no project setting. One without that access gets no offer.
- Text only: Docs, Sheets and Slides as knowledge (doc_pages.py), live and as history. No comments, mentions, shares or
  suggested edits, so nothing here becomes a to-do.
- Only reading, whatever the sign-in itself may do: each call is one of READS, checked before Google hears of it. It
  can't act (abilities.can_act), so no reply, no new doc and no edit goes through it. New docs still go through the
  Gmail connection, as before.
- Through the short-lived token gog keeps (reading.gog_token: in memory, never written or logged), or a gog process with
  --readonly when there is none to take.
- Its Work or Personal side is the Gmail account's, now and after each change (follow, on every load of config.json)."""
import json
import re

from machine.sources import google_api, reading
from machine.sources.reading import SourceError

READ, FULL = 'https://www.googleapis.com/auth/drive.readonly', 'https://www.googleapis.com/auth/drive'
READS = frozenset({'drive.about.get', 'drive.files.list', 'drive.files.get', 'drive.files.export',
                   'drive.changes.getStartPageToken', 'drive.changes.list'})
API_OFF = {'SERVICE_DISABLED', 'accessNotConfigured'}
WHY = {'docs_not_connected': 'This Google sign-in has no access to your Drive',
       'docs_api_off': 'The Google Drive API is off in this sign-in’s own Google project. Turn it on there, then try again'}
RATE_REASONS = {'userRateLimitExceeded', 'rateLimitExceeded', 'dailyLimitExceeded', 'quotaExceeded', 'RATE_LIMIT_EXCEEDED'}


def reads_here(account):
    """Whether this is a Docs connection that reads with gog's sign-in: the owner's own, text only."""
    return (isinstance(account, dict) and account.get('service') == 'docs' and account.get('transport') == 'gog'
            and account.get('provider') == 'google' and not account.get('shared'))


def mailbox(account):
    """Whether this is the owner's own Gmail account signed in through gog: one whose Docs may be read here."""
    return (isinstance(account, dict) and account.get('service', 'gmail') == 'gmail' and account.get('transport') == 'gog'
            and bool(account.get('email') and account.get('client')) and not account.get('shared'))


def covers(scopes):
    """Whether these scopes read every Doc: never drive.file or drive.metadata, which don't."""
    return bool({READ, FULL} & set(scopes))


def connected(config, account):
    """The Docs connection that already reads this Gmail account's Google Docs, or None."""
    return next((a for a in config.get('accounts') or [] if a.get('service') == 'docs' and a.get('provider') == 'google' and not a.get('shared')
                 and google_api.same_mailbox(a.get('email'), account.get('email'))), None)


def mail_of(config, account):
    """The Gmail account whose sign-in this Docs connection reads with, or None."""
    return next((a for a in config.get('accounts') or [] if mailbox(a) and a['client'] == account.get('client')
                 and google_api.same_mailbox(a['email'], account.get('email'))), None) if reads_here(account) else None


SIDE = ('boundary', 'boundary_by', 'scope', 'scope_check')  # what says whether an account is Work or Personal


def side(account):
    """This Gmail account's Work or Personal, for its Docs connection. One the owner calls Personal (scope) in a company's
    boundary gets a Personal boundary too: some readers look at the boundary alone (fleet.work_accounts)."""
    found = {k: account[k] for k in SIDE if account.get(k)}
    if found.get('scope') == 'personal' and not str(found.get('boundary') or '').startswith('personal:'):
        found['boundary'] = 'personal:me'
    return found


def follow(config):
    """Each Docs connection here on its Gmail account's side, whatever changed that (google_api.upgrade: every load of
    config.json, and each change the running app follows). One without its Gmail account keeps the side it had."""
    for account in config.get('accounts') or []:
        mail = mail_of(config, account)
        if mail:
            now = side(mail)
            for key in SIDE:
                if key in now:
                    account[key] = now[key]
                else:
                    account.pop(key, None)


def with_mail(config, account):
    """The Docs connections that read with this Gmail account's sign-in: disconnecting it stops them too."""
    return [a for a in config.get('accounts') or [] if mail_of(config, a) is account] if mailbox(account) else []


def granted(config, account):
    """The scopes this sign-in holds, by gog's own list; full Drive access reads as drive.readonly does. An answer that
    can't be had is no lost access: it is tried again."""
    from machine.sources import google_lookup  # noqa: PLC0415 - it loads the connectors
    have = set(google_lookup.granted(config, account))
    if not have:
        raise SourceError('docs_gog')
    return have | {READ} if covers(have) else have


def call(config, account, method, params, raw=False, limit=None):
    """One read of Drive as the account's owner: the parsed answer, or an export's bytes."""
    if method not in READS:
        raise SourceError('docs_read_only')
    have = granted(config, account)
    if READ not in have:
        raise SourceError('docs_not_connected')
    access = reading.gog_token(config, account)
    if access:
        try:
            return google_api.read_with(access, method, params, raw=raw, limit=limit)
        except google_api.BrokerError as error:
            if error.status != 401:
                raise refusal(error) from None
            reading.gog_token_refused(account, 401)  # it ran out early: gog's own call below refreshes it
    data = by_program(config, account, method, params, FULL if FULL in have else READ, raw, limit)
    reading.gog_token_refreshed(account)
    return data


def refusal(error):
    """Google's refusal as Docs' own error, with Google's label for it. A quota's 403 is a 429; Drive switched off in the
    sign-in's own Google project says so."""
    reason = getattr(error, 'reason', None)
    if error.status == 403 and reason in API_OFF:
        return SourceError('docs_api_off', 403, retry_after=3600)
    if error.status == 403 and reason in reading.SCOPE_REFUSALS:
        return SourceError('docs_not_connected', 403)
    status = 429 if error.status == 403 and reason in RATE_REASONS else error.status
    found = SourceError('docs_' + str(error.category), status, retry_after=error.retry_after or (60 if status == 429 else None))
    found.reason = reason
    return found


def by_program(config, account, method, params, scope, raw, limit):
    """The same read through a gog process. Its errors are text, so a status in one never counts as a file that is gone
    (docs_gog, doc_pages.refused): only Google's own answer removes a document."""
    try:
        said = reading.gog_said(config, account, 'drive', 'v3', method, params, scope)
    except SourceError as error:
        if 'google_signin_expired' in error.category:
            raise SourceError('docs:google_signin_expired_run_gog_auth_add', retry_after=error.retry_after) from None
        if re.search(r':not_(set_up|installed)$', error.category):
            raise SourceError('docs' + error.category.removeprefix('drive')) from None
        reason = getattr(error, 'reason', None)  # gog's text names Google's label for a quota, or a file it can't export
        failure = SourceError('docs_gog', 429, retry_after=60) if reason in RATE_REASONS else SourceError('docs_gog', error.status, retry_after=error.retry_after)
        failure.reason = reason
        raise failure from None
    if raw:
        data = said.encode()
        if limit and len(data) > limit:
            raise SourceError('docs_response_too_large')
        return data
    try:
        found = json.loads(said)
    except ValueError:
        found = None
    if not isinstance(found, dict) or found.get('error'):
        raise SourceError('docs_gog')
    return found


def connect(ob, config_path, account_id, helpers, docs):
    """Read my Google Docs: a Docs connection for this Gmail account, once a real read of its Drive works. One that is
    there already is returned as it is. `ob` is onboarding, `docs` connectors/docs.py."""
    from machine.sources import google_lookup  # noqa: PLC0415 - as in granted
    config = ob.load(config_path)
    account = next((a for a in config.get('accounts', []) if a.get('id') == account_id), None)
    if not mailbox(account):
        raise ob.SetupError('That Google account is not signed in on this computer')
    found = connected(config, account)
    if found:
        return found
    google_lookup.ask_again(config, account)  # what the sign-in covers now, not what the page was drawn from
    taken, base = {a.get('id') for a in config['accounts']}, re.sub(r'-?gmail(?=-|$)', '', account['id']).strip('-')
    base = base + '-docs' if base else 'docs'
    left = ob.left_accounts
    made = left.made({'id': next(i for i in [base, *(f'{base}-{n}' for n in range(2, len(taken) + 3))] if i not in taken),
                      'service': 'docs', 'provider': 'google', 'transport': 'gog', 'email': account['email'], 'client': account['client'],
                      'poll_seconds': 900, **side(account)}, None)
    try:
        docs.check(config, made, helpers)
    except SourceError as error:
        raise ob.SetupError(WHY.get(error.category, 'Couldn’t read your Google Docs. Try again in a minute'), code=str(error)) from None
    # never an id under which another account's documents are kept: the one this same mailbox had, else a free one
    left.settle(config, made)
    if not made.get(left.OWN):
        made['id'] = left.free(config, made['id'])
        if not made['id']:  # what is kept can't be read now, so nobody knows whose it is
            raise ob.SetupError('Couldn’t read your Google Docs. Try again in a minute', code='docs_id_unknown')
        made[left.OWN] = True
    config['accounts'].append(made)
    ob.save(config_path, config)
    return made
