"""Do it on to-dos where one of the owner's notes holds the key fact, and on control to-dos where notes don't matter, on
a made-up Machine (cases.json). Throwaway stores; nothing is sent. README.md has the set, the arms and the bar.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/notes-search/run.py --model <model> --out FILE \
        [--root <checkout>] [--embeddings http://127.0.0.1:8792] [--todos N1,C1] [--repeat 1] [--cap 1000000] [--backfill]

--root runs the code of another checkout (main) with this set and harness, so two arms differ only in the app's code.
Each run is the job message App.preparation_step builds, PREPARATION.md as the instructions, the assistant_signals tool
and an exec tool that runs the read-only `assistant` commands a run uses (note-find, note, doc-find, doc), each through
App.action as the command line calls it. The Notion connection's live search is a stand-in: it matches page titles
(as Notion's search does) over the stored pages and the older pages in `live` that were never synced. judge.py rates
the arms' results blind. --backfill has the older Notion pages in as Notion's history keeps them (history_events),
searchable by meaning."""
import argparse
import contextlib
import datetime as dt
import importlib.util
import io
import json
import os
import shlex
import sys
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
PREP_TOOLS = ('status', 'events', 'related', 'read_around', 'filter_messages', 'graph', 'prepare', 'preparation_blocked',
              'preparation_history', 'remember_fact')
HOST_ARGS = ('_review_session', '_review_run', '_profile_session', '_skills_session', '_notes_session', '_routine_session', '_owner_chat',
             '_prep_run', '_wait', '_held', '_session', '_run', '_released_ids', 'full')
STAMPED = ('remember_fact', 'graph')
COMMANDS = ('note-find', 'note', 'doc-find', 'doc')  # the read-only commands a to-do's run uses (cli.py)
TURNS = 16
EXEC = {'type': 'function', 'name': 'exec', 'description': 'Run a shell command on the owner\'s computer and get its output.',
        'parameters': {'type': 'object', 'required': ['command'], 'properties': {'command': {'type': 'string'}}}}


def load(root, also=()):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import fence  # this checkout's, also for an older root
    fence.close(also)
    sys.path.insert(0, str(root))
    sys.path.insert(0, str(root / 'tests'))
    spec = importlib.util.spec_from_file_location('review_batch_run', root / 'evals/review-batch/run.py')
    rb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rb)
    return rb, rb.load_app()


def iso(at):
    return dt.datetime.fromisoformat(at).astimezone(dt.timezone.utc).isoformat()


def mail_event(m, machine):
    return {'account_id': m['account'], 'source_id': machine['machine'] + '-' + m['key'], 'kind': 'gmail.message', 'occurred_at': iso(m['at']),
            'title': m['subject'], 'body': m['body'], 'deleted': False,
            'metadata': {'message-id': f"<{m['key'].lower()}.{m['thread']}@mail.example>", 'from': m['from'], 'to': ', '.join(m.get('to') or []), 'cc': '', 'thread_id': m['thread'], 'labels': ['INBOX', 'UNREAD'], 'attachments': []}}


def note_event(n, machine):
    if n['kind'] == 'notion.page':
        meta = {'provider': 'notion', 'file_id': file_id(n['key']), 'doc_title': n['title'], 'own': True, 'source_url': f"https://www.notion.so/{file_id(n['key'])}"}
    else:
        path = (n['folder'] + '/' if n['folder'] else '') + n['title'] + '.md'
        meta = {'path': path, 'folder': n['folder']}
    return {'account_id': n['account'], 'source_id': machine['machine'] + '-' + n['key'], 'kind': n['kind'], 'occurred_at': iso(n['at']),
            'title': n['title'], 'body': n['body'], 'metadata': meta, 'deleted': False}


def file_id(key):
    return (key.lower() + '0' * 32)[:32]


