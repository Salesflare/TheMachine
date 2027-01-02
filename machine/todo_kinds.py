"""To-do kinds: to-dos a routine template or a feature makes that behave unlike an ordinary to-do (the owner picks per
item on the to-do, it is only for reading, it never buzzes). The core paths ask here instead of naming each kind's
module: delivery (quiet), the to-do's card and its choices (close_only), the owner's decision (refused), the view
(view, reads) and the area digest (reading).

A kind's own module holds its code and table; KINDS names it by module, imported on first use (a kind's module may
import machine.cards, which asks here). Each trait keeps what its path did before the registry, one kind at a time:
where two kinds differ, the trait says so."""
import importlib
import sqlite3

import i18n
from machine.owner_error import OwnerError

LAYER = 0  # the to-do kinds the core paths ask about; their modules load on first use


class TodoKind:
    """One kind of to-do.
    key: its part of the to-do's view (suggestion_result's extra[key]) and of card_reads' read-ahead.
    module: the module that owns it; test, view: its functions there. test(db, suggestion_id) -> is it one; view(db,
      suggestion_id, metas[, read]) -> what the to-do shows of it, or None. metas: no when its view takes no evidence.
    table: its items, one or more rows per to-do (suggestion_id).
    quiet: never buzzes: no ping, push or waiting email; it waits in the list and the morning summary (deliver.py).
    reading: something to read or sort, not to do: an area's digest leaves it out (notifications.to_read).
    close_only: its Telegram card offers only Mark done, Snooze and Not needed: its picks are on the to-do (cards.py).
    refused: the line shown for Do it, Answer or Try again, which it has none of (card_actions.py), or None.
    hands_off: only its own module's code writes it, and no agent ever works on it: no preparation, chat run, handoff, draft,
      new words or evidence, whoever asks (hands_off()). Its module has moved(db, suggestion_id, to), called in the move's own
      transaction before its status changes, and restored(db), called when a backup or another computer's data was put here.
    chat: its chat runs like any to-do's (a message, and Try again on that run): the owner can ask there for what the
      picks don't do, like canceling on the merchant's site. As in any chat, asking is their OK for what they asked, and
      anything beyond it waits for their confirm (PREPARATION.md). Do it stays
      refused: on its own it says nothing about which item or what to do.
    reads: SQL reading its items for a list of to-dos at once (json_each of their ids), and read_as: the keyword its
      view takes them by; read_dict: each row as a dict (else the row).
    keyed: its to-dos are known by their own key (dedupe_key starts with its module's TODO_KEY), not by a row in table.
    notes: a function (db, cards) that adds what only the owner's own dashboard shows on them.
    by_line: its to-do shows a line for each step, not their texts: a step goes out only from where the owner read all of it. Its module has
      saw(db, suggestion_id, revision, shown), which notes that (saw())."""

    def __init__(self, key, module, *, test=None, view='view', metas=True, table=None, quiet=False, reading=False,
                 close_only=False, refused=None, hands_off=False, chat=False, reads=None, read_as=None, read_dict=False,
                 keyed=False, notes=None, by_line=False):
        self.key, self.module, self.test_name, self.view_name, self.metas = key, module, test, view, metas
        self.table, self.quiet, self.reading, self.close_only, self.refused = table, quiet, reading, close_only, refused
        self.hands_off, self.chat = hands_off, chat
        self.reads, self.read_as, self.read_dict, self.keyed, self.notes, self.by_line = reads, read_as, read_dict, keyed, notes, by_line

    def code(self):
        return importlib.import_module(self.module)

    def test(self, db, suggestion_id):
        return bool(self.test_name) and getattr(self.code(), self.test_name)(db, suggestion_id)

    def view(self, db, suggestion_id, metas, pre=None):
        """What the to-do shows of this kind, or None. pre: card_reads' read-ahead for a list of to-dos."""
        if pre and suggestion_id not in pre.get('of_kind', {}).get(self.key, (suggestion_id,)):
            return None  # read for the whole list: not one of these
        read = pre.get(self.key) if pre and self.read_as else None
        args = (db, suggestion_id, metas) if self.metas else (db, suggestion_id)
        return getattr(self.code(), self.view_name)(*args, **({self.read_as: read.get(suggestion_id, {})} if read is not None else {}))


