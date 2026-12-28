"""page_save: what a page's run hands over (kind 'page'), one table at a time. The only thing such a run can change, and only on the page
it works for: the app knows that by the run's own id (machine/knowledge/page_work.py save), which also checks every number."""
from __future__ import annotations

import json

from machine.engine.tools import policy

NAME = policy.PAGE_SAVE
TOOL = {'name': NAME,
        'description': ('Put one table on the owner’s page. Save each table as soon as you have it, several in one answer when you can. Every row names in from the ids of the messages it '
                        'comes from, and every number in it has to be in those messages; a number of messages is {"count":[their ids]}, never your own count, and the day a message was sent is {"sent":its id}. '
                        'Leave a cell empty when they don’t say. missing names only parts they asked for by name that you could not find (December, the quote of Oak), else leave it out; a table nothing is found for has only missing. Never a list of names in a cell: a row for each.'),
        'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['block'], 'properties': {
            'block': {'type': 'string', 'description': 'the table’s block in TABLES'},
            'columns': {'type': 'array', 'items': {'type': 'string'}, 'description': '2 or 3 short plain names, the first for what each row is about; only what they asked for, a day with its time when they say it'},
            'rows': {'type': 'array', 'description': 'at most 30, the most useful first', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['cells', 'from'], 'properties': {
                'cells': {'type': 'array', 'description': 'one for each column: text (what a row is about by its own name, a hotel not its city; a day as YYYY-MM-DD), or {"count":[ids]}, or {"sent":id}', 'items': {}},
                'from': {'type': 'array', 'items': {'type': 'integer'}}}}},
            'all': {'type': 'boolean', 'description': 'whether these are all there are: false when there may be more, or you are not sure'},
            'missing': {'type': 'string'}}}}


def has(name):
    return name == NAME


def tools(kind, owner_choices=None):
    return [TOOL] if kind == 'page' else []


def looks(name, params):
    return False


def do(run, name, params):
    given = {k: params.get(k) for k in ('block', 'columns', 'rows', 'missing', 'all')}
    return json.dumps(run.act(NAME, {**given, '_page_run': run.job, '_page_ids': sorted(getattr(run, 'page_ids', ())), '_page_more': getattr(run, 'page_more', False) or run.spent}), ensure_ascii=False, separators=(',', ':'), default=str)
