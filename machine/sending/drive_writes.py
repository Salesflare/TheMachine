"""Owner-approved changes in Google Drive: a new folder, files added, one file or folder moved or renamed, and a reply to a comment on a file.

How: a to-do offers one as a next action {kind: 'drive', op: ...}. While it is saved, everything it names is read from Drive (the file, the
folder it is in, the folder it goes to and whether others can open that one, the comment), so the card shows exactly what will happen. It
runs only after the owner's press, and first reads the same things again: when one differs from what they saw, nothing is changed.

Which sign-ins: the owner's own Google sign-in through gog, or a Google Docs connection, in the to-do's area, with the Drive access it
already has. Nothing here asks Google for more. One with drive.file reaches only what The Machine made or was given there.

Never twice: what is made carries a token of its approval (appProperties), and an unclear outcome is checked by reading Drive back."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path

from machine import google_links
from machine.owner_error import OwnerError
from machine.sending import doc_writes

KIND = 'drive'
OPS = {'folder': {'name', 'to'}, 'upload': {'files', 'name', 'to'}, 'move': {'file', 'to'}, 'rename': {'file', 'name'}, 'reply': {'file', 'comment', 'body'}}
FOLDER = 'application/vnd.google-apps.folder'
ROOT, MY_DRIVE = 'root', 'My Drive'
FULL = 'https://www.googleapis.com/auth/drive'
FILE = 'https://www.googleapis.com/auth/drive.file'
TOKEN = 'themachine_write'  # as connectors/docs.py WRITE_KEY
MAX_NAME, MAX_BODY, SHOWN, WHO = 200, 4000, 500, 6
ABOUT = ('id,name,mimeType,parents,trashed,shared,driveId,webViewLink,capabilities(canAddChildren,canEdit,canRename),'
         'permissions(type,emailAddress,domain,displayName,deleted)')
FOLDER_LINK = re.compile(rf'https://drive\.google\.com/drive/(?:u/\d+/)?(?:mobile/)?folders/({google_links.ID})')
UNCLEAR = 'I couldn’t confirm the change in Drive. I’m checking Drive; I won’t make it twice.'
UNREACHED = 'I couldn’t reach Drive. Nothing was changed; tap it again.'
CHANGED = 'It changed in Drive since you were shown this. Nothing was changed; ask for it again.'
# what the owner approved: read again right before the change, and the same
SAME = {'folder': ('to_id', 'to', 'shared', 'who'), 'upload': ('to_id', 'to', 'shared', 'who'),
        'move': ('file_name', 'from_ids', 'from_name', 'to_id', 'to', 'shared', 'who', 'was_shared'), 'rename': ('file_name',), 'reply': ('file_name', 'comment_sha')}


def _line(value, field, limit=MAX_NAME):
    if not isinstance(value, str) or not value.strip() or re.search(r'[\x00-\x1f]', value.strip()):
        raise OwnerError(f'{field} is one line of text')
    if len(value.strip()) > limit:
        raise OwnerError(f'{field} is at most {limit} characters')
    return value.strip()


def given_id(value):
    """The id in a link to a file or folder, or the id itself; None for other words."""
    text = str(value or '').strip()
    if found := FOLDER_LINK.match(text):
        return found[1]
    if '://' in text:
        return next((found for _, found, _ in google_links.find(text)), None)
    return text if text == ROOT or re.fullmatch(google_links.ID, text) else None


def checked(value):
    """What the run asked for, in shape: the words the card shows come from Drive, not from here."""
    op = value.get('op')
    if op not in OPS:
        raise ValueError(f'op is {", ".join(OPS)}')
    if extra := set(value) - OPS[op] - {'kind', 'op', 'label', 'account_id'}:
        raise ValueError(f'drive {op} takes {", ".join(sorted(OPS[op]))} and account_id, not {", ".join(sorted(extra))}')
    if 'file' in OPS[op] and given_id(value.get('file')) in (None, ROOT):
        raise ValueError('file is the id or the link of a file or folder in Drive')
    if op == 'move' and not value.get('to'):
        raise ValueError('to is the folder it goes to: its id, its link or its exact name, or root for My Drive')
    if op in ('folder', 'rename') or op == 'upload' and value.get('name'):
        _line(value.get('name'), 'name')
    if op == 'upload' and (not isinstance(value.get('files'), list) or not 1 <= len(value['files']) <= 10 or value.get('name') and len(value['files']) > 1):
        raise ValueError('files is a list of one to ten file paths; name only with one')
    if op == 'reply':
        if not str(value.get('comment') or '').strip():
            raise ValueError('comment is the id of the comment (service_lookup google, look comments)')
        if not isinstance(value.get('body'), str) or not value['body'].strip() or '\x00' in value['body'] or len(value['body']) > MAX_BODY:
            raise OwnerError(f'body is the reply, at most {MAX_BODY} characters')


class Drive:
    """Google Drive with one of the owner's sign-ins, as connectors/docs.py calls it. Raises its SourceError."""

    def __init__(self, config, connector, helpers, account):
        self.config, self.account, self.error = config, account, helpers.SourceError
        self.writer = connector.Writer(config, account, helpers)
        granted = set(self.writer.source.granted())
        self.scope = FULL if FULL in granted else FILE if FILE in granted else None

    def call(self, method, params, **more):
        return self.writer.source.call(method, params, scope=self.scope, **more)

    def item(self, id, fields=ABOUT):
        """What Drive says of a file or folder; None when this sign-in can't open it."""
        try:
            return self.call('drive.files.get', {'fileId': id, 'fields': fields, 'supportsAllDrives': True})
        except self.error as error:
            if error.status == 404:
                return None
            raise

    def found(self, query, fields='id,name'):
        said = self.call('drive.files.list', {'q': query + ' and trashed = false', 'fields': f'incompleteSearch,files({fields})', 'pageSize': 10, 'spaces': 'drive',
                                              'corpora': 'allDrives', 'includeItemsFromAllDrives': True, 'supportsAllDrives': True})
        there = [f for f in said.get('files') or [] if isinstance(f, dict) and f.get('id')]
        if said.get('incompleteSearch') and not there:
            raise self.error('drive_incomplete')  # nothing found is not nothing there
        return there

    def made(self, token, fields='id,name,size,webViewLink'):
        return next(iter(self.found(f"appProperties has {{ key='{TOKEN}' and value='{token}' }}", fields)), None)

    def comment(self, file_id, comment_id):
        try:
            found = self.call('drive.comments.get', {'fileId': file_id, 'commentId': comment_id,
                                                     'fields': 'id,deleted,content,author(displayName),replies(id,author(me),content)'})
        except self.error as error:
            if error.status == 404:
                return None
            raise
        return found if isinstance(found, dict) and not found.get('deleted') else None

    def create(self, about):
        return self.call('drive.files.create', {'fields': 'id,name,webViewLink', 'supportsAllDrives': True}, body=about, write=True)

    def update(self, id, body, **params):
        return self.call('drive.files.update', {'fileId': id, 'fields': 'id,name,parents,webViewLink', 'supportsAllDrives': True, **params}, body=body, write=True)

    def add(self, about, data, kind):
        """A file with its bytes. gog takes bytes only for a file that is there: an empty one with the token first, then its bytes."""
        if not self.writer.gog:
            edge = 'tm-' + hashlib.sha256(data).hexdigest()[:48]
            body = (f'--{edge}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{json.dumps(about, ensure_ascii=False)}\r\n'
                    f'--{edge}\r\nContent-Type: {kind}\r\n\r\n').encode() + data + f'\r\n--{edge}--\r\n'.encode()
            return self.call('drive.files.upload', {'uploadType': 'multipart', 'fields': 'id,name,webViewLink', 'supportsAllDrives': True},
                             body=body, content_type=f'multipart/related; boundary={edge}', write=True)
        made = self.create({**about, 'mimeType': kind})
        self.fill(made['id'], data, kind)
        return made

    def fill(self, id, data, kind):
        from machine.sources import reading  # noqa: PLC0415 - it imports services this module is a leaf for
        with tempfile.TemporaryDirectory(prefix='drive-') as folder:
            path = Path(folder) / 'file'
            path.write_bytes(data)
            command = [self.config['gog'], 'drive', 'upload', str(path), '--replace', id, '--mime-type', kind, '--account', self.account['email'],
                       '--client', self.account['client'], '--no-input', '--json']
            try:
                done = subprocess.run(command, env=reading.gog_env(self.config), capture_output=True, text=True, timeout=180)
            except subprocess.TimeoutExpired:
                raise self.error('drive_timeout') from None
        if done.returncode:
            status = re.search(r'\b(4\d\d|5\d\d)\b', done.stderr or '')
            raise self.error('drive', int(status[1]) if status else None)


