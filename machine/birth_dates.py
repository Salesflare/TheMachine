"""A birthday as it is kept: its month and day."""
import datetime as dt
import re

LAYER = 0  # text in, month and day out (a leaf)


def birthday_value(text):
    """(month, day) from a birthday kept as YYYY-MM-DD or MM-DD (--MM-DD too), or None."""
    found = re.fullmatch(r'(?:\d{4}-|--)?(\d{2})-(\d{2})', str(text or '').strip())
    if not found:
        return None
    month, day = int(found.group(1)), int(found.group(2))
    try:
        dt.date(2000, month, day)  # a leap year: 02-29 is a day
    except ValueError:
        return None
    return month, day
