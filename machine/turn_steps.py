"""What The Machine does right now for an answer somebody waits for, in their words: "Checking your to-dos", "Reading 12 messages".
Whoever wants to show it says so for its thread (showing); the code that does the work says each step (step), and says it to nobody
when nobody asked. Kept nowhere. A name in a step is one the owner wrote themselves (named)."""
import contextlib
import threading

import i18n

LAYER = 0
NAME_CHARS = 40
_HERE = threading.local()
# What each tool of a turn (machine/owner_tools.py) does, and the robot's pose with it (dashboard/todos-at-work.js)
TOOLS = {
    'list_todos': ('Checking your to-dos', 'read'), 'get_todo': ('Checking the to-do', 'read'), 'why_not': ('Checking why no to-do came', 'read'),
    'list_events': ('Reading your calendar', 'read'), 'list_promises': ('Checking your promises', 'read'),
    'search_graph': ('Looking up people and projects', 'read'), 'get_graph_record': ('Looking up people and projects', 'read'),
    'search_messages': ('Searching your messages', 'read'), 'read_thread': ('Reading the messages', 'read'),
    'list_purchases': ('Looking through your purchases', 'read'), 'get_purchase': ('Looking through your purchases', 'read'),
    'search_notes': ('Searching your notes', 'read'), 'get_note': ('Reading a note', 'read'),
    'list_routines': ('Checking your routines', 'read'), 'get_spoken_brief': ('Reading your brief', 'read'), 'get_team_brief': ('Reading the team brief', 'read'),
    'look_in_file': ('Looking through the files', 'read'), 'look_in_chat': ('Looking back in this chat', 'read'),
    'list_connections': ('Checking your connections', 'read'),
    'create_todo': ('Adding a to-do', 'type'), 'create_draft': ('Writing the draft', 'type'), 'ask_for_changes': ('Changing the draft', 'type'),
    **dict.fromkeys(('mark_done', 'snooze_todo', 'dismiss_todo', 'rename_todo', 'move_todo', 'add_todo_context', 'answer_todo_question'), ('Changing the to-do', 'type'))}
OTHER = ('Working on it', 'think')
# Talk's own tools (machine/talk_live.py), which its page runs: the words of each go along when a conversation starts (talk)
TALK = {
    'look': ('Thinking…', 'think'), 'after': ('Going through the results', 'think'), 'other': OTHER,
    'find_todos': TOOLS['list_todos'], 'list_todos': TOOLS['list_todos'], 'todo_details': TOOLS['get_todo'], 'open_todo': TOOLS['get_todo'],
    'search': TOOLS['search_graph'], 'open_record': TOOLS['search_graph'], 'filter_messages': TOOLS['search_messages'], 'read_around': TOOLS['read_thread'],
    'calendar': TOOLS['list_events'], 'promises': TOOLS['list_promises'], 'recall': ('Looking back at what you said before', 'read'), 'routines': TOOLS['list_routines'],
    'machine_status': TOOLS['list_connections'], 'create_todo': TOOLS['create_todo'], 'todo_action': TOOLS['mark_done'], 'undo_last_action': TOOLS['mark_done']}
# How many of what a round of tools came back with, by the list it is in
FOUND = {'todos': '{} to-dos', 'events': '{} events', 'promises': '{} promises', 'messages': '{} messages', 'notes': '{} notes'}


@contextlib.contextmanager
def showing(show):
    """On this thread each step goes to show(words, look), within the with. None: to nobody."""
    before, _HERE.show = shown(), show
    try:
        yield
    finally:
        _HERE.show = before


def shown():
    return getattr(_HERE, 'show', None)


def step(words, look='read'):
    """words: as the owner reads them (i18n.t)."""
    if show := shown():
        show(words, look)


def named(name, *said):
    """The name, when one of these texts of the owner's has it; else ''."""
    name = ' '.join(name.split()) if isinstance(name, str) else ''
    return name if name and len(name) <= NAME_CHARS and any(name.casefold() in ' '.join(str(s).split()).casefold() for s in said) else ''


def tool(name, args, said):
    """The step of one tool call. said: the owner's own message."""
    asked = named((args if isinstance(args, dict) else {}).get('query'), said)
    if asked and name == 'search_graph':
        return step(i18n.t('Looking up {}', asked))
    words, look = TOOLS.get(name, OTHER)
    step(i18n.t(words), look)


def talk():
    """For Talk's page (dashboard/todos-talk-step.js): {tool: [words, look]}, and the two lines with a name in them."""
    return {**{name: [i18n.t(words), look] for name, (words, look) in TALK.items()}, 'named': i18n.t('Looking up {}'), 'named_in': i18n.t('Looking up {} in your messages')}


def going_through(results):
    """The turn that reads what the tools gave: how much of what, as far as that is countable."""
    counts = [i18n.t(words, len(r[key])) for r in results if isinstance(r, dict) for key, words in FOUND.items() if isinstance(r.get(key), list) and r[key]]
    if counts:
        step(i18n.t('Going through what I found: {}', ' · '.join(dict.fromkeys(counts))), 'think')
    else:
        step(i18n.t('Going through the results'), 'think')


class Beside:
    """Calls that run at once: the line is the step of the first one that still runs."""

    def __init__(self, count):
        self.show, self.lines, self.lock = shown(), [None] * count, threading.Lock()

    @contextlib.contextmanager
    def one(self, n):
        if not self.show:
            yield
            return
        try:
            with showing(lambda *line: self.put(n, line)):
                yield
        finally:
            self.put(n, None)

    def put(self, n, line):
        with self.lock:
            self.lines[n] = line
            if now := next((x for x in self.lines if x), None):
                self.show(*now)
