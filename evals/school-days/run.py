"""School closures and activities in the mail of a parent: does a model give the right days, and only those that concern their own child?
The first test, one mail at a time (flow.py: the way the app does it). The frozen mails are made up; the bar is in README.md.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/school-days/run.py --set school-a --model gpt-6.1-terra --cap 0.4 --spend <file> --out <file>

Every answer is kept in --out, so scoring again costs nothing."""
import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import fence  # noqa: E402
KINDS = ('closed', 'activity')


def chats():
    """evals/chat-plans/run.py, whose capped call to the model this shares."""
    spec = importlib.util.spec_from_file_location('chat_plans_eval', HERE.parent / 'chat-plans' / 'run.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def prompt(case):
    sent = dt.datetime.fromisoformat(case['sent'])
    family = f"What is known of the owner's own children: {case['family']}." if case['family'] else "Nothing is known of the owner's children: not their names, nor their class or group."
    return f'''Read this mail from a school, nursery or club to a parent, the owner. Which days in it belong in the owner's own calendar? Answer with JSON only.

{family}

Two kinds count, when the mail says they will happen on a set day:
- closed: a day or days without school or care, or from a set time on (an early closing).
- activity: something the owner or their child takes part in, like a trip, a performance, a sports day or a parents' evening.

Rules:
- Only what is for everyone the mail is written to, or for the owner's own child, class or group. Leave out what is for another class, group, age or place. When something is for one class or group and nothing says the owner's child is in it, leave it out.
- Leave out deadlines, payments, things to bring or hand in, opening hours, offers to buy, days still to be decided, and what is already past.
- When a day moved, give only the new one. Leave out what was called off.
- Count "tomorrow" and "next Friday" from the day the mail was sent. A date without a year is the next one after it.
- end is the last day it covers. For a closing "until" the day school starts again, that is the day before.
- Something that comes back every week, like swimming lessons: only its first day still ahead.
- Closed days in a row are one entry, from the first to the last. An early closing only when the mail gives its time.
- time is when it starts, when they must be there if the mail gives that instead, or when the school closes that day; null when the mail gives none.
- When unsure, leave it out.

{{"days": [{{"what": "...", "quote": "the words that give the day, copied", "start": "YYYY-MM-DD", "weekday": "Mon", "end": "YYYY-MM-DD", "time": "HH:MM" or null, "kind": "closed" or "activity"}}]}}

Sent: {sent:%A} {sent:%Y-%m-%d %H:%M}
From: {case['from']}
Subject: {case['subject']}

{case['body']}'''


def shown(case, answer):
    """The days that would show: well-formed, the weekday fits, still ahead when the mail came."""
    out = []
    for x in (answer or {}).get('days') or []:
        try:
            start, end = dt.date.fromisoformat(x['start']), dt.date.fromisoformat(x.get('end') or x['start'])
        except (KeyError, TypeError, ValueError):
            continue
        if x.get('kind') in KINDS and start <= end and end.isoformat() >= case['sent'][:10] and str(x.get('weekday'))[:3].casefold() == f'{start:%a}'.casefold():
            out.append({'start': start.isoformat(), 'end': end.isoformat(), 'time': x.get('time') or None, 'kind': x['kind']})
    return out


def judge(case, days):
    """(right, arguable, wrong, missed) of one mail. Right: first and last day, time and kind. An arguable one counts neither way."""
    left, right, fine, wrong = list(case['dates']), [], [], []
    for x in days:
        if x in left:
            left.remove(x)
            right.append(x)
        elif any((x['start'], x['kind']) == (f['start'], f['kind']) for f in case['fine']):
            fine.append(x)
        else:
            wrong.append(x)
    return right, fine, wrong, left


def score(cases, answers):
    all_ = [(c, *judge(c, shown(c, answers.get(c['id'])))) for c in cases]
    right, wrong, missed = (sum(len(x[n]) for x in all_) for n in (1, 3, 4))
    return {'mails': len(cases), 'right': right, 'wrong': wrong, 'arguable': sum(len(x[2]) for x in all_), 'missed': missed,
            'right of shown': round(right / max(1, right + wrong), 3), 'found': round(right / max(1, right + missed), 3),
            'mails with a wrong day': sum(bool(x[3]) for x in all_)}


def cases_of(name):
    raw = (HERE / name / 'cases.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() not in (HERE / 'FROZEN').read_text().split():
        sys.exit(f'the {name} set differs from FROZEN')
    return json.loads(raw)


def main():
    p = argparse.ArgumentParser()
    for name in ('--set', '--model', '--spend', '--out'):
        p.add_argument(name, required=True)
    p.add_argument('--cap', type=float, required=True)
    p.add_argument('--show', action='store_true', help='print what was wrong and missed')
    a = p.parse_args()
    fence.close()
    cases, path = cases_of(a.set), Path(a.out)
    answers = json.loads(path.read_text()) if path.exists() else {}
    spend = chats().Spend(a.spend, a.cap)

    def ask(case):
        text = spend.call(prompt(case), a.model, a.set)
        try:
            return case['id'], json.loads(text[text.find('{'):text.rfind('}') + 1])
        except ValueError:
            return case['id'], None
    with ThreadPoolExecutor(4) as pool:
        for i, answer in pool.map(ask, [c for c in cases if c['id'] not in answers]):
            answers[i] = answer
            path.write_text(json.dumps(answers, indent=1, ensure_ascii=False))
    print(a.model, json.dumps(score(cases, answers)), ' no answer:', [i for i, x in answers.items() if x is None])
    for lang in sorted({c['lang'] for c in cases}):
        print(f'  {lang:6}', json.dumps(score([c for c in cases if c['lang'] == lang], answers)))
    if a.show:
        for c in cases:
            _, _, wrong, missed = judge(c, shown(c, answers.get(c['id'])))
            if wrong or missed:
                print(c['id'], ' wrong', wrong, ' missed', missed, ' why', c['why'])
    print('spend', json.dumps(spend.kept))


if __name__ == '__main__':
    main()
