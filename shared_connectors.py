"""Shared connectors: a Work Fleet's admin connects a source once (Intercom, Stripe) and teammates' Machines read it too,
without anyone seeing or pasting the token (docs/network.md, Shared connectors). Mixed into fleet.Fleet.

How it goes:
- An admin's Machine shares a connected Intercom account with one of their Work Fleets. Their owner ticks who gets it;
  every confirmed admin gets it by default. The control plane only learns that the Fleet shares Intercom, from which
  admin, under which grant id, and later who holds it. It never sees the token.
- For each recipient, a confirmed admin's Machine signs a grant (fleet_trust.grant) bound to the recipient's member id
  and key fingerprint at the OK, then seals the token with the grant for that Machine's pinned key (kind 'connector').
  Only admins' Machines send it; members never pass it on.
- A later joiner waits for an admin's OK on that admin's own Machine ("Share Intercom with <name>'s Machine?"); so does a
  recipient whose keys changed. Nothing is sent before.
- The receiving Machine checks the grant (fleet_trust.check_grant), that the sender is the admin who signed it, that the
  control plane still shows that grant id, and that it is not older than one it holds. Then the token goes into a
  private credential file (mode 600) and the account into config.json, marked shared, and the service restarts.
- Stopping, replacing or leaving: when the directory stops showing the share, or shows another grant, or the Fleet is
  gone, the account and its token file go. When someone who held it leaves, the admins' Machines ask their owners to
  replace the token in Intercom; the new token goes to the remaining recipients under a new grant.
- Stripe signed in with Sign in with Stripe: its sign-in rolls on every refresh, so it stays on the admin's Machine. That
  Machine sends access tokens (an hour each) under the same grant, a fresh one before the last runs out (RENEW_LEFT).
  When that Machine is off for over an hour, teammates' Stripe pauses until it is back. Nothing lasting to replace.

Read-only stays read-only: the shared account is the same connector, which never replies, assigns, closes, tags or sends.
"""
from __future__ import annotations

import datetime as dt
import json
import logging
import re
import secrets
import threading
import time
from pathlib import Path

from machine.fleet import trust as ft
import i18n
from machine.fleet import network_crypto as nc
import timeutil
from machine.owner_error import OwnerError

LOG = logging.getLogger('personal-assistant')
# name: the field the Fleet tab shows. lapses: a signed-in Stripe account's token is an access token for an hour (its
# sign-in rolls on every refresh, so it never leaves the admin's Machine): that Machine sends a fresh one before the last
# one runs out (RENEW_LEFT), and a teammate who leaves keeps nothing that lasts, so there is no token to replace.
SHAREABLE = {'intercom': {'label': 'Intercom', 'fields': ('workspace_id', 'workspace_name', 'region', 'admin_id'), 'identity': 'workspace_id',
                          'name': 'workspace_name'},
             'stripe': {'label': 'Stripe', 'fields': ('stripe_account', 'account_name'), 'identity': 'stripe_account', 'name': 'account_name'}}
RENEW_LEFT = 20 * 60  # a lapsing token sent with less than this left is sent again, fresh
FRESH_LEFT = 40 * 60  # and the fresh one has at least this left
RESEND_SECONDS = 6 * 3600  # an unanswered send goes again after this (questions expire on the Network after 3 days)
MAX_PROMPTS = 50
SENDING_FOR = 900  # a round after a member OK that ran longer than this stopped (a restart): the next round sends it
TOKEN = re.compile(r'[A-Za-z0-9_=:.+/-]{8,512}')
# What can be sent: the account's own key ('api': a dedicated, read-only key for that one account) or a sign-in's access
# token ('broker'). Never a key that opens more than the account, such as a Maton key, which reaches every connection
# behind it (Slack, mail, ...). An account without a transport is read as 'api', as the connectors do.
TRANSPORTS = ('api', 'broker')
INTERCOM_READ = 'intercom_read'


def intercom_signin(account):
    return account.get('service') == 'intercom' and bool(account.get('intercom_oauth') or account.get('reply_credential'))


def intercom_revoke(read_only, legacy):
    if read_only:
        return i18n.t('In Intercom, go to Settings, Apps, Installed apps and uninstall The Machine (Read Only). Your own replies still work.')
    if legacy:
        return i18n.t('To revoke the old sign-in, uninstall The Machine in Intercom and reconnect to restore replies.')
    return ''


def shareable(account):
    """Whether this connected account can be shared at all: one of SHAREABLE, through one of TRANSPORTS."""
    return isinstance(account, dict) and account.get('service') in SHAREABLE and (account.get('transport') or 'api') in TRANSPORTS


def lasts(account):
    """Whether a token this account's share sends keeps working after its holder leaves: a pasted key does (so a holder
    who leaves asks for a replace), a sign-in's access token ('broker') runs out within the hour (SHAREABLE)."""
    return account.get('transport') != 'broker'


def received(account):
    """A connector that came from a Fleet grant: someone else's sign-in. The owner's own one that they share with a
    Fleet (shared.origin) is not: it stays theirs to reconnect."""
    shared = account.get('shared')
    return bool(shared) and not (isinstance(shared, dict) and shared.get('origin'))


# Whose a payment account's trouble is, said on each of its signals for the review: without it, a failed payment reads as an
# alert for the whole team that asks the owner nothing
OWN_PAYMENTS = ('The owner connected this payment account themselves, so money it fails to collect or may lose is their area, also when the '
                'alert asks nothing of them: a to-do once a person has to act (no automatic retry left, or a dispute to answer), one to-do '
                'together for several that one round of work settles. That no one follows up on it yet is why it needs one. None while the '
                'service will retry by itself, or when a message shows that this customer\'s is in hand or settled')
TEAMMATES_PAYMENTS = ('A teammate connected this payment account and shares it with the owner: theirs to act on. Context and the Graph only: '
                      'no to-do or promise for the owner from it, unless a message asks the owner to step in')


def payment_accounts(accounts, views):
    """Says on each Stripe signal whose account it is (OWN_PAYMENTS, or TEAMMATES_PAYMENTS for one a teammate shares)."""
    rules = {a.get('id'): TEAMMATES_PAYMENTS if received(a) else OWN_PAYMENTS for a in accounts
             if isinstance(a, dict) and a.get('service') == 'stripe'}
    for view in views:
        if view.get('account_id') in rules:
            view['whose_account'] = rules[view['account_id']]


