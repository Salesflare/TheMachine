"""Microsoft Teams: chats (1:1, group and meeting chats), and with an admin's OK channel messages, meeting transcripts and
Copilot's meeting notes. Reads are GET requests to Microsoft Graph through machine/sources/ms_graph.py. Its one write is a reply the
owner approved, in the 1:1, group or meeting chat its to-do came from (Sender, through teams_send.TeamsTransport);
never a channel post. Each message also carries its "Open in Teams" link (source_url).

The sign-in is the one the Machine has for that work address (like connectors/docs.py): Outlook's, when it is
connected, else one of its own (`own_grant`), through the same Microsoft app and token broker. Delegated scopes only,
each asked in its own consent and never by Outlook:

- Chat.Read: the owner's 1:1, group and meeting chats. No admin needed (unless the organization lets no app in
  without one).
- ChatMessage.Send: a reply in one of those chats, only after the owner's Send. Asked with Chat.Read; no admin needed.
  A connection from before it says "Reconnect to send replies" (state["missing"]["replies"]) and sends nothing.
- Admin consent, an optional second step that never holds up the chats: Team.ReadBasic.All, Channel.ReadBasic.All and
  ChannelMessage.Read.All (channel messages of the teams the owner is in); OnlineMeetings.Read,
  OnlineMeetingTranscript.Read.All (a meeting's transcript) and OnlineMeetingAiInsight.Read.All (Copilot's notes and
  action items; Microsoft serves them only to a user with a Microsoft 365 Copilot license). Team.ReadBasic.All,
  Channel.ReadBasic.All and OnlineMeetings.Read need no admin by themselves; they come in that step because they are
  only useful with the others.

What reads what, and how often (Graph throttles Teams per app and tenant; every 429 or 503 waits its Retry-After):
- Chats: the chat list ordered by last message is the change feed. Only chats with a message since the last pass are
  read, each from its own cursor (lastModifiedDateTime, so edits and deletions come too). Change notifications would
  need a public endpoint per Machine and Delta for chats is application-only, so neither is used.
- Channels: the channel's own list, ordered by its threads' last activity, with replies expanded, until a thread is
  older than the cursor. Teams and channels are listed again once a day.
- Meetings: a meeting chat's "meeting ended" or "transcript ready" system message queues that meeting. It is looked
  up by its join link, then Copilot's notes and the transcript are read, for up to two days while Microsoft makes them.
  Without them the meeting chat is what there is (it is read as a chat either way). The connection's card says what
  is missing and why (state["missing"]).

A chat or channel with more changes than a run reads is read on in the next runs, newest first (state["rest"]); until
then the connection doesn't say it is caught up.

Bots, apps and Teams' system messages are left out. The first import reads the last `bootstrap_days` (7); older chat
messages come in as history only (machine/app/history.py), after the first look, one page at a time.

Graph's 403, 404 or 410 on one chat, channel, team or meeting is about that one (refused, or deleted): it is set aside
and the others are read, like Slack's refused conversations. A 410 on a list's next page (its page token expired) reads
that list again from its first page, once. Only the sign-in itself (expired, revoked, a scope not granted) asks to
connect again.

Personal Microsoft accounts have no Teams chats in Graph: work and school accounts only."""
import datetime as dt
from html.parser import HTMLParser
import hashlib
import re
from machine import google_links
import timeutil
import urllib.parse

from machine.sources import doc_shared
from machine.text import without_tags

KINDS = {'teams.message': 'Teams message', 'teams.notes': 'Teams notes', 'teams.transcript': 'Teams transcript'}
# How each kind reads in the message viewer (email, chat, notification or card) and the app its link opens in
# (machine/store/message_view.py; docs/adding-a-source.md, "How a message reads")
VIEWS = {'teams.message': 'chat', 'teams.notes': 'card', 'teams.transcript': 'card'}
APP = 'Teams'
CHAT_SCOPE = 'Chat.Read'
SEND_SCOPE = 'ChatMessage.Send'  # a chat reply after the owner's Send (Sender)
CHANNEL_SCOPES = ('Team.ReadBasic.All', 'Channel.ReadBasic.All', 'ChannelMessage.Read.All')
MEETING_SCOPE, TRANSCRIPT_SCOPE, INSIGHT_SCOPE = 'OnlineMeetings.Read', 'OnlineMeetingTranscript.Read.All', 'OnlineMeetingAiInsight.Read.All'
ADMIN_SCOPES = CHANNEL_SCOPES + (MEETING_SCOPE, TRANSCRIPT_SCOPE, INSIGHT_SCOPE)
SETUP = {
    'label': 'Microsoft Teams',
    'account': {'id': 'teams', 'service': 'teams', 'transport': 'broker', 'boundary': 'work', 'poll_seconds': 300},
    'what': 'Chats, meeting chats and meeting notes. Replies only after you press Send.',
    'note': 'Signs in with Microsoft for your work address. Channels and meeting transcripts need your admin’s OK.',
    'ask': [('email', 'Your Microsoft work address')],
    # a hosted Machine: its account page's Teams part signs in (Connect Microsoft Teams), and + Add starts the same
    'account_page': 'teams',
    'hints': {'teams_not_connected': 'Connect Microsoft Teams again',
              'teams_signin_expired': 'Connect Microsoft Teams again',
              'teams_not_granted': 'Connect Microsoft Teams again',
              'teams_work_only': 'Teams needs a work or school account'}}
TEAMS_HOSTS = ('teams.microsoft.com', 'teams.cloud.microsoft', 'teams.live.com')
OVERLAP = dt.timedelta(hours=2)  # each pass rereads this far back: a message edited or sent during the last one
MAX_CHATS = 25          # chats read per run; the rest the next run (a few minutes later)
CHAT_PAGES = 10         # chat list pages per pass (50 each)
MESSAGE_PAGES = 4       # message pages per chat per run (50 each); the rest waits in state['rest'], read on in the next runs
REST_READS = 5          # of those, how many a run reads on, once the chats with new messages are read
REST_FOR = dt.timedelta(minutes=5)  # runs that only read on what is left, before new messages are looked for again
GAP_DAYS = 90           # after a time without a good read, how far back the first one goes at most
LATE_DAYS = 30          # a message that old by the time it comes in is history, never a to-do (as late mail)
MAX_CHANNELS = 10       # channels read per run, in turn
CHANNEL_PAGES = 2
MAX_MEETINGS = 5        # meetings looked at per run
MEETING_DAYS = 2        # a meeting's notes and transcript are looked for this long after it ended
CURSORS_KEEP = 1000
SEEN_KEEP = 500
BODY_CHARS = 40_000
NOTES_CHARS = 40_000
TRANSCRIPT_CHARS = 400_000
MEETING_EVENTS = ('#microsoft.graph.callEndedEventMessageDetail', '#microsoft.graph.callTranscriptEventMessageDetail',
                  '#microsoft.graph.callRecordingEventMessageDetail')
