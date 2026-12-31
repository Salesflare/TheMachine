"""When long background work of our own waits on a hosted Machine: while the servers have their nightly work, and so that an update doesn't set
it off on all of them at once (Admin's first reading, machine/admin/pace.py; PDFs read again, machine/search/attachment_passages.py)."""
import datetime as dt
import random
import zoneinfo

LAYER = 0
SPREAD_HOURS = 12
NIGHT = (90, 210)  # minutes of the day, by the servers' own clock (NIGHT_ZONE): updates and backups
NIGHT_ZONE = 'Europe/Brussels'


def hosted(config):
    return bool((config or {}).get('manage_url'))


def night(config, stamp):
    """Whether a hosted Machine rests now: its server has its own work."""
    if not hosted(config):
        return False
    at = dt.datetime.fromisoformat(stamp).astimezone(zoneinfo.ZoneInfo(NIGHT_ZONE))
    return NIGHT[0] <= at.hour * 60 + at.minute < NIGHT[1]


def spread(config):
    """Hours until it begins after an update: a moment of its own on a hosted Machine, at once at home."""
    return random.uniform(0, SPREAD_HOURS) if hosted(config) else 0  # nosec B311 - spreads the load, no secret
