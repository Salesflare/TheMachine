"""A LinkedIn account at a security check: its sequences, invitations and Catch Up all wait, whichever of them met it, until
the owner finished the check and a normal read worked after that. Kept per account beside the connections' pace.

The owner says so with Resume on a sequence, or by turning Catch Up back on; the read is LinkedIn's own sync, which runs
all day. A check the sync itself meets needs neither: it is over once the sync works. One the daily connections read met is
over when that read works again."""
import datetime as dt
import json

from machine.sources import enrichment

PREF, ERROR = 'linkedin_check:', 'linkedin_security_check'


def _known(db, account_id):
    return json.loads(enrichment.pref(db, PREF + account_id) or '{}')


def _put(db, account_id, known):
    enrichment.set_pref(db, PREF + account_id, json.dumps(known))


def state(db, account_id):
    """None, or why the account waits: 'asked' (the owner has to finish it), 'finished' (they said so, no read worked since) or
    'sync' (LinkedIn's own sync is at it)."""
    r = db.execute('SELECT error,last_success FROM checkpoints WHERE account_id=?', (account_id,)).fetchone()
    known = _known(db, account_id)
    if known:
        done = known.get('finished')
        if not done:
            return 'asked'
        if not (r and not r['error'] and r['last_success'] and dt.datetime.fromisoformat(r['last_success']) > dt.datetime.fromisoformat(done)):
            return 'finished'
    return 'sync' if r and str(r['error'] or '').endswith('_security_check') else None


def met(db, account_id, at, read=None):
    """LinkedIn asks for a security check. read: which one met it, when that one tries again by itself."""
    if account_id and state(db, account_id) != 'asked':
        _put(db, account_id, {'at': at, **({'read': read} if read else {})})


def finished(db, account_id, at):
    """The owner says it is done."""
    if account_id and state(db, account_id) == 'asked':
        _put(db, account_id, {**_known(db, account_id), 'finished': at})


def works(db, account_id, read=None):
    """The read that met it works again. None: the sync, after it was stopped at it too."""
    known = _known(db, account_id)
    if known and (read is None or known.get('read') == read):
        _put(db, account_id, {})