# What the card says is missing (state["missing"]), by part: 'admin' (the admin's OK isn't there), 'blocked' (the
# organization turned Graph access off), 'license' (Copilot's notes need a Microsoft 365 Copilot license), 'reconnect'
# (replies: connected before Teams asked for ChatMessage.Send; Reconnect adds it)
PARTS = ('channels', 'transcripts', 'notes', 'replies')


def stamp(value):
    try:
        text = str(value or '').replace('Z', '+00:00')
        text = re.sub(r'(\.\d{6})\d+', r'\1', text)  # Graph sends seven fraction digits
        parsed = dt.datetime.fromisoformat(text)
    except (TypeError, ValueError):
        return None
    return (parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)).astimezone(dt.timezone.utc)


def zulu(moment):
    return moment.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%fZ')[:-4] + 'Z'


def teams_link(url):
    parts = urllib.parse.urlsplit(str(url or ''))
    return url if parts.scheme == 'https' and parts.hostname in TEAMS_HOSTS else None


SET_ASIDE_KEEP = 100


REFUSED = (403, 404, 410)  # one chat, channel, team or meeting refused (403), not found (404) or deleted (410)


def refused(error):
    """Graph's 403, 404 or 410 on one chat, channel or meeting (the owner left it, it belongs to another organization,
    a policy keeps it from this app, or it was deleted): about that one, not the sign-in. A scope not granted
    (teams_not_granted) and an expired sign-in (teams_signin_expired, 401) stay the connection's."""
    return getattr(error, 'category', None) == 'teams_http' and getattr(error, 'status', None) in REFUSED


def set_aside(state, key, aside):
    """Notes one chat or channel Graph refused (`aside`) or read again (not `aside`) in state['set_aside']: the others are
    read all the same, and the connection keeps saying it is connected."""
    kept = [k for k in state.get('set_aside') or [] if k != key] + ([key] if aside else [])
    if kept:
        state['set_aside'] = kept[-SET_ASIDE_KEEP:]
    else:
        state.pop('set_aside', None)


