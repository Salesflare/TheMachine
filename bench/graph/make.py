"""A made-up store to measure on: python3 bench/graph/make.py FOLDER KIND N (r20000: lifelike, 20,000 people)"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
os.chdir(ROOT)
folder = Path(sys.argv[1]).resolve()
folder.mkdir(parents=True, exist_ok=True)
os.environ['HOME'] = str(folder)
import graph_equality as g  # noqa: E402
import timeutil  # noqa: E402
timeutil.pin(g.NOW)
g.make(folder / 'store', sys.argv[2], int(sys.argv[3]), live=int(sys.argv[3]) // 12)
(folder / 'kind').write_text(sys.argv[2])