def accounts(config, connector, area=None):
    """The owner's own Google sign-ins that may hold Drive access, in this to-do's area."""
    from machine import todo_areas  # noqa: PLC0415
    from machine import abilities  # noqa: PLC0415 - abilities imports next_actions, which imports this module
    return [a for a in (() if area is False else (config or {}).get('accounts') or ()) if isinstance(a, dict) and not a.get('shared') and a.get('enabled') is not False
            and a.get('actions') is not False and abilities.actions_on(a) and (area is None or doc_writes.fits(todo_areas.area_of_account(a), area))
            and (connector.gog_google(a) and a.get('client') and (config or {}).get('gog') or a.get('service') == 'docs' and connector.provider(config, a) == 'google')]


def offered(config, connector, helpers, area=None):
    """[(Drive, account)] of those that hold it now. An unreadable sign-in is one that can't."""
    out = []
    for account in accounts(config, connector, area) if connector else ():
        try:
            drive = Drive(config, connector, helpers, account)
        except helpers.SourceError:
            continue
        if drive.scope:
            out.append((drive, account))
    return out


def _quoted(text):
    return "'" + text.replace('\\', '\\\\').replace("'", "\\'") + "'"


def _who(drive, about):
    """Who else can open it, as Drive lists them: '*' for anyone with the link, '@acme.com' for everyone there. Empty when Drive doesn't say."""
    mine = str(drive.account.get('email') or '').lower()
    out = {'*' if p.get('type') == 'anyone' else '@' + str(p.get('domain') or p.get('displayName') or '') if p.get('type') == 'domain' else str(p.get('emailAddress') or p.get('displayName') or '')
           for p in about.get('permissions') or () if isinstance(p, dict) and not p.get('deleted')}
    return sorted(w for w in out if w and w.lower() != mine)


