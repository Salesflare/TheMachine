"""LinkedIn messages, for the account signed in to the OpenClaw browser.

Read-only through integrations/linkedin_inbox.py, which calls LinkedIn's own messaging API from a
tab of the signed-in OpenClaw browser parked on linkedin.com/robots.txt: no API key, no cookies
leaving the browser, and nothing marked as read. Sign in to LinkedIn once in that browser
(`openclaw browser --browser-profile openclaw open https://www.linkedin.com/login`). One account:

    {"id": "me-linkedin", "service": "linkedin", "transport": "linkedin-inbox", "boundary": "work:Acme",
     "poll_seconds": 3600}

A second LinkedIn account needs a browser profile of its own (a browser holds one LinkedIn sign-in):
give that account "browser_profile": "<OpenClaw profile>" (and "browser_cdp": "<its DevTools address>" when
read directly); without them the reader uses LINKEDIN_INBOX_BROWSER_PROFILE / _CDP, else "openclaw".

Also, very slowly, the Connections list: titles and companies onto the Graph's people (machine/people/linkedin_connections.py;
"connections": false turns it off), and once a day its Catch Up page (flag linkedin_catch_up; machine/people/linkedin_catch_up.py).

LinkedIn has no API for this, so reads stay rare and in waking hours. Optional: "active_hours":
[7, 22] (local time, the default) and config "linkedin_inbox" for the path to the reader. Replies
go out only as an owner-approved `linkedin` next action (next_actions.LinkedInTransport).
"""
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import urllib.parse
from pathlib import Path

from machine import reactions, reader_browser

# Reads only from start to end hour, local time (an account's active_hours overrides it); the dashboard says when it reads again.
READ_HOURS = (7, 22)
KINDS = {'linkedin.message': 'LinkedIn'}
# How each kind reads in the message viewer (email, chat, notification or card) and the app its link opens in
# (machine/store/message_view.py; docs/adding-a-source.md, "How a message reads")
VIEWS = {'linkedin.message': 'chat'}
APP = 'LinkedIn'
# What a sync scan reads; raise it when that grows, and the next scan reads back bootstrap_days once (2: archived
# conversations and message requests with recent activity, not only INBOX; 3: a conversation's newest messages, not
# the first page of a long thread).
READ_SCOPE = 3
# For `assistant connect linkedin`: the account it adds (see docs/adding-a-source.md).
SETUP = {'label': 'LinkedIn', 'what': 'Your LinkedIn messages.',
         'account': {'id': 'me-linkedin', 'service': 'linkedin', 'transport': 'linkedin-inbox', 'boundary': 'work', 'poll_seconds': 3600},
         # Read through the shared browser: a hosted install links to that browser on this site to sign in again.
         'browser': 'linkedin',
         # an account's own browser (a second account of the site): its fields, read into the reader's environment
         'browser_env': {'browser_profile': 'LINKEDIN_INBOX_BROWSER_PROFILE', 'browser_cdp': 'LINKEDIN_INBOX_BROWSER_CDP'},
         'hints': {'linkedin_signed_out': 'the browser it reads with is not signed in to LinkedIn; sign in there, then connect again'},
         'note': 'Sign in to LinkedIn once in the OpenClaw browser first: openclaw browser --browser-profile openclaw open https://www.linkedin.com/login'}
READER = Path(__file__).resolve().parent.parent / 'integrations/linkedin_inbox.py'
# Older messages as history (machine/app/history.py, config social_history_days, 90 days by default): LinkedIn has no
# API for this and bulk reads could get the account restricted, so very slowly. One small page per step (two requests:
# who is signed in, then 10 conversations or 10 messages of one), a random 8 to 20 minutes apart, at most 24 steps a
# day, only from 9 to 21 local time (inside active_hours), and a day off after any failed or odd answer.
HISTORY_PACE = {'page': 10, 'steps_per_day': 24, 'pause_minutes': (8, 20), 'hours': (9, 21)}


