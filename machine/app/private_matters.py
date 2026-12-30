"""The owner's private matters for a preparation, the App's part (machine/learning/private_matters.py): a domain mixin of App."""
import logging

import model_service
import timeutil
from machine import feature_flags
from machine.learning import loop as learning_loop, memory_use, private_matters
from machine.private_life import reads_private
from machine.store import facts

LOG = logging.getLogger('personal-assistant')
SECONDS = 20
PRIVATE_KEPT = 'Kept as private, for the owner only: it comes up only where the matter is about it. Save it as nothing else, and put it in nothing for anyone else.'
PRIVATE_LEFT = 'Not kept: it is too private, or not plainly said. Save it as nothing else.'
ASKED = 200  # to-dos whose answer is remembered


class PrivateMattersApp:
    ACTIONS = {}

    def reads_private(self):
        return feature_flags.on(self.config, private_matters.FLAG)

    def private_reader(self, today, chats=False):
        """What reads their private matters along with a pass over their own messages (flag learn_private), or None."""
        return private_matters.Reader(self.store, today, chats) if self.reads_private() else None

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
        """What the owner said themselves of a private matter this Personal to-do is about, for the start of its preparation; '' for any other
        to-do, and whenever that isn't sure. Never raises. Its conversation is then kept out of every other run's memory search."""
        try:
            with self.store.connect() as db:
                if not private_matters.has(db) or self.lookup_area(db, suggestion_id) != 'personal':
                    return ''
                card = db.execute('SELECT title,body FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
                facts = private_matters.current(db)
            asked = (card['title'], card['body'], tuple((f['id'], f['text']) for f in facts))
            said = self.__dict__.setdefault('private_asked', {})
            if asked not in said:
                needed = private_matters.needed(facts, card, self.private_turn)
                while len(said) >= ASKED:
                    said.pop(next(iter(said)), None)
                said[asked] = [f['id'] for f in needed]
            picked = [f for f in facts if f['id'] in said[asked]]
            if not picked:
                return ''
            with self.store.connect() as db:
                private_matters.given(db, f'todo:{suggestion_id}')
        except Exception as error:  # noqa: BLE001 - not sure is no: the to-do is prepared without
            LOG.info('private matters not asked error=%s', type(error).__name__)
            return ''
        lines = ['- ' + private_matters.line(f) for f in picked]
        for f, line in zip(picked, lines):
            memory_use.note(private_matters.KIND, f['id'], line, 'asked', source='review', at=f['said'])
        return '\n'.join([private_matters.TODO_HEAD, *lines])
