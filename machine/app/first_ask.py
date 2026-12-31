"""What someone can do on an empty list after a first look that found no to-do: ask what a person wrote (someone the mail
just read is really from, so the answer has something to go on). No model call: the question runs only when it is pressed. For the owner's own
dashboard, per view: Work never names what is about their own life."""
import datetime as dt
import json
import re
import time

import timeutil
from machine import mail_senders
from machine.graph import core as graph
from machine.search import ask as search_ask

VIEWS = {'all': None, 'work': 'work', 'personal': 'personal'}
PEOPLE = 12  # who wrote most of what a person wrote, at most this many tried per view
FIRST_NAME = re.compile(r"[^\W\d_][^\W\d_'’-]{1,19}")  # what the question calls them (palExample takes the same)
KEEP, KEEP_NONE = 600, 60  # seconds: the dashboard asks every few seconds; the Graph may only just be building


def view(app, done):
    """{'all'|'work'|'personal': person} for an ending without a to-do (App.first_look_done), each view only where there
    is one. None when there is nobody at all, and for any other ending."""
    if not done or done.get('todos') or done.get('failed'):
        return None
    key = (done.get('at'), tuple(sorted(str(a.get('id')) for a in app.config.get('accounts', []))), app.search_ask_today())
    kept = app.__dict__.get('_first_ask')
    if kept and kept[0] == key and time.monotonic() < kept[1]:
        return kept[2]
    out = {name: who for name, area in VIEWS.items() if (who := person(app, area))}
    app._first_ask = (key, time.monotonic() + (KEEP if out else KEEP_NONE), out or None)
    return app._first_ask[2]


def _from_people(db):
    """The messages the first look's reviewer read as written by a person to the owner (finish_analysis read): no
    newsletter, notification or notice."""
    return {int(i['id']) for r in db.execute("SELECT items FROM analyses WHERE status='complete'") for i in json.loads(r['items'] or '[]')
            if i.get('read') == 'people'}


def person(app, area):
    """Who to ask about, {'id', 'name', 'from', 'to', 'week'}: the person who wrote most of those messages, last week, else
    this week."""
    accounts = app.search_ask_accounts(area)
    if not accounts:
        return None
    with app.store.connect() as db:
        read = _from_people(db)
        if not read:
            return None
        found = [dict(r) for r in db.execute(
            "SELECT n.id,n.name,n.info FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id JOIN events e ON e.id=g.event_id "
            "WHERE g.direct=1 AND n.kind='person' AND e.deleted=0 AND g.event_id IN (SELECT value FROM json_each(?)) "
            'AND e.account_id IN (SELECT value FROM json_each(?)) GROUP BY n.id ORDER BY count(*) DESC,n.strength DESC,n.id LIMIT ?',
            (json.dumps(sorted(read)), json.dumps(accounts), PEOPLE))]
        mine = app.search_ask_owner(db)
    today, tz = app.search_ask_today(), timeutil.local_tz()
    monday = today - dt.timedelta(days=today.weekday())
    for week, (start, end) in (('last', search_ask.last_week(today)), ('this', (monday, today))):
        days = search_ask.bounds(start, end, tz)
        for node in found:
            first = (str(node['name'] or '').split() or [''])[0]
            if not FIRST_NAME.fullmatch(first):
                continue
            ids = {str(i).lower() for i in [node['id'], *(json.loads(node['info'] or '{}').get('ids') or ())]}
            wrote = app.search_ask_person_rows(node['id'], graph.name_words(node['name'], node['id']), ids, days, area, 'person', mine, 50)
            if any(r['id'] in read and not _by_a_program(r['metadata']) for r in wrote):
                return {'id': node['id'], 'name': first, 'from': start.isoformat(), 'to': end.isoformat(), 'week': week}
    return None


def _by_a_program(meta):
    meta = meta if isinstance(meta, dict) else json.loads(meta or '{}')
    return bool(meta.get('list_unsubscribe') or meta.get('list_id') or mail_senders.automated(meta)
                or any(mail_senders.bulk(a) or mail_senders.RELAY.search(a) for _, a in graph.addresses(meta.get('from'))))
