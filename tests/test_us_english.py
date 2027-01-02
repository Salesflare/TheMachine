"""User-facing English is US English (Organization, color, -ize). The other languages' catalogs and the glossary
(i18n/, besides en.json) and the help articles in those languages (docs/help/<lang>/) are not English and are
skipped.

Checks prose only: Markdown outside code, the dashboard and scripts, and comments and strings in Python. Identifiers,
stored values and API fields keep their old spelling (a bare lowercase literal like 'cancelled', an attribute, a call,
an object key), and so do quoted user content and third-party names, listed in ALLOWED.
"""
import io
import pathlib
import re
import subprocess
import tokenize
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
UK = re.compile(r'(?<![\w.$#/-])((?:re)?organis(?:e|ed|es|ing|er|ers|ation|ations)|colour(?:s|ed|ing)?|behaviours?'
                r'|favour(?:s|ed|ite|ites)?|honour(?:s|ed|ing)?|neighbours?|centre[sd]?|cancell(?:ed|ing)|licences?|catalogues?'
                r'|analys(?:e|ed|ing)|judgements?|labell(?:ed|ing)|recognis(?:e|ed|es|ing|able)|summaris(?:e|ed|es|ing)'
                r'|prioritis(?:e|ed|es|ing)|personalis(?:e|ed|ation)|authoris(?:e|ed|es|ing|ation)|customis(?:e|ed|ation)'
                r'|optimis(?:e|ed|ation)|normalis(?:e|ed|es|ing)|realis(?:e|ed|es|ing)|minimis(?:e|ed|ation)|travell(?:ed|ing)'
                r'|modell(?:ed|ing)|fulfilment|programmes?|grey|defence|whilst|learnt|acknowledgements?)(?![\w(-])', re.I)
SKIP = {'LICENSE', 'THIRD_PARTY_NOTICES.md', 'TRADEMARKS.md', 'package-lock.json', 'package.json', 'pins/wacli-pin.json', 'tests/test_us_english.py',
        'tests/click-speed-fixture.json'}  # the Machine's recorded answers (stored values, like sandbox/fixtures/)
SUFFIXES = {'.py', '.md', '.html', '.mjs', '.js', '.ts', '.json', '.sh', '.ps1', '.webmanifest', '.yml', '.yaml', '.txt'}
# (file name or path, words on the line): kept on purpose
ALLOWED = [
    ('chat.py', 'learned|learnt|remembered'),  # matches what the model writes (machine/chat.py)
    ('machine/skills/core.py', "'LICENCE'"),  # a file name in third-party skills
    ('shell-palette-actions.js', "keywords:'organisation organization"),  # the palette finds it typed either way (dashboard/)
    ('test_dismiss_and_snooze.py', "I didn't realise"),  # a reason as the owner types it
    ('test_crm.py', "'Organisation'"),  # a spreadsheet's column header as it may be written
    ('error_words.py', 'operation cancelled canceled'),  # error words as systems spell them, both kept
    # made-up mail as its senders write it, in held-out eval sets whose hashes are frozen (evals/opportunity-discovery/FROZEN)
    ('hy-1.json', 'handed to a neighbour at number 14'),
    ('hy-2.json', 'is my favourite. Dad'),
    ('hy-3.json', 'Fiona Grey'),  # a made-up surname
    ('cases.json', 'otherwise it is cancelled or moved'),  # evals/learning-channels, frozen before its first run
    ('make-any-skill-proactive.json', 'nobody who cancelled a subscription'),  # evals/marketplace-skills, frozen before its first run
    # British senders' own words, French ones (programme, catalogue, licence) and what was written about their mail
    ('evals/same-ask/cases.json', 'cancelled'), ('evals/same-ask/cases.json', 'programme'), ('evals/same-ask/cases.json', 'analyse'), ('evals/same-ask/cases.json', 'licence'),
    ('evals/same-ask/cases.json', 'catalogue'), ('evals/same-ask/cases.json', 'organiser'), ('evals/same-ask/cases.json', 'Organiser'),
    ('evals/own-loop/cases.json', 'colour'), ('evals/own-loop/cases.json', 'grey'),  # as British senders write it; frozen before its first run
    ('evals/own-loop/cases2.json', 'grey'), ('evals/own-loop/make_cases.py', 'colour'), ('evals/own-loop/make_cases2.py', 'grey'),  # what makes them
    ('evals/admin-papers/cases-same.json', 'grey'), ('evals/admin-papers/cases-same.json', 'Grey'), ('evals/admin-papers/cases-same-written.json', 'grey'),
    ('evals/admin-papers/cases-same-written.json', 'Grey'), ('evals/admin-papers/cases-same-last.json', 'grey'),  # British shops' mail; frozen (evals/admin-papers/FROZEN)
    ('evals/admin-papers/cases-came-blind.json', 'Cancelled'),
    ('evals/admin-papers/cases-came-blind.json', 'centre'),
    ('evals/admin-papers/cases-came-blind.json', 'neighbours'),  # as above
    ('evals/admin-papers/cases-came-blind2.json', 'Cancelled'), ('evals/admin-papers/cases-came-blind2.json', 'colour'), ('evals/admin-papers/cases-came-blind2.json', 'organiser'),  # as above
    ('evals/what-follows/told.json', 'catalogue'),  # French, in made-up French mails
    ('evals/admin-papers/cases.json', 'Wool scarf, grey'),  # a British shop's mail; frozen before its first run
    # French, in a made-up French mail
    ('evals/finish-left/cases.json', 'pour le programme'), ('evals/finish-left/make_cases.py', 'pour le programme'),
    ('evals/one-turn/cases-words-reasons.json', 'licence'), ('evals/one-turn/make_words.py', 'licence'),  # as British senders write it; frozen (evals/one-turn/FROZEN-words)
    ('evals/regeneration/words_only_cases.py', 'programme'),  # the French word
    ('evals/chat-plans/blind/cases.json', 'cancelled'), ('evals/chat-plans/blind-2/cases.json', 'centre'), ('evals/chat-plans/undecided/cases.json', 'Neighbours'),  # their writers' own words, frozen before its first run (evals/chat-plans/FROZEN)
    ('evals/learning-own/blind.json', 'neighbour'), ('evals/learning-own/blind3.json', 'neighbour'), ('evals/learning-own/cases.json', 'colours'), ('evals/learning-own/make_cases.py', 'colours'), ('evals/learning-own/make_swaps.py', 'favours'),  # their writers' own words, frozen before their first run (evals/learning-own/FROZEN)
    ('evals/pages/requests-final.json', 'mes organisations par secteur'),  # French
    ('evals/pages/requests-final-2.json', 'favourite'),  # its writer's own words, measured as they are
    ('evals/chat-plans/two-plans/cases.json', 'cancelled'), ('evals/chat-plans/two-plans-2/cases.json', 'cancelled'),  # their writers' own words, frozen before its first run (evals/chat-plans/FROZEN)
    ('evals/school-days/school-a/cases.json', 'programme'), ('evals/school-days/school-a/cases.json', 'licence'), ('evals/school-days/school-a/cases.json', 'theatre'),  # French, and its writer's own words, frozen (evals/school-days/FROZEN)
    ('evals/school-days/school-c/days.json', 'organise'), ('evals/school-days/school-c/lookalikes.json', 'Centre'), ('evals/school-days/school-c/neighbors.json', 'centre'), ('evals/school-days/school-c/lookalikes.json', 'programme'),  # French, and a British school's own name
    ('evals/school-days/school-b/cases.json', 'Centre'), ('evals/school-days/school-b/cases.json', 'organisée'),
    ('evals/prepared-ahead/cases.json', 'cancelled'), ('evals/prepared-ahead/make_cases.py', 'cancelled'),  # as its senders write it; frozen before its first run
    ('q3.json', 'Earl Grey'),  # a tea's name, in evals/todo-quality's frozen held-out set
]


