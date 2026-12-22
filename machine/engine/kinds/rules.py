"""Which of the rules in PREPARATION.md and AGENTS.md a run gets: a rule about a tool it doesn't have costs tokens in every model call and only
invites a call that fails. OpenClaw's runs have every tool and get the file as it is."""
from __future__ import annotations

LAYER = 3
BROWSER, SHELL = 'browser', 'exec'

# A part of the file by its heading, up to the next heading of its level or higher -> the tool it is about
PARTS = {'## Browser': BROWSER, '### Fixing The Machine itself': SHELL}
# One line of it, by how it begins -> the same
LINES = {
    '- When a native tool fails': SHELL,
    '- Before building something, check': SHELL,
    '- Drive changes use gog': SHELL,
    '- When an attachment comes back incomplete, read the raw message': SHELL,
    '- To create or change a skill, propose it:': SHELL,
    '- Look at files you make before offering them.': SHELL,
}


# Parts of AGENTS.md for other work than a review, as the plugin leaves them out (review-recovery.ts NOT_FOR_REVIEWS)
NOT_FOR_REVIEWS = ('Preparing accepted suggestions', 'Operations', 'Public repository hygiene', 'Security maintenance')


def for_reviews(text):
    parts = ('\n' + text).split('\n## ')
    return '\n## '.join([parts[0], *(p for p in parts[1:] if p.split('\n', 1)[0].strip() not in NOT_FOR_REVIEWS)])[1:]


def fitting(text, names):
    """The rules without those for tools that are not among names."""
    kept, inside = [], 0  # inside: the level of the heading whose part is left out, 0 for none
    for line in text.split('\n'):
        level = len(line) - len(line.lstrip('#')) if line.startswith('#') else 0
        if level and (not inside or level <= inside):
            inside = level if PARTS.get(line, '') not in ('', *names) else 0
        if inside or any(line.startswith(begin) and tool not in names for begin, tool in LINES.items()):
            continue
        if line or (kept and kept[-1]):  # no row of empty lines where a part was
            kept.append(line)
    return '\n'.join(kept)
