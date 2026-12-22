"""Version 3, "live": the days of days.py, for what came in live as well as for history."""
import days

STATS = days.STATS


def install(kernel='python'):
    days.LIVE = True
    days.install(kernel)
