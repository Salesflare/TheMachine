"""Send an owner-approved Slack message with the owner's Slack user token."""
import contextlib
import datetime
import json
from pathlib import Path
import re
import urllib.error
import urllib.parse
import urllib.request

import i18n
from machine.sources import slack_api
from machine import folding
from machine.owner_error import OwnerError
from machine.shared_accounts import received


def slack_text(body):
    """Plain draft text in Slack's own format: [text](https://url) links become <url|text>."""
    text = slack_escape(body)
    return re.sub(r'\[([^\]\n]+)\]\((https://[^)\s]+)\)', lambda m: '<' + m[2].replace('&amp;', '&') + '|' + m[1] + '>', text)


def slack_escape(body):
    return body.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def slack_post_text(action):
    if not action.get('channel_id'):
        return slack_text(action['body'])
    if not action.get('broadcast'):
        return slack_escape(action['body'])
    # Escape the original pieces first: typed Slack control codes never become markup.
    parts = re.split(SLACK_BROADCAST, action['body'], flags=re.ASCII)
    return slack_escape(parts[0]) + ''.join(slack_escape(prefix) + '<!' + name + '>' + slack_escape(tail)
                                          for prefix, name, tail in zip(parts[1::3], parts[2::3], parts[3::3]))


def slack_compared(text):
    """A message's text to compare with the one Slack gives back: Slack puts a bare address in its own marks
    (<https://x.example>, <http://x.example|x.example>, <mailto:a@x.example|a@x.example>), and & in a link as &amp;.
    A link with words of its own keeps them and its address."""
    bare = lambda m: m[1] if not m[2] else m[2] if m[1].removeprefix('mailto:').removeprefix('tel:').rstrip('/').endswith(m[2].rstrip('/')) else m[0]
    return re.sub(r'<((?:https?://|mailto:|tel:)[^<>|\s]+)(?:\|([^<>]+))?>', bare, str(text or '')).replace('&amp;', '&')


SLACK_BROADCAST = r'(^|[^\w@<!])@(channel|here|everyone)(?![\w@>]|[.-]\w)'
SLACK_NOT_MEMBER = 'You’re not a member of this Slack conversation.'
SLACK_CANNOT_POST = 'This Slack connection can’t post here.'


class SlackReadOnly(OwnerError):
    """Slack refused access before anything could be sent."""


def name_words(text):
    """A name's words, folded: case, accents and dots or underscores of a handle (yuri.viana) don't count."""
    return folding.words(str(text or '').replace('_', ' '))


def names_agree(name, known, short=False):
    """`name` is `known`: every word of the name is in it ("Sam" is "Sam Peeters"). With `short`, also when `known` is
    a shorter form of the name that starts the same, such as a first-name handle ("sam" for "Sam Peeters")."""
    wanted, have = name_words(name), name_words(known)
    if not wanted or not have:
        return False
    return set(wanted) <= set(have) or (short and have[0] == wanted[0] and set(have) <= set(wanted))


def slack_person(value, spots):
    """A Slack draft with only a name goes to who wrote the to-do's own Slack message, when that name is theirs alone."""
    if value.get('user_id') or value.get('to_email') or not isinstance(value.get('to_name'), str) or not value['to_name'].strip():
        return value
    found = {s['sender_id'] for s in spots or () if s.get('service') == 'slack' and s.get('account_id') == value.get('account_id')
             and s.get('sender_id') and not s.get('own') and names_agree(value['to_name'], str(s.get('sender_name') or ''))}
    return {**value, 'user_id': found.pop()} if len(found) == 1 else value


def slack_names_of(user):
    """Every name Slack gives a member: their real and display names (also Slack's normalized forms) and handle."""
    profile = user.get('profile') or {}
    return [str(x) for x in (user.get('real_name'), profile.get('real_name'), profile.get('real_name_normalized'),
                             profile.get('display_name'), profile.get('display_name_normalized'), user.get('name')) if x]


