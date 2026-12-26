"""R0 regeneration eval: a made-up Machine data folder for the dry run and the tests. Nothing in it is real.

The database is made by the app's own Store with message protection on, and its messages go in through
Store.commit_page, so it is sealed and versioned as production stores it. The other rows go in with `put`, into this
throwaway database only.

Canaries (CANARY, then a kind) sit where no prompt may ever reach: messages after the cutoff, a message ingested after
it, decisions and draft edits after it, refused tables and columns, soft-deleted and rewritten messages, and the
held-out to-dos' real decisions. Any canary in any prompt stops a run (run.py `ask`). The Machine's facts carry
FACT_MARK: the blinded judge may read them, a reader never."""
import datetime as dt
import json
import random
from pathlib import Path

from machine import timeutil

CANARY = 'R0CANARY'
FACT_MARK = 'R0FACTMARK'
# R0b: messages after the snapshot (the held-out to-dos' own: a held-out prompt may hold them, a reader never), a
# held-out decision's words (no prompt), a proposal kept before the snapshot (arm C only), a message rewritten before it
FUTURE_MARK, ANSWER_MARK, PROPOSAL_MARK, REWRITTEN_MARK = 'R0BFUTURE', 'R0BANSWER', 'R0BPROPOSAL', 'R0BREWRITTEN'
OWNER = ('Robin Hale', 'robin@larkspur.example')
PEOPLE = [('Avery Lund', 'avery@ferngrove.example'), ('Mara Quill', 'mara@ferngrove.example'),
          ('Tobias Fenn', 'tobias@quarry.example'), ('Iris Calloway', 'iris@quarry.example'),
          ('Jonah Pike', 'jonah@saltmarsh.example'), ('Selma Brook', 'selma@saltmarsh.example'),
          ('Otto Wren', 'otto@thistle.example'), ('Nadia Frost', 'nadia@thistle.example')]
TOPICS = ['the venue contract', 'the March invoice', 'the pilot plan', 'the board deck', 'the hiring loop',
          'the supplier quote', 'the launch date', 'the workshop agenda', 'the renewal terms', 'the site visit']
# Matters before the cutoff, per group (one short of the 8 edited ones, so the draw fills from the next group)
GROUPS = {'edited_sent': 7, 'sent': 9, 'dismissed': 7, 'snoozed_open': 5, 'no_todo': 6}
HELDOUT = 22  # to-dos after the cutoff that the owner decided on
CHOICE = {'send_as_proposed': 'accept', 'edit': 'accept', 'not_needed': 'reject', 'snooze': 'snooze'}


def cutoff_of(now):
    """Freeze day minus 14 days, 00:00 UTC (protocol section 3)."""
    day = now.astimezone(dt.timezone.utc).date() - dt.timedelta(days=14)
    return dt.datetime(day.year, day.month, day.day, tzinfo=dt.timezone.utc)


def put(db, table, row):
    """One row into the throwaway database; NOT NULL columns the row leaves out get a placeholder. The table and its
    columns must be ones the schema has: names come from the database itself, never from the row."""
    known = {n for (n,) in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if table not in known:
        raise ValueError(f'no table {table!r} in the fixture schema')
    columns = db.execute('SELECT name,type,"notnull",dflt_value,pk FROM pragma_table_info(?)', (table,)).fetchall()
    names = {c[0] for c in columns}
    if set(row) - names:
        raise ValueError(f'{table}: no columns {sorted(set(row) - names)}')
    for name, kind, notnull, default, pk in columns:
        if notnull and default is None and not pk and name not in row:
            row[name] = 0 if 'INT' in (kind or '').upper() else 'x'
    quote = lambda n: '"' + n.replace('"', '""') + '"'
    db.execute(f'INSERT INTO {quote(table)}({",".join(map(quote, row))}) VALUES({",".join("?" * len(row))})', list(row.values()))


def build(out, now=None, prospective=False):
    """A made-up data folder in `out` (new or empty): events.sqlite and its key, config.json, openclaw.json.
    Times are relative to `now` (the clock when None), so the dry run works on any day. Returns the folder.
    prospective (R0b, frozen at the cutoff): a message rewritten before the cutoff reads REWRITTEN_MARK, not a canary,
    since R0b reads it as it stood at the snapshot."""
    import machine.main as main  # the app's Store: the schema and the sealing as production has them
    out = Path(out).expanduser().resolve()
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f'{out} is not empty')
    out.mkdir(mode=0o700, parents=True, exist_ok=True)
    now = now or timeutil.clock()
    cutoff = cutoff_of(now)
    rng = random.Random(7)
    (out / 'openclaw.json').write_text(json.dumps({
        'agents': {'defaults': {'model': 'salesflare-openai/fixture-model'}},
        'models': {'providers': {'salesflare-openai': {'baseUrl': 'https://fixture-route.invalid/openai/v1'}}}}))
    (out / 'config.json').write_text(json.dumps({'message_protection': True, 'openclaw_config': str(out / 'openclaw.json')}))
    before = timeutil.PINNED
    try:
        timeutil.pin(cutoff - dt.timedelta(days=60))
        store = main.Store(out / 'events.sqlite', protect=True)
        _fill(store, rng, cutoff, now, prospective)
    finally:
        timeutil.PINNED = before
    return out