# In the order the core paths asked before: the owner's decision checked cleanup, then Subscriptions, then the digest.
KINDS = (
    # A routine template's cleanup (machine/routines/mail_cleanup.py: newsletters, spam): Keep or Unsubscribe, Spam or Not spam, per item
    TodoKind('cleanup', 'machine.routines.mail_cleanup', test='is_cleanup', table='mail_cleanup_items', quiet=True, reading=True, close_only=True,
             refused=lambda: i18n.t('Pick for each one on the to-do, then confirm.'),
             reads='SELECT * FROM mail_cleanup_items WHERE suggestion_id IN (SELECT value FROM json_each(?))', read_as='have', read_dict=True),
    # Subscriptions and trials (machine/routines/subscriptions.py): Keep or Cancel per subscription. Cancel only drafts; the owner sends it.
    # Keep and Cancel live on the dashboard's rows, so its Telegram card has only Mark done, Snooze and Not needed. Unlike
    # the other two, an area's digest keeps it (reading no): a trial about to charge needs the owner. Its chat works: a
    # plan to drop or a cancel the merchant only takes on their site is asked for there, as in any to-do's chat.
    TodoKind('subs', 'machine.routines.subscriptions', test='is_subs', table='subs_items', quiet=True, close_only=True, chat=True,
             refused=lambda: i18n.t('Pick Keep or Cancel it for each one on the to-do.')),
    # The Daily digest (machine/routines/reading_digest.py): why each one matters, More or Less like this. Reading, never urgent.
    TodoKind('digest', 'machine.routines.reading_digest', test='is_digest', table='digest_items', quiet=True, reading=True, close_only=True,
             refused=lambda: i18n.t('A digest is only for reading.'),
             reads='SELECT suggestion_id,item,feedback FROM digest_items WHERE suggestion_id IN (SELECT value FROM json_each(?))', read_as='rows'),
    # Birthdays' import from Facebook (machine/routines/birthdays_facebook.py): Import, the preview, Save. Only its view is its own.
    TodoKind('facebook_birthdays', 'machine.routines.birthdays_facebook', metas=False, table='facebook_birthdays'),
    # Second-hand finds (machine/routines/secondhand.py): new listings, each with its verdict, photo and link, or a search a site stopped.
    # It buzzes like any to-do (a good listing goes fast); the listings open on the site, so no Do it.
    TodoKind('secondhand', 'machine.routines.secondhand', test='is_secondhand', table='secondhand_todos', close_only=True,
             refused=lambda: i18n.t('Open it on the site from the to-do. The Machine never contacts a seller or buys.')),
    # Reorders: Do it on the dashboard only (reorder_checkout), so the owner reviews and pays at the store.
    TodoKind('reorder', 'machine.routines.reorder', test='is_reorder', metas=False, table='reorder_todos', quiet=True, close_only=True,
             refused=lambda: i18n.t('Open it at the store from the to-do.')),
    # A goal proposal (machine/routines/goals.py): Yes, Edit or Not a goal, then how important and what success looks like, on the to-do.
    # Quiet: it waits in the list. It closes by itself once the goal is answered (machine.app.goals.goal_action).
    TodoKind('goal', 'machine.routines.goals', test='is_goal', view='todo_view', metas=False, table='goals', quiet=True, close_only=True, keyed=True,
             refused=lambda: i18n.t('Answer it on the to-do.')),
    # An experiment on a goal (machine/experiments/ledger.py): what would change and how it is judged, read live, and the
    # one button that starts exactly that. No agent works on it: what it says comes from a model.
    TodoKind('experiment', 'machine.experiments.ledger', test='is_experiment', view='todo_view', metas=False, table='experiments', close_only=True,
             hands_off=True, keyed=True, refused=lambda: i18n.t('Start it or set it aside on the to-do.')),
    # Everything one change touches (machine/store/matters.py): a line per thing, each with its own step and approval on the
    # dashboard. Its Telegram card has no step buttons: one button there can't say which line it approves.
    TodoKind('matter', 'machine.store.matters', test='is_matter', metas=False, table='finding_parts', close_only=True,
             reads=('SELECT f.suggestion_id,p.id AS item,p.n,p.text,p.sure,p.state,p.at,p.ref FROM findings f CROSS JOIN finding_parts p ON p.finding_id=f.id '
                    'WHERE f.suggestion_id IN (SELECT value FROM json_each(?)) ORDER BY p.n'), read_as='rows', read_dict=True, notes='annotate', by_line=True),
    # Work that comes back, prepared (machine/routines/takeover_offer.py): an ordinary to-do with one line under its piece, to have it ready each time.
    TodoKind('takeover', 'machine.routines.takeover_offer', view='line', metas=False, table='work_kind_items', read_as='read',
             reads="SELECT t.value AS suggestion_id,'kind' AS item,i.kind_id FROM json_each(?) t CROSS JOIN work_kind_items i ON i.ref>='d:'||t.value||':' AND i.ref<'d:'||t.value||';'"),
    # It paused itself, as it wasn't used: go on, change it or stop (machine/routines/takeover_follow.py).
    TodoKind('takeover_ask', 'machine.routines.takeover_offer', test='is_ask', view='ask_view', metas=False, table='work_kinds', quiet=True, close_only=True,
             hands_off=True, keyed=True, refused=lambda: i18n.t('Answer it on the to-do.')),
    # A Notion heads-up (machine/todos/notion_heads_up.py): a page the owner asked to have changed was changed. Quiet, never a buzz.
    TodoKind('notion_heads_up', 'machine.todos.notion_heads_up', test='is_heads_up', table='events', quiet=True),
)


