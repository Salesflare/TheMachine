"""Makes machine/han_readings.txt: how the Chinese characters people write names with read in Latin letters (pinyin, without tones), from
the Unicode Han Database: python3 scripts/han_readings.py Unihan_Readings.txt (in https://www.unicode.org/Public/16.0.0/ucd/Unihan.zip).

Only characters of the two everyday sets, GB 2312 (simplified) and Big5 (traditional): a line for each reading, with its characters."""
import collections
import sys
import unicodedata
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'machine/han_readings.txt'


def everyday(char):
    for codec in ('gb2312', 'big5'):
        try:
            char.encode(codec)
            return True
        except UnicodeEncodeError:
            pass
    return False


def main(path):
    found = collections.defaultdict(list)
    for line in filter(lambda x: x.startswith('U+'), Path(path).read_text(encoding='utf-8').splitlines()):
        code, _, rest = line.partition('\t')
        field, _, value = rest.partition('\t')
        if field == 'kMandarin' and everyday(char := chr(int(code[2:], 16))):
            plain = unicodedata.normalize('NFD', value.split()[0]).replace('u\u0308', 'v')
            found[''.join(c for c in plain if c.isascii())].append(char)
    OUT.write_text(''.join(f"{reading} {''.join(chars)}\n" for reading, chars in sorted(found.items())), encoding='utf-8')


if __name__ == '__main__':
    main(sys.argv[1])
