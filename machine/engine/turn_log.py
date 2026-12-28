"""Where a run's time went, turn by turn, as one line of the service log: names, seconds and counts, never what was asked or
found (docs/operations.md)."""
import json
import re
import time

KINDS = (('SKILL.md', 'skill'), ('USER.md', 'about'), ('MEMORY.md', 'notes'), ('/memory/', 'notes'), ('attachments/', 'attachment'), ('/skills/', 'skill'))
WORD = re.compile(r'[A-Za-z][A-Za-z_.-]{0,30}')
MOST = 80  # turns in one line


def kind_of(path):
    """What sort of file was read, in one word of ours: its name can be someone's."""
    path = '/' + str(path or '')
    return next((word for part, word in KINDS if part in path), 'file')


def named(name, arguments):
    """A tool, with the action it was called for when it has several."""
    try:
        asked = json.loads(arguments) if isinstance(arguments, str) else arguments
    except ValueError:
        asked = None
    asked = asked if isinstance(asked, dict) else {}
    if name == 'read':
        return 'read.' + kind_of(asked.get('path') or asked.get('file_path'))
    words = [w for w in (name, asked.get('action'), asked.get('kind')) if isinstance(w, str) and WORD.fullmatch(w)]
    return '.'.join(words[:1] + ([] if words[1:2] == ['act'] else words[1:2]) + words[2:3]) or 'tool'


class Turns:
    def __init__(self):
        self.begun, self.turns = time.monotonic(), []

    def asked(self, said):
        """One model call ended."""
        used, whole = said.get('usage') or {}, (said.get('whole_ms') or 0) / 1000
        self.turns.append([f"@{max(0.0, time.monotonic() - self.begun - whole):.1f} {(said.get('first_ms') or 0) / 1000:.1f}/{whole:.1f}s "
                           f"in={used.get('input') or 0} cached={used.get('cached') or 0} out={used.get('output') or 0}{' failed' if said.get('error') else ''}"])

    def called(self, name, arguments, seconds, failed=False, slow=''):
        """One tool call ended: a part of the turn that asked for it. slow: what a page was still at when it was read (browser_chrome.settle)."""
        if self.turns:
            self.turns[-1].append(f"{named(name, arguments)}:{seconds:.1f}{'!' if failed else ''}{'~' + slow if slow and WORD.fullmatch(slow) else ''}")

    def line(self):
        left = len(self.turns) - MOST
        return ' | '.join(' '.join(t) for t in self.turns[:MOST]) + (f' | {left} more' if left > 0 else '') or '-'
