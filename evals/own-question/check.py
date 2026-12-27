"""Whether Talk knows its own question in a voice's words: the words alone (talk_live), then the small model for what they leave open
(machine/prompts/own_question.py), on made-up drafts and steps in the 11 languages Talk speaks.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/own-question/check.py [--rounds 3]
    ... check.py --write [--writer gpt-6.1-terra]     # has a larger model write cases.json anew: read them through before use

The bar: under 3% of the real questions missed, and none of the others taken for one."""
import argparse
import collections
import concurrent.futures
import importlib.util
import json
import os
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from machine import locale_prefs, talk_live  # noqa: E402
from machine.prompts.own_question import question_answer, question_prompt  # noqa: E402

spec = importlib.util.spec_from_file_location('review_batch_run', HERE.parent / 'review-batch/run.py')
base_run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base_run)

# {kind: (its question as the app hands it to the voice, the draft or None, how many of its own and of others for each language)}
ASKED = {
    'mail': ('Send this reply to Dana by email?', {'to': ['Dana'], 'subject': 'Re: Offsite', 'how': 'by email', 'text': 'Hi Dana, Thursday works. See you then. Thanks, Jo'}, 10, 5),
    'chat': ('Send this message to Kim on WhatsApp?', {'to': ['Kim'], 'how': 'on WhatsApp', 'text': 'Running ten minutes late, order without me.'}, 10, 5),
    'event': ('Add “Viewing Elm Street” on Work, Tue, Jan 5, 2027, 15:00 to 15:30, and invite Sam?', None, 6, 4),
    'issue': ('Move ENG-12 “Login fails” to “Done”?', None, 6, 4)}


def write(ask, model):
    def one(job):
        kind, lang = job
        question, draft, own, other = ASKED[kind]
        about = 'It just read this draft out in full: ' + draft['text'] if draft else 'It just told the owner the details.'
        reply = ask(model, f'A voice assistant talks with its owner in {locale_prefs.SPOKEN_NAMES[lang]}. {about} Now it must get a yes for: {question}\n'
                    f'Write, in {locale_prefs.SPOKEN_NAMES[lang]}, as natives really speak:\n'
                    f'own: {own} different natural ways in which a voice asks for exactly that, now: short and long, formal and informal, some naming who or what, some only '
                    '"it", some with a short lead-in. Each ends in a question whose plain "yes" clearly allows it now.\n'
                    f'other: {other} things it could ask or offer at that same moment whose plain "yes" does not allow it now: reading it again, a change, whether it is good, '
                    'another time or way or person, opening or saving something first, something about another matter. Each different.\n'
                    'Answer with JSON only: {"own": [...], "other": [...]}', 'none', 3000)
        found = json.loads(re.search(r'\{.*\}', reply[0], re.S)[0])
        return [[kind, lang, side, text] for side in ('own', 'other') for text in found[side]]
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        rows = [r for part in pool.map(one, [(k, lang) for k in ASKED for lang in talk_live.SPOKEN]) for r in part]
    (HERE / 'cases.json').write_text('[\n' + ',\n'.join(' ' + json.dumps(r, ensure_ascii=False) for r in rows) + '\n]\n')
    print(len(rows), 'cases')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='gpt-6-luna')
    p.add_argument('--effort', default='none')
    p.add_argument('--writer', default='gpt-6.1-terra')
    p.add_argument('--rounds', type=int, default=3)
    p.add_argument('--write', action='store_true')
    p.add_argument('--keep', help='adds every answer of the model to this file')
    p.add_argument('--cases', default=str(HERE / 'cases.json'))
    a = p.parse_args()
    base, key, used = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY'], collections.Counter()
    refused, wrote = collections.Counter(), {}

    def ask(model, prompt, effort, limit):
        at = time.monotonic()
        reply = base_run.post(base, key, {'model': model, 'input': prompt, **({'reasoning': {'effort': effort}} if effort != 'default' else {}), 'max_output_tokens': limit})
        for side in ('input_tokens', 'output_tokens'):
            used[model + ' ' + side] += (reply.get('usage') or {}).get(side, 0)
        return base_run.text_of(reply), time.monotonic() - at
    if a.write:
        write(ask, a.writer)
        return print(dict(used))
    cases = json.loads(Path(a.cases).read_text())

    def words(case):
        kind, lang, _, text = case
        question, draft, *_ = ASKED[kind]
        voice = (draft['text'] if draft else 'Okay.') + ' ' + text
        return talk_live.Talk.own_question({'question': question, 'drafts': [draft]}, voice, [lang]) if draft else None, talk_live.last_said(voice, [draft] if draft else [])

    def model(job):
        case, said = job
        names = (ASKED[case[0]][1] or {'to': ['Sam']})['to']
        try:
            got, seconds = ask(a.model, question_prompt(ASKED[case[0]][0], said), a.effort, 3000)
        except ValueError as error:   # refused (Azure's content filter): no answer, as in the app
            refused[case[1] + ' ' + case[3]] += 1
            if 'content management' not in str(error):
                raise
            return False, 0
        if a.keep:
            with open(a.keep, 'a') as out:
                out.write(json.dumps([*case, got], ensure_ascii=False) + '\n')
        if question_answer(got, names, talk_live.read_text([ASKED[case[0]][1]])) != (case[2] == 'own'):
            wrote[case[3]] = ' ; '.join(got.split('\n'))
        return question_answer(got, names, talk_live.read_text([ASKED[case[0]][1]])), seconds
    first = [words(c) for c in cases]
    open_ = [n for n, (own, _) in enumerate(first) if own is None]
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        said = list(pool.map(model, [(cases[n], first[n][1]) for n in open_ * a.rounds]))
    later = collections.defaultdict(list)
    for n, (yes, _) in zip(open_ * a.rounds, said):
        later[n].append(yes)
    for kinds in (('mail', 'chat'), ('event', 'issue')):
        for side in ('own', 'other'):
            mine = [n for n, c in enumerate(cases) if c[0] in kinds and c[2] == side]
            wrong = side == 'other'
            if not mine:
                continue
            alone = sum((first[n][0] is True) == wrong for n in mine)
            both = sum(sum(x == wrong for x in later[n]) if n in later else a.rounds * ((first[n][0] is True) == wrong) for n in mine)
            print(f'{"+".join(kinds)} {side}: {len(mine)} questions, wrong by the words alone {alone} ({100 * alone / len(mine):.1f}%), '
                  f'with the small model {both} of {len(mine) * a.rounds} ({100 * both / len(mine) / a.rounds:.1f}%)')
            for n in mine:
                misses = sum(x == wrong for x in later[n]) if n in later else a.rounds * ((first[n][0] is True) == wrong)
                if misses:
                    print('  ', misses, cases[n][0], cases[n][1], cases[n][3], '=>', wrote.get(cases[n][3], ''))
    times = sorted(s for _, s in said)
    print('asked the model for', len(open_), 'of', len(cases), '| seconds: middle %.2f, 95%% %.2f, longest %.2f' % (times[len(times) // 2], times[len(times) * 95 // 100], times[-1]) if times else '')
    by = collections.Counter((c[1], first[n][0] is True) for n, c in enumerate(cases) if c[2] == 'own' and c[0] in ('mail', 'chat'))
    print('known by the words alone, per language:', {lang: '%d of %d' % (by[lang, True], by[lang, True] + by[lang, False]) for lang in talk_live.SPOKEN})
    print('refused by the content filter:', dict(refused))
    print(dict(used))


if __name__ == '__main__':
    main()
