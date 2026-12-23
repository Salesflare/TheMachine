"""Moved to machine/people/crm_sync.py. Kept until 2027-02-01 for a service still running the release before an update,
and for a connector made on a Machine: ours imported this name, and one made from them may too."""
import importlib
import sys

sys.modules[__name__] = importlib.import_module('machine.people.crm_sync')
