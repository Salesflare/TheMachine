"""What the growth sweep (sweep.py) and the guard test (tests/test_growth.py) run on a made-up store: every page, the
actions and model tools that read, what a Do it and a review start with, and the background steps."""
import json
import sys
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
for where in (HERE.parent, HERE.parents[1]):
    if str(where) not in sys.path:
        sys.path.insert(0, str(where))
import app_profile  # noqa: E402
import data  # noqa: E402


def ids_of(app):
    """What the pages are asked about: real ids of this store, the busiest ones and a middle one."""
    found = {}
    with app.store.connect() as db:
        one = lambda sql, *args: (lambda r: r[0] if r else '')(db.execute(sql, args).fetchone())
        found['mail'] = one("SELECT max(id) FROM events WHERE kind='gmail.message' AND history=0 AND json_extract(metadata,'$.list_id') IS NULL")
        found['chat'] = one("SELECT max(id) FROM events WHERE kind='whatsapp.message' AND history=0")
        found['chat_id'] = one("SELECT json_extract(metadata,'$.chat_id') FROM events WHERE kind='whatsapp.message' AND history=0 AND json_extract(metadata,'$.group')=1 ORDER BY id DESC")
        found['slack'] = one("SELECT max(id) FROM events WHERE kind='slack.message' AND history=0")
        found['meeting'] = one("SELECT max(id) FROM events WHERE kind='calendar.event' AND history=0 AND occurred_at<?", data.NOW.isoformat())
        found['todo'] = one("SELECT id FROM suggestions WHERE status NOT IN ('completed','dismissed') ORDER BY created_at DESC")
        found['person'] = one("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength DESC")
        found['person2'] = one("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength DESC LIMIT 1 OFFSET 500")
        found['org'] = one("SELECT id FROM graph_nodes WHERE kind='org' ORDER BY strength DESC")
        found['project'] = one("SELECT id FROM graph_nodes WHERE kind='project' ORDER BY strength DESC")
        found['name'] = one("SELECT name FROM graph_nodes WHERE kind='person' ORDER BY strength DESC LIMIT 1 OFFSET 40")
    return {k: v if v is not None else '' for k, v in found.items()}


def ask_about(app, about, name='Wilma Fennick', **plan):
    """A question in Search, with its time as a preference and the chat around what it finds, and a stand-in for the model's turns: the reading is
    what is counted. The person is the same on every store, with as many messages in one group, three years ago, a few minutes apart."""
    plan = json.dumps({'question': True, 'person': name, 'said_by': 'both', 'from': None, 'to': None, 'about': about, 'words': [], **plan})
    began, there = data.NOW - data.dt.timedelta(days=1100), []

    def add():
        with app.store.connect() as db:
            if not db.execute("SELECT 1 FROM graph_nodes WHERE id='wa:wilma-fennick'").fetchone():
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('wa:wilma-fennick','person','Wilma Fennick',0.1,300,'{}')")
                meta = json.dumps({'chat_id': 'wilma@g.us', 'chat_name': 'Garden', 'chat_kind': 'group', 'from_me': False, 'from': 'Wilma Fennick', 'sender_id': 'wilma-fennick'})
                for n in range(300):
                    at = (began + data.dt.timedelta(minutes=5 * n)).isoformat()
                    event = db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,analyzed_version,ingested_at,history) "
                                       "VALUES('home-whatsapp',?,'whatsapp.message',?,'Garden',?,?,?,1,?,1)", (f'wilma-{n}', at, f'{about} and the pruning of row {n}', meta, str(n), at)).lastrowid
                    db.execute("INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES('wa:wilma-fennick',?,?,0,0)", (event, at))

    def ask():
        from machine.search import ask as search_ask
        if not there:
            add()
            there.append(1)
        search_ask._asked.clear()
        app.config.update(search_time=True, chat_stretches=True)
        app.ask_model = lambda config, text: plan if 'reply with one JSON object' in text else 'Yes [1].\nABOUT 1'
        try:
            found = app.action('search_ask', {'query': f'what was said about {about}?'}, True)
        finally:
            del app.ask_model
            del app.config['search_time'], app.config['chat_stretches']
        if not found.get('sources'):
            raise LookupError('nothing read')
    return ask


