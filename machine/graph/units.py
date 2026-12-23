"""Contact in whole units, so the same rows give exactly the same strengths in any order (docs/graph-incremental.md)."""

import datetime as dt

from machine.graph.core import fade

UNIT = 2 ** 40          # contact weights add up in whole 2^-40ths: about a float's own rounding, so no cutoff moves
PAIR_UNIT = 2100        # a pair's day: 0.2 / (people - 1) for 2 to 8 people is a whole number of these
FADE_HOUR = 4           # the owner's time: after the night's heavy hours, as the weekly refresh (kept.py REFRESH_HOUR)
FIXED = 2 ** 40         # faded days add up as whole 2^-40ths: integers, so the same days give the same total in any order


def units(weight, unit=UNIT):
    return round(weight * unit)


def fade_day(current, tz):
    """The day scores are faded to: the owner's date, turning at FADE_HOUR. Ages are whole days, so between two builds of
    one day a score changes only when something happened, and the publish writes only that."""
    return (current.astimezone(tz) - dt.timedelta(hours=FADE_HOUR)).date()


def day_age(today, day):
    """A day's age at today (fade_day), in whole days: never below 0 (a message after midnight, or its date in UTC)."""
    return max(0, (today - day).days)


def faded_days(days, today, half_life, cap, unit=UNIT):
    """days: {day: whole units}. Each day capped and faded, then added up in FIXED steps: the same days give the same
    float however they were gathered."""
    return sum(round(fade(min(cap, n) / unit, day_age(today, day), half_life) * FIXED) for day, n in days.items()) / FIXED
