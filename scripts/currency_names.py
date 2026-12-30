#!/usr/bin/env python3
"""Make machine/admin/currency_names.json, the currency names a mail may write instead of a code or a sign, from CLDR (Unicode's
locale data, which has them by language). Run by hand when CLDR or the app's languages change; the app itself fetches nothing.

    python3 scripts/currency_names.py <folder with cldr-json's currencies.json of each language as <language>.json, and data.json>
    python3 scripts/currency_names.py <the same folder> --countries > machine/admin/country_currencies.json

data.json is cldr-core/supplemental/currencyData.json. For each currency: its full names in the app's languages and in the languages
of the countries that pay with it, and for the currencies whose name no other country uses (ALONE) their own word ("baht",
"forint"), unless some language has it for another one too: "dirham" or "krone" alone says nothing. Currencies with three decimals are left out (checks.THREE)."""
import json
import sys
import unicodedata
from pathlib import Path

APP = ('en', 'nl', 'fr', 'de', 'es', 'pt', 'it', 'ja', 'ko', 'zh', 'ru')
HOME = {'ar': 'AED SAR EGP MAD QAR', 'bg': 'BGN', 'cs': 'CZK', 'da': 'DKK', 'el': 'EUR', 'et': 'EUR', 'fa': 'IRR', 'fi': 'EUR', 'he': 'ILS', 'hi': 'INR', 'hr': 'EUR BAM',
        'hu': 'HUF', 'id': 'IDR', 'is': 'ISK', 'ka': 'GEL', 'lt': 'EUR', 'lv': 'EUR', 'ms': 'MYR SGD', 'nb': 'NOK', 'pl': 'PLN', 'ro': 'RON MDL', 'sk': 'EUR', 'sl': 'EUR',
        'sr': 'RSD BAM', 'sv': 'SEK', 'th': 'THB', 'tr': 'TRY', 'uk': 'UAH', 'vi': 'VND'}
CODES = set(' '.join(HOME.values()).split()) | set('USD GBP CAD AUD NZD HKD TWD MXN ARS CLP COP JPY CNY KRW RUB PHP BRL CHF ZAR PEN UYU PKR KZT'.split())
ALONE = set('EUR BGN BRL CNY GEL HUF IDR ILS JPY KRW KZT MYR PLN THB TRY UAH VND ZAR'.split())
FIRST = ('fr', 'es', 'pt', 'it', 'ro', 'ar', 'fa', 'he', 'id', 'ms', 'vi', 'pl')  # the currency's own word comes first ("dirham marocain")


def same(name):
    return ' '.join(unicodedata.normalize('NFKC', name).replace('\u200f', '').casefold().split())


def countries(folder):
    """{country: the currency it pays with today}, for machine/admin/country_currencies.json (--countries)."""
    region = json.loads((folder / 'data.json').read_text())['supplemental']['currencyData']['region']
    now = {land: [code for row in rows for code, use in row.items() if '_to' not in use and use.get('_tender') != 'false'] for land, rows in region.items()}
    return {land: codes[0] for land, codes in sorted(now.items()) if len(codes) == 1}  # with two nothing is sure


def main(folder):
    tender = {code for region in json.loads((folder / 'data.json').read_text())['supplemental']['currencyData']['region'].values() for row in region
              for code, use in row.items() if '_to' not in use and use.get('_tender') != 'false'} | {'BGN'}
    tender.discard('KPW')  # no shop writes to anybody in North Korean won
    names, own = {}, {}
    for path in sorted(folder.glob('*.json')):
        if path.stem == 'data':
            continue
        for code, row in json.loads(path.read_text())['main'][path.stem]['numbers']['currencies'].items():
            if code not in tender:
                continue
            for key, name in row.items():
                if key == 'symbol-alt-narrow' and len(name) == 1 and not name.isascii() and not name.isalpha():
                    names.setdefault(name, set()).add(code)  # "₾"
                if not key.startswith('displayName'):
                    continue
                name = same(name)
                words = name.replace('-', ' ').split()
                word = words[0] if path.stem in FIRST else words[-1]
                own.setdefault(word, set()).add(code)
                if code in CODES and (path.stem in APP or code in HOME.get(path.stem, '').split()):
                    names.setdefault(name, set()).add(code)
                    if code in ALONE:
                        names.setdefault(word, set())
    for word, codes in own.items():
        if word in names:
            names[word] |= codes
    out = {}
    for name, codes in sorted(names.items()):
        if len(codes) == 1 and (len(name) > 1 or not name.isalpha()) and not any(c.isdigit() for c in name):
            out.setdefault(min(codes), []).append(name)
    print(json.dumps({code: out[code] for code in sorted(out) if code in CODES}, ensure_ascii=False, indent=0))


if __name__ == '__main__':
    if '--countries' in sys.argv:
        print(json.dumps(countries(Path(sys.argv[1])), indent=0))
    else:
        main(Path(sys.argv[1]))
