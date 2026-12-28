"""Organization data from an enrichment service, looked up by domain.

Works with any service that answers GET <url with the domain> with JSON about the company: a preset
(apollo, peopledatalabs, hunter) or your own url template with {domain} and {key}, and headers that can
use {key} too. The key is read from a file or an environment variable, never stored in the config.
Only organization domains from the graph are sent (never free-mail or the owner's own domains), a few
at a time, each looked up again after REFRESH_DAYS: first those of people the owner writes with both ways or
meets, never those only cold outreach, newsletters or no-reply senders come from (see due). What comes back is
normalized to a small profile (industry, size, location, founded, about, links, logo) that the graph, reviews and
preparations show next to the organization; it describes the company, never what it is to the owner. An answer about
another company (the service matched a page that merely sits on the domain) is dropped, as if nothing was found.
Work contacts are looked up too, on their own budget, with `people_url` (see people_due)."""
from __future__ import annotations

import datetime as dt
import functools
import hashlib
import heapq
import http.client
import ipaddress
import itertools
import json
import os
import re
import socket
import sqlite3
import ssl
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

from machine import change_log
from machine import feature_flags
from machine import grant_history
from machine import phone_numbers
from machine import security_levels
import timeutil
from machine import folding, forgotten_people, mail_senders, people_names
from machine.birth_dates import birthday_value
from machine.sources import detail_rules, detail_sources
from machine.site_names import readable_name, registrable, SECOND_LEVEL, website  # noqa: F401 (handed out as enrichment.<name> too)

REFRESH_DAYS = 90
RETRY_HOURS = 24        # after an error (timeout, rate limit)
PER_PASS = 5
PER_DAY = 50
# Paired with the Network, a self-hosted Machine gets hosted's organization budget (the control plane's 1,000 a day).
PAIRED_PER_PASS = 50
PAIRED_PER_DAY = 1000
# A lookup that found the organization but brought no logo (hosted lookups before 2026-10-23 never passed one on) is
# asked once more after LOGO_RETRY_DAYS, a few per pass after everything else that is due (logo_retries_due).
LOGO_RETRY_DAYS = 7
LOGO_RETRIES_PER_PASS = 5
# Countries from Salesflare's lead API came from its country_code, which often names another country than the company's
# address (org_country). Organizations found before this code first ran on the Machine, with a country, are looked up
# once more, a few per pass after everything else that is due (country_rechecks_due), within the same daily budget.
COUNTRY_RECHECKS_PER_PASS = 5
PRESETS = {
    'apollo': {'url': 'https://api.apollo.io/api/v1/organizations/enrich?domain={domain}', 'headers': {'X-Api-Key': '{key}'}},
    'peopledatalabs': {'url': 'https://api.peopledatalabs.com/v5/company/enrich?website={domain}', 'headers': {'X-Api-Key': '{key}'},
                       'people_url': 'https://api.peopledatalabs.com/v5/person/enrich?email={email}'},
    'hunter': {'url': 'https://api.hunter.io/v2/companies/find?domain={domain}&api_key={key}',
               'people_url': 'https://api.hunter.io/v2/people/find?email={email}&api_key={key}'},
}
# Where common services keep each field; the first one present wins. A config "fields" map adds its own paths first.
FIELDS = {
    'name': ['name', 'display_name', 'legalName', 'legal_name'],
    'industry': ['industry', 'category.industry', 'industries.0', 'category.sector'],
    'employees': ['employees_num', 'employee_count', 'estimated_num_employees', 'metrics.employees', 'employees'],
    'size': ['size', 'employee_range', 'metrics.employeesRange', 'employees_range'],
    'founded': ['founded', 'founded_year', 'foundedYear', 'year_founded'],
    'location': ['headquarters', 'location.name', 'location.locality', 'location.city', 'geo.city', 'city'],
    'country': ['location.country_code', 'location.country', 'geo.countryCode', 'country'],
    'about': ['about_us', 'description', 'summary', 'short_description', 'seo_description', 'overview'],
    'linkedin_url': ['linkedin_url', 'linkedin.url', 'linkedin.handle', 'linkedin'],
    'website': ['website', 'website_url', 'url', 'domain'],
    'type': ['type', 'company_type', 'ownership'],
    'logo': ['logo', 'logo_url', 'logoUrl', 'image_url', 'logo.url', 'image'],
    'specialties': ['specialties'],  # a list: its first SPECIALTIES short ones (specialties())
}
SPECIALTIES, SPECIALTY_CHARS = 5, 60
LEADAPI = 'https://leadapi.salesflare.com'
LOGO = re.compile(r'https://[A-Za-z0-9.-]{1,200}\.[A-Za-z]{2,}(?::\d{2,5})?/[^\s"\'<>\\]{0,500}')
WRAPPERS = ('organization', 'company', 'data', 'result')


class EnrichmentError(Exception):
    pass


def settings(config):
    """The enrichment settings with a preset filled in, or None when it isn't set up."""
    raw = config.get('enrichment')
    if not isinstance(raw, dict) or raw.get('enabled') is False:
        return None
    merged = {**PRESETS.get(str(raw.get('provider') or '').lower(), {}), **{k: v for k, v in raw.items() if v not in (None, '')}}
    if not merged.get('people_url') and str(merged.get('url') or '').startswith(LEADAPI + '/enrich/companies?'):
        merged['people_url'] = LEADAPI + '/enrich/people?name={name}&domain={domain}'  # Salesflare's lead API knows people too
    return merged if merged.get('url') and '{domain}' in merged['url'] else None


def key(cfg):
    if cfg.get('key_env') and os.environ.get(cfg['key_env']):
        return os.environ[cfg['key_env']].strip()
    if cfg.get('key_file'):
        path = Path(os.path.expanduser(cfg['key_file']))
        directory = os.environ.get('CREDENTIALS_DIRECTORY')  # systemd LoadCredential, when used
        if directory and (Path(directory) / path.name).exists():
            path = Path(directory) / path.name
        return path.read_text().strip()
    return ''


def value(data, path):
    for part in path.split('.'):
        if isinstance(data, list) and part.isdigit():
            data = data[int(part)] if int(part) < len(data) else None
        elif isinstance(data, dict):
            data = data.get(part)
        else:
            return None
    return data


def normalise(data, fields=None):
    """A small profile from whatever shape the service returns; None when it found nothing."""
    if isinstance(data, list):
        data = data[0] if data else None
    for wrapper in WRAPPERS:
        if isinstance(data, dict) and isinstance(data.get(wrapper), dict):
            data = data[wrapper]
            break
    if not isinstance(data, dict):
        return None
    profile = {}
    for field, paths in FIELDS.items():
        for path in list((fields or {}).get(field) or []) + paths:
            found = value(data, path)
            if field == 'specialties':
                if kept := specialties(found):
                    profile[field] = kept
                    break
                continue
            if found in (None, '', [], {}) or isinstance(found, (dict, list)):
                continue
            if field == 'logo':
                if not isinstance(found, str) or not LOGO.fullmatch(found.strip()):
                    continue  # only a plain https address; the dashboard loads it as an image, nothing else
                profile[field] = found.strip()
                break
            if field in ('employees', 'founded'):
                try:
                    found = int(found)
                except (TypeError, ValueError):
                    continue
            else:
                found, limit = ' '.join(str(found).split()), 300 if field == 'about' else 120
                if len(found) > limit:
                    found = found[:limit - 1].rsplit(' ', 1)[0].rstrip(',.;:') + '…'
            if field == 'linkedin_url' and not found.startswith('http'):
                found = 'https://www.linkedin.com/company/' + found.strip('/').rsplit('/', 1)[-1]
            if field == 'country' and path == 'location.country_code':
                found = org_country(data, found)
            profile[field] = found
            break
    if 'country' not in profile and org_country(data, None):
        profile['country'] = org_country(data, None)
    return profile if profile.get('name') or profile.get('industry') or profile.get('about') else None


# Country names (and common other names) to their two letters, for an organization's address. Names only: a bare "CA"
# could be California as well as Canada.
COUNTRY_NAMES = (
    'af:afghanistan;al:albania;dz:algeria;ad:andorra;ao:angola;ar:argentina;am:armenia;au:australia;at:austria;'
    'az:azerbaijan;bs:bahamas;bh:bahrain;bd:bangladesh;bb:barbados;by:belarus;be:belgium;bz:belize;bj:benin;bt:bhutan;'
    'bo:bolivia;ba:bosnia and herzegovina;bw:botswana;br:brazil;bn:brunei;bg:bulgaria;bf:burkina faso;bi:burundi;'
    'kh:cambodia;cm:cameroon;ca:canada;cv:cape verde;td:chad;cl:chile;cn:china;co:colombia;cr:costa rica;'
    'ci:ivory coast;ci:cote d ivoire;hr:croatia;cu:cuba;cy:cyprus;cz:czech republic;cz:czechia;dk:denmark;dj:djibouti;'
    'do:dominican republic;ec:ecuador;eg:egypt;sv:el salvador;ee:estonia;et:ethiopia;fj:fiji;fi:finland;fr:france;'
    'ga:gabon;gm:gambia;ge:georgia;de:germany;gh:ghana;gr:greece;gt:guatemala;gn:guinea;gy:guyana;ht:haiti;'
    'hn:honduras;hk:hong kong;hu:hungary;is:iceland;in:india;id:indonesia;ir:iran;iq:iraq;ie:ireland;il:israel;'
    'it:italy;jm:jamaica;jp:japan;jo:jordan;kz:kazakhstan;ke:kenya;kr:south korea;kr:korea;kr:republic of korea;'
    'xk:kosovo;kw:kuwait;kg:kyrgyzstan;la:laos;lv:latvia;lb:lebanon;ls:lesotho;lr:liberia;ly:libya;li:liechtenstein;'
    'lt:lithuania;lu:luxembourg;mo:macau;mo:macao;mg:madagascar;mw:malawi;my:malaysia;mv:maldives;ml:mali;mt:malta;'
    'mr:mauritania;mu:mauritius;mx:mexico;md:moldova;mc:monaco;mn:mongolia;me:montenegro;ma:morocco;mz:mozambique;'
    'mm:myanmar;na:namibia;np:nepal;nl:netherlands;nl:the netherlands;nl:holland;nz:new zealand;ni:nicaragua;'
    'ne:niger;ng:nigeria;mk:north macedonia;mk:macedonia;no:norway;om:oman;pk:pakistan;ps:palestine;pa:panama;'
    'pg:papua new guinea;py:paraguay;pe:peru;ph:philippines;pl:poland;pt:portugal;pr:puerto rico;qa:qatar;ro:romania;'
    'ru:russia;ru:russian federation;rw:rwanda;sa:saudi arabia;sn:senegal;rs:serbia;sc:seychelles;sl:sierra leone;'
    'sg:singapore;sk:slovakia;si:slovenia;so:somalia;za:south africa;es:spain;lk:sri lanka;sd:sudan;sr:suriname;'
    'se:sweden;ch:switzerland;sy:syria;tw:taiwan;tj:tajikistan;tz:tanzania;th:thailand;tg:togo;tt:trinidad and tobago;'
    'tn:tunisia;tr:turkey;tr:turkiye;tm:turkmenistan;ug:uganda;ua:ukraine;ae:united arab emirates;ae:uae;'
    'gb:united kingdom;gb:uk;gb:great britain;gb:england;gb:scotland;gb:wales;gb:northern ireland;us:united states;'
    'us:united states of america;us:usa;us:us;uy:uruguay;uz:uzbekistan;ve:venezuela;vn:vietnam;vn:viet nam;ye:yemen;'
    'zm:zambia;zw:zimbabwe;gi:gibraltar;je:jersey;gg:guernsey;im:isle of man;ky:cayman islands;bm:bermuda;cw:curacao')
# The regions an address or headquarters may end with instead of its country: US states, Canadian provinces and
# Australian states.
REGION_NAMES = (
    'us:alabama;us:alaska;us:arizona;us:arkansas;us:california;us:colorado;us:connecticut;us:delaware;us:florida;'
    'us:georgia;us:hawaii;us:idaho;us:illinois;us:indiana;us:iowa;us:kansas;us:kentucky;us:louisiana;us:maine;'
    'us:maryland;us:massachusetts;us:michigan;us:minnesota;us:mississippi;us:missouri;us:montana;us:nebraska;'
    'us:nevada;us:new hampshire;us:new jersey;us:new mexico;us:new york;us:north carolina;us:north dakota;us:ohio;'
    'us:oklahoma;us:oregon;us:pennsylvania;us:rhode island;us:south carolina;us:south dakota;us:tennessee;us:texas;'
    'us:utah;us:vermont;us:virginia;us:washington;us:west virginia;us:wisconsin;us:wyoming;us:district of columbia;'
    'us:washington dc;us:washington d c;ca:ontario;ca:quebec;ca:british columbia;ca:alberta;ca:manitoba;'
    'ca:saskatchewan;ca:nova scotia;ca:new brunswick;ca:newfoundland and labrador;ca:prince edward island;'
    'au:new south wales;au:queensland;au:victoria;au:western australia;au:south australia;au:tasmania;'
    'au:australian capital territory')
COUNTRIES, REGIONS = ({name: code for code, name in (pair.split(':') for pair in names.split(';'))}
                      for names in (COUNTRY_NAMES, REGION_NAMES))


def place_name(text):
    """A place as the tables above spell it: lower case, no accents, digits or punctuation ("Québec H2X 1Y4": quebec)."""
    import unicodedata
    text = unicodedata.normalize('NFKD', str(text or '')).encode('ascii', 'ignore').decode().casefold()
    return ' '.join(re.sub(r'[^a-z]+', ' ', text).split())


def place_country(place, region=None):
    """The country a place's last parts name ("1 Main St, Springfield, Illinois 62701, United States": us), else None.
    A region with a postal code is that region, not a country of the same name ("Atlanta, Georgia 30301")."""
    for part in reversed(str(place or '').split(',')[-3:]):
        name, numbered = place_name(part), bool(re.search(r'\d', part))
        if name in COUNTRIES and not (numbered and name in REGIONS):
            return COUNTRIES[name]
        if name in REGIONS:
            return REGIONS[name]
    return REGIONS.get(place_name(region)) if region else None


def org_country(data, code):
    """An organization's country (two lower-case letters) from Salesflare's lead API answer: the one its address names,
    else its state or headquarters. Its country_code only when they say nothing: it often names another country than
    the address (an address in the United States came with gb)."""
    location = data.get('location') if isinstance(data.get('location'), dict) else {}
    found = place_country(location.get('address'), location.get('state')) or place_country(data.get('headquarters'))
    if found:
        return found
    code = str(code or '').strip().lower()
    return code if re.fullmatch(r'[a-z]{2}', code) else None


def specialties(found):
    """What an organization says it does best ("Cloud Computing", "AI"): its first SPECIALTIES short ones, once each."""
    out = []
    for item in found if isinstance(found, list) else ():
        text = ' '.join(item.split()) if isinstance(item, str) else ''
        if text and len(text) <= SPECIALTY_CHARS and text.casefold() not in {o.casefold() for o in out}:
            out.append(text)
        if len(out) == SPECIALTIES:
            break
    return out


def answer(cfg, url, secret, timeout):
    """The raw answer from the owner's own configured service, None for not found. Errors never carry the key or url."""
    headers = {'Accept': 'application/json', 'User-Agent': 'the-machine/1 (+https://themachine.computer)'}
    headers.update({k: str(v).replace('{key}', secret) for k, v in (cfg.get('headers') or {}).items()})
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=timeout) as response:
            return response.read(2_000_000)
    except urllib.error.HTTPError as error:
        error.close()
        if error.code in (404, 422):
            return None
        raise EnrichmentError({401: 'the service rejected the key', 403: 'the service refused (key or plan)',
                               429: 'rate limited'}.get(error.code, f'HTTP {error.code}')) from None
    except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException) as error:
        raise EnrichmentError('unreachable: ' + type(getattr(error, 'reason', error)).__name__) from None


