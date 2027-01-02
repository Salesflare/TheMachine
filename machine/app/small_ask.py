"""One question to the small model for work nobody asked for, paid from its purse (machine/store/findings.py)."""
import model_service
from machine import model_reply
from machine.admin import cost
from machine.config import LOG
from machine.store import findings

TURN_SECONDS = 180
TOKENS_OUT = 4000  # of one answer, thinking included: what is held for it in the purse before a call


def ask(app, text, parse, name, stand_in=None):
    """parse of the small model's answer, None when it can't be read twice or no model may be asked. What it took leaves the purse.
    name: whose question, for the log. stand_in: tests and evals, (prompt, usage) -> reply."""
    way = None if stand_in else cost.reader(app.config, getattr(app, 'model_usage', None))
    if not stand_in and not way:
        return None  # a key of theirs whose small model we don't know the price of
    used, model = [], (way or ('',))[0] or ''
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        held = findings.reserve(db, app.config, len(text) // 3, TOKENS_OUT, model)
    if held is None:
        LOG.info('%s: the purse is empty', name)
        return None
    try:
        return model_reply.ask(lambda t: stand_in(t, used) if stand_in else model_service.run(app.config, t, *way, timeout=TURN_SECONDS, usage=used, purpose='proactive'), text, parse)
    except model_reply.Unreadable:
        LOG.info('%s: an answer could not be read', name)
        return None
    finally:
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for u in used or [{}]:
                findings.spend(db, app.config, int(u.get('input') or 0) + int(u.get('cached') or 0), int(u.get('output') or 0), u.get('model') or model, held=held)
                held = 0.0
