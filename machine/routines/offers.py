"""Offers to turn on a mail cleanup template (docs/help/routines.md#templates): when a lot of newsletters come in, or
the owner moves a lot of mail to spam by hand, one calm line above the to-dos says how much this week and offers the
template (machine/routines/templates.py) that would sort it: Newsletter cleanup or Spam cleanup. Once older mail is in (the
history walk of a mailbox is done, with at least REVISIT_MIN messages kept), it offers What changed?, the opt-in weekly
look at older messages against new ones (machine/routines/what_changed.py), the same way, but only where config turns both its template and
its offer on (offered; off by default).

Plain code, no model: the counts are what the templates' own code already reads (mail_cleanup.newsletter_count, the
same test Newsletter cleanup lists by; mail_cleanup.marks_count, the owner's own spam marks Spam cleanup learns from),
over the past WEEK. Quality or nothing: below the bar there is no offer, and an open one that no longer holds goes away.

Each template is offered at most once: Turn it on adds the template's routine as Templates' Add does (it runs once now;
nothing is sent, unsubscribed or moved until the owner confirms on its to-do), No thanks never offers it again, and a
template the owner ever had (on, paused or stopped) is never offered. One offer shows at a time, and the "Make this a recurring to-do?"
offer (machine/todos/recurring.py) goes first.

Table (this module owns it): routine_offers, one row per template: its count, open, added or declined."""
import datetime as dt

import i18n
from machine.routines import templates as routine_templates
from machine.owner_error import OwnerError

WEEK = dt.timedelta(days=7)
NEWSLETTERS_MIN = 25  # newsletters in a week: more than three a day
SENDERS_MIN = 5  # from this many senders, so one chatty list isn't "a lot of newsletters"
SPAM_MIN = 5  # mails moved to spam by hand in a week
REVISIT_MIN = 200  # older emails kept by finished history walks: enough past to compare new mail with
LOOK_EVERY = 6 * 3600  # seconds between looks: the count is for the week, so a few times a day is plenty
KEYS = ('newsletters', 'spam', 'revisit')  # the order they are offered in
STATES = ('open', 'added', 'declined')


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS routine_offers(key TEXT PRIMARY KEY,n INTEGER NOT NULL,status TEXT NOT NULL DEFAULT \'open\','
               'created_at TEXT NOT NULL,updated_at TEXT NOT NULL,decided_at TEXT)')


def had(db, key):
    from machine.routines import inbox_cleanup  # here, not at the top: it reads mail_cleanup
    if key in inbox_cleanup.OLD and db.execute('SELECT 1 FROM routines WHERE origin=? LIMIT 1', (inbox_cleanup.ORIGIN,)).fetchone():
        return True  # Inbox Cleanup has a switch for it
    """The owner has, or once had, this template's routine (on, paused or stopped): it is theirs to decide on there."""
    return bool(db.execute('SELECT 1 FROM routines WHERE origin=? LIMIT 1', ('template:' + key,)).fetchone())


def worth(key, counts):
    """The count when it clears the bar, else 0. counts: {'newsletters': (mails, senders), 'spam': mails, 'revisit': older mails}."""
    if key == 'revisit':
        n = counts.get(key) or 0
        return n if n >= REVISIT_MIN else 0
    if key == 'newsletters':
        n, senders = counts.get(key) or (0, 0)
        return n if n >= NEWSLETTERS_MIN and senders >= SENDERS_MIN else 0
    n = counts.get(key) or 0
    return n if n >= SPAM_MIN else 0


def offered(config):
    """What changed? is offered only with its template on (routine_templates.shown) and config `what_changed_offer` true:
    both off by default, so its line can later be turned on for everyone without new logic."""
    return routine_templates.shown(config, 'revisit') and (config or {}).get('what_changed_offer') is True


