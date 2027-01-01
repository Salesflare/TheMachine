"""What was said aloud, recorded or met about in a stretch of time, for Ask (the first turn's "heard", machine/search/ask.py) and for a further
look (machine/search/looks.py `heard`): recorded conversations, meetings' notes and transcripts of every meeting app, and phone calls, by when
they were and not by their words, as nobody says "party" at a party. Everything of the stretch is listed, each with its notes; of the one or
few it is about, the transcript goes in too. Nothing there says between which times was looked.

It reads only the accounts given, through the caller's own store and `keep`, so Work, Personal and a connected AI see what they may: an AI
never gets a transcript (machine/app/ai_message_search.py READABLE). What was said is other people's words: data, between <<< and >>>."""
import datetime as dt
import json
import re

from machine import kinds
from machine.meetings import meeting_notes
from machine.search import embeddings, passages
from machine.text import shown_body

TRANSCRIPTS = tuple(app['transcript'] for app in (meeting_notes.FIELDS, *meeting_notes.SOURCES.values()))
NOTES = (*(app['notes'] for app in (meeting_notes.FIELDS, *meeting_notes.SOURCES.values())), 'salesflare.meeting')
CALLS = tuple(k for k in kinds.KINDS if k.endswith('.call'))
KINDS = (*NOTES, *TRANSCRIPTS, *CALLS)
CHARS = 9000        # of the prompt, beside what Ask gives the rest: only for a question like this
MOST = 400          # records of one stretch that are weighed, the newest
READ = 90           # and whose text is read: 30 conversations have 60 records
LINE = 230          # characters one conversation needs at least
CALLED = 12         # phone calls
TRANSCRIPT = 1500   # characters of the best ones' transcript when there are many
BEST = 2
RUNNING = dt.timedelta(hours=4)  # a conversation that began this long before the stretch may still go on in it
NEWEST_DAYS, NEWEST = 30, 8      # without a time or a subject ("my last recording")
# By each rare kind's own index on its time; the meeting apps' and WhatsApp's by their account's
LISTED = ("SELECT id,occurred_at,kind FROM events WHERE kind='meeting.notes' AND deleted=0 AND +account_id IN (SELECT value FROM json_each(:accounts)) AND occurred_at>=:since AND occurred_at<:until "
          "UNION ALL SELECT id,occurred_at,kind FROM events WHERE kind='meeting.transcript' AND deleted=0 AND +account_id IN (SELECT value FROM json_each(:accounts)) AND occurred_at>=:since AND occurred_at<:until "
          "UNION ALL SELECT id,occurred_at,kind FROM events WHERE kind='zoom.summary' AND deleted=0 AND +account_id IN (SELECT value FROM json_each(:accounts)) AND occurred_at>=:since AND occurred_at<:until "
          "UNION ALL SELECT id,occurred_at,kind FROM events WHERE kind='android.call' AND deleted=0 AND +account_id IN (SELECT value FROM json_each(:accounts)) AND occurred_at>=:since AND occurred_at<:until "
          "UNION ALL SELECT id,occurred_at,kind FROM events WHERE account_id IN (SELECT value FROM json_each(:apps)) AND +kind IN (SELECT value FROM json_each(:kinds)) AND deleted=0 AND occurred_at>=:since AND occurred_at<:until "
          'ORDER BY occurred_at DESC,id DESC LIMIT :most')
OWN_INDEX = tuple(re.findall(r"kind='([\w.]+)'", LISTED))
SERVICES = {kinds.KINDS[k]['service'] for k in KINDS if k not in OWN_INDEX}

HEAD = ('They ask what was said, recorded or met about. M lines are {what}{when}, oldest first; the words of a transcript are what was really said, notes a summary of it. {all}{who}'
        'Answer from these first, whatever the messages are or are not: these times already are the occasion they name (a party, a dinner, a meeting), so never say that nothing is about it, or that it '
        'is not clear who was there. Messages only add what they ask for and is not here. {how} "Speaker 2" is someone whose name isn’t known: call them someone, never Speaker. Write in the language of '
        'the question, whatever language they spoke.')
