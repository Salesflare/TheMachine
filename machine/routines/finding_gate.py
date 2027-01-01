"""The one check between a finding and a to-do, the same for the look back, what follows from a change and work to take over: a reason
that is quoted, real messages, not over, not double, and then a judge (two for what would be shown). Its parts come with the findings."""
from __future__ import annotations

REASONS = ('promised', 'asked', 'intended', 'changed')  # the only four there are: how long it was quiet is never one


def passes(app, finding, second=True):
    """{'ok', 'value', 'sure', 'step', 'line', 'reason'}: whether this finding (its id) may become a to-do. reason: why not, a code. line:
    one sentence of at most 140 characters that says the finding, in the owner's language (findings.line). second: a second judge, who
    doesn't see the first one's answer, has to agree."""
    return {'ok': False, 'value': None, 'sure': False, 'step': None, 'line': None, 'reason': 'not_built'}
