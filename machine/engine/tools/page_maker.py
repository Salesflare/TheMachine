"""The tools of a run that makes a page (kind 'pagemaker'): queries over the page's own small database, searches in the owner's messages, what was read written
down, and the page itself. They are machine/knowledge/page_query.py's; the page being made is the app's (machine/knowledge/page_making.py), found by the run's own id."""
from __future__ import annotations

import json

from machine.engine.tools import policy

NAMES = policy.PAGE_MAKER


def has(name):
    return name in NAMES


def tools(kind, owner_choices=None):
    if kind != 'pagemaker':
        return []
    from machine.knowledge import page_query
    return [{k: tool[k] for k in ('name', 'description', 'parameters')} for tool in page_query.TOOLS]


def looks(name, params):
    return False  # one after the other: a page that is handed in stands on what the calls before it brought


def do(run, name, params):
    said = run.act('page_make', {'_page_run': run.job, 'turn': len(run.asked), 'tool': name, 'arguments': json.dumps(params, ensure_ascii=False)})
    return json.dumps({'made': True}) if said.get('over') else str(said.get('answer') or '')
