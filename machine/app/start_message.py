"""One start's message, put together so it always fits what the runner takes (App.start_limit).

A start that is too long is refused before the Gateway sees it, and so is every retry of it. So what always goes with a
start is set aside first (the instructions and the owner's ask in front; the note that the session carries on and the
files the owner added at the end), and the rest shares the room that is left. What is least needed goes first; a short
note names what went and the call that reads it.

`REFUSED`: how a start that can never succeed is named, by the runner (preparation-run.mjs, before any Gateway call) or
here. It ends at once as what it is, never as a wait for the AI."""
import time

from machine.timing import core_wait

REFUSED = {'prompt_too_long', 'invalid_attachments', 'invalid_request', 'engine_cannot', 'own_server'}

# What a to-do stuck on one says. The technical side is in its details.
REFUSED_REASON = {'invalid_attachments': 'I couldn’t start this with the files that came with it. Try other or smaller files, or ask for it without them.',
                  'engine_cannot': 'I can’t do this with the model that is set up here. Choose another one in Settings, Model, then tap Try again.',
                  'own_server': 'Your OpenClaw is too old to work here without its own connection to The Machine. Update OpenClaw, then tap Try again.'}
REFUSED_ELSE = 'I couldn’t start this. Tap Try again, or change the request.'
REFUSED_DETAILS = {'prompt_too_long': 'The run’s start message was longer than one run takes, so it was never sent to the AI.',
                   'invalid_attachments': 'The images of the run’s start were not ones the runner takes, so it was never sent to the AI.',
                   'invalid_request': 'The run’s start was not one the runner takes, so it was never sent to the AI.',
                   'engine_cannot': 'The Machine can’t do this kind of run with this model or sign-in, so nothing was sent to the AI.',
                   'own_server': 'OpenClaw refused to switch off its tool server for The Machine itself for this run, so nothing was sent to the AI.'}

# Why a call to the Gateway is `unavailable`, for the service log: fixed codes (preparation-run.mjs), never a text.
UNAVAILABLE = {'offline', 'timeout', 'refused', 'unconfirmed', 'invalid_request', 'runner_failed', 'runner_timeout', 'other'}

LATE_WAIT = 0.5  # seconds a start still waits, in all, for what it can go without, once it has the rest (OneWait): messages that may be related, email files, its first memory search
RESERVE = 1000  # kept free under the limit: the note of what was left out

# In the order they go when there is no room: the higher, the sooner.
# INLINE (prep_reads.inline_block): the to-do's own messages, which nearly every run reads first, so what only may bear
# on it (RELATED) and a skill it could install (HINT) go before them. Without them the run reads them itself.
HOW_TO_READ, OWNER, NEWER, BRIEF, RECORDS, SKILLS, LEARN, TEAM, INLINE, RELATED, HINT = range(11)

# Blocks a run can read itself: (what it was, the assistant_signals call that reads it)
READS = {'agent': ('Claude Code or Codex work on this to-do', 'status'),
         'status': ('this to-do as it is now, with the owner\'s latest words', 'status'),
         'history': ('the calls of its earlier runs', 'preparation_history'),
         'newer': ('the newer messages in its conversations', 'events'),
         'follow_up': ('earlier follow-ups', 'events'),
         'brief': ('what its review found', 'status and events'),
         'records': ('what is known about its people and projects', 'graph'),
         'related': ('other messages that may bear on it', 'related')}


def unavailable(reason):
    return reason if reason in UNAVAILABLE else 'other'


def sizes(gone):
    """What was left out, for the service log: names and lengths, never text."""
    return ', '.join(f'{name} chars={size}' for name, size in gone.items())


def too_long(message, limit):
    return len(message or '') > limit


def trimmed(build, parts, order, room):
    """build(parts) within room: the parts named in `order` are emptied one by one, first named first, until it fits.
    Returns (text, the names emptied)."""
    parts, gone, text = dict(parts), [], build(parts)
    for name in order:
        if len(text) <= room:
            break
        if parts.get(name):
            parts[name] = ''
            gone.append(name)
            text = build(parts)
    return text, gone


class OneWait:
    """The seconds a start waits in all for parts it can go without, however many are late: the first may use them up."""

    def __init__(self, seconds):
        self.left = seconds

    def result(self, part):
        """What a future found; its TimeoutError when it isn't there within what is left."""
        begun = time.monotonic()
        try:
            return part.result(max(0.0, self.left))
        finally:
            self.left -= time.monotonic() - begun


def used():
    """What this thread has used so far, in seconds: processor time, waiting for a free processor, and the processor time of the app's
    other threads."""
    mine = time.thread_time()
    return mine, core_wait(), time.process_time() - mine


