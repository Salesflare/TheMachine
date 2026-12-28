"""Replying in Intercom: one owner-approved reply, with exactly the files its draft shows, into the conversation it answers.
next_actions.validate checks the draft; IntercomTransport sends an approved one through the connector's one allowed
write (connectors/intercom.py Replier). Never a note, never to someone new."""
import datetime
import hashlib
import i18n
from machine.owner_error import OwnerError

# File types Intercom blocks in every workspace (its help article 3074152); anything else it refuses, it says on Send.
BLOCKED = frozenset('''ade adp apk app appx appxbundle bat cab chm cmd com cpgz cpl diagcab diagcfg diagpack dll dmg ex ex_
    exe hta img inf ins iso isp jar jnlp js jse lib lnk mde mht mjs msc msi msix msixbundle msp mst nsh pif ps1 psc1 psm1 psrc
    reg scr sct settingcontent-ms shb sys vb vbe vbs vhd vxd webp wsc wsf wsh xll'''.split())


def check_types(files):
    """Refuses a draft with a file of a type Intercom never takes, while it's written."""
    blocked = next((f['name'] for f in files if f['name'].rpartition('.')[2].lower() in BLOCKED), None)
    if blocked:
        raise OwnerError(i18n.t('Intercom doesn’t take files like {}. Use another file type.', blocked))


class AlreadyThere(OwnerError):
    """The reply the owner tries again is in the conversation from the earlier attempt: found (its id) is its receipt."""

    def __init__(self, text, found):
        super().__init__(text)
        self.found = found