def quiet(db, suggestion_id):
    """Is it a to-do of a kind that never buzzes?"""
    return any(k.test(db, suggestion_id) for k in KINDS if k.quiet)


CHAT = ('other', 'retry')  # the owner's message in the to-do's chat, and Try again on the run it started


def refused(db, suggestion_id, choice='accept'):
    """The line for Do it, Answer or Try again (choice) on a to-do of a kind that has none, or None."""
    for k in KINDS:
        if k.refused and not (k.chat and choice in CHAT) and k.test(db, suggestion_id):
            return k.refused()
    return None


def hands_off(db, *suggestion_ids):
    """Raises when one of these to-dos is only its own module's to write or work on. Asked where a run, a handoff or a
    write of a to-do's words, evidence or steps comes in, so no way in is left out."""
    for k in KINDS:
        if k.hands_off and any(sid and k.test(db, sid) for sid in suggestion_ids):
            raise OwnerError(k.refused())


def own_key(dedupe_key):
    """Raises when a new to-do would pass for one of those: their keys are only their own module's to give."""
    for k in KINDS:
        if k.hands_off and str(dedupe_key).startswith(k.code().TODO_KEY):
            raise OwnerError(k.refused())


NAMES_A_TODO = ('suggestion_id', 'card_id', 'todo_id', 'id', 'suggestion', 'todo')  # an agent's call says which to-do it is for


def named(args):
    """The ids of the to-dos a call may name (App.action asks hands_off about them)."""
    return [args[k] for k in NAMES_A_TODO if isinstance(args.get(k), str)] if isinstance(args, dict) else []


def moving(db, suggestion_id, to):
    """A to-do is about to change its status (todo_moves.transition): its own module may refuse, or follow in the same
    transaction."""
    for k in KINDS:
        if k.hands_off and k.test(db, suggestion_id):
            k.code().moved(db, suggestion_id, to)


def by_line(db, suggestion_id):
    """Does its to-do show only a line for each step? Then nothing of it may go out from its chat."""
    return any(k.test(db, suggestion_id) for k in KINDS if k.by_line)


def saw(db, suggestion_id, revision, shown):
    """The owner's own screen showed a step of it: shown is all it showed."""
    for k in KINDS:
        if k.by_line and k.test(db, suggestion_id):
            k.code().saw(db, suggestion_id, revision, shown)


def restored(db):
    """A backup or another computer's data was put in place (machine/export/hold.py)."""
    for k in KINDS:
        if k.hands_off:
            k.code().restored(db)


def close_only(view):
    """Does this to-do's view (suggestion_result) hold a kind whose picks are on the to-do?"""
    return any(view.get(k.key) for k in KINDS if k.close_only)


def views(db, suggestion_id, metas, pre=None):
    """{key: what the to-do shows} of the kinds it is, for suggestion_result's extra."""
    out = {}
    for k in KINDS:
        shown = k.view(db, suggestion_id, metas, pre)
        if shown:
            out[k.key] = shown
    return out


def annotate(db, cards):
    """What only the owner's own dashboard shows on its to-dos, by the kinds that have such."""
    for k in KINDS:
        if k.notes:
            getattr(k.code(), k.notes)(db, cards)


def reads(db, ids):
    """card_reads' read-ahead: {key: {suggestion_id: {item: row}}} for the kinds that read their items for a list of
    to-dos (ids: their JSON list), and 'of_kind': {key: the to-dos of the list that are one} for the others, so only
    those ask their module. A kind whose table isn't there yet is left out: each to-do looks as before."""
    pre, of_kind, keys = {}, {}, None
    for k in KINDS:
        if not k.reads:
            try:
                if k.keyed:
                    start = k.code().TODO_KEY
                    if keys is None:  # once for every keyed kind
                        keys = [(r[0], str(r[1] or '')) for r in db.execute('SELECT id,dedupe_key FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (ids,))]
                    of_kind[k.key] = {i for i, key in keys if key.startswith(start)}
                elif k.table != 'events':
                    of_kind[k.key] = {r[0] for r in db.execute(f'SELECT DISTINCT suggestion_id FROM {k.table} WHERE suggestion_id IN (SELECT value FROM json_each(?))', (ids,))}
            except sqlite3.OperationalError:
                pass
            continue
        try:
            found = {}
            for r in db.execute(k.reads, (ids,)):
                found.setdefault(r['suggestion_id'], {})[r['item']] = dict(r) if k.read_dict else r
            pre[k.key] = found
        except sqlite3.OperationalError:
            pass
    if of_kind:
        pre['of_kind'] = of_kind
    return pre


def reading_ids(db):
    """The ids of the to-dos of a kind that is something to read or sort, not to do."""
    ids = set()
    for k in KINDS:
        if k.reading:
            try:
                ids |= {r[0] for r in db.execute(f'SELECT DISTINCT suggestion_id FROM {k.table}')}
            except sqlite3.OperationalError:  # a database before that table
                pass
    return ids
