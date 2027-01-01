"""Phone numbers in international form, read with the owner's own country when a number has none: a CSV import's fixes
(machine/people/crm_fixes.py), Network discovery and the phone's calls."""
import re

LAYER = 0  # numbers and countries, plain code (a leaf)

PHONE = re.compile(r'\+[1-9]\d{6,14}')
CALLING = {'BE': '32', 'NL': '31', 'FR': '33', 'DE': '49', 'GB': '44', 'IE': '353', 'ES': '34', 'PT': '351', 'IT': '39',
           'CH': '41', 'AT': '43', 'LU': '352', 'DK': '45', 'SE': '46', 'NO': '47', 'FI': '358', 'PL': '48', 'CZ': '420',
           'GR': '30', 'RO': '40', 'HU': '36', 'EE': '372', 'LT': '370', 'LV': '371', 'US': '1', 'CA': '1', 'AU': '61',
           'NZ': '64', 'IN': '91', 'SG': '65', 'ZA': '27', 'BR': '55', 'MX': '52', 'JP': '81', 'IL': '972', 'AE': '971'}
ZONES = {'Brussels': 'BE', 'Amsterdam': 'NL', 'Paris': 'FR', 'Berlin': 'DE', 'London': 'GB', 'Dublin': 'IE', 'Madrid': 'ES',
         'Lisbon': 'PT', 'Rome': 'IT', 'Zurich': 'CH', 'Vienna': 'AT', 'Luxembourg': 'LU', 'Copenhagen': 'DK',
         'Stockholm': 'SE', 'Oslo': 'NO', 'Helsinki': 'FI', 'Warsaw': 'PL', 'Prague': 'CZ', 'Athens': 'GR',
         'Bucharest': 'RO', 'Budapest': 'HU', 'Tallinn': 'EE', 'Vilnius': 'LT', 'Riga': 'LV', 'Toronto': 'CA',
         'Vancouver': 'CA', 'Montreal': 'CA', 'Auckland': 'NZ', 'Kolkata': 'IN', 'Calcutta': 'IN', 'Singapore': 'SG',
         'Johannesburg': 'ZA', 'Sao_Paulo': 'BR', 'Mexico_City': 'MX', 'Tokyo': 'JP', 'Jerusalem': 'IL', 'Dubai': 'AE'}


def region_of(config):
    """The owner's country (two letters) for phone numbers and dates: `country` in the config, else the time zone's."""
    country = str((config or {}).get('country') or '').strip().upper()
    if country in CALLING:
        return country
    zone = str((config or {}).get('timezone') or '')
    if zone.startswith('America/') and zone.split('/')[-1] not in ZONES:
        return 'US' if zone.split('/')[-1] in ('New_York', 'Chicago', 'Denver', 'Los_Angeles', 'Phoenix', 'Anchorage', 'Detroit') else None
    if zone.startswith('Australia/'):
        return 'AU'
    return ZONES.get(zone.split('/')[-1])


def calling_code(config):
    """The calling code ('32') a number without its own is read in: the owner's region (region_of), else their
    language's (locale). None when neither says. Network discovery and the phone's calls read numbers with it."""
    from machine import locale_prefs  # noqa: PLC0415
    return CALLING.get(region_of(config) or (locale_prefs.region((config or {}).get('locale')) or '').upper())


def phone(value, code):
    """The number in international form (+32475123456), or None when it can't be read for sure."""
    if re.search(r'[a-z]', value, re.I):
        return None
    raw = re.sub(r'\(0\)', '', value)
    digits = re.sub(r'[^\d+]', '', raw)
    if digits.count('+') > 1 or ('+' in digits and not digits.startswith('+')):
        return None
    if digits.startswith('+'):
        fixed = digits
    elif digits.startswith('00'):
        fixed = '+' + digits[2:]
    elif code == '1' and len(digits) == 10:
        fixed = '+1' + digits
    elif code == '1' and len(digits) == 11 and digits.startswith('1'):
        fixed = '+' + digits
    elif code == '39':
        fixed = '+39' + digits
    elif code and digits.startswith('0') and not digits.startswith('00'):
        fixed = '+' + code + digits[1:]
    else:
        return None
    return fixed if re.fullmatch(r'\+[1-9]\d{7,14}', fixed) else None


def same(a, b, code=None):
    """One number written in two ways. code: the owner's calling code, for one without its own. Where a number can't be read by
    itself (no home country known, or written as at home without the 0, as in Brazil), it is the other one without its country code."""
    one, two = phone(a, code), phone(b, code)
    if one and two:
        return one == two
    near, full = sorted((re.sub(r'\D', '', v).lstrip('0') for v in (one or a, two or b)), key=len)
    return near == full or len(near) >= 8 and full.endswith(near) and len(full) - len(near) <= 3


def number(value, code=None):
    """value in E.164 (+15550100), or None: with its country code (+, 00), else in the owner's region (code)."""
    text = str(value or '').strip()
    if not text:
        return None
    found = phone(text, code)
    return found if found and PHONE.fullmatch(found) else None
