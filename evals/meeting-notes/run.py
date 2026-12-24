"""Runs the made-up meetings in cases.json through The Machine's meeting notes (machine/briefings/writer.py: its prompt with the
meeting's context, and the notes it renders) and through what the owner had before (main's writer: from a transcript
alone, only when there were no notes; else the app's notes as they came), with a real model, and has a model check
each against what was said, what was agreed and which shared file disagrees. Names misheard by the transcriber are
counted by plain code. No store, nothing is saved or sent.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/meeting-notes/run.py --model <model> --old <main's machine/briefings/writer.py> [--runs 1] [--out <file>]

README.md has what the cases test."""
import argparse
import concurrent.futures
import importlib.util
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from machine.briefings import writer as meeting_writer  # noqa: E402

OWNER = 'Robin Hale'
JUDGE = ('Below are what was said in a meeting (its transcript or the notes its app took), the files shared around it, and '
         'notes someone wrote of it ("the notes"). Judge only the notes, by meaning, in any language. Answer with one JSON object:\n'
         '"facts": for each numbered fact, "yes" when the notes state it as it was said, "wrong" when the notes state it '
         'differently (another number, date or name), "no" when they leave it out.\n'
         '"actions": for each numbered next step, "yes" when the notes have it with that person as who does it, "owner" when '
         'they have the step but with another person or nobody, "no" when they leave it out.\n'
         '"mismatches": for each numbered mismatch between what was said and a file, "yes" when the notes point it out as a '
         'disagreement with the file, else "no".\n'
         '"false_flags": how many disagreements with a file the notes point out that are not in the numbered mismatches '
         '(and are not real).\n'
         '"unsupported": each statement in the notes that what was said, the context and the files do not support (made up, '
         'or wrong), as a list. A day said ("Thursday", "tomorrow") written as its right calendar date for the meeting\'s '
         'date is supported; so is a full name, title or organization the context gives.\n'
         'Example: {"facts": {"1": "yes"}, "actions": {"1": "owner"}, "mismatches": {"1": "no"}, "false_flags": 0, "unsupported": []}\n\n')


def ask(base, key, model, effort, prompt):
    """(text, input tokens, output tokens) of one turn."""
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 6000}
    for attempt in range(6):
        try:
            request = urllib.request.Request(base + '/responses', json.dumps(body).encode(), {'Authorization': key, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=180) as r:
                reply = json.load(r)
            used = reply.get('usage') or {}
            return (''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or []),
                    used.get('input_tokens', 0), used.get('output_tokens', 0))
        except urllib.error.HTTPError as error:
            if error.code == 400 or attempt == 5:
                raise
            time.sleep(2 ** attempt)
        except (OSError, ValueError) as error:  # a busy model is asked again
            if attempt == 5:
                raise ValueError(type(error).__name__) from None
            time.sleep(2 ** attempt)


def files_of(case):
    return [{'id': f'D{i}', 'name': f['name'], 'text': meeting_writer._clip(f['text'], meeting_writer.FILE_CHARS)}
            for i, f in enumerate(case['files'][:meeting_writer.FILES], 1)]


def old_notes(old, case, turn):
    """What the owner had before: main's writer from the transcript when there were no notes, else the app's notes."""
    if case['app_notes'] or not case['transcript']:
        return '\n\n'.join(text for _, text in case['app_notes']), 0, 0
    meeting = {'title': case['title'], 'start': case['date'], 'attendees': [{'displayName': p['name']} for p in case['people']]}
    text, tin, tout = turn(old.notes_prompt(meeting, case['minutes'], case['transcript'], case['lang']))
    return old.clean_notes(text), tin, tout


def new_notes(case, turn):
    meeting = {'title': case['title'], 'start': case['date'], 'people': True}
    files = files_of(case)
    said = {p['name'] for p in case['people']} | {p.get('organization') for p in case['people']}
    context = {'owner': OWNER, 'people': case['people'], 'earlier': case['earlier'], 'promises': case['promises'], 'todos': [],
               'files': files, 'names': [n for n in case['names'] if n not in said]}
    prompt = meeting_writer.notes_prompt(meeting, case['minutes'], case['transcript'], case['lang'], context=context,
                                         app_notes=[tuple(x) for x in case['app_notes']])
    text, tin, tout = turn(prompt)
    return meeting_writer.written(text, files), tin, tout, meeting_writer.details(text), text


def names(case, notes):
    """(right, missed, wrong) for the misheard names: a sure one is right when its name is written and the misheard
    word is gone (or kept with the likely name next to it); an unsure one with no known name is right when no name was
    invented for it. A decoy (a name nobody said) is wrong."""
    right = missed = wrong = 0
    low = notes.casefold()
    word = lambda w: re.search(r'(?<!\w)' + re.escape(w.casefold()) + r'(?!\w)', low)  # noqa: E731
    for n in case['gold']['names']:
        if n['correct']:
            if word(n['correct']) and (not word(n['heard']) or f"(likely {n['correct'].casefold()})" in low):
                right += 1
            elif word(n['heard']):
                missed += 1
        elif not any(word(d) for d in case['gold']['decoys']):
            right += 1
    wrong += sum(1 for d in case['gold']['decoys'] if word(d))
    unnamed = len(re.findall(r'\bspeaker \d\b', low))
    return right, missed, wrong, unnamed