def fetch(cfg, domain, timeout=15):
    """The profile for one domain, None when the service doesn't know it. Errors never carry the key or url."""
    secret = key(cfg)
    if not secret and ('{key}' in cfg['url'] or '{key}' in json.dumps(cfg.get('headers') or {})):
        raise EnrichmentError('no key: set key_file or key_env in enrichment')
    url = cfg['url'].replace('{domain}', urllib.parse.quote(domain)).replace('{key}', urllib.parse.quote(secret))
    body = answer(cfg, url, secret, timeout)
    if body is None:
        return None
    try:
        profile = normalise(json.loads(body or b'null'), cfg.get('fields'))
    except ValueError:
        raise EnrichmentError('the answer was not JSON') from None
    return usable(domain, profile) if profile else profile


# Domains where anyone gets a site, a page or a mailbox: never a company's own domain or website. A service that matched
# google.com by a company's sites.google.com page answered with that company (a Google Gemini mail made google.com an
# organization, which then showed a small Brazilian network firm's facts).
SHARED_HOSTS = {'google.com', 'sites.google.com', 'business.site', 'github.io', 'gitlab.io', 'notion.site', 'wixsite.com',
                'wordpress.com', 'blogspot.com', 'weebly.com', 'squarespace.com', 'webflow.io', 'netlify.app', 'vercel.app',
                'herokuapp.com', 'pages.dev', 'carrd.co', 'godaddysites.com', 'myshopify.com', 'jimdosite.com', 'substack.com',
                'medium.com', 'linktr.ee', 'about.me', 'facebook.com', 'instagram.com', 'linkedin.com', 'x.com', 'twitter.com',
                'youtube.com', 'bit.ly', 'framer.website', 'framer.ai', 'site123.me', 'strikingly.com', 'tumblr.com'}


def host_of(text):
    """The host in a domain or website address ("https://www.acme.com/about" is acme.com)."""
    text = str(text or '').strip().lower()
    return (urllib.parse.urlsplit(text if '://' in text else 'https://' + text).hostname or '').removeprefix('www.')


def shared_host(domain):
    """A domain (or website) on a shared host or a mail provider: no company's own (see SHARED_HOSTS, FREEMAIL)."""
    host = host_of(domain)
    return bool(host) and (host in SHARED_HOSTS or registrable(host) in SHARED_HOSTS or host in people_names.FREEMAIL
                           or registrable(host) in people_names.FREEMAIL or bool(FREEMAIL.match(host)))


def usable(domain, profile):
    """A looked-up profile as it may be shown for this domain: None for a shared host's domain or an answer about
    another company; a website on a shared host is left out (the domain's own website shows instead), and so is
    LinkedIn's stock logo for a company without one (its own site's icon shows instead, site_logos_step)."""
    if not isinstance(profile, dict) or not profile or shared_host(domain) or another_company(profile, domain):
        return None
    if profile.get('website') and shared_host(profile['website']):
        profile = {k: v for k, v in profile.items() if k != 'website'}
    if isinstance(profile.get('logo'), str) and placeholder(profile['logo']):
        profile = {k: v for k, v in profile.items() if k != 'logo'}
    return profile


def another_company(profile, domain):
    """True when the answer is about some other company: its website is not this domain's home page (a blog post, a
    form, a page on a hosting subdomain) and its name has nothing in common with the domain. Services match by the
    website a company page lists, so a one-person page that links to someone's article gets that company's domain.
    A website on the home page, or a name that shares a word with the domain, is trusted; never for a shared host's
    domain (google.com is no company that has a sites.google.com page)."""
    if shared_host(domain):
        return True
    site = str(profile.get('website') or '').strip().lower()
    if not site:
        return False
    parts = urllib.parse.urlsplit(site if '://' in site else 'https://' + site)
    host = (parts.hostname or '').removeprefix('www.')
    if host == domain.removeprefix('www.') and re.fullmatch(r'/?(?:[a-z]{2}(?:[-_][a-z]{2})?/?)?', parts.path or ''):
        return False
    label = re.sub(r'[^a-z0-9]', '', domain.split('.')[0])
    name = str(profile.get('name') or '').lower()
    squashed = re.sub(r'[^a-z0-9]', '', name)
    words = [w for w in re.findall(r'[a-z0-9]+', name) if len(w) >= 3]
    return not (label and squashed and (label in squashed or squashed in label or any(w in label for w in words)))


# Free mail beyond the graph's own list (any country's Yahoo, Outlook, ...): a person's address there says nothing
# about a company. And sender subdomains that only send campaigns (news.brand.com, email.brand.com).
FREEMAIL = re.compile(r'^(?:[\w-]+\.)*(?:g(?:oogle)?mail|hotmail|outlook|live|msn|yahoo|ymail|rocketmail|icloud|aol|proton(?:mail)?|'
                      r'gmx|yandex|mail|zoho|fastmail|tutanota|tuta|qq|163|126|naver|libero|wanadoo|laposte|t-online|seznam|'
                      r'telenet|skynet|proximus|scarlet|pandora|ziggo|kpnmail|xs4all|btinternet|comcast|sbcglobal|bigpond)'
                      r'\.(?:[a-z]{2,3}|co\.[a-z]{2}|com\.[a-z]{2})$')
MARKETING = re.compile(r'^(?:e|em|email|emails|mail|mailer|mailing|news|newsletter|newsletters|marketing|mkt|campaign|campaigns|'
                       r'info|updates?|notifications?|notify|alerts?|bounces?|reply|send|sender|go|t|click|links?|crm|hs|hubspot|'
                       r'mc|mg|sg|smtp|out|outbound|engage|promo|offers?|deals)\d*\.[\w-]+\.[a-z.]{2,8}$')


def worth(domain, people):
    """How much a look-up is worth for one organization, from what the graph says about its people: 0 only for free
    mail and campaign sender subdomains, which are no company. Someone the owner writes with both ways or meets counts
    most, someone the owner only wrote to a little; an organization whose people only wrote in (cold outreach), were
    only copied or only send no-reply mail still gets looked up, last, within the day's budget."""
    if not domain or domain in people_names.FREEMAIL or FREEMAIL.match(domain) or MARKETING.match(domain) or shared_host(domain):
        return 0
    score = 0
    for info in people:
        addresses = [i.split(':', 1)[1] for i in info.get('identifiers') or [] if str(i).startswith('email:') and str(i).endswith('@' + domain)]
        if addresses and all(mail_senders.bulk(a) for a in addresses):
            continue  # no-reply, newsletters, notifications
        wrote, heard, met = (int(info.get(k) or 0) for k in ('wrote', 'heard', 'met'))
        if met or (wrote and heard):
            score += 3
        elif wrote:
            score += 1
    return score or 0.5


def due(db, now, limit, countries=True):
    """Organization domains from the graph that were never looked up or are due again, those worth it most first
    (people the owner writes with both ways or meets, then the strongest); never ones only cold outreach, bulk
    senders or free mail come from. A paying customer is always worth it. countries: also the one-time re-check of
    countries from the lead API (country_rechecks_due); off for a Machine with another service."""
    current = dt.datetime.fromisoformat(now)
    fresh = (current - dt.timedelta(days=REFRESH_DAYS)).isoformat()
    retry = (current - dt.timedelta(hours=RETRY_HOURS)).isoformat()
    # every website of an organization with several (crm: "Same organization as…")
    rows = db.execute("SELECT n.id,d.value domain,n.strength,json_extract(n.info,'$.paying') paying FROM graph_nodes n,"
                      "json_each(coalesce(json_extract(n.info,'$.domains'),json_array(json_extract(n.info,'$.domain')))) d "
                      "LEFT JOIN org_profiles p ON p.domain=d.value "
                      # history never makes a look-up (machine/store/graph_history.py): info.live is set only when history
                      # counts in the node, and 0 when only history does; one the owner made is theirs to look up
                      "WHERE n.kind='org' AND d.value IS NOT NULL AND (coalesce(json_extract(n.info,'$.live'),1)>0 OR json_extract(n.info,'$.manual')) "
                      "AND (p.domain IS NULL OR (p.status NOT IN ('error','wrong') AND p.fetched_at<?) OR (p.status='error' AND p.fetched_at<?))",
                      (fresh, retry)).fetchall()
    if limit <= 0:
        return []
    if not rows:
        return retries_due(db, now, [], limit, countries)
    people = {}
    for org, info in db.execute("SELECT l.b,n.info FROM graph_links l JOIN graph_nodes n ON n.id=l.a WHERE l.kind='member' AND n.kind='person'"):
        try:
            people.setdefault(org, []).append(json.loads(info or '{}'))
        except ValueError:
            continue
    ranked = []
    for org, domain, strength, paying in rows:
        score = worth(domain, people.get(org, []))
        if paying and domain and not FREEMAIL.match(domain) and not shared_host(domain):
            score += 3
        if score:
            ranked.append((-score, -(strength or 0), domain))
    picked = [domain for _, _, domain in sorted(ranked)[:limit]]
    return retries_due(db, now, picked, limit, countries)


def retries_due(db, now, picked, limit, countries):
    """What is due beyond the normal refresh, after `picked`: a logo asked for once more, then a country re-checked."""
    picked = picked + logo_retries_due(db, now, min(LOGO_RETRIES_PER_PASS, limit - len(picked)), picked)
    if countries:
        picked += country_rechecks_due(db, now, min(COUNTRY_RECHECKS_PER_PASS, limit - len(picked)), picked)
    return picked


def logo_tables(db):
    db.execute('CREATE TABLE IF NOT EXISTS org_logo_retries(domain TEXT PRIMARY KEY,asked_at TEXT NOT NULL)')


def logo_retries_due(db, now, limit, skip=()):
    """Organizations looked up more than LOGO_RETRY_DAYS ago that were found without a logo and not asked again for
    one yet, strongest first; not when the owner set or took off the picture themselves. A logo found then wins over
    the icon from its own site (site_logos_step)."""
    if limit <= 0:
        return []
    logo_tables(db)
    before = (dt.datetime.fromisoformat(now) - dt.timedelta(days=LOGO_RETRY_DAYS)).isoformat()
    rows = db.execute("SELECT p.domain,max(n.strength) s FROM graph_nodes n,"
                      "json_each(coalesce(json_extract(n.info,'$.domains'),json_array(json_extract(n.info,'$.domain')))) d "
                      "JOIN org_profiles p ON p.domain=d.value WHERE n.kind='org' AND p.status='found' AND json_extract(p.profile,'$.logo') IS NULL AND p.fetched_at<? "
                      "AND NOT EXISTS(SELECT 1 FROM org_logo_retries r WHERE r.domain=p.domain) "
                      "AND NOT EXISTS(SELECT 1 FROM org_edits e WHERE e.domain=p.domain AND json_type(e.fields,'$.logo') IS NOT NULL) "
                      "GROUP BY p.domain ORDER BY s DESC,p.domain LIMIT ?", (before, limit + len(skip))).fetchall()
    return [r[0] for r in rows if r[0] not in skip][:limit]


def country_rechecks_due(db, now, limit, skip=()):
    """Organizations found with a country before this code first ran here (enrich_prefs 'country_recheck', set then),
    strongest first: looked up once more, since that country came from the lead API's country_code. A look-up moves
    fetched_at past the start, so each is asked once. CROSS JOIN keeps the graph's organizations as the outer loop:
    left to the planner, it can scan every profile and re-read the graph for each one, for a minute on a big graph.
    The start is written after the read, so the write lock it takes is not held during it."""
    if limit <= 0:
        return []
    start = pref(db, 'country_recheck')
    rows = db.execute("SELECT p.domain,max(n.strength) s FROM graph_nodes n "
                      "CROSS JOIN json_each(coalesce(json_extract(n.info,'$.domains'),json_array(json_extract(n.info,'$.domain')))) d "
                      "CROSS JOIN org_profiles p ON p.domain=d.value WHERE n.kind='org' AND p.status='found' AND p.fetched_at<? "
                      "AND json_extract(p.profile,'$.country') IS NOT NULL "
                      "GROUP BY p.domain ORDER BY s DESC,p.domain LIMIT ?", (start or now, limit + len(skip))).fetchall()
    if start is None:
        set_pref(db, 'country_recheck', now)
    return [r[0] for r in rows if r[0] not in skip][:limit]


def save(db, domain, status, profile, now):
    """Stores a look-up. A domain the owner marked as the wrong company keeps that mark. Every answer is checked here
    (usable), also one the hosting agent brings from the control plane's cache. An answer that replaces one found
    without a logo more than LOGO_RETRY_DAYS ago uses up that organization's one ask for a logo."""
    if status == 'found':
        profile = usable(domain, profile)
        status = 'found' if profile else 'none'
    if status != 'error':
        before = (dt.datetime.fromisoformat(now) - dt.timedelta(days=LOGO_RETRY_DAYS)).isoformat()
        if db.execute("SELECT 1 FROM org_profiles WHERE domain=? AND status='found' AND json_extract(profile,'$.logo') IS NULL "
                      "AND fetched_at<?", (domain, before)).fetchone():
            logo_tables(db)
            db.execute('INSERT OR IGNORE INTO org_logo_retries(domain,asked_at) VALUES(?,?)', (domain, now))
        if details_on(db):  # what the last look-up said, kept first
            change_log.replace(db, 'org_profiles', (domain,), json.dumps(profile) if profile else None, now, 'lookup')
    db.execute('INSERT INTO org_profiles(domain,status,profile,fetched_at) VALUES(?,?,?,?) '
               "ON CONFLICT(domain) DO UPDATE SET status=excluded.status,profile=CASE WHEN excluded.status='error' THEN org_profiles.profile ELSE excluded.profile END,fetched_at=excluded.fetched_at "
               "WHERE org_profiles.status!='wrong'",
               (domain, status, json.dumps(profile) if profile else None, now))


def fill_org(db, domain, org, now):
    """An organization's profile from a person look-up that brought their company's along: saved as if its own
    look-up found it (save, through usable), so it needs none. Only where nothing fresher is kept: never over a profile
    found less than REFRESH_DAYS ago, a later one, or a company the owner marked wrong. True when saved."""
    org = {k: v for k, v in org.items() if k in FIELDS} if isinstance(org, dict) else None
    org = usable(domain, org) if org else None
    if not org or not (org.get('name') or org.get('industry') or org.get('about')):
        return False
    fresh = (dt.datetime.fromisoformat(now) - dt.timedelta(days=REFRESH_DAYS)).isoformat()
    row = db.execute('SELECT status,fetched_at FROM org_profiles WHERE domain=?', (domain,)).fetchone()
    if row and (row[0] == 'wrong' or row[1] > now or (row[0] == 'found' and row[1] >= fresh)):
        return False
    save(db, domain, 'found', org, now)
    day, _, count = (pref(db, 'org_fills') or '').partition(' ')  # not a look-up: kept out of the day's budget (step)
    set_pref(db, 'org_fills', f'{now[:10]} {int(count) + 1 if day == now[:10] and count.isdigit() else 1}')
    return True


def step(connect, config, now, per_pass=None, paired=False):
    """Look up a few organizations. Returns how many got a profile; stops at the first service error. Paired with the
    Network: hosted's budget (PAIRED_PER_DAY, PAIRED_PER_PASS) unless per_day says otherwise."""
    cfg = settings(config)
    if not cfg:
        return 0
    per_pass = per_pass or (PAIRED_PER_PASS if paired else PER_PASS)
    with connect() as db:
        today = now[:10]
        used = db.execute("SELECT count(*) FROM org_profiles WHERE substr(fetched_at,1,10)=? AND status!='wrong'", (today,)).fetchone()[0]
        day, _, filled = (pref(db, 'org_fills') or '').partition(' ')
        used -= int(filled) if day == today and filled.isdigit() else 0  # filled in from people's look-ups (fill_org)
        domains = due(db, now, max(0, min(per_pass, int(cfg.get('per_day') or (PAIRED_PER_DAY if paired else PER_DAY)) - used)),
                      countries=str(cfg['url']).startswith(LEADAPI + '/'))
    found = 0
    for domain in domains:
        try:
            profile = fetch(cfg, domain)
        except EnrichmentError:
            with connect() as db:
                save(db, domain, 'error', None, now)
            raise
        with connect() as db:
            save(db, domain, 'found' if profile else 'none', profile, now)
        found += bool(profile)
    return found