def hits(text, code):
    found = []
    for m in UK.finditer(text):
        w, s, e = m.group(1), m.start(1), m.end(1)
        before, after = text[s - 1:s], text[e:e + 1]
        if code and w.islower() and ((before and before in '\'"`' and after == before) or (after == ':' and text[e + 1:e + 2] != ' ')
                                      or after == '=' or text[e:e + 2] == ' ='):
            continue
        found.append((text.count('\n', 0, s), w))
    return found


def problems(path, text):
    if path.suffix == '.md':
        prose = re.sub(r'```.*?```|`[^`\n]*`|\]\([^)]*\)', lambda m: re.sub(r'[^\n]', ' ', m.group(0)), text, flags=re.S)
        found = hits(prose, False)
    elif path.suffix == '.py':
        found = []
        for t in tokenize.generate_tokens(io.StringIO(text, newline='').readline):
            if t.type in (tokenize.COMMENT, tokenize.STRING) or tokenize.tok_name[t.type] in ('FSTRING_MIDDLE', 'TSTRING_MIDDLE'):
                if t.type == tokenize.STRING and re.fullmatch(r'[rbuRBU]*([\'"])[a-z_]+\1', t.string):
                    continue
                found += [(t.start[0] - 1 + n, w) for n, w in hits(t.string, True)]
    else:
        found = hits(text, True)
    lines = text.split('\n')
    return [f'{path.relative_to(ROOT)}:{n + 1}: {w}' for n, w in found
            if not any(f in (path.name, path.relative_to(ROOT).as_posix()) and words in lines[n] for f, words in ALLOWED)]


class UsEnglish(unittest.TestCase):
    def test_user_facing_text_is_in_us_english(self):
        files = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
        bad = []
        checked = 0
        for name in files:
            path = ROOT / name
            if name in SKIP or name.startswith(('brand/', 'sandbox/fixtures/')) or (name.startswith('i18n/') and name != 'i18n/en.json') or re.match(r'docs/help/[a-z]{2}(?:-[A-Z]{2})?/', name) or path.suffix not in SUFFIXES or not path.is_file():
                continue
            checked += 1
            bad += problems(path, path.read_text(encoding='utf-8', errors='replace'))
        self.assertGreater(checked, 500, 'git lists the files')
        self.assertEqual(bad, [], 'UK spellings in user-facing text (use US English, or add a reasoned entry to ALLOWED):\n' + '\n'.join(bad))

    def test_it_catches_uk_prose_and_leaves_identifiers(self):
        self.assertEqual([w for _, w in hits("label:'Organisations', t='Send cancelled'", True)], ['Organisations', 'cancelled'])
        self.assertEqual(hits("status='cancelled' and x.behaviour() and graph.neighbours(db) and {cancelled:'Canceled'}", True), [])
        self.assertEqual([w for _, w in hits('The colour of the centre', False)], ['colour', 'centre'])
        self.assertEqual(problems(ROOT / 'a.py', "x = 1  # The colour\ny = f'{x} in the centre'\n"), ['a.py:1: colour', 'a.py:2: centre'])
        self.assertEqual(problems(ROOT / 'a.md', 'The colour, not `the centre`.\n'), ['a.md:1: colour'])


if __name__ == '__main__':
    unittest.main()
