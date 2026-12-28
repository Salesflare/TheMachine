"""What a LinkedIn sequence does when a run of the reader (integrations/linkedin_inbox.py) didn't work: what the failure
means, when it is tried again, when the sequence pauses, and when a paused one looks again by itself. Pure rules; the
sequences (linkedin_sequences.py) keep the outcome in each sequence's `trouble` and act on it.

- busy: the browser was in use, starting again or gone for a moment. The next pass tries again; after BUSY_FOR it counts
  as failed, so a browser that stays away is heard of too.
- failed: anything we don't know. Tried again after each of RETRY, then the next working day; failing then too, it pauses.
  While it is about one person it isn't the sequence's: they wait PERSON_WAIT while others go first, and at PERSON_TRIES they
  are set aside, if LinkedIn answers otherwise. Two people in a row failing is the sequence's.
- signed-out, security-check, limit: only the owner or time ends them, so they pause at once.

A paused one goes on by itself when LinkedIn works again (failed: looked at once a day; signed-out: once LinkedIn's sync
reads again), or after LIMIT_WAIT at half the pace (limit). A security check waits for the owner, and so does their own Pause.
Whether a try may be sent again is not decided here: the reader never sends an id twice (prior_send)."""
import datetime as dt
import re

PAUSES = ('signed-out', 'security-check', 'limit', 'failed')
LIFTS = ('signed-out', 'limit', 'failed', 'off')  # the pauses that can end without the owner; off: Can do things is on again
RETRY = (dt.timedelta(minutes=30), dt.timedelta(hours=2))  # then the next working day
PERSON_TRIES, PERSON_WAIT = 2, dt.timedelta(minutes=30)
BUSY_FOR = dt.timedelta(minutes=30)
LOOK_EVERY = {'failed': dt.timedelta(days=1), 'signed-out': dt.timedelta(hours=2)}
LIMIT_WAIT = dt.timedelta(days=7)  # LinkedIn doesn't say until when; its invite limits are weekly
STALE = dt.timedelta(days=8)       # a failure from longer ago says nothing about today's

# The reader's words for a browser (the Machine's own, or the OpenClaw Gateway behind it) that was in use, starting again or
# gone for a moment: LinkedIn was never asked, or never answered.
BROWSER_DOWN = ("couldn't connect to openclaw", 'couldn’t connect to openclaw', 'gateway closed', 'gateway not reachable',
                'unavailable during gateway startup', 'admission closed', 'econnrefused', 'browser is not running',
                'browser not running', 'browser has been closed', 'browser has disconnected', 'connectovercdp', 'browser request timed out',
                'browser not reachable at', 'the browser closed the connection', 'the browser refused a connection to tab',
                'the browser did not open a tab', 'the new tab did not navigate', 'the linkedin tab did not load in time',
                'new browser tab has no verified receipt', 'tab crashed', 'tab not found')
BUSY = ('busy', 'could not claim the browser lease', 'did not answer in time', *BROWSER_DOWN)
# The same as the class of an error the reader didn't catch (exit 1): the browser's own (integrations/browser_cdp.py) and its connection's
BROWSER_ERRORS = {'cdperror', 'targetcrashed', 'timeouterror', 'timeoutexpired', 'connectionerror', 'connectionrefusederror',
                  'connectionreseterror', 'connectionabortederror', 'brokenpipeerror'}
STOPPED = (124, 130, 137, 143)  # out of time, or stopped with the service (a negative code too)

FAILED_LINE = re.compile(r'^linkedin-inbox-failed step=([a-z-]{1,20}) class=([a-z0-9_-]{1,40})(?: status=(\d{3}))?$', re.M)
LAST_ERROR = re.compile(r'^(?:[a-z_][\w]*\.)*([a-z_]\w{0,39})(?::|$)')


def told(err):
    """(step, class, HTTP status) of a failed run from the reader's own last line, '' for what it didn't say. Without that
    line, the class alone from the end of a traceback."""
    err = str(err or '').lower()
    found = FAILED_LINE.findall(err)
    if found:
        return found[-1]
    last = err.strip().rsplit('\n', 1)[-1]
    error = LAST_ERROR.match(last) if 'traceback (most recent call last)' in err else None
    return '', error[1] if error else '', ''


def failure(read, code, out, err):
    """One failed run, to keep: which read, the exit code, the reader's step and the error's class (and LinkedIn's HTTP
    status). Codes only, never a text of it."""
    step, kind, status = told(err)
    said = (out or {}).get('error')
    if not kind and isinstance(said, str) and re.fullmatch(r'[a-z-]{1,30}', said):
        kind = said
    status = str(status or (out or {}).get('status') or '')
    return {'read': read, 'exit': int(code), **({'step': step} if step else {}), **({'class': kind} if kind else {}),
            **({'status': int(status)} if re.fullmatch(r'[0-9]{3}', status) else {})}


def line(failure):
    """The same for the log."""
    return ' '.join(f"{k}={failure.get(k, '-')}" for k in ('read', 'exit', 'step', 'class', 'status'))


def meaning(code, out, err):
    """What a reader run's failure means for the whole sequence: 'busy' (next time), one of PAUSES the reader is sure of, or
    None: unknown, or only about this person."""
    err = str(err or '').lower()
    if code in STOPPED or code < 0 or code == 2 and any(w in err for w in BUSY) or code == 1 and told(err)[1] in BROWSER_ERRORS:
        return 'busy'
    said = (out or {}).get('error')
    if 'signed out' in err or said == 'signed-out':
        return 'signed-out'
    if 'security check' in err or said == 'security-check':
        return 'security-check'
    return 'limit' if said == 'limit' else None


def _at(value):
    return dt.datetime.fromisoformat(value)


def stopped(why, at, /, **known):
    """The trouble a pause starts with: when it may look again, or goes on."""
    first = _at(at) + (LOOK_EVERY['failed'] if why == 'failed' else LIMIT_WAIT if why == 'limit' else dt.timedelta(0))
    return {**known, 'paused': at, **({'look': first.isoformat()} if why in LIFTS else {})}


def met(before, why, read, at, tomorrow, failure):
    """(the trouble as it stands after this failure, why the sequence pauses now or None). `tomorrow`: when its next
    working day starts."""
    now, was = _at(at), dict(before or {})
    if was.get('at') and now - _at(was['at']) > STALE:
        was = {}
    known = {'since': was.get('since') or at, 'at': at, 'read': read, 'failure': failure}
    if why not in ('busy', 'failed'):
        return stopped(why, at, **known), why
    tries = was.get('tries', 0)
    if why == 'busy' and not tries and now - _at(known['since']) < BUSY_FOR:
        return known, None
    if tries > len(RETRY):
        return stopped('failed', at, **known), 'failed'
    known.update(tries=tries + 1, next=(now + RETRY[tries]).isoformat() if tries < len(RETRY) else tomorrow)
    return known, None


def over(trouble, read):
    """Whether this read working ends the trouble: accepts are read another way than a person's step is, so one working says
    nothing about the other."""
    return bool(trouble) and (trouble.get('read') == 'relationship') == (read == 'relationship')
