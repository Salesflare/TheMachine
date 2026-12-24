"""Sending on WhatsApp: one owner-approved text, or one file with its caption, into an existing chat of the owner's own
linked WhatsApp, with wacli. next_actions.validate checks the draft; this sends it after the owner's Send now."""
import datetime
import hashlib
import json
import os
import re
import shutil
import socket
import subprocess
import tempfile
import time
from pathlib import Path

from machine.owner_error import OwnerError
from machine.sources.live_arrival import files_seen


AUTH_MAX_AGE = 600
SEND_TIMEOUT = 105


def mention_wire(body, people):
    """(text, JIDs): each "@Name" in body that is exactly one of people's names ([{'name', 'jid'}],
    chat_groups.mentionable) as WhatsApp writes a mention, "@" and the JID's number or LID, and the JIDs to tag, each
    once. Not after a letter, digit or "@" (an email address), nor before a letter or digit (a longer name)."""
    named = {p['name']: p['jid'] for p in people if p.get('name') and p.get('jid')}
    if not named:
        return body, []
    tagged = []

    def tag(m):
        jid = named[m[1]]
        if jid not in tagged:
            tagged.append(jid)
        return '@' + jid.partition('@')[0]
    pattern = '|'.join(re.escape(n) for n in sorted(named, key=len, reverse=True))
    return re.sub(rf'(?<![\w@])@({pattern})(?!\w)', tag, body), tagged