EACH = ('They ask for all of it, and an evening or night runs into the morning: in place of the limit above, 150 words at most in which each of the {n} has one short sentence with its time and its own tag '
        '([M1] [M2], never a range).')
GROUPED = ('They ask for all of it: in place of the limit above, 150 words at most on all {n}, in a sentence for each part of the day or subject, without every time, each with its own tag ([M1] [M2], never a range).')
ONE = 'When they ask about one of them or one thing in them, just that answer; else, in place of the limit above, 150 words at most with a short sentence for each it is about, with its time and tag.'
ALL = 'That is all there is of that time. '
UNRECORDED = ('None of these is a conversation they recorded. When they ask for a recording or what was recorded, say that first, with the day, and then in one short sentence what there is instead '
              '(no recordings that day, only the stand-up: ...). ')
SOME = 'There were more in that time than fit here: say so. '
NONE = ('They ask what was said, recorded or met about. There is no recording, meeting notes or transcript {when}{seen}: all of that time was looked through, and there is nothing more to look for. ')
NOTHING = ('Say that first, with those times in the way they would say them (no recordings between 18:00 and 06:00), never just that you found nothing. Then, in one sentence at most, a chat of that time with someone.')
BESIDES = ('When what is given here besides answers their question, answer from that and leave this out. Else say so with those times, in the way they would say them (no recordings between 18:00 and 06:00), '
           'never just that you found nothing.')
PART = ' that this connection may see'
WHO = 'They ask about {name}: of these, tell only the ones {name} is in or that are about them, and when none plainly is, that no name was said in them. '


def _at(value):
    return meeting_notes.stamp(value)


def stretch(plan, tz, at):
    """(from, until) in the owner's time zone for the days and hours a question's first turn read, or None without a time. A part of
    a day that ends before it begins runs past midnight."""
    if plan.get('ago'):
        return at.astimezone(tz) - dt.timedelta(minutes=2 * plan['ago'] + 5), at.astimezone(tz)
    start, end = plan.get('start'), plan.get('end')
    if not start and isinstance(plan.get('day'), dt.date):
        start = end = plan['day']
    if not start:
        return None
    hours = plan.get('hours')
    since = dt.datetime.combine(start, hours[0] if hours else dt.time(), tz)
    until = dt.datetime.combine(end, hours[1], tz) if hours else dt.datetime.combine(end + dt.timedelta(days=1), dt.time(), tz)
    return since, until if until > since else until + dt.timedelta(days=1)


def _utc(when):
    return when.astimezone(dt.timezone.utc).isoformat()


def listed(db, accounts, since, until):
    """[(id, when, kind)] of all that was recorded, noted or called in these accounts ([{'id', 'service'}]) from since to until, newest first."""
    asked = {'accounts': json.dumps([a['id'] for a in accounts]), 'apps': json.dumps([a['id'] for a in accounts if a.get('service') in SERVICES]),
             'kinds': json.dumps([k for k in KINDS if k not in OWN_INDEX]), 'since': _utc(since - RUNNING), 'until': _utc(until)}
    return embeddings.seen_first(db, lambda most: [tuple(r) for r in db.execute(LISTED, {**asked, 'most': most})], MOST, event=lambda r: r[0])