def covered_by(accounts, account):
    """The id of the owner's own connection that reads the same workspace (Intercom) or Stripe account as this one from a
    Fleet share, else None. A covered share rests: no sync of its own, so one workspace never comes in twice (double
    signals, double to-dos), and what it brought in moves to that own connection (merge_covered), which can also reply."""
    if not isinstance(account, dict) or account.get('service') not in SHAREABLE or not received(account):
        return None
    key = SHAREABLE[account['service']]['identity']
    identity = str(account.get(key) or '')
    if not identity:
        return None
    return next((a['id'] for a in accounts or [] if isinstance(a, dict) and a.get('id') and a.get('id') != account.get('id')
                 and a.get('service') == account['service'] and not received(a) and not a.get('retired')
                 and a.get('signals') is not False and str(a.get(key) or '') == identity), None)


# Rows that keep a connection's history of its own reads: they stay with the share (it may read again one day)
OWN_HISTORY = ('checkpoints', 'sync_activity', 'sync_daily', 'activity_accounts', 'history_backfill', 'read_gaps', 'coverage_spans', 'coverage_span_counts')


def merge_covered(accounts, store):
    """What a covered share (covered_by) brought in becomes the owner's own connection's, at each start (nothing is left
    to move after the first). A conversation both read is kept once: the share's copy, which to-dos, promises and the
    graph point at already, under the own connection's id; the own connection's later copy of it goes, with what was
    derived from it (search vectors, graph links), and a to-do made from it points at the kept copy instead. Nothing the
    owner wrote or decided is deleted. Returns {share id: messages moved}."""
    pairs = [(a['id'], own) for a in accounts or [] if isinstance(a, dict) and (own := covered_by(accounts, a))]
    moved = {}
    if not pairs:
        return moved
    for shared_id, own_id in pairs:
        count = store.merge_account(shared_id, own_id, OWN_HISTORY)
        if count:
            moved[shared_id] = count  # logged by the Store
    return moved


def _now():
    return timeutil.stamp()


def _age(stamp):
    try:
        return (timeutil.clock() - dt.datetime.fromisoformat(stamp)).total_seconds()
    except (TypeError, ValueError):
        return 1e12


def _short(fleet_id):
    return re.sub(r'[^a-z0-9]', '', str(fleet_id).lower())[-12:] or 'fleet'


