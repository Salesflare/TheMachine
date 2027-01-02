"""What The Machine does right now for an answer somebody waits for, in their words: "Checking your to-dos", "Reading 12 messages".
Whoever wants to show it says so for its thread (showing); the code that does the work says each step (step), and says it to nobody
when nobody asked. Kept nowhere. A name in a step is one the owner wrote themselves (named)."""
import collections
import contextlib
import random
import threading

import i18n
from machine import jokes, locale_prefs

LAYER = 0
NAME_CHARS = 40
_HERE = threading.local()
# What each tool of a turn (machine/owner_tools.py) does, and the robot's look with it: read, type, think, or search (goes through many things for
# one) and compare (has several results in front of him), which only the robot who looks at things shows as such (dashboard/robot-eyes.js)
TOOLS = {
    'list_todos': ('Checking your to-dos', 'read'), 'get_todo': ('Checking the to-do', 'read'), 'why_not': ('Checking why no to-do came', 'read'),
    'list_events': ('Reading your calendar', 'read'), 'list_promises': ('Checking your promises', 'read'),
    'search_graph': ('Looking up people and projects', 'search'), 'get_graph_record': ('Looking up people and projects', 'read'),
    'search_messages': ('Searching your messages', 'search'), 'read_thread': ('Reading the messages', 'read'),
    'list_purchases': ('Looking through your purchases', 'read'), 'add_up_payments': ('Adding up your payments', 'read'), 'get_purchase': ('Looking through your purchases', 'read'),
    'search_notes': ('Searching your notes', 'search'), 'get_note': ('Reading a note', 'read'),
    'list_routines': ('Checking your routines', 'read'), 'get_spoken_brief': ('Reading your brief', 'read'), 'get_team_brief': ('Reading the team brief', 'read'),
    'look_in_file': ('Looking through the files', 'search'), 'look_in_chat': ('Looking back in this chat', 'read'),
    'list_connections': ('Checking your connections', 'read'), 'free_times': ('Looking for free time', 'read'), 'change_rows': ('Changing the list', 'type'),
    'create_todo': ('Adding a to-do', 'type'), 'create_draft': ('Writing the draft', 'type'), 'ask_for_changes': ('Changing the draft', 'type'),
    **dict.fromkeys(('mark_done', 'snooze_todo', 'dismiss_todo', 'rename_todo', 'move_todo', 'add_todo_context', 'answer_todo_question'), ('Changing the to-do', 'type'))}
OTHER = ('Working on it', 'think')
# Talk's own tools (machine/talk_live.py), which its page runs: the words of each go along when a conversation starts (talk)
TALK = {
    'look': ('Thinking…', 'think'), 'after': ('Going through the results', 'think'), 'other': OTHER,
    'find_todos': TOOLS['list_todos'], 'list_todos': TOOLS['list_todos'], 'todo_details': TOOLS['get_todo'], 'open_todo': TOOLS['get_todo'],
    'look_up': TOOLS['search_graph'], 'search': TOOLS['search_graph'], 'open_record': TOOLS['search_graph'], 'filter_messages': TOOLS['search_messages'], 'read_around': TOOLS['read_thread'],
    'calendar': TOOLS['list_events'], 'promises': TOOLS['list_promises'], 'recall': ('Looking back at what you said before', 'read'), 'routines': TOOLS['list_routines'],
    'free_times': TOOLS['free_times'], 'show_rows': TOOLS['change_rows'], 'change_rows': TOOLS['change_rows'], 'machine_status': TOOLS['list_connections'], 'create_todo': TOOLS['create_todo'], 'todo_action': TOOLS['mark_done'], 'undo_last_action': TOOLS['mark_done']}
# How many of what a round of tools came back with, by the list it is in
FOUND = {'todos': '{} to-dos', 'events': '{} events', 'promises': '{} promises', 'messages': '{} messages', 'notes': '{} notes'}


class Mood:
    """Whether the message is a light one, as the turn that reads it says with its first tool calls (owner_tools.ask); until then it isn't.
    told: called once when it is."""
    last = collections.deque(maxlen=5)  # not one of these again

    def __init__(self, told=None):
        self.light, self.told = False, told

    def lighten(self):
        self.light = True
        if self.told:
            self.told()

    def line(self, plain):
        """A joke in the owner's language, or plain."""
        if not self.light:
            return plain
        said = random.choice([x for x in jokes.LINES[locale_prefs.language()] if x not in Mood.last])
        Mood.last.append(said)
        return said


@contextlib.contextmanager
def showing(show, mood=None, tell=None):
    """On this thread each step goes to show(words, look), within the with. None: to nobody. tell: who takes the first words of the answer
    while the rest is still made (telling)."""
    before, _HERE.show, _HERE.mood, _HERE.tell = (shown(), mood_here(), telling()), show, mood or (Mood() if show else None), tell
    try:
        yield
    finally:
        _HERE.show, _HERE.mood, _HERE.tell = before


def shown():
    return getattr(_HERE, 'show', None)


def mood_here():
    """The Mood of what is shown on this thread, None when nobody looks."""
    return getattr(_HERE, 'mood', None)


def telling():
    """tell(text, further=False) of whoever shows or says an answer before it is whole, or None. text: all of it so far, whole sentences that
    hold; it stands, and the whole answer starts with it. further: it fell short, and more is looked for now (text is '' when none of it is sure)."""
    return getattr(_HERE, 'tell', None)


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
    step(i18n.t(words) if name in TOOLS else empty(words), look)


def empty(words):
    """A line that says nothing about what is done."""
    return mood.line(i18n.t(words)) if (mood := mood_here()) else i18n.t(words)


def talk():
    """For Talk's page (dashboard/todos-talk-step.js): {tool: [words, look]}, and the two lines with a name in them."""
    return {**{name: [i18n.t(words), look] for name, (words, look) in TALK.items()}, 'named': i18n.t('Looking up {}'), 'named_in': i18n.t('Looking up {} in your messages')}


def going_through(results):
    """The turn that reads what the tools gave: how much of what, as far as that is countable."""
    found = [(len(r[key]), words) for r in results if isinstance(r, dict) for key, words in FOUND.items() if isinstance(r.get(key), list) and r[key]]
    if found:
        counts = dict.fromkeys(i18n.t(words, n) for n, words in found)
        step(i18n.t('Going through what I found: {}', ' · '.join(counts)), 'compare' if sum(n for n, _ in found) > 1 else 'think')
    else:
        step(empty('Going through the results'), 'think')


# What is made of it for the screen, by the kind of rows (machine/app/answer_parts.py)
MAKING = {'chart': 'Making the chart', 'table': 'Making the table', 'slots': 'Putting the times together', 'todos': 'Putting your to-dos in order', 'messages': 'Marking the words that count', 'differences': 'Comparing the texts'}


def making(kind):
    if kind in MAKING:
        step(i18n.t(MAKING[kind]), 'type')


class Beside:
    """Calls that run at once: the line is the step of the first one that still runs."""

    def __init__(self, count):
        self.show, self.mood, self.lines, self.lock = shown(), mood_here(), [None] * count, threading.Lock()
        self.tell = telling() if count == 1 else None  # what one of several finds isn't the answer yet

    @contextlib.contextmanager
    def one(self, n):
        if not self.show:
            with showing(None, self.mood, self.tell):
                yield
            return
        try:
            with showing(lambda *line: self.put(n, line), self.mood, self.tell):
                yield
        finally:
            self.put(n, None)

    def put(self, n, line):
        with self.lock:
            self.lines[n] = line
            if now := next((x for x in self.lines if x), None):
                self.show(*now)
