"""look, work_out and hand_in: what the run has that looks a new page up in steps (kind 'page_look', an experiment; machine/knowledge/page_look.py does them).
The first two only read and count; hand_in changes the one page the run is for, which the app knows by the run's own id."""
from __future__ import annotations

import json

from machine.engine.tools import policy

LOOK, WORK_OUT, HAND_IN = policy.PAGE_LOOK
REFS = {'type': 'array', 'items': {'type': 'string'}, 'description': 'the refs it comes from, all of them: t2.5, m123'}
ONLY = {'type': 'object', 'additionalProperties': True}
TABLE = {'table': {'type': 'string', 'description': 'a table’s id in DATA'}, 'metric': {'type': 'string', 'description': 'a metric’s id in DATA, one row a day'}, 'by': {'type': 'string'}, 'only': ONLY,
         'where': {'type': 'array', 'items': {'type': 'string'}, 'description': 'only the rows with one of these names'}, 'with': {'type': 'array', 'items': {'type': 'string'}, 'description': 'for a metric: other brands'}, 'days': {'type': 'integer'}}
TOOLS = [
    {'name': LOOK, 'description': 'Read, up to 8 things at once. Each read is one of: {"about":"Harbor Foods"}: all The Machine keeps of one person, organization, project or subject, and its latest messages; '
                                  '{"table":id,"by","only","where","days"} or {"metric":id,"with","days"}: something in DATA; {"find":"what, in words","words":[...],"person","after","before","limit"}: messages, by words and meaning; '
                                  '{"messages":["m12"]}: some whole.',
     'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['reads'], 'properties': {'reads': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'properties': {
         'about': {'type': 'string'}, **TABLE, 'find': {'type': 'string'}, 'words': {'type': 'array', 'items': {'type': 'string'}, 'description': 'single words such messages have in them, in each language of MAIL'},
         'person': {'type': 'string', 'description': 'who it is from, with or about'}, 'after': {'type': 'string', 'description': 'YYYY-MM-DD'}, 'before': {'type': 'string'}, 'limit': {'type': 'integer'},
         'messages': {'type': 'array', 'items': {'type': 'string'}}}}}}}},
    {'name': WORK_OUT, 'description': 'Every sum, count or number of days, up to 20 at once. It answers {c1} = 74.99 for each; {c1} in a cell is that value. how: total, average, highest, lowest, difference, times (one item, by), days (between two days; '
                                      'one can be {"value":"today"}) or count (how many different items). Of items, or of a column of a table you read, with where for only the rows that have a word.',
     'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['sums'], 'properties': {'sums': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['how'], 'properties': {
         'how': {'type': 'string', 'enum': ['total', 'count', 'average', 'highest', 'lowest', 'difference', 'times', 'days']}, 'by': {'type': 'integer'}, 'table': {'type': 'string', 'description': 't2'}, 'column': {'type': 'string'}, 'where': {'type': 'string'},
         'items': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'properties': {'from': {'type': 'string', 'description': 't2.5, m123 or c1'}, 'value': {'type': 'string', 'description': 'as it stands there: €24'}}}}}}}}}},
    {'name': HAND_IN, 'description': 'The whole page, when all is found. This ends the run.',
     'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['title', 'blocks', 'parts'], 'properties': {'title': {'type': 'string'}, 'blocks': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'properties': {
         'title': {'type': 'string'}, 'live': {'type': 'object', 'additionalProperties': False, 'description': 'a table or metric of DATA as it is, nothing else in this block', 'properties': {**TABLE, 'answer': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': True}}}},
         'large': {'type': 'array', 'description': 'the answer itself, when it is one or a few values', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['name', 'value'], 'properties': {'name': {'type': 'string'}, 'value': {'type': 'string'}, 'from': REFS}}},
         'columns': {'type': 'array', 'items': {'type': 'string'}, 'description': '2 or 3 short plain names'},
         'rows': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['cells', 'from'], 'properties': {'cells': {'type': 'array', 'items': {'type': 'string'}}, 'from': REFS}}}}}},
         'parts': {'type': 'array', 'description': 'each thing REQUEST wants to know, for each thing it is about', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['asked', 'missing'], 'properties': {
             'asked': {'type': 'string', 'description': 'in a few words'}, 'missing': {'type': 'string', 'description': 'what of it nothing says, and of which ones, as a few words: "arrival time of both flights". Only what is missing and matters for what they ask, each thing once; no sentence, nothing about what you searched or that something is empty. Most often ""'}}}}}}}]


def has(name):
    return name in policy.PAGE_LOOK


def tools(kind, owner_choices=None):
    return TOOLS if kind == 'page_look' else []


def looks(name, params):
    return False


def do(run, name, params):
    if name != HAND_IN and run.spent:
        raise ValueError('You have read enough: hand the page in now, and say in parts what is missing.')
    answer = run.act({LOOK: 'page_look', WORK_OUT: 'page_work_out', HAND_IN: 'page_hand_in'}[name], {**{k: v for k, v in params.items() if not k.startswith('_')}, '_page_run': run.job})
    return answer if isinstance(answer, str) else json.dumps(answer, ensure_ascii=False, separators=(',', ':'), default=str)