def _folder(drive, asked, known=False):
    """The folder something goes to, as the owner reads it. known: it is the id Drive gave, not what a run wrote."""
    id = asked if known else given_id(asked) if asked else ROOT
    about = drive.item(id) if id else None
    if not about and id != ROOT and not known and '://' not in str(asked):  # a long name without spaces looks like an id
        name = _line(asked, 'to')
        there = drive.found(f"mimeType = '{FOLDER}' and name = {_quoted(name)}")
        if id and not there:
            return None
        if len(there) != 1:
            if not there:
                raise OwnerError(f'There is no folder “{name}” in Drive that this sign-in can open. Give its id or link.')
            raise OwnerError(f'There is more than one folder “{name}” in Drive that this sign-in can open. Give its id or link.')
        about = drive.item(there[0]['id'])
    if not about:
        if id == ROOT:  # drive.file doesn't see My Drive itself, and still adds to it
            return {'to_id': ROOT, 'to': MY_DRIVE, 'shared': False, 'who': []}
        return None
    if about.get('mimeType') != FOLDER or about.get('trashed'):
        raise OwnerError(f'“{about.get("name")}” is not a folder that is there.')
    if (about.get('capabilities') or {}).get('canAddChildren') is False:
        raise OwnerError(f'You can’t add to “{about.get("name")}”: it is shared with you to view only.')
    return {'to_id': str(about['id']), 'to': str(about.get('name') or ''), 'shared': bool(about.get('shared') or about.get('driveId')), 'who': _who(drive, about),
            **({'to_url': about['webViewLink']} if str(about.get('webViewLink') or '').startswith('https://') else {})}


