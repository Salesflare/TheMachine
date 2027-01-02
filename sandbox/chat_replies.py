"""Chat's stand-in model (machine/app/main_chat.py): a few made-up sentences run the real tools on the fixture's to-dos. No model runs."""
import datetime as dt
import json
import re

SHORT = 'Hi Mila,\n\nIt’s €29 a seat a month on annual billing, and onboarding is included at 25 seats. Shall we walk you through it on Thursday or Friday?\n\nAlex'


def parts(message, rounds, first, said):
    """The rows under an answer and what they ask of them (machine/app/answer_parts.py), or None."""
    change = lambda do, *rows: {**first, 'calls': [{'tool': 'change_rows', 'args': {'do': do, 'rows': list(rows)}}]}  # noqa: E731
    for words, found in (('remove the second', ('remove', 2)), ('go with the first', ('pick', 1)), ('put it back', ('undo',)), ('the last one first', ('order', 3))):
        if words in message:
            return change(*found)
    if 'when can i meet' in message:
        if not rounds:
            first_day = dt.date.today() + dt.timedelta(days=7 - dt.date.today().weekday())
            return {**first, 'calls': [{'tool': 'free_times', 'args': {'day': first_day.isoformat(), 'days': 5, 'minutes': 30}}]}
        days = list({s[:10]: s for s in re.findall(r'"start":"([^"]+)"', said)}.values())[:3]
        return {'answer': 'These fit your week.', 'part': {'kind': 'slots', 'minutes': 30, 'with': 'Mila Petrov', 'rows': [{'start': s} for s in days]}}
    if 'what first' in message:
        if not rounds:
            return {**first, 'calls': [{'tool': 'list_todos', 'args': {}}]}
        return {'answer': 'In this order, if you ask me.', 'part': {'kind': 'todos', 'title': 'Today', 'rows': [{'id': i} for i in list(dict.fromkeys(re.findall(r'"id": ?"([0-9a-f]{16})"', said)))[:7]]}}
    return None


def connect(message, prompt, first):
    """What he would need for it and, once that is connected, the answer (machine/app/ask_connect.py), or None."""
    if 'meeting' not in message or 'next' not in message:
        return None
    if ' is connected. Answer it now' in prompt:
        return {**first, 'answer': 'You see Mila on Tuesday at 10:00, on a call about pricing. She asked for 30 minutes.'}
    said = 'Google Calendar signed you out. Sign in again and I’ll check.' if re.search(r'calendar: (signed out|needs them)', prompt) else 'I can check that if you connect your calendar.'
    return {**first, 'answer': said, 'connect': {'sources': ['calendar', 'outlook_calendar']}}


def reply(prompt):
    """What a turn of Chat gets back, or None when this prompt is something else."""
    if 'asking you on Chat' not in prompt:
        return json.dumps({'subject': 'Re: Pricing', 'body': SHORT}) if 'Mila' in prompt and '"body"' in prompt and 'shorter' in prompt else None
    said = prompt.rsplit('\nTheir message:\n', 1)[-1]
    message, rounds = said.split('\nRound 1, you called:')[0].strip().lower(), said.count(', you called: ')
    first = {} if rounds else {'is': 'question', 'note': 'Made shorter' if 'shorter' in message else None}
    if re.search(r'\b(yes|send it|go ahead)\b', message) and not rounds:
        return json.dumps({'is': 'more', 'note': None})
    if 'The button shows under it' in prompt and not rounds and (offer := connect(message, prompt, first)):
        return json.dumps(offer)
    if 'change_rows' in prompt and (rows := parts(message, rounds, first, said)):
        return json.dumps(rows)
    if not re.search(r'next|shorter|snooze|promise|waiting', message):
        return json.dumps({**first, 'answer': 'Not that I can see. Want me to look further back?'})
    if not rounds:
        return json.dumps({**first, 'calls': [{'tool': 'list_todos', 'args': {}}]})
    ids = {word: hit[0] for word in ('Mila', 'Aldermoss') if (hit := [i for i, title in re.findall(r'"id": ?"([0-9a-f]{16})"[^{}]*?"title": ?"((?:[^"\\]|\\.)*)"', said) if word in title])}
    if 'shorter' in message and rounds == 1 and 'Mila' in ids:
        calls = [{'tool': 'ask_for_changes', 'args': {'id': ids['Mila'], 'change': 'Make it shorter'}}]
        if 'snooze' in message and 'Aldermoss' in ids:
            calls.append({'tool': 'snooze_todo', 'args': {'id': ids['Aldermoss'], 'option': 'tomorrow'}})
        return json.dumps({'calls': calls})
    if 'shorter' in message:
        return json.dumps({'answer': 'Trimmed it to what she asked. Aldermoss can wait its turn.'})
    return json.dumps({'answer': 'Mila. She wants pricing for 25 seats and decides this month, so she’s the one to charm first.', 'about': [ids['Mila']] if 'Mila' in ids else []})