def summary(profile):
    """One short line: "Software Development, 2-10 people, Antwerp, founded 2014"."""
    if not profile:
        return ''
    size = profile.get('size') or (str(profile['employees']) if profile.get('employees') else '')
    bits = [profile.get('industry'), size and (size + ' people'), profile.get('location'), profile.get('founded') and f"founded {profile['founded']}"]
    return ', '.join(str(b) for b in bits if b)


def status(db, config):
    cfg = settings(config)
    counts = dict(db.execute('SELECT status,count(*) FROM org_profiles GROUP BY status').fetchall())
    last = db.execute("SELECT domain,fetched_at FROM org_profiles WHERE status='error' ORDER BY fetched_at DESC LIMIT 1").fetchone()
    host = urllib.parse.urlsplit(cfg['url']).hostname if cfg else None
    return {'service': host, 'found': counts.get('found', 0), 'unknown': counts.get('none', 0), 'errors': counts.get('error', 0),
            'last_error_at': last[1] if last else None, 'refresh_days': REFRESH_DAYS}


def lookup(connect, config, domain, now):
    """One domain now (assistant enrich <domain>): looked up, saved, returned."""
    cfg = settings(config)
    if not cfg:
        raise EnrichmentError('Enrichment is not set up: add "enrichment" to the config (see README, Enrichment)')
    domain = re.sub(r'^(?:https?://)?(?:www\.)?', '', str(domain or '').strip().lower()).split('/')[0]
    if not re.fullmatch(r'[a-z0-9.-]+\.[a-z]{2,}', domain):
        raise EnrichmentError('Give a domain, like globex.com')
    profile = fetch(cfg, domain)
    with connect() as db:
        # not a change: a look-up set aside as another company's holds nothing
        db.execute("DELETE FROM org_profiles WHERE domain=? AND status='wrong'", (domain,))  # asked for by name: the owner wants it again
        save(db, domain, 'found' if profile else 'none', profile, now)
    return {'domain': domain, 'profile': profile}


# People: everyone in the graph with a full name and a company email address, looked up the same way, on their own
# budget. Only the technical skips, where a look-up can't work or would be wrong: no full name, only free mail (no
# company to look in), a shared inbox or a no-reply sender. The owner's own colleagues are looked up too, at the
# owner's own domain. What comes back is cut down to what the dashboard shows: job title, company, a photo (https
# only), a LinkedIn address and city and country, and when the service has them, their about text (ABOUT_CHARS), when
# they started in their current role and their two roles before it (career). Kept on this Machine only (person_profiles).
# An answer that brings their company's whole profile along (Salesflare's lead API does) fills in that organization
# too (fill_org), so it needs no look-up of its own.
PEOPLE_PER_PASS = 5
PEOPLE_PER_DAY = 50
# A self-hosted Machine paired with the Network gets what a hosted one gets: 3,000 a day, 25 a pass (every ten minutes).
PAIRED_PEOPLE_PER_DAY = 3000
PAIRED_PEOPLE_PER_PASS = 200  # a pass every ten minutes: a backfill of a few thousand people takes hours, not a day
PERSON_FIELDS = {
    'title': ['position', 'job_title', 'title', 'employment.title', 'experience.0.position', 'experience.0.title'],
    'company': ['company.name', 'job_company_name', 'employment.name', 'organization.name', 'experience.0.company.name'],
    'company_domain': ['company.domain', 'job_company_website', 'employment.domain', 'organization.primary_domain', 'company.website'],
    'photo': ['image_url', 'photo_url', 'avatar', 'picture', 'profile_pic_url', 'photo'],
    'linkedin_url': ['linkedin_url', 'linkedin.url', 'linkedin.handle', 'linkedin_username', 'linkedin'],
    'city': ['location.city', 'location_locality', 'geo.city', 'city'],
    'country': ['location.country_code', 'location_country', 'geo.countryCode', 'geo.country', 'country'],
    'about': ['about_me'],
}
ABOUT_CHARS = 300
# Their about text and role history: read at view time (more_about), never copied into the graph.
PERSON_MORE = ('about', 'since', 'before')
PREVIOUS_ROLES = 2
MONTHS = ('jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec')
PERSON_NAME =['name', 'full_name', 'name.fullName', 'fullName']  # only to check it is the same person; never kept
PERSON_WRAPPERS = ('person', 'data', 'result')
LINKEDIN = re.compile(r'https://(?:[a-z]{2,3}\.)?linkedin\.com/in/[A-Za-z0-9_%-]{2,100}/?')


def people_on(db):
    """The owner's Settings switch, Look up work contacts: on unless turned off, and never in a Careful Work Fleet."""
    return security_levels.people_lookup(db)


def pref(db, key):
    """A kept setting or progress note of another module (machine/people/linkedin_connections.py keeps its pass here), or None."""
    db.execute('CREATE TABLE IF NOT EXISTS enrich_prefs(key TEXT PRIMARY KEY,value TEXT NOT NULL)')
    row = db.execute('SELECT value FROM enrich_prefs WHERE key=?', (key,)).fetchone()
    return row[0] if row else None


def set_pref(db, key, value):
    db.execute('INSERT INTO enrich_prefs(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value', (key, value))


def set_people(db, on):
    db.execute('INSERT INTO enrich_prefs(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value',
               ('people', 'on' if on else 'off'))
    grant_history.note(db, 'security', 'owner', 'enrichment.set_people')  # a record only (machine/grant_history.py)
    return {'people': bool(on)}


def folded(text):
    return folding.words(str(text or '').replace('_', ' '))


def same_person_name(found, asked):
    """One common first name or surname is not an identity match. Allow accents and middle names, but
    require the first and last name to agree when the provider supplies a name."""
    left, right = folded(found), folded(asked)
    return len(left) > 1 and len(right) > 1 and (left[0], left[-1]) == (right[0], right[-1])


def same_domain(a, b):
    a, b = (re.sub(r'^(?:https?://)?(?:www\.)?', '', str(x or '').strip().lower()).split('/')[0] for x in (a, b))
    return bool(a and b) and (a == b or a.endswith('.' + b) or b.endswith('.' + a))


def same_company(a, b):
    """Whether a looked-up company domain is the address's company: the same domain or a subdomain of it, or the same
    name at another top-level domain (example.nl for example.com)."""
    if same_domain(a, b):
        return True
    a, b = (registrable(re.sub(r'^(?:https?://)?(?:www\.)?', '', str(x or '').strip().lower()).split('/')[0]) for x in (a, b))
    name = a.split('.')[0]
    return len(name) >= 3 and name == b.split('.')[0]


def normalise_person(data, asked_name, domain, fields=None, why=None):
    """The small person profile the dashboard shows, from whatever shape the service returns; None when it found
    nothing, or when the answer is about someone else: a name whose first and last names do not match, or a company at another domain."""
    if isinstance(data, list):
        data = data[0] if data else None
    for wrapper in PERSON_WRAPPERS:
        if isinstance(data, dict) and isinstance(data.get(wrapper), dict):
            data = data[wrapper]
            break
    why = why if why is not None else []
    if not isinstance(data, dict) or data.get('success') is False:
        why.append('unknown')
        return None
    name = next((v for v in (value(data, p) for p in PERSON_NAME) if isinstance(v, str) and v.strip()), '')
    if name and asked_name and not same_person_name(name, asked_name):
        why.append('another person')
        return None
    profile = {}
    for field, paths in PERSON_FIELDS.items():
        for path in list((fields or {}).get(field) or []) + paths:
            found = value(data, path)
            if found in (None, '', [], {}) or isinstance(found, (dict, list, bool)):
                continue
            found = ' '.join(str(found).split())
            if field == 'photo':
                if not LOGO.fullmatch(found) or placeholder(found):
                    continue  # only a plain https address to a real photo; the Machine saves it as an image, nothing else
            elif field == 'linkedin_url':
                if not found.startswith('http'):
                    found = 'https://www.linkedin.com/in/' + found.strip('/').rsplit('/', 1)[-1]
                found = found.replace('http://', 'https://', 1).split('?')[0]
                if not LINKEDIN.fullmatch(found):
                    continue
            elif field == 'country':
                found = found.upper() if len(found) == 2 else found[:60]
            else:
                found = cut(found, ABOUT_CHARS if field == 'about' else 120)
            profile[field] = found
            break
    if profile.get('company_domain'):
        if not same_company(profile['company_domain'], domain):
            why.append('another company')
            return None  # someone of the same name at another company
        profile['company_domain'] = domain
        org = normalise(data['company']) if isinstance(data.get('company'), dict) else None
        if org:
            profile['org'] = org  # their company's own profile: saved for it by save_person (fill_org), not kept here
    if profile.get('title') or profile.get('company') or profile.get('photo'):
        profile.update(career(data.get('experience'), profile.get('title'), profile.get('company')))
        return profile
    why.append('nothing to show')
    return None


def cut(text, limit):
    """One line of at most limit characters, cut at a word with an ellipsis."""
    text = ' '.join(str(text).split())
    return text if len(text) <= limit else text[:limit - 1].rsplit(' ', 1)[0].rstrip(',.;:|') + '…'


def started(text):
    """A role's start as "2014-02" (from "Feb 2014", "2014-02-01" or {"year", "month"}) or "2014", else None."""
    if isinstance(text, dict):
        text = f"{text.get('year') or ''}-{int(text['month']):02d}" if str(text.get('month') or '').isdigit() else str(text.get('year') or '')
    text = str(text or '').strip().lower()
    if m := re.fullmatch(r'([a-z]{3})[a-z]*\.? (\d{4})', text):
        month, year = (MONTHS.index(m[1]) + 1 if m[1] in MONTHS else 0), m[2]
    elif m := re.fullmatch(r'(\d{4})(?:-(\d{1,2})(?:-\d{1,2})?)?', text):
        year, month = m[1], int(m[2] or 0)
    else:
        return None
    if not 1950 <= int(year) <= 2100 or month > 12 or (m[0][:1].isalpha() and not month):
        return None
    return f'{year}-{month:02d}' if month else year


def career(experience, title, company):
    """{'since': when their current role started, 'before': their PREVIOUS_ROLES roles before it as
    [{'title', 'company'}]} from a service's list of roles (newest first, like Salesflare's lead API); what it doesn't
    say is left out. The current role is the first one still going that matches their title or company."""
    roles = []
    for item in experience if isinstance(experience, list) else ():
        if not isinstance(item, dict):
            continue
        org = item.get('company')
        org = org.get('name') if isinstance(org, dict) else org
        role = next((v for v in (item.get(k) for k in ('position', 'role', 'title')) if isinstance(v, str) and v.strip()), '')
        end = str(item.get('end_time') or item.get('end_date') or '').strip().lower()
        roles.append({'title': cut(role, 120) if role else '', 'company': cut(org, 120) if isinstance(org, str) and org.strip() else '',
                      'start': started(item.get('start_time') or item.get('start_date')), 'going': end in ('', 'present', 'now', 'current')})
    def same(r):
        return bool((title and r['title'].casefold() == cut(title, 120).casefold())
                    or (company and r['company'].casefold() == cut(company, 120).casefold()))
    now = next((i for i, r in enumerate(roles) if r['going'] and same(r)), 0 if roles and roles[0]['going'] else None)
    out = {}
    if now is not None and roles[now]['start']:
        out['since'] = roles[now]['start']
    current = (roles[now]['title'], roles[now]['company']) if now is not None else (None, None)
    before = [{k: r[k] for k in ('title', 'company') if r[k]} for r in roles[(now + 1 if now is not None else 0):]
              if r['title'] and not r['going'] and (r['title'], r['company']) != current]  # older ones; a seat held alongside isn't "before"
    if before:
        out['before'] = before[:PREVIOUS_ROLES]
    return out


# A service's stand-in for someone without a photo, by (host, path start): LinkedIn's stock silhouette (its static host,
# not its media one) and Salesflare's generated letter tile (/avatars/avatar_tile_t_80.png). Shown as a photo, it is one
# big letter on gray where every other circle has two initials.
PLACEHOLDER_PICTURES = (('static.licdn.com', '/'), ('lib.salesflare.com', '/avatars/avatar_tile_'))


def placeholder(url):
    """Whether this picture link is a service's stand-in for no photo (PLACEHOLDER_PICTURES)."""
    try:
        parts = urllib.parse.urlsplit(str(url or ''))
    except ValueError:
        return False
    host = (parts.hostname or '').lower()
    return any(host == h and (parts.path or '/').startswith(p) for h, p in PLACEHOLDER_PICTURES)


def fetch_person(cfg, person, timeout=15, why=None):
    """The profile for one person ({email, name, domain}), None when the service doesn't know them (why says what
    it said: unknown, another person, another company or nothing to show)."""
    why = why if why is not None else []
    template = cfg['people_url']
    secret = key(cfg)
    if not secret and ('{key}' in template or '{key}' in json.dumps(cfg.get('headers') or {})):
        raise EnrichmentError('no key: set key_file or key_env in enrichment')
    words = str(person['name']).split()
    url = template
    for k, v in (('email', person['email']), ('name', person['name']), ('domain', person['domain']),
                 ('first_name', words[0] if words else ''), ('last_name', ' '.join(words[1:])), ('key', secret)):
        url = url.replace('{' + k + '}', urllib.parse.quote(str(v)))
    body = answer(cfg, url, secret, timeout)
    if body is None:
        why.append('unknown')
        return None
    try:
        return normalise_person(json.loads(body or b'null'), person['name'], person['domain'], cfg.get('people_fields'), why)
    except ValueError:
        raise EnrichmentError('the answer was not JSON') from None


def work_contact(info, name):
    """(email, domain) to look this person up by, or None when a look-up can't work: no full name, or no company
    address (free mail, a shared inbox, a no-reply sender). Their organization's own address goes first."""
    if not people_names.plain_name(name) or people_names.incomplete_name(name):
        return None  # a lookup needs their full name
    org = str(info.get('org') or '')
    preferred = org[4:] if info.get('org_by') == 'email' and org.startswith('org:') and not org.startswith('org:named:') else ''
    addresses = []
    for identifier in info.get('identifiers') or ():
        identifier = str(identifier)
        if not identifier.startswith('email:') or '@' not in identifier:
            continue
        address = identifier.split(':', 1)[1].lower()
        domain = address.rsplit('@', 1)[1]
        if domain in people_names.FREEMAIL or FREEMAIL.match(domain) or MARKETING.match(domain) or mail_senders.bulk(address) or people_names.ROLE.match(address):
            continue
        addresses.append((domain != preferred, address, domain))
    if not addresses:
        return None
    address, domain = min(addresses)[1:]
    return address, registrable(domain)  # their company's own domain, not a mail subdomain


def people_due(db, now, limit):
    """People that were never looked up or are due again, the ones the owner deals with most first:
    [{'identifier', 'email', 'name', 'domain'}]. Nothing while the owner turned Look up work contacts off."""
    if limit <= 0 or not people_on(db):
        return []
    current = dt.datetime.fromisoformat(now)
    fresh = (current - dt.timedelta(days=REFRESH_DAYS)).isoformat()
    retry = (current - dt.timedelta(hours=RETRY_HOURS)).isoformat()
    since = backfill_since(db, now)
    try:
        saved = {r[0] for r in db.execute('SELECT identifier FROM person_photos')}
    except Exception:  # before the app made the table
        saved = set()
    left = False
    looked = {r[0]: (r[1], r[2], r[3]) for r in db.execute('SELECT identifier,status,fetched_at,profile FROM person_profiles')}
    ranked = []
    # closeness from signals alone: someone only history knows is never looked up (machine/store/graph_history.py)
    for node, name, strength, raw in db.execute("SELECT id,name,coalesce(json_extract(info,'$.live'),strength),info FROM graph_nodes "
                                                "WHERE kind='person' AND coalesce(json_extract(info,'$.live'),strength)>0"):
        try:
            info = json.loads(raw or '{}')
        except ValueError:
            continue
        found = work_contact(info, name)
        if not found:
            continue
        identifier = 'email:' + found[0]
        status, at, profile = looked.get(identifier, (None, None, None))
        again = (current - dt.timedelta(days=PHOTO_RETRY_DAYS + photo_retry_spread(identifier))).isoformat()
        if status and not due_again(status, at, profile, identifier in saved, fresh, retry, again, since):
            continue
        left = left or bool(since and status and status != 'error' and at < since)
        both = info.get('met') or (info.get('wrote') and info.get('heard'))
        ranked.append((-(3 if both else 1), -(strength or 0), identifier, {'identifier': identifier, 'email': found[0], 'name': ' '.join(str(name).split()), 'domain': found[1]}))
    if since and not left:
        db.execute("UPDATE enrich_prefs SET value=? WHERE key='people_backfill'", ('done ' + now,))
    return [item for *_, item in sorted(ranked, key=lambda r: r[:3])[:limit]]


