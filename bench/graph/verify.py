"""Equality of a version with today's full build, on tests/graph_equality.py's stores, cases and comparison.

    python3 bench/graph/verify.py FOLDER KIND N VERSION SEED [STEPS]

A store lives through STEPS random changes (every kind of the harness, each one's undo later at a random moment, and the
ones added here). After each change the version builds the store, once, as a Machine would (what it kept from its builds
before included); a copy taken just before is emptied of its Graph and built from scratch by today's untouched code. The
two must agree in every table a build writes, floats to the last bit. Each build is a process of its own."""
import datetime as dt
import json
import random
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stores  # noqa: E402


def ran(path, version, now):
    done = subprocess.run([sys.executable, str(HERE / 'build_once.py'), str(path), version, now], capture_output=True, text=True)
    if done.returncode:
        raise SystemExit(f'{version} failed:\n' + done.stderr[-3000:])
    return json.loads(done.stdout.strip().splitlines()[-1])


def chat_lines(h, n, seed):
    """n chat lines of stream M's maker (bench/core/data.py), in the year before the harness's now: [(account, history, events)]."""
    sys.path.insert(0, str(stores.ROOT / 'bench' / 'core'))
    import data
    data.NOW = h.NOW
    maker = data.Maker('large', seed, 1)
    maker.people, maker.live, maker.days = maker.people[:200], 30, 390
    maker.count, out = int(n / .4), []  # chats are 40% of 'large'
    for account, history, page in maker.pages():
        if account.split('-')[1] in ('gmail', 'calendar'):
            continue
        for e in page:
            m = e['metadata']
            if e['kind'] == 'slack.message' and m['conversation_type'] == 'im':  # as connectors/slack.py keeps them
                m.update(conversation_type='dm', channel_name='DM ' + m['channel_id'].replace('D', 'U'))
            if e['kind'] == 'teams.message':
                m['chat_kind'], m['to'] = m['chat_type'], [m['from_email']] if not m['from_me'] else ['kim.lee@co1.example']
        out.append((account, history, page))
    return out


