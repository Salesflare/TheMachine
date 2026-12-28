"""Parcel carriers: which one a tracking number belongs to, and the page where the owner can follow it. Plain code, no
request: The Machine never reads a carrier's page itself (their terms allow it to nobody but the one who gets the parcel).

The page is the link in the mail itself, when it is on the carrier's own site and holds that parcel's number (fake
parcel mail is common: a link anywhere else is never shown). Without one, a link is made only for a carrier whose own
public page gives its form for the number alone, from a mail that carrier sent. Unsure gives no link."""
import re
from urllib.parse import quote, unquote, urlsplit

from machine.admin.checks import bare, plain

# name: (its sites, how it is named in mail, the shape of its numbers, {site it wrote from: its page for a number}). Looked up
# on 2026-12-27; an empty last part: that carrier's mail link only, for the reason given.
CARRIERS = {
    # its page's documented form always has the postcode too: https://bpost.freshdesk.com/support/solutions/articles/74099-track-trace-based-on-barcode-id
    'bpost': (('bpost.be', 'bpost.cloud', 'bpostgroup.com'), r'\bbpost\b|\bbpack\b', r'3232\d{20}|JJBEA\w{8,20}|[A-Z]{2}\d{9}BE', {}),
    # its page asks for the postcode: https://www.postnl.nl/en/receiving/parcels/track-and-trace/
    'PostNL': (('postnl.nl', 'postnl.be', 'postnl.com'), r'\bpost ?nl\b', r'3S[A-Z0-9]{11,15}|[A-Z]{2}\d{9}NL', {}),
    # its developer page on links (developer.dhl.com, DHL Paket DE Sendungsverfolgung) could not be opened to check
    'DHL': (('dhl.com', 'dhl.de', 'dhl.nl', 'dhl.be', 'dhlparcel.nl', 'dhlparcel.be', 'dhlecommerce.nl', 'dhl.pl', 'dhl.es', 'dhl.fr'), r'\bdhl\b',
            r'JJD\d{12,24}|JVGL\d{10,24}|00340434\d{12}|\d{10}|[A-Z]{2}\d{9}DE', {}),
    # https://it-integration.dpd.be/?p=849 (Belgium) and https://integrations.dpd.nl/?p=1658 (the Netherlands); its page may ask the owner for the postcode
    'DPD': (('dpd.com', 'dpd.de', 'dpd.be', 'dpd.nl', 'dpd.fr', 'dpd.co.uk', 'dpd.pl', 'dpdgroup.com', 'dpd.ch', 'dpd.at'), r'\bdpd\b', r'\d{14}',
            {'dpd.be': 'https://www.dpdgroup.com/be/mydpd/my-parcels/search?lang=en&parcelNumber={}',
             'dpd.nl': 'https://www.dpdgroup.com/nl/mydpd/my-parcels/search?lang=en&parcelNumber={}'}),
    # no public page of theirs gives a link's form: GLS, UPS, FedEx, USPS
    'GLS': (('gls-group.eu', 'gls-group.com', 'gls-netherlands.com', 'gls-belgium.com', 'gls-spain.es', 'gls-italy.com', 'gls-pakete.de'), r'\bgls\b',
            r'\d{11,12}|[A-Z0-9]{8}', {}),
    'UPS': (('ups.com',), r'\bups\b', r'1Z[A-Z0-9]{16}', {}),
    'FedEx': (('fedex.com', 'tnt.com'), r'\bfedex\b', r'\d{12}|\d{15}|\d{20}', {}),
    'USPS': (('usps.com', 'usps.gov'), r'\busps\b', r'9[2-5]\d{18,24}|[A-Z]{2}\d{9}US', {}),
    # its page on linking could not be opened, and links of another form need its agreement: https://www.royalmail.com/royal-mail-you/intellectual-property-rights/linking-our-website
    'Royal Mail': (('royalmail.com',), r'\broyal ?mail\b', r'[A-Z]{2}\d{9}GB', {}),
    # its page asks for the postcode
    'Mondial Relay': (('mondialrelay.com', 'mondialrelay.fr', 'mondialrelay.be'), r'\bmondial ?relay\b', r'\d{8}|\d{10}|\d{12}', {}),
}
_URL = re.compile(r'https://[^\s<>"\'\])]{8,400}')
# Shapes no ordinary number has: enough to look at a chat or phone notice at all
SURE = re.compile(r'(?<![A-Z0-9])(?:1Z[A-Z0-9]{16}|3S(?=[A-Z0-9]*\d{6})[A-Z0-9]{11,15}|JJD\d{12,24}|JVGL\d{10,24}|JJBEA\w{8,20}|3232\d{20}|00340434\d{12}|[A-Z]{2}\d{9}[A-Z]{2}|9[2-5]\d{20})(?![A-Z0-9])')


def tells(text):
    """Whether a chat or phone notice is about a parcel: a number of a shape no other number has, or one that fits a
    carrier it names."""
    text = plain(text)
    return bool(SURE.search(text.upper())) or any(carrier(n, '', text) for n in re.findall(r'(?<![\w-])(?=[A-Za-z]*\d)[A-Za-z0-9]{10,30}(?![\w-])', text))


def site_of(site):
    """The carrier that sends from this site, or ''."""
    return next((name for name, (sites, _, _, _) in CARRIERS.items() if site in sites), '')


def named(text):
    """The carriers a text names."""
    return [name for name, (_, words, _, _) in CARRIERS.items() if re.search(words, str(text or ''), re.I)]


def carrier(number, site='', text=''):
    """The one carrier a number belongs to, going by its shape and by who sent the mail or what it names; '' when unsure."""
    number = bare(number)
    fits = [name for name, (_, _, shape, _) in CARRIERS.items() if re.fullmatch(shape, number)]
    sender = site_of(site)
    if sender:
        return sender if sender in fits else ''
    said = [name for name in named(text) if name in fits]
    return said[0] if len(said) == 1 else ''


def link(name, number, site=''):
    """That carrier's page for this parcel, by the form its own public page gives for mail from this site, else ''."""
    page = CARRIERS[name][3].get(site) if name in CARRIERS else None
    number = bare(number)
    return page.format(quote(number)) if page and re.fullmatch(CARRIERS[name][2], number) else ''


class _Links(dict):
    """{the number as compared: (carrier, link)}, asked for by a number that stands somewhere in a link."""

    def get(self, number, default=None):
        return next((v for text, v in self.items() if number and len(number) >= 8 and number in text), default)


def in_mail(body):
    """The links of a mail that are on a carrier's own site, for the numbers they hold."""
    out = _Links()
    for found in _URL.findall(str(body or ''))[:200]:
        url = found.rstrip('.,;:!?*_')
        try:
            parts = urlsplit(url)
            host, plain_host = parts.hostname or '', parts.netloc.casefold() == (parts.hostname or '')
        except ValueError:
            continue
        name = next((n for n, (sites, _, _, _) in CARRIERS.items() if any(host == s or host.endswith('.' + s) for s in sites)), '')
        if name and plain_host:  # no name, password or port in front of or behind the site
            out.setdefault(bare(unquote(parts.path + parts.query + parts.fragment)), (name, url))
    return out
