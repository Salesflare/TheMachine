"""own_records: what the owner bought and pays for, and their chats with other AIs, for a to-do's run that needs one (machine/app/own_records.py
has the rules). Only with `all_data`, and each look only where there is something to look in. Ours alone: an OpenClaw run isn't told of it."""
from __future__ import annotations

import json

NAME, ANSWER = 'own_records', 12_000
PURCHASES, PURCHASE, AI_CHATS = 'purchases', 'purchase', 'ai_chats'
TAKES = {PURCHASES: ('query', 'kind', 'after', 'before'), PURCHASE: ('id',), AI_CHATS: ('query',)}
ADMIN = ('purchases: what the owner bought, their subscriptions, contracts, bills and parcels, by query (a shop, a thing) or kind; purchase: one of those in full by its id, with the ids of its emails. '
         'Read the email itself (assistant_signals events, event_ids) before an amount, number or date of it goes in a draft. ')
CHATS = ('ai_chats: what they worked out with ChatGPT, Claude or Codex, by query (a few words). Look here before you ask the owner, or leave open, which thing they chose or what they '
         'worked out, where their messages do not say. Never for whether they want to, can or will do something, for any other to-do, or to get to know them better. It is background for the owner, never quoted or named in anything that goes out. ')


def has(name):
    return name == NAME


def tools(kind, owner_choices=None):
    there = getattr(owner_choices, 'records', ())
    if not there:
        return []
    looks = [look for look in TAKES if (AI_CHATS if look == AI_CHATS else PURCHASES) in there]
    properties = {'look': {'type': 'string', 'enum': looks}, 'query': {'type': 'string'}}
    if PURCHASES in there:
        properties.update(kind={'type': 'string', 'enum': ['purchase', 'parcel', 'return', 'subscription', 'bill', 'voucher']}, after={'type': 'string', 'description': 'YYYY-MM-DD'},
                          before={'type': 'string', 'description': 'YYYY-MM-DD'}, id={'type': 'string'})
    return [{'name': NAME, 'description': 'Looks something up in what The Machine keeps of the owner, beside their messages. It only reads; use it only when this to-do calls for it. '
             + (ADMIN if PURCHASES in there else '') + (CHATS if AI_CHATS in there else ''),
             'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['look'], 'properties': properties}}]


def looks(name, params):
    return True


def do(run, name, params):
    look = params.get('look')
    if not isinstance(look, str) or look not in TAKES:
        raise ValueError('look is one of: ' + ', '.join(TAKES))
    asked = {k: str(params[k]) for k in TAKES[look] if params.get(k) not in (None, '')}
    if not asked:
        raise ValueError(f"{look} needs {' or '.join(TAKES[look])}.")
    text = json.dumps(run.act(NAME, {**asked, 'look': look, 'job_id': run.job}), ensure_ascii=False, separators=(',', ':'), default=str)
    return text if len(text) <= ANSWER else text[:ANSWER] + f'\n[cut: {len(text) - ANSWER} of {len(text)} characters left out]'
