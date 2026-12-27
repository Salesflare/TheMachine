"""Parcel carriers: which one a tracking number belongs to, and its public page for the owner to open. Plain code, no
request: The Machine never reads a carrier's page itself (their terms allow it to nobody but the one who gets the parcel).

A link needs two things: the number has that carrier's shape, and the mail comes from that carrier or names it. Unsure
gives no link. The link holds the tracking number and nothing else about the owner."""
import re
from urllib.parse import quote

from machine.admin.checks import bare, plain

# name: (its sites, how it is named in mail, the shape of its numbers, its page; None: that page asks for more than the number)
CARRIERS = {
    'bpost': (('bpost.be', 'bpost.cloud', 'bpostgroup.com'), r'\bbpost\b|\bbpack\b', r'3232\d{20}|JJBEA\w{8,20}|[A-Z]{2}\d{9}BE',
              'https://track.bpost.cloud/btr/web/#/search?itemCode={}'),
    'PostNL': (('postnl.nl', 'postnl.be', 'postnl.com'), r'\bpost ?nl\b', r'3S[A-Z0-9]{11,15}|[A-Z]{2}\d{9}NL', None),
    'DHL': (('dhl.com', 'dhl.de', 'dhl.nl', 'dhl.be', 'dhlparcel.nl', 'dhlparcel.be', 'dhlecommerce.nl', 'dhl.pl', 'dhl.es', 'dhl.fr'), r'\bdhl\b',
            r'JJD\d{12,24}|JVGL\d{10,24}|00340434\d{12}|\d{10}|[A-Z]{2}\d{9}DE', 'https://www.dhl.com/global-en/home/tracking/tracking-parcel.html?submit=1&tracking-id={}'),
    'DPD': (('dpd.com', 'dpd.de', 'dpd.be', 'dpd.nl', 'dpd.fr', 'dpd.co.uk', 'dpd.pl', 'dpdgroup.com', 'dpd.ch', 'dpd.at'), r'\bdpd\b', r'\d{14}',
            'https://tracking.dpd.de/status/en_US/parcel/{}'),
    'GLS': (('gls-group.eu', 'gls-group.com', 'gls-netherlands.com', 'gls-belgium.com', 'gls-spain.es', 'gls-italy.com', 'gls-pakete.de'), r'\bgls\b',
            r'\d{11,12}|[A-Z0-9]{8}', 'https://gls-group.eu/EU/en/parcel-tracking?match={}'),
    'UPS': (('ups.com',), r'\bups\b', r'1Z[A-Z0-9]{16}', 'https://www.ups.com/track?tracknum={}'),
    'FedEx': (('fedex.com', 'tnt.com'), r'\bfedex\b', r'\d{12}|\d{15}|\d{20}', 'https://www.fedex.com/fedextrack/?trknbr={}'),
    'USPS': (('usps.com', 'usps.gov'), r'\busps\b', r'9[2-5]\d{18,24}|[A-Z]{2}\d{9}US', 'https://tools.usps.com/go/TrackConfirmAction?tLabels={}'),
    'Royal Mail': (('royalmail.com',), r'\broyal ?mail\b', r'[A-Z]{2}\d{9}GB', 'https://www.royalmail.com/track-your-item#/tracking-results/{}'),
    'Mondial Relay': (('mondialrelay.com', 'mondialrelay.fr', 'mondialrelay.be'), r'\bmondial ?relay\b', r'\d{8}|\d{10}|\d{12}', None),
}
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


def link(name, number):
    """The carrier's public page for this parcel, or '' when it has none that takes the number alone."""
    page = CARRIERS.get(name, (None,) * 4)[3]
    number = bare(number)
    return page.format(quote(number)) if page and re.fullmatch(CARRIERS[name][2], number) else ''
