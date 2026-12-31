"""Which conversations and to-dos hold one of the owner's private matters (machine/learning/private_matters.py), for the many places that
leave their words out. Small, so the store and the routines can read it."""
import sqlite3

import timeutil
from machine.learning import loop as learning_loop

GIVEN = 'private_given:'  # learning_state: GIVEN + a talk's id or a to-do's, whose conversation got one


def given(db, conversation):
    """A conversation got one (GIVEN): 'talk:<id>' or 'todo:<id>'."""
    learning_loop.state_set(db, GIVEN + conversation, timeutil.now())


def apart(db):
    """The to-dos whose preparation got one, or where the owner told one: their drafts and notes are no example for another to-do and teach nothing."""
    try:
        return {r[0][len(GIVEN + 'todo:'):] for r in db.execute('SELECT key FROM learning_state WHERE key GLOB ?', (GIVEN + 'todo:*',))}
    except sqlite3.OperationalError:  # no such table: nothing was given
        return set()