class SharedConnectors:
    # Set by the app: save_config(change) applies change(config) to config.json and the running config, then restarts
    # the service when change returns True; connector_profile(service, account, token) reads the token's own profile
    # once (Intercom: GET /me) and fills the account's identity fields, raising ValueError when it doesn't work.
    save_config = None
    # soon(fn): runs fn after the request returns. The app runs it on its own thread; by itself (and in tests) at once.
    soon = staticmethod(lambda fn: fn())
    connector_profile = None
    # share_token(service, account, min_left) -> (token, seconds it works, or None when it lasts): a signed-in account's
    # fresh access token (connectors/stripe.py share_token), set by the app. Without it only a pasted token is shared.
    share_token = None

    # -- state
    def _private(self):
        return getattr(self.relay, 'private', None)

    def _my_fp(self):
        public = getattr(self.relay, 'public', None)
        checked = nc.check_keys(public) if public else None
        return checked['fingerprint'] if checked else None

    def _pins_key(self, fleet):
        return 'trust:' + fleet

    def trust(self, group):
        """(trusted admins {member: key}, unconfirmed admin ids) for one directory entry, keeping the pins."""
        kept = self.meta(self._pins_key(group['id']))
        trusted, unconfirmed, pins = ft.admins(group, kept)
        self.keep_meta(self._pins_key(group['id']), kept, pins)
        return trusted, unconfirmed

    def _work_groups(self):
        return [g for g in (self.directory().get('fleets') or []) if g.get('kind') == 'work' and g.get('id')]

    def _group(self, fleet):
        return next((g for g in (self.directory().get('fleets') or []) if g.get('id') == fleet), None)

    def _me_in(self, group):
        return next((m for m in group.get('members', []) if m.get('me')), None)

    def _share_of(self, group, service):
        return next((s for s in group.get('shared') or [] if isinstance(s, dict) and s.get('service') == service), None)

    def _held(self, fleet, service):
        """This Machine's account for a Fleet's shared connector (its own that it shares, or one it was given)."""
        return next((a for a in self.config.get('accounts', []) if a.get('service') == service
                     and isinstance(a.get('shared'), dict) and a['shared'].get('fleet') == fleet), None)

    def _token(self, account):
        path = (self.config.get('credentials') or {}).get(account.get('credential') or '')
        try:
            value = Path(path).expanduser().read_text().strip() if path else ''
        except OSError:
            return None
        if account.get('credential_variable'):
            found = dict(line.split('=', 1) for line in value.splitlines() if '=' in line)
            value = found.get(account['credential_variable'], '').strip().strip('"').strip("'")
        return value if TOKEN.fullmatch(value or '') else None

    def _read_path(self, fleet):
        base = Path(self.config['database']).expanduser().parent
        return base / f'intercom-read-{_short(fleet)}.env'

    def _sendable(self, account, min_left=0):
        """(token, seconds it works or None when it lasts) to send for this account: a pasted token as is, or a signed-in
        account's fresh access token (share_token), never its sign-in. Nothing for any other transport (TRANSPORTS)."""
        if not shareable(account):
            return None, None
        shared = account.get('shared') or {}
        if account['service'] == 'intercom' and shared.get('origin') and shared.get('read_only'):
            try:
                token = self._read_path(shared['fleet']).read_text().strip()
            except OSError:
                return None, None
            return (token, None) if TOKEN.fullmatch(token) else (None, None)
        if intercom_signin(account) or (account['service'] == 'intercom' and received(account)
                                        and not shared.get('read_only') and not shared.get('pasted')):
            # old recipients can still read, but never send another copy of the owner's sign-in; a received copy from
            # before read-only shares can't tell a pasted token from a sign-in, so only its owner's Machine sends it on
            return None, None
        if account.get('transport') != 'broker':
            return self._token(account), None
        if not self.share_token:
            return None, None
        token, left = self.share_token(account['service'], account, min_left)
        return (token, left) if token and TOKEN.fullmatch(token) else (None, None)

    def _state(self, fleet, service):
        return self.meta(f'shared:{fleet}:{service}', {}) or {}

    def _set_state(self, fleet, service, value):
        self.set_meta(f'shared:{fleet}:{service}', value)

    def _prompts(self):
        return self.meta('shared_prompts', []) or []

    def _prompt(self, kind, group, service, member, **extra):
        if kind in ('admin', 'successor', 'member') and [group['id'], member.get('member_id'), (ft.keys_of(member) or {}).get('fp')] in (self.meta('trust_declined', []) or []):
            return
        prompts = self._prompts()
        key = (kind, group['id'], service, member.get('member_id'))
        if any((p['kind'], p['fleet'], p['service'], p['member']) == key for p in prompts):
            return
        prompts.append({'id': secrets.token_hex(8), 'kind': kind, 'fleet': group['id'], 'fleet_name': str(group.get('name') or '')[:80],
                        'service': service, 'member': member.get('member_id'), 'name': str(member.get('label') or member.get('name') or '')[:80],
                        'email': str(member.get('account_email') or '')[:200], 'fp': (ft.keys_of(member) or {}).get('fp'), 'at': _now(), **extra})
        self.set_meta('shared_prompts', prompts[-MAX_PROMPTS:])

    def _drop_prompts(self, test):
        self.set_meta('shared_prompts', [p for p in self._prompts() if not test(p)])

    # -- the owner's controls (dashboard only)
    def share(self, account_id, fleet, members=()):
        """Shares this Machine's connected account with one Work Fleet: every confirmed admin, and the members ticked."""
        account = next((a for a in self.config.get('accounts', []) if a.get('id') == account_id), None)
        if not account or account.get('service') not in SHAREABLE or account.get('retired'):
            raise OwnerError('Only a connected Intercom or Stripe account can be shared')
        if not shareable(account):
            raise OwnerError('This connection can’t be shared: connect it for the team first')
        if received(account):
            raise OwnerError('This account is shared with you; only an admin of that Fleet can share it')
        group = self._group(fleet)
        me = group and self._me_in(group)
        if not group or group.get('kind') != 'work' or not me:
            raise OwnerError('Share with one of your Work Fleets')
        trusted, _ = self.trust(group)
        if me['member_id'] not in trusted:
            raise OwnerError('Only a confirmed admin of the Fleet can share a connector')
        service = account['service']
        shared = account.get('shared') or {}
        current = self._share_of(group, service)
        if (shared and shared.get('fleet') != fleet) or (current and current.get('grant') != shared.get('grant')):
            raise OwnerError('Stop the existing share first')
        if self._held(fleet, service) and self._held(fleet, service) is not account:
            raise OwnerError(f'{group.get("name") or "That Fleet"} already shares {SHAREABLE[service]["label"]}')
        identity = account.get(SHAREABLE[service]['identity'])
        if not identity:
            raise OwnerError('Connect it first, so its account is known')
        chosen = {str(m) for m in members or ()}
        approved = {}
        for m in group.get('members', []):
            keys = ft.keys_of(m)
            if m.get('me') or not keys:
                continue
            if m['member_id'] in chosen or m['member_id'] in trusted:
                approved[m['member_id']] = {'fp': keys['fp'], 'at': _now(), 'name': str(m.get('label') or m.get('name') or '')[:80]}
        declined = [m['member_id'] for m in group.get('members', []) if not m.get('me') and m['member_id'] not in approved]
        if intercom_signin(account):
            ref = secrets.token_hex(16)
            state = self._state(fleet, service) if current else {'approved': approved, 'declined': declined}
            if current:  # preserve anyone an admin approved, including one whose Machine has been offline
                state.setdefault('approved', {})
                for item in current.get('grants') or []:
                    s = item.get('s', {})
                    if s.get('fleet') == fleet and s.get('service') == service and s.get('by') in trusted and ft.verified(item, trusted[s['by']]):
                        fps = state.setdefault('vouched', {}).setdefault(s.get('to'), [])
                        if s.get('to_fp') not in fps:
                            fps.append(s['to_fp'])
            intent = {'ref': ref, 'account': account_id, 'fleet': fleet, 'grant': (current or {}).get('grant'), 'at': _now(), 'state': state}
            self.set_meta(INTERCOM_READ, intent)
            try:
                url = self.connect_start(INTERCOM_READ, nonce=ref)
            except ValueError:
                self.set_meta(INTERCOM_READ, None)
                raise
            return {'url': url}
        if not self._sendable(account, FRESH_LEFT)[0]:
            raise OwnerError('Connect it first, so its account is known')
        return self._publish_share(account, group, me, {'approved': approved, 'declined': declined})

    def share_read_delivered(self, ref, token):
        """Only a read-app callback for the owner's pending share may publish a new grant."""
        intent = self.meta(INTERCOM_READ) or {}
        if not ref or ref != intent.get('ref') or _age(intent.get('at')) > 1800:
            raise OwnerError('This sharing request expired. Start again.')
        self.set_meta(INTERCOM_READ, None)
        self.directory(refresh=True)
        group = self._group(intent['fleet'])
        me = group and self._me_in(group)
        current = group and self._share_of(group, 'intercom')
        account = next((a for a in self.config.get('accounts', []) if a.get('id') == intent['account']), {})
        if (not me or me['member_id'] not in self.trust(group)[0] or not intercom_signin(account)
                or received(account) or account.get('retired') or not account.get('workspace_id')
                or (account.get('shared') or {}).get('fleet') not in (None, intent['fleet'])
                or (current or {}).get('grant') != intent['grant']
                or (current and account.get('shared', {}).get('grant') != intent['grant'])):
            raise OwnerError('This share changed. Start again.')
        if (not isinstance(token, str) or not TOKEN.fullmatch(token) or token == self._token(account)
                or token == self._token({'credential': account.get('reply_credential')})):
            raise OwnerError('Intercom did not send a separate read-only sign-in.')
        probe = self.connector_profile('intercom', dict(account), token)
        return self._publish_share(account, group, me, intent['state'], token, probe['admin_id'])

    def _publish_share(self, account, group, me, state, read_token=None, read_admin=None):
        fleet, service = group['id'], account['service']
        identity = account[SHAREABLE[service]['identity']]
        grant_id = secrets.token_hex(16)
        stamp = _now()
        if read_token:
            _write_private(self._read_path(fleet), read_token + '\n')
        self.relay.call('POST', '/shared', {'op': 'set', 'fleet': fleet, 'service': service, 'grant': grant_id,
                                            'workspace': str(identity), 'name': str(account.get(SHAREABLE[service]['name']) or identity)[:100],
                                            **({'read_only': True} if read_token else {})}, timeout=30)
        shared = {'fleet': fleet, 'fleet_name': str(group.get('name') or '')[:80], 'service': service, 'grant': grant_id, 'at': stamp,
                  'by': me['member_id'], 'origin': True}
        if read_token:
            shared.update(read_only=True, read_admin=read_admin)
        self._save(lambda config: self._mark(config, account['id'], shared))
        self._set_state(fleet, service, {**state, 'sent': {}, 'holders': {}})
        self._drop_prompts(lambda p: p['fleet'] == fleet and p['service'] == service)
        self.directory(refresh=True)
        self.shared_round()
        return {'ok': True, 'shared_with': len(state.get('approved', {}))}

    def _mark(self, config, account_id, shared):
        for a in config.get('accounts', []):
            if a.get('id') == account_id:
                if shared:
                    a['shared'] = shared
                else:
                    a.pop('shared', None)
        return False

    def _save(self, change):
        """Applies change(config) to the running config and, through the app, to config.json."""
        restart = change(self.config)
        if self.save_config:
            self.save_config(change, restart)

    def share_stop(self, fleet, service):
        """Stops sharing: the control plane clears the flag, and every holder's Machine drops the token on its next round."""
        group = self._group(fleet)
        me = group and self._me_in(group)
        if not group or not me or me['member_id'] not in self.trust(group)[0]:
            raise OwnerError('Only a confirmed admin of the Fleet can stop sharing')
        self.relay.call('POST', '/shared', {'op': 'off', 'fleet': fleet, 'service': service}, timeout=30)
        held = self._held(fleet, service)
        if held and held['shared'].get('origin'):
            if held['shared'].get('read_only'):
                self._read_path(fleet).unlink(missing_ok=True)
            self._save(lambda config: self._mark(config, held['id'], None))
        self._set_state(fleet, service, {})
        self._drop_prompts(lambda p: p['fleet'] == fleet and p['service'] == service)
        self.directory(refresh=True)
        return {'ok': True}

    def share_ok(self, prompt_id, choice):
        """The owner on a prompt: yes or no. Share with someone, confirm an admin or the next owner, or a key change."""
        prompt = next((p for p in self._prompts() if p['id'] == prompt_id), None)
        if not prompt:
            raise OwnerError('That was answered already')
        if choice not in ('yes', 'no'):
            raise OwnerError('Choose yes or no')
        group = self._group(prompt['fleet'])
        me = group and self._me_in(group)
        member = group and next((m for m in group.get('members', []) if m.get('member_id') == prompt['member']), None)
        self._drop_prompts(lambda p: p['id'] == prompt_id)
        if choice == 'no' or not member or not me:
            if prompt['kind'] in ('recipient', 'rekey'):
                state = self._state(prompt['fleet'], prompt['service'])
                state.setdefault('declined', []).append(prompt['member'])
                self._set_state(prompt['fleet'], prompt['service'], state)
            elif prompt['kind'] in ('admin', 'successor', 'member'):  # not asked again for these keys
                self.set_meta('trust_declined', (self.meta('trust_declined', []) or [])[-200:] + [[prompt['fleet'], prompt['member'], prompt.get('fp')]])
            elif prompt['kind'] == 'optout':  # not asked again for this ask; sharing stays on (machine/shared_graph/core.py)
                self.set_meta('optout_declined', (self.meta('optout_declined', []) or [])[-200:] + [[prompt['fleet'], prompt['member'], prompt.get('asked')]])
            return {'ok': True, 'done': False}
        keys = ft.keys_of(member)
        if not keys or keys['fp'] != prompt.get('fp'):
            raise OwnerError('Their Machine has new keys since this was asked; it asks again')
        trusted, _ = self.trust(group)
        if me['member_id'] not in trusted:
            raise OwnerError('Only a confirmed admin can do that')
        if prompt['kind'] == 'optout':  # they asked to stop sharing their Work with the team (machine/shared_graph/core.py)
            return self.optout_ok(prompt, group, me, member, keys)
        if prompt['kind'] in ('admin', 'successor', 'member'):  # member: their Machine gets the team's Graph (machine/shared_graph/core.py)
            item = ft.sign(self._private(), ft.statement(prompt['kind'], group['id'], member['member_id'], keys['sign'], me['member_id'],
                                                         at=_now() if prompt['kind'] == 'member' else None))
            self.relay.call('POST', '/trust', {'fleet': group['id'], 'item': item}, timeout=30)
            self.directory(refresh=True)
            if prompt['kind'] == 'member':  # their Machine gets the graph key and what this one shares, right after
                self.graph_soon(group['id'], [prompt['name']])
            return {'ok': True, 'done': True}
        state = self._state(prompt['fleet'], prompt['service'])
        state.setdefault('approved', {})[member['member_id']] = {'fp': keys['fp'], 'at': _now(), 'name': prompt['name']}
        state['declined'] = [x for x in state.get('declined', []) if x != member['member_id']]
        state.setdefault('sent', {}).pop(member['member_id'], None)
        self._set_state(prompt['fleet'], prompt['service'], state)
        self.directory(refresh=True)
        self.shared_round()
        return {'ok': True, 'done': True}

    def member_oks(self, fleet):
        """An admin's owner, Share with all: a signed member statement for everyone waiting in this Fleet, one directory
        read, and one graph round after the request (graph_soon), not a round per person."""
        group = self._group(fleet)
        me = group and self._me_in(group)
        asks = [p for p in self._prompts() if p['kind'] == 'member' and p['fleet'] == fleet]
        if not asks:
            return {'ok': True, 'done': 0, 'names': []}
        if not me or me['member_id'] not in self.trust(group)[0]:
            raise OwnerError('Only a confirmed admin can do that')
        members = {m.get('member_id'): m for m in group.get('members', [])}
        names, gone = [], set()
        for prompt in asks:
            keys = ft.keys_of(members.get(prompt['member']) or {})
            if not keys or keys['fp'] != prompt.get('fp'):
                gone.add(prompt['id'])  # left, or new keys since: a later round asks again for those
                continue
            item = ft.sign(self._private(), ft.statement('member', fleet, prompt['member'], keys['sign'], me['member_id'], at=_now()))
            self.relay.call('POST', '/trust', {'fleet': fleet, 'item': item}, timeout=30)
            gone.add(prompt['id'])
            names.append(prompt['name'])
        self._drop_prompts(lambda p: p['id'] in gone)
        self.directory(refresh=True)
        if names:
            self.graph_soon(fleet, names)
        LOG.info('shared graph shared with all fleet=%s members=%d', fleet, len(names))
        return {'ok': True, 'done': len(names), 'names': names}

    def graph_soon(self, fleet, names):
        """After a member OK: their Machine gets the graph key and what this one shares in one graph round, run after the
        request (soon). Until it ends the dashboard says it is sending (graph_sending). OKs while it runs share one more."""
        sending = self.meta('graph_sending:' + fleet) or {}
        self.set_meta('graph_sending:' + fleet, {'names': list(dict.fromkeys([*(sending.get('names') or []), *names])), 'at': _now()})
        run = self.__dict__.setdefault('_graph_run', {'lock': threading.Lock(), 'again': False})

        def round_():
            if not run['lock'].acquire(blocking=False):
                run['again'] = True  # the round running now may have missed it: one more right after
                return
            try:
                while True:
                    run['again'] = False
                    began = {g['id']: (self.meta('graph_sending:' + g['id']) or {}).get('at') for g in self._work_groups()}
                    try:
                        self.graph_round(force=True)
                    except Exception as error:  # noqa: BLE001 - away: the next round sends it
                        LOG.info('shared graph after a member OK error=%s', type(error).__name__)
                    for fid, at in began.items():
                        if at and (self.meta('graph_sending:' + fid) or {}).get('at') == at:
                            self.set_meta('graph_sending:' + fid, None)
                    if not run['again']:
                        break
            finally:
                run['lock'].release()
            if run['again']:
                round_()
        self.soon(round_)

    def graph_sending(self, fleet):
        """How many teammates the round after a member OK is sending the team's Graph to now (0: none, or it stopped)."""
        sending = self.meta('graph_sending:' + fleet) or {}
        return len(sending.get('names') or []) if _age(sending.get('at')) < SENDING_FOR else 0

    def share_replace(self, fleet, service, token):
        """A new token for a Fleet's shared connector (someone who held it left, say): checked against the same
        workspace, saved privately, and sent under a new grant to everyone still approved."""
        token = str(token or '').strip()
        if not TOKEN.fullmatch(token):
            raise OwnerError('Paste the new access token')
        group = self._group(fleet)
        me = group and self._me_in(group)
        held = self._held(fleet, service)
        if not group or not me or me['member_id'] not in self.trust(group)[0]:
            raise OwnerError('Only a confirmed admin of the Fleet can replace the token')
        if not held:
            raise OwnerError('This Machine does not hold that connector')
        if (self._share_of(group, service) or {}).get('read_only') or held['shared'].get('read_only') or intercom_signin(held):
            raise OwnerError('Sign in with the read-only Intercom app to replace this share.')
        if not self.connector_profile:
            raise OwnerError('This Machine cannot check a token')
        probe = {k: held.get(k) for k in ('id', 'service', 'transport', 'region', *SHAREABLE[service]['fields'])}
        self.connector_profile(service, probe, token)  # the same workspace, or refused (account_identity_mismatch)
        path = (self.config.get('credentials') or {}).get(held.get('credential') or '')
        if not path:
            raise OwnerError('That account has no credential file')
        path, variable = Path(path).expanduser(), held.get('credential_variable')
        if variable:  # one line of a file other credentials share: only that line changes
            kept = [line for line in (path.read_text() if path.exists() else '').splitlines() if line.split('=', 1)[0].strip() != variable]
            _write_private(path, '\n'.join([*kept, f'{variable}={token}']) + '\n')
        else:
            _write_private(path, token + '\n')
        grant_id, stamp = secrets.token_hex(16), _now()
        identity = held.get(SHAREABLE[service]['identity'])
        self.relay.call('POST', '/shared', {'op': 'set', 'fleet': fleet, 'service': service, 'grant': grant_id, 'workspace': str(identity),
                                            'name': str(held.get(SHAREABLE[service]['name']) or identity)[:100]}, timeout=30)
        shared = {**held['shared'], 'grant': grant_id, 'at': stamp, 'by': me['member_id'], 'pasted': True}  # a token pasted here: sent on
        self._save(lambda config: (self._mark(config, held['id'], shared), True)[1])  # the service rereads the token
        state = self._state(fleet, service)
        state['sent'] = {}
        self._set_state(fleet, service, state)
        self._drop_prompts(lambda p: p['fleet'] == fleet and p['service'] == service and p['kind'] == 'replace')
        self.directory(refresh=True)
        self.shared_round()
        return {'ok': True}

    # -- every round
    def shared_round(self):
        """After each directory: publish the owner's root, ask about unconfirmed admins, send to approved recipients
        who don't hold the current grant yet, notice who left, and drop shared accounts that are no longer shared."""
        if not self._private():
            return
        groups = self._work_groups()
        self._drop_unshared(groups)
        self._ack_drops()
        for group in groups:
            me = self._me_in(group)
            if not me:
                continue
            self._root(group, me)
            trusted, unconfirmed = self.trust(group)
            if me['member_id'] not in trusted:
                continue
            members = {m['member_id']: m for m in group.get('members', []) if m.get('member_id')}
            for mid in unconfirmed:
                if mid != me['member_id']:
                    self._prompt('admin', group, '', members[mid])
            self._successor(group, me, trusted)
            for service in SHAREABLE:
                try:
                    self._send_round(group, me, trusted, service)
                except Exception as error:  # noqa: BLE001 - away, or a Network from before: the next round tries again
                    LOG.warning('shared connector round fleet=%s error=%s', group['id'], type(error).__name__)

    def _root(self, group, me):
        if me.get('role') != 'owner':
            return
        mine = self.relay.public
        if any(i.get('s', {}).get('t') == 'root' and i['s'].get('member') == me['member_id'] and i['s'].get('key') == mine['sign']
               for i in group.get('trust') or [] if isinstance(i, dict)):
            return
        item = ft.sign(self._private(), ft.statement('root', group['id'], me['member_id'], mine['sign'], me['member_id']))
        try:
            self.relay.call('POST', '/trust', {'fleet': group['id'], 'item': item}, timeout=30)
        except Exception as error:  # noqa: BLE001 - away, or a Network from before: the next round tries again
            LOG.info('fleet root not published error=%s', type(error).__name__)

    def _successor(self, group, me, trusted):
        """The owner names who takes over if they delete their account: the control plane's pick (the longest serving
        admin, else member), once their owner says OK, unless that one is a confirmed admin already."""
        if me.get('role') != 'owner':
            return
        others = [m for m in group.get('members', []) if not m.get('me')]
        heir = next((m for m in others if m.get('role') == 'admin'), others[0] if others else None)
        keys = heir and ft.keys_of(heir)
        if not keys or heir['member_id'] in trusted:
            return
        if any(i.get('s', {}).get('t') == 'successor' and i['s'].get('member') == heir['member_id'] and i['s'].get('key') == keys['sign']
               and i['s'].get('by') == me['member_id'] for i in group.get('trust') or [] if isinstance(i, dict)):
            return
        self._prompt('successor', group, '', heir)

    def _send_round(self, group, me, trusted, service):
        share = self._share_of(group, service)
        held = self._held(group['id'], service)
        if not share or not held or held['shared'].get('grant') != share.get('grant'):
            return
        if share.get('read_only') and not held['shared'].get('read_only'):
            return
        # A signed-in account's access token is asked for only when one goes out, so no round refreshes it for nothing
        lapses = not lasts(held)
        token, left = (None, None) if lapses else self._sendable(held)
        state = self._state(group['id'], service)
        approved, sent = state.setdefault('approved', {}), state.setdefault('sent', {})
        declined = set(state.get('declined') or [])
        holders = state.setdefault('holders', {})
        members = {m['member_id']: m for m in group.get('members', []) if m.get('member_id')}
        now_held = set(share.get('held') or [])
        # Who had it and left: their owner should replace the token in Intercom (a lapsing one runs out by itself)
        for mid in now_held | {share.get('by')}:  # the one who shared it holds it too
            if mid in members and mid != me['member_id']:
                holders[mid] = str(members[mid].get('label') or members[mid].get('name') or '')[:80]
        for mid, name in list(holders.items()):
            if mid not in members:
                if not lapses:
                    self._prompt('replace', group, service, {'member_id': mid, 'name': name})
                holders.pop(mid)
                approved.pop(mid, None)
        # Approvals other confirmed admins signed (their grants on the control plane) count for the key they covered. Kept
        # here once checked, so they still count after that admin leaves; one who left can't add any.
        kept = state.setdefault('vouched', {})
        for item in share.get('grants') or []:
            s = item.get('s') if isinstance(item, dict) else None
            if (isinstance(s, dict) and s.get('t') == 'grant' and s.get('fleet') == group['id'] and s.get('service') == service
                    and s.get('by') in trusted and ft.verified(item, trusted[s['by']]) and isinstance(s.get('to'), str)
                    and s.get('to_fp') not in kept.get(s['to'], [])):
                kept.setdefault(s['to'], []).append(s.get('to_fp'))
        vouched = {mid: set(fps) for mid, fps in kept.items() if mid in members}
        for mid, m in members.items():
            if not token and not lapses:
                break
            if m.get('me'):
                continue
            keys = ft.keys_of(m)
            if not keys:
                continue
            ok = mid in trusted or approved.get(mid, {}).get('fp') == keys['fp'] or keys['fp'] in vouched.get(mid, ())
            if not ok:
                if mid in approved or mid in vouched:
                    self._prompt('rekey', group, service, m)  # their Machine has new keys: nothing goes until the owner says OK again
                elif mid not in declined:
                    self._prompt('recipient', group, service, m)
                continue
            self._drop_prompts(lambda p: p['fleet'] == group['id'] and p['service'] == service and p['member'] == mid
                               and p['kind'] in ('recipient', 'rekey'))  # another admin said OK
            last = sent.get(mid) or {}
            renew = lapses and float(last.get('until') or 0) - time.time() < RENEW_LEFT  # theirs runs out soon: a fresh one
            if mid in now_held and not renew:
                continue
            if (last.get('grant') == share['grant'] and last.get('fp') == keys['fp'] and _age(last.get('at')) < RESEND_SECONDS
                    and not renew):
                continue
            if not token:
                token, left = self._sendable(held, FRESH_LEFT)
                if not token:
                    break
            self._send(group, me, service, held, token, share, m, keys)
            sent[mid] = {'grant': share['grant'], 'fp': keys['fp'], 'at': _now(), **({'until': int(time.time()) + int(left)} if lapses else {})}
        self._set_state(group['id'], service, state)

    def _send(self, group, me, service, held, token, share, member, keys):
        shared = held['shared']
        item = ft.grant(self._private(), group['id'], service, held.get(SHAREABLE[service]['identity']), token, share['grant'],
                        member['member_id'], keys['fp'], me['member_id'], _now(), read_only=shared.get('read_only', False))
        self.relay.call('POST', '/shared', {'op': 'grant', 'fleet': group['id'], 'service': service, 'item': item}, timeout=30)
        question = {'op': 'share', 'grant': item, 'token': token, 'fleet_name': str(group.get('name') or '')[:80],
                    'account': {k: held.get(k) for k in SHAREABLE[service]['fields'] if held.get(k) is not None}}
        if shared.get('read_admin'):
            question['account']['admin_id'] = shared['read_admin']
        if not shared.get('read_only'):  # _sendable only gave a pasted token: one its holders may send on
            question['pasted'] = True
        # Straight to the relay, sealed for this one Machine: never through ask(), which keeps questions in fleet_out
        self.relay.call('POST', '/ask', {'fleet': group['id'], 'kind': 'connector', 'question': question, 'to': [member['member_id']],
                                         'request_id': secrets.token_hex(16)})
        LOG.info('shared connector sent fleet=%s service=%s to=%s', group['id'], service, member['member_id'])

    def _drop_unshared(self, groups):
        by_id = {g['id']: g for g in groups}
        gone = []
        for a in self.config.get('accounts', []):
            shared = a.get('shared')
            if not isinstance(shared, dict) or shared.get('origin'):
                continue
            group = by_id.get(shared.get('fleet'))
            share = group and self._share_of(group, a.get('service'))
            if not share or share.get('grant') != shared.get('grant'):
                gone.append(a)
        if gone:
            self._queue_drops(gone, by_id)
        for a in self.config.get('accounts', []):  # an origin account of a Fleet that stopped sharing is plain again
            shared = a.get('shared')
            if isinstance(shared, dict) and shared.get('origin'):
                group = by_id.get(shared.get('fleet'))
                share = group and self._share_of(group, a.get('service'))
                if not share:
                    if shared.get('read_only'):
                        self._read_path(shared['fleet']).unlink(missing_ok=True)
                    if not group and not shared.get('read_only'):
                        continue
                    self._save(lambda config, aid=a['id']: self._mark(config, aid, None))

    def _queue_drops(self, accounts, groups):
        # Keep the cleanup and receipt before changing configuration. Otherwise a restart after removing the
        # account loses both its token path and the evidence needed to confirm removal to the Fleet.
        acks = self.meta('shared_drop_acks', []) or []
        for account in accounts:
            shared = account['shared']
            key = (shared.get('fleet'), account.get('service'), shared.get('grant'))
            ack = next((x for x in acks if (x.get('fleet'), x.get('service'), x.get('grant')) == key), None)
            if ack is None:
                ack = dict(zip(('fleet', 'service', 'grant'), key), at=_now(), accounts=[], files=[], notify=key[0] in groups and bool(key[2]))
                acks.append(ack)
            ack.setdefault('accounts', [])
            ack.setdefault('files', [])
            if not groups:
                ack['notify'] = False
            if account['id'] not in ack['accounts']:
                ack['accounts'].append(account['id'])
            path = (self.config.get('credentials') or {}).get(account.get('credential'))
            if path and path not in ack['files']:
                ack['files'].append(path)
        self.set_meta('shared_drop_acks', acks)

    def _ack_drops(self):
        """Says which shared tokens this Machine deleted; one that doesn't reach the control plane goes again next
        round, for a week at most."""
        left = []
        for ack in self.meta('shared_drop_acks', []) or []:
            if 'accounts' in ack:
                try:
                    # A replacement grant can reuse an account id and token path. Never remove that newer grant.
                    ids = [a['id'] for a in self.config.get('accounts', []) if a['id'] in ack['accounts']
                           and isinstance(a.get('shared'), dict) and not a['shared'].get('origin')
                           and (a['shared'].get('fleet'), a.get('service'), a['shared'].get('grant')) == (ack['fleet'], ack['service'], ack['grant'])]
                    if ids:
                        self.drop_shared(ids)
                    used = {Path(p).expanduser() for a in self.config.get('accounts', [])
                            if (p := (self.config.get('credentials') or {}).get(a.get('credential')))}
                    for p in ack.get('files') or []:
                        path = Path(p).expanduser()
                        if path not in used:
                            path.unlink(missing_ok=True)
                except Exception as error:
                    left.append(ack)
                    LOG.warning('shared token cleanup pending error=%s', type(error).__name__)
                    continue
            if not ack.get('notify', True):
                continue
            if _age(ack.get('at')) > 7 * 86400:
                continue
            try:
                self.relay.call('POST', '/shared', {'op': 'dropped', 'fleet': ack['fleet'], 'service': ack['service'], 'grant': ack['grant']}, timeout=30)
            except Exception as error:  # noqa: BLE001 - away, or a Network from before: next round
                if isinstance(error, OSError) or type(error).__name__ == 'NetworkUnavailable':
                    left.append(ack)  # a refusal (a Network from before, not in the Fleet any more) is not tried again
                LOG.warning('shared drop not confirmed fleet=%s error=%s', ack.get('fleet'), type(error).__name__)
        self.set_meta('shared_drop_acks', left)

    def drop_received(self):
        """The shared accounts this Machine was sent (not one it shares itself), all of them: no Fleet to hold them for."""
        ids = [a['id'] for a in self.config.get('accounts', []) if isinstance(a.get('shared'), dict) and not a['shared'].get('origin')]
        if ids:
            self._queue_drops([a for a in self.config.get('accounts', []) if a.get('id') in ids], {})
        self._ack_drops()  # finishes a prior cleanup too, even when its account is already gone
        return ids

    def drop_shared(self, ids):
        """Removes shared accounts and their token files from this Machine."""
        ids = set(ids)
        files = [(self.config.get('credentials') or {}).get(a.get('credential')) for a in self.config.get('accounts', []) if a.get('id') in ids]

        def change(config):
            names = {a.get('credential') for a in config.get('accounts', []) if a.get('id') in ids}
            config['accounts'] = [a for a in config.get('accounts', []) if a.get('id') not in ids]
            still = {a.get('credential') for a in config['accounts']}
            for name in names - still:
                (config.get('credentials') or {}).pop(name, None)
            return True
        self._save(change)
        used = {Path(p).expanduser() for a in self.config.get('accounts', [])
                if (p := (self.config.get('credentials') or {}).get(a.get('credential')))}
        for path in files:
            if path and Path(path).expanduser() not in used:
                Path(path).expanduser().unlink(missing_ok=True)
        LOG.info('shared connectors dropped count=%s', len(ids))

    # -- receiving
    def take_connector(self, ask):
        """A shared connector from a Fleet admin's Machine: kept only when everything checks out (module docstring)."""
        status, answer = 'declined', None
        try:
            answer = self._accept(ask)
            status = 'answered'
        except ft.GrantError as error:
            LOG.warning('shared connector refused member=%s reason=%s', ask.get('from'), error)
        self.relay.call('POST', '/answer', {'id': ask['id'], 'status': status, **({'answer': answer} if answer else {})})
        return status

    def _accept(self, ask):
        question = ask.get('question')
        if not isinstance(question, dict) or question.get('op') != 'share':
            raise ft.GrantError('not sealed or not a share')  # anything unsealed arrives here empty
        group = self._group(ask.get('fleet_id') or ask.get('fleet')) or (self.directory(refresh=True) and self._group(ask.get('fleet_id') or ask.get('fleet')))
        me = group and self._me_in(group)
        if not group or group.get('kind') != 'work' or not me:
            raise ft.GrantError('not a Work Fleet of this Machine')
        item, token = question.get('grant'), question.get('token')
        service = (item or {}).get('s', {}).get('service') if isinstance(item, dict) and isinstance(item.get('s'), dict) else None
        if service not in SHAREABLE or not isinstance(token, str) or not TOKEN.fullmatch(token):
            raise ft.GrantError('not a connector that can be shared')
        trusted, _ = self.trust(group)
        if ask.get('from') not in trusted:
            raise ft.GrantError('the sender is not a confirmed admin')
        hints = question.get('account') if isinstance(question.get('account'), dict) else {}
        s = ft.check_grant(item, token, group['id'], service, me['member_id'], self._my_fp(), trusted)
        if s['by'] != ask.get('from'):
            raise ft.GrantError('the grant is not the sender\'s')
        if hints.get(SHAREABLE[service]['identity']) not in (None, s['workspace']):
            raise ft.GrantError('another workspace')
        share = self._share_of(group, service)
        if not share or share.get('grant') != s['grant']:
            raise ft.GrantError('that grant was replaced or revoked')
        if share.get('read_only') and s.get('read_only') is not True:
            raise ft.GrantError('that grant is not read-only')
        held = self._held(group['id'], service)
        if held and held['shared'].get('at', '') > s['at']:
            raise ft.GrantError('older than the grant this Machine holds')
        if held and held['shared'].get('origin'):
            return {'ok': True, 'grant': s['grant']}  # this Machine shares it itself
        self._keep(group, service, s, token, hints, held, pasted=question.get('pasted') is True and s.get('read_only') is not True)
        try:
            self.relay.call('POST', '/shared', {'op': 'held', 'fleet': group['id'], 'service': service, 'grant': s['grant']}, timeout=30)
        except Exception as error:  # noqa: BLE001 - only the Fleet page's "who holds it" waits for it
            LOG.info('shared connector held not told error=%s', type(error).__name__)
        return {'ok': True, 'grant': s['grant']}

    def _keep(self, group, service, s, token, hints, held, pasted=False):
        short = _short(group['id'])
        name = f'shared-{service}-{short}'
        base = Path(self.config['database']).expanduser().parent if self.config.get('database') else Path.home()
        path = Path((self.config.get('credentials') or {}).get(name) or base / f'{name}.env').expanduser()
        _write_private(path, token + '\n')
        fleet_name = str(group.get('name') or '')[:80]
        account = {'id': held['id'] if held else f'{service}-{short}', 'service': service, 'transport': 'api',
                   'boundary': 'work:' + (fleet_name or 'Fleet'), 'credential': name, 'poll_seconds': 600,
                   **{k: str(hints[k])[:100] for k in SHAREABLE[service]['fields'] if isinstance(hints.get(k), (str, int))},
                   SHAREABLE[service]['identity']: s['workspace'],
                   'shared': {'fleet': group['id'], 'fleet_name': fleet_name, 'service': service, 'grant': s['grant'], 'at': s['at'], 'by': s['by'],
                              **({'read_only': True} if s.get('read_only') is True else {}), **({'pasted': True} if pasted else {})}}

        if held and held['shared'].get('grant') == s['grant'] and held.get('credential') == name \
                and (self.config.get('credentials') or {}).get(name) == str(path):
            # the same grant, a fresh token (Stripe's lasts an hour): the connector reads the file each time, no restart
            def renew(config):
                for a in config.get('accounts', []):
                    if a.get('id') == held['id']:
                        a['shared'] = {**a['shared'], 'at': s['at']}
                return False
            self._save(renew)
            LOG.info('shared connector renewed fleet=%s service=%s', group['id'], service)
            return

        def change(config):
            config.setdefault('credentials', {})[name] = str(path)
            taken = {a.get('id') for a in config.get('accounts', [])}
            if not held and account['id'] in taken:
                account['id'] = f'{service}-{short}-{secrets.token_hex(2)}'
            config['accounts'] = [a for a in config.get('accounts', []) if a.get('id') != account['id']] + [account]
            return True
        self._save(change)
        LOG.info('shared connector kept fleet=%s service=%s', group['id'], service)

    def connector_answered(self, item):
        """An answer to a shared connector send: nothing to keep, the control plane hears who holds it from them."""
        return item.get('kind') == 'connector'

    # -- the Fleet tab
    def shared_view(self):
        prompts = []
        for p in self._prompts():
            view = {k: p.get(k) for k in ('id', 'kind', 'fleet', 'fleet_name', 'service', 'name', 'email', 'fp', 'at')}
            held = self._held(p['fleet'], 'intercom') if p['kind'] == 'replace' and p['service'] == 'intercom' else None
            if held and (revoke := intercom_revoke(held['shared'].get('read_only'), intercom_signin(held))):
                view['departure'] = i18n.t('{} left {}.', p['name'], p['fleet_name']) + ' ' + revoke
                if held['shared'].get('origin'):
                    view['account'] = held['id']
            prompts.append(view)
        shares = []
        for group in self._work_groups():
            me = self._me_in(group)
            if not me:
                continue
            trusted, unconfirmed = ft.admins(group, self.meta(self._pins_key(group['id'])))[:2]
            names = {m['member_id']: str(m.get('label') or m.get('name') or '') for m in group.get('members', [])}
            for s in group.get('shared') or []:
                if not isinstance(s, dict) or s.get('service') not in SHAREABLE:
                    continue
                held = self._held(group['id'], s['service'])
                revoke = intercom_revoke(s.get('read_only') or (held and held['shared'].get('read_only')),
                                         held and intercom_signin(held))
                shares.append({'fleet': group['id'], 'fleet_name': group.get('name'), 'service': s['service'], 'label': SHAREABLE[s['service']]['label'],
                               'workspace': s.get('name'), 'by': names.get(s.get('by'), ''), 'held_by': [names[m] for m in s.get('held') or [] if m in names],
                               'mine': bool(held and held['shared'].get('origin')), 'have': bool(held and held['shared'].get('grant') == s.get('grant')),
                               'admin': me['member_id'] in trusted,
                               **({'stop_prompt': i18n.t('Stop sharing Intercom?') + ' ' + revoke} if revoke else {})})
            if unconfirmed and me['member_id'] in trusted:
                shares.append({'fleet': group['id'], 'fleet_name': group.get('name'), 'unconfirmed': [names.get(m, '') for m in unconfirmed]})
        candidates = []
        for group in self._work_groups():
            me = self._me_in(group)
            trusted = ft.admins(group, self.meta(self._pins_key(group['id'])))[0] if me else {}
            if me and me['member_id'] in trusted:
                candidates.append({'fleet': group['id'], 'name': group.get('name'),
                                   'members': [{'member_id': m['member_id'], 'name': str(m.get('label') or m.get('name') or ''),
                                                'email': m.get('account_email') or '', 'role': m.get('role'), 'keys': bool(ft.keys_of(m)),
                                                'confirmed': m['member_id'] in trusted}
                                               for m in group.get('members', []) if not m.get('me')]})
        own = [{'id': a['id'], 'service': a['service'], 'label': SHAREABLE[a['service']]['label'], 'workspace': a.get(SHAREABLE[a['service']]['name']) or '',
                **({} if shareable(a) else {'blocked': True}), 'read_signin': intercom_signin(a)}
               for a in self.config.get('accounts', []) if a.get('service') in SHAREABLE and not a.get('shared') and not a.get('retired')
               and a.get(SHAREABLE[a['service']]['identity'])]
        try:  # the Shared Graph: whether this Machine's Work is shared, asked off or off, per Work Fleet (machine/shared_graph/core.py)
            graph = self.sharing() if hasattr(self, 'sharing') else []
        except (ValueError, KeyError, TypeError, OSError) as error:
            LOG.info('shared graph view error=%s', type(error).__name__)
            graph = []
        return {'prompts': prompts, 'shares': shares, 'can_share': candidates, 'accounts': own, 'graph': graph}


def _write_private(path, text):
    import onboarding
    onboarding.write_private(path, text)
