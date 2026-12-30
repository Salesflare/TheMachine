"""The owner's private matters for a preparation, the App's part (machine/learning/private_matters.py): a domain mixin of App."""
import logging

import model_service
from machine import feature_flags
from machine.learning import memory_use, private_matters

LOG = logging.getLogger('personal-assistant')
SECONDS = 20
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