def facts(drive, op, file=None, to=None, comment=None, names=(), known=False):
    """What Drive says now of everything this change names; None when this sign-in can't open one of them."""
    out = {}
    if file:
        about = drive.item(file)
        if not about or not known and (about.get('capabilities') or {}).get({'move': 'canEdit', 'rename': 'canRename'}.get(op)) is False:
            return None  # another sign-in may be the one that can
        if about.get('trashed'):
            raise OwnerError(f'“{about.get("name")}” is in the trash.')
        out = {'file_id': str(about['id']), 'file_name': str(about.get('name') or ''), 'folder': about.get('mimeType') == FOLDER,
               **({'url': about['webViewLink']} if str(about.get('webViewLink') or '').startswith('https://') else {})}
    if op in ('folder', 'upload', 'move'):
        there = _folder(drive, to, known)
        if not there:
            return None
        out.update(there)
    if op in ('folder', 'upload'):
        same = drive.found(f"{_quoted(there['to_id'])} in parents and ({' or '.join('name = ' + _quoted(n) for n in names)})"
                           + (f" and mimeType = '{FOLDER}'" if op == 'folder' else ''))
        out['same_name'] = [f['id'] if op == 'folder' else str(f.get('name') or '') for f in same]
    if op == 'move':
        parents = [str(p) for p in about.get('parents') or []]
        if not parents:
            raise OwnerError(f'“{out["file_name"]}” is not in a folder you can see, so it can’t be moved from here.')
        if out['to_id'] in parents:
            raise OwnerError(f'“{out["file_name"]}” is in “{out["to"]}” already.')
        before = drive.item(parents[0]) or {}
        out.update(from_ids=parents, from_name=str(before.get('name') or 'a folder this sign-in can’t open'), was_shared=bool(before.get('shared') or before.get('driveId')))
    if op == 'reply':
        if drive.scope != FULL:
            raise OwnerError('This Google sign-in can’t reply to comments. Give the owner the link and the text.')
        found = drive.comment(file, comment)
        if not found:
            raise OwnerError('That comment is not on the file. Nothing was posted.')
        out.update(comment_id=str(found['id']), comment_sha=hashlib.sha256(str(found.get('content') or '').encode()).hexdigest(),
                   replies=[r.get('id') for r in found.get('replies') or []], comment_text=' '.join(str(found.get('content') or '').split())[:SHOWN],
                   comment_by=str((found.get('author') or {}).get('displayName') or '')[:80])
    return out


def _asked(value):
    return json.dumps([value.get(k) for k in ('op', 'account_id', 'file', 'to', 'comment', 'name', 'files')], ensure_ascii=False)


def _names(value):
    return [value['name'].strip()] if value.get('name') else [Path(str(f)).name for f in value.get('files') or ()]


def context(config, connector, helpers, value, area=None):
    """What validate needs, read from Drive now: {what was asked: its facts}. Each sign-in is tried until one opens all of it."""
    asked = [a for a in (value if isinstance(value, list) else [value]) if isinstance(a, dict) and a.get('kind') == KIND]
    if not asked:
        return {}
    there, out = offered(config, connector, helpers, area), {}
    for one in asked:
        checked(one)
        mine = [(d, a) for d, a in there if one.get('account_id') in (None, '', a['id'])]
        if not mine:
            raise OwnerError('No Google sign-in in this to-do’s area may change Drive. Give the owner the file and where it belongs.')
        if not one.get('file') and not given_id(one.get('to')) and len(mine) > 1:
            raise ValueError('Give account_id, one of: ' + ', '.join(f'{a["id"]} ({a.get("email")})' for _, a in mine))
        file = one.get('file') and given_id(one['file'])
        away = False
        for drive, account in mine:
            try:
                found = facts(drive, one['op'], file, one.get('to'), one.get('comment'), _names(one))
            except helpers.SourceError:
                away = True  # the next sign-in may do
                continue
            if found:
                out[_asked(one)] = {**found, 'account_id': account['id'], 'account': str(account.get('email') or '')}
                break
        else:
            if away:
                raise OwnerError('I couldn’t reach Drive to check that. Try again in a minute.')
            raise OwnerError('No Google sign-in in this to-do’s area can open and change that in Drive.' + (
                ' It reaches only what The Machine made there.' if all(d.scope == FILE for d, _ in mine) else ''))
    return out


def validate(value, found, config):
    """A Drive change as the owner will see it, without a revision. `found` is context(): read from Drive just now."""
    checked(value)
    about = (found or {}).get(_asked(value))
    if not about:
        raise ValueError('That could not be read from Drive, so it can’t be offered')
    op, keep = value['op'], ('account_id', 'account', *SAME[value['op']])
    if op == 'upload':
        keep += ('same_name',)
    elif op != 'folder':
        keep += ('file_id', 'folder', 'url') + (('from_name',) if op == 'move' else ('comment_id', 'comment_by', 'comment_text') if op == 'reply' else ())
    if op in ('folder', 'upload', 'move'):
        keep += ('to_url',)
    result = {'kind': KIND, 'op': op, **{k: about[k] for k in keep if k in about}, 'label': label(value)}
    if op == 'folder':
        if about.get('same_name'):
            raise OwnerError(f'“{about["to"]}” has a folder “{value["name"].strip()}” already: use that one, id {about["same_name"][0]}.')
        result['name'] = _line(value['name'], 'name')
    elif op == 'upload':
        import next_actions  # noqa: PLC0415 - it imports this module
        result['attachments'] = next_actions.store_attachments(value['files'], config)
        if value.get('name'):
            result['name'] = _line(value['name'], 'name')
    elif op == 'rename':
        result['name'] = _line(value['name'], 'name')
        if result['name'] == about['file_name']:
            raise OwnerError(f'It is called “{result["name"]}” already.')
    elif op == 'reply':
        result['body'] = value['body'].strip()
    return result


