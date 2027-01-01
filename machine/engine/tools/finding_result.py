"""finding_result: what a look for a finding hands over (kind 'finding'), once. Its answer goes to who asked (machine/routines/finding_run.py) and nowhere else."""
from __future__ import annotations

import json

from machine.engine.tools import policy
from machine.routines import finding_run

NAME = policy.FINDING_RESULT
TOOL = {'name': NAME,
        'description': 'Hand over your answer, whole and once: the JSON the first message asks for. It ends the run.',
        'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['answer'], 'properties': {
            'answer': {'type': 'object', 'additionalProperties': True, 'description': 'in the shape under ANSWER in the first message'}}}}


def has(name):
    return name == NAME


def tools(kind, owner_choices=None):
    return [TOOL] if kind == finding_run.KIND else []


def looks(name, params):
    return False


def do(run, name, params):
    answer = params.get('answer')
    if isinstance(answer, str):  # some models send an object as its text
        try:
            answer = json.loads(answer)
        except ValueError:
            pass
    return json.dumps(finding_run.give(run.job, answer))