class WhatsAppTransport:
    """Sends one owner-approved WhatsApp text, or one file with its caption, into an existing chat with wacli. Only this send runs
    wacli without --read-only; every check before and after it stays read-only. When the sync keeps
    the store open, wacli hands the send to that running process. wacli has no idempotency token,
    so an unclear outcome is checked in the chat afterwards and never resent."""

    def __init__(self, config, store=None, clock=time.monotonic):
        self.config, self.store, self.clock = config, store, clock
        self.verified = {}

    def account(self, action):
        return next(a for a in self.config['accounts'] if a['id'] == action['account_id'] and a.get('service') == 'whatsapp')

    def run(self, action, args, write=False, timeout=30):
        env = {k: v for k, v in os.environ.items() if k != 'WACLI_READONLY'}
        if not write:
            env['WACLI_READONLY'] = '1'
        command = [self.config.get('wacli') or 'wacli', '--store', self.account(action)['store'],
                   *([] if write else ['--read-only']), '--json', *args]
        return subprocess.run(command, env=env, capture_output=True, text=True, timeout=timeout)

    def read(self, action, args):
        try:
            result = self.run(action, ['--timeout', '15s', *args], timeout=25)
            data = {} if result.returncode else json.loads(result.stdout or '{}')
        except (subprocess.TimeoutExpired, ValueError):
            data = {}
        if not isinstance(data, dict) or data.get('success') is not True or not isinstance(data.get('data'), dict):
            raise OwnerError('I couldn’t reach WhatsApp on this computer. Nothing was sent; tap Send again.')
        return data['data']

    def preflight(self, action):
        if action['kind'] != 'whatsapp':
            raise OwnerError('Only an owner-approved WhatsApp message can use the WhatsApp transport')
        account = self.account(action)
        folder = Path(account['store']).expanduser()
        # A changed session or a revocation invalidates even a very recent result. Keep no JID or credentials here.
        session = (account.get('identity_sha256'), folder, files_seen(folder / 'session.db'),
                   (folder / 'SESSION_REVOKED').exists(), (folder / 'session.db-journal').exists())
        checked = self.verified.get(account['id'])
        if not checked or checked[0] != session or session[3] or session[4] or self.clock() - checked[1] >= AUTH_MAX_AGE:
            self.verified.pop(account['id'], None)
            self.linked(action)
            self.verified[account['id']] = (session, self.clock())
        ids = self.synced_ids(action)
        if not ids:
            rows = self.read(action, ['messages', 'list', '--chat', action['chat_id'], '--limit', '50']).get('messages') or []
            if not rows:
                raise OwnerError('I couldn’t find that WhatsApp chat. Nothing was sent.')
            ids = [r['MsgID'] for r in rows if r.get('MsgID')]
        action['proof'] = {'whatsapp_before_ids': ids, **self.mentions(action)}

    def mentions(self, action):
        """A group text's "@Name" mentions as WhatsApp tags them: {'whatsapp_text': the text with each as "@<number or
        LID>", 'whatsapp_mentions': their JIDs}, for a name exactly one member of the group has (chat_groups.mentionable).
        {} when there are none: a caption, a one-to-one chat, or a name nobody in the group has goes as typed."""
        if action.get('attachments') or not action['chat_id'].endswith('@g.us') or '@' not in action['body'] or self.store is None:
            return {}
        from machine.sources import chat_groups  # noqa: PLC0415
        with self.store.connect() as db:
            people = chat_groups.mentionable(db, self.config, action['account_id'], action['chat_id'])
        text, jids = mention_wire(action['body'], people)
        return {'whatsapp_text': text, 'whatsapp_mentions': jids} if jids else {}

    def synced_ids(self, action):
        if self.store is None:
            return []
        with self.store.connect() as db:
            return [mid for r in db.execute(
                """SELECT metadata FROM events
                   WHERE account_id=? AND kind='whatsapp.message' AND deleted=0
                     AND json_extract(metadata,'$.chat_id')=?
                   ORDER BY occurred_at DESC LIMIT 50""", (action['account_id'], action['chat_id']))
                    if (mid := json.loads(r['metadata']).get('message_id'))]

    def mirror_listening(self, action):
        # wacli sync --follow opens this socket after connecting, and keeps handling retry receipts.
        # Connecting distinguishes a live listener from a socket file left behind by a crash.
        if os.name == 'nt':  # wacli uses a named pipe there; keep its receipt wait by default
            return False
        path = Path(self.account(action)['store']).expanduser() / '.send.sock'
        try:
            with socket.socket(socket.AF_UNIX) as probe:
                probe.settimeout(0.05)
                probe.connect(str(path))
            return True
        except OSError:
            return False

    def linked(self, action):
        status = self.read(action, ['auth', 'status'])
        linked = status.get('linked_jid')
        if (status.get('authenticated') is not True or not isinstance(linked, str)
                or hashlib.sha256(linked.encode()).hexdigest() != self.account(action).get('identity_sha256')):
            raise OwnerError('WhatsApp is signed out, or linked to another number. Nothing was sent.')
        return linked

    def react(self, action, job, emoji, previous):
        args = ['--timeout', '35s', '--lock-wait', '15s', 'send', 'react', '--to', action['chat_id'],
                '--id', action['message_id'], '--reaction', emoji]
        if not action['own'] or action['chat_id'].endswith('@g.us'):
            sender = self.linked(action) if action['own'] else action['sender_id'] or action['chat_id']
            args += ['--sender', sender]
        result = self.run(action, args, write=True, timeout=55)
        out = json.loads(result.stdout or '{}')
        data = out.get('data') or {}
        if not result.returncode and out.get('success') is True and data.get('sent') is True and data.get('id'):
            return {'message_id': 'whatsapp:' + str(data['id'])}
        return {}

    def send(self, action, job):
        quote = action.get('quote') or {}  # a reply to the to-do's own message in this chat quotes it
        reply = [*(['--reply-to', quote['message_id']] if quote else []),
                 *(['--reply-to-sender', quote['sender_id']] if quote.get('sender_id') else [])]
        folder = None
        try:
            if action.get('attachments'):
                # The approved bytes (checked against their checksum), in a private folder only for this send: the
                # store's copy may be sealed, and wacli (or the sync it hands the send to) reads a plain file.
                record = action['attachments'][0]
                from next_actions import attachment_bytes, attachment_store  # next_actions imports this module
                data = attachment_bytes(record, self.config)
                folder = Path(tempfile.mkdtemp(prefix='whatsapp-send-', dir=attachment_store(self.config)))
                path = folder / 'file'
                path.write_bytes(data)
                args = ['send', 'file', '--to', action['chat_id'], '--file', str(path), '--filename', record['name'],
                        '--mime', record['type'], *(['--caption', action['body']] if action['body'] else []), *reply]
            else:
                proof = action.get('proof') or {}  # its mentions as tags (mentions, at preflight)
                args = ['send', 'text', '--to', action['chat_id'], '--message', proof.get('whatsapp_text') or action['body'], *reply,
                        *(a for jid in proof.get('whatsapp_mentions') or () for a in ('--mention', jid))]
            # wacli attempts delegation only AFTER trying the lock. A zero wait hands off to sync --follow
            # immediately; without a delegate, the explicit lock refusal proves that nothing was sent.
            if self.mirror_listening(action):
                args += ['--post-send-wait', '0s']
            result = self.run(action, ['--timeout', '90s', '--lock-wait', '0s', *args], write=True, timeout=SEND_TIMEOUT)
        except subprocess.TimeoutExpired:
            return {}
        finally:
            if folder:
                shutil.rmtree(folder, ignore_errors=True)
        try:
            out = json.loads(result.stdout or '{}')
        except ValueError:
            out = {}
        data = out.get('data') if isinstance(out.get('data'), dict) else {}
        if not result.returncode and out.get('success') is True and data.get('sent') is True and data.get('id'):
            return {'message_id': 'whatsapp:' + str(data['id'])}
        err = ((out.get('error') or '') if isinstance(out.get('error'), str) else '') + ' ' + result.stderr
        err = err.lower()
        if 'may still have gone through' in err or 'after dispatch' in err:
            return {}  # Unknown outcome: never resend; reconcile reads the chat.
        if 'store is locked' in err or 'before dispatch; it was not sent' in err:
            return {'not_sent': True}
        if 'not authenticated' in err or 'not logged in' in err or 'session was revoked' in err:
            self.verified.pop(action['account_id'], None)
            return {'rejected': 'refused'}
        if 'read-only' in err or 'invalid' in err:
            return {'rejected': 'refused'}
        return {}

    def reconcile(self, action, job):
        proof = action.get('proof') or {}
        stamp = proof.get('whatsapp_dispatched_at')
        if not stamp:
            return {}  # Legacy uncertain sends have no attributable dispatch boundary; never invent a receipt.
        try:
            since = datetime.datetime.fromisoformat(stamp)
            if since.tzinfo is None:
                return {}
            rows = self.read(action, ['messages', 'list', '--chat', action['chat_id'], '--from-me',
                                      '--after', since.isoformat(), '--limit', '50']).get('messages') or []
        except ValueError:
            return {}
        found = []
        for r in rows:
            try:
                occurred = datetime.datetime.fromisoformat(r.get('Timestamp', '').replace('Z', '+00:00'))
            except (ValueError, TypeError, AttributeError):
                continue
            if occurred.tzinfo is None:
                continue
            if action.get('attachments'):  # a file: its kind of row, its caption, and its name when WhatsApp keeps one
                name = action['attachments'][0]['name']
                same = (bool(r.get('MediaType')) and (r.get('MediaCaption') or '').strip() == action['body']
                        and (r.get('Filename') or name) == name)
            else:
                same = (r.get('Text') or '').strip() == (proof.get('whatsapp_text') or action['body'])
            if (r.get('FromMe') is True and same
                    and r.get('MsgID') not in proof.get('whatsapp_before_ids', []) and occurred >= since):
                found.append(r)
        return {'message_id': 'whatsapp:' + str(found[0]['MsgID'])} if len(found) == 1 and found[0].get('MsgID') else {}
