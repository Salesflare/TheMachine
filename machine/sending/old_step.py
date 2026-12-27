"""A last step in the browser that was saved before The Machine could do that site's job itself.

An approved step runs as it was saved, also weeks later. One on Google Calendar was then clicked together in the browser, while
a calendar step does it from the to-do (calendar_writes.py). Such a step isn't clicked any more: its run prepares it again with
today's rules, and the owner approves the new steps as they read then.

The old approval is worth nothing for the new steps. It was for words (what to click, and a preview), so whether title, times,
guests and calendar are the same would be a run's judgment, while Google mails every guest at once.

A step saved since then carries `on_site` (mark): its run knew of calendar steps and chose the site for something they can't do.
That one runs as it was approved, so nothing is prepared again and again."""
from urllib.parse import urlsplit

from machine.sending import calendar_writes

AGAIN = ("This to-do's last step was saved before The Machine could change the calendar itself, so it isn't clicked on the site any more. "
         "The owner's OK was for that old step and approves nothing now: add, change and invite nothing in this run, not in the browser either. "
         "Prepare it again as calendar next actions, with the same title, times, guests and calendar unless something newer says otherwise, and "
         "say what is different. First look in the calendar: some of it can be there already, so leave that out. Keep a step on the "
         "site only for what a calendar next action can't do.\nThe old step: {label}. {instructions}\nWhat the owner saw: {preview}")


def on_calendar(step):
    """A last step on the owner's Google Calendar. Not a booking page, which is somebody else's calendar."""
    try:
        page = urlsplit(str(step.get('url') or ''))
    except ValueError:
        return False
    host = (page.hostname or '').lower()
    return step.get('kind') == 'finish' and (host == 'calendar.google.com' or host in ('google.com', 'www.google.com') and page.path.startswith('/calendar')) \
        and '/appointments' not in page.path


def mark(step, config):
    """The step as it is saved now. on_site is set here, never by the model."""
    step = {k: v for k, v in step.items() if k != 'on_site'}
    return {**step, 'on_site': True} if on_calendar(step) and any(calendar_writes.writable(a) for a in config.get('accounts') or ()) else step


def again(step, calendars):
    """The preparation that takes this step's place, or None: it runs as approved. calendars(): the calendars The Machine can
    write now (connectors.writable_calendars), only asked for a step this is about."""
    if step.get('on_site') or not on_calendar(step) or not any(c['own'] for c in calendars()):
        return None
    return {**{k: v for k, v in step.items() if k in ('label', 'url', 'revision')}, 'kind': 'prepare', 'old_step': step,
            'instructions': AGAIN.format(**{k: step.get(k) or '' for k in ('label', 'instructions', 'preview')})}