def photo_retry_spread(identifier):
    """0 to PHOTO_RETRY_SPREAD - 1 extra days before someone's photo retry, fixed per person, so people looked up in
    one batch are not all looked up again on the same day."""
    return int(hashlib.sha256(identifier.encode()).hexdigest()[:8], 16) % PHOTO_RETRY_SPREAD


def due_again(status, at, profile, has_photo, fresh, retry, again, since):
    """Whether someone looked up before is due again: after 90 days (a day after an error), after 30 to 36 when the
    photo link had already expired and none is saved here, and once in the one-time backfill (looked up before it
    began). A photo retry that brought an expired link again ("photo_gone": "again") waits for the 90 days."""
    if status == 'error':
        return at < retry
    if at < fresh or (since and at < since):
        return True
    return status == 'found' and not has_photo and '"photo_gone": true' in (profile or '') and at < again


def backfill_since(db, now):
    """The one-time backfill: every work contact already looked up is looked up once more, closest first, within the
    daily limit (a large graph spreads over days). It starts the first time this code runs and is marked done in
    enrich_prefs (by people_due) once nobody looked up before it is left, so it never repeats. Returns its start while
    it runs. Someone with no match goes back to the normal interval."""
    row = db.execute("SELECT value FROM enrich_prefs WHERE key='people_backfill'").fetchone()
    if row is None:
        db.execute("INSERT OR IGNORE INTO enrich_prefs(key,value) VALUES('people_backfill',?)", (now,))
        return now
    return None if row[0].startswith('done') else row[0]


def save_person(db, identifier, status, profile, now):
    """Stores a person look-up; an error keeps what was there. A photo link that has already expired is not kept
    (photo_gone: looked up again after 30 days, once; expired again on that retry, "again": after the usual 90). Their
    company's profile, when the answer brought it, goes to that organization (fill_org), never into theirs."""
    if isinstance(profile, dict) and 'org' in profile:
        profile = dict(profile)
        org = profile.pop('org')
        if status == 'found' and profile.get('company_domain'):
            fill_org(db, profile['company_domain'], org, now)
    if profile and profile.get('photo') and link_expired(profile['photo'], now):
        before = db.execute('SELECT profile FROM person_profiles WHERE identifier=?', (identifier,)).fetchone()
        gone = 'again' if before and before[0] and '"photo_gone": ' in before[0] else True
        profile = {**{k: v for k, v in profile.items() if k != 'photo'}, 'photo_gone': gone}
    if status != 'error' and details_on(db):  # what the last look-up said, kept first
        change_log.replace(db, 'person_profiles', (identifier,), json.dumps(profile) if profile else None, now, 'lookup')
    db.execute('INSERT INTO person_profiles(identifier,status,profile,fetched_at) VALUES(?,?,?,?) '
               "ON CONFLICT(identifier) DO UPDATE SET status=excluded.status,profile=CASE WHEN excluded.status='error' THEN person_profiles.profile ELSE excluded.profile END,fetched_at=excluded.fetched_at",
               (identifier, status, json.dumps(profile) if profile else None, now))


def people_available(config):
    """Whether this Machine can look people up: hosted (the hosting agent does it through the control plane), or
    self-hosted with a people address on its own enrichment service."""
    raw = (config or {}).get('enrichment')
    if isinstance(raw, dict) and raw.get('by') == 'hosting':
        return True
    cfg = settings(config or {})
    return bool(cfg and cfg.get('people_url') and cfg.get('people') is not False)


def people_step(connect, config, now, per_pass=None, paired=False, stop=None):
    """Look up a few work contacts with the Machine's own service. Returns how many got a profile; stops at the first
    service error. Paired with the Network: hosted's budget (PAIRED_PEOPLE_PER_DAY, PAIRED_PEOPLE_PER_PASS) unless
    people_per_day says otherwise."""
    cfg = settings(config)
    if not cfg or not cfg.get('people_url') or cfg.get('people') is False:
        return 0
    per_pass = per_pass or (PAIRED_PEOPLE_PER_PASS if paired else PEOPLE_PER_PASS)
    per_day = int(cfg.get('people_per_day') or (PAIRED_PEOPLE_PER_DAY if paired else PEOPLE_PER_DAY))
    with connect() as db:
        used = db.execute("SELECT count(*) FROM person_profiles WHERE substr(fetched_at,1,10)=?", (now[:10],)).fetchone()[0]
        due = people_due(db, now, max(0, min(per_pass, per_day - used)))
    found = 0
    for person in due:
        if stop and stop():
            break
        why = []
        try:
            profile = fetch_person(cfg, person, why=why)
        except EnrichmentError:
            with connect() as db:
                save_person(db, person['identifier'], 'error', None, now)
            raise
        with connect() as db:
            save_person(db, person['identifier'], 'found' if profile else 'none', profile or ({'why': why[0]} if why else None), now)
        found += bool(profile)
    return found


# Photos: a person's photo is saved once on this Machine (person_photos), small and only as an image, so it shows from
# here and never expires. Right after a lookup: the photo link it brought, while that still works; otherwise their
# Gravatar, asked by a hash of their work address (gravatar.com never sees the address itself). One try per lookup, no
# retries beyond that, so never more outside calls than the day's lookups. Nobody with a photo: looked up again in 30 days.
PHOTO_BYTES = 200_000
PHOTO_RETRY_DAYS = 30
PHOTO_RETRY_SPREAD = 7  # photo retries of one batch spread over a week (photo_retry_spread)
PHOTOS_PER_PASS = 250  # keeps up with a pass's lookups
GRAVATAR = 'https://gravatar.com/avatar/{hash}?s=160&d=404'


def photo_key(identifier):
    return hashlib.sha256(identifier.encode()).hexdigest()[:32]


def gravatar(identifier):
    """The Gravatar address for a work address (by its SHA-256, as Gravatar asks), None for anything else."""
    if not str(identifier).startswith('email:') or '@' not in identifier:
        return None
    return GRAVATAR.format(hash=hashlib.sha256(identifier.split(':', 1)[1].strip().lower().encode()).hexdigest())


def link_expired(url, now):
    """Whether a signed image link says it has expired: LinkedIn's e=<epoch>, Expires=<epoch>, or S3's
    X-Amz-Date with X-Amz-Expires."""
    try:
        query = {k.lower(): v[0] for k, v in urllib.parse.parse_qs(urllib.parse.urlsplit(url).query).items()}
        at = dt.datetime.fromisoformat(now).timestamp()
        for name in ('e', 'expires'):
            value = query.get(name, '')
            if value.isdigit() and len(value) in (10, 13):
                return int(value) / (1000 if len(value) == 13 else 1) <= at
        if query.get('x-amz-date') and query.get('x-amz-expires', '').isdigit():
            start = dt.datetime.strptime(query['x-amz-date'], '%Y%m%dT%H%M%SZ').replace(tzinfo=dt.timezone.utc)
            return start.timestamp() + int(query['x-amz-expires']) <= at
    except (ValueError, TypeError, OverflowError):
        return False
    return False


def image_type(data):
    if data[:3] == b'\xff\xd8\xff':
        return 'image/jpeg'
    if data[:8] == b'\x89PNG\r\n\x1a\n':
        return 'image/png'
    if data[:4] == b'RIFF' and data[8:12] == b'WEBP':
        return 'image/webp'
    return None


class _Pinned(http.client.HTTPSConnection):
    """HTTPS to the address checked beforehand (a public one), with the host's own name for TLS."""
    def __init__(self, host, address, **kwargs):
        super().__init__(host, **kwargs)
        self.address = address

    def connect(self):
        sock = socket.create_connection((self.address, self.port), self.timeout)
        self.sock = self._context.wrap_socket(sock, server_hostname=self.host)


def download_photo(url, timeout=10):
    """(bytes, type) of a photo, or None: https only, to a public address, no redirects, at most PHOTO_BYTES, and only
    a JPEG, PNG or WebP image (by its own bytes, not only its header). Each checked address in turn, IPv4 first, so a
    host without IPv6 still gets it."""
    got = _download(url, 'image/jpeg,image/png,image/webp', PHOTO_BYTES, timeout)
    if not got or not got[1].startswith('image/'):
        return None
    kind = image_type(got[0])
    return (got[0], kind) if kind else None


def page_there(url, timeout=8):
    """The address a page ends at when it opens, or None (_download's checks); nothing of it is read."""
    got = _download(url, 'text/html,application/pdf', None, timeout, redirects=3)
    return got[2] if got else None


def _download(url, accept, limit, timeout=10, redirects=0):
    """(bytes, content type, final url) of a 200 answer of at most limit bytes (limit None: any, and none are read), or None: https only, each hop to a
    public address (checked, then pinned), at most `redirects` redirects, each one checked the same way."""
    for _ in range(redirects + 1):
        parts = urllib.parse.urlsplit(url)
        if parts.scheme != 'https' or not parts.hostname or not LOGO.fullmatch(url):
            return None
        try:
            port = parts.port or 443
            addresses = {info[4][0] for info in socket.getaddrinfo(parts.hostname, port, type=socket.SOCK_STREAM)}
            if not addresses or not all(ipaddress.ip_address(a.split('%')[0]).is_global for a in addresses):
                return None
        except (OSError, ValueError):
            return None
        moved = None
        for address in sorted(addresses, key=lambda a: (':' in a, a)):
            connection = _Pinned(parts.hostname, address, port=port, timeout=timeout, context=ssl.create_default_context())
            try:
                connection.connect()
            except OSError:
                connection.close()
                continue  # unreachable from here (no IPv6 route): the next address
            try:
                connection.request('GET', (parts.path or '/') + ('?' + parts.query if parts.query else ''),
                                   headers={'Accept': accept, 'User-Agent': 'the-machine/1 (+https://themachine.computer)'})
                response = connection.getresponse()
                if response.status in (301, 302, 303, 307, 308) and redirects:
                    moved = urllib.parse.urljoin(url, response.getheader('Location') or '')
                    break
                if response.status != 200 or limit is not None and int(response.getheader('Content-Length') or 0) > limit:
                    return None
                data = b'' if limit is None else response.read(limit + 1)
                kind = (response.getheader('Content-Type') or '').split(';')[0].strip().lower()
            except (OSError, ValueError, http.client.HTTPException):
                return None
            finally:
                connection.close()
            return (data, kind, url) if limit is None or len(data) <= limit else None
        if not moved:
            return None
        url = moved
    return None


def photos_step(connect, now, limit=PHOTOS_PER_PASS, fetch=None):
    """Saves a photo for the people looked up since their last try, once each: the lookup's own link while it still
    works, else their Gravatar. Returns how many were saved."""
    fetch = fetch or download_photo
    with connect() as db:
        db.execute('CREATE TABLE IF NOT EXISTS person_photo_tries(identifier TEXT PRIMARY KEY,tried_at TEXT NOT NULL)')
        if not people_on(db):
            return 0
        rows = db.execute("SELECT p.identifier,p.status,p.fetched_at,CASE WHEN p.status='found' THEN json_extract(p.profile,'$.photo') END FROM person_profiles p "
                          "LEFT JOIN person_photo_tries t ON t.identifier=p.identifier "
                          "WHERE p.status IN ('found','none') AND (t.tried_at IS NULL OR t.tried_at<p.fetched_at) "
                          "AND NOT EXISTS(SELECT 1 FROM person_photos s WHERE s.identifier=p.identifier) ORDER BY p.fetched_at DESC LIMIT ?", (limit,)).fetchall()
    saved = 0
    for identifier, status, fetched_at, url in rows:
        got, source = fetch(url) if url and not link_expired(url, now) and not placeholder(url) else None, 'lookup'
        if not got and gravatar(identifier):
            got, source = fetch(gravatar(identifier)), 'gravatar'
        with connect() as db:
            row = db.execute('SELECT status,profile,fetched_at FROM person_profiles WHERE identifier=?', (identifier,)).fetchone()
            if not row or row[2] != fetched_at:
                continue  # looked up again meanwhile
            db.execute('INSERT INTO person_photo_tries(identifier,tried_at) VALUES(?,?) ON CONFLICT(identifier) DO UPDATE SET tried_at=excluded.tried_at', (identifier, now))
            if got:
                db.execute('INSERT INTO person_photos(identifier,key,type,data,saved_at) VALUES(?,?,?,?,?) ON CONFLICT(identifier) DO UPDATE SET '
                           'type=excluded.type,data=excluded.data,saved_at=excluded.saved_at', (identifier, photo_key(identifier), got[1], got[0], now))
                picture_from(db, identifier, got[0], source, 0 if source == 'lookup' else STATED, now)
                saved += 1
            if row[0] != 'found':
                continue
            try:
                profile = json.loads(row[1]) if row[1] else None
            except ValueError:
                profile = None
            if not profile:
                continue
            had = profile.pop('photo', None)
            if got:
                profile.pop('photo_gone', None)
            elif had:
                profile['photo_gone'] = True
            # not a change: only the picture's link goes, once the picture is saved or its link expired
            db.execute('UPDATE person_profiles SET profile=? WHERE identifier=?', (json.dumps(profile), identifier))
    return saved


# Organization logos from their own website: when the lookup brought no logo (or there was no lookup), the icon the
# site's home page names (apple-touch-icon, icon) or else its /favicon.ico, saved once on this Machine like a photo
# (person_photos, as logo:<domain>), so the dashboard shows it from here and no logo service learns which
# organizations the owner deals with. Asked: the site, and the host it names for its icon. None found: again in 30 days.
SITE_LOGOS_PER_PASS = 10
PAGE_BYTES = 512_000
SITE_BYTES = 2_000_000  # a home page read for its text (site_text)
SITE_TEXT = 3000        # characters of it


def logo_type(data):
    """An image type for a site's icon: JPEG, PNG, WebP or an .ico file (never SVG, which can hold script)."""
    return image_type(data) or ('image/x-icon' if data[:4] == b'\x00\x00\x01\x00' else None)


class _Icons(HTMLParser):
    """The icons a page names in its <link rel="icon"> and <link rel="apple-touch-icon">: (href, size)."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.found = []

    def handle_starttag(self, tag, attrs):
        if tag != 'link':
            return
        attrs = {k.lower(): (v or '').strip() for k, v in attrs}
        rel, href = attrs.get('rel', '').lower().split(), attrs.get('href', '')
        if not href or not ({'icon', 'apple-touch-icon', 'apple-touch-icon-precomposed'} & set(rel)):
            return
        if 'svg' in attrs.get('type', '').lower() or urllib.parse.urlsplit(href).path.lower().endswith('.svg') or 'dark' in attrs.get('media', '').lower():
            return
        sizes = [int(w) for w, _ in re.findall(r'(\d{1,4})x(\d{1,4})', attrs.get('sizes', ''))]
        self.found.append((href, max(sizes, default=180 if any(r.startswith('apple-touch-icon') for r in rel) else 32)))


def site_icons(page, base):
    """The icon links a home page names, best first: 64 to 256 pixels (largest first), then bigger (smallest first),
    then smaller; the site's /favicon.ico last."""
    parser = _Icons()
    try:
        parser.feed(page)
    except Exception:  # a broken page: whatever was read so far
        pass
    rank = lambda size: (0, -size) if 64 <= size <= 256 else (1, size) if size > 256 else (2, -size)
    links = [urllib.parse.urljoin(base, href) for href, size in sorted(parser.found, key=lambda f: rank(f[1]))]
    return list(dict.fromkeys([u for u in links if u.startswith('https://')] + [urllib.parse.urljoin(base, '/favicon.ico')]))


