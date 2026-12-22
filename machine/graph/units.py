"""Contact in whole units, so the same rows give exactly the same strengths in any order (docs/graph-incremental.md)."""

import datetime as dt

from machine.graph.core import fade

UNIT = 2 ** 40          # contact weights add up in whole 2^-40ths: about a float's own rounding, so no cutoff moves
PAIR_UNIT = 2100        # a pair's day: 0.2 / (people - 1) for 2 to 8 people is a whole number of these
FIXED = 2 ** 40         # faded days add up as whole 2^-40ths: integers, so the same days give the same total in any order


def units(weight, unit=UNIT):
    return round(weight * unit)


def day_age(current, day):
    """A day's age in days at current, from its noon UTC."""
    return (current - dt.datetime.combine(day, dt.time(12), dt.timezone.utc)).total_seconds() / 86400


def faded_days(days, current, half_life, cap, unit=UNIT):
    """days: {day: whole units}. Each day capped and faded, then added up in FIXED steps: the same days give the same
    float however they were gathered."""
    return sum(round(fade(min(cap, n) / unit, day_age(current, day), half_life) * FIXED) for day, n in days.items()) / FIXED
