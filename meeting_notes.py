"""Moved to machine/meetings/meeting_notes.py. Kept until 2027-02-01 for a service still running the release before an update."""
import importlib
import sys

sys.modules[__name__] = importlib.import_module('machine.meetings.meeting_notes')
