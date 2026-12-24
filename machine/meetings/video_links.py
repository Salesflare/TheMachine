"""Which video call service a link belongs to (Zoom, Google Meet, Teams), and the link in a text that joins a call.
Plain functions, no database: the sources use them too, and machine/fleet/meet.py hands them out."""
from __future__ import annotations

import re
import urllib.parse

from machine import services

# The video call services and the links that are a call of theirs, in machine/services.py's order (a tie goes to the first)
VIDEO = {row['video']: row['short'] for row in services.SERVICES.values() if row['video']}
VIDEO_LINKS = {row['video']: row['video_links'] for row in services.SERVICES.values() if row['video']}

# The path of a link that joins a call, per service: never its dial-in numbers, its help or its settings
VIDEO_JOIN = {'zoom': r'/(?:j|my|s|w)/\S+', 'meet': r'/[a-z]{3,4}-[a-z]{3,4}-[a-z]{3,4}\S*', 'teams': r'/(?:l/meetup-join|meet)/\S+'}


def video_link(text):
    """The first link in the text that joins a call of a known service (VIDEO_LINKS): https, on that service's own
    host or one under it. None without."""
    return (video_call(text) or (None, None))[1]


def video_call(text):
    """(service, link) of video_link's link, the service a key of VIDEO_LINKS ('zoom', 'meet', 'teams'), or None."""
    for url in re.findall(r'https://[^\s<>"\'\\]{4,2000}', str(text or '')):
        url = url.rstrip('.,;:)]}>')
        try:  # a malformed link is no call, and never stops the ones after it
            parts = urllib.parse.urlsplit(url)
            host, plain = (parts.hostname or ''), parts.port is None and not parts.username and not parts.password
        except ValueError:
            continue
        for kind, marks in VIDEO_LINKS.items():
            names = [m.rstrip('/') for m in marks]
            if plain and any(host == n or host.endswith('.' + n) for n in names) and re.match(VIDEO_JOIN[kind], parts.path):
                return kind, url
    return None


def join_link(metadata):
    """The link that joins a meeting's call (video_link) from its call and location fields; None without one."""
    metadata = metadata if isinstance(metadata, dict) else {}
    return video_link(' '.join(str(metadata.get(k) or '') for k in ('video', 'location')))
