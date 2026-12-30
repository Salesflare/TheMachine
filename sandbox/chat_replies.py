"""Chat's stand-in model (machine/app/main_chat.py): a few made-up sentences run the real tools on the fixture's to-dos. No model runs."""
import json
import re

SHORT = 'Hi Mila,\n\nIt’s €29 a seat a month on annual billing, and onboarding is included at 25 seats. Shall we walk you through it on Thursday or Friday?\n\nAlex'


def reply(prompt):
    """What a turn of Chat gets back, or None when this prompt is something else."""
    if 'asking you on Chat' not in prompt:
        return json.dumps({'subject': 'Re: Pricing', 'body': SHORT}) if 'Mila' in prompt and '"body"' in prompt and 'shorter' in prompt else None
    said = prompt.rsplit('\nTheir message:\n', 1)[-1]
    message, rounds = said.split('\nRound 1, you called:')[0].strip().lower(), said.count(', you called: ')
    first = {} if rounds else {'is': 'question', 'note': 'Made shorter' if 'shorter' in message else None}
    if re.search(r'\b(yes|send it|go ahead)\b', message) and not rounds:
        return json.dumps({'is': 'more', 'note': None})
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