def with_meaning(app, call):
    """call() on a Machine that searches by meaning, as most do: its keyword step, which asks no model."""
    def run():
        with mock.patch.dict(app.config, embeddings={'url': 'http://127.0.0.1:1', 'model': 'made-up', 'dims': 2}):
            return call()
    return run


def files_search(app, common):
    """A Personal to-do's run looks for a file: the same few there on every store, one on every Work email."""
    from machine.search import attachment_passages, passages
    there = []

    def add():
        with app.store.connect() as db:
            attachment_passages.ensure(db)
            mails = lambda side, most: db.execute("SELECT id,account_id FROM events WHERE kind='gmail.message' AND account_id=? ORDER BY id DESC LIMIT ?",  # noqa: E731
                                                  (f'{side}-gmail', most)).fetchall()
            home = mails('home', 20)
            for event, account in [*home, *mails('work', -1)]:
                db.execute("INSERT INTO attachment_files(event_id,account_id,digest,held) VALUES(?,?,'made-up',1)", (event, account))
                passages.write(db, event, 'Attached', [{'text': f'{common} invoice number {event}', 'file': 'Invoice.pdf', 'page': 1}], app.store.sealer if app.store.protected else None)
        todo = app.store.suggest('growth-files', 'Find the invoice', 'Asked for it.', [home[0][0]])['id']
        with app.store.connect() as db:
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('growth-files',?,'growth-files','ok','2026-01-01')", (todo,))
        there.append(todo)

    def search():
        if not there:
            add()
        accounts = [a['id'] for a in app.config['accounts']]
        with mock.patch.dict(app.config, {attachment_passages.IN_SEARCH: True}):
            if not attachment_passages.for_search(app, 'growth-files', accounts, f'{common} invoice'):
                raise LookupError('no file found')
    return search


def arriving(app):
    """A phone's call the Machine may have already, and a chat page with its names: what a read asks of the messages there are."""
    from machine.sources import chat_names, phone_calls
    account = {'id': 'home-whatsapp', 'service': 'whatsapp'}
    raw = {'id': 'made-up', 'at_ms': int(data.NOW.timestamp() * 1000), 'direction': 'incoming', 'duration_s': 30, 'number': '', 'name': '', 'device': 'made-up', 'call_id': 1}
    page = lambda: [{'title': 'x', 'metadata': {'chat_id': '120999999999999999@g.us', 'chat_name': 'WhatsApp group'}}]  # noqa: E731
    settle = lambda state, ask: chat_names.settle(app.store, account, state, page(), {}, ask, '2026-01-01', 'WhatsApp')  # noqa: E731
    return {'a call arrives': lambda: phone_calls.events(app.store, app.config, account, [{'id': 'made-up', 'payload': data.json.dumps(raw)}]),
            'chat names': lambda: settle({'names_back': 0}, lambda chats: {}),
            'chat names, found': lambda: settle({'names_back': 0}, lambda chats: dict.fromkeys(chats, 'Our street')),
            'chat names, looking back': lambda: settle({'names_back': 400}, lambda chats: {})}


def job_change(app):
    """LinkedIn said the closest person moved: whether it is worth a to-do, and what they said before for What changed?."""
    from machine.app import linkedin_catch_up
    from machine.people import crm
    from machine.routines import what_changed
    with app.store.connect() as db:
        crm.ensure(db)
        node = db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength DESC,id LIMIT 1").fetchone()[0]
        crm.change(db, node, 'job', '{"company": "Globex"}', '{"company": "Hooli", "routes": [{"route": "catch_up"}]}', data.NOW.astimezone(data.dt.timezone.utc).isoformat())

    def look():
        with app.store.connect() as db:
            return linkedin_catch_up.worth(db, data.NOW, ('U00OWNER',))

    def said():
        with app.store.connect() as db:
            for area in what_changed.AREAS:
                what_changed.moves(db, [a['id'] for a in app.config['accounts']], area, set(), {'U00OWNER'}, data.NOW)
    return {'a job change': look, 'a job change, what they wrote before': said}