def went_to(spent):
    """`/cpu:0.9/core:0.3/app:1.1` for the seconds of a part: its own processor time, waiting for a free one, and what the app's other
    threads used meanwhile (Python runs one at a time). What is left is waiting: for the disk, a program or a model. '' under 0.1 each."""
    return ''.join(f'/{name}:{s:.1f}' for name, s in zip(('cpu', 'core', 'app'), spent or ()) if s >= 0.1)


class StartMessage:
    """The base (always), then blocks (by rank, when they don't all fit), then the tail (always)."""

    def __init__(self, limit, tail='', last=''):
        self.limit, self.tail, self.base, self.blocks = limit, tail, '', []
        self.last = last  # after everything: what the model must not lose sight of (i18n.last_line)
        self.newer = []  # the messages that came in after the to-do's own (preparation.full_start)
        self.side = None   # the area the to-do was in when it was put together (one_turn_lookup.lookup_guard)
        self.own = '-'  # how much of the to-do's own messages it holds (prep_reads.own_held)
        self.inside = {}  # the parts of the base that differ per to-do: {name: characters}
        self.cut, self.gone = {}, {}  # parts of the base left out for its size, and all that was in the last text(): {name: characters}
        self.late = OneWait(LATE_WAIT)
        self.ready = '-'  # whether its parts were read ahead, or why not (prep_context.ready_why)
        self.reads = {}  # how each part read beside the others went, for the same log line (prep_context.Read)
        self.spans, self.marked = {}, time.monotonic()
        self.uses, self.used = {}, used()  # what each part's seconds went to (used), for the same line

    def mark(self, name):
        """The seconds since the last mark go to `name`: what putting that part together took (a block's text is made
        right before it is added). For the service log's timing line: part names and seconds, never text."""
        at, now = time.monotonic(), used()
        self.spans[name] = self.spans.get(name, 0) + at - self.marked
        self.uses[name] = tuple(a + b - c for a, b, c in zip(self.uses.get(name, (0.0, 0.0, 0.0)), now, self.used))
        self.marked, self.used = at, now

    def slowest(self, floor=0.1, most=8):
        """The parts that took at least `floor` seconds, slowest first, as name:seconds and what they went to (went_to), then what the
        others took together."""
        spans = sorted(((s, n) for n, s in self.spans.items() if s >= floor), reverse=True)[:most]
        others = sum(self.spans.values()) - sum(s for s, _ in spans)
        spans += [(others, 'others')] if others >= floor else []
        return ','.join(f'{n}:{s:.1f}{went_to(self.uses.get(n))}' for s, n in spans) or '-'

    def read(self):
        """How the parts read beside the others went, as name:seconds and what each waited on (prep_context.Read.said)."""
        return ','.join(f'{name}:{read.said()}' for name, read in self.reads.items()) + f' ready={self.ready}' if self.reads else '-'

    def chars(self):
        """The size of each part that went, largest first, as name:characters; `fixed` is the rest of the base: the job's own instructions."""
        inside = {n: size for n, size in self.inside.items() if n not in self.cut}
        found = [('fixed', len(self.base) - sum(inside.values())), *inside.items(), ('end', len(self.tail) + len(self.last)),
                 *((name, len(text)) for name, text, _, _ in self.blocks if name not in self.gone)]
        return ','.join(f'{name}:{size}' for name, size in sorted(found, key=lambda x: -x[1]) if size) or '-'

    def base_room(self):
        return self.limit - RESERVE - len(self.tail) - len(self.last)

    def add(self, name, text, rank, left=None):
        """One block, in the message's order. left(): called when it is left out."""
        self.mark(name)
        if text:
            self.blocks.append((name, text, rank, left))

    def room(self):
        """What is left for a block that fits itself to the room."""
        return max(0, self.base_room() - len(self.base) - sum(len(text) for _, text, _, _ in self.blocks))

    def text(self):
        """The message. `gone`: the blocks it had no room for, with their length, for one log line."""
        kept, left = list(self.blocks), []
        while kept and len(self.base) + sum(len(b[1]) for b in kept) > self.base_room():
            out = max(range(len(kept)), key=lambda i: (kept[i][2], i))
            left.append(kept.pop(out))
        self.gone = {**self.cut, **{b[0]: len(b[1]) for b in left}}
        for _, _, _, dropped in left:
            if dropped:
                dropped()
        return self.base + ''.join(b[1] for b in kept) + left_out([b[0] for b in left]) + self.tail + self.last


def left_out(names):
    """The note for a message that had no room for these blocks: what they were and how to read them. '' for none."""
    reads = [READS[n] for n in READS if n in names]
    if not reads:
        return ''
    return ('\n\nLeft out of this message for its size: ' + '; '.join(f'{what} (read with assistant_signals {call})' for what, call in reads)
            + '. Read what matters for this before you act on it.')
