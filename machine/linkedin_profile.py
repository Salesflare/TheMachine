"""A LinkedIn draft's recipient link, without displaying an opaque member ID."""
import re
from urllib.parse import unquote

from machine import i18n
from machine.step_labels import to_shown

LAYER = 0  # a LinkedIn recipient's label and address (a leaf)

SLUG = re.compile(r'[A-Za-z0-9][A-Za-z0-9_%-]{1,99}')


def draft_link(action):
    slug = action.get('profile') if action.get('kind') == 'linkedin' else None
    if not isinstance(slug, str) or not SLUG.fullmatch(slug):
        return None
    handle = unquote(slug)
    if not re.fullmatch(r'[\w-]+', handle) or re.match(r'ac[ow]aa', handle, re.I):
        handle = ''
    return {'href': 'https://www.linkedin.com/in/' + slug, 'handle': handle}


def preview(action):
    to = to_shown(action)
    if link := draft_link(action):
        to += ' (' + (link['handle'] or i18n.t('LinkedIn profile')) + ')'
    return 'LinkedIn message to ' + to + '\n\n' + action['body']