def what(action):
    """The file or files, in quotes: "invoice.pdf", "3 files"."""
    if action['op'] == 'upload':
        files = action['attachments']
        return f'“{action.get("name") or files[0]["name"]}”' if len(files) == 1 else f'{len(files)} files'
    return f'“{action["name"] if action["op"] == "folder" else action["file_name"]}”'


def label(action):
    return str(action.get('label') or '') or {'folder': 'Make folder', 'upload': 'Add to Drive', 'move': 'Move in Drive', 'rename': 'Rename in Drive', 'reply': 'Review and post'}[action['op']]


def done(action):
    """What happened, once it went through."""
    return {'folder': lambda: f'Made the folder {what(action)} in “{action["to"]}” in Drive',
            'upload': lambda: f'Added {what(action)} to “{action["to"]}” in Drive',
            'move': lambda: f'Moved {what(action)} to “{action["to"]}” in Drive',
            'rename': lambda: f'Renamed {what(action)} to “{action["name"]}” in Drive',
            'reply': lambda: f'Replied to a comment on {what(action)}'}[action['op']]()


def who(action):
    """"Robin, everyone at acme.com and anyone with the link", as the card says it."""
    said = ['anyone with the link' if w == '*' else 'everyone at ' + w[1:] if w.startswith('@') else w for w in action.get('who') or ()]
    return ', '.join(said[:WHO]) + (f' and {len(said) - WHO} more' if len(said) > WHO else '')


def notes(action):
    """What else follows from it, in words for the owner."""
    out = []
    if action.get('shared'):
        out.append(f'Who can open it there: {who(action)}.' if action.get('who') else 'The folder is shared: everyone with access to it can open this.')
    if action.get('was_shared') and action['op'] == 'move':
        out.append('It leaves a shared folder: people who opened it there may lose it.')
    if action.get('same_name'):
        out.append('There already, and stays: ' + ', '.join(action['same_name']) + '. The new one comes beside it.')
    if action['op'] == 'reply':
        out.append('Posted as you. People on the file see it.')
    return out


def preview(action):
    head = {'folder': lambda: [f'New folder in Drive: {action["name"]}', f'In: {action["to"]}'],
            'upload': lambda: ['Add to Drive: ' + (action.get('name') or ', '.join(a['name'] for a in action['attachments'])), f'In: {action["to"]}'],
            'move': lambda: [f'Move in Drive: {action["file_name"]}', f'From: {action["from_name"]}', f'To: {action["to"]}'],
            'rename': lambda: [f'Rename in Drive: {action["file_name"]}', f'To: {action["name"]}'],
            'reply': lambda: [f'Reply to a comment on {action["file_name"]}', f'{action.get("comment_by") or "Comment"}: {action["comment_text"]}', '', action['body'], '']}[action['op']]()
    return '\n'.join([*head, f'Google account: {action["account"]}', *notes(action)])


def failed(action, status, reason=None):
    if part := re.fullmatch(r'part:(\d+)/(\d+)', str(reason or '')):
        return f'Drive took {part[1]} of the {part[2]} files, then refused (error {status}). Try again: those that are there stay, and only the rest is added.'
    if reason == 'left':
        return f'Google Drive refused the file (error {status}), and an empty one with its name stayed behind. Try again to fill it, or remove it in Drive.'
    return f'Last attempt failed: Google Drive refused it (error {status}). Nothing was changed; try again or change it.'


class NothingYet(Exception):
    """Drive gave no answer before anything was written."""