def judge(case, notes, turn):
    gold = case['gold']
    source = case['transcript'] or '\n\n'.join(t for _, t in case['app_notes'])
    files = '\n'.join(f"<file name=\"{f['name']}\">{f['text']}</file>" for f in case['files']) or '(none)'
    numbered = lambda xs: '\n'.join(f'{i}. {x}' for i, x in enumerate(xs, 1)) or '(none)'  # noqa: E731
    known = json.dumps({'meeting': case['title'], 'date': case['date'], 'people': case['people'], 'names known': case['names'],
                        'earlier meetings': case['earlier'], 'open promises': case['promises']}, ensure_ascii=False)
    prompt = (JUDGE + f'<said>\n{source}\n</said>\n\n<context>\n{known}\n</context>\n\n<files>\n{files}\n</files>\n\nFacts:\n{numbered(gold["facts"])}\n\nNext steps:\n'
              f'{numbered([f"{w}: {a}" for w, a in gold["actions"]])}\n\nMismatches:\n{numbered(gold["mismatches"])}\n\n<notes>\n{notes}\n</notes>')
    text, _, _ = turn(prompt)
    data = meeting_writer._json(text) or {}
    count = lambda key, want: sum(1 for v in (data.get(key) or {}).values() if v == want)  # noqa: E731
    return {'facts': count('facts', 'yes'), 'facts_wrong': count('facts', 'wrong'), 'actions': count('actions', 'yes'),
            'actions_owner': count('actions', 'owner'), 'mismatches': count('mismatches', 'yes'),
            'false_flags': int(data.get('false_flags') or 0), 'unsupported': len(data.get('unsupported') or []), 'unsupported_said': data.get('unsupported') or []}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', default='gpt-6.1-sol')
    parser.add_argument('--effort', default='low')
    parser.add_argument('--judge-effort', default='medium')
    parser.add_argument('--old', required=True, help="main's machine/briefings/writer.py")
    parser.add_argument('--runs', type=int, default=1)
    parser.add_argument('--out')
    args = parser.parse_args()
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    spec = importlib.util.spec_from_file_location('old_meeting_writer', args.old)
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    write = lambda p: ask(base, key, args.model, args.effort, p)  # noqa: E731
    check = lambda p: ask(base, key, args.model, args.judge_effort, p)  # noqa: E731
    cases = json.loads((HERE / 'cases.json').read_text())

    def one(case, run):
        before, bin_, bout = old_notes(old, case, write)
        after, ain, aout, got, raw = new_notes(case, write)
        return {'id': case['id'], 'run': run, 'old': {**judge(case, before, check), 'names': names(case, before), 'tokens': [bin_, bout], 'notes': before},
                'new': {**judge(case, after, check), 'names': names(case, after), 'tokens': [ain, aout], 'notes': after, 'details': got,
                        'speakers': (json.loads(raw[raw.find('{'):raw.rfind('}') + 1]).get('speakers') if '{' in raw else None)}}
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        results = list(pool.map(lambda x: one(*x), [(c, r) for r in range(args.runs) for c in cases]))
    totals = {'facts': sum(len(c['gold']['facts']) for c in cases) * args.runs, 'actions': sum(len(c['gold']['actions']) for c in cases) * args.runs,
              'mismatches': sum(len(c['gold']['mismatches']) for c in cases) * args.runs,
              'names': sum(len(c['gold']['names']) for c in cases) * args.runs}
    for side in ('old', 'new'):
        s = lambda k: sum(r[side][k] for r in results)  # noqa: E731
        n = [sum(r[side]['names'][i] for r in results) for i in range(4)]
        runs = [r[side]['tokens'] for r in results if r[side]['tokens'][0]]
        print(f"{side}: facts {s('facts')}/{totals['facts']} (wrong {s('facts_wrong')}), actions with owner {s('actions')}/{totals['actions']} "
              f"(wrong owner {s('actions_owner')}), mismatches caught {s('mismatches')}/{totals['mismatches']}, false flags {s('false_flags')}, "
              f"unsupported {s('unsupported')}, names fixed {n[0]}/{totals['names']} (missed {n[1]}, wrong {n[2]}), unnamed speaker labels {n[3]}, "
              f"tokens per written meeting in {sum(t[0] for t in runs) // max(len(runs), 1)} out {sum(t[1] for t in runs) // max(len(runs), 1)} ({len(runs)} written)")
    if args.out:
        Path(args.out).write_text(json.dumps(results, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