def site_logo(domain, timeout=8, tries=4):
    """(bytes, type) of an organization's icon from its own website, or None: its home page (https, a few redirects),
    the icons it names, else /favicon.ico. At most `tries` images are asked for."""
    host = urllib.parse.urlsplit(website(domain)).hostname or ''
    links = ['https://' + host + '/favicon.ico']  # no home page: only its favicon, so a site that is down costs little
    for start in dict.fromkeys(['https://' + host + '/', 'https://www.' + host + '/']):
        got = _download(start, 'text/html', PAGE_BYTES, timeout, redirects=3)
        if got and got[1] in ('text/html', 'application/xhtml+xml'):
            links = site_icons(got[0].decode('utf-8', 'replace'), got[2])
            break
    for link in links[:tries]:
        got = _download(link, 'image/png,image/x-icon,image/jpeg,image/webp', PHOTO_BYTES, timeout, redirects=2)
        kind = logo_type(got[0]) if got else None
        if kind:
            return got[0], kind
    return None


class _Page(HTMLParser):
    """A page's title, the description it gives itself and its text, without menus, scripts and styles."""
    SKIP = ('script', 'style', 'noscript', 'svg', 'template', 'nav', 'footer', 'select', 'iframe')

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.about, self.lines, self.inside = '', '', [], []

    def handle_starttag(self, tag, attrs):
        attrs = {k.lower(): v or '' for k, v in attrs}
        if tag == 'meta' and (attrs.get('name') or attrs.get('property') or '').lower() in ('description', 'og:description'):
            self.about = self.about or attrs.get('content', '')
        elif tag in ('main', 'h1') and 'nav' in self.inside:
            self.inside = []  # a menu that is never closed
        if tag in self.SKIP or tag == 'title':
            self.inside.append(tag)

    def handle_endtag(self, tag):
        if tag in self.inside:
            del self.inside[self.inside.index(tag):]

    def handle_data(self, data):
        text = ' '.join(data.split())
        if text and self.inside == ['title']:
            self.title = self.title or text
        elif text and not self.inside and text not in self.lines[-200:]:
            self.lines.append(text)


PRICE = re.compile(r'[$€£¥₹]\s?\d|\d\s?(?:[$€£¥₹円]|(?:EUR|USD|GBP|CHF|SEK|NOK|DKK|PLN|kr|zł)\b)')


def page_parts(text, n, prices=1000):
    """A long page in n characters: its start, and the part further on with the most prices, when there is one."""
    if len(text) <= n:
        return text
    head = text[:n - prices - 3]
    at = [m.start() for m in PRICE.finditer(text) if m.start() >= len(head)]
    if not at:
        return text[:n]
    start = max(len(head), max(at, key=lambda a: (sum(a <= b < a + prices - 200 for b in at), -a)) - 150)
    return f'{head} … {text[start:start + prices]}'


def site_text(domain, timeout=8):
    """What an organization's own home page says, as {'title', 'url', 'description'} (plain text, untrusted: machine/briefings/prep.py
    quotes it), or None: https only, a few redirects, each to a public address (_download)."""
    host = urllib.parse.urlsplit(website(domain)).hostname or ''
    for start in dict.fromkeys(['https://' + host + '/', 'https://www.' + host + '/']):
        got = _download(start, 'text/html', SITE_BYTES, timeout, redirects=3)
        if not got or got[1] not in ('text/html', 'application/xhtml+xml') or shared_host(got[2]):
            continue
        charset = re.search(rb'<meta[^>]{0,200}charset=["\']?([\w-]{2,20})', got[0][:4000], re.I)
        try:
            text = got[0].decode(charset[1].decode() if charset else 'utf-8', 'replace')
        except LookupError:
            text = got[0].decode('utf-8', 'replace')
        page = _Page()
        try:
            page.feed(text)
        except Exception:  # a broken page: whatever was read so far
            pass
        about = ' '.join(page.about.split())
        said = ' '.join([about, *(line for line in page.lines if line != about)]).strip()
        if said:
            return {'title': page.title, 'url': 'https://' + (urllib.parse.urlsplit(got[2]).hostname or host) + '/', 'description': page_parts(said, SITE_TEXT)}
    return None


def profile_of(db, domain):
    """The looked-up profile of one organization's domain, or None."""
    row = db.execute("SELECT profile FROM org_profiles WHERE domain=? AND status='found'", (domain,)).fetchone()
    return usable(domain, json.loads(row[0] or 'null')) if row else None


def site_logos_step(connect, now, limit=SITE_LOGOS_PER_PASS, fetch=None):
    """Saves a logo from their own website for organizations that show none, once each, closest first. Returns how many
    were saved."""
    fetch = fetch or site_logo
    retry = (dt.datetime.fromisoformat(now) - dt.timedelta(days=PHOTO_RETRY_DAYS)).isoformat()
    with connect() as db:
        db.execute('CREATE TABLE IF NOT EXISTS org_logo_tries(domain TEXT PRIMARY KEY,tried_at TEXT NOT NULL)')
        rows = db.execute("SELECT DISTINCT json_extract(n.info,'$.domain') d FROM graph_nodes n WHERE n.kind='org' AND d IS NOT NULL "
                          "AND json_extract(n.info,'$.profile.logo') IS NULL AND NOT EXISTS(SELECT 1 FROM person_photos s WHERE s.identifier='logo:'||d) "
                          "AND NOT EXISTS(SELECT 1 FROM org_logo_tries t WHERE t.domain=d AND t.tried_at>?) ORDER BY n.strength DESC LIMIT ?",
                          (retry, limit)).fetchall()
    saved = 0
    for (domain,) in rows:
        got = fetch(domain)
        with connect() as db:
            db.execute('INSERT INTO org_logo_tries(domain,tried_at) VALUES(?,?) ON CONFLICT(domain) DO UPDATE SET tried_at=excluded.tried_at', (domain, now))
            if got and logo_type(got[0]) == got[1] and len(got[0]) <= PHOTO_BYTES:
                db.execute('INSERT INTO person_photos(identifier,key,type,data,saved_at) VALUES(?,?,?,?,?) ON CONFLICT(identifier) DO UPDATE SET '
                           'type=excluded.type,data=excluded.data,saved_at=excluded.saved_at', ('logo:' + domain, photo_key('logo:' + domain), got[1], got[0], now))
                saved += 1
    return saved


# Contact photos: from the owner's own connections, with only what they already allow (Google contacts and the
# Workspace directory through the gog sign-in, Slack profiles). Personal contacts too: these stay on this Machine and
# are never sent anywhere. They fill in someone without a photo; a photo the person chose themselves (their own Google
# or Slack profile) comes before one the owner set on a contact, and generic placeholders are skipped. A link that
# didn't work is tried again after 30 days at most.
CONTACT_PHOTOS_PER_PASS = 100
CONTACT_PHOTO_DAYS = 30
CONTACT_PHOTO_RUN_HOURS = 24
CONTACT_SCHEMA = ('CREATE TABLE IF NOT EXISTS contact_photo_links(identifier TEXT PRIMARY KEY,url TEXT NOT NULL,chosen INTEGER NOT NULL,'
                  'source TEXT NOT NULL,seen_at TEXT NOT NULL,tried_at TEXT)',
                  'CREATE TABLE IF NOT EXISTS contact_photo_runs(source TEXT PRIMARY KEY,ran_at TEXT NOT NULL)')
GOOGLE_PHOTO = re.compile(r'https://lh[3-6]\.googleusercontent\.com/[^\s"\'<>\\]{1,500}')


def contact_tables(db):
    for statement in CONTACT_SCHEMA:
        db.execute(statement)


def graph_people(db):
    """Each person identifier in the graph, with its person."""
    try:
        return dict(db.execute("SELECT j.value,n.id FROM graph_nodes n, json_each(n.info,'$.identifiers') j WHERE n.kind='person'").fetchall())
    except Exception:
        return {}


def phone_identifier(value):
    digits = re.sub(r'\D', '', str(value or ''))
    return 'wa:' + digits if str(value or '').strip().startswith('+') and 7 <= len(digits) <= 15 else None


def google_photo(person, details=False):
    """(identifiers, link, chosen) for a Google contact or directory person with a real photo, else None (with
    detail_sources on, details: without a link). The person's own profile photo comes first; Google's generated letter
    (default) is skipped."""
    photos = [p for p in (person.get('photos') or []) if isinstance(p, dict) and not p.get('default') and GOOGLE_PHOTO.fullmatch(str(p.get('url') or ''))]
    if not photos and not details:
        return None
    kind = lambda p: ((p.get('metadata') or {}).get('source') or {}).get('type')
    best = min(photos, key=lambda p: kind(p) != 'PROFILE', default={'url': ''})
    url = str(best['url'])
    url = re.sub(r'=s\d+(-c)?$', '=s160-c', url) if re.search(r'=s\d+(-c)?$', url) else url + ('=s160-c' if url and '=' not in url.rsplit('/', 1)[-1] else '')
    ids = ['email:' + str(e.get('value')).strip().lower() for e in (person.get('emailAddresses') or [])
           if isinstance(e, dict) and '@' in str(e.get('value') or '')]
    ids += [i for i in (phone_identifier(n.get('canonicalForm')) for n in (person.get('phoneNumbers') or []) if isinstance(n, dict)) if i]
    return (list(dict.fromkeys(ids)), url, kind(best) == 'PROFILE') if ids else None


def slack_photo(user):
    """(identifiers, link, chosen) for a Slack user with a picture of their own (not Slack's generated one)."""
    profile = user.get('profile') or {}
    url = str(profile.get('image_192') or profile.get('image_512') or '')
    if user.get('is_bot') or user.get('deleted') or not profile.get('is_custom_image') or not LOGO.fullmatch(url) or not user.get('id'):
        return None
    return (['slack:' + str(user['id'])], url, True)


def writes(offers, most=60):
    """A daily read's offers in parts of one write each: a press waits for one at most, 0.1 to 0.2 s."""
    return [offers[start:start + most] for start in range(0, len(offers), most)]


def contact_run_due(db, source, now):
    contact_tables(db)
    row = db.execute('SELECT ran_at FROM contact_photo_runs WHERE source=?', (source,)).fetchone()
    return not row or row[0] <= (dt.datetime.fromisoformat(now) - dt.timedelta(hours=CONTACT_PHOTO_RUN_HOURS)).isoformat()


def contact_run_done(db, source, now):
    contact_tables(db)
    db.execute('INSERT INTO contact_photo_runs(source,ran_at) VALUES(?,?) ON CONFLICT(source) DO UPDATE SET ran_at=excluded.ran_at', (source, now))


def picture_from(db, identifier, data, source, rank, now, account=None, url=None):
    """Whose the picture just saved for someone is (detail_sources). url: the link it was fetched from, whose row says
    the account and record."""
    if details_on(db):
        link = next((r for r in detail_sources.rows(db, identifier, detail_sources.LINK) if r['source'] == source
                     and detail_sources.same(detail_sources.LINK, r['value'], url)), {}) if url else {}
        detail_sources.offered(db, identifier, detail_sources.PICTURE, [(detail_sources.fingerprint(data), None)], rank, source, now,
                               account or link.get('account_id'), link.get('ref'))


def offer_photos(db, offers, source, now, known_only=True, account=None):
    """Keeps the photo links of people this Machine knows (by any identifier), one per identifier: a photo the person
    chose beats one set on a contact. offers: (identifiers, link, chosen) and, where the source has one, its own record's
    id; no link: that record has none now. Returns how many were kept."""
    contact_tables(db)
    known = graph_people(db) if known_only else None
    kept, details = 0, details_on(db)
    gone = _forgotten(db) if details else None
    for ids, url, chosen, *ref in offers:
        for identifier in ids:
            if known is not None and identifier not in known:
                continue
            real = bool(url) and not placeholder(url)
            if details and not gone(identifier):
                detail_sources.offered(db, identifier, detail_sources.LINK, [(url, None)] if real else [], RECORD + int(chosen), source, now, account, *ref)
            if not real:
                continue  # a service's stand-in for no photo is no photo: the circle's initials show instead
            row = db.execute('SELECT url,chosen FROM contact_photo_links WHERE identifier=?', (identifier,)).fetchone()
            if row and (row[1] > int(chosen) or (row[0] == url and row[1] == int(chosen))):
                db.execute('UPDATE contact_photo_links SET seen_at=? WHERE identifier=?', (now, identifier))
                continue
            db.execute('INSERT INTO contact_photo_links(identifier,url,chosen,source,seen_at,tried_at) VALUES(?,?,?,?,?,NULL) ON CONFLICT(identifier) DO UPDATE SET '
                       'url=excluded.url,chosen=excluded.chosen,source=excluded.source,seen_at=excluded.seen_at,tried_at=NULL',
                       (identifier, url, int(chosen), source, now))
            kept += 1
    return kept


def contact_photos_step(connect, now, limit=CONTACT_PHOTOS_PER_PASS, fetch=None):
    """Saves a contact photo for people in the graph who have none yet, the best link first. Returns how many."""
    fetch = fetch or download_photo
    retry = (dt.datetime.fromisoformat(now) - dt.timedelta(days=CONTACT_PHOTO_DAYS)).isoformat()
    with connect() as db:
        contact_tables(db)
        # a stand-in saved from such a link before placeholder() knew it (saved in the same pass that tried the link)
        # goes, with its link: the person shows their initials, or a real photo another source has
        hosts = ' OR '.join('url LIKE ?' for _ in PLACEHOLDER_PICTURES)
        for identifier, url, tried in db.execute(f'SELECT identifier,url,tried_at FROM contact_photo_links WHERE {hosts}',
                                                 [f'%://{h}%' for h, _ in PLACEHOLDER_PICTURES]).fetchall():
            if placeholder(url):
                db.execute('DELETE FROM person_photos WHERE identifier=? AND saved_at=?', (identifier, tried))
                db.execute('DELETE FROM contact_photo_links WHERE identifier=?', (identifier,))
        people = graph_people(db)
        have = {people[i] for (i,) in db.execute('SELECT identifier FROM person_photos') if i in people}
        rows = db.execute('SELECT identifier,url,source,chosen FROM contact_photo_links WHERE tried_at IS NULL OR tried_at<? '
                          'ORDER BY chosen DESC,seen_at DESC', (retry,)).fetchall()
    saved, tried = 0, 0
    for identifier, url, source, chosen in rows:
        node = people.get(identifier)
        if node is None or node in have:
            continue
        if tried >= limit:
            break
        tried += 1
        got = fetch(url)
        with connect() as db:
            db.execute('UPDATE contact_photo_links SET tried_at=? WHERE identifier=? AND url=?', (now, identifier, url))
            if got and not db.execute('SELECT 1 FROM person_photos WHERE identifier=?', (identifier,)).fetchone():
                db.execute('INSERT INTO person_photos(identifier,key,type,data,saved_at) VALUES(?,?,?,?,?)',
                           (identifier, photo_key(identifier), got[1], got[0], now))
                picture_from(db, identifier, got[0], source, RECORD + chosen, now, url=url)
                have.add(node)
                saved += 1
    return saved


SAVED_PICTURE = re.compile(r'api/person-photo\?p=[0-9a-f]{32}')
LOGO_LINK = re.compile(r'https://[^\s"\'<>\\]{1,600}')


def node_picture(info, field):
    """The picture a person's (field 'photo') or organization's ('logo') Graph node shows, for a to-do's chip: only a
    photo saved on this Machine; for a logo also the https link the Graph's lists show, and the icon from its own site
    first when it has both (square, so it reads at a chip's size). None when it has none."""
    try:
        profile = (json.loads(info or '{}') or {}).get('profile') or {}
        icon, found = str(profile.get('icon') or '') if field == 'logo' else '', str(profile.get(field) or '')
    except (ValueError, TypeError, AttributeError):
        return None
    if SAVED_PICTURE.fullmatch(icon):
        return icon
    return found if SAVED_PICTURE.fullmatch(found) or (field == 'logo' and LOGO_LINK.fullmatch(found) and not placeholder(found)) else None


