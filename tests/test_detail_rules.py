"""Which of what the sources say counts (machine/sources/detail_rules.py), over the made-up cases of detail_cases.txt, which were
written before the rules. All birthday, phone, owner and removal cases must be right, 98% of all, and no more than 10% of the
clear ones undecided."""
import datetime as dt
import json
import random
import re
import unittest
from pathlib import Path

from machine.sources import detail_rules

SOURCES = {'li': ('linkedin', 2), 'sl': ('slack', 2), 'x': ('x', 2), 'np': ('google', 2), 'go': ('google', 1), 'ld': ('leaddelta', 1),
           'ou': ('outlook', 1), 'fb': ('facebook', 1), 'sf': ('salesflare', 1), 'gc': ('google_calendar', 1), 'no': ('notes', 1),
           'lu': ('lookup', 0), 'me': ('owner', 3)}
CLAIM = re.compile(r'(\w\w?)(#\d)?(\*)? (.+) @(\d+)(>\d+|-)?')


def day(n):
    return (dt.datetime(2026, 1, 1, 8, tzinfo=dt.timezone.utc) + dt.timedelta(days=int(n))).isoformat()


def value_of(field, text):
    if field != 'address':
        return text
    line, postal, country = text.rsplit('/', 2)
    return json.dumps({'line': line, **({'postal': postal} if postal else {}), **({'country': country} if country else {})}, sort_keys=True, ensure_ascii=False)


def read():
    for number, line in enumerate((Path(__file__).parent / 'detail_cases.txt').read_text(encoding='utf-8').splitlines(), 1):
        if not line or line.startswith('#'):
            continue
        about, said, answer = line.split(' | ')
        field, _, extra = about.partition(' ')
        rows, wrong = [], []
        for claim in said.split(' ; '):
            if claim.startswith('not '):
                wrong.append(value_of(field, claim[4:]))
                continue
            short, record, picked, text, first, then = CLAIM.fullmatch(claim).groups()
            source, rank = SOURCES[short]
            changed = day(then[1:]) if then and then != '-' else None if then else day(first)
            rows.append({'id': len(rows) + 1, 'source': source, 'rank': rank, 'ref': record, 'value': value_of(field, text), 'first_at': day(first), 'changed_at': changed,
                         'seen_at': day(90), 'how': 'picked' if picked else 'field'})
        wrong = {w: max((detail_rules.said_on(r) for r in rows if detail_rules.same(field, w, r['value'], extra if field == 'phone' else None)), default=day(0)[:10]) for w in wrong}  # said when a source had it, as the page does
        kind, _, value = answer.partition(' ')
        yield number, line, field, rows, wrong, {'code': extra if field == 'phone' else None, 'domains': [extra] if field == 'company' and extra else []}, kind, value


class DetailRules(unittest.TestCase):
    def test_the_cases(self):
        off, sure, clear, unsure, cases = [], [], 0, 0, 0
        for number, line, field, rows, wrong, more, kind, value in read():
            cases += 1
            got = detail_rules.judge(field, rows, wrong=wrong, **more)
            shown = got['row'] and got['row']['value']
            right = got['kind'] == kind and (not value or shown == value)
            clear, unsure = clear + (kind != 'undecided'), unsure + (kind != 'undecided' and got['kind'] == 'undecided')
            if not right:
                off.append((number, line, got['kind'], shown))
                if field in ('birthday', 'phone') or wrong or any(r['rank'] == 3 for r in rows):
                    sure.append(number)
        self.assertGreaterEqual(cases, 240)
        self.assertEqual(sure, [], off)
        self.assertLessEqual(len(off), cases * .02, off)
        self.assertLessEqual(unsure, clear * .1)

    def test_the_order_they_were_read_in_never_matters(self):
        dice = random.Random(3)
        for number, line, field, rows, wrong, more, *_ in read():
            first = detail_rules.judge(field, rows, wrong=wrong, **more)
            for _ in range(5):
                mixed = [{**r, 'id': n} for n, r in enumerate(dice.sample(rows, len(rows)))]
                again = detail_rules.judge(field, mixed, wrong=wrong, **more)
                self.assertEqual((again['kind'], again['row'] and again['row']['value']), (first['kind'], first['row'] and first['row']['value']), line)


if __name__ == '__main__':
    unittest.main()
