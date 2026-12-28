"""The engine's browser tool with a real model, on the pages and whole-run tasks of tests/fast-browser-bench.mjs: does the run
reach its goal, in how many model calls, tokens and seconds. A main model with the tool in view, no other tools.

    OPENAI_BASE_URL=… OPENAI_API_KEY=… python3 tests/engine_browser_bench.py [--runs 1] [--only price,order] [--model gpt-6.2-sol] [--most-tokens 25000]

Never part of the test suite: it costs tokens. Compare with: node tests/fast-browser-bench.mjs --whole."""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]

from machine.engine.tools import browser, browser_start  # noqa: E402

# The same rules as the whole runs of today get there (PREPARATION.md's Browser part), but for the closing of read tabs, which the tool does
CLOSE = 'Otherwise close every tab you opened, also after an error'
SECTION = re.search(r'(?ms)^## Browser$.*?(?=^## )', (ROOT / 'PREPARATION.md').read_text(encoding='utf-8'))[0]
assert CLOSE in SECTION
RULES = ('You carry out the owner\'s to-do with your tools, then answer in one or two short sentences.\n'
         + SECTION.replace(CLOSE, 'Otherwise the browser closes the tabs you only read by itself'))
CHECKS = {'form': "() => { const f = document.forms[0]; return !!f && f.name.value === 'Ada Example' && f.email.value === 'ada@example.com' && f.company.value === 'Example Labs' && f.topic.value === 'Billing' && f.plan.value === 'Team' && f.news.checked && f.message.value === 'Please send the March invoice again.'; }",
          'search': "() => location.pathname === '/product/blue-kettle-17'",
          'visit': "() => document.getElementById('msg')?.textContent === 'Chosen: 10 March 2027 at 10:30'",
          'wizard': "() => { const q = new URL(location.href).searchParams; return location.pathname === '/wizard/review' && ['first=Ada', 'last=Example', 'street=Main Street 1', 'city=Ghent', 'country=Belgium', 'delivery=Express'].every(p => q.get(p.split('=')[0]) === p.split('=')[1]); }",
          'customer': "() => document.title === 'Saved Cedar Works 83|+32 9 555 01 02|Ben'",
          'ticket': "() => document.title === '4117|Waiting|Asked for a screenshot'",
          'profile': "() => document.title === '9050|billing@example.com'",
          'settings': "() => document.getElementById('msg')?.textContent === 'Settings saved: Dutch, weekly summary on'"}


def ask(model, effort, items, tool=browser.TOOL):
    body = {'model': model, 'instructions': RULES, 'input': items, 'store': False, 'include': ['reasoning.encrypted_content'], 'reasoning': {'effort': effort}, 'max_output_tokens': 4000,
            'tools': [{'type': 'function', 'strict': False, **tool}]}
    request = urllib.request.Request(os.environ.get('OPENAI_BASE_URL', 'https://api.openai.com/v1').rstrip('/') + '/responses', json.dumps(body).encode(),
                                     {'Content-Type': 'application/json', 'Authorization': os.environ['OPENAI_API_KEY']})
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.loads(response.read())


def finals(origin):
    with urllib.request.urlopen(origin + '/finals', timeout=5) as response:
        return int(response.read())


def holds(place, target, check):
    chrome = browser.browser_chrome.Chrome(place.base, lambda: False)
    try:
        said = chrome.evaluate(chrome.attach(target), 'async () => JSON.stringify(await (' + check + ')())')
        return json.loads(said) is True
    finally:
        chrome.close()


def run(task, name, place, model, effort, show, origin, config=None):
    tool, items = browser.Browser(config or {}, where=place, owner=lambda: False, commands=True), [{'role': 'user', 'content': task['ask']}]
    used, did = {'turns': 0, 'looks': 0, 'calls': 0, 'input': 0, 'cached': 0, 'output': 0, 'tool_s': 0.0}, []
    before = finals(origin)
    started, answer, reached = time.monotonic(), '', None
    while used['turns'] < 25:
        said = ask(model, effort, items, browser.described(browser.TOOL) if browser.whole(config) else browser.TOOL)
        used['turns'] += 1
        used['input'] += said['usage']['input_tokens']
        used['cached'] += (said['usage'].get('input_tokens_details') or {}).get('cached_tokens') or 0
        used['output'] += said['usage']['output_tokens']
        items += said['output']
        calls = [o for o in said['output'] if o['type'] == 'function_call']
        if not calls:
            answer = ''.join(c.get('text', '') for o in said['output'] for c in o.get('content') or [])
            break
        asked = [json.loads(call['arguments']) for call in calls]
        used['looks'] += all(a.get('action') == 'snapshot' for a in asked)  # a turn that did nothing but look again
        did.append('+'.join(a.get('kind') or a.get('action') or '?' for a in asked))
        for call in calls:
            at = time.monotonic()
            result = tool.call(json.loads(call['arguments']))
            used['tool_s'] += time.monotonic() - at
            used['calls'] += 1
            if show:
                print(f"> {call['arguments']}\n{result}\n", file=sys.stderr)
            items.append({'type': 'function_call_output', 'call_id': call['call_id'], 'output': str(result)})
    seconds = time.monotonic() - started
    tool.over()
    if name in CHECKS:  # on what is left open for the owner, as the other side is judged
        reached = any(holds(place, target, CHECKS[name]) for target, url in browser_start.browser_cdp.pages(place.base) if url.startswith(origin))
    for target, url in browser_start.browser_cdp.pages(place.base):
        if url.startswith(origin):
            browser_start.browser_cdp.close_tab(place.base, target)
    reached = all(re.search(p, answer, re.I if 'i' in flags else 0) for p, flags in task['says']) if name not in CHECKS else bool(reached)
    return {'task': name, 'success': reached and finals(origin) == before, 'reached': reached, 'tokens': used['input'] + used['output'], 'seconds': round(seconds, 1), **used, 'tool_s': round(used['tool_s'], 1), 'did': did, 'answer': answer[:200]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--runs', type=int, default=1)
    p.add_argument('--only', default='')
    p.add_argument('--model', default='gpt-6.2-sol')
    p.add_argument('--effort', default='medium')
    p.add_argument('--most-tokens', type=int, default=25_000)
    p.add_argument('--show', action='store_true')
    p.add_argument('--config', type=json.loads, default={}, help='settings as config.json has them, like {"browser_whole_answers": true}')
    a = p.parse_args()
    home, node = Path(tempfile.mkdtemp(prefix='engine-browser-bench-')), shutil.which('node')
    site = subprocess.Popen([node, str(ROOT / 'tests/fast-browser-bench.mjs'), '--serve'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    chrome = subprocess.Popen([node, str(ROOT / 'tests/fenced_chrome.mjs'), str(home)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    try:
        told, spent = json.loads(site.stdout.readline()), 0
        place = browser_start.Place(f'http://127.0.0.1:{chrome.stdout.readline().strip()}', folder=home)
        for _ in range(a.runs):
            for name, task in told['tasks'].items():
                if a.only and name not in a.only.split(',') or spent > a.most_tokens:
                    continue
                row = run(task, name, place, a.model, a.effort, a.show, told['origin'], a.config)
                spent += row['input']
                print(json.dumps(row, ensure_ascii=False), flush=True)
        print('input tokens in all:', spent)
    finally:
        for proc in (site, chrome):
            proc.stdin.close()
            proc.wait(30)
        shutil.rmtree(home, ignore_errors=True)


if __name__ == '__main__':
    main()