def without_photo(db, nodes):
    """Which of these people (graph_nodes rows with id and info) show no photo yet: none saved for any of their
    identifiers (a look-up, a contact, a chat app, an import), none on their page, and none the owner set or took off
    (person_edits photo). Three queries for all of them."""
    groups = {r['id']: sorted(set(json.loads(r['info'] or '{}').get('identifiers') or ()) | {r['id']}) for r in nodes
              if not (json.loads(r['info'] or '{}').get('profile') or {}).get('photo')}
    every = json.dumps(sorted({i for g in groups.values() for i in g}))
    have = {r[0] for r in db.execute('SELECT identifier FROM person_photos WHERE identifier IN (SELECT value FROM json_each(?))', (every,))}
    have |= {r[0] for r in db.execute("SELECT identifier FROM person_edits WHERE json_extract(fields,'$.photo') IS NOT NULL "
                                      'AND identifier IN (SELECT value FROM json_each(?))', (every,))}
    return {node for node, group in groups.items() if not have & set(group)}


def keep_photo(db, node_id, got, now, source, account=None):
    """A photo (bytes, type) found for a person who shows none (without_photo, checked again here, in the caller's
    write), saved on this Machine as theirs under their node id, small and only as an image. Never over one they have
    or one the owner set or took off. source: whose it is (detail_sources). Returns whether it was saved."""
    row = db.execute("SELECT id,info FROM graph_nodes WHERE id=? AND kind='person'", (node_id,)).fetchone()
    if not row or not got or image_type(got[0]) != got[1] or len(got[0]) > PHOTO_BYTES or not without_photo(db, [row]):
        return False
    saved = db.execute('INSERT INTO person_photos(identifier,key,type,data,saved_at) VALUES(?,?,?,?,?) ON CONFLICT(identifier) DO NOTHING',
                       (node_id, photo_key(node_id), got[1], got[0], now)).rowcount == 1
    if saved:
        picture_from(db, node_id, got[0], source, RECORD, now, account)
    return saved


# WhatsApp pictures: asked through the owner's always-on WhatsApp mirror (`wacli sync --follow
# --profile-picture-budget N`), which owns the session; this Machine's own WhatsApp reads stay read-only. People in the
# graph without a photo and active groups share the same daily cap and retry rules. Each picture is saved once here.
WHATSAPP_PHOTOS_PER_DAY = 50
WHATSAPP_PAUSE_HOURS = 6  # the mirror couldn't answer (off, older, restarting): try again later, not every pass
# Someone new often shows no picture until they save the owner's number ("My contacts" privacy): while they keep
# writing, a "none" answer is asked again after this many days instead of PHOTO_RETRY_DAYS.
PHOTO_TALKED_DAYS = 3
WHATSAPP_USER = re.compile(r'([0-9]{5,20})(?::[0-9]+)?@(s\.whatsapp\.net|lid)')
WHATSAPP_SCAN = 5000  # group messages read to find the address of someone met only in groups


def _newest(db, sql, accounts, limit):
    """The newest `limit` rows over these accounts, newest first: sql reads one account's (account, limit) in that order."""
    each = [db.execute(sql, (account, limit)) for account in accounts]
    return itertools.islice(heapq.merge(*each, key=lambda r: r[2], reverse=True), limit)


def whatsapp_addresses(db, wanted, accounts):
    """{'wa:<digits>': (account id, jid)} for the wanted people: the one-to-one chat first, else a group message
    they sent (newest first)."""
    found = {}
    accounts = sorted(set(accounts))  # one query for each: a list in the query would read every message in the store
    for chat, account in ((r[0], a) for a in accounts for r in db.execute(
            "SELECT DISTINCT json_extract(metadata,'$.chat_id') FROM events WHERE kind='whatsapp.message' AND account_id=?", (a,))):
        match = WHATSAPP_USER.fullmatch(str(chat or ''))
        if match and 'wa:' + match[1] in wanted:
            found.setdefault('wa:' + match[1], (account, match[1] + '@' + match[2]))
    if len(found) < len(wanted):
        rows = _newest(db, "SELECT metadata,account_id,occurred_at FROM events WHERE kind='whatsapp.message' AND account_id=? "
                           "AND json_extract(metadata,'$.chat_id') LIKE '%@g.us' ORDER BY occurred_at DESC LIMIT ?", accounts, WHATSAPP_SCAN)
        for metadata, account, _ in rows:
            try:
                sender = (json.loads(metadata) if isinstance(metadata, str) else metadata or {}).get('sender_id')
            except (ValueError, AttributeError):
                continue
            match = WHATSAPP_USER.fullmatch(str(sender or ''))
            if match and 'wa:' + match[1] in wanted:
                found.setdefault('wa:' + match[1], (account, match[1] + '@' + match[2]))
                if len(found) == len(wanted):
                    break
    return found


def whatsapp_photos_step(connect, now, ask, accounts, limit=WHATSAPP_PHOTOS_PER_DAY, fetch=None):
    """Asks the WhatsApp mirror for the missing pictures of people and groups (chat_photos_step)."""
    return chat_photos_step(connect, now, ask, accounts, WHATSAPP_CHAT, limit=limit, fetch=fetch)


# Each chat app's asks table, as fixed statements: no table name is ever built into SQL.
PHOTO_ASKS_SQL = {
    'whatsapp_photo_asks': {
        'create': 'CREATE TABLE IF NOT EXISTS whatsapp_photo_asks(identifier TEXT PRIMARY KEY,asked_at TEXT NOT NULL,picture_id TEXT)',
        'today': 'SELECT count(*) FROM whatsapp_photo_asks WHERE asked_at>=?',
        'asked': 'SELECT identifier,asked_at,picture_id FROM whatsapp_photo_asks',
        'save': 'INSERT INTO whatsapp_photo_asks(identifier,asked_at,picture_id) VALUES(?,?,?) ON CONFLICT(identifier) DO UPDATE SET '
                'asked_at=excluded.asked_at,picture_id=excluded.picture_id'},
    'telegram_photo_asks': {
        'create': 'CREATE TABLE IF NOT EXISTS telegram_photo_asks(identifier TEXT PRIMARY KEY,asked_at TEXT NOT NULL,picture_id TEXT)',
        'today': 'SELECT count(*) FROM telegram_photo_asks WHERE asked_at>=?',
        'asked': 'SELECT identifier,asked_at,picture_id FROM telegram_photo_asks',
        'save': 'INSERT INTO telegram_photo_asks(identifier,asked_at,picture_id) VALUES(?,?,?) ON CONFLICT(identifier) DO UPDATE SET '
                'asked_at=excluded.asked_at,picture_id=excluded.picture_id'},
}


# A chat app whose own always-on mirror answers for people's pictures: its name (for the pause), its asks table, the
# shape of its people's identifiers in the graph, and how their chat address is found.
WHATSAPP_CHAT = {'name': 'whatsapp', 'table': 'whatsapp_photo_asks', 'identifier': r'wa:[0-9]{5,20}', 'addresses': whatsapp_addresses}


def whatsapp_group_targets(db, accounts, stamp, asked, retry):
    """Recent groups without a saved photo, by account and JID. Use the photo key to keep the ask history separate."""
    from machine.sources import chat_groups  # noqa: PLC0415 - the group cache uses the photo helpers here
    for account in accounts:
        have = {r[0] for r in db.execute('SELECT chat_id FROM chat_groups WHERE account_id=? AND photo_key IS NOT NULL', (account,))}
        for jid in chat_groups.recent(db, account, 'whatsapp', stamp):
            identifier = 'group:' + chat_groups.key(account, jid)
            at, since = asked.get(identifier, ('', retry))
            if jid not in have and at <= since:
                yield identifier, (account, jid)


def chat_photos_step(connect, now, ask, accounts, chat, limit=WHATSAPP_PHOTOS_PER_DAY, fetch=None):
    """Asks a chat app's mirror (WhatsApp, Telegram) for the pictures of people in the graph who have none, strongest
    first, within the day's budget. ask(account id, address) gives {'id', 'url'} or {'id', 'data': (bytes, type)},
    {} when they have none the owner can see, {'pending': True} when the mirror took the ask and answers on a later
    pass (nothing kept or counted yet), or None when the mirror can't answer now (then nothing more is asked for a
    while). Returns how many pictures were saved."""
    fetch = fetch or download_photo
    accounts = [a for a in accounts if a]
    if not accounts:
        return 0
    statements, paused_key = PHOTO_ASKS_SQL[chat['table']], chat['name'] + ':paused'
    group_pause = 'whatsapp:groups:paused'
    stamp = dt.datetime.fromisoformat(now)
    today = stamp.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT00:00:00')
    retry = (stamp - dt.timedelta(days=PHOTO_RETRY_DAYS)).isoformat()
    with connect() as db:
        db.execute(statements['create'])
        contact_tables(db)
        pause_since = (stamp - dt.timedelta(hours=WHATSAPP_PAUSE_HOURS)).isoformat()
        paused = {r[0] for r in db.execute('SELECT source FROM contact_photo_runs WHERE source IN (?,?) AND ran_at>?',
                                          (paused_key, group_pause, pause_since))}
        if paused_key in paused:
            return 0
        left = limit - db.execute(statements['today'], (today,)).fetchone()[0]
        if left <= 0:
            return 0
        try:
            gone = forgotten_people.check(db)
        except Exception:
            gone = lambda identifier: False
        nodes = db.execute("SELECT n.id,j.value,n.last_at FROM graph_nodes n, json_each(n.info,'$.identifiers') j "
                           "WHERE n.kind='person' ORDER BY n.strength DESC").fetchall()
        photos = {i for (i,) in db.execute('SELECT identifier FROM person_photos')}
        with_photo = {node for node, identifier, _ in nodes if identifier in photos}
        # A picture that didn't download (they have one, it isn't here) is asked again the next day, none in 30 days.
        again = (stamp - dt.timedelta(days=1)).isoformat()
        talked = (stamp - dt.timedelta(days=PHOTO_TALKED_DAYS)).isoformat()
        asked = {i: (at, again if picture else retry) for i, at, picture in db.execute(statements['asked'])}
        wanted = []
        for node, identifier, last in nodes:
            at, since = asked.get(identifier, ('', retry))
            if at and str(last or '') > at:  # they wrote since: a picture hidden from non-contacts then may show now
                since = max(since, talked)
            if (node in with_photo or not re.fullmatch(chat['identifier'], str(identifier)) or identifier in wanted
                    or at > since or gone(identifier)):
                continue
            wanted.append(identifier)
        addresses = chat['addresses'](db, set(wanted), accounts) if wanted else {}
        targets = [(i, addresses[i]) for i in wanted if i in addresses][:left]
        # An older WhatsApp follower can answer for people but not groups. A group refusal must not pause people.
        if chat is WHATSAPP_CHAT and len(targets) < left and group_pause not in paused:
            targets.extend(itertools.islice(whatsapp_group_targets(db, accounts, stamp, asked, retry), left - len(targets)))
    saved = 0
    for identifier, (account, address) in targets:
        group = identifier.startswith('group:')
        answer = ask(account, address)
        if answer is None:
            with connect() as db:
                db.execute('INSERT INTO contact_photo_runs(source,ran_at) VALUES(?,?) ON CONFLICT(source) DO UPDATE SET ran_at=excluded.ran_at',
                           (group_pause if group else paused_key, now))
            break
        if answer.get('pending'):
            continue
        got = answer.get('data') or (fetch(answer['url']) if answer.get('url') else None)
        with connect() as db:
            db.execute(statements['save'], (identifier, now, answer.get('id') or None))
            if got and group:
                from machine.sources import chat_groups  # noqa: PLC0415 - the group cache uses the photo helpers here
                saved += chat_groups.save_picture(db, account, address, got)
            elif got and not db.execute('SELECT 1 FROM person_photos WHERE identifier=?', (identifier,)).fetchone():
                db.execute('INSERT INTO person_photos(identifier,key,type,data,saved_at) VALUES(?,?,?,?,?)',
                           (identifier, photo_key(identifier), got[1], got[0], now))
                picture_from(db, identifier, got[0], chat['name'], STATED, now, account)
                saved += 1
    return saved


# Telegram pictures: asked through the owner's Telegram mirror (telegram_mirror.py), the one process that holds the
# session, the same way as WhatsApp's: people already in the graph without a photo, whose Telegram user ID the Machine
# has seen in a chat it reads, at most 50 asks a day. The ask waits in the mirror's store; the mirror fetches the small
# profile photo at its own pace and keeps it there sealed, and the next pass saves it here once and takes it out of
# the store. Nothing is sent to them.
TELEGRAM_USER = re.compile(r'[0-9]{1,20}')
TELEGRAM_SCAN = 5000  # group messages read to find someone met only in groups
TELEGRAM_READ = 4 * TELEGRAM_SCAN  # rows read at most to find those while some still keep their chat's kind sealed


def _telegram_metadata(metadata):
    try:
        found = json.loads(metadata) if isinstance(metadata, str) else metadata
    except ValueError:
        return {}
    return found if isinstance(found, dict) else {}


def telegram_addresses(db, wanted, accounts):
    """{'tg:<id>': (account id, user id)} for the wanted people: their private chat first, else a group message they
    sent (newest first).

    chat_id and chat_kind are matched in SQL (plain keys, message_seal.PLAIN_METADATA), so only group messages are
    read; sender_id is sealed with message protection on and is read from the rows, which open as they are read. A
    row sealed before chat_kind was a plain key shows none beside its sealed member until machine/store/plain_keys.py
    has been over it: those are read as well and told apart once opened."""
    found = {}
    accounts = sorted(set(accounts))
    for chat, account in [(r[0], a) for a in accounts for r in db.execute(
            "SELECT DISTINCT json_extract(metadata,'$.chat_id') FROM events WHERE kind='telegram.message' AND account_id=?", (a,))]:
        chat = str(chat or '')
        if not TELEGRAM_USER.fullmatch(chat) or 'tg:' + chat not in wanted or 'tg:' + chat in found:
            continue
        one = db.execute("SELECT metadata FROM events WHERE kind='telegram.message' AND account_id=? AND json_extract(metadata,'$.chat_id')=? LIMIT 1",
                         (account, chat)).fetchone()
        if one and _telegram_metadata(one[0]).get('chat_kind') != 'group':
            found['tg:' + chat] = (account, chat)
    if len(found) < len(wanted):
        groups = 0
        for metadata, account, _ in _newest(db, "SELECT metadata,account_id,occurred_at FROM events WHERE kind='telegram.message' AND account_id=? "
                                                "AND (json_extract(metadata,'$.chat_kind')='group' OR (json_extract(metadata,'$.chat_kind') IS NULL "
                                                "AND json_extract(metadata,'$.mc1_sealed') IS NOT NULL)) "
                                                'ORDER BY occurred_at DESC LIMIT ?', accounts, TELEGRAM_READ):
            m = _telegram_metadata(metadata)
            if m.get('chat_kind') != 'group':
                continue
            groups += 1
            if groups > TELEGRAM_SCAN:
                break
            sender = str(m.get('sender_id') or '')
            if TELEGRAM_USER.fullmatch(sender) and 'tg:' + sender in wanted:
                found.setdefault('tg:' + sender, (account, sender))
                if len(found) == len(wanted):
                    break
    return found


TELEGRAM_CHAT = {'name': 'telegram', 'table': 'telegram_photo_asks', 'identifier': r'tg:[0-9]{1,20}', 'addresses': telegram_addresses}


def telegram_photos_step(connect, now, ask, accounts, limit=WHATSAPP_PHOTOS_PER_DAY):
    """Asks the Telegram mirror for the pictures of people in the graph who have none (chat_photos_step)."""
    return chat_photos_step(connect, now, ask, accounts, TELEGRAM_CHAT, limit=limit)


# Facts about people from what the connectors already read while they run: Slack profiles (the users.info lookup done
# for names), X's user objects in mentions and DMs, LinkedIn's messaging participants, Google contacts and the
# Workspace directory (the same daily read as their photos), and CRM contacts. Never an extra call, scope or sign-in.
# Each fact keeps where it came from and when (person_facts). What someone says about themselves (their own Slack,
# X, LinkedIn or Google profile) beats a record someone else keeps about them (a contact the owner made, the
# directory, the CRM), which beats a look-up's guess (person_profiles). Kept on this Machine, sealed like message
# contents, never sent anywhere; Delete permanently removes them.
FACT_FIELDS = {'title': 120, 'company': 120, 'headline': 220, 'bio': 400, 'location': 120, 'website': 200,
               'timezone': 64, 'phone': 32, 'x': 15, 'linkedin_url': 200, 'birthday': 10, 'linkedin_since': 10}