def _fill(store, rng, cutoff, now, prospective=False):
    counter = {'n': 0, 'canary': 0}

    def canary(kind):
        counter['canary'] += 1
        return f'{CANARY}-{kind}-{counter["canary"]}'

    def message(thread, when, own, person, text, title=None, ingested=None, deleted=False, source=None):
        counter['n'] += 1
        source = source or f'm{counter["n"]}'
        who = OWNER if own else person
        event = {'account_id': 'work', 'source_id': source, 'kind': 'gmail.message', 'occurred_at': when.isoformat(),
                 'title': title or f'Re: {thread["topic"]}', 'body': text, 'deleted': deleted,
                 'metadata': {'from': f'{who[0]} <{who[1]}>', 'to': [OWNER[1] if not own else person[1]],
                              'thread_id': thread['id'], 'labels': ['SENT'] if own else ['INBOX']}}
        timeutil.pin(ingested or when + dt.timedelta(minutes=5))
        store.commit_page('work', {}, [event])
        with store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0], source

    def thread(n, start, people):
        person = people[n % len(people)]
        topic = TOPICS[n % len(TOPICS)]
        t = {'id': f'thread-{n}', 'topic': topic, 'person': person, 'ids': [], 'last': start}
        lines = [f'Hi {OWNER[0].split()[0]}, could you look at {topic} before Friday?',
                 f'Thanks {person[0].split()[0]}, I will check {topic} and come back to you.',
                 f'One more thing on {topic}: the numbers changed slightly, see the new version.',
                 f'Got it. Let us settle {topic} on our call next week.']
        when = start
        for i in range(2 + n % 3):
            t['ids'].append(message(t, when, i % 2 == 1, person, lines[i])[0])
            t['last'] = when
            when += dt.timedelta(hours=5 + n % 7)
        return t

    def todo(t, group, created, late=False):
        sid = f'todo-{t["id"]}'
        with store.connect() as db:
            put(db, 'suggestions', {'id': sid, 'dedupe_key': sid, 'title': canary('REFUSED-title'), 'body': canary('REFUSED-body'),
                                    'event_ids': json.dumps(t['ids'][-2:]), 'account_ids': '["work"]',
                                    'status': 'pending', 'created_at': created.isoformat()})
            later = created + dt.timedelta(hours=3)
            first = t['person'][0].split()[0]
            if group in ('edited_sent', 'edit'):
                put(db, 'draft_edits', {'id': f'edit-{sid}', 'suggestion_id': sid, 'old_revision': 'r1', 'new_revision': 'r2',
                                        'kind': 'body', 'before_body': f'Dear {first}, thank you for your message about {t["topic"]}.',
                                        'after_body': f'Hi {first}, thanks. Fine by me, send it over.', 'source': 'dashboard',
                                        'created_at': later.isoformat()})
            if group in ('edited_sent', 'sent', 'edit', 'send_as_proposed'):
                choice = 'accept'
            else:
                choice = {'dismissed': 'reject', 'not_needed': 'reject', 'snooze': 'snooze'}.get(group)
                if group == 'snoozed_open' and rng.random() < 0.6:
                    choice = 'snooze'
            if choice:
                feedback = canary('ANSWER') if late else ('handled on the phone' if choice == 'reject' else '')
                put(db, 'decisions', {'id': f'dec-{sid}', 'suggestion_id': sid, 'choice': choice, 'feedback': feedback,
                                      'source': 'dashboard', 'created_at': (later + dt.timedelta(minutes=10)).isoformat()})
                put(db, 'todo_moves', {'suggestion_id': sid, 'at': (later + dt.timedelta(minutes=10)).isoformat(),
                                       'from_status': 'pending', 'to_status': {'accept': 'done', 'reject': 'dismissed'}.get(choice, 'snoozed'),
                                       'reason': 'owner_' + choice})
            if choice == 'accept' and not late:
                sent = (later + dt.timedelta(minutes=20)).isoformat()
                put(db, 'action_jobs', {'id': f'job-{sid}', 'suggestion_id': sid, 'revision': 'r2', 'payload': json.dumps({'to': t['person'][1], 'body': 'sent'}),
                                        'status': 'sent', 'created_at': sent, 'updated_at': sent, 'approval_id': 'ap', 'source': 'dashboard',
                                        'rfc_message_id': f'<{sid}@larkspur.example>', 'error': canary('REFUSED-error')})
                put(db, 'deliveries', {'suggestion_id': sid, 'status': 'sent', 'updated_at': sent, 'error': canary('REFUSED-error')})
        return sid

    pre_start = cutoff - dt.timedelta(days=50)
    matters, n = [], 0
    for group, count in GROUPS.items():
        for _ in range(count):
            start = pre_start + dt.timedelta(days=rng.randint(0, 40), hours=rng.randint(7, 15))
            t = thread(n, start, PEOPLE)
            if group != 'no_todo':
                todo(t, group, t['last'] + dt.timedelta(minutes=30))
            matters.append((group, t))
            n += 1
    for _ in range(HELDOUT):
        start = cutoff + dt.timedelta(days=rng.randint(1, 9), hours=rng.randint(7, 15))
        t = thread(n, start, PEOPLE)
        todo(t, rng.choice(sorted(CHOICE)), t['last'] + dt.timedelta(minutes=30), late=True)
        n += 1
    # Canaries a reader must never see
    late_day = cutoff + dt.timedelta(days=2, hours=9)
    for group, t in matters[:6]:
        message(t, late_day, False, t['person'], f'Following up {canary("LATE")}')  # the thread goes on after the cutoff
    group, t = matters[1]
    message(t, cutoff - dt.timedelta(days=1), False, t['person'], f'Late arrival {canary("INGESTED")}',
            ingested=cutoff + dt.timedelta(hours=2))  # sent before the cutoff, kept by the Machine after it
    for group, t in matters[2:4]:
        _, source = message(t, t['last'] - dt.timedelta(minutes=1), False, t['person'], f'Oops {canary("DELETED")}')
        message(t, t['last'] - dt.timedelta(minutes=1), False, t['person'], '', source=source, deleted=True)
    for group, t in matters[4:6]:
        _, source = message(t, t['last'] - dt.timedelta(minutes=2), False, t['person'], 'First words')
        message(t, t['last'] - dt.timedelta(minutes=2), False, t['person'],
                f'Rewritten {REWRITTEN_MARK if prospective else canary("REWRITTEN")}', source=source)
    timeutil.pin(late_day)
    with store.connect() as db:
        for group, t in matters[:3]:
            sid = f'todo-{t["id"]}'
            put(db, 'decisions', {'id': f'late-{sid}', 'suggestion_id': sid, 'choice': 'reopen', 'feedback': canary('LATE-decision'),
                                  'source': 'dashboard', 'created_at': late_day.isoformat()})
            put(db, 'draft_edits', {'id': f'late-edit-{sid}', 'suggestion_id': sid, 'old_revision': 'r2', 'new_revision': 'r3', 'kind': 'body',
                                    'before_body': canary('LATE-draft'), 'after_body': canary('LATE-draft'), 'source': 'dashboard',
                                    'created_at': late_day.isoformat()})
        for i, (group, t) in enumerate(matters[:10]):
            sid = f'todo-{t["id"]}' if group != 'no_todo' else None
            made = (t['last'] + dt.timedelta(hours=1)).isoformat()
            put(db, 'promises', {'id': 100 + i, 'direction': 'mine' if i % 2 else 'theirs', 'who': t['person'][0],
                                 'what': f'send the final version of {t["topic"]}', 'due': (t['last'] + dt.timedelta(days=3)).date().isoformat(),
                                 'check_at': made, 'event_id': t['ids'][-1], 'account_id': 'work', 'status': 'open',
                                 'note': canary('REFUSED-note'), 'suggestion_id': sid, 'created_at': made, 'updated_at': made})
            put(db, 'promise_log', {'promise_id': 100 + i, 'at': made, 'kind': 'recorded', 'detail': None})
            put(db, 'promise_log', {'promise_id': 100 + i, 'at': late_day.isoformat(), 'kind': 'kept', 'detail': canary('LATE-log')})
            if sid:
                put(db, 'preparation_runs', {'job_id': f'prep-{i}', 'suggestion_id': sid, 'session_job_id': f'sess-{i}', 'status': 'done',
                                             'started_at': made, 'finished_at': made})
                put(db, 'preparation_calls', {'job_id': f'prep-{i}', 'call_id': 'c1', 'tool': 'search_messages',
                                              'params': canary('REFUSED-params'), 'result': canary('REFUSED-result'),
                                              'started_at': made, 'finished_at': made})
        early = (cutoff - dt.timedelta(days=30)).isoformat()
        # Facts reach the blinded judge (for "already known"), never a reader: FACT_MARK finds them in a prompt
        put(db, 'facts', {'text': f'The owner answers within a day {FACT_MARK}', 'decision_id': 'd', 'source': 'review',
                          'created_at': early})
        put(db, 'facts', {'text': f'The owner keeps drafts to a few lines {FACT_MARK}', 'decision_id': 'd', 'source': 'review',
                          'created_at': (cutoff + dt.timedelta(days=3)).isoformat()})
        put(db, 'analyses', {'id': 'an-1', 'started_at': early, 'items': '[]', 'status': 'done', 'summary': canary('REFUSED-table')})
        # The richer record of steps 3, 7 and 8 (R0b's arm C), before the cutoff; never its refused columns. The
        # proposal log goes in through its own module, the one that may name its table.
        from machine.store import proposals
        for i, (group, t) in enumerate(matters[:8]):
            if group == 'no_todo':
                continue
            sid, made = f'todo-{t["id"]}', (t['last'] + dt.timedelta(minutes=30)).isoformat()
            before = timeutil.PINNED
            timeutil.pin(dt.datetime.fromisoformat(made))  # the log stamps logged_at with the clock: as it was then
            try:
                proposals.record(db, {'id': f'rev-{sid}', 'suggestion_id': sid, 'revision': 1, 'state': 'shown', 'made_by': 'machine',
                                      'said_by': canary('REFUSED-said'), 'attempt': 0, 'made_at': made,
                                      'title': f'Answer about {t["topic"]}', 'body': f'{PROPOSAL_MARK} a short reply on {t["topic"]}',
                                      'reason': canary('REFUSED-reason')})
            finally:
                timeutil.PINNED = before
            put(db, 'outcomes', {'id': f'out-{sid}', 'at': made, 'of_kind': 'todo', 'of_id': sid, 'kind': 'done', 'judged_by': 'rule',
                                 'certainty': 'likely', 'note': canary('REFUSED-note'), 'suggestion_id': sid})