def looked(app, at):
    """Where a question goes on (machine/search/looks.py), on a store where every fourth message names a day: the newest ones those
    of the next months, as many on any store."""
    from machine.app import ask_further, ask_heard
    from machine.search import looks
    first, there = data.NOW.date(), []

    def look(make):
        def run():
            if not there:
                with app.store.connect() as db:
                    db.execute("INSERT OR IGNORE INTO event_days(day,event_id) SELECT date(?,CASE WHEN id>(SELECT max(id) FROM events)-800 THEN '+' ELSE '-9' END||(id/4%60)||' days'),id FROM events WHERE id%4=0", (first.isoformat(),))
                    # the company is the same on every store too: its busiest one has more messages and people on a larger store, up to what one look reads
                    people = [f'wa:fennick-{n}' for n in range(5)]
                    db.executemany("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,0.1,40,'{}')",
                                   [('org:fennick.example', 'org', 'Fennick Works'), *((p, 'person', f'Fennick {n}') for n, p in enumerate(people))])
                    db.executemany("INSERT INTO graph_links(a,b,kind,strength) VALUES(?,'org:fennick.example','member',0.1)", [(p,) for p in people])
                    for n, p in enumerate(people):
                        db.execute("INSERT INTO graph_events(node_id,event_id,at,direct,probable) SELECT ?,id,occurred_at,1,0 FROM events WHERE kind='gmail.message' ORDER BY id DESC LIMIT 12 OFFSET ?", (p, n * 12))
                there.append(1)
            if not make(looks.Looks(app.store, ask_further.owner_sees(app, None), lambda words, days: [])):
                raise LookupError('nothing looked at')
        return run
    return {'look: person': look(lambda x: x.around(at['person'])), 'look: organization': look(lambda x: x.around('org:fennick.example')), 'look: project': look(lambda x: x.around(at['project'])),
            'look: around a message': look(lambda x: x.thread(at['chat'])), 'look: a day': look(lambda x: x.days(first, first)),
            'look: three months': look(lambda x: x.days(first, first + data.dt.timedelta(days=90), ['3 January'])),
            'look: what was said': look(lambda x: ask_heard.conversations(app.store, app.config['accounts'], lambda rows: rows, (data.NOW - data.dt.timedelta(days=1), data.NOW), now=data.NOW))}


def drains_counted(app):
    """A day's count of what the owner does again and again, in this process so it is seen, on a store where the first count is done."""
    from machine.routines import drains
    days = iter(range(10 ** 6))

    def day():
        app.config['time_drains'] = True
        try:
            return drains.step(app.store, app.config, data.NOW + data.dt.timedelta(days=next(days)), ('U00OWNER',))
        finally:
            app.config['time_drains'] = False

    def filled():
        with app.store.connect() as db:
            return db.execute('SELECT 1 FROM time_drain_mark WHERE day IS NOT NULL').fetchone()
    while not filled():
        day()
    return day


def signatures_read(app):
    """Email signatures (machine/people/signature_details.py) once everyone is queued: a run where new mail came in and nobody's signature is new."""
    from machine.people import signature_details
    from machine.sources import enrichment
    found = {}

    def run():
        with app.store.connect() as db:
            if not found:
                signature_details.queue(db)
                db.execute("UPDATE signature_reads SET state='done'")
                found['last'] = db.execute('SELECT max(id) FROM events').fetchone()[0]
            enrichment.set_pref(db, signature_details.STATE, str(found['last'] - 200))
            signature_details.due(db, data.NOW)
            return signature_details.prepare(db, app.config)
    run()
    return run


