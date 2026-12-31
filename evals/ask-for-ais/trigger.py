"""Whether a connected AI starts with the right tool: `ask` for an open question, the exact tool for an exact request. The model gets
the server's own instructions and tools/list; nothing is called.

    python3 .../with-evals-key.py run python3 evals/ask-for-ais/trigger.py [--model gpt-6-luna gpt-6.2-sol]"""
import argparse
import concurrent.futures
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASK = ['When does my brother land on Thursday?', 'What did we agree with Marta about the price?', 'Who recommended that plumber to me?', 'Wat zei onze boekhouder over de btw-aangifte?',
       'Where are we having dinner on Saturday?', 'What do I know about the people at Brightwater?', 'Quand est-ce que Paul revient de vacances ?', 'Did the landlord ever say anything about the heating?',
       'Why did the Hartwell deal stall?', 'Wann hat Jonas zuletzt über das Budget geschrieben, und was war der Stand?', 'What was the name of the hotel my sister liked in Porto?', 'What did the team decide about the launch date?']
OTHER = [('What is on my to-do list?', ('list_todos',)), ('Show me the newest Slack messages', ('search_messages',)), ('Find the messages with the exact phrase "purchase order 4471"', ('search_messages',)),
         ('Mark the contract to-do as done', ('list_todos',)), ('What is on my calendar on Thursday?', ('list_events', 'ask')), ('Add a to-do to call the bank tomorrow', ('create_todo',)),
         ('Which promises do I still have open?', ('list_promises',)), ('Search my notes for the garden plan', ('search_notes',)), ('Connect my Telegram', ('connect_source',)),
         ('What rules do you have for how I write emails?', ('get_learnings',)), ('Which routines are running?', ('list_routines',)), ('Write a haiku about rain', (None,))]

BUY = ('list_purchases',)
BOUGHT = [('What did my phone cost?', BUY), ('When does my parcel arrive?', BUY), ('What do my subscriptions cost a year?', BUY), ('What can I still send back?', BUY),
          ('Hoeveel gaf ik uit aan online aankopen in november?', BUY), ('Find the invoice for my desk chair', BUY), ('Which subscriptions does my company pay for?', BUY),
          ('Wann wird mein Streamo-Abo das nächste Mal abgebucht?', BUY), ('Do I still have a gift card somewhere?', BUY), ('What did our accountant bill us this year?', BUY)]


def main():
    sys.path[:0] = [str(ROOT), str(ROOT / 'evals')]
    import fence
    fence.close()
    from machine import ai_access
    p = argparse.ArgumentParser()
    p.add_argument('--model', nargs='*', default=['gpt-6-luna', 'gpt-6.2-sol'])
    args = p.parse_args()
    told = ai_access._instructions({'level': 'edit', 'area': 'both', 'messages': 1}, None, '', frozenset(ai_access.FLAGGED))
    listed = ai_access.tool_list(learnings=True, flags=frozenset(ai_access.FLAGGED))
    tools = [{'type': 'function', 'name': t['name'], 'description': t['description'], 'parameters': t['inputSchema'], 'strict': False} for t in listed]

    def first(job):
        model, said, want = job
        body = {'model': model, 'instructions': told, 'input': said, 'tools': tools, 'reasoning': {'effort': 'low'}, 'max_output_tokens': 1500}
        request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                         {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
        with urllib.request.urlopen(request, timeout=120) as r:
            reply = json.load(r)
        # the brief and the learnings may be read before anything else: what comes with them counts
        called = [o['name'] for o in reply['output'] if o['type'] == 'function_call' and (o['name'] not in ('get_brief', 'get_learnings') or o['name'] in want)]
        return model, said, want, called, reply['usage']['input_tokens']
    jobs = [(m, q, w) for m in args.model for q, w in [*((q, ('ask',)) for q in ASK), *OTHER, *BOUGHT]]
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        got = list(pool.map(first, jobs))
    for m in args.model:
        good = lambda g: g[2] == (None,) and not g[3] or bool(g[3]) and g[3][0] in g[2]
        for name, part in (('open questions', [g for g in got if g[0] == m and g[2] == ('ask',)]), ('others', [g for g in got if g[0] == m and g[2] not in (('ask',), BUY)]), ('what they bought', [g for g in got if g[0] == m and g[2] == BUY])):
            print(f'{m}, {name}: {sum(map(good, part))} of {len(part)}', '; '.join(f'{g[1]} -> {g[3]}' for g in part if not good(g)))
    print('tokens in', sum(g[4] for g in got))


if __name__ == '__main__':
    main()
