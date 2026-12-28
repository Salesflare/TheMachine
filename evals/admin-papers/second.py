"""What Admin's second look (machine/admin/second.py) takes and finds on the made-up mailbox of thirteen months (mailbox.py), once its first
questions were answered. The fifth set's mails are put in it as handled before anything of them was known. README.md has the results.

    python3 evals/admin-papers/second.py begin DIR              # on a copy of a mailbox that is done
    python3 evals/admin-papers/second.py ask DIR prompts.json   # its questions
    python3 evals/admin-papers/run.py --ask prompts.json --out replies.json      # where the key is
    python3 evals/admin-papers/second.py read DIR replies.json prompts2.json     # what is read after those
    python3 evals/admin-papers/second.py score DIR replies2.json"""
import datetime as dt
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent.parent)]
import mailbox  # noqa: E402


def begin(folder):
    from machine.admin import papers, second, sieve
    truth = json.loads((Path(folder) / 'truth.json').read_text())
    cases = json.loads((HERE / 'cases-fifth.json').read_text(encoding='utf-8'))
    store, r = mailbox.store_of(folder), random.Random(5)
    store.commit_page('home', None, [{'account_id': 'home', 'source_id': f"fifth{c['id']}", 'kind': 'gmail.message', 'occurred_at': f"{c['on']}T{r.randrange(8, 20):02d}:00:00+00:00", 'title': c['title'], 'body': c['body'],
                                      'deleted': False, 'metadata': {'from': c['from'], 'labels': ['INBOX'], 'thread_id': f"fifth{c['id']}"}} for c in cases], record_sync=False)
    # half of the rest names a day ahead, as real offers, newsletters and invitations do: more than the mailbox was made with
    with store.connect() as db:
        rest = [dict(e) for e in db.execute('SELECT e.source_id,e.kind,e.occurred_at,e.title,e.body,e.metadata FROM admin_queue q JOIN events e ON e.id=q.event_id').fetchall() if r.random() < .5]
    for e in rest:
        day = dt.date.fromisoformat(e['occurred_at'][:10]) + dt.timedelta(days=r.randrange(3, 60))
        e.update(account_id='home', deleted=False, metadata=json.loads(e['metadata']),
                 body=e['body'] + r.choice(('\nValid until {}', '\nGeldig tot {}', '\nGültig bis {}', "\nJusqu'au {}")).format(f'{day.day} {mailbox.MONTHS[day.month - 1]} {day.year}'))
    store.commit_page('home', None, rest, record_sync=False)
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        ids = {int(x[1][5:]): x[0] for x in db.execute("SELECT id,source_id FROM events WHERE source_id LIKE 'fifth%'")}
        found = [(e, at, 0, {'weigh': 0, 'sender': f'fifth {e}', 'line': '', 'known': False}) for e, at in db.execute("SELECT id,occurred_at FROM events WHERE source_id LIKE 'fifth%'").fetchall()]
        sieve.collect(db, ({}, found), mailbox.STAMP)
        papers.answered(db, left := [{'id': x[0]} for x in db.execute('SELECT event_id FROM admin_queue WHERE done_at IS NULL').fetchall()], {m['id']: [] for m in left}, mailbox.STAMP)
        for event in truth['buys']:  # it gave a paper then
            papers.keep(db, {'id': int(event), 'at': mailbox.STAMP, 'account': 'home', 'site': '', 'from': '', 'title': '', 'body': ''}, [{'role': 'order', 'about': 'purchase'}])
        papers.state(db, 'bottom', '1'), papers.state(db, 'near', 'done')
        second.begin(db, mailbox.STAMP)
        print('handled before:', db.execute('SELECT count(*) FROM admin_queue').fetchone()[0], '; from', papers.state(db, 'second'))
    (Path(folder) / 'second.json').write_text(json.dumps({'ids': ids, 'tokens': 0}))


