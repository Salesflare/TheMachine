"""Version 3, "live": the days of days.py, for what came in live as well as for history. "live:8" keeps at most 8 MB of the
summaries (as stored) open between the passes instead of 32, "live:0" none: less memory, the days read again each pass."""
import days

STATS = days.STATS


def install(megabytes=None):
    days.LIVE = True
    if megabytes is not None:
        days.OPEN = int(megabytes) * 1_000_000
    days.install()