def graph_names_of(database, user):
    """The names the people graph knows this Slack member by: the person who holds their Slack ID (else their Slack
    email), with the name kept for them and the names on each of their identifiers. None known: []."""
    if not database or not user.get('id'):
        return []
    import sqlite3
    ids = ['slack:' + user['id']] + ['email:' + e for e in [str((user.get('profile') or {}).get('email') or '').lower()] if e]
    try:
        with contextlib.closing(sqlite3.connect('file:' + str(Path(database).expanduser()) + '?mode=ro', uri=True, timeout=5)) as db:
            row = db.execute("SELECT n.id,n.name,n.info FROM graph_nodes n, json_each(n.info,'$.identifiers') j WHERE n.kind='person' "
                             'AND j.value IN (SELECT value FROM json_each(?)) ORDER BY j.value=? DESC LIMIT 1', (json.dumps(ids), ids[0])).fetchone()
            if not row:
                return []
            try:
                held = [str(i) for i in json.loads(row[2] or '{}').get('identifiers') or ()]
            except ValueError:
                held = []
            held = json.dumps(list(dict.fromkeys([row[0], *held, *ids])))
            names = [row[1], *(r[0] for r in db.execute('SELECT name FROM graph_names WHERE node_id IN (SELECT value FROM json_each(?))', (held,))),
                     *(r[0] for r in db.execute('SELECT name FROM identity_names WHERE identifier IN (SELECT value FROM json_each(?))', (held,)))]
            return [n for n in names if isinstance(n, str) and n.strip()]
    except sqlite3.Error:
        return []


def same_person(name, user, graph_names=()):
    """The name in the draft is this Slack member. The member is fixed by their user ID (the transport checks that);
    the name only has to be one of theirs: Slack's real or display name or handle, or a name the people graph knows
    them by (graph_names_of). A first-name handle ("sam") is enough for "Sam Peeters", unless the graph knows that
    member by another name ("Sam Jones"): that is someone else."""
    slack = slack_names_of(user)
    if any(names_agree(name, known) for known in [*slack, *graph_names]):
        return True
    return (any(names_agree(name, known, short=True) for known in slack)
            and all(names_agree(name, known, short=True) for known in graph_names))


class WrongConversation(RuntimeError):
    """Slack opened a conversation with someone other than the member the message is for."""


