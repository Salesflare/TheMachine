"""Moved to machine/work_removal.py. Kept until 2027-02-01 for a service still running the release before an update."""
# The hosted agent looks for `def sorted_out(` in this file before it starts a removal: keep these words here.
import importlib
import sys

sys.modules[__name__] = importlib.import_module('machine.work_removal')
