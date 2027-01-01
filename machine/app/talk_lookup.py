"""Talk's one lookup (`look_up`): what they ask about, in their to-dos first and then in meetings, people and messages at the
same time, so a question on the phone isn't a row of silences. It answers as soon as there is enough. A mixin of
assistant.App through TalkApp; it reads through the same tools as the separate lookups (TalkApp.talk_machine_tool)."""
import json
import re
import threading
import time

from machine import talk_live, todo_states
from machine.cards import todo_state
from machine.config import LOG
from machine.text import clamp

PLACES = {'meetings': 'meeting', 'people': 'anything', 'messages': 'message'}   # by the kind `search` has for each
TOPICS = 3
ENOUGH = .4    # seconds the other places still get once a to-do has all the words
WAIT = 1.5     # seconds until what is there goes back
LONGEST = 5    # and when nothing is there yet


class TalkLookup:
    def talk_look_up(self, args):
        """{'found': [{'about', 'todos', 'meetings', 'people', 'messages'}]}, with `open` (the to-do the question is about) and
        `not_looked` (places that hadn't answered)."""
        given = args.get('about')
        topics = list(dict.fromkeys(x for x in (' '.join(str(t or '').split())[:200] for t in (given if isinstance(given, list) else [given])) if x))[:TOPICS]
        if not topics:
            return {'error': 'Say what to look for.'}
        todos = self.look_todos(topics)
        found, came = {}, threading.Condition()

        def look(topic, place):
            try:
                rows = self.look_in(topic, place)
            except Exception as error:  # noqa: BLE001 - one place that fails never takes the others along
                LOG.warning('talk look up place=%s error=%s', place, type(error).__name__)
                rows = None
            with came:
                found[topic, place] = rows
                came.notify_all()
        jobs = [(topic, place) for topic in topics for place in PLACES]
        for job in jobs:
            threading.Thread(target=look, args=job, name='talk-look-up', daemon=True).start()
        began = time.monotonic()
        enough = ENOUGH if all(todos[t] and todos[t][0]['whole'] for t in topics) else WAIT
        with came:
            while len(found) < len(jobs):
                left = began + (enough if any(todos.values()) or any(found.values()) else LONGEST) - time.monotonic()
                if left <= 0:
                    break
                came.wait(left)
            got = dict(found)
        out = []
        for topic in topics:
            mine = todos[topic]
            held = {'event:%d' % i for r in mine for i in r['events']}
            row = {'about': topic, 'todos': [{k: r[k] for k in ('id', 'title', 'state', 'text') if r[k]} for r in mine]}
            for place in PLACES:  # a to-do's own message says what the to-do says already
                row[place] = [r for r in got.get((topic, place)) or [] if r.get('id') not in held]
            out.append({k: v for k, v in row.items() if v})
        late = [f'{place} about "{topic}"' for topic, place in jobs if got.get((topic, place)) is None]
        opens = self.look_opens(topics, todos, got)
        return {'found': out, **({'open': opens} if opens else {}), **({'not_looked': late} if late else {}),
                **({} if any(len(r) > 1 for r in out) else {'searched': 'to-dos, meetings, people and messages for ' + ', '.join('"%s"' % t for t in topics), 'note': talk_live.NOTHING_NOTE})}

    def look_todos(self, topics):
        """{topic: its to-dos, the ones with most of its words first}: open ones by title and text, else closed ones by title."""
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute(
                "SELECT s.id,s.title,s.status,p.status preparation_status,s.handled_hint,s.outcome,s.body,s.next_action,s.event_ids FROM suggestions s "
                f"LEFT JOIN preparations p ON p.suggestion_id=s.id WHERE s.status NOT IN {todo_states.sql(todo_states.CLOSED)} ORDER BY s.created_at DESC LIMIT 500")]
            out = {}
            for topic in topics:
                words = look_words(topic)
                hits = [(sum(w in f"{r['title']} {r['body']}".lower() for w in words), r) for r in rows]
                most = max((n for n, _ in hits), default=0)
                out[topic] = [{'id': r['id'], 'title': clamp(r['title'], 200), 'state': todo_state(r, db), 'text': clamp(' '.join(str(r['body'] or '').split()), 500),
                               'events': json.loads(r['event_ids'] or '[]'), 'whole': n == len(words), 'closed': False} for n, r in hits if most and n == most and n * 2 >= len(words)][:3]
        for topic in topics:
            if not out[topic]:
                closed = self.talk_tool(None, 'find_todos', {'words': topic, 'state': ''}, ids=True)['todos']
                out[topic] = [{**r, 'text': '', 'events': [], 'whole': False, 'closed': True} for r in closed if r['state'] in talk_live.CLOSED
                              and all(w in r['title'].lower() for w in look_words(topic))][:2]
        return out

    def look_in(self, topic, place):
        """One place's rows, the first two with what they say, so they needn't be opened one by one."""
        rows = (self.talk_machine_tool('search', {'words': topic, 'kind': PLACES[place]}).get('found') or [])[:4]
        if place == 'people':
            return rows
        accounts = [a['id'] for a in self.config.get('accounts', [])]
        for row in rows[:2]:
            said = self.talk_record(row['id'], accounts)
            row.update({k: clamp(said[k], 400) if k == 'text' else said[k] for k in ('when', 'where', 'with', 'text') if said.get(k)})
        return rows

    @staticmethod
    def look_opens(topics, todos, got):
        """The open to-do a question is about: the only one with all its words. Just a name asks about them, not about a to-do they are in."""
        for topic in topics:
            whole = [r for r in todos[topic] if r['whole'] and not r['closed']]
            if len(whole) == 1 and (len(look_words(topic)) > 1 or got.get((topic, 'people')) == []):
                return whole[0]['id']
        return None

    def look_todo_of(self, rid):
        """The one open to-do that a message (event:…) is part of, or None."""
        with self.store.connect() as db:
            ids = [r['id'] for r in db.execute(f"SELECT id FROM suggestions WHERE status NOT IN {todo_states.sql(todo_states.CLOSED)} "
                                               "AND EXISTS(SELECT 1 FROM json_each(event_ids) WHERE value=?) LIMIT 2", (int(rid[6:]),))]
        return ids[0] if len(ids) == 1 else None


def look_words(topic):
    words = re.findall(r'\w+', topic.lower())
    return [w for w in words if len(w) > 1][:8] or words[:8]