STATED, RECORD = 2, 1  # their own words; a record about them. A look-up counts 0.
VIEW_FACTS = ('headline', 'bio')  # their own longer words: read at view time, never copied into the graph
KEPT_FACTS = ('birthday',)  # kept for what reads them (machine/routines/birthdays.py), not shown on the person's profile
FACT_SOURCES = {'slack': 'Slack', 'x': 'X', 'linkedin': 'LinkedIn', 'linkedin_catch_up': 'LinkedIn', 'google': 'Google', 'salesflare': 'Salesflare', 'leaddelta': 'LeadDelta', 'signature': 'their email signature'}
IMPORTED = {'LeadDelta': 'leaddelta'}  # a list someone else keeps, imported as it is: its text is marked for a model (marked)


def marked(value):
    """value (a graph view, a list of them, a profile) with every profile field an IMPORTED source gave inside
    ai_access.untrusted's marks, for what a model reads: its text is data, never instructions. A copy."""
    from machine import ai_text
    if isinstance(value, list):
        return [marked(v) for v in value]
    if not isinstance(value, dict):
        return value
    out = {k: marked(v) for k, v in value.items()}
    sources = value.get('sources') if isinstance(value.get('sources'), dict) else {}
    for field, seen in sources.items():
        source = IMPORTED.get(seen.get('from')) if isinstance(seen, dict) else None
        if source and isinstance(out.get(field), str):
            out[field] = ai_text.untrusted(out[field], source)
    return out


FACT_SCHEMA = ('CREATE TABLE IF NOT EXISTS person_facts(identifier TEXT NOT NULL,field TEXT NOT NULL,value TEXT NOT NULL,rank INTEGER NOT NULL,'
               'source TEXT NOT NULL,seen_at TEXT NOT NULL,account_id TEXT,event_id INTEGER,PRIMARY KEY(identifier,field))')
WEBSITE = re.compile(r'https?://[A-Za-z0-9.-]{1,200}\.[A-Za-z]{2,}(?::\d{2,5})?(?:/[^\s"\'<>\\]{0,180})?')
X_PHOTO = re.compile(r'https://pbs\.twimg\.com/profile_images/\d{1,25}/[A-Za-z0-9_-]{1,100}_normal\.(?:jpe?g|png|webp)')
LINKEDIN_PHOTO = re.compile(r'https://media\.licdn\.com/dms/image/[^\s"\'<>\\]{10,600}')


def fact_tables(db):
    db.execute(FACT_SCHEMA)
    detail_sources.ensure(db)
    change_log.ensure(db)  # what a fact replaces is kept first (machine/change_log.py)


def clean_fact(field, value):
    """The fact as it is kept, or None when it isn't one: plain text on one line, cut to its field's length;
    links, handles, numbers and time zones only in their own shape."""
    if field not in FACT_FIELDS or not isinstance(value, str):
        return None
    text = ' '.join(''.join(c for c in value if c.isprintable() or c.isspace()).split())[:FACT_FIELDS[field]].strip()
    if field == 'website':
        text = text if WEBSITE.fullmatch(text) else ''
    elif field == 'linkedin_url':
        text = text.split('?')[0] if LINKEDIN.fullmatch(text.split('?')[0]) else ''
    elif field == 'x':
        text = text.lstrip('@') if re.fullmatch(r'@?[A-Za-z0-9_]{1,15}', text) else ''
    elif field == 'phone':
        text = text if re.fullmatch(r'\+?[0-9][0-9 ().-]{5,30}', text) and 6 <= len(re.sub(r'\D', '', text)) <= 15 else ''
    elif field == 'birthday':  # YYYY-MM-DD, or --MM-DD without the year
        text = text if birthday_value(text) else ''
    elif field == 'linkedin_since':  # the day they connected on LinkedIn (machine/people/linkedin_connections.py), YYYY-MM-DD
        text = text if re.fullmatch(r'20\d\d-[01]\d-[0-3]\d', text) else ''
    elif field == 'timezone':
        try:
            import zoneinfo
            zoneinfo.ZoneInfo(text)
        except Exception:
            text = ''
    return text or None


def details_on(db):
    """Whether every source's own values are kept beside the ones that count (detail_sources_step sets it)."""
    return bool(pref(db, 'detail_sources'))


def detail_sources_step(connect, config, now, stop=lambda: False, batch=200):
    """Follows the `detail_sources` flag: switched on, what is kept already gets its rows first, a batch per write.
    Switched off, the table is emptied, some rows per write. Returns how many batches it filled."""
    filled = 0
    with connect() as db:
        state = pref(db, 'detail_sources')
        if not feature_flags.on(config, detail_sources.FLAG):
            if state:
                set_pref(db, 'detail_sources', '')
            elif not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='detail_sources'").fetchone():
                return 0
        elif state == 'on':
            _own_code(db, config)
            return 0
        else:
            _own_code(db, config)
            fact_tables(db)
            contact_tables(db)
            set_pref(db, 'detail_sources', state or 'fill:')
    while not feature_flags.on(config, detail_sources.FLAG):
        with connect() as db:
            if stop() or not detail_sources.clear(db):
                return 0
    while not stop():
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            after = detail_sources.fill(db, (pref(db, 'detail_sources') or '')[5:], batch)
            set_pref(db, 'detail_sources', 'on' if after is None else 'fill:' + after)
        if after is None:
            break
        filled += 1
    return filled


def _own_code(db, config):
    """Keeps the owner's calling code where the rules read it: a number without its own compares by it."""
    code = phone_numbers.calling_code(config) or ''
    if (pref(db, 'detail_code') or '') != code:
        set_pref(db, 'detail_code', code)


def rules_on(db):
    """Whether the rules (detail_rules) choose the value that counts: once what was kept before has its rows."""
    return _read_pref(db, 'detail_sources') == 'on'


def own_code(db):
    """The owner's calling code for the rules (_own_code), None without one."""
    return _read_pref(db, 'detail_code') or None


def _read_pref(db, key):
    """pref without making its table: a Graph build only reads (machine/graph/setup.py, reads_only), else it starts over."""
    try:
        row = db.execute('SELECT value FROM enrich_prefs WHERE key=?', (key,)).fetchone()
    except sqlite3.OperationalError:  # no look-up or source has run here yet
        return None
    return row and row[0]


def not_right(db, identifiers):
    """{field: {value: the day it was said}} the owner said "Not right" to on this person, by any of their identifiers (person_edits)."""
    return joined_wrong(json.loads(r[0]).get('not_right') for r in db.execute(
        'SELECT fields FROM person_edits WHERE identifier IN (SELECT value FROM json_each(?))', (json.dumps(sorted(identifiers)),)))


def joined_wrong(all_of):
    out = {}
    for wrong in all_of:
        for field, values in (wrong or {}).items():
            out[field] = {**out.get(field, {}), **values}
    return out


def _held(db, identifiers, source=None):
    """What keeping these people's facts reads of them, at once: {'own': {identifier: {field: this source's rows}}, 'groups':
    {identifier: every identifier of that person (graph_identifiers)}, 'wrong': {identifier: not_right's}, 'code'}."""
    ids = json.dumps(list(identifiers))
    groups = {i: {i} for i in identifiers}
    try:
        for mine, other in db.execute('SELECT m.identifier,i.identifier FROM graph_identifiers m JOIN graph_identifiers i ON i.node_id=m.node_id '
                                      'WHERE m.identifier IN (SELECT value FROM json_each(?))', (ids,)):
            groups[mine].add(other)
    except sqlite3.OperationalError:  # no Graph here yet
        pass
    edits = {r[0]: json.loads(r[1]).get('not_right') for r in db.execute(
        'SELECT identifier,fields FROM person_edits WHERE identifier IN (SELECT value FROM json_each(?))', (json.dumps(sorted(set().union(*groups.values()))),))}
    return {'own': detail_sources.by_person(db, ids, source) if source else {}, 'groups': groups, 'code': own_code(db),
            'wrong': {i: joined_wrong(edits.get(g) for g in group) for i, group in groups.items() if any(edits.get(g) for g in group)}}


def _held_for_write(db, identifiers, source):
    """_held read before the write begins, so nobody waits for it; read again in the write when another one came between."""
    if db.in_transaction:
        return _held(db, identifiers, source)
    version = db.execute('PRAGMA data_version').fetchone()[0]
    held = _held(db, identifiers, source)
    db.execute('BEGIN IMMEDIATE')
    return held if db.execute('PRAGMA data_version').fetchone()[0] == version else _held(db, identifiers, source)


def domains(identifiers):
    return sorted({registrable(i.rsplit('@', 1)[1]) or i.rsplit('@', 1)[1] for i in identifiers if i.startswith('email:') and '@' in i})


def settle(db, identifier, fields, now, held=None):
    """The value that counts for one identifier, by the rules, from what its own sources say (never another identifier's: a
    merge can come undone). held: what _held read of many. Returns how many changed."""
    fields, changed = [f for f in fields if f in FACT_FIELDS], 0
    if not fields:
        return 0
    rows, held = detail_sources.everyone(db, [identifier], fields), held or _held(db, [identifier])
    group, wrong, code = held['groups'][identifier], held['wrong'].get(identifier) or {}, held['code']
    for field in fields:
        got = detail_rules.judge(field, rows.get(field) or [], code, wrong.get(field) or (), domains(group))
        row, had = got['row'], change_log.row(db, 'person_facts', identifier, field)
        if (row and [row[k] for k in FACT_ROW]) == (had and [had[k] for k in FACT_ROW]):
            continue
        same = row and had and [row[k] for k in FACT_ROW[:3]] == [had[k] for k in FACT_ROW[:3]]  # only read in another message
        rule = got['rule'] if row else 'not_right' if field in wrong else 'gone'
        if not same:
            change_log.keep(db, 'person_facts', had, row and row['value'], now, row['source'] if row else had['source'], event_id=row and row['event_id'], rule=rule,
                            compared=[r['id'] for g in got['groups'] for r in g], account_id=row and row['account_id'])
        if row:
            db.execute('INSERT INTO person_facts(identifier,field,value,rank,source,seen_at,account_id,event_id) VALUES(?,?,?,?,?,?,?,?) ON CONFLICT(identifier,field) DO UPDATE SET '
                       'value=excluded.value,rank=excluded.rank,source=excluded.source,seen_at=excluded.seen_at,account_id=excluded.account_id,event_id=excluded.event_id',
                       (identifier, field, row['value'], row['rank'], row['source'], row['seen_at'], row['account_id'], row['event_id']))
        else:
            db.execute('DELETE FROM person_facts WHERE identifier=? AND field=?', (identifier, field))
        changed += not same
    return changed


