"""Moved to machine/shared_graph/apart.py. Kept until 2027-02-01 for a service still running the release before an update."""
import importlib
import sys

sys.modules[__name__] = importlib.import_module('machine.shared_graph.apart')
if __name__ == '__main__':  # that service starts this file as a program
    sys.modules[__name__].main()