def ask(folder, out):
    """Every question, one after the other as if each was a no: a yes would only bring more mail of the same subject."""
    from machine.admin import second
    asked = []
    with mailbox.store_of(folder).connect() as db:
        db.execute('BEGIN IMMEDIATE')
        while True:
            found = second.look(db)
            if found[0] == 'done' and not found[1]:
                break
            second.note(db, found)
            if lines := second.asking(db):
                asked.append(lines)
                second.answered(db, lines, '{"yes": []}', mailbox.STAMP)
    (Path(folder) / 'second-asked.json').write_text(json.dumps(asked))
    prompts = [second.question(x) for x in asked]
    Path(out).write_text(json.dumps(prompts, ensure_ascii=False), encoding='utf-8')
    print(f"{sum(map(len, asked))} subjects in {len(prompts)} questions, {sum(map(len, prompts)) // 3} tokens or so")


def _replies(path):
    given = json.loads(Path(path).read_text(encoding='utf-8'))['replies']
    return given, sum(u.get('input_tokens', 0) + u.get('output_tokens', 0) for _, u in given)


def read(folder, replies, out):
    from machine.admin import papers, second
    path = Path(folder) / 'second.json'
    kept, asked = json.loads(path.read_text()), json.loads((Path(folder) / 'second-asked.json').read_text())
    given, kept['tokens'] = _replies(replies)
    batches, bad = [], 0
    with mailbox.store_of(folder).connect() as db:
        db.execute('BEGIN IMMEDIATE')
        for lines, (reply, _) in zip(asked, given, strict=True):
            bad += second.answered(db, lines, reply, mailbox.STAMP) is None
        yes = [int(r[0].partition(':')[2]) for r in db.execute("SELECT name FROM admin_state WHERE name GLOB 'second-read:*' ORDER BY name")]
        rows = db.execute('SELECT id,account_id,kind,occurred_at,title,body,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) ORDER BY id', (json.dumps(yes),)).fetchall()
        mails = [papers.mail(db, r) for r in rows]
    batches = [mails[i:i + papers.MAILS] for i in range(0, len(mails), papers.MAILS)]
    (Path(folder) / 'second-reads.json').write_text(json.dumps(batches))
    Path(out).write_text(json.dumps([papers.prompt(x, 'Alex Owner') for x in batches], ensure_ascii=False), encoding='utf-8')
    path.write_text(json.dumps(kept))
    want = {i for c in json.loads((HERE / 'cases-fifth.json').read_text(encoding='utf-8')) if c['want'] for i in [kept['ids'][str(c['id'])]]}
    print(f"questions: {kept['tokens']} tokens, {bad} unreadable; {len(yes)} mails to read, {len(want & set(yes))} of the {len(want)} that add something")


def score(folder, replies):
    from machine.admin import papers, second
    kept, batches = json.loads((Path(folder) / 'second.json').read_text()), json.loads((Path(folder) / 'second-reads.json').read_text())
    given, tokens = _replies(replies)
    cases = {kept['ids'][str(c['id'])]: c for c in json.loads((HERE / 'cases-fifth.json').read_text(encoding='utf-8'))}
    got, read_ = {}, 0
    for mails, (reply, _) in zip(batches, given, strict=True):
        read_ += len(mails)
        for i, found in (papers.parse(reply, mails, 'Alex Owner') or {}).items():
            if some := second.added(found):
                got[i] = some
    want = {i for i, c in cases.items() if c['want']}
    print(f"read {read_} mails, {tokens} tokens; all together {kept['tokens'] + tokens} of {second.TOKENS}")
    print(f"found {len(want & got.keys())} of {len(want)}; kept of mail that adds nothing: {len(got.keys() - want)}")
    for i in sorted(want - got.keys()):
        print('missed', cases[i]['id'], cases[i]['lang'], cases[i]['title'])
    titles = {m['id']: (m['title'], m['sender']) for x in batches for m in x}
    for i in sorted(got.keys() - want)[:30]:
        print('extra', *titles[i], [{k: p.get(k) for k in ('about', 'document', 'supplier', 'ends')} for p in got[i]])


if __name__ == '__main__':
    {'begin': begin, 'ask': ask, 'read': read, 'score': score}[sys.argv[1]](*sys.argv[2:])