def main():
    folder, kind, n, version, seed = Path(sys.argv[1]).resolve(), sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5])
    steps = int(sys.argv[6]) if len(sys.argv) > 6 else 25
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    h = stores.ready(folder)
    from machine.owner_error import OwnerError
    rnd = random.Random(seed)

    # Changes the harness has no case for
    def writes_first(store, rows):
        """The owner writes to someone whose mail counted half until now: every older mail of theirs weighs more."""
        with store.connect() as db:
            known = [r[0] for r in db.execute("SELECT metadata FROM events WHERE history=1 AND deleted=0 AND kind='gmail.message' ORDER BY id DESC LIMIT 400")]
        m = json.loads(rnd.choice(known))
        rows.n += 1
        row = rows.mail(h.NOW - dt.timedelta(days=rnd.uniform(0, 300)), f'Sam <{h.OWNER}>', str(m.get('from')), labels=('SENT',))
        store.commit_page('work', None, [row], record_sync=False, history=True)
        return [row['source_id']]

    def second_mailbox(store, rows):
        """Another account brings copies of mail there already, and mail of its own."""
        batch = [rows.row(rows.when(31, 395)) for _ in range(15)]
        store.commit_page('work', None, batch, record_sync=False, history=True)
        again = [{**r, 'account_id': 'second', 'source_id': 's' + r['source_id']} for r in batch if r['kind'] == 'gmail.message']
        store.commit_page('second', None, again + [{**rows.row(rows.when(31, 395)), 'account_id': 'second'} for _ in range(15)], record_sync=False, history=True)

    def account_removed(store, kept):
        with store.connect() as db:
            db.execute("DELETE FROM events WHERE account_id='second'")

    def warmup(store, rows):
        with store.connect() as db:
            db.execute("INSERT OR REPLACE INTO hidden_domains(domain,hidden,source,created_at) VALUES(?,1,'owner',?)", (rnd.choice(h.DOMAINS[:40]), h.NOW.isoformat()))

    def not_warmup(store, kept):
        with store.connect() as db:
            db.execute('DELETE FROM hidden_domains')

    def shown(store, rows):
        """Show as a person: a hidden sender's mail counts after all."""
        with store.connect() as db:
            db.execute('INSERT OR IGNORE INTO mail_shown(identifier,created_at) SELECT identifier,? FROM mail_hidden ORDER BY mails DESC LIMIT 2', (h.NOW.isoformat(),))

    def not_shown(store, kept):
        with store.connect() as db:
            db.execute('DELETE FROM mail_shown')

    def rows_now(store):
        with store.connect() as db:
            raw = db.cursor()
            raw.row_factory = None
            return {r[0]: r[1:] for r in raw.execute('SELECT id,account_id,kind,occurred_at,metadata,deleted,history FROM events')}

    def edited(store, rows):
        """History rows that say something else at their source now, as a live read brings them: other people, another day.
        (The harness's own case sends them as history, and commit_page adds only new rows there: it changes nothing.)"""
        with store.connect() as db:
            found = db.execute("SELECT id,source_id,occurred_at,metadata,title,kind FROM events WHERE history=1 AND deleted=0 AND account_id='work' AND kind='gmail.message' ORDER BY id").fetchall()
            kept = [(r['id'], r['occurred_at'], r['metadata']) for r in rnd.sample(found, min(20, len(found)))]
            sources = {r['id']: r['source_id'] for r in found}
        batch = []
        while len(batch) < len(kept):
            row = rows.row(rows.when(31, 395))
            if row['kind'] == 'gmail.message':
                batch.append({**row, 'source_id': sources[kept[len(batch)][0]]})
        store.commit_page('work', {}, batch, record_sync=False)
        return kept

    def edited_back(store, kept):
        with store.connect() as db:
            db.executemany('UPDATE events SET occurred_at=?,metadata=? WHERE id=?', [(at, m, i) for i, at, m in kept])

    def moved(store, rows):
        """The same rows written over in the database itself, staying history: only what the Graph reads of them changes."""
        with store.connect() as db:
            found = db.execute("SELECT id,occurred_at,metadata FROM events WHERE history=1 AND deleted=0 ORDER BY id").fetchall()
            some = rnd.sample(found, min(20, len(found)))
            for a, b in zip(some, some[1:]):
                db.execute('UPDATE events SET occurred_at=?,metadata=? WHERE id=?', (b['occurred_at'], a['metadata'], a['id']))
        return [(r['id'], r['occurred_at'], r['metadata']) for r in some]
    harness_cases = [c for c in h.CASES if c[0] != 'history rows edited at their source']
    assert len(harness_cases) == len(h.CASES) - 1
    ROWS = ('edited', 'new', 'deleted', 'mailbox', 'first time', 'leaving', 'removed', 'moved')  # cases that must change stored rows
    cases = [('history rows edited at their source, live', edited, edited_back), ('history rows moved to another day', moved, edited_back), *harness_cases, ('the owner writes to them for the first time', writes_first, h._drop), ('a second mailbox, then removed', second_mailbox, account_removed),
             ('a warm-up domain', warmup, not_warmup), ('a hidden sender shown', shown, not_shown)]

    chats = kind == 'c'  # mail, and as many chat lines of six apps
    store, rows = h.make(folder / 'store', 'h' if chats else kind, n, live=max(50, n // 10), seed=seed)
    if chats:
        lines = chat_lines(h, n, seed)
        for account, history, page in lines:
            store.commit_page(account, None if history else {}, page, record_sync=False, history=history)
        KINDS = "kind IN ('slack.message','whatsapp.message','teams.message','telegram.message','signal.message','linkedin.message') AND deleted=0"

        def some(store, limit=15):
            with store.connect() as db:
                ids = [r[0] for r in db.execute(f'SELECT id FROM events WHERE {KINDS} ORDER BY id')]
            return rnd.sample(ids, min(limit, len(ids)))

        def said(store, rows):
            account, history, page = rnd.choice(lines)
            rows.n += 1
            batch = [{**e, 'source_id': f"{e['source_id']}-{rows.n}"} for e in rnd.sample(page, min(12, len(page)))]
            store.commit_page(account, None if history else {}, batch, record_sync=False, history=history)
            return [e['source_id'] for e in batch]

        def unsaid(store, sources):
            with store.connect() as db:
                db.executemany('UPDATE events SET deleted=1 WHERE source_id=?', [(s,) for s in sources])

        def chat_deleted(store, rows):
            ids = some(store)
            with store.connect() as db:
                db.executemany('UPDATE events SET deleted=1 WHERE id=?', [(i,) for i in ids])
            return ids

        def chat_renamed(store, rows):
            rows.n += 1
            account, history, page = rnd.choice(lines)
            batch = [{**e, 'metadata': {**e['metadata'], **{k: f'Robin Vale {rows.n}' for k in ('chat_name', 'from') if e['metadata'].get(k)}, **({'user_id': f'U{rows.n:08d}'} if e['kind'] == 'slack.message' else {})}} for e in rnd.sample(page, min(8, len(page)))]
            store.commit_page(account, {}, batch, record_sync=False)  # live: as history it would add new rows only
            return account, history, [e for e in page if e['source_id'] in {b['source_id'] for b in batch}]

        def chat_named_back(store, kept):
            store.commit_page(kept[0], {}, kept[2], record_sync=False)
        cases += [('new chat lines', said, unsaid), ('chat lines deleted', chat_deleted, h._undelete), ('chat lines edited', chat_renamed, chat_named_back)] * 2
    now, undo, bad, log = h.NOW, [], 0, []
    ran(store.path, version, now.isoformat())
    empty = 0
    for step in range(steps):
        before = rows_now(store)
        if undo and rnd.random() < 0.45:
            name, back, kept = undo.pop(rnd.randrange(len(undo)))
            try:
                back(store, kept)
            except OwnerError:  # one of them was forgotten since: the app refuses
                pass
            name += ', undone'
        else:
            name, change, back = rnd.choice(cases)
            undo.append((name, back, change(store, rows)))
        if rnd.random() < 0.3:  # time goes by: days age, the oldest leave the horizon
            now += dt.timedelta(hours=rnd.choice((1, 9, 30)))
        after = rows_now(store)
        changed = sum(before.get(i) != after.get(i) for i in {*before, *after})
        if not changed and not name.endswith(', undone') and any(w in name for w in ROWS) and 'permanently' not in name:
            empty += 1
            print('    EMPTY CASE:', name)
        fresh = h.scratch(store, folder / 'scratch')
        with fresh.connect() as db:  # and nothing a version kept
            for table in ('graph_day_parts', 'graph_day_edits', 'graph_day_links'):
                if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone():
                    db.execute(f'DELETE FROM {table}')
        found = ran(store.path, version, now.isoformat())
        ran(fresh.path, 'today', now.isoformat())
        differs = h.differences(h.outputs(store), h.outputs(fresh))
        bad += bool(differs)
        log.append(name)
        print(f"{step:3} {name}: " + ('equal' if not differs else 'DIFFERS ' + ', '.join(f'{t} -{len(a)} +{len(b)}' for t, a, b in differs)),
              {'rows_changed': changed, **{k: found[k] for k in ('cpu_ms', 'days', 'again') if k in found}}, flush=True)
        for t, a, b in differs[:3]:
            print('   ', t, 'only here:', a[:2], 'only from scratch:', b[:2])
    print(f'{kind} {n} {version} seed {seed}: {steps - bad} of {steps} equal, {empty} empty cases')
    raise SystemExit(1 if bad or empty else 0)


if __name__ == '__main__':
    main()
