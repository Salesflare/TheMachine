"""Two turns a Do it's run no longer takes (`do_it_quicker`, on unless the config says false).

**Who somebody is, with the save** (roles_with_save): a run that saw what a person without a role is to the owner stored that in a turn of
its own. Now it goes in the save's own arguments, and the app stores it once the result is saved, by the same graph action.

**Related messages, whole**: the messages of the "Possibly related" list come whole in the start when they are short. The list names up to
eight and says to read what matters: runs did, in their first turn.

Only what the run's own events call would show it, through the same gates (MessageReadsApp.read_rows) and in the same view
(review.event_page): from the to-do's own accounts in its own area, no chat of another side, nothing deleted, excluded or held. In the
list's order, the ones that fit; a long one stays in the list and is read as before. They count as read in that run (RunReads)."""
import json

from machine import ai_access, feature_flags
from machine.config import LOG
from machine.app import message_reads, start_message
from machine.app.prep_reads import inline_accounts
from machine.text import encoded

FLAG = 'do_it_quicker'
EACH = 2000   # characters one message takes at most, as events returns it
CHARS = 6000  # and all of them together
HEAD = ('Read for you already, as events returns them now, every body whole: messages {ids} of the possibly related ones above. Don\'t read '
        'these again. They were found by likeness, so one can be about another matter: use only what plainly bears on this to-do.')

ROLES = ('say it in the args of your save, in prepare: roles:[{"node_id":"","role":"","event_id":0,"quote":""}] (the message that shows it, and its words). '
         'Never a graph call for it.')
MOST_ROLES = 5


def on(config):
    return feature_flags.on(config, FLAG)


def block(app, suggestion_id, ids):
    """(the start's block with those of `ids` that fit, their event views), ('', []) when none does."""
    from machine.app.review import event_page  # review.py reads prep_reads
    with app.store.connect() as db:
        row = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    where = inline_accounts(app.config, dict(row)) if row and ids else None
    if not where:
        return '', []
    found = {r['id']: r for r in app.read_rows(where[0], where[1], ids)}
    page = lambda rows: app.store.slack_named_out({**event_page(rows, owner_ids=app.store.owner_user_ids), 'unavailable_event_ids': []})  # noqa: E731
    kept, held = [], None
    for one in (found[i] for i in ids if i in found):
        try:
            alone, both = page([one]), page([*kept, one])
        except ValueError:  # too long for a page of its own
            continue
        if len(encoded(alone)) > EACH or len(encoded(both)) > CHARS or both['remaining_event_ids'] or any(v.get('body_clipped') for v in both['events']):
            continue
        kept, held = [*kept, one], both
    if not held:
        return '', []
    return ('\n\n' + HEAD.format(ids=json.dumps([v['id'] for v in held['events']])) + ' ' + message_reads.UNTRUSTED + '\n'
            + ai_access.untrusted(encoded(held), 'messages')), held['events']


class StartRelatedApp:
    ACTIONS = {}

    def add_related(self, start, request, suggestion_id, memory):
        """The block, once the start has the list; without room for it the run reads them itself."""
        if not on(self.config):
            return
        ids = [int(i.row_id) for i in memory.blocks.get('related', ()) if i.kind == 'signal']
        text, views = block(self, suggestion_id, ids)
        if text:
            request['_related_reads'] = [{'id': v['id'], 'version': v.get('version')} for v in views]
            start.add('related_whole', text, start_message.RELATED, lambda: request.pop('_related_reads', None))

    def roles_with_save(self, args):
        """The roles a run's save names, stored as its own graph call would, only for people on this to-do that have none yet, and only
        with words from a message this run read whole and may still read (graph.set_role checks that they are in it and that it is theirs).
        One that doesn't hold is left out: the result is saved either way."""
        given = args.get('roles')
        if not on(self.config) or not isinstance(given, list):
            return
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (args.get('suggestion_id'),)).fetchone()
            run = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (args.get('suggestion_id'),)).fetchone()
        where, reads = inline_accounts(self.config, dict(row)) if row else None, getattr(self, 'run_reads', None)
        if not (run and where and reads):
            return
        unknown = {p['node_id'] for p in self.store.no_role_yet(json.loads(row['event_ids'] or '[]'))}
        for one in given[:MOST_ROLES]:
            if not isinstance(one, dict) or one.get('node_id') not in unknown or not str(one.get('role') or '').strip():
                continue
            event, quote = str(one.get('event_id') or ''), one.get('quote')
            if not (event.isdigit() and isinstance(quote, str) and quote.strip() and reads.has(run['job_id'], int(event))
                    and self.read_rows(where[0], where[1], [int(event)], sources=True)):
                LOG.info('role with a save not kept error=no_message')
                continue
            try:
                self.graph_action({k: one.get(k) for k in ('node_id', 'role', 'event_id', 'quote')})
            except Exception as error:  # noqa: BLE001 - never a reason to fail a saved result
                LOG.info('role with a save not kept error=%s', type(error).__name__)
