"""Once, at schema step STEP: Salesflare emails and meetings kept before their link moved to the account's feed
(machine/sources/salesflare.py, salesflare_link) open the feed too.

Their metadata's `source_url` ended in `#/accounts/<id>/info/view`, a page that is broken on desktop. Only events of
the Salesflare source (kind salesflare.*) whose source_url ends in exactly that change; every other key, the title and
the body stay as they were. Not a new version of the message: the row's content hash moves along when it is still the
one the sync gave it (plain_keys.moved_hashes), so the next sync finds the same event and nothing looks edited.

Sealed metadata is opened with the message key and sealed again. A row that does not open (no key at start-up, or a
damaged one) is left as it is and counted in the step's note. A second run finds nothing to change."""
import json
import re

from machine import message_seal
from machine.store import plain_keys
from machine.text import encoded

STEP = 16  # the schema step that runs it (machine/store/schema_version.py)
OLD = re.compile(r'(#/accounts/\d+)/info/view')


def moved(url):
    """The feed link for an old account link, or None when `url` is not one."""
    found = OLD.search(url) if isinstance(url, str) else None
    return url[:found.start()] + found.group(1) + '/feed' if found and found.end() == len(url) else None


def move(db):
    """Every Salesflare event's old account link made the feed link. Returns the step's note."""
    sealer = getattr(db, 'sealer', None)
    kept, db.row_factory = db.row_factory, None  # rows as stored: sealed values stay sealed
    try:
        rows = db.execute("SELECT id,metadata FROM events WHERE kind LIKE 'salesflare.%'").fetchall()
        changed = unread = 0
        for row_id, stored in rows:
            sealed = message_seal.is_sealed_json(stored)
            try:
                before = json.loads(sealer.open_json(stored) if sealed else stored)
            except (ValueError, AttributeError):  # does not open, no key, or not JSON
                unread += 1
                continue
            url = moved(before.get('source_url')) if isinstance(before, dict) else None
            if not url:
                continue
            after = {**before, 'source_url': url}
            text = encoded(after)
            # the Store's own writer of a row's metadata (core.py imports this module, hence here)
            from machine.store.core import StoreCore
            StoreCore.restore_metadata(db, row_id, sealer.seal_json(text) if sealed else text,
                                       plain_keys.moved_hashes(db, sealer, row_id, before, after))
            changed += 1
    finally:
        db.row_factory = kept
    return f'salesflare links: {changed} of {len(rows)} moved to the feed' + (f', {unread} left unread' if unread else '')