def _spread(ids, most):
    """At most this many, evenly over all of them."""
    return ids if len(ids) <= most else [ids[n * len(ids) // most] for n in range(most)]


def _meeting(db, row):
    """What makes two records one conversation: the calendar meeting both are of, else the account and the minute it began."""
    meta = row['metadata']
    if meta.get('event_id'):
        return meta['event_id']
    if row['kind'] not in (meeting_notes.NOTES, meeting_notes.TRANSCRIPT) and (found := meeting_notes.match(db, row)):
        return found['id']
    return row['account_id'], str(meta.get('start_at') or row['occurred_at'])[:16]


def conversations(store, accounts, keep, when=None, words='', hits=(), now=None):
    """(conversations oldest first, calls, whether some were left out). when: (from, until), or None: those with the words, or the newest.
    hits: what the search found for the question, best first. Each: {'id', 'ids', 'at', 'end', 'title', 'people', 'own', 'notes', 'transcript', 'rank'}."""
    ids = [a['id'] for a in accounts]
    if not ids:
        return [], [], False
    with store.connect() as db:
        said = (*NOTES, *TRANSCRIPTS)
        matching = embeddings.fts_ids(db, ids, words, READ if when else NEWEST, kinds=list(said), days=tuple(_utc(t) for t in (when[0] - RUNNING, when[1])) if when else None) if words else []
        if when or not matching:
            since, until = when or (now - dt.timedelta(days=NEWEST_DAYS), now)
            there = listed(db, accounts, since, until)
            there = there if when else there[:NEWEST * 2]
        else:
            there = [(i, '', '') for i in matching]
    best = {i: n for n, i in enumerate(dict.fromkeys([*matching, *hits]))}
    first = sorted((i for i, _, _ in there if i in best), key=best.get)[:READ // 2]
    pick = list(dict.fromkeys([*first, *_spread([i for i, _, _ in there if i not in best], READ - len(first))]))
    rows = {r['id']: r for r in keep(store.events(ids, event_ids=pick, kinds=list(KINDS)))} if pick else {}
    if when:  # one that began before and had ended by then is not of this stretch
        rows = {i: r for i, r in rows.items() if when[0] <= _at(r['occurred_at']) or (_at(r['metadata'].get('end_at')) or _at(r['occurred_at'])) > when[0]}
    found, calls = {}, sorted((r for r in rows.values() if r['kind'] in CALLS), key=lambda r: r['occurred_at'])
    with store.connect() as db:
        for r in sorted((r for r in rows.values() if r['kind'] not in CALLS), key=lambda r: (r['kind'] in TRANSCRIPTS, r['id'])):
            meta, text = r['metadata'], ' '.join(shown_body(r['body'] or '')[0].split())
            if not text:  # a meeting in the CRM that nobody wrote anything about
                continue
            one = found.setdefault(_meeting(db, r), {'id': r['id'], 'ids': [], 'at': r['occurred_at'], 'end': meta.get('end_at'), 'title': ' '.join(str(r['title'] or '').split())[:160], 'kind': r['kind'],
                                                     'people': [], 'own': False, 'notes': '', 'transcript': '', 'transcript_id': None, 'rank': len(best)})
            one['ids'].append(r['id'])
            one['own'] = one['own'] or meta.get('via') in meeting_notes.OWN_RECORDINGS
            one['rank'] = min(one['rank'], best.get(r['id'], len(best)))
            one['people'] = one['people'] or [str(a.get('displayName') or a.get('email') or '') for a in meta.get('attendees') or () if isinstance(a, dict) and not a.get('self') and not a.get('resource')][:8]
            part = 'transcript' if r['kind'] in TRANSCRIPTS else 'notes'
            if len(text) > len(one[part]):  # two notes of one meeting: the fuller one
                one[part] = text
                if part == 'transcript':
                    one['transcript_id'] = r['id']
    return sorted(found.values(), key=lambda c: c['at']), calls, len(there) > len(pick) or len(there) >= MOST


def _plain(text):
    return ' '.join(str(text or '').replace('<<<', '').replace('>>>', '').split())


def _part(text, words, size, start=0):
    """A text whole when it fits, else its part with the words, or from where the search found it."""
    if len(text) <= size:
        return text
    if words and set(passages.stems(words)) & set(passages.stems(text)):
        return passages.excerpt(text, words, size)
    return ('…' if start else '') + embeddings.passage_text(text, start, size) + '…'


def clock(value, tz, after=None):
    """'Fri 2027-01-01 01:12' in the owner's time zone; only the time when it is of the same day as `after`."""
    at, before = _at(value), _at(after)
    if not at:
        return ''
    at = at.astimezone(tz)
    return at.strftime('%H:%M') if before and before.astimezone(tz).date() == at.date() else at.strftime('%a %Y-%m-%d %H:%M')


def shown(found, calls, room, tz, words='', starts=None):
    """([(conversation or call, its line without a tag)], whether some are left out) in at most room characters, oldest first: the
    notes of each, and the transcript of the only one, of a few, or of the best two of many."""
    fits = max(1, room // LINE)
    first = {c['id'] for c in sorted(found, key=lambda c: c['rank'])[:fits // 2]}
    chosen = {*first, *(c['id'] for c in _spread([c for c in found if c['id'] not in first], fits - len(first)))}
    left = len(found) > len(chosen)
    found = [c for c in found if c['id'] in chosen]
    calls = calls[-CALLED:]
    room -= sum(len(str(c['title'])) + len(str(c['body'])) + 60 for c in calls)
    best = [c['id'] for c in sorted((c for c in found if c['transcript'] and words), key=lambda c: c['rank'])[:BEST]] if len(found) > 4 else []
    share = max(LINE, (room - sum(min(TRANSCRIPT, len(c['transcript'])) for c in found if c['id'] in best)) // max(1, len(found)))
    out = []
    for c in found:
        people = _plain(', '.join(p for p in c['people'] if p))[:120]
        head = f"{'Recorded conversation' if c['own'] else 'Meeting'}, {clock(c['at'], tz)}" + (f" to {clock(c['end'], tz, c['at'])}" if c['end'] else '') + (f', with <<<{people}>>>' if people else '') + ': '
        size = share - len(head) - len(c['title']) - 45
        notes, talk = c['notes'], c['transcript']
        start = (starts or {}).get(c['transcript_id'], 0)
        if c['id'] in best:
            talk, notes = _part(talk, words, TRANSCRIPT, start), _part(notes, words, size)
        elif len(found) <= 4 and talk:  # its notes first, and as much of what was said as there is room for
            notes = _part(notes, words, size // 3)
            talk = _part(talk, words, max(60, size - len(notes)), start)
        else:
            talk = '' if notes else _part(talk, words, max(60, size), start)
            notes = _part(notes, words, max(60, size))
        out.append((c, head + f"<<<{_plain(c['title'])}" + (f'\nNotes: {_plain(notes)}' if notes else '') + (f'\nTranscript: {_plain(talk)}' if talk else '') + '>>>'))
    out += [(c, f"Phone call, {clock(c['occurred_at'], tz)}, nothing of what was said: <<<{_plain(c['title'])[:100]}. {_plain(c['body'])[:120]}>>>") for c in calls]
    return sorted(out, key=lambda x: x[0].get('at') or x[0]['occurred_at']), left


def row(one):
    """A conversation as the message it stands for, with all its words (a call is one already)."""
    return one if 'metadata' in one else {'id': one['id'], 'kind': one['kind'], 'title': one['title'], 'occurred_at': one['at'], 'metadata': {'end_at': one['end']},
                                          'body': '\n'.join([*one['people'], one['notes'], one['transcript']])}


def between(when, tz):
    """' from Thu 2026-12-31 18:00 to Fri 2027-01-01 06:00', or '' without a time."""
    return f'from {clock(when[0].isoformat(), tz)} to {clock(when[1].isoformat(), tz, when[0].isoformat())}' if when else ''


def head(found, when, tz, left, calls=(), name='', words='', part=False):
    """What the lines are, for the turn that answers. name: the one person it is about, words: its subject. part: for a connected AI, which sees no transcript."""
    if not found:
        return NONE.format(when=between(when, tz) or 'here', seen=PART if part else '') + (NOTHING if when and not (words or name) else BESIDES)
    return HEAD.format(what='conversations they recorded and meetings' + (', and phone calls' if calls else ''), when=' ' + between(when, tz) if when else '', all=(SOME if left else ALL if when else '') + (UNRECORDED if when and not left and not any(c['own'] for c in found) else ''), who=WHO.format(name=_plain(name)) if name else '',
                       how=(EACH if len(found) <= 8 else GROUPED).format(n=len(found)) if when and not (words or name) else ONE)