class SlackTransport:
    """Sends one owner-approved Slack message as the owner, with their own Slack sign-in (machine/sources/slack_api.py) or
    through the Maton Slack connection they had before.
    Separate from the read-only Slack source: only these methods (look up, open the DM, post, read it
    back, or change a reaction). A channel post comes only from the Inbox; a to-do can still reply in its source thread."""
    METHODS = {'users.info': 'GET', 'users.lookupByEmail': 'GET', 'conversations.open': 'POST', 'chat.postMessage': 'POST', 'conversations.history': 'GET',
               'conversations.replies': 'GET', 'auth.test': 'GET', 'conversations.info': 'GET', 'conversations.members': 'GET',
               'reactions.add': 'POST', 'reactions.remove': 'POST'}

    def __init__(self, config, credential):
        self.config, self.credential = config, credential

    def account(self, action):
        return next(a for a in self.config['accounts'] if a['id'] == action['account_id'] and a.get('service') == 'slack')

    def call(self, action, method, params):
        account = self.account(action)
        broker = account.get('transport') == 'broker'  # signed in with Slack (machine/sources/slack_api.py): straight to Slack's Web API
        if broker:
            try:
                token = (slack_api.broker_token(self.config, account, scope=action.get('scope', 'chat:write')) if action.get('channel_id')
                         else slack_api.broker_token(self.config, account))[0]
            except slack_api.TokenError as error:
                if error.label == 'slack_missing_scope':
                    raise SlackReadOnly(i18n.t(SLACK_CANNOT_POST)) from None
                raise RuntimeError('Slack sign-in unavailable: ' + error.label) from None
            headers, url = {'Authorization': 'Bearer ' + token, 'Accept': 'application/json'}, slack_api.API + method
        else:
            secret = self.credential(self.config, account['credential'])
            found = re.findall(r'^' + re.escape(account['credential_variable']) + r'=(.*)$', secret, re.M)
            if len(found) != 1:
                raise RuntimeError('Slack credential unavailable')
            headers = {'Authorization': 'Bearer ' + found[0].strip().strip('"\''), 'Maton-Connection': account['connection_id'], 'Accept': 'application/json'}
            url = 'https://api.maton.ai/slack/api/' + method
        if self.METHODS[method] == 'GET':
            request = urllib.request.Request(url + '?' + urllib.parse.urlencode(params), headers=headers)
        else:
            request = urllib.request.Request(url, data=json.dumps(params).encode(), method='POST',
                                             headers={**headers, 'Content-Type': 'application/json; charset=utf-8'})
        with urllib.request.urlopen(request, timeout=45) as response:
            if not broker and response.headers.get('Maton-Connection') != account['connection_id']:
                raise RuntimeError('Slack connection mismatch')
            data = json.load(response)
            if action.get('channel_id') and not broker and method == 'auth.test':
                if 'chat:write' not in response.headers.get('X-OAuth-Scopes', '').replace(' ', '').split(','):
                    raise SlackReadOnly(i18n.t(SLACK_CANNOT_POST))
        if broker and isinstance(data, dict) and data.get('error') in ('invalid_auth', 'token_expired'):
            slack_api.forget_token(account)  # Slack refused it before doing anything: the next try gets a fresh one
        return data

    def react(self, action, emoji, previous):
        from machine import emoji_names
        from machine.reactions import SLACK_NAMES
        account = self.account(action)
        if account.get('transport') != 'broker' or received(account):
            return {'rejected': 'not_own'}
        action = {**action, 'scope': 'reactions:write'}
        identity = self.call(action, 'auth.test', {})
        if (not identity.get('ok') or identity.get('bot_id') or identity.get('user_id') != account['user_id']
                or identity.get('team_id') != account['team_id']):
            return {'rejected': 'not_own'}
        name = emoji or previous
        reply = self.call(action, 'reactions.add' if emoji else 'reactions.remove',
                          {'channel': action['channel_id'], 'timestamp': action['message_id'], 'name': SLACK_NAMES.get(name) or emoji_names.code(name) or name.strip(':')})
        if reply.get('ok') or reply.get('error') == ('already_reacted' if emoji else 'no_reaction'):
            return {'message_id': action['message_id']}
        return {'rejected': True}

    def person(self, action):
        reply = (self.call(action, 'users.info', {'user': action['user_id']}) if action.get('user_id')
                 else self.call(action, 'users.lookupByEmail', {'email': action['to_email']}))
        if not reply.get('ok'):
            raise OwnerError('I couldn’t find ' + action['to_name'] + ' in Slack. Nothing was sent.')
        user = reply['user']
        if user.get('deleted') or user.get('is_bot'):
            raise ValueError(action['to_name'] + '’s Slack account is deactivated or a bot. Nothing was sent.')
        found = user.get('real_name') or user.get('name') or user.get('id')
        if not user.get('id') or (action.get('user_id') and user['id'] != action['user_id']):  # the identity, never just a name
            raise OwnerError(f"That Slack user is {found}, not {action['to_name']}. Nothing was sent.")
        if not same_person(action['to_name'], user, graph_names_of(self.config.get('database'), user)):
            raise OwnerError(f"That Slack user is {found}, not {action['to_name']}. Nothing was sent.")
        return user['id']

    def preflight(self, action):
        if action['kind'] != 'slack':
            raise OwnerError('Only an owner-approved Slack message can use the Slack transport')
        if action.get('channel_id'):
            self.channel_access(action)
        else:
            action.setdefault('proof', {})['slack_send_user'] = self.person(action)

    def channel_access(self, action):
        """Read Slack's current membership and posting policy. Never join, open or retarget a conversation."""
        account = self.account(action)
        if received(account):
            raise SlackReadOnly(i18n.t(SLACK_CANNOT_POST))
        own = account.get('user_id')
        identity = self.call(action, 'auth.test', {})
        if (not own or not identity.get('ok') or identity.get('bot_id') or identity.get('user_id') != own
                or identity.get('team_id') != account.get('team_id')):
            raise SlackReadOnly(i18n.t(SLACK_CANNOT_POST))
        params = {'channel': action['channel_id']}
        info = self.call(action, 'conversations.info', params)
        channel = info.get('channel') or {}
        if info.get('error') in ('channel_not_found', 'not_in_channel') or channel.get('is_member') is False:
            raise SlackReadOnly(i18n.t(SLACK_NOT_MEMBER))
        if (not info.get('ok') or channel.get('id') != action['channel_id'] or channel.get('is_archived') or channel.get('is_im')
                or channel.get('is_read_only') or channel.get('is_thread_only') and not action.get('thread_ts')
                or channel.get('is_non_threadable') and action.get('thread_ts')):
            raise SlackReadOnly(i18n.t(SLACK_CANNOT_POST))
        if channel.get('is_member') is not True:
            # For an MPIM Slack can omit is_member. It has fewer than 100 members.
            members = self.call(action, 'conversations.members', {**params, 'limit': 100}) if channel.get('is_mpim') else {}
            if own not in (members.get('members') or []):
                raise SlackReadOnly(i18n.t(SLACK_NOT_MEMBER))
        properties = channel.get('properties') or {}
        restriction = (properties.get('threads_restricted_to' if action.get('thread_ts') else 'posting_restricted_to') or {})
        if any(restriction.values()) and own not in (restriction.get('user') or ()):
            roles = set(restriction.get('type') or ())
            profile = self.call(action, 'users.info', {'user': own}).get('user') or {} if roles else {}
            if not any(role in roles and profile.get(field) for role, field in
                       (('admin', 'is_admin'), ('owner', 'is_owner'), ('primary_owner', 'is_primary_owner'))):
                raise SlackReadOnly(i18n.t(SLACK_CANNOT_POST))
        return channel

    def channel(self, action, user_id):
        """The direct message with exactly this member: Slack's answer names who it is with (return_im), and a
        conversation with anyone else is never used."""
        reply = self.call(action, 'conversations.open', {'users': user_id, 'return_im': True})
        if not reply.get('ok'):
            raise RuntimeError('Slack direct message unavailable')
        channel = reply['channel']
        if channel.get('user') and channel['user'] != user_id or channel.get('is_im') is False:
            raise WrongConversation()
        return channel['id']

    def send(self, action, job):
        thread = action.get('thread') or {}
        try:
            user_id = None if action.get('channel_id') else (
                (action.get('proof') or {}).get('slack_send_user') or self.person(action))
            channel = action.get('channel_id') or self.place(action, user_id)
        except WrongConversation:
            return {'rejected': 'wrong_conversation'}  # nothing was posted, and it never goes to that conversation
        except urllib.error.HTTPError as error:
            if 400 <= error.code < 500 and error.code not in (408, 429):
                return {'rejected': error.code}  # refused for good; nothing was posted
            return {'not_sent': True}
        except Exception:
            return {'not_sent': True}  # nothing was posted yet; try again shortly
        try:
            # No unfurls, of pages or media: Slack would fetch a link in the text before anyone taps it
            ts = action.get('thread_ts') or thread.get('ts')
            reply = self.call(action, 'chat.postMessage', {'channel': channel, 'text': slack_post_text(action),
                                                           'unfurl_links': False, 'unfurl_media': False, 'link_names': False,
                                                           **({'thread_ts': ts} if ts else {})})
        except SlackReadOnly:
            return {'rejected': 'missing_scope'}
        except urllib.error.HTTPError as error:
            if error.code == 429:
                return {'not_sent': True}  # Slack refused it for now and posted nothing: send it again shortly
            # A refused request (4xx) posted nothing; a server error might have.
            return {'rejected': error.code} if 400 <= error.code < 500 and error.code != 408 else {}
        except Exception:
            return {}  # unknown outcome: reconcile checks the conversation, never resends
        if reply.get('ok'):
            return {'message_id': f"slack:{channel}:{reply['ts']}", 'channel_id': channel, 'user_id': user_id}
        if reply.get('error') == 'ratelimited':
            return {'not_sent': True}
        return {'rejected': reply.get('error') or 'unknown'}

    def place(self, action, user_id):
        """The conversation it goes to: the DM with this member, or, for a reply in a thread, that thread's channel.
        A thread in their DM is used only when it is the DM Slack opens with them."""
        thread = action.get('thread') or {}
        if thread and not thread.get('dm'):
            return thread['channel_id']
        channel = self.channel(action, user_id)
        if thread and channel != thread['channel_id']:
            raise WrongConversation()
        return channel

    def reconcile(self, action, job):
        user_id = None if action.get('channel_id') else self.person(action)
        channel = action.get('channel_id') or self.place(action, user_id)
        since = datetime.datetime.fromisoformat(job['created_at']).timestamp() - 60
        thread = action.get('thread') or {}
        ts = action.get('thread_ts') or thread.get('ts')
        reply = (self.call(action, 'conversations.replies', {'channel': channel, 'ts': ts, 'oldest': f'{since:.6f}', 'limit': 50}) if ts
                 else self.call(action, 'conversations.history', {'channel': channel, 'oldest': f'{since:.6f}', 'limit': 50}))
        owner = self.account(action).get('user_id')
        text = slack_compared(slack_post_text(action))
        found = [m for m in reply.get('messages', []) if m.get('user') == owner and slack_compared(m.get('text')) == text and m.get('ts') != ts]
        return {'message_id': f"slack:{channel}:{found[0]['ts']}", 'channel_id': channel, 'user_id': user_id} if len(found) == 1 else {}
