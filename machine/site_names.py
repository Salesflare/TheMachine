"""A domain read as a company's: its registrable part, a name to show for it and its website."""
import re

LAYER = 0  # domains, plain code (a leaf)

SECOND_LEVEL = {'co', 'com', 'net', 'org', 'ac', 'gov', 'edu', 'ltd', 'plc', 'or', 'ne', 'gv'}

# where anyone puts up a page of their own: a page there is not the company whose name is in the address
ANYONES = ('sites.google.com', 'docs.google.com', 'script.google.com', 'forms.gle', 'storage.googleapis.com', 'github.io', 'gitlab.io', 'vercel.app', 'netlify.app',
           'pages.dev', 'workers.dev', 'web.app', 'firebaseapp.com', 'herokuapp.com', 'blogspot.com', 'wixsite.com', 'weebly.com', 'notion.site', 'sharepoint.com',
           'forms.office.com', 'cloudfront.net', 'amazonaws.com', 'azurewebsites.net', 'windows.net')


def registrable(domain):
    """The company's own domain for an address's domain: eu.example.com and team.example.com are example.com
    (example.co.uk keeps its three parts)."""
    labels = str(domain or '').strip('.').lower().split('.')
    keep = 3 if len(labels) >= 3 and labels[-2] in SECOND_LEVEL and len(labels[-1]) == 2 else 2
    return '.'.join(labels[-keep:])


def own_site(host):
    """Whether a page at this address is that company's own: a name, and not a place where anyone puts up pages."""
    host = str(host or '').lower().rstrip('.')
    return '.' in host and not re.fullmatch(r'[\d.]+', host) and ':' not in host and not any(host == a or host.endswith('.' + a) for a in ANYONES)


def readable_name(domain):
    """A name to show for an organization known only by its domain: "Remy" for remy.be, "Blue Fox" for blue-fox.io,
    "KBC" for kbc.be (no vowels: an acronym)."""
    label = registrable(str(domain or '').strip().lower().removeprefix('www.')).split('.')[0]
    words = [w for w in re.split(r'[-_]+', label) if w]
    if not words:
        return str(domain or '')
    return ' '.join(w.upper() if not re.search(r'[aeiouy0-9]', w) else w[:1].upper() + w[1:] for w in words)


def website(domain):
    """The website an email domain stands for: its own registrable domain (mail.remy.be is remy.be)."""
    return 'https://' + registrable(str(domain or '').strip().lower().removeprefix('www.'))