class Source:
    def __init__(self, config, account, helpers):
        self.config, self.account, self.helpers = config, account, helpers

    def run(self, command, timeout=480):
        SourceError = self.helpers.SourceError
        if command[:1] not in (['sync'], ['verify'], ['history'], ['connections'], ['catch-up']):
            raise SourceError('unsupported_linkedin_method')
        try:
            with reader_browser.env(self.config, self.account, 'LINKEDIN_INBOX', browser_env(self.account)) as env:
                result = subprocess.run([self.config.get('linkedin_inbox', str(READER)), *command], capture_output=True, text=True, timeout=timeout, env=env)
        except reader_browser.Away:
            raise SourceError('linkedin_browser_unreachable', retry_after=300) from None
        except subprocess.TimeoutExpired:  # the reader never finished: the browser, not LinkedIn (its requests end by themselves)
            raise SourceError('linkedin_browser_stalled', retry_after=900) from None
        except OSError:
            raise SourceError('linkedin:not_installed') from None
        if result.returncode:
            err = result.stderr.lower()
            if 'busy' in err:
                raise SourceError('linkedin_browser_busy', retry_after=600)
            if 'signed out' in err or 'not signed in' in err:
                raise SourceError('linkedin_signed_out', retry_after=3600)
            if 'timeouterror' in err or 'signal timed out' in err:  # a LinkedIn request that took longer than its 12 seconds
                raise SourceError('linkedin_read_timeout', retry_after=900)
            if 'in time' in err:  # the browser's tab didn't answer (or didn't load): LinkedIn was never asked
                raise SourceError('linkedin_browser_stalled', retry_after=900)
            if 'security check' in err:
                raise SourceError('linkedin_security_check', retry_after=86400)
            code = self.helpers.browser_read_failure('linkedin', result.stderr)
            if code.endswith('_browser_unreachable'):  # the browser crashed or hung: start it again, retry soon
                env = browser_env(self.account) or os.environ
                self.helpers.recover_browser(env.get('LINKEDIN_INBOX_BROWSER_PROFILE') or 'openclaw', own_cdp=bool(env.get('LINKEDIN_INBOX_BROWSER_CDP')), config=self.config)
                raise SourceError(code, retry_after=300)
            raise SourceError(code, retry_after=900)
        try:
            return json.loads(result.stdout)
        except ValueError:
            raise SourceError('linkedin_invalid_json') from None

    def page(self, since_ms, state):
        data = self.run(['sync', '--since', str(int(since_ms)), '--state', json.dumps(state)])
        if not isinstance(data.get('messages'), list) or not isinstance(data.get('state'), dict):
            raise self.helpers.SourceError('linkedin_invalid_page')
        return data

    def history(self, since_ms, until_ms, state):
        """One small step back in time (the reader's `history`): {'messages', 'state', 'done'}."""
        data = self.run(['history', '--since', str(int(since_ms)), '--until', str(int(until_ms)),
                         '--count', str(HISTORY_PACE['page']), '--state', json.dumps(state)])
        if not isinstance(data.get('messages'), list) or not isinstance(data.get('state'), dict) or type(data.get('done')) is not bool:
            raise self.helpers.SourceError('linkedin_invalid_page')
        return data

    def connections(self, start, count=40):
        """One page of the owner's connections, newest first (machine/people/linkedin_connections.py paces these): {'connections':
        [{'name', 'headline', 'slug', 'member', 'connected_at'}], 'more'}."""
        data = self.run(['connections', '--start', str(int(start)), '--count', str(int(count))], timeout=180)
        if not isinstance(data.get('connections'), list) or type(data.get('more')) is not bool:
            raise self.helpers.SourceError('linkedin_invalid_page')
        return data

    def catch_up(self, kind):
        """One page of My Network, Catch up (machine/people/linkedin_catch_up.py paces these): {'items': [{'name', 'slug', 'member', and
        for a birthday today or yesterday 'days_ago'}], 'shape' and 'badge': numbers for the log}, or {'odd': why} when it isn't the page we know."""
        data = self.run(['catch-up', '--kind', kind], timeout=180)
        if not data.get('odd') and not isinstance(data.get('items'), list):
            raise self.helpers.SourceError('linkedin_invalid_page')
        return data


def browser_env(account):
    """The reader runs in this account's own browser, when it has one."""
    own = {var: account[field] for field, var in SETUP['browser_env'].items() if account.get(field)}
    return {**os.environ, **own} if own else None


def thread_url(conversation):
    match = re.search(r',([^,()]+)\)$', conversation or '')
    return 'https://www.linkedin.com/messaging/thread/' + urllib.parse.quote(match[1]) + '/' if match else 'https://www.linkedin.com/messaging/'


MEDIA_ATTACHMENTS = ('photo', 'video', 'voice')


