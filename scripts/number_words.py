"""Writes machine/learning/number_words.json: the words for numbers in many languages, from Unicode CLDR as the ICU library on this
computer has them (libicui18n), never a list of our own. machine/learning/said_numbers.py reads it. Run it again for a new language:

    python3 scripts/number_words.py"""
import ctypes
import ctypes.util
import json
import re
from pathlib import Path

LANGUAGES = 'en nl fr de es it pt pt_PT ru ja ko zh zh_Hant sv da nb pl cs uk tr'.split()  # the app's own first
NUMBERS = [*range(1, 32), 35, 40, 45, 50, 55, 60, 70, 75, 80, 90, 100, 120, 150, *range(200, 1000, 100), 1000]
OUT = Path(__file__).resolve().parent.parent / 'machine/learning/number_words.json'
SPELLOUT, DEFAULT_RULESET, PUBLIC_RULESETS = 5, 6, 7


def library():
    name = ctypes.util.find_library('icui18n')
    lib, version = ctypes.CDLL(name), re.search(r'\.so\.(\d+)', name).group(1)
    return lambda f: getattr(lib, f'{f}_{version}'), version


def main():
    f, version = library()
    f('unum_open').restype = ctypes.c_void_p
    words = {}
    for language in LANGUAGES:
        error = ctypes.c_int(0)
        fmt = ctypes.c_void_p(f('unum_open')(SPELLOUT, None, 0, language.encode(), None, ctypes.byref(error)))
        assert error.value <= 0, (language, error.value)

        def text(call):
            buffer, error = (ctypes.c_uint16 * 8000)(), ctypes.c_int(0)
            size = call(buffer, 8000, ctypes.byref(error))
            assert error.value <= 0, (language, error.value)
            return bytes(memoryview(buffer).cast('B'))[:size * 2].decode('utf-16-le')
        rulesets = [r for r in text(lambda b, n, e: f('unum_getTextAttribute')(fmt, PUBLIC_RULESETS, b, n, e)).split(';') if r and 'year' not in r and 'financial' not in r]
        for rule in rulesets:
            raw = (ctypes.c_uint16 * (len(rule) + 1))(*[ord(c) for c in rule], 0)
            error = ctypes.c_int(0)
            f('unum_setTextAttribute')(fmt, DEFAULT_RULESET, raw, len(rule), ctypes.byref(error))
            assert error.value <= 0, (language, rule, error.value)
            for n in NUMBERS:
                said = text(lambda b, size, e, n=n: f('unum_formatInt64')(fmt, ctypes.c_int64(n), b, size, None, e))
                said = ' '.join(re.sub(r'[\u00ad\u200b]', '', said).casefold().replace('-', ' ').split())
                if said and not re.search(r'\d', said):
                    words.setdefault(said, set()).add(n)
    by_number = {}
    for word, numbers in sorted(words.items()):
        for n in numbers:
            by_number.setdefault(n, []).append(word)
    OUT.write_text(json.dumps({'from': f'Unicode CLDR through ICU {version}, by scripts/number_words.py', 'words': {str(n): '|'.join(by_number[n]) for n in sorted(by_number)}},
                              ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
    print(len(words), 'words', OUT.stat().st_size, 'bytes')


if __name__ == '__main__':
    main()
