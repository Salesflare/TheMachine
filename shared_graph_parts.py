"""What one publish of the Shared Graph (shared_graph.graph_publish) does so that no item holds up the rest: a team's
records go in as many blobs as they need, and a thread the mailbox or the Network refuses is tried again later while the
older ones go on. No table: what is behind is kept in fleet_meta (graph_stuck:<fleet>)."""
import json
import logging
import time

from machine.fleet import network_crypto as nc
import security_levels

LOG = logging.getLogger('personal-assistant')
BLOB = 4 * 1024 * 1024 - 256 * 1024  # bytes of one blob's body: under the Network's 4 MB (cloud/fleet_graph.py MAX_CT)
TRIES = 3        # a thread whose attachments can't be read goes without them after this many tries
AGAIN = 86400    # one that went without them, or the Network refused, is tried again this much later
REFUSALS = 5     # this many threads refused one after the other: it isn't about the threads, so the round ends


class NoFiles(ValueError):
    """The mailbox didn't give a message's attachments. gone: it never will (the message moved or was deleted there)."""

    def __init__(self, gone):
        super().__init__('shared attachments are unavailable')
        self.gone = gone


def no_files(error):
    seen = [error, error.__cause__, error.__context__]
    return NoFiles(any(getattr(e, 'status', None) == 404 for e in seen if e is not None))


def put_records(box, group, me, kind, body, to, **extra):
    """_put for a snapshot or a delta of any size: the records that don't fit in one blob follow as deltas, which every
    Machine applies in order (prev). Returns the last blob's header. One that fails halfway leaves its teammates with a
    part, so the next round starts again with a snapshot."""
    size = lambda value: len(json.dumps(value, separators=(',', ':')))  # noqa: E731 - as it is encrypted (shared_graph.canon)
    room = BLOB - size({**body, 'records': []})
    parts, used = [[]], 0
    for r in body['records']:
        n = size(r) + 1
        if parts[-1] and used + n > room:
            parts.append([])
            used = 0
        parts[-1].append(r)
        used += n
    header = box._put(group, me, kind, {**body, 'records': parts[0]}, to, **extra)
    for part in parts[1:]:
        if not header:
            return None
        try:
            header = box._put(group, me, 'delta', {'kv': body.get('kv'), 'prev': header['seq'], 'records': part, 'removed': [], 'threads': body['threads']},
                              to, **extra)
        except Exception:
            state = box.meta('graph_out:' + group['id'], {}) or {}
            box.set_meta('graph_out:' + group['id'], {**state, 'snapshot_at': 0})
            raise
    if len(parts) > 1:
        LOG.info('shared graph records went in parts fleet=%s records=%s parts=%s', group['id'], len(body['records']), len(parts))
    return header


class Behind:
    """The threads of one Fleet that are behind: {tag: {h: what it is now, n: tries, at: not before, why: 'files' (went
    without its attachments, or still trying) or 'refused'}}. One that changed since is tried again at once."""

    def __init__(self, box, fleet):
        self.box, self.key = box, 'graph_stuck:' + fleet
        self.kept = box.meta(self.key, {}) or {}
        self.was = json.dumps(self.kept, sort_keys=True)
        self.row = 0  # refusals one after the other

    def _now(self, tag, h):
        v = self.kept.get(tag) or {}
        return v if v.get('h') == h else {}

    def waits(self, tag, h):
        return self._now(tag, h).get('at', 0) > time.time()

    def failed(self, tag, h, gone):
        """The mailbox didn't give its attachments. Returns whether to send it without them now."""
        v = self._now(tag, h)
        n = v.get('n', 0) + 1
        self.kept[tag] = {'h': h, 'n': n, 'at': time.time() + AGAIN if v.get('sent') else 0, 'why': 'files', 'sent': bool(v.get('sent'))}
        return not v.get('sent') and (gone or n >= TRIES)

    def without_files(self, tag, gone):
        """It went without them: tried again in a day, unless the mailbox will never have them."""
        self.kept[tag].update(sent=True, at=time.time() + AGAIN * (10000 if gone else 1))
        self.row = 0

    def refused(self, tag, h):
        """The Network refused it as too large: whether the round goes on with the next."""
        self.kept[tag] = {'h': h, 'n': self._now(tag, h).get('n', 0) + 1, 'at': time.time() + AGAIN, 'why': 'refused'}
        self.row += 1
        return self.row < REFUSALS

    def went(self, tag):
        self.kept.pop(tag, None)
        self.row = 0

    def save(self, tags):
        """tags: the threads shared now; the rest are no longer behind. Returns what What's shared says."""
        self.kept = {t: v for t, v in self.kept.items() if t in tags}
        if json.dumps(self.kept, sort_keys=True) != self.was:
            self.box.set_meta(self.key, self.kept)
        return {'no_files': sum(1 for v in self.kept.values() if v.get('sent')),
                'too_large': sum(1 for v in self.kept.values() if v['why'] == 'refused')}