def seed(A, machine, folder, embeddings_url, backfill=False):
    """A throwaway Machine: its mail and notes stored and reviewed, its to-dos waiting, embeddings as the owner's. With
    backfill, the older Notion pages (`live`) are in too, as Notion's history brings them in (history_events)."""
    store = A.Store(Path(folder) / 'events.sqlite')
    app = object.__new__(A.App)
    app.store = store
    app.quick_first_review = lambda db: 0
    owner = machine['owner']
    app.config = {'accounts': [dict(a, language=owner['language']) for a in machine['accounts']], 'language': owner['language'],
                  'owner_name': owner['name'], 'openclaw_workspace': folder, 'prepare_ahead': False,
                  'database': str(Path(folder) / 'events.sqlite'),
                  'review_worker': {'enabled': True, 'gap_seconds': 0, 'timeout_seconds': 3600, 'min_signals': 1}}
    if embeddings_url:
        app.config['embeddings'] = {'url': embeddings_url, 'model': 'embeddinggemma-300m', 'dims': 256}
    (Path(folder) / 'USER.md').write_text(f"# About me\n\n- Name: {owner['name']}\n- Role: {owner['role']}\n- Company: {owner['company']}\n")
    store.config = app.config
    store.accounts = app.config['accounts']
    rows = [mail_event(m, machine) for m in machine['mail']] + [note_event(n, machine) for n in machine['notes']]
    for account in sorted({r['account_id'] for r in rows}):
        store.commit_page(account, {}, [r for r in rows if r['account_id'] == account])
    if backfill:
        store.commit_page('notion', None, history_events(machine), record_sync=False, history=True)
    accounts = [a['id'] for a in machine['accounts']]
    for _ in range(5):
        claim = store.begin_analysis(accounts, 120, A.REVIEW_SESSION_PREFIX + 'seed', 'seed')
        if not claim.get('analysis_id'):
            break
        store.finish_analysis(claim['analysis_id'], 'Reviewed', A.REVIEW_SESSION_PREFIX + 'seed', 'seed', released_ids=[])  # not asked back: these are seeded as reviewed
    if embeddings_url:
        from machine.search import embeddings
        embeddings.backfill(store.connect, app.config['embeddings'], out=lambda *a: None)
        while embeddings.embed_pending(store.connect, app.config['embeddings'], 16, history=True):
            pass  # history's vectors, as the service adds them in the background
    with store.connect() as db:
        ids = {r['source_id'].split('-', 1)[-1]: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
    cards = {}
    for todo in machine['todos']:
        saved = store.suggest('eval:' + todo['key'], todo['title'], todo['body'], [ids[k] for k in todo['evidence']], 'digest', '08:30',
                              work=todo['area'] == 'work', personal=todo['area'] == 'personal')
        cards[todo['key']] = saved['id']
    return app, ids, cards


def history_events(machine):
    """The older Notion pages as connectors/notion.py history_page keeps them: one notion.page a page, its text, context."""
    return [{'account_id': 'notion', 'source_id': 'page:' + file_id(n['key']), 'kind': 'notion.page', 'occurred_at': iso(n['at']),
             'title': n['title'], 'body': n['body'], 'deleted': False, 'reviewed': True,
             'metadata': {'provider': 'notion', 'file_id': file_id(n['key']), 'doc_title': n['title'],
                          'source_url': f"https://www.notion.so/{file_id(n['key'])}"}} for n in machine['live']]


def live_pages(machine):
    """What the Notion connection's search sees: every page, the synced ones and the older ones never synced."""
    pages = [{'file_id': file_id(n['key']), 'title': n['title'], 'body': n['body'], 'at': iso(n['at'])} for n in machine['notes'] if n['kind'] == 'notion.page']
    return pages + [{'file_id': file_id(n['key']), 'title': n['title'], 'body': n['body'], 'at': iso(n['at'])} for n in machine['live']]


def fake_notion(machine, reads):
    """The Notion connector's find and read_text, offline: find matches titles by word (Notion's search matches titles)."""
    pages = live_pages(machine)

    def words(text):
        return {w for w in ''.join(c.lower() if c.isalnum() else ' ' for c in text).split() if len(w) >= 3}

    def find(config, account, query, helpers):
        asked = words(query)
        hits = sorted(((sum(any(t.startswith(w) for t in words(p['title'])) for w in asked), p) for p in pages), key=lambda x: -x[0])
        return [{'file_id': p['file_id'], 'title': p['title'], 'url': f"https://www.notion.so/{p['file_id']}", 'at': p['at']} for n, p in hits if n][:10]

    def read_text(config, account, fid, helpers):
        page = next((p for p in pages if p['file_id'] == fid), None)
        if not page:
            raise helpers.SourceError('docs_gone')
        reads.append(fid)
        return {'title': page['title'], 'url': f"https://www.notion.so/{fid}", 'text': page['body'], 'truncated': False}
    return find, read_text


def run_command(app, cli, command, job):
    """The `assistant <command>`s the run asks for (one, or several joined by && or ;), each as cli.py runs it, through
    App.action instead of the local API."""
    import re
    parts = [p.strip() for p in re.split(r'&&|;|\n', command) if p.strip()]
    return '\n'.join(one_command(app, cli, p, job) for p in parts[:5])


def one_command(app, cli, command, job):
    try:
        argv = shlex.split(command)
    except ValueError:
        return 'assistant: could not read that command'
    if not argv or Path(argv[0]).name != 'assistant' or len(argv) < 2 or argv[1] not in COMMANDS:
        return 'Not available in this test: only assistant ' + ', '.join(COMMANDS) + ' run here.'
    if '--job' not in argv:
        argv += ['--job', job]
    out = io.StringIO()
    try:
        args = cli.parser().parse_args(argv[1:])
        with patch.object(cli, 'call', lambda config, action, a=None, upload=False: app.action(action, a or {})), contextlib.redirect_stdout(out):
            args.func(app.config, args)
    except SystemExit as error:
        return f'assistant: {error}'
    except Exception as error:  # noqa: BLE001 - the run sees the refusal, as from the command line
        return f'assistant: {str(error)[:400]}'
    return out.getvalue()[:20000]


def tool(app, job, name, args):
    from machine.runs import run_stamp
    if name not in PREP_TOOLS:
        raise ValueError('Not an action for this run')
    args = {k: v for k, v in (args or {}).items() if k not in HOST_ARGS}
    if name in ('events', 'related', 'read_around', 'filter_messages'):
        args['_prep_run'] = job
    if name == 'preparation_history':
        args['job_id'] = job
    if name in STAMPED:
        args.update(_session='agent:main:assistant-review-preparation-' + job, _run=job)
    with run_stamp.bound(args):
        return app.action(name, args)


def agent_run(rb, root, app, cli, request, owner, base, key, model, effort, spend, label):
    plugin = (root / 'openclaw-plugin' / 'index.ts').read_text()
    start = plugin.index("description: 'Read private account-scoped signals")
    description = plugin[start + len("description: '"):plugin.index("' +", start)]
    tools = [{'type': 'function', 'name': 'assistant_signals', 'description': description,
              'parameters': {'type': 'object', 'additionalProperties': True, 'required': ['action'],
                             'properties': {'action': {'type': 'string', 'enum': list(PREP_TOOLS)}, 'args': {'type': 'object', 'additionalProperties': True}}}}, EXEC]
    rules = ('## Preparation rules (tools/personal-assistant/PREPARATION.md)\n' + (root / 'PREPARATION.md').read_text()
             + f"\n\n## About the owner (USER.md)\nName: {owner['name']}. {owner['role']} at {owner['company']}. Language: {owner['language']}.")
    items, calls, saved, outputs = [{'role': 'user', 'content': request['message']}], [], {}, []
    turns, started = 0, time.time()
    for _ in range(TURNS):
        reply = rb.post(base, key, {'model': model, 'instructions': rules, 'input': items, 'tools': tools, 'reasoning': {'effort': effort},
                                    'store': False, 'include': ['reasoning.encrypted_content'], 'max_output_tokens': 16000})
        turns += 1
        spend.add(label, reply.get('usage') or {})
        asked = [o for o in reply.get('output', []) if o.get('type') == 'function_call']
        items += [o for o in reply.get('output', []) if o.get('type') in ('reasoning', 'function_call', 'message')]
        if not asked:
            break
        for c in asked:
            try:
                given = json.loads(c.get('arguments') or '{}')
                if c['name'] == 'exec':
                    command = str(given.get('command') or '')
                    calls.append(['exec', command[:300]])
                    out = run_command(app, cli, command, request['job_id'])
                else:
                    name = given.get('action')
                    args = given.get('args') if isinstance(given.get('args'), dict) else {k: v for k, v in given.items() if k != 'action'}
                    calls.append([name, json.dumps({k: v for k, v in args.items() if k not in ('body', 'next_actions')}, default=str)[:300]])
                    out = json.dumps(tool(app, request['job_id'], name, args), default=str)
                    if name in ('prepare', 'preparation_blocked'):
                        saved = {'action': name, **{k: args.get(k) for k in ('outcome', 'body', 'next_actions', 'needs', 'waiting_on', 'reason', 'questions') if args.get(k)}}
            except Exception as error:  # noqa: BLE001
                out = json.dumps({'error': str(error)[:500]})
            outputs.append(out)
            items.append({'type': 'function_call_output', 'call_id': c['call_id'], 'output': out})
    return {'turns': turns, 'calls': calls, 'seconds': round(time.time() - started, 1), 'result': saved or None, 'outputs': outputs}


def run_one(rb, A, root, machine, todo, base, key, model, effort, spend, embeddings_url, label, backfill=False):
    from machine.sources.connectors import load_connector
    import cli
    with tempfile.TemporaryDirectory() as folder:
        app, ids, cards = seed(A, machine, folder, embeddings_url, backfill)
        sid = cards[todo['key']]
        app.store.decide(sid, 'accept', '', 'eval-doit-' + todo['key'], 'dashboard')
        sent, reads = [], []
        find, read_text = fake_notion(machine, reads)
        notion = load_connector('notion')
        with patch.object(notion, 'find', find), patch.object(notion, 'read_text', read_text):
            app.preparation_step(lambda request: sent.append(dict(request)) or {'status': 'admitted'})
            request = next((r for r in sent if r.get('message')), None)
            if not request:
                return {'error': 'no start'}
            got = agent_run(rb, root, app, cli, request, machine['owner'], base, key, model, effort, spend, label)
    note = next((n for n in machine['notes'] + machine['live'] if n['key'] == todo.get('key_note')), None)
    probe = note and note['body'][:60]
    got.update(message_chars=len(request['message']), notes_block=note_block(request['message']),
               note_in_message=bool(probe and probe.split('\n')[0][:40] in request['message']),
               note_read=bool(probe and any(probe.split('\n')[0][:40] in o.replace('\\n', '\n') for o in got['outputs'])),
               note_searches=sum(1 for c in got['calls'] if c[0] == 'exec' and any(f'assistant {x} ' in c[1] + ' ' for x in ('note-find', 'doc-find'))))
    got['errors'] = [o[:400] for o in got.pop('outputs') if o.startswith('{"error"')]
    return got


def note_block(message):
    import re
    found = re.search(r"\n\nThe owner's [^\n]*(?:may bear on it|in this to-do's area)", message)
    return message[found.start() + 2:found.start() + 1200] if found else ''


def ready(min_free=4.0):
    while True:
        now = dt.time(*time.localtime()[3:5])
        free = next(int(line.split()[1]) for line in open('/proc/meminfo') if line.startswith('MemAvailable')) / 1e6
        if free >= min_free and not (dt.time(1, 30) <= now < dt.time(3, 30)):
            return
        time.sleep(30)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--effort', default='low')
    p.add_argument('--root', default=str(HERE.parent.parent))
    p.add_argument('--embeddings', default='')
    p.add_argument('--todos', default='')
    p.add_argument('--repeat', type=int, default=1)
    p.add_argument('--cap', type=int, default=1_000_000)
    p.add_argument('--out', required=True)
    p.add_argument('--backfill', action='store_true', help='the older Notion pages in as history (the third arm)')
    a = p.parse_args()
    root = Path(a.root).resolve()
    rb, A = load(root, [a.embeddings] if a.embeddings else ())
    from seams import patch_everywhere
    machine = json.loads((HERE / 'cases.json').read_text())
    want = set(filter(None, a.todos.split(',')))
    todos = [t for t in machine['todos'] if not want or t['key'] in want]
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    spend, rows = rb.Spend(a.cap), []
    clock = iso(machine['now'])
    for round_no in range(a.repeat):
        for todo in todos:
            if spend.total() > a.cap:
                print('cap reached', flush=True)
                break
            ready()
            label = f'{todo["key"]}:{round_no}'
            with patch_everywhere(A, 'now', return_value=clock):
                got = run_one(rb, A, root, machine, todo, base, key, a.model, a.effort, spend, a.embeddings, label, a.backfill)
            got.update(todo=todo['key'], round=round_no, tokens=spend.by.get(label, {}))
            rows.append(got)
            print(f"{label}: turns={got.get('turns')} in={got['tokens'].get('input')} prefetched={got.get('note_in_message')} "
                  f"searches={got.get('note_searches')} read={got.get('note_read')} outcome={(got.get('result') or {}).get('outcome')} "
                  f"calls={[c[0] if c[0] != 'exec' else c[1][:60] for c in got.get('calls') or []]}", flush=True)
            Path(a.out).write_text(json.dumps({'root': str(root), 'model': a.model, 'rows': rows, 'spend': spend.by}, indent=1, default=str))


if __name__ == '__main__':
    with contextlib.suppress(KeyboardInterrupt):
        main()
