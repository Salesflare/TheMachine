"""Who one of LinkedIn's own mails is about, by the kind LinkedIn puts in a header and the mail's layout, never by its words:
the same in every language. A layout that isn't as expected gives nothing: the first profile link's text must be the name
in From, so the people LinkedIn suggests further down never count. What is done with it: machine/people/linkedin_mail.py."""
import email.utils
import html.parser
import re

from machine.people_names import plain_name

KEY = 'linkedin_person'  # in a read message's metadata
SENDER = 'linkedin.com'
MESSAGE, ACCEPTED = 'email_member_message_v2', 'email_accept_invite_single_01'
PROFILE = re.compile(r'https://(?:[a-z]{2,3}\.)?linkedin\.com/(?:comm/)?in/([A-Za-z0-9_%-]{2,100})/?(?:[?#]|$)')
VOID = frozenset('area base br col embed hr img input link meta source track wbr'.split())


class _Texts(html.parser.HTMLParser):
    """The mail's texts in order: [(text, the link it is in, the test ids around it)]."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.open, self.found = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            attrs = dict(attrs)
            self.open.append((tag, attrs.get('href') if tag == 'a' else None, attrs.get('data-test-id')))

    def handle_endtag(self, tag):
        at = next((i for i in range(len(self.open) - 1, -1, -1) if self.open[i][0] == tag), None)
        if at is not None:
            del self.open[at:]

    def handle_data(self, data):
        text = ' '.join(data.split())
        if text and not any(tag in ('style', 'script', 'title') for tag, _, _ in self.open):
            link = next((href for _, href, _ in reversed(self.open) if href), None)
            self.found.append((text, link, [t for _, _, t in self.open if t]))


def read(headers, htmls):
    """{'kind', 'name', 'link', 'headline'} of the one person this mail is about, or None. headers: lower-case names. The
    caller has checked the sender (metadata's verified_sender)."""
    name, address = email.utils.parseaddr(headers.get('from', ''))
    domain = address.rpartition('@')[2].lower()
    kind = headers.get('x-linkedin-template', '').strip().lower()
    if kind not in (MESSAGE, ACCEPTED) or domain != SENDER and not domain.endswith('.' + SENDER):
        return None
    for text in htmls:
        parser = _Texts()
        parser.feed(text)
        texts = parser.found
        at = next((i for i, (_, link, _) in enumerate(texts) if link and PROFILE.match(link)), None)
        if at is None:
            continue
        said = texts[at][0]
        who, sender = plain_name(said), plain_name(name)
        if not who or not sender or who != sender and not sender.startswith(who + ' '):
            return None  # another layout than we know
        rest = texts[at + 1:]
        if kind == MESSAGE:
            headline = next((t for t, _, tests in rest if 'sender-headline' in tests), '')
        else:  # right below the name, before the button
            headline = rest[0][0] if rest and not rest[0][1] and not rest[0][2] else ''
        return {'kind': 'message' if kind == MESSAGE else 'accepted', 'name': said[:200], 'link': PROFILE.match(texts[at][1])[1], 'headline': headline[:220]}
    return None
