"""One small, resumable mailbox walk for delivery reports an earlier collector left out."""
import datetime as dt
import json

from machine.people import bounces
from machine.sources.exclusions import first_rule
from machine.sources.rows import SKIPPED, Skips
from machine.sources.reading import SourceError

PAGE = 8
DAYS = 60
GAP = dt.timedelta(minutes=1)  # only one page per mailbox per minute, even between restarts


def start(db, account, rules, current):
    # Recap records when a filter was added. Hand-edited rules have no date: use the bounded lookback.
    floor = current - dt.timedelta(days=DAYS)
    added = {json.dumps(data['rule'], sort_keys=True): bounces.parse_time(r['decided_at'])
             for r in db.execute("SELECT data,decided_at FROM recap_items WHERE kind='noise' AND status='filtered' "
                                 'AND ref=? AND decided_at>=? ORDER BY decided_at', (account, floor.isoformat()))
             if (data := json.loads(r['data'])).get('rule')}
    senders = {}
    for rule in rules:
        for sender in bounces.system_rule_senders(rule):
            since = max(floor, added.get(json.dumps(rule, sort_keys=True), floor))
            senders[sender] = min(since, senders.get(sender, since))
    return {'before': int(current.timestamp()), 'senders': [[s, int(t.timestamp())] for s, t in senders.items()]} if senders else None


def page(config, account, reader, convert, state):
    sender, since = state['senders'][0]
    before = state['before']
    q = f'after:{since} before:{before}'
    params = {'q': q, 'maxResults': PAGE}
    if account.get('service') == 'outlook':
        params['bounceSender'] = sender  # the Graph adapter filters the listing's From before fetching MIME
    else:
        params['q'] += f' from:{sender}'
    if state.get('token'):
        params['pageToken'] = state['token']
    source = reader(config, account)
    source.profile()
    refs = source.get('messages', params)
    reports = []
    skipped = Skips('invalid_message')
    for ref in (refs.get('messages') or [])[:PAGE]:
        try:
            raw = source.get('messages/' + ref['id'], {'format': 'full'})
            event = skipped.take(lambda value: convert(account, value, config, filtered_bounces=True), raw)
        except SourceError as error:
            if error.status != 404:
                raise
            continue
        if event and event is not SKIPPED and bounces.structured(event) and sender in event['metadata'].get('from', '').lower():
            if since <= bounces.parse_time(event['occurred_at']).timestamp() < before:
                reports.append(event)
    return reports, refs.get('nextPageToken')


def keep(db, config, account, rules, reports):
    """Only currently filtered reports; a report already in Events is the ordinary scanner's to process."""
    bounces.filtered(db, config, [e for e in reports
                     if (e.get('subject_filtered') or first_rule(rules, e) is not None)
                     and not db.execute('SELECT 1 FROM events WHERE account_id=? AND source_id=?',
                                        (account, e['source_id'])).fetchone()], historical=True)
