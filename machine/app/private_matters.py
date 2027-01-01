"""The owner's private matters for a preparation, the App's part (machine/learning/private_matters.py): a domain mixin of App."""
import concurrent.futures
import json
import logging

import model_service
import timeutil
from machine import feature_flags
from machine.learning import loop as learning_loop, meal_needs, memory_use, private_matters
from machine.private_life import reads_private
from machine.store import facts
from machine.own_addresses import mail_primaries
from machine.store.review import own_message

LOG = logging.getLogger('personal-assistant')
SECONDS = 20
PRIVATE_KEPT = 'Kept as private, for the owner only: it comes up only where the matter is about it. Save it as nothing else, and put it in nothing for anyone else.'
PRIVATE_LEFT = 'Not kept: it is too private, or not plainly said. Save it as nothing else.'
ASKED = 200  # to-dos whose answer is remembered
EARLIER = 20  # messages before the one it is about: what a restaurant was told at the start of a thread counts


class PrivateMattersApp:
    ACTIONS = {}

    def reads_private(self):
        return feature_flags.on(self.config, private_matters.FLAG)

    def private_reader(self, today, chats=False, older=False):
        """What reads their private matters along with a pass over their own messages (flag learn_private), or None."""
        return private_matters.Reader(self.store, today, chats, older) if self.reads_private() else None

    def private_turn(self, prompt):
        stand_in = getattr(self, 'private_model', None)  # tests and the sandbox
        if stand_in:
            return stand_in(prompt)
        model, thinking = self.search_ask_model()
        return model_service.run(self.config, prompt, model, thinking, timeout=SECONDS, purpose='private_check')

    def private_told(self, args, note, words=None):
        """What a run saves as learned from the owner's own words to The Machine (a note on a to-do, or `words`, their own chat), before it is
        kept: (its answer when that settles it, else None; the args to save the ordinary way). The rule of private_matters.told (flag learn_private)."""
        if not self.reads_private() or args.get('kind') in ('voice', 'skill', 'contact') or not str(args.get('text') or '').strip():
            return None, args
        with self.store.connect() as db:
            row = None if words else db.execute("SELECT suggestion_id,feedback,created_at FROM decisions WHERE id=? AND source IN ('telegram','dashboard') AND feedback!=''", (str(note or ''),)).fetchone()
            behind = facts.replaced_facts(db, args.get('replaces'))
        if not words and not row or behind and str(note) in {str(f['decision_id']) for f in behind}:
            return None, args  # not their words, or old notes joined: those stay as they are
        message, at, sid = words or row['feedback'], timeutil.now() if words else row['created_at'], None if words else row['suggestion_id']
        try:
            found = private_matters.told(self.store, args['text'], args.get('quote') or '', message, at, self.private_turn)
        except Exception as error:  # noqa: BLE001 - not sure: only what nothing speaks for is kept the ordinary way
            LOG.info('private matter not asked error=%s', type(error).__name__)
            sure = args.get('private') is False and not reads_private(f"{args['text']} {args.get('quote') or ''}")
            return (None, args) if sure else ({'saved': False, 'later': True, 'note': 'Not saved now: whether it is private could not be checked. Try once more later.'}, args)
        if not found:
            return None, args
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            learning_loop.ensure(db)
            if sid:
                private_matters.given(db, f'todo:{sid}')
            kept = None if found['why'] else private_matters.keep_told(db, found['item'], (str(note), sid), [f['id'] for f in behind])
        LOG.info('private matter told kept=%s why=%s rest=%s', bool(kept), found['why'] or '-', bool(found['rest']))
        done = {'id': kept, 'private': True, 'note': PRIVATE_KEPT} if kept else {'saved': False, 'note': PRIVATE_LEFT}
        if found['rest']:  # what else they asked, without the private reason
            return None, {**args, 'text': found['rest'][0], 'quote': found['rest'][1], 'replaces': None if kept else args.get('replaces'), 'private': None, '_private': done}
        return done, args

    def private_lines(self, suggestion_id):
        """What the start of a to-do's preparation gets of what the owner said themselves: a private matter a Personal one is about, and what they
        can't eat where food is arranged for them, at work too (machine/learning/meal_needs.py). '' for any other, and whenever that isn't sure.
        Never raises. Its conversation is then kept out of every other run's memory search."""
        try:
            with self.store.connect() as db:
                own = private_matters.has(db)
                if not own and not self.reads_private():
                    return ''
                area = self.lookup_area(db, suggestion_id)
                card = db.execute('SELECT title,body,event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            with concurrent.futures.ThreadPoolExecutor(1) as beside:
                meal = beside.submit(self.meal_lines, area, card['title'], card['body'], json.loads(card['event_ids'] or '[]'))
                about = self.about_lines(card) if own and area == 'personal' else ''
                found = '\n\n'.join(filter(None, (about, meal.result())))
            if found:
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    learning_loop.ensure(db)
                    private_matters.given(db, f'todo:{suggestion_id}')
            return found
        except Exception as error:  # noqa: BLE001 - not sure is no: the to-do is prepared without
            LOG.info('private matters not asked error=%s', type(error).__name__)
            return ''

    def private_once(self, asked, ask):
        """ask()'s answer, asked once as long as `asked` is the same."""
        said = self.__dict__.setdefault('private_asked', {})
        if asked not in said:
            answer = ask()
            while len(said) >= ASKED:
                said.pop(next(iter(said)), None)
            said[asked] = answer
        return said[asked]

    def about_lines(self, card):
        """The private matters a Personal to-do is about (private_matters.needed)."""
        with self.store.connect() as db:
            rows = private_matters.current(db)
        asked = ('about', card['title'], card['body'], tuple((f['id'], f['text']) for f in rows))
        picked = self.private_once(asked, lambda: private_matters.needed(rows, card, self.private_turn))
        lines = ['- ' + private_matters.line(f) for f in picked]
        for f, line in zip(picked, lines):
            memory_use.note(private_matters.KIND, f['id'], line, 'asked', source='review', at=f['said'])
        return '\n'.join([private_matters.TODO_HEAD, *lines]) if lines else ''

    def meal_lines(self, area, title, body, event_ids, reply=False):
        """What has to go along where food is arranged for the owner; '' for nothing, or when it isn't sure. Never raises. reply: they answer that message, without a to-do."""
        try:
            on = self.reads_private()
            if not on and (reply or area != 'personal'):  # Work, and a reply, only with the flag
                return ''
            with self.store.connect() as db:
                rows = meal_needs.known(db, on)
            if not rows:
                return ''
            conversation = self.meal_conversation(event_ids)
            asked = ('meal', area, title, body, tuple(conversation), tuple((f['id'], f['text']) for f in rows))
            found = self.private_once(asked, lambda: meal_needs.needs(rows, title, body, conversation, self.private_turn, work=area != 'personal' and not reply))
        except Exception as error:  # noqa: BLE001 - not sure is no
            LOG.info('what they eat not asked error=%s', type(error).__name__)
            return ''
        for _, words, f in (x for x in found if x[1]):
            memory_use.note(private_matters.KIND, f['id'], words, 'asked', source='review', at=f['said'])
        return meal_needs.text(found)

    def meal_conversation(self, event_ids):
        """[(who, text)], oldest first: the newest of these messages, up to EARLIER before it and four after."""
        with self.store.connect() as db:
            own = [r['id'] for r in db.execute('SELECT id FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id DESC LIMIT 3', (json.dumps(event_ids),))]
        if not own:
            return []
        around = self.store.message_context(None, event=own[0]) or {}
        ids = lambda views: [m['event_id'] for m in views or ()]
        before = ids(around.get('before'))
        if before and around.get('earlier'):  # the view shows a chat's last day: one page further back too
            before = [*ids((self.store.message_context(None, event=own[0], before=before[0]) or {}).get('before')), *before]
        wanted = {*own, *before[-EARLIER:], *ids(around.get('after'))[:4]}
        primary = mail_primaries(self.config.get('accounts', []))
        with self.store.connect() as db:
            rows = [(dict(r), json.loads(r['metadata'] or '{}')) for r in db.execute(
                'SELECT kind,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at,id', (json.dumps(sorted(wanted)),))]
        return [('The owner' if own_message({'kind': r['kind'], 'metadata': m}, self.store.owner_user_ids, primary) else str(m.get('from') or m.get('sender_name') or 'Them'), r['body'] or '')
                for r, m in rows]
