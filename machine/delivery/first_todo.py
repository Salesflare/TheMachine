"""The very first to-do, when the first look found none: it can wait, so it would come without a word (notify.calm_reason),
hours after someone who got nothing closed the page. That one gets a notification of its own, without a sound, once per
Machine. It follows the owner's settings for New to-dos, their hours and days off, like any other."""
from machine.store.first_look import FIRST_TODO_TOLD


def why(db, row):
    """'first' when this new to-do is the Machine's very first and came after a first look that found none, else ''."""
    if not row.get('_first'):
        return ''
    marks = dict(db.execute("SELECT name,at FROM milestones WHERE name IN ('first_dig_done','first_card_shown',?)", (FIRST_TODO_TOLD,)).fetchall())
    ended, at = marks.get('first_dig_done'), str(row.get('created_at') or '')
    if FIRST_TODO_TOLD in marks or not ended or at <= ended or marks.get('first_card_shown', at) < at:
        return ''
    return '' if db.execute('SELECT 1 FROM suggestions WHERE created_at<? LIMIT 1', (at,)).fetchone() else 'first'