class DriveTransport:
    """Runs one approved Drive change: reads again what the owner saw, then the change, once. What came of an unclear one is read from Drive."""

    WAIT = 600  # seconds the files of one press may take

    def __init__(self, config, connector, helpers):
        self.config, self.connector, self.helpers = config, connector, helpers

    def drive(self, action):
        if action.get('kind') != KIND:
            raise OwnerError('Only an approved change in Drive uses the Drive transport')
        account = next((a for a in accounts(self.config, self.connector) if a.get('id') == action['account_id']), None)
        if not account:
            raise OwnerError('That Google connection is no longer here, or may not do things anymore. Nothing was changed.')
        try:
            drive = Drive(self.config, self.connector, self.helpers, account)
        except self.helpers.SourceError:
            raise OwnerError(UNREACHED) from None
        if not drive.scope:
            raise OwnerError('This Google sign-in may not change Drive anymore. Nothing was changed.')
        return drive

    @staticmethod
    def token(job, n=0):
        """Of the approval, so a second try finds what the first one made."""
        return hashlib.sha256(f'drive:{job["id"]}:{n}'.encode()).hexdigest()[:40]

    def preflight(self, action):
        import next_actions  # noqa: PLC0415
        drive = self.drive(action)
        for record in action.get('attachments') or ():
            next_actions.attachment_bytes(record, self.config)  # still the bytes the owner approved
        try:
            names = [action['name']] if action.get('name') else [a['name'] for a in action.get('attachments') or ()]
            now = facts(drive, action['op'], action.get('file_id'), action.get('to_id'), action.get('comment_id'), names, known=True)
        except self.helpers.SourceError:
            raise OwnerError(UNREACHED) from None
        except OwnerError as error:
            raise OwnerError(str(error).removesuffix(' Nothing was posted.') + ' Nothing was changed.') from None
        if not now or any(now.get(k) != action.get(k) for k in SAME[action['op']]) or action['op'] == 'folder' and now['same_name']:
            raise OwnerError(CHANGED)
        if action['op'] == 'reply':
            action['proof'] = {'before': now['replies']}

    def send(self, action, job):
        drive = self.drive(action)
        try:
            return getattr(self, '_' + action['op'])(drive, action, job)
        except NothingYet:
            return {'not_sent': True}
        except self.helpers.SourceError as error:
            if error.status == 429 and action['op'] != 'upload':
                return {'not_sent': True}
            if error.status in (400, 401, 403, 404, 409, 412, 429):
                return {'rejected': error.status, **({'reason': error.part} if getattr(error, 'part', None) else {})}
            return {}  # unknown: reconcile reads Drive, never makes the change again

    @staticmethod
    def _went(id, url=None):
        return {'message_id': f'drive:{id}', **({'url': url} if str(url or '').startswith('https://') else {})} if id else {}

    def _folder(self, drive, action, job):
        token = self.token(job)
        made = self._earlier(drive, token) or drive.create({'name': action['name'], 'mimeType': FOLDER, 'parents': [action['to_id']], 'appProperties': {TOKEN: token}})
        return self._went(made.get('id'), made.get('webViewLink'))

    def _upload(self, drive, action, job):
        import next_actions  # noqa: PLC0415
        files, last = action['attachments'], {}
        for n, record in enumerate(files):
            data, token = next_actions.attachment_bytes(record, self.config), self.token(job, n)
            try:
                last = self._earlier(drive, token) if not n else drive.made(token)
                if last and data and not int(last.get('size') or 0):  # an earlier try's, still empty. One with bytes stays as it is, also when they edited it since
                    drive.fill(last['id'], data, record['type'])
                last = last or drive.add({'name': action.get('name') or record['name'], 'parents': [action['to_id']], 'appProperties': {TOKEN: token}}, data, record['type'])
            except self.helpers.SourceError as error:
                if error.status and error.status < 500:
                    left = self._sweep(drive, token)
                    if n:
                        error.part = f'part:{n}/{len(files)}'
                    elif left:
                        error.part = 'left'
                raise
        return self._went(last.get('id'), last.get('webViewLink') if len(files) == 1 else None)

    def _sweep(self, drive, token):
        """The empty file of an upload Google refused goes to the trash: only the one with this approval's token. Whether one may be left."""
        try:
            left = drive.made(token)
            if left and not int(left.get('size') or 0):
                drive.update(left['id'], {'trashed': True})
        except self.helpers.SourceError:
            return True
        return False

    def _earlier(self, drive, token):
        """What an earlier try of this approval made. Asked before anything is written: no answer means nothing went."""
        try:
            return drive.made(token)
        except self.helpers.SourceError as error:
            if error.status and error.status < 500 and error.status != 429:
                raise
            raise NothingYet from None

    def _move(self, drive, action, job):
        done = drive.update(action['file_id'], {}, addParents=action['to_id'], removeParents=','.join(action['from_ids']))
        return self._went(done.get('id'), done.get('webViewLink'))

    def _rename(self, drive, action, job):
        done = drive.update(action['file_id'], {'name': action['name']})
        return self._went(done.get('id'), done.get('webViewLink'))

    def _reply(self, drive, action, job):
        posted = drive.call('drive.replies.create', {'fileId': action['file_id'], 'commentId': action['comment_id'], 'fields': 'id'}, body={'content': action['body']}, write=True)
        return self._went(posted.get('id'), action.get('url'))

    @staticmethod
    def _part(action, made, there):
        """An upload that broke off, as Drive has it now."""
        named = lambda want: ', '.join(f'“{action.get("name") or a["name"]}”' for a, m, ok in zip(action['attachments'], made, there) if want(m, ok))  # noqa: E731
        full, empty, none = named(lambda m, ok: ok), named(lambda m, ok: m and not ok), named(lambda m, ok: not m)
        return ' '.join(['The upload broke off.', *([f'In Drive: {full}.'] if full else []), *([f'There but still empty: {empty}.'] if empty else []),
                         *([f'Not there: {none}.'] if none else []), 'I won’t add anything again by myself.'])

    def reconcile(self, action, job):
        """Whether it happened, read from Drive. {} while that can't be said."""
        try:
            drive = self.drive(action)
            if action['op'] == 'folder':
                made = drive.made(self.token(job)) or {}
                return self._went(made.get('id'), made.get('webViewLink'))
            if action['op'] == 'upload':
                made = [drive.made(self.token(job, n)) or {} for n in range(len(action['attachments']))]
                there = [bool(m) and (int(m.get('size') or 0) > 0 or not record['size']) for m, record in zip(made, action['attachments'])]
                if all(there):
                    return self._went(made[-1].get('id'), made[-1].get('webViewLink') if len(made) == 1 else None)
                return {'unclear': self._part(action, made, there)} if any(made) else {}
            if action['op'] == 'reply':
                before, comment = (action.get('proof') or {}).get('before'), drive.comment(action['file_id'], action['comment_id']) or {}
                mine = [r['id'] for r in comment.get('replies') or [] if (r.get('author') or {}).get('me') and r.get('id') not in (before or ())
                        and ' '.join(str(r.get('content') or '').split()) == ' '.join(action['body'].split())]
                return self._went(mine[0], action.get('url')) if before is not None and len(mine) == 1 else {}
            about = drive.item(action['file_id']) or {}
        except (ValueError, self.helpers.SourceError):
            return {}
        there = about.get('name') == action['name'] if action['op'] == 'rename' else action['to_id'] in (about.get('parents') or [])
        return self._went(about.get('id'), about.get('webViewLink')) if there else {}


def prompt(config, connector, helpers, gog=False):
    """What a run in our engine is told of it, when a Google sign-in here may change Drive. Asked of the sign-ins each time a run starts. gog: it has that
    command with a sign-in, so what was asked for it does itself, as ever; the next action is for what it came up with."""
    there = offered(config, connector, helpers)
    if not there:
        return ''
    limit = ' That sign-in reaches only what The Machine made there.' if all(d.scope == FILE for d, _ in there) else ''
    return ('\n- Google Drive: ' + ('a change this to-do or the owner asks for, make with gog; one you came up with is' if gog else 'a change there is')
            + " a next action for the owner to press: {kind:'drive', op, ...}. "
            "op:'folder' {name, to} makes a folder; 'upload' {files:[<paths, saved in the attachments folder first>], name?, to} adds files; 'move' {file, to}; "
            "'rename' {file, name}; 'reply' {file, comment, body} answers a comment on a file (its id: service_lookup google, look comments). file: its id or link. "
            "to: a folder's id, link or exact name; without it, My Drive. account_id: " + ', '.join(f'{a["id"]} ({a.get("email")})' for _, a in there)
            + '.' + limit + ' Sharing and deleting have no next action: give the link and say what to do.')