def attachments(raw):
    """Only descriptions from the reader. A custom reader cannot pass through media details or a download URL."""
    out = []
    for item in raw[:10] if isinstance(raw, list) else ():
        if not isinstance(item, dict):
            continue
        kind, name = item.get('kind'), item.get('name')
        if kind in MEDIA_ATTACHMENTS:
            out.append({'kind': kind})
            continue
        if kind not in ('file', 'post', 'profile', 'forwarded') or not isinstance(name, str) or re.search(r'https?://|//\S+\?', name, re.I):
            continue
        name = ' '.join(name[:240].split())[:120]
        if not name:
            continue
        type_, size = item.get('type'), item.get('size')
        out.append({'name': name, 'kind': kind,
                    **({'type': type_} if kind == 'file' and isinstance(type_, str) and re.fullmatch(r'[\w.+-]{1,40}/[\w.+-]{1,60}', type_, re.ASCII) else {}),
                    **({'size': size} if kind == 'file' and type(size) is int and 0 <= size < 2**53 else {})})
    return out


def event(account, raw, helpers):
    urn, conversation, at = raw.get('urn'), raw.get('conversation'), raw.get('at')
    if (not isinstance(urn, str) or not urn.startswith('urn:li:msg_message:') or not isinstance(conversation, str)
            or not conversation.startswith('urn:li:msg_conversation:') or isinstance(at, bool) or not isinstance(at, int)
            or type(raw.get('fromMe')) is not bool):
        raise helpers.SourceError('linkedin_invalid_message')
    body = raw.get('text') if isinstance(raw.get('text'), str) else ''
    if raw.get('subject'):
        body = 'Subject: ' + str(raw['subject']) + '\n\n' + body
    name = str(raw.get('with') or 'LinkedIn conversation')
    sender = 'You' if raw['fromMe'] else str(raw.get('from') or 'Unknown sender')
    metadata = {'chat_name': name, 'conversation_id': conversation, 'message_id': urn, 'from_me': raw['fromMe'],
                'from': sender, 'sender_display': sender, 'headline': raw.get('headline') or None,
                'group': raw.get('group') is True, 'categories': [str(c) for c in raw.get('categories') or []][:6],
                'source_url': thread_url(conversation), 'truncated': len(body) > 40000,
                'transport': 'linkedin_inbox_browser',
                'coverage': 'Paged LinkedIn inbox conversations and messages; read without marking them read.'}
    if files := attachments(raw.get('attachments')):
        metadata['attachments'] = files
        if raw.get('attachment_fallback') is True and any(a['kind'] in MEDIA_ATTACHMENTS for a in files):
            metadata['attachment_fallback'] = True
    token = raw.get('originToken')
    if raw['fromMe'] and isinstance(token, str) and re.fullmatch(r'assistant-[a-zA-Z0-9_-]{1,128}', token):
        metadata['linkedin_sent_job'] = token.removeprefix('assistant-')
    if isinstance(raw.get('reactions'), list):  # kept current each time the message is read again (machine/store/events.py)
        metadata['reaction_counts'] = reactions.counts(raw['reactions'])
    return {'account_id': account['id'], 'source_id': hashlib.sha256(urn.encode()).hexdigest(), 'kind': 'linkedin.message',
            'occurred_at': helpers.iso(at / 1000), 'title': name[:1000], 'body': body[:40000], 'metadata': metadata, 'deleted': False}


def events(account, data, helpers, skipped=None):
    """A page's messages as events. One it can't take is counted in `skipped` (helpers.Skips), never failing the page;
    only a page of nothing but odd ones fails."""
    skipped = helpers.Skips('linkedin_invalid_message') if skipped is None else skipped
    found = skipped.every(data['messages'], lambda raw: event(account, raw, helpers))
    skipped.check()
    return list({e['source_id']: e for e, _ in found}.values())


PHOTO = re.compile(r'https://media\.licdn\.com/dms/image/[^\s"\'<>\\]{10,600}')


def seen_receipts(raw):
    """A bounded page of exact read evidence, using hashes in the checkpoint, never a person's name or profile."""
    out = {}
    for receipt in raw[:300] if isinstance(raw, list) else ():
        if not isinstance(receipt, dict):
            continue
        urn, conversation, at = (receipt.get(k) for k in ('urn', 'conversation', 'at'))
        if (isinstance(urn, str) and urn.startswith('urn:li:msg_message:') and isinstance(conversation, str)
                and conversation.startswith('urn:li:msg_conversation:') and type(at) is int and 0 < at < 10**15):
            key = hashlib.sha256(urn.encode()).hexdigest()
            stamp = hashlib.sha256(conversation.encode()).hexdigest()
            if key not in out or at > out[key][1]:
                out[key] = [stamp, at]
    return out