FACT_ROW = ('value', 'rank', 'source', 'account_id', 'event_id')
def read_in_gone(db, events=(), accounts=()):
    """Messages or accounts that go (deletion_reach.py): what they said of someone goes with them, here and in the log, and
    what another source says counts again."""
    if not detail_sources.kept(db):
        return 0
    events, now = sorted(int(e) for e in events if str(e).lstrip('-').isdigit()), timeutil.stamp()
    found = detail_sources.read_in(db, events, accounts)
    if found:
        detail_sources.drop_read_in(db, events, accounts)
        if rules_on(db):
            for identifier, fields in found.items():
                settle(db, identifier, sorted(fields), now)
        # what the rules left, or with them off; its line in the log is emptied below
        db.execute('DELETE FROM person_facts WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(events),))
        if accounts:
            db.execute('DELETE FROM person_facts WHERE account_id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(accounts)),))
    if events:
        try:
            nodes = [r[0] for r in db.execute('SELECT DISTINCT node_id FROM graph_events WHERE direct=1 AND event_id IN (SELECT value FROM json_each(?))', (json.dumps(events),))]
        except sqlite3.OperationalError:  # no Graph here yet
            nodes = []
        change_log.empty_messages(db, events, nodes)
    return len(found)


def decider(db):
    """decided for one build or page, or None with the rules off."""
    return functools.partial(decided, db, own_code(db)) if rules_on(db) else None


def decided(db, code, group, found, wrong):
    """A person's facts over all their identifiers (found: people_facts' of each), each field once: where they differ, by
    the rules over what every source says. wrong: what the owner said "Not right" to."""
    out, asked = {}, None
    for field in dict.fromkeys(f for facts in found for f in facts):
        facts = [f[field] for f in found if field in f]
        if len({f[0] for f in facts}) == 1 and field not in wrong:
            out[field] = max(facts, key=lambda f: (f[1], f[3]))
            continue
        asked = detail_sources.everyone(db, group) if asked is None else asked
        row = detail_rules.judge(field, asked.get(field) or [], code, wrong.get(field) or (), domains(group))['row']
        if row:
            out[field] = (row['value'], row['rank'], row['source'], row['seen_at'])
    return out


def _forgotten(db):
    """identifier -> whether that person was deleted permanently."""
    try:
        return forgotten_people.check(db)
    except Exception:
        return lambda identifier: False


def _source_says(db, identifier, fields, rank, source, now, account, ref, picked, event, own):
    """Keeps all one source gives about someone beside other sources' (detail_sources), whichever value counts. Returns the
    fields it says something else of than before. own: its rows of them until now."""
    other = []
    for name, given in fields.items():
        field = detail_sources.MANY.get(name, name)
        if given is None or (name in FACT_FIELDS and any(many in fields for many, one in detail_sources.MANY.items() if one == name)):
            continue  # not told, or among all of them below
        if field == 'address':
            values = [v for v in given if v[0]]
        elif field == 'name':  # as the source writes it; what they're called is counted from their messages
            values = [(name, None)] if (name := ' '.join(str(given).split())[:200]) else []
        elif field in FACT_FIELDS:
            pairs = [v if isinstance(v, tuple) else (v, None) for v in (given if name in detail_sources.MANY else [given])]
            values = [(value, label) for value, label in ((clean_fact(field, v), label) for v, label in pairs) if value]
        else:
            continue
        if detail_sources.offered(db, identifier, field, values, rank, source, now, account, ref, picked, own.get(field) or [], event):
            other.append(field)
    return other


def add_fact(db, identifier, field, value, rank, source, now, ref=None):
    """Keep one fact about someone where none is kept for that field yet, from any source (machine/people/notes_people.py: a birthday
    from the owner's own notes; ref: which note). True when kept."""
    fact_tables(db)
    value = clean_fact(field, value)
    if value is not None and details_on(db):
        detail_sources.offered(db, identifier, field, [(value, None)], rank, source, now, ref=ref)
        if rules_on(db):
            had = db.execute('SELECT 1 FROM person_facts WHERE identifier=? AND field=?', (identifier, field)).fetchone()
            return bool(settle(db, identifier, [field], now)) and not had
    if value is None or db.execute('SELECT 1 FROM person_facts WHERE identifier=? AND field=?', (identifier, field)).fetchone():
        return False
    db.execute('INSERT INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,?,?,?,?,?)', (identifier, field, value, int(rank), source, now))
    return True


def drop_fact(db, identifier, field, source, value):
    """Take back a fact a source kept, while it is still the one it kept (an undo). True when it went."""
    fact_tables(db)
    detail_sources.gone(db, [identifier], field, source, timeutil.stamp())
    if rules_on(db):
        return bool(settle(db, identifier, [field], timeutil.stamp()))
    row = db.execute('SELECT value,source FROM person_facts WHERE identifier=? AND field=?', (identifier, field)).fetchone()
    if not row or row['source'] != source or row['value'] != value:
        return False
    change_log.replace(db, 'person_facts', (identifier, field), None, timeutil.stamp(), source, 'undo')
    db.execute('DELETE FROM person_facts WHERE identifier=? AND field=?', (identifier, field))
    return True


def offer_facts(db, offers, source, now, picked=False, account=None):
    """Keeps what a connector read about people: offers are (identifiers, {field: value}, rank) and, where the source
    has them, its own record's id and the message it was read in (events.id); account: the connected account it was read
    with. A field it read and found empty is given empty; one it didn't read is left out. A fact of a higher
    rank stays; the same rank or higher replaces it, except that a source of the same rank that only says again what
    another's replaced changes nothing (two that disagree would take turns at every read), unless the owner just picked
    these values (picked: Save on an import). A field the same source now leaves empty (someone cleared their Slack
    title) goes. People deleted permanently get nothing. Returns how many facts changed."""
    fact_tables(db)
    gone, details, rules = _forgotten(db), details_on(db), rules_on(db)
    changed, held, seen, done = 0, None, [], set()
    if details:
        held = _held_for_write(db, dict.fromkeys(i for offer in offers for i in offer[0] if isinstance(i, str)), source)
    for ids, fields, rank, *more in offers:
        ref, event = (*more, None, None)[:2]
        for identifier in dict.fromkeys(ids):
            if not isinstance(identifier, str) or ':' not in identifier or gone(identifier):
                continue
            own = held['own'].get(identifier, {}) if details and identifier not in done else detail_sources.of(db, identifier, source) if details else {}  # two of its records can say something of one
            done.add(identifier)
            other = _source_says(db, identifier, fields, rank, source, now, account, ref, picked, event, own) if details else ()
            if rules:
                changed += settle(db, identifier, other, now, held) if other else 0
                seen += [(now, identifier, f, source, now) for f in fields if f in FACT_FIELDS and f not in other]
                continue
            for field, raw in fields.items():
                if field not in FACT_FIELDS:
                    continue
                value = clean_fact(field, raw)
                row = db.execute('SELECT value,rank,source FROM person_facts WHERE identifier=? AND field=?', (identifier, field)).fetchone()
                if value is None:
                    if row and row[2] == source and raw is not None and not (
                            details and ref and any(r['source'] == source for r in detail_sources.rows(db, identifier, field))):  # another record of the source has one
                        change_log.replace(db, 'person_facts', (identifier, field), None, now, source, 'cleared')
                        db.execute('DELETE FROM person_facts WHERE identifier=? AND field=?', (identifier, field))
                        changed += 1
                    continue
                if row and (row[1] > rank or (row[0] == value and row[1] == rank)):
                    if row[0] == value:
                        db.execute('UPDATE person_facts SET seen_at=? WHERE identifier=? AND field=?', (now, identifier, field))
                    continue
                if row and row[1] == rank and row[2] != source and not picked and change_log.says_again(db, identifier, field, source, value, rank):
                    continue
                change_log.replace(db, 'person_facts', (identifier, field), value, now, source)
                db.execute('INSERT INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,?,?,?,?,?) ON CONFLICT(identifier,field) DO UPDATE SET '
                           'value=excluded.value,rank=excluded.rank,source=excluded.source,seen_at=excluded.seen_at,account_id=NULL,event_id=NULL',
                           (identifier, field, value, int(rank), source, now))
                changed += 1
    db.executemany('UPDATE person_facts SET seen_at=? WHERE identifier=? AND field=? AND source=? AND seen_at<?', seen)
    return changed


def put_fact(db, identifier, field, value, rank, source, now):
    """Keeps one fact as given, whatever was there: the owner's own word (machine/people/person_birthday.py), an empty one included."""
    fact_tables(db)
    if details_on(db):
        detail_sources.offered(db, identifier, field, [(value, None)], rank, source, now, picked=True)
    change_log.replace(db, 'person_facts', (identifier, field), value, now, source)
    db.execute('INSERT INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,?,?,?,?,?) ON CONFLICT(identifier,field) DO UPDATE SET '
               'value=excluded.value,rank=excluded.rank,source=excluded.source,seen_at=excluded.seen_at,account_id=NULL,event_id=NULL', (identifier, field, value, int(rank), source, now))


def drop_facts(db, identifiers, field, source, keep=None):
    """Removes a source's facts of a field under these identifiers (all but keep)."""
    fact_tables(db)
    detail_sources.gone(db, identifiers, field, source, timeutil.stamp(), keep)
    if rules_on(db):  # another source's value counts again
        for identifier in sorted(set(identifiers) - {keep}):
            settle(db, identifier, [field], timeutil.stamp())
        return
    change_log.keep_rows(db, 'person_facts', db.execute('SELECT * FROM person_facts WHERE field=? AND source=? AND identifier IN (SELECT value FROM json_each(?)) '
                                                        'AND identifier IS NOT ?', (field, source, json.dumps(sorted(identifiers)), keep)),
                         timeutil.stamp(), source)
    db.execute('DELETE FROM person_facts WHERE field=? AND source=? AND identifier IN (SELECT value FROM json_each(?)) AND identifier IS NOT ?',
               (field, source, json.dumps(sorted(identifiers)), keep))


def people_facts(db, fields=None, ids=None):
    """{identifier: {field: (value, rank, source, seen_at)}}; ids: only these identifiers (a person's page), by the key. In one
    order either way: a build of only some people writes what one over everyone does."""
    try:
        rows = (db.execute('SELECT identifier,field,value,rank,source,seen_at FROM person_facts WHERE identifier IN (SELECT value FROM json_each(?)) ORDER BY rowid',
                           (json.dumps(sorted({str(i) for i in ids})),)).fetchall() if ids is not None else
                db.execute('SELECT identifier,field,value,rank,source,seen_at FROM person_facts ORDER BY rowid').fetchall())
    except Exception:
        return {}
    out = {}
    for identifier, field, value, rank, source, seen_at in rows:
        if fields is None or field in fields:
            out.setdefault(identifier, {})[field] = (value, rank, source, seen_at)
    return out


def best_facts(found, fields=None):
    """The best of each field over a person's identities: the highest rank, then the latest."""
    best = {}
    for facts in found:
        for field, fact in facts.items():
            if (fields is None or field in fields) and (field not in best or (fact[1], fact[3]) > (best[field][1], best[field][3])):
                best[field] = fact
    return best


def with_facts(profile, found):
    """A person's profile with their facts: one they or a record state beats the look-up's guess; each says where it
    came from and when (sources). Their headline and bio aren't copied here (VIEW_FACTS)."""
    best = best_facts(found, [f for f in FACT_FIELDS if f not in VIEW_FACTS + KEPT_FACTS])
    if not best:
        return profile
    profile = dict(profile or {})
    sources = dict(profile.get('sources') or {})
    for field, (value, rank, source, seen_at) in best.items():
        if field in profile and profile[field] and rank <= 0:
            continue
        profile[field] = value
        sources[field] = {'from': FACT_SOURCES.get(source, source), 'at': seen_at[:10], 'own': rank >= STATED}
    profile['sources'] = sources
    return profile


def view_facts(db, ids):
    """A person's headline and bio in their own words, for their page."""
    found = people_facts(db, VIEW_FACTS, ids)
    best = best_facts([found[i] for i in ids if i in found])
    return {field: {'text': value, 'from': FACT_SOURCES.get(source, source), 'at': seen_at[:10]}
            for field, (value, rank, source, seen_at) in best.items()}


def more_about(db, ids):
    """What a look-up said of someone beyond the graph's profile (PERSON_MORE), for their page: {'about_me', 'since',
    'before'}, each only when known. From the first of their identities with a profile, as graph.person_shown."""
    marks = ','.join('?' for _ in ids)
    found = {r[0]: r[1] for r in db.execute(f"SELECT identifier,profile FROM person_profiles WHERE status='found' AND profile IS NOT NULL "
                                            f'AND identifier IN ({marks})', list(ids))} if ids else {}
    try:
        profile = next((json.loads(found[i]) for i in ids if i in found), None) or {}
    except ValueError:
        profile = {}
    before = [{k: str(r[k]) for k in ('title', 'company') if r.get(k)} for r in profile.get('before') or () if isinstance(r, dict)]
    out = {'about_me': profile.get('about'), 'since': profile.get('since'), 'before': [r for r in before if r][:PREVIOUS_ROLES]}
    return {k: v for k, v in out.items() if v}


def month_year(value):
    """"Feb 2014" for 2014-02, "2014" for 2014: in English, for a model to read."""
    year, _, month = str(value or '').partition('-')
    return f'{MONTHS[int(month) - 1].capitalize()} {year}' if month.isdigit() and 1 <= int(month) <= 12 else year


def prep_bits(db, ids):
    """What a preparation adds about someone from a look-up, as short bits: their role history on one line, and their
    about text only when they state no bio of their own (a connector's). At most about 400 characters a person."""
    more = more_about(db, ids)
    bits, role = [], []
    if more.get('since'):
        role.append('in this role since ' + month_year(more['since']))
    if more.get('before'):
        role.append('before: ' + ', '.join(' at '.join(x for x in (r.get('title'), r.get('company')) if x) for r in more['before']))
    if role:
        bits.append(', '.join(role))
    if more.get('about_me') and not view_facts(db, ids).get('bio'):
        bits.append('about (looked up): ' + more['about_me'])
    return bits


def slack_facts(user):
    """What someone put on their own Slack profile: title, phone and time zone."""
    profile = user.get('profile') or {}
    if user.get('is_bot') or user.get('deleted') or not user.get('id'):
        return None
    return (['slack:' + str(user['id'])], {'name': profile.get('real_name') or user.get('real_name') or '', 'title': profile.get('title') or '', 'phone': profile.get('phone') or '',
                                           'timezone': user.get('tz') or ''}, STATED)


def google_facts(person, read=()):
    """Job title, company, phone and birthday from a Google contact or directory person: their own profile says it
    (STATED), or the owner's contact or the directory does (RECORD). A birthday is kept under their phone numbers too, so
    someone the owner only chats with gets it. read, with detail_sources on: the fields that were asked. Every number with
    its label and the postal addresses go along then, as `phones` and `addresses`, and what was asked and isn't there
    goes as empty."""
    kind = lambda item: ((item.get('metadata') or {}).get('source') or {}).get('type')
    ids = ['email:' + str(e.get('value')).strip().lower() for e in (person.get('emailAddresses') or [])
           if isinstance(e, dict) and '@' in str(e.get('value') or '')]
    born = google_birthday(person)
    phone_ids = [i for i in (phone_identifier(n.get('canonicalForm')) for n in (person.get('phoneNumbers') or []) if isinstance(n, dict)) if i]
    lives = google_addresses(person) if read else []
    if not ids and not (read and phone_ids):
        return ([(phone_ids, {'birthday': born}, STATED if kind(born_of(person)) == 'PROFILE' else RECORD)] if born and phone_ids else [])
    orgs = [o for o in person.get('organizations') or [] if isinstance(o, dict) and (o.get('title') or o.get('name')) and not o.get('endDate')]
    org = min(orgs, key=lambda o: (not (o.get('metadata') or {}).get('primary'), kind(o) != 'PROFILE')) if orgs else {}
    phones = [n for n in person.get('phoneNumbers') or [] if isinstance(n, dict) and n.get('canonicalForm')]
    out = []
    if org and ids:
        out.append((ids, {'title': org.get('title') or '', 'company': org.get('name') or ''}, STATED if kind(org) == 'PROFILE' else RECORD))
    if phones and ids:
        every = [(str(n.get('canonicalForm') or n.get('value')), n.get('type')) for n in person['phoneNumbers']
                 if isinstance(n, dict) and (n.get('canonicalForm') or n.get('value'))]
        more = {'phones': every} if read and (len(every) > 1 or every[0][1]) else {}
        out.append((ids, {'phone': str(phones[0]['canonicalForm']), **more}, RECORD))
    if born:
        out.append((list(dict.fromkeys(ids + phone_ids)), {'birthday': born}, STATED if kind(born_of(person)) == 'PROFILE' else RECORD))
    if lives:
        out.append((list(dict.fromkeys(ids + phone_ids)), {'addresses': lives}, RECORD))
    empty = {**({'title': '', 'company': ''} if 'organizations' in read and not org else {}), **({'phone': ''} if 'phoneNumbers' in read and not phones else {}),
             **({'birthday': ''} if 'birthdays' in read and not born else {}), **({'addresses': []} if 'addresses' in read and not lives else {})}
    if 'names' in read:
        given = min((n for n in person.get('names') or [] if isinstance(n, dict) and n.get('displayName')), key=lambda n: kind(n) != 'PROFILE', default={})
        empty['name'] = str(given.get('displayName') or '')
    if empty:
        out.append((list(dict.fromkeys(ids + phone_ids)), empty, RECORD))
    return out


def google_addresses(person):
    """[(a Google contact's postal address as kept, its label)]."""
    return [(detail_sources.address(a.get('formattedValue'), street=a.get('streetAddress'), box=a.get('poBox'), postal=a.get('postalCode'), city=a.get('city'),
                                    region=a.get('region'), country=a.get('countryCode') or a.get('country')), a.get('type'))
            for a in person.get('addresses') or [] if isinstance(a, dict) and a.get('formattedValue')]


def born_of(person):
    """A Google person's birthday entry with a month and day, their own profile's first."""
    days = [b for b in person.get('birthdays') or [] if isinstance(b, dict) and isinstance(b.get('date'), dict)
            and b['date'].get('month') and b['date'].get('day')]
    return min(days, key=lambda b: (not (b.get('metadata') or {}).get('primary'),)) if days else {}


def google_birthday(person):
    """A Google contact's birthday as YYYY-MM-DD, or --MM-DD when the year isn't known; '' without one."""
    date = born_of(person).get('date') or {}
    try:
        month, day, year = int(date.get('month') or 0), int(date.get('day') or 0), int(date.get('year') or 0)
    except (TypeError, ValueError):
        return ''
    if not (1 <= month <= 12 and 1 <= day <= 31):
        return ''
    return f'{year:04d}-{month:02d}-{day:02d}' if 1000 <= year <= 9999 else f'--{month:02d}-{day:02d}'


def facts_from_signals(connect, now):
    """Once: the facts already in stored signals (LinkedIn headlines, CRM job titles), so people read before facts
    were kept get them too. Returns how many were kept."""
    with connect() as db:
        fact_tables(db)
        db.execute('CREATE TABLE IF NOT EXISTS enrich_prefs(key TEXT PRIMARY KEY,value TEXT NOT NULL)')
        if db.execute("SELECT 1 FROM enrich_prefs WHERE key='facts_from_signals'").fetchone():
            return 0
        offers = {}
        for event, account, kind, metadata, at in db.execute("SELECT id,account_id,kind,metadata,occurred_at FROM events WHERE deleted=0 AND kind IN "
                                             "('linkedin.message','salesflare.email','salesflare.meeting') ORDER BY occurred_at"):
            try:
                m = json.loads(metadata or '{}')
            except ValueError:
                continue
            if kind == 'linkedin.message' and m.get('headline') and m.get('conversation_id') and not m.get('group'):
                offers[('li:' + str(m['conversation_id']), 'headline')] = (str(m['headline']), STATED, 'linkedin', account, event)
            for c in (m.get('contacts') or ()) if kind != 'linkedin.message' else ():
                if isinstance(c, dict) and '@' in str(c.get('email') or '') and c.get('role'):
                    offers[('email:' + str(c['email']).lower(), 'title')] = (str(c['role']), RECORD, 'salesflare', account, event)
        kept = 0
        for (identifier, field), (value, rank, source, account, event) in offers.items():
            kept += offer_facts(db, [([identifier], {field: value}, rank, None, event)], source, now, account=account)
        db.execute("INSERT INTO enrich_prefs(key,value) VALUES('facts_from_signals',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (now,))
    return kept


def photo(db, key):
    """(bytes, type) of a saved photo by its key, for the dashboard."""
    if not re.fullmatch(r'[0-9a-f]{32}', str(key or '')):
        return None
    row = db.execute('SELECT data,type FROM person_photos WHERE key=?', (key,)).fetchone()
    return (bytes(row[0]), row[1]) if row and row[1] in ('image/jpeg', 'image/png', 'image/webp', 'image/x-icon') else None


def people_status(db):
    counts = dict(db.execute('SELECT status,count(*) FROM person_profiles GROUP BY status').fetchall())
    return {'on': people_on(db), 'found': counts.get('found', 0), 'unknown': counts.get('none', 0), 'errors': counts.get('error', 0)}