class _Text(HTMLParser):
    """A Teams message's HTML as plain text: paragraphs and line breaks kept, @mentions as the name, emoji as itself."""
    BREAKS = {'br', 'p', 'div', 'li', 'tr', 'h1', 'h2', 'h3', 'blockquote'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.own, self.quoting = [], [], 0  # own: the text outside any quote (a reply's quoted message)

    def add(self, text):
        self.out.append(text)
        if not self.quoting:
            self.own.append(text)

    def handle_starttag(self, tag, attrs):
        if tag == 'blockquote':
            self.quoting += 1
        if tag in self.BREAKS:
            self.add('\n')
        if tag == 'li':
            self.add('- ')
        if tag == 'emoji':
            self.add(dict(attrs).get('alt') or '')
        if tag == 'img' and not dict(attrs).get('itemtype', '').endswith('Emoji'):
            self.add('[image]')

    def handle_endtag(self, tag):
        if tag in self.BREAKS:
            self.add('\n')
        if tag == 'blockquote' and self.quoting:
            self.quoting -= 1

    def handle_data(self, data):
        self.add(data)


def _tidy(parts):
    text = ''.join(parts).replace('\xa0', ' ')
    text = '\n'.join(' '.join(line.split()) for line in text.splitlines())
    return re.sub(r'\n{3,}', '\n\n', text).strip()


def html_parts(body):
    """(text, own) of a Teams message's body: all of it as plain text, and only what its sender wrote, without the
    message a reply quotes (Teams' <blockquote itemtype="http://schema.skype.com/Reply">). own is None when the HTML
    can't be read: whose words are whose is then not known."""
    content = str((body or {}).get('content') or '')
    if str((body or {}).get('contentType') or 'html').lower() != 'html':
        return content.strip(), content.strip()
    parser = _Text()
    try:
        parser.feed(content)
        parser.close()
    except Exception:  # noqa: BLE001 - malformed HTML: its text without tags
        return without_tags(content).strip(), None
    return _tidy(parser.out), _tidy(parser.own)


def html_text(body):
    return html_parts(body)[0]


def signin(config, account, helpers):
    """The sign-in to call with: the Teams account itself, with Outlook's transport and credential when Outlook is
    connected for that address, else its own sign-in (own_grant, kept under the same address in machine/sources/mail_grants.py).
    Never one a Fleet shares (someone else's)."""
    email = str(account.get('email') or '').strip().lower()
    if not email:
        raise helpers.SourceError('teams_not_connected')
    if account.get('own_grant') and account.get('transport') == 'broker':
        return {'id': account['id'], 'email': email, 'transport': 'broker',
                **{k: account[k] for k in ('connected_at', 'tenant_id') if account.get(k)}}
    found = next((a for a in config.get('accounts', []) if a.get('service') in ('outlook', 'outlook_calendar') and not a.get('shared')
                  and str(a.get('email') or '').lower() == email and a.get('transport') in ('broker', 'graph')), None)
    base = found or (account if account.get('transport') in ('broker', 'graph') else None)
    if not base:
        raise helpers.SourceError('teams_not_connected')
    return {'id': account['id'], 'email': email, 'transport': base['transport'],
            **{k: base[k] for k in ('credential', 'connected_at', 'tenant_id') if base.get(k)}}


class Source:
    def __init__(self, config, account, helpers):
        from machine.sources import ms_graph
        self.api, self.config, self.account, self.helpers = ms_graph, config, account, helpers
        self.signin = signin(config, account, helpers)
        if ms_graph.personal(self.signin):
            raise helpers.SourceError('teams_work_only')
        self.members, self.me, self.calls, self.left = {}, None, 0, None

    def call(self, method, params=None, raw=False):
        self.calls += 1
        try:
            return self.api.call(self.config, self.helpers.credential, self.signin, method, params, raw=raw)
        except self.api.GraphError as error:
            raise self.mapped(error) from None

    def mapped(self, error):
        """A Graph error as the connection's SourceError: the sign-in, the network, a page, or Graph's HTTP answer."""
        SourceError = self.helpers.SourceError
        if error.category == 'microsoft_scope_not_granted':
            return SourceError('teams_not_granted', 403)
        if error.category == 'microsoft_signin_blocked':
            return SourceError('microsoft_signin_blocked', retry_after=error.retry_after)
        if 'signin_expired' in error.category or 'signin_pending' in error.category:
            return SourceError('teams_signin_expired', error.status, retry_after=error.retry_after)
        if error.category in ('microsoft_broker_not_configured', 'microsoft_signin_unreadable') or \
                (error.category == 'microsoft_broker' and error.status == 404):
            return SourceError('teams_not_connected')
        if error.category in ('timeout', 'microsoft_broker_unreachable', 'microsoft_signin_unreachable'):
            return SourceError('teams_network')
        if error.category in ('unexpected_graph_link', 'repeated_graph_page', 'invalid_json', 'response_too_large'):
            return SourceError('teams_invalid_page')
        return SourceError('teams_http', error.status, retry_after=error.retry_after)

    def pages(self, method, params, most):
        """Up to `most` pages of a list: (items, whether more were left). A next link Graph no longer serves (410: its
        page token expired) reads the list again from its first page, once, without giving an item twice: at most
        2 * `most` + 1 calls. self.left is then the next link when `most` ended it, None when the list did."""
        self.left = None
        seen, given, first, again, n = set(), set(), params, True, 0
        while n < most:
            n += 1
            try:
                page = self.call(method, params)
            except self.helpers.SourceError as error:
                if not (again and '$link' in params and error.category == 'teams_http' and error.status == 410):
                    raise
                seen, params, again, n = set(), first, False, 0
                continue
            if not isinstance(page, dict) or not isinstance(page.get('value', []), list):
                raise self.helpers.SourceError('teams_invalid_page')
            items = [i for i in page.get('value') or [] if isinstance(i, dict) and not (i.get('id') and str(i['id']) in given)]
            given.update(str(i['id']) for i in items if i.get('id'))
            yield items
            link = page.get('@odata.nextLink')
            if not link:
                return
            if link in seen:
                raise self.helpers.SourceError('teams_invalid_page')
            seen.add(link)
            params = {k: v for k, v in params.items() if '{' + k + '}' in self.api.READ[method][1]} | {'$link': link}
        self.left = params['$link']

    def granted(self):
        try:
            return {str(s).rsplit('/', 1)[-1] for s in self.api.scopes(self.config, self.helpers.credential, self.signin)}
        except self.api.GraphError as error:
            if error.status == 404 or error.category in ('microsoft_broker_not_configured', 'microsoft_signin_unreadable'):
                raise self.helpers.SourceError('teams_not_connected') from None
            if 'not_signed_in' in error.category:
                raise self.helpers.SourceError('teams_not_connected') from None
            raise self.helpers.SourceError('teams_network', error.status) from None

    def whoami(self):
        if self.me is None:
            me = self.call('me', {'$select': 'id,mail,userPrincipalName'})
            if not isinstance(me, dict) or not me.get('id'):
                raise self.helpers.SourceError('teams_invalid_user')
            email = self.api.identity(me)
            if email and email != self.signin['email']:
                raise self.helpers.SourceError('account_identity_mismatch')
            self.me = str(me['id'])
        return self.me

    def chat_members(self, chat_id):
        """{user id: (name, email)} of a chat's people (its members list, Chat.Read), once per run."""
        if chat_id not in self.members:
            found = {}
            for items in self.pages('teams.chat.members', {'chat': chat_id}, 3):
                for m in items:
                    uid = m.get('userId')
                    if uid:
                        found[str(uid)] = (' '.join(str(m.get('displayName') or '').split())[:80], str(m.get('email') or '').strip().lower())
            # Graph lists members in no fixed order: sorted, a chat's name and its messages' "to" stay the same on every
            # read, so a message read again is not taken for an edit (a new version, read again by the review)
            self.members[chat_id] = dict(sorted(found.items(), key=lambda kv: (kv[1][0].casefold(), kv[1][1], kv[0])))
        return self.members[chat_id]


# ------------------------------------------------------------------------------------------------ messages

def sender(raw):
    """(user id, name) of a person's message, or None for a bot, an app or Teams itself."""
    who = raw.get('from') if isinstance(raw.get('from'), dict) else {}
    user = who.get('user') if isinstance(who.get('user'), dict) else None
    if not user or who.get('application') or who.get('device') or not user.get('id'):
        return None
    return str(user['id']), ' '.join(str(user.get('displayName') or '').split())[:80]


def person_message(raw):
    """Whether a message is a person's own words: not a system event, a bot or app post, or a typing signal."""
    return raw.get('messageType') == 'message' and sender(raw) is not None


def to_read(raw):
    """A person's message, or that one was deleted, with or without who wrote it."""
    return person_message(raw) or raw.get('messageType') == 'message' and bool(raw.get('deletedDateTime')) and not raw.get('from')


def chat_name(chat, members, me):
    topic = ' '.join(str(chat.get('topic') or '').split())
    if topic:
        return topic[:200]
    others = [name for uid, (name, _) in members.items() if uid != me and name]
    return (', '.join(others[:3]) + (f' +{len(others) - 3}' if len(others) > 3 else '')) if others else 'Teams chat'


def message_event(account, chat, raw, members, me):
    """One person's chat or channel message as a teams.message event. chat: {id, kind, name, url, join_url} where id
    is the conversation (a chat, or a channel thread: '<channel id>:<root message id>')."""
    gone = bool(raw.get('deletedDateTime'))  # deleted in Teams: its text goes here too (the sources guide, "Deleted at the source")
    who = sender(raw) or (gone and ('', ''))  # Graph may no longer say who wrote it
    at = stamp(raw.get('createdDateTime'))
    if not who or not raw.get('id') or not at:
        raise ValueError('not a person message')
    uid, name = who
    body = raw.get('body')
    body, own = html_parts({**body, 'content': google_links.keep_links(body.get('content'))} if isinstance(body, dict) else body)
    attachments = [a for a in raw.get('attachments') or [] if isinstance(a, dict)]
    if attachments:
        names = [str(a.get('name') or '').strip() for a in attachments if a.get('contentType') == 'reference' and a.get('name')]
        if names:
            body = (body + '\n' if body else '') + '\n'.join('[file] ' + n[:200] for n in names[:10])
    subject = ' '.join(str(raw.get('subject') or '').split())
    if subject:
        body = subject + '\n' + body
        own = None if own is None else subject + '\n' + own
    if gone:
        body = own = ''
    email = (members.get(uid) or ('', ''))[1] or str(((raw.get('from') or {}).get('user') or {}).get('userPrincipalName') or '').lower()
    mine = uid == me
    others = [e for u, (_, e) in members.items() if u != me and e]
    quoted = own != body or any(isinstance(a, dict) and a.get('contentType') == 'messageReference' for a in raw.get('attachments') or [])
    mentions = [m for m in raw.get('mentions') or [] if isinstance(m, dict)]
    link = teams_link(raw.get('webUrl')) or teams_link(chat.get('url'))
    first = body.splitlines()[0] if body else '(message)'
    metadata = {'chat_id': chat['id'], 'chat_kind': chat['kind'], 'chat_name': chat['name'], 'message_id': str(raw['id']),
                'reply_to': str(raw.get('replyToId') or '') or None, 'user_id': uid, 'from': name or email or 'Someone',
                'sender_display': name or None, 'from_email': email or None, 'from_me': mine,
                'to': others[:25] if chat['kind'] != 'channel' else [],
                # who heard it is known only when every other member has an address (a channel's members are not listed)
                'to_complete': chat['kind'] != 'channel' and bool(others) and len(others) == len([u for u in members if u != me]) <= 25,
                # what the sender wrote, apart from a message the reply quotes: None when it can't be told apart
                'quoted': quoted, **({'own_text': own[:BODY_CHARS] if own is not None else None} if quoted else {}),
                'mentions_me': any(str(((m.get('mentioned') or {}).get('user') or {}).get('id') or '') == me for m in mentions),
                'importance': raw.get('importance') if raw.get('importance') in ('high', 'urgent') else None,
                'edited_at': raw.get('lastEditedDateTime'), 'source_url': link, 'truncated': len(body) > BODY_CHARS,
                **({'join_url': chat['join_url']} if chat.get('join_url') else {})}
    named = [] if gone else [{'title': str(a.get('name') or '')[:200], 'url': str(a['contentUrl'])[:2000]} for a in attachments
                             if a.get('contentType') == 'reference' and str(a.get('contentUrl') or '').startswith('https://')]
    if named:  # the files it shares, where they are (machine/sources/doc_shared.py)
        metadata[doc_shared.DOCUMENTS] = named[:doc_shared.LISTED]
    if isinstance(raw.get('reactions'), list):
        known = {'like': '👍', 'heart': '❤️', 'laugh': '😂', 'surprised': '😮', 'sad': '😢', 'angry': '😠'}
        counts = {}
        for r in raw['reactions'][:200]:
            emoji = str(r.get('reactionType') or '')[:32]
            emoji = known.get(emoji, emoji)
            if emoji:
                uid = ((r.get('user') or {}).get('user') or {}).get('id')
                n, own = counts.get(emoji, (0, False))
                counts[emoji] = (n + 1, own or uid == me)
        metadata['reaction_counts'] = [[e, *info] for e, info in counts.items()]
    return {'account_id': account['id'], 'source_id': 'teams:' + hashlib.sha256((chat['id'] + ':' + str(raw['id'])).encode()).hexdigest()[:40],
            'kind': 'teams.message', 'occurred_at': at.isoformat(), 'title': f'{chat["name"]}: {first}'[:1000],
            'body': body[:BODY_CHARS], 'metadata': metadata, 'deleted': gone, **({'gone': 'deleted'} if gone else {})}


def chat_info(source, chat):
    """{id, kind, name, url, join_url, organizer} for a chat from the chat list or a GET of it."""
    kind = {'oneOnOne': 'oneOnOne', 'group': 'group', 'meeting': 'meeting'}.get(chat.get('chatType'), 'group')
    members = source.chat_members(chat['id'])
    meeting = chat.get('onlineMeetingInfo') if isinstance(chat.get('onlineMeetingInfo'), dict) else {}
    organizer = (meeting.get('organizer') or {}) if isinstance(meeting.get('organizer'), dict) else {}
    return {'id': str(chat['id']), 'kind': kind, 'name': chat_name(chat, members, source.whoami()), 'url': chat.get('webUrl'),
            'join_url': teams_link(meeting.get('joinWebUrl')), 'organizer': str(organizer.get('id') or '') or None}


def late(events, config, now):
    """The page with what happened over LATE_DAYS ago marked `late`: kept as history, never a to-do (Store.commit_page)."""
    line = (now - dt.timedelta(days=max(LATE_DAYS, int(config.get('bootstrap_days', 7) or 7)))).isoformat()
    return [{**e, 'late': True} if e['kind'] == 'teams.message' and not e['deleted'] and e['occurred_at'] < line else e for e in events]


def read_chat(source, account, chat, since, state, before=None):
    """A chat's messages changed since `since` (and until `before`), newest first: (events, newest change seen, meetings
    it ended, and when it ran out of pages before `since`, the moment to read on back from, else None)."""
    info = chat_info(source, chat)
    events, newest, oldest, meetings = [], since, None, []
    params = {'chat': info['id'], '$top': 50, '$orderby': 'lastModifiedDateTime desc',
              '$filter': f'lastModifiedDateTime gt {zulu(since)}' + (f' and lastModifiedDateTime lt {zulu(before)}' if before else '')}
    skipped = source.helpers.Skips('teams_invalid_message')
    done = False
    for items in source.pages('teams.chat.messages', params, MESSAGE_PAGES):
        for raw in items:
            changed = stamp(raw.get('lastModifiedDateTime')) or stamp(raw.get('createdDateTime'))
            if changed and changed <= since:
                done = True
                break
            newest = max(newest, changed) if changed else newest
            oldest = min(oldest or changed, changed) if changed else oldest
            detail = (raw.get('eventDetail') or {}).get('@odata.type') if isinstance(raw.get('eventDetail'), dict) else None
            if info['kind'] == 'meeting' and detail in MEETING_EVENTS and info['join_url']:
                meetings.append({'chat': info['id'], 'url': info['join_url'], 'organizer': info['organizer'],
                                 'ended': (stamp(raw.get('createdDateTime')) or changed).isoformat()})
            if not to_read(raw):
                continue  # Teams' own notices, bots and apps
            event = skipped.take(message_event, account, info, raw, source.members.get(info['id']) or {}, source.whoami())
            if event is not skipped.SKIPPED:
                events.append(event)
        if done:
            break
    skipped.note(state)
    # a millisecond over the oldest one read: others of that same moment are read again, never passed over
    rest = oldest + dt.timedelta(milliseconds=2) if source.left and not done and oldest else None
    return events, newest, meetings, rest


def active_chats(source, floor):
    """The chats with a message since `floor`, newest first (the list ordered by its last message: Graph's change feed
    for a user's chats). [(chat, last message time)]"""
    out = []
    params = {'$top': 50, '$expand': 'lastMessagePreview', '$orderby': 'lastMessagePreview/createdDateTime desc'}
    for items in source.pages('teams.chats', params, CHAT_PAGES):
        for chat in items:
            last = stamp(((chat.get('lastMessagePreview') or {}) if isinstance(chat.get('lastMessagePreview'), dict) else {}).get('createdDateTime'))
            last = last or stamp(chat.get('lastUpdatedDateTime'))
            if not chat.get('id') or not last:
                continue
            if last < floor:
                return out
            out.append((chat, last))
    return out


# ------------------------------------------------------------------------------------------------ channels

def channel_list(source, state, now):
    """[[team id, channel id, 'Team / channel']], listed again once a day."""
    kept = state.get('channel_list') or {}
    if kept.get('at') and stamp(kept['at']) and stamp(kept['at']) > now - dt.timedelta(days=1):
        return kept.get('items') or []
    items = []
    for teams in source.pages('teams.joined', {'$select': 'id,displayName'}, 5):
        for team in teams:
            try:
                for channels in source.pages('teams.channels', {'team': team['id'], '$select': 'id,displayName,membershipType'}, 2):
                    items += [[str(team['id']), str(c['id']), f"{' '.join(str(team.get('displayName') or '').split())[:80]} / "
                                                               f"{' '.join(str(c.get('displayName') or '').split())[:80]}"]
                              for c in channels if c.get('id')]
            except source.helpers.SourceError as error:
                if not refused(error) or error.status == 403:
                    raise  # a 403 stays the admin's whole OK (missing['channels']), as before
                continue  # one team deleted or archived (404, 410): the other teams' channels are read
    state['channel_list'] = {'at': now.isoformat(), 'items': items[:300]}
    return state['channel_list']['items']


def thread_activity(root):
    """A channel thread's last change: its root's or any reply's."""
    times = [stamp(root.get('lastModifiedDateTime')), stamp(root.get('createdDateTime'))]
    times += [stamp(r.get('lastModifiedDateTime')) or stamp(r.get('createdDateTime')) for r in root.get('replies') or [] if isinstance(r, dict)]
    times = [t for t in times if t]
    return max(times) if times else None


def read_channel(source, account, team, channel, name, since, state, link=None):
    """A channel's threads with activity since `since`, from Graph's next link on when given: the root and its replies,
    each thread its own conversation. (events, newest activity, the next link when more of them are left, else None)."""
    events, newest = [], since
    skipped = source.helpers.Skips('teams_invalid_message')
    me, stop = source.whoami(), False
    params = {'team': team, 'channel': channel, **({'$link': link} if link else {'$top': 50, '$expand': 'replies'})}
    for items in source.pages('teams.channel.messages', params, CHANNEL_PAGES):
        for root in items:
            active = thread_activity(root)
            if not active or active <= since:
                stop = True  # sorted by the thread's last activity: the rest is older
                break
            newest = max(newest, active)
            info = {'id': channel + ':' + str(root.get('id')), 'kind': 'channel', 'name': name, 'url': root.get('webUrl')}
            for raw in [root] + [r for r in root.get('replies') or [] if isinstance(r, dict)]:
                changed = stamp(raw.get('lastModifiedDateTime')) or stamp(raw.get('createdDateTime'))
                if not to_read(raw) or not changed or changed <= since:
                    continue
                event = skipped.take(message_event, account, info, raw, {}, me)
                if event is not skipped.SKIPPED:
                    events.append(event)
        if stop:
            break
    skipped.note(state)
    return events, newest, None if stop else source.left


def read_rest(source, account, item, state):
    """The next pages of what one chat or channel had more of than a run reads (state['rest']): (events, meetings it
    ended, what is still left of it or None). One Graph refuses is set aside, as in a regular turn; a channel's next
    link that ran out starts from its first page, once."""
    since = stamp(item['since'])
    try:
        if item.get('chat'):
            chat = source.call('teams.chat', {'chat': item['chat']})
            events, _, ended, rest = read_chat(source, account, chat, since, state, stamp(item['before']))
            return events, ended, {**item, 'before': rest.isoformat()} if rest else None
        events, _, link = read_channel(source, account, item['team'], item['channel'], item['name'], since, state, item.get('link'))
        return events, [], {**item, 'link': link} if link else None
    except source.helpers.SourceError as error:
        if not refused(error):
            raise
        if item.get('link') and not item.get('again'):
            return [], [], {**item, 'link': None, 'again': True}
        set_aside(state, item.get('chat') or item['channel'], True)
        return [], [], None


# ------------------------------------------------------------------------------------------------ meetings

def vtt_text(vtt):
    """A Teams WebVTT transcript as 'Speaker: words' lines, a speaker's run joined."""
    lines = []
    for block in re.split(r'\r?\n\r?\n', vtt):
        for line in block.splitlines():
            line = line.strip()
            if not line or '-->' in line or line.startswith(('WEBVTT', 'NOTE')) or re.fullmatch(r'[0-9a-f-]{8,}(/\d+-\d+)?|\d+', line):
                continue
            found = re.fullmatch(r'<v ([^>]{1,80})>(.*?)(?:</v>)?', line)
            who, said = (found[1].strip(), found[2].strip()) if found else (None, re.sub(r'</?v[^>]*>', '', line).strip())
            if not said:
                continue
            if lines and lines[-1][0] == who:
                lines[-1][1].append(said)
            else:
                lines.append((who, [said]))
    return '\n'.join((f'{who}: ' if who else '') + ' '.join(said) for who, said in lines)


def insight_text(found):
    """Copilot's meeting notes and action items (callAiInsight) as plain text."""
    parts = []
    for note in found.get('meetingNotes') or []:
        if not isinstance(note, dict):
            continue
        parts.append(' '.join(str(note.get('title') or '').split()) + ('\n' + str(note.get('text')).strip() if note.get('text') else ''))
        for sub in note.get('subpoints') or []:
            if isinstance(sub, dict):
                parts.append('- ' + ' '.join(str(sub.get('title') or '').split()) + (': ' + str(sub.get('text')).strip() if sub.get('text') else ''))
    steps = []
    for item in found.get('actionItems') or []:
        if isinstance(item, dict) and (item.get('title') or item.get('text')):
            owner = ' '.join(str(item.get('ownerDisplayName') or '').split())
            steps.append('- ' + ' '.join(str(item.get('title') or item.get('text')).split()) + (f' ({owner})' if owner else ''))
    if steps:
        parts.append('Action items\n' + '\n'.join(steps[:40]))
    return '\n\n'.join(p for p in parts if p.strip())


def meeting_events(source, account, item, granted, missing):
    """What there is of one ended meeting: Copilot's notes and its transcript, each once. Returns (events, whether to
    look again later). Sets missing['transcripts'] and missing['notes'] when Microsoft says no."""
    helpers = source.helpers
    events = []
    if not item.get('meeting'):
        url = item['url'].replace("'", "''")
        try:
            found = source.call('teams.meetings', {'$filter': f"JoinWebUrl eq '{url}'"})
        except helpers.SourceError as error:
            if not refused(error):
                raise
            found = None  # another organization's meeting, or one a policy keeps from this app: the same as not found
        meetings = [m for m in (found or {}).get('value') or [] if isinstance(m, dict) and m.get('id')]
        if not meetings:
            return [], False  # not one this sign-in may see (another organization's, say): the meeting chat is what there is
        m = meetings[0]
        organizer = ((m.get('participants') or {}).get('organizer') or {}) if isinstance(m.get('participants'), dict) else {}
        item.update(meeting=str(m['id']), subject=' '.join(str(m.get('subject') or '').split())[:300] or 'Teams meeting',
                    start=m.get('startDateTime'), end=m.get('endDateTime'), host=str(organizer.get('upn') or '').lower() or None,
                    organizer=item.get('organizer') or str(((organizer.get('identity') or {}).get('user') or {}).get('id') or '') or None)
    begun = stamp(item.get('start')) or stamp(item['ended'])
    span = {'start_at': begun.isoformat(), **({'end_at': stamp(item['end']).isoformat()} if stamp(item.get('end')) else {})}
    base = {'meeting_id': hashlib.sha256(item['meeting'].encode()).hexdigest()[:32], 'host_email': item.get('host'),
            'thread_id': item['chat'], **span, **({'source_url': teams_link(item['url'])} if teams_link(item['url']) else {})}
    again = False
    if INSIGHT_SCOPE in granted and not item.get('notes_done'):
        try:  # the signed-in user's own view of the meeting (delegated): their id in the path
            listed = source.call('teams.insights', {'user': source.whoami(), 'meeting': item['meeting']})
            insights = [i for i in (listed or {}).get('value') or [] if isinstance(i, dict) and i.get('id')]
            if insights:
                found = source.call('teams.insight', {'user': source.whoami(), 'meeting': item['meeting'], 'insight': insights[-1]['id']})
                body = insight_text(found if isinstance(found, dict) else {})
                if body:
                    steps = [' '.join(str(a.get('title') or a.get('text') or '').split()) for a in (found.get('actionItems') or []) if isinstance(a, dict)]
                    events.append({'account_id': account['id'], 'source_id': 'teams-notes:' + base['meeting_id'], 'kind': 'teams.notes',
                                   'occurred_at': begun.isoformat(), 'title': item['subject'], 'body': body[:NOTES_CHARS], 'deleted': False,
                                   'metadata': {**base, 'next_steps': [s for s in steps if s][:40], 'truncated': len(body) > NOTES_CHARS}})
                    item['notes_done'] = True
            else:
                again = True  # Copilot makes them a while after the meeting
            missing.pop('notes', None)
        except helpers.SourceError as error:
            if error.status not in REFUSED:
                raise
            if error.status == 403:
                missing['notes'] = 'license'  # granted, refused: Microsoft serves them only with a Copilot license
            item['notes_done'] = True
    if TRANSCRIPT_SCOPE in granted and not item.get('transcript_done'):
        try:
            listed = source.call('teams.transcripts', {'meeting': item['meeting']})
            transcripts = [t for t in (listed or {}).get('value') or [] if isinstance(t, dict) and t.get('id')]
            if transcripts:
                text = vtt_text(source.call('teams.transcript.content', {'meeting': item['meeting'], 'transcript': transcripts[-1]['id'],
                                                                        '$format': 'text/vtt'}, raw=True).decode('utf-8', 'replace'))
                if text:
                    events.append({'account_id': account['id'], 'source_id': 'teams-transcript:' + base['meeting_id'], 'kind': 'teams.transcript',
                                   'occurred_at': begun.isoformat(), 'title': item['subject'], 'body': text[:TRANSCRIPT_CHARS], 'deleted': False,
                                   'metadata': {**base, 'truncated': len(text) > TRANSCRIPT_CHARS}})
                item['transcript_done'] = True
            else:
                again = True  # none yet, or transcription was off: looked for again until MEETING_DAYS
            missing.pop('transcripts', None)
        except helpers.SourceError as error:
            if error.status not in REFUSED:
                raise
            if error.status == 403:
                missing['transcripts'] = 'blocked'  # granted, refused: the organization turned transcript access off
            item['transcript_done'] = True
    return events, again


# ------------------------------------------------------------------------------------------------ sync

def missing_by_scope(granted, missing, shared=False):
    """The parts the admin's OK would add, kept with what Microsoft refused (license, blocked), and replies when the
    owner's own sign-in can't send (a Reconnect adds it; a Fleet-shared one never sends)."""
    out = {k: v for k, v in missing.items() if k in PARTS and v not in ('admin', 'reconnect')}
    if SEND_SCOPE not in granted and not shared:
        out['replies'] = 'reconnect'
    if not set(CHANNEL_SCOPES) <= granted:
        out['channels'] = 'admin'
    if not {MEETING_SCOPE, TRANSCRIPT_SCOPE} <= granted:
        out['transcripts'] = 'admin'
    if not {MEETING_SCOPE, INSIGHT_SCOPE} <= granted:
        out['notes'] = 'admin'
    return out


def sync(store, config, account, helpers):
    from machine.sources import ms_graph
    with ms_graph.budget(ms_graph.ROUND_SECONDS):  # a read Graph fails now and then is tried again within the round
        return _sync(store, config, account, helpers)


def _sync(store, config, account, helpers):
    source = Source(config, account, helpers)
    state = dict(store.checkpoint(account['id']) or {})
    now = stamp(helpers.now())
    granted = source.granted()
    if CHAT_SCOPE not in granted and 'Chat.ReadWrite' not in granted:
        raise helpers.SourceError('teams_not_connected', 403)
    source.whoami()
    days = max(1, min(30, int(config.get('bootstrap_days', 7) or 7)))
    first = not state.get('since')
    floor = max(stamp(state['since']) - OVERLAP, now - dt.timedelta(days=GAP_DAYS)) if state.get('since') else now - dt.timedelta(days=days)
    cursors = dict(state.get('cursors') or {})
    missing = missing_by_scope(granted, dict(state.get('missing') or {}), bool(account.get('shared')))
    meetings = list(state.get('meetings') or [])
    count = 0

    def note_ended(ended):
        for item in ended:
            if not any(m['chat'] == item['chat'] and m['url'] == item['url'] for m in meetings):
                meetings.append(item)
    # what is left of a long chat is read on right away, without listing every chat and channel again for each few pages
    reading_on = bool(state.get('rest')) and 'queue' not in state and not first and now - stamp(state['since']) < REST_FOR
    if reading_on:
        state['queue'], cache = [], {}
    elif 'queue' not in state:
        listed = active_chats(source, floor)
        state.update(queue=[c['id'] for c, _ in listed], pass_at=now.isoformat())
        cache = {c['id']: c for c, _ in listed}
    else:
        cache = {}
    queue = list(state['queue'])
    for chat_id in queue[:MAX_CHATS]:
        since = max(floor, stamp(cursors.get(chat_id)) - OVERLAP) if stamp(cursors.get(chat_id)) else floor
        try:
            chat = cache.get(chat_id) or source.call('teams.chat', {'chat': chat_id})
            events, newest, ended, rest = read_chat(source, account, chat, since, state)
            cursors[chat_id] = newest.isoformat()
            if rest:  # more than a run reads of one chat: read on from there, newest first, before it is caught up
                state['rest'] = [{'chat': chat_id, 'since': since.isoformat(), 'before': rest.isoformat()}, *(state.get('rest') or [])]
            set_aside(state, chat_id, False)
        except helpers.SourceError as error:
            if not refused(error):
                raise
            # this one chat: set aside, its cursor kept; the chat list brings it back with its next message
            events, ended = [], []
            set_aside(state, chat_id, True)
        note_ended(ended)
        queue.remove(chat_id)
        if len(cursors) > CURSORS_KEEP:
            cursors = dict(sorted(cursors.items(), key=lambda kv: kv[1])[-CURSORS_KEEP:])
        state.update(queue=queue, cursors=cursors, meetings=meetings[-50:])
        store.commit_page(account['id'], state, late(events, config, now))
        count += len(events)
    more = bool(queue)
    if not more:
        if not reading_on:
            state['since'] = state.pop('pass_at', now.isoformat())
        state.pop('queue', None)
        for item in list(state.get('rest') or [])[:REST_READS]:
            events, ended, left = read_rest(source, account, item, state)
            note_ended(ended)
            # done, or to the back: a long one never holds up the others
            state.update(rest=[r for r in state['rest'] if r != item] + ([left] if left else []), meetings=meetings[-50:])
            store.commit_page(account['id'], state, late(events, config, now))
            count += len(events)
        # channels, with the admin's OK: in turn, a few a run
        if 'channels' not in missing and not reading_on:
            try:
                channels = channel_list(source, state, now)
                ccursors, turn = dict(state.get('channel_cursors') or {}), int(state.get('channel_turn') or 0)
                for n in range(min(MAX_CHANNELS, len(channels))):
                    team, channel, name = channels[(turn + n) % len(channels)]
                    since = max(now - dt.timedelta(days=GAP_DAYS), stamp(ccursors.get(channel)) - OVERLAP) if stamp(ccursors.get(channel)) \
                        else now - dt.timedelta(days=days)
                    try:
                        events, newest, link = read_channel(source, account, team, channel, name, since, state)
                        ccursors[channel] = newest.isoformat()
                        if link:
                            state['rest'] = [*(state.get('rest') or []), {'team': team, 'channel': channel, 'name': name,
                                                                         'since': since.isoformat(), 'link': link}]
                        set_aside(state, channel, False)
                    except helpers.SourceError as error:
                        if not refused(error):
                            raise
                        events = []  # this one channel (a private one the owner left, say): its turn passes, the rest read
                        set_aside(state, channel, True)
                    state.update(channel_cursors=ccursors, channel_turn=(turn + n + 1) % max(1, len(channels)))
                    store.commit_page(account['id'], state, late(events, config, now))
                    count += len(events)
                # More than a run's channels: the rest take their turn on the next regular runs. Only a channel never
                # read yet (just connected, or newly joined) brings the next run sooner; a refused one waits its turn.
                aside = set(state.get('set_aside') or [])
                more = more or not first and any(c not in ccursors and c not in aside for _, c, _ in channels)
            except helpers.SourceError as error:
                if error.status != 403:
                    raise
                missing['channels'] = 'admin'
        # meetings: notes and transcript, while Microsoft makes them
        if MEETING_SCOPE in granted and ({TRANSCRIPT_SCOPE, INSIGHT_SCOPE} & granted):
            kept, looked = [], 0
            for n, item in enumerate(meetings):
                ended = stamp(item.get('ended'))
                if not ended or ended < now - dt.timedelta(days=MEETING_DAYS):
                    continue  # too old: the meeting chat is what there is
                if looked >= MAX_MEETINGS or item.get('next') and stamp(item['next']) and stamp(item['next']) > now:
                    kept.append(item)
                    continue
                looked += 1
                events, again = meeting_events(source, account, item, granted, missing)
                count += len(events)
                if again:
                    item['next'] = (now + dt.timedelta(minutes=30)).isoformat()
                    kept.append(item)
                state.update(meetings=kept + meetings[n + 1:], missing=missing)
                store.commit_page(account['id'], state, events)
            meetings = kept
    if state.get('rest'):
        more = True
    else:
        state.pop('rest', None)
    state.update(meetings=meetings[-50:], missing=missing, mode='incremental', coverage_complete=not more,
                 coverage='Teams chats caught up.' if not more else 'Teams chats are still being read.')
    store.commit_page(account['id'], state, [])
    return {'mode': 'incremental', 'events': count, 'more': more, 'calls': source.calls}


def check(config, account, helpers):
    """A real read that stores nothing: Chat.Read is granted, the sign-in is the owner's own, and the chat list reads."""
    source = Source(config, account, helpers)
    granted = source.granted()
    if CHAT_SCOPE not in granted and 'Chat.ReadWrite' not in granted:
        raise helpers.SourceError('teams_not_connected', 403)
    source.whoami()
    next(source.pages('teams.chats', {'$top': 1}, 1))
    return None


# ------------------------------------------------------------------------------------------------ replies

LINK = re.compile(r'\[([^\]\n]+)\]\((https://[^)\s]+)\)')


def reply_html(text):
    """A plain draft as the HTML Teams shows: escaped, its line breaks kept, [text](https://url) as a link."""
    import html
    return LINK.sub(lambda m: f'<a href="{m[2]}">{m[1]}</a>', html.escape(text)).replace('\n', '<br>')


def said(text):
    """What a reply reads as, to find it in the chat again: its words, links as their text, spaces folded."""
    return ' '.join(LINK.sub(r'\1', str(text or '')).split())


class Sender:
    """Posts one reply the owner approved in a Teams chat (1:1, group or meeting) as the owner, through ms_graph's one
    Teams write (teams.chat.send, ChatMessage.Send). Never a channel post. Graph has no idempotency key: a reply whose
    outcome was unclear is looked for in the chat afterwards (find), never posted again."""

    def __init__(self, config, account, helpers):
        if account.get('shared'):
            raise helpers.SourceError('teams_send_shared')  # a sign-in a Fleet shares only reads
        self.source = Source(config, account, helpers)
        self.api, self.config, self.helpers = self.source.api, config, helpers

    def ready(self, chat_id):
        """Reads only, before the send: the sign-in may send, is the owner's own, and the chat is one they are in."""
        if SEND_SCOPE not in self.source.granted():
            raise self.helpers.SourceError('teams_send_not_granted', 403)
        self.source.whoami()
        chat = self.source.call('teams.chat', {'chat': chat_id})
        if not isinstance(chat, dict) or str(chat.get('id') or '') != str(chat_id):
            raise self.helpers.SourceError('teams_invalid_page')
        return chat

    def post(self, chat_id, text):
        """Graph's new message. The token comes first: a SourceError then means nothing went out. A GraphError from the
        post itself is left to the caller, which tells a refusal (nothing posted) from an unclear outcome."""
        try:
            self.api.token(self.config, self.helpers.credential, self.source.signin, SEND_SCOPE)
        except self.api.GraphError as error:
            raise self.source.mapped(error) from None
        return self.api.call(self.config, self.helpers.credential, self.source.signin, 'teams.chat.send', {'chat': chat_id},
                             body={'body': {'contentType': 'html', 'content': reply_html(text)}}, write=True)

    def react(self, chat_id, mid, emoji, previous):
        self.ready(chat_id)
        try:
            self.api.call(self.config, self.helpers.credential, self.source.signin,
                          'teams.chat.react' if emoji else 'teams.chat.unreact', {'chat': chat_id, 'id': mid},
                          body={'reactionType': emoji or previous}, write=True)
        except self.api.GraphError as error:
            return {'rejected': True} if error.status in (400, 401, 403, 404, 429) else {}
        return {'message_id': mid}

    def find(self, chat_id, text, since):
        """The owner's own messages in this chat since `since` that read as this reply: their ids."""
        me, want, found = self.source.whoami(), said(text), []
        params = {'chat': chat_id, '$top': 50, '$orderby': 'lastModifiedDateTime desc', '$filter': f'lastModifiedDateTime gt {zulu(since)}'}
        for items in self.source.pages('teams.chat.messages', params, 2):
            for raw in items:
                who = sender(raw)
                if who and who[0] == me and not raw.get('deletedDateTime') and raw.get('id') and said(html_text(raw.get('body'))) == want:
                    found.append(str(raw['id']))
        return found


# ------------------------------------------------------------------------------------------------ history

def history_page(config, account, helpers, state, upper, target):
    """One small step of older messages, kept as history (machine/app/history.py), newest first, from `upper` back to
    `target`: first the list of chats, then one page of 50 per step; after the chats, with the admin's OK the live sync
    has too, the channels of the teams the owner is in (the same list it reads), one page of threads per step. Returns
    (events, done). state holds only chat and channel ids and Graph's next link. A 429 or 503 raises with its
    Retry-After, and all history rests (machine/app/history.py history_rest)."""
    source = Source(config, account, helpers)
    upper, target = stamp(upper), stamp(target)
    if 'chats' not in state:
        chats = []
        for items in source.pages('teams.chats', {'$top': 50}, CHAT_PAGES * 2):
            chats += [str(c['id']) for c in items if c.get('id')]
        state.update(chats=chats, link=None)
        return [], False
    if state['chats']:
        return history_chat(source, account, state, upper, target), False
    if 'channels' not in state:
        state.update(channels=history_channels(source), link=None)
        return [], not state['channels']
    if not state['channels']:
        return [], True
    return history_channel(source, account, state, upper, target), not state['channels']


def history_chat(source, account, state, upper, target):
    chat_id = state['chats'][0]
    params = {'chat': chat_id, '$top': 50, '$orderby': 'createdDateTime desc', '$filter': f'createdDateTime lt {zulu(upper)}'}
    if state.get('link'):
        params = {'chat': chat_id, '$link': state['link']}
    try:
        info = chat_info(source, source.call('teams.chat', {'chat': chat_id}))
        page = source.call('teams.chat.messages', params)
    except source.helpers.SourceError as error:
        if not refused(error):
            raise
        state.update(chats=state['chats'][1:], link=None)  # gone, or no longer the owner's: on to the next one
        return []
    events, old = [], False
    for raw in (page or {}).get('value') or []:
        at = stamp(raw.get('createdDateTime')) if isinstance(raw, dict) else None
        if not at or at < target:
            old = True
            continue
        if person_message(raw) and not raw.get('deletedDateTime'):
            try:
                events.append(message_event(account, info, raw, source.members.get(chat_id) or {}, source.whoami()))
            except (ValueError, KeyError, TypeError):
                continue
    link = (page or {}).get('@odata.nextLink')
    if old or not link:
        state['chats'] = state['chats'][1:]
        state['link'] = None
    else:
        state['link'] = link
    return events


def history_channels(source):
    """[[team id, channel id, 'Team / channel']] of the teams the owner is in, only when the live sync reads channels too
    (the admin's OK): never more than it reads. Without it, or refused, none."""
    if not set(CHANNEL_SCOPES) <= source.granted():
        return []
    try:
        return channel_list(source, {}, timeutil.clock())
    except source.helpers.SourceError as error:
        if error.status != 403:
            raise
        return []


def history_channel(source, account, state, upper, target):
    """One page of a channel's threads (sorted by their last activity, replies with them): the messages from `target`
    up to `upper` (newer ones are the live sync's). A thread last active before `target` ends the channel."""
    team, channel, name = state['channels'][0]
    params = {'team': team, 'channel': channel, '$top': 50, '$expand': 'replies'}
    if state.get('link'):
        params = {'team': team, 'channel': channel, '$link': state['link']}
    try:
        page = source.call('teams.channel.messages', params)
    except source.helpers.SourceError as error:
        if error.status not in REFUSED:
            raise
        page = {}  # gone, or no longer the owner's: on to the next one
    events, old, me = [], False, source.whoami()
    for root in (page or {}).get('value') or []:
        if not isinstance(root, dict):
            continue
        active = thread_activity(root)
        if not active or active < target:
            old = True
            break
        info = {'id': channel + ':' + str(root.get('id')), 'kind': 'channel', 'name': name, 'url': root.get('webUrl')}
        for raw in [root] + [r for r in root.get('replies') or [] if isinstance(r, dict)]:
            at = stamp(raw.get('createdDateTime'))
            if not at or not target <= at < upper or not person_message(raw) or raw.get('deletedDateTime'):
                continue
            try:
                events.append(message_event(account, info, raw, {}, me))
            except (ValueError, KeyError, TypeError):
                continue
    link = (page or {}).get('@odata.nextLink')
    if old or not link:
        state['channels'] = state['channels'][1:]
        state['link'] = None
    else:
        state['link'] = link
    return events