class IntercomTransport:
    """Posts one owner-approved reply into an Intercom conversation from the task's own messages, as the owner's own
    Intercom admin, with their reply token, through the connector's one allowed write (connectors/intercom.py Replier).
    Checks read-only first. Intercom has no idempotency key, so an unclear outcome is looked for in the conversation
    afterwards and never resent. Its files go with the text in that one request, or nothing goes."""

    # The reply went out and Intercom shows it without (all) its files: said with its receipt, so never sent again
    # (find's 'found', kept as the job's message_id: send_retry_ok)
    WITHOUT_FILES = 'Your reply is in Intercom, but I don’t see every attachment there. Check the conversation; I won’t send it again.'
    FILE_WAIT = 360  # a reply with files: connecting, sending and the answer, each at most connectors/intercom.py FILE_TIMEOUT
    CHANGED = 'An attachment changed after you reviewed it. Nothing was sent.'
    THERE = 'This reply is already in the Intercom conversation, so I didn’t send it again.'

    REFUSED = {'intercom_replies_shared': 'A token shared through your Fleet only reads. Sign in with Intercom yourself to reply. Nothing was sent.',
               'intercom_replies_off': 'Replies need your own Sign in with Intercom. Nothing was sent.',
               'account_identity_mismatch': 'Intercom is signed in as someone else now, or another workspace. Nothing was sent.',
               'missing_intercom_credential': 'Your Intercom reply sign-in is missing. Sign in with Intercom again. Nothing was sent.'}

    def __init__(self, config, connector, helpers):
        self.config, self.connector, self.helpers = config, connector, helpers

    def replier(self, action):
        account = next((a for a in self.config['accounts'] if a['id'] == action['account_id'] and a.get('service') == 'intercom'), None)
        if not account:
            raise OwnerError('That Intercom account is no longer connected. Nothing was sent.')
        if str(action.get('admin_id') or '') != str(account.get('reply_admin_id') or ''):
            raise OwnerError('This reply would go as someone else in Intercom. Nothing was sent.')
        try:
            return self.connector.Replier(self.config, account, self.helpers, action.get('attachments') or ())
        except self.helpers.SourceError as error:
            raise ValueError(self.REFUSED.get(error.category, 'Intercom replies are off. Nothing was sent.')) from None

    def data(self, action):
        """The bytes of the draft's files, only as the owner approved them: the draft still hashes to its revision, which
        covers each file's name, type, size and checksum, and each stored file to its checksum."""
        import next_actions
        files = action.get('attachments') or []
        draft = {k: v for k, v in action.items() if k not in ('revision', 'proof', 'not_taken_since')}  # what an earlier try added isn't the draft
        if files and hashlib.sha256(next_actions.canonical(draft).encode()).hexdigest()[:12] != action.get('revision'):
            raise OwnerError(self.CHANGED)
        found = []
        for record in files:
            try:
                found.append(next_actions.attachment_bytes(record, self.config))
            except OSError:
                raise OwnerError(f"The attachment {record['name']} is missing. Nothing was sent.") from None
        return found

    def preflight(self, action):
        if action['kind'] != 'intercom':
            raise OwnerError('Only an owner-approved Intercom reply can use the Intercom transport')
        replier = self.replier(action)
        self.data(action)
        try:
            replier.me()
            detail = replier.conversation(action['conversation_id'])
        except self.helpers.SourceError as error:
            raise ValueError(self.REFUSED.get(error.category, 'I couldn’t reach Intercom. Nothing was sent; tap Send again.')) from None
        # The owner tries again after an attempt that stayed unconfirmed (confirm_action keeps its proof): if that one did
        # arrive, this would be the second.
        earlier = self.matches(replier, action, detail, self.dispatched(action)) if self.dispatched(action) else []
        if earlier:
            short = earlier[0][1] < len(action.get('attachments') or ())
            raise AlreadyThere(self.WITHOUT_FILES if short else self.THERE, self.receipt(action, earlier[0][0]))
        action['proof'] = {'intercom_before_ids': [found[0] for found in replier.mine(detail)]}

    @staticmethod
    def dispatched(action):
        """When this reply was last sent off, a little early for clocks that differ, or None."""
        stamp = (action.get('proof') or {}).get('intercom_dispatched_at')
        return int(datetime.datetime.fromisoformat(stamp).timestamp()) - 5 if stamp else None

    def matches(self, replier, action, detail, since=None):
        """This admin's comments with exactly this text, not there before the send: [(part id, how many files)]."""
        text = self.connector.plain(self.connector.reply_html(action['body']))
        before = set((action.get('proof') or {}).get('intercom_before_ids') or [])
        return [(part, files) for part, created, said, files in replier.mine(detail) if part not in before and said == text
                and (since is None or (type(created) is int and created >= since))]

    def find(self, replier, action, detail, since=None):
        found = self.matches(replier, action, detail, since)
        if len(found) != 1:
            return {}
        if found[0][1] < len(action.get('attachments') or ()):
            return {'unclear': self.WITHOUT_FILES, 'found': self.receipt(action, found[0][0])}
        return {'message_id': self.receipt(action, found[0][0])}

    @staticmethod
    def receipt(action, part):
        return f"intercom:{action['conversation_id']}:{part}"

    def send(self, action, job):
        replier = self.replier(action)
        try:
            data = self.data(action)
        except ValueError as error:
            return {'rejected': 'refused', 'reason': str(error)}
        try:
            detail = replier.reply(action['conversation_id'], action['body'], data)
        except self.helpers.SourceError as error:
            if error.category == 'unsupported_intercom_method':
                return {'rejected': 'refused', **({'reason': self.CHANGED} if data else {})}
            if error.status == 429:
                return {'not_sent': True}
            if error.status == 413:
                return {'rejected': 413, 'reason': 'Intercom says this reply is too big. Nothing was sent. Use a smaller file, or send it without.'}
            if data and error.status in (400, 415, 422):
                return {'rejected': error.status, 'reason': f'Intercom didn’t take this reply with its {"files" if len(data) > 1 else "file"} '
                                                            f'(error {error.status}). Nothing was sent. Use another file type, or send it without.'}
            if error.status in (400, 401, 403, 404, 415, 422):
                return {'rejected': error.status}
            return {}  # Unknown outcome: never resend; reconcile reads the conversation.
        return self.find(replier, action, detail) if isinstance(detail, dict) else {}

    def reconcile(self, action, job):
        try:
            since = self.dispatched(action)
            if since is None:
                return {}
            replier = self.replier(action)
            return self.find(replier, action, replier.conversation(action['conversation_id']), since)
        except (ValueError, self.helpers.SourceError):
            return {}
