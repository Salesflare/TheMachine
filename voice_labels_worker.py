"""Moved to machine/voice/voice_labels_worker.py. Kept until 2027-02-01 for a service still running the release before an update: it
starts this file by its path, under voice's own Python."""
import importlib
import sys

sys.modules[__name__] = importlib.import_module('machine.voice.voice_labels_worker')
if __name__ == '__main__':
    sys.modules[__name__].main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2)
