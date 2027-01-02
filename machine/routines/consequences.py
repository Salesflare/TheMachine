"""What follows from a change (flag `consequences`, off): a flight that moved, an appointment that changed, a date somebody was promised.

The change itself is a finding of maker `consequences` and what it affects are that finding's parts, both kept by machine/store/findings.py
(keep_parts, part_state): this module has no table of its own."""
from __future__ import annotations

FLAG = 'consequences'


def look(db, *given):
    """What is worked out by plain code in a process that only reads (machine/steps_apart.py finder)."""
    return {}