def build_later(data, t0, count=34):
    """What happens on the made-up Machine after an R0b snapshot at t0: `count` new to-dos on new threads, each
    decided by the owner (choices in turn, some edited, some with an outcome), plus one decision by the Machine, one
    that no held-out prompt can answer, a second decision on a to-do, one whose message is deleted, a pre-t0 to-do's
    messages deleted and a fact removed. Messages after t0 carry FUTURE_MARK. Returns {'gone_events': [ids]}."""
    import machine.main as main
    data = Path(data)
    before = timeutil.PINNED
    choices = ('accept', 'send', 'reject', 'snooze')
    try:
        timeutil.pin(t0 + dt.timedelta(hours=1))
        store = main.Store(data / 'events.sqlite', protect=True)

        def message(n, when, text, deleted=False):
            timeutil.pin(when + dt.timedelta(minutes=5))
            event = {'account_id': 'work', 'source_id': f'later-{n}', 'kind': 'gmail.message', 'occurred_at': when.isoformat(),
                     'title': f'Later matter {n}', 'body': text, 'deleted': deleted,
                     'metadata': {'from': f'{PEOPLE[n % len(PEOPLE)][0]} <{PEOPLE[n % len(PEOPLE)][1]}>', 'thread_id': f'later-{n}'}}
            store.commit_page('work', {}, [event])
            with store.connect() as db:
                return db.execute('SELECT id FROM events WHERE source_id=?', (f'later-{n}',)).fetchone()[0]

        decided = []
        for n in range(count + 1):
            when = t0 + dt.timedelta(hours=6 + 4 * n)
            event_id = message(n, when, f'{FUTURE_MARK} could you confirm the plan for item {n}?')
            sid, made, at = f'later-todo-{n}', when + dt.timedelta(minutes=30), when + dt.timedelta(hours=1)
            choice = choices[n % len(choices)]
            with store.connect() as db:
                put(db, 'suggestions', {'id': sid, 'dedupe_key': sid, 'title': 'x', 'body': 'x', 'event_ids': json.dumps([event_id]),
                                        'account_ids': '["work"]', 'status': 'pending', 'created_at': made.isoformat()})
                if choice in ('accept', 'send') and n % 8 < 4:
                    put(db, 'draft_edits', {'id': f'edit-{sid}', 'suggestion_id': sid, 'old_revision': 'r1', 'new_revision': 'r2', 'kind': 'body',
                                            'before_body': 'Dear sir', 'after_body': 'Hi, fine', 'source': 'dashboard',
                                            'created_at': (at - dt.timedelta(minutes=5)).isoformat()})
                if choice == 'send' and n % 8 >= 4:
                    put(db, 'outcomes', {'id': f'out-{sid}', 'at': (at + dt.timedelta(minutes=2)).isoformat(), 'of_kind': 'action_job',
                                         'of_id': f'job-{sid}', 'kind': 'sent_as_written', 'judged_by': 'rule', 'certainty': 'proven',
                                         'suggestion_id': sid})
                put(db, 'decisions', {'id': f'dec-{sid}', 'suggestion_id': sid, 'choice': choice, 'feedback': canary_free(n),
                                      'source': 'dashboard', 'created_at': at.isoformat(), 'actor': 'owner', 'surface': 'dashboard'})
            decided.append((sid, at, event_id))
        last = decided[-1][1]
        with store.connect() as db:
            # not the owner's, no answer in the prompt, a second one on a to-do: each left out by the rule
            put(db, 'decisions', {'id': 'dec-machine', 'suggestion_id': decided[0][0], 'choice': 'accept', 'feedback': '',
                                  'source': 'auto', 'created_at': (decided[0][1] - dt.timedelta(minutes=10)).isoformat(),
                                  'actor': 'machine-rule', 'surface': 'automatic'})
            put(db, 'decisions', {'id': 'dec-complete', 'suggestion_id': decided[1][0], 'choice': 'complete', 'feedback': '',
                                  'source': 'dashboard', 'created_at': (decided[1][1] - dt.timedelta(minutes=10)).isoformat(),
                                  'actor': 'owner', 'surface': 'dashboard'})
            put(db, 'decisions', {'id': 'dec-again', 'suggestion_id': decided[2][0], 'choice': 'reopen', 'feedback': '',
                                  'source': 'dashboard', 'created_at': (decided[2][1] + dt.timedelta(minutes=10)).isoformat(),
                                  'actor': 'owner', 'surface': 'dashboard'})
            put(db, 'decisions', {'id': 'dec-again-2', 'suggestion_id': decided[2][0], 'choice': 'snooze', 'feedback': '',
                                  'source': 'dashboard', 'created_at': (decided[2][1] + dt.timedelta(minutes=20)).isoformat(),
                                  'actor': 'owner', 'surface': 'dashboard'})
            gone = [i for (i,) in db.execute("SELECT id FROM events WHERE source_id IN ('m1','m2')")]  # a pre-t0 thread's messages
            forgotten = db.execute("SELECT id FROM facts WHERE text LIKE '%answers within a day%'").fetchone()[0]
            rows = db.execute('SELECT source_id,occurred_at FROM events WHERE id IN (%s)' % ','.join('?' * len(gone)), gone).fetchall()
        timeutil.pin(last + dt.timedelta(hours=1))
        store.forget_fact(forgotten)  # the owner forgets a fact after t0, as Learning does it
        store.commit_page('work', {}, [{'account_id': 'work', 'source_id': s, 'kind': 'gmail.message', 'occurred_at': o, 'title': '',
                                        'body': '', 'deleted': True, 'metadata': {}} for s, o in rows])
        message(3, decided[3][1] - dt.timedelta(hours=1), '', deleted=True)  # a held-out candidate loses its only message
    finally:
        timeutil.PINNED = before
    return {'gone_events': gone, 'last': last}


def canary_free(n):
    """A held-out decision's feedback: the scorer reads its choice, never its words; none reaches a prompt."""
    return f'{ANSWER_MARK} {n}'
