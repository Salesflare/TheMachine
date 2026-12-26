"""Which of the rules in PREPARATION.md and AGENTS.md a run gets: a rule about a tool it doesn't have costs tokens in every model call and only
invites a call that fails. OpenClaw's runs have every tool and get the file as it is."""
from __future__ import annotations

import re

LAYER = 3
BROWSER, SHELL = 'browser', 'exec'
GOG = 'gog'  # its commands have a Google sign-in: only when OpenClaw's gog skill lends them one (lent)

# A part of the file by its heading, up to the next heading of its level or higher -> the tool it is about
PARTS = {'## Browser': BROWSER, '### Fixing The Machine itself': SHELL}
# One line of it, by how it begins -> the same
LINES = {
    '- When a native tool fails': SHELL,
    '- Before building something, check': SHELL,
    '- Drive changes use gog': GOG,
    '- When an attachment comes back incomplete, read the raw message': GOG,
    '- To create or change a skill, propose it:': SHELL,
    '- Look at files you make before offering them.': SHELL,
}
# A sentence that never fits here: in our engine a clean save ends the run itself, and this one invites the word without a save
NOT_HERE = (' If your turn goes on after it, end it with one word: Saved.', ' (profile openclaw)')
# And one that goes otherwise here: the end of a run closes its tabs (tools/browser.py over)
OTHERWISE = (("Otherwise close every tab you opened, also after an error (but after a last step that went through, leave its confirmation page open for the owner) "
              "before saving the result or blocker. Never close tabs you didn't open.",
              'The end of the run closes the tabs you only read in; those you worked in stay for the owner, so close one of those that nobody needs any more '
              'before saving (never the confirmation of a last step that went through).'),
             ('read-only commands (gog … --readonly for the owner\'s Gmail/Calendar, assistant_signals mail_attachment',
              'the owner\'s mailboxes themselves (assistant_signals events with mailbox:true) and calendars (service_lookup), read-only commands (assistant_signals mail_attachment'),
             ("read a single emailed login code from the owner's inbox with gog.", "get a single emailed login code with service_lookup (service mail, look code), with the page that asks for it open."),
             # Terra promised a landlord that the owner would be there, only in our engine: 6 of 8 runs, 0 of 6 with this
             ('never asks again for agreement already given.', 'never asks again for agreement already given. It never says the owner will be there, pays or was at fault '
              'unless they or the evidence say so.'))


# Parts of AGENTS.md for other work than a review, as the plugin leaves them out (review-recovery.ts NOT_FOR_REVIEWS)
NOT_FOR_REVIEWS = ('Preparing accepted suggestions', 'Operations', 'Public repository hygiene', 'Security maintenance')


def for_reviews(text):
    parts = ('\n' + text).split('\n## ')
    return '\n## '.join([parts[0], *(p for p in parts[1:] if p.split('\n', 1)[0].strip() not in NOT_FOR_REVIEWS)])[1:]


ONLY = ('In this run you have one tool, assistant_signals; there is no browser, shell or file access, so where the rules below name '
        'those, use what you have or say what is left.')
KINDS_OF_TOOLS = (('browser', BROWSER), ('shell', SHELL), ('file access', 'read'))
HAND_OVER = 'use what you have; only when the to-do can’t be done without it, give it to OpenClaw with hand_over.'
GOES_ON = ' What you start in the background goes on after this run; any other command ends with it.'


def tools_told(names):
    """The sentence of a kind's first words ({tools}) on what this run has, true for the tools it really got."""
    if set(names) <= {'assistant_signals'}:
        return ONLY
    without = [word for word, tool in KINDS_OF_TOOLS if tool not in names]
    said = 'In this run you have the tools listed with it, and no others.'
    if without:
        said += f" There is no {' or '.join([', '.join(without[:-1]), without[-1]] if without[1:] else without)}, so where the rules below name that, {HAND_OVER if 'hand_over' in names else 'use what you have or say what is left.'}"
    return said + (GOES_ON if SHELL in names else '')


def lent(switched):
    return {GOG} if any(getattr(one, 'key', '') == GOG for one in getattr(switched, 'lends', None) or ()) else set()


def start(message, switched, changes=lambda gog: ''):
    """The start message of a to-do's run, with how a change in Drive or on a calendar can be offered (changes), and without its line on finding
    files with gog for a run that asks service_lookup (machine/sources/google_lookup.py)."""
    if '\n- Attachments folder: ' in message:
        said = changes(GOG in lent(switched))
        message = re.sub(r'\n- Attachments folder: [^\n]*', lambda line: line[0] + said, message, count=1)
    if not any(service == 'google' for service, _ in getattr(switched, 'lookups', None) or ()):
        return message
    return re.sub(r"\n- Files of any kind in the Google Drive of this to-do's area: gog -a [^\n]*", '', message)


def once(message, fixed, instructions, items):
    """The message without the lines of `fixed` that the instructions or an earlier message of this session have, word for word. After a fold or
    in a new session they aren't there, so they are said again."""
    said = {*instructions.split('\n'), *(line for item in items if item.get('type') == 'message' and item.get('role') == 'user' and isinstance(item.get('text'), str)
                                         for line in item['text'].split('\n'))}
    again = {line for line in fixed.split('\n') if len(line) > 60} & said
    return '\n'.join(line for line in message.split('\n') if line not in again)


def fitting(text, names):
    """The rules without those for tools that are not among names."""
    kept, inside = [], 0  # inside: the level of the heading whose part is left out, 0 for none
    for line in text.split('\n'):
        level = len(line) - len(line.lstrip('#')) if line.startswith('#') else 0
        if level and (not inside or level <= inside):
            inside = level if PARTS.get(line, '') not in ('', *names) else 0
        if inside or any(line.startswith(begin) and tool not in names for begin, tool in LINES.items()):
            continue
        for words in NOT_HERE:
            line = line.replace(words, '')
        for there, here in OTHERWISE:
            line = line.replace(there, here)
        if line or (kept and kept[-1]):  # no row of empty lines where a part was
            kept.append(line)
    return '\n'.join(kept)