def with_files(box, group, me, to, tag, body, sources, before, budget, mark=None, extra=None, without=False):
    """The thread's messages with their attachments: each file up to sg.MAX_FILE goes as its own sealed blob (once per
    recipients), bigger ones are listed as too large to share. Returns (body, file blobs sent), or (None, n) when
    the budget ran out first. Read-only from the mailbox, and only for a whole client thread. Each file goes once:
    someone who joins later gets it by catching up. What the mailbox doesn't give raises NoFiles; without: it is
    marked not available instead."""
    import shared_graph as sg  # noqa: PLC0415 - it imports this module
    fetch = getattr(box, 'mail_files', None)
    used = 0
    if not fetch or body.get('private'):
        return body, 0
    body = {**body, 'messages': [dict(m) for m in body['messages']]}
    for message, (event_id, _account, _kind) in zip(body['messages'], sources):
        try:
            listed = fetch(event_id) or []
        except Exception as error:  # noqa: BLE001 - this thread is tried again (shared_graph_parts.Behind), the others go on
            LOG.info('shared graph attachments unavailable error=%s', type(error).__name__)
            # Already-sent files remain in share_out and aren't downloaded twice.
            if not without:
                raise no_files(error) from None
            message['attachments'] = [{'name': 'Attachments', 'size': 0, 'mime': '', 'unavailable': True}]
            continue
        out = []
        for a in listed[:20]:
            if not isinstance(a, dict) or a.get('inline') or a.get('kind', 'file') != 'file' or not a.get('id'):
                continue
            entry = {'name': str(a.get('name') or 'attachment')[:120], 'size': int(a.get('size') or 0), 'mime': str(a.get('mime') or '')[:100]}
            if security_levels.fleet_level(group) == 'careful':  # a Careful Fleet shares no attachments
                out.append({**entry, 'not_shared': True})
                continue
            if entry['size'] > sg.MAX_FILE:
                out.append({**entry, 'too_large': True})
                continue
            ftag = sg.keyed(box.graph_secret(), f'file|{tag}|{event_id}|{a["id"]}')
            if before.get(('file', ftag)) != (mark or tag):  # mark: the thread's tag, and its recipients when only some get it
                if used >= budget:
                    return None, used
                try:
                    data = fetch(event_id, a['id'])
                except Exception as error:  # noqa: BLE001 - as its listing above
                    LOG.info('shared graph attachment unavailable error=%s', type(error).__name__)
                    if not without:
                        raise no_files(error) from None
                    out.append({**entry, 'unavailable': True})
                    continue
                if not isinstance(data, bytes) or len(data) > sg.MAX_FILE:
                    out.append({**entry, 'too_large': True})
                    continue
                box._put(group, me, 'file', {'name': entry['name'], 'mime': entry['mime'], 'data': nc.b64(data)}, to, tag=ftag, **(extra or {}))
                used += 1
                with box.connect() as db:
                    db.execute('INSERT OR REPLACE INTO share_out(fleet,kind,key,hash,at) VALUES(?,?,?,?,?)', (group['id'], 'file', ftag, mark or tag, sg.now()))
                before[('file', ftag)] = mark or tag  # a second try in this round doesn't send it again
                entry['size'] = len(data)
            out.append({**entry, 'file': ftag})
        message['attachments'] = out
    return body, used

# -- receiving