def operations(app, ask, at):
    """[(kind, name, call)]"""
    from urllib.parse import quote
    word = data.Text(7).words
    common, rare = word[30], word[3000]
    question = '+'.join([*word[2:7], word[300], word[31], word[9]])  # a whole one, half typed: mostly words every message has
    week = f'from={data.NOW:%Y-%m-%dT00:00:00Z}&to={data.NOW + data.dt.timedelta(days=7):%Y-%m-%dT00:00:00Z}'
    month = f'from={data.NOW - data.dt.timedelta(days=20):%Y-%m-%dT00:00:00Z}&to={data.NOW + data.dt.timedelta(days=20):%Y-%m-%dT00:00:00Z}'
    pages = {
        'status (to-do list)': '/api/status', 'start page': '/', 'health': '/health', 'session': '/api/session', 'notice': '/api/notice',
        'inbox': '/api/inbox', 'inbox, waiting': '/api/inbox?tab=waiting', 'inbox, search': f'/api/inbox?q={common}',
        'messages, newest': '/api/events?account=all&q=', 'messages, common word': f'/api/events?account=all&words=1&q={common}',
        'messages, rare word': f'/api/events?account=all&words=1&q={rare}', 'messages, two words': f'/api/events?account=all&q={common}+{rare}',
        'messages, one account': '/api/events?account=work-slack&q=',
        'account': '/api/account', 'settings': '/api/settings', 'activity': '/api/activity', 'activity, messages': '/api/activity?kind=messages',
        'calendar, week': '/api/calendar?' + week, 'calendar, month': '/api/calendar?' + month, 'routines': '/api/routines', 'meeting': f'/api/meeting?event={at["meeting"]}',
        'meeting notes': f'/api/meeting-notes?event={at["meeting"]}', 'places': '/api/places?q=st', 'invitees': f'/api/invitees?q={at["name"][:3]}',
        'fleet': '/api/fleet', 'graph': '/api/graph', 'graph, follow-ups': '/api/graph/follow-ups',
        'people list': '/api/graph/list?list=people', 'people list, by name': '/api/graph/list?list=people&sort=name', 'people list, page 20': '/api/graph/list?list=people&cursor=600',
        'people list, filtered': f'/api/graph/list?list=people&q={at["name"][:3]}', 'organizations list': '/api/graph/list?list=orgs', 'organizations list, by name': '/api/graph/list?list=orgs&sort=name',
        'projects list': '/api/graph/list?list=projects', 'done to-dos': '/api/cards/done', 'done to-dos, search': f'/api/cards/done?q={common}',
        'graph search': f'/api/graph?q={quote(at["name"].split(" ")[0])}', 'project choices': '/api/graph?view=projects',
        **{f'record, {k}': f'/api/graph?node={quote(str(at[k]))}' for k in ('person', 'person2', 'org', 'project') if at[k]},
        **{f'timeline, {k}': f'/api/graph/timeline?node={quote(str(at[k]))}' for k in ('person', 'org', 'project') if at[k]},
        **{f'timeline page 10, {k}': f'/api/graph/timeline?node={quote(str(at[k]))}&cursor=400' for k in ('person', 'org') if at[k]},
        'reviews live': '/api/reviews/live', 'progress': f'/api/progress?id={at["todo"]}', 'agent jobs': '/api/agent-jobs', 'browser now': '/api/browser-now',
        **{f'message view, {k}': f'/api/originals?event={at[k]}&events={at[k]}' for k in ('mail', 'chat', 'slack') if at[k]},
        **{f'message, earlier, {k}': f'/api/originals?event={at[k]}&before={at[k]}' for k in ('chat', 'slack') if at[k]},
        'to-do sources': f'/api/originals?id={at["todo"]}', 'photo': '/api/person-photo?p=nobody',
    }
    out = [('page', name, lambda p=p: ask(p)) for name, p in pages.items()]
    typed = {'a whole question': question, 'only common words': '+'.join(word[2:6])}
    out += [('page', f'messages, {name}', with_meaning(app, lambda q=q: ask(f'/api/events?account=all&words=1&q={q}'))) for name, q in typed.items()]
    owner = lambda name, **args: (lambda: app.action(name, args, True))
    agent = lambda name, **args: (lambda: app.action(name, args, False))
    allof = ['all']
    app.search_ask_spoken(None)  # else the first one reads it in a thread of its own, counted or not as it happens (search_ask_examples_action)
    acts = {
        'search examples': owner('search_ask_examples'),
        'message filter, chats': owner('filter_messages', account_ids=allof, kinds=['whatsapp.message', 'slack.message']),
        'message filter, person': owner('filter_messages', account_ids=allof, person=at['person']), 'message filter, written by the owner': owner('filter_messages', account_ids=allof, sent_by='owner'),
        'message filter, same conversation': owner('filter_messages', account_ids=allof, same_conversation_as=at['chat']),
        'message info': owner('message_info', event=at['mail']), 'message person': owner('message_person', event=at['slack'], key=at['person']), 'message mentions': owner('message_mentions', account_id='home-whatsapp', chat_id=at['chat_id']),
        'reply status': owner('message_reply_status', event=at['mail']), 'read around': agent('read_around', event_id=at['chat'], account_ids=allof),
        'to-do ready': lambda: app.make_ready(at['todo']), 'to-do chat': owner('card_chat', suggestion_id=at['todo'], id=at['todo']),

        'inbox done': owner('inbox_change', choice='times', event=at['slack']),
    }
    out.append(('page', 'to-do list, made again', lambda: app.status_built(100)))  # what a status waits for after any change
    out += [('action', n, c) for n, c in acts.items()]
    tools = {
        'status': agent('status'), 'events, words': agent('events', account_ids=allof, query=common), 'events, rare word': agent('events', account_ids=allof, query=rare),
        'events, semantic': agent('events', account_ids=allof, query=f'{common} {rare}', semantic=True), 'events, by id': agent('events', account_ids=allof, event_ids=[at['mail']]),
        'events, kinds': agent('events', account_ids=allof, kinds=['whatsapp.message']), 'events, newest': agent('events', account_ids=allof),
        'related, message': agent('related', account_ids=allof, event_ids=[at['mail']]), 'related, words': agent('related', account_ids=allof, query=f'{common} {rare}'),
        'graph, top': agent('graph'), 'graph, search': agent('graph', query=at['name']), 'graph, person': agent('graph', node_id=at['person']),
        'graph, org': agent('graph', node_id=at['org']), 'graph, project': agent('graph', node_id=at['project']),
        'recall learned': agent('recall_learned', _owner_chat=True, words=f'{common} {rare}'), 'meeting notes': agent('meeting_notes', event_id=at['meeting']), 'review preview': agent('preview_review', account_ids=allof),
    }
    out += [('tool', n, c) for n, c in tools.items()]
    if at['todo']:
        from machine.app import recall
        def start():
            memory = recall.recall(app, 'preparation', {'todo': at['todo']})
            for block in ('rules', 'facts', 'retained', 'records', 'related', 'notes', 'files'):
                memory.read(block)
        out.append(('Do it', 'what a run starts with', start))
        for block in ('rules', 'facts', 'retained', 'records', 'notes', 'files'):
            out.append(('Do it', f'start: {block}', lambda b=block: recall.recall(app, 'preparation', {'todo': at['todo']}).read(b)))
        out.append(('review', 'questions that slipped', lambda: app.store.slipped('growth')))
        out.append(('review', 'what a review starts with', lambda: [recall.recall(app, 'review', {}).read(b) for b in ('history', 'facts', 'promises', 'retained')]))
        out.append(('Do it', 'possibly related', lambda: app.related_lines(at['todo'])))
    for name, call in app_profile.background(app).items():
        out.append(('worker', name, call))
    out += [('worker', n, c) for n, c in arriving(app).items()]
    out += [('worker', n, c) for n, c in job_change(app).items()]
    out.append(('worker', 'time drains, a day', drains_counted(app)))
    out.append(('worker', 'email signatures, a run', signatures_read(app)))
    out.append(('worker', 'graph build', lambda: app.graph_build(apart=False)))
    out += [('action', n, c) for n, c in looked(app, at).items()]  # late: it adds a company, and a graph without one is counted another way
    out.append(('tool', 'events, files on email, one area', files_search(app, common)))  # late: its first call adds files and a to-do
    asks = {  # last: the first adds messages, on which other lists would fill
        'message search, ask about someone': ask_about(app, 'fennelwort'),
        'message search, ask about someone in common words': ask_about(app, 'fennelwort', words=word[2:7]),
        'message search, ask someone about a feast': ask_about(app, 'fennelwort', day=f'{data.NOW - data.dt.timedelta(days=1099):%Y-%m-%d}'),
        'message search, ask about a feast': ask_about(app, 'fennelwort', None, day=f'{data.NOW - data.dt.timedelta(days=1099):%Y-%m-%d}'),
        'message search, ask about a day': ask_about(app, 'fennelwort', None, **{day: f'{data.NOW - data.dt.timedelta(days=1100):%Y-%m-%d}' for day in ('from', 'to')}),
        'message search, ask': ask_about(app, 'fennelwort', None),
    }
    out += [('action', n, c) for n, c in asks.items()]
    return out