def profiles(data):
    """What LinkedIn shows about the person in each one-to-one conversation of this page, from the participant it sent
    anyway: their headline, profile link and photo, in their own words."""
    out = []
    for urn, p in (data.get('profiles') or {}).items() if isinstance(data.get('profiles'), dict) else ():
        if not isinstance(p, dict) or not str(urn).startswith('urn:li:msg_conversation:'):
            continue
        photo = str(p.get('photo') or '')
        out.append({'ids': ['li:' + str(urn)], 'rank': 2, 'facts': {'headline': p.get('headline') or '', 'linkedin_url': p.get('url') or ''},
                    'photo': photo if PHOTO.fullmatch(photo) else None})
    return out


def sync(store, config, account, helpers, source=None):
    # Browser reads with no official API: keep them rare and in waking hours.
    current = dt.datetime.fromisoformat(helpers.now())
    start, end = account.get('active_hours', READ_HOURS)
    if not start <= current.astimezone(helpers.local_tz()).hour < end:
        return {'mode': 'incremental', 'events': 0, 'stopped': True}
    source = source or Source(config, account, helpers)
    state = store.checkpoint(account['id']) or {}
    # A scan freezes its lower bound until every conversation and message page has committed,
    # however long an outage lasts; only a completed scan moves it (with an hour of overlap).
    first = int((current - dt.timedelta(days=int(config.get('bootstrap_days', 7)))).timestamp() * 1000)
    since = state.get('scan_since_ms') or (max(0, state['completed_ms'] - 3600000) if state.get('completed_ms') else min(state.get('since_ms') or first, first))
    # A scan by an older reader looked at fewer conversations (READ_SCOPE): the next new scan goes back bootstrap_days
    # once, so what it missed comes in. Messages already kept stay as they are (same source ids).
    rescan = state.get('read_scope') != READ_SCOPE and not state.get('scan_since_ms')
    if rescan:
        since = min(since, first)
    page = source.page(since, state.get('page') or {})
    skipped = helpers.Skips('linkedin_invalid_message')
    found = events(account, page, helpers, skipped)
    latest = max([state.get('latest_ms', 0)] + [int(dt.datetime.fromisoformat(e['occurred_at']).timestamp() * 1000) for e in found])
    scan_until = state.get('scan_until_ms') or int(current.timestamp() * 1000)
    more = page.get('more') is True
    state.update(mode='incremental', latest_ms=latest, since_ms=since, read_messages=len(found), page=page['state'],
                 scan_since_ms=since if more else None, scan_until_ms=scan_until if more else None,
                 completed_ms=state.get('completed_ms', 0) if more else scan_until, coverage_complete=not more,
                 read_scope=READ_SCOPE if rescan or state.get('read_scope') == READ_SCOPE else None,
                 coverage='Paged inbox catch-up in progress.' if more else 'Inbox conversations and message pages caught up; spam excluded.')
    skipped.note(state)
    observed = seen_receipts(page.get('receipts'))
    # The existing conversation page can point to a message on a later page. Keep unmatched receipts through the scan.
    pending = {k: v for k, v in (state.pop('pending_seen', None) or {}).items() if v[1] >= first}
    for key, value in observed.items():
        if value[1] >= first and (key not in pending or value[1] > pending[key][1]):
            pending[key] = value
    if pending:
        def keep_seen(db, rules, left):
            remaining = store.keep_linkedin_seen(db, account['id'], pending, left)
            store.update_linkedin_seen_cursor(db, account['id'], state, remaining)

        # Do not add a new option to old reader/store fixture contracts when a page has no receipt evidence.
        store.commit_page(account['id'], state, found, after=keep_seen)
    else:
        store.commit_page(account['id'], state, found)
    if getattr(helpers, 'remember_profiles', None):
        helpers.remember_profiles(store, 'linkedin', profiles(page), account=account['id'])
    return {'mode': 'incremental', 'events': len(found), 'more': more, 'skipped': sum(skipped.values())}


def history_page(config, account, helpers, state, upper, target, source=None):
    """One step of older messages, kept as history (machine/app/history.py, which paces it by HISTORY_PACE): a page of
    conversations active since `target`, or one page of one conversation's messages, newest first, from `upper` back to
    `target`, spam left out as the sync does. Returns (events, done); state['page'] holds the reader's cursors."""
    source = source or Source(config, account, helpers)
    ms = lambda text: int(dt.datetime.fromisoformat(text).timestamp() * 1000)
    data = source.history(ms(target), ms(upper), state.get('page') or {})
    found = events(account, data, helpers) if data['messages'] else []
    state['page'] = data['state']
    return [e for e in found if target <= e['occurred_at'] < upper], data['done']