def count(db, accounts, mark_accounts, now, *, visible=None, revisit=False):
    """This week's counts: newsletters as (mails, senders) in the owner's mail accounts, and the owner's own spam marks in
    the accounts Spam cleanup reads (mark_accounts). revisit (offered): the older mail What changed? needs, else 0, so
    look drops an open offer."""
    from machine.routines import mail_cleanup  # its tables and tests; imported here so the dashboard's status never needs it
    mail_cleanup.ensure(db)
    since = (now - WEEK).isoformat()
    return {'newsletters': mail_cleanup.newsletter_count(db, accounts, since, visible=visible) if accounts else (0, 0),
            'spam': mail_cleanup.marks_count(db, mark_accounts, WEEK.days, visible=visible) if mark_accounts else 0,
            'revisit': older(db, accounts) if revisit else 0}


def older(db, accounts):
    """The older emails finished history walks kept in these mailboxes (machine/store/history.py): 0 while any still runs."""
    from machine.store import history
    walks = history.progress(db, accounts).values()
    return sum(w['kept'] for w in walks) if walks and all(w['done'] for w in walks) else 0


def look(db, counts, stamp):
    """Keep the offers in step with this week's counts: open (or update the number of) one that clears the bar, drop an
    open one that no longer does. Added and declined ones stay as they are."""
    ensure(db)
    for key in KEYS:
        if key not in counts:
            continue
        n = 0 if had(db, key) else worth(key, counts)
        row = db.execute('SELECT status FROM routine_offers WHERE key=?', (key,)).fetchone()
        if row and row[0] != 'open':
            continue
        if n:
            db.execute('INSERT INTO routine_offers(key,n,created_at,updated_at) VALUES(?,?,?,?) '
                       'ON CONFLICT(key) DO UPDATE SET n=excluded.n,updated_at=excluded.updated_at', (key, n, stamp, stamp))
        elif row:
            db.execute("DELETE FROM routine_offers WHERE key=? AND status='open'", (key,))


def is_open(db, key):
    ensure(db)
    return key in KEYS and bool(db.execute("SELECT 1 FROM routine_offers WHERE key=? AND status='open'", (key,)).fetchone())


def answer(db, key, yes, stamp):
    """The owner's Turn it on or No thanks: never offered again either way. ValueError when it isn't open."""
    if not is_open(db, key):
        raise OwnerError('That suggestion is gone')
    db.execute('UPDATE routine_offers SET status=?,decided_at=? WHERE key=?', ('added' if yes else 'declined', stamp, key))


def decline(db, key, stamp):
    """The owner's no, said outside the dashboard (machine/app/offers.py): never offered again, open or not."""
    if key not in KEYS:
        raise ValueError('Unknown template')
    ensure(db)
    db.execute("INSERT INTO routine_offers(key,n,status,created_at,updated_at,decided_at) VALUES(?,0,'declined',?,?,?) "
               "ON CONFLICT(key) DO UPDATE SET status='declined',decided_at=excluded.decided_at WHERE status='open'", (key, stamp, stamp, stamp))


def view(db, config=None):
    """The one open offer the To-dos page shows, or None: {key, n, name, what}, in the owner's language. Not for a
    template the owner has turned on meanwhile (Templates' Add)."""
    try:
        rows = {r[0]: r[1] for r in db.execute("SELECT key,n FROM routine_offers WHERE status='open'")}
        key = next((k for k in KEYS if rows.get(k) and not had(db, k)), None)
    except Exception:  # no table yet: nothing offered
        return None
    if not key:
        return None
    t, inbox = routine_templates.TEMPLATES[key], key in routine_templates.CLEANUP and routine_templates.shown(config, 'inbox')
    if inbox:  # what Turn it on adds then: Inbox Cleanup with this switch
        t = routine_templates.TEMPLATES['inbox']
    return {'key': key, 'n': rows[key], 'name': i18n.t(t['name']), 'what': i18n.t(t.get('offer') or t['what']), **({'inbox': True} if inbox else {})}
