"""Stands in for Anthropic's `claude` program where it isn't installed: the same steps, lines and tool server calls, as version
2.1.358 did them, a session kept and gone on with too (its text is the program's own: here only what it asked)
and words it hears while it works. tests/test_engine_claude.py runs on the real one
too, with a made-up API and sign-in: docs/development.md, "Trying a new version of the Claude program"."""
import json
import os
import re
import select
import signal
import sys
import threading
import urllib.error
import urllib.request

ERRORS = {401: 'authentication_failed', 404: 'model_not_found', 429: 'rate_limit', 529: 'overloaded'}


def say(kind, **more):
    print(json.dumps({'type': kind, **more}), flush=True)


def post(url, body):
    request = urllib.request.Request(url, json.dumps(body).encode(), {'Content-Type': 'application/json'})
    return urllib.request.build_opener(urllib.request.ProxyHandler({})).open(request, timeout=60)


def hear(wait=False, left=bytearray()):  # noqa: B006 - what came of a line that isn't whole yet
    """The messages in its input by now, with `wait` at least one, or none when that is closed. No thread reads them: what was
    written before an answer is there after it, also on a busy computer."""
    lines = []
    while select.select([0], [], [], None if wait and not lines else 0)[0] and (more := os.read(0, 1 << 16)):
        *whole, rest = (bytes(left) + more).split(b'\n')
        left[:] = rest
        lines += whole
    return [json.loads(line)['message'] for line in lines]


def option(name):
    return sys.argv[sys.argv.index(name) + 1]


def theirs():
    """The settings the test wrote."""
    return json.load(open(os.path.expanduser('~/.claude/settings.json')))


def status():
    """`claude auth status --json`, by those settings."""
    env = theirs().get('env') or {}
    how = 'api_key' if env.get('ANTHROPIC_API_KEY') else 'oauth_token' if env.get('CLAUDE_CODE_OAUTH_TOKEN') else 'none'
    print(json.dumps({'loggedIn': how != 'none', 'authMethod': how, 'apiProvider': 'firstParty', **({'apiKeySource': 'ANTHROPIC_API_KEY'} if how == 'api_key' else {})}))


def main():
    if sys.argv[1:3] == ['auth', 'status']:
        return status()
    searches = option('--tools') == 'WebSearch'
    server = None if searches else json.load(open(option('--mcp-config')))['mcpServers']['machine']['url']

    def tool_server(method, **params):
        with post(server, {'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': params}) as answer:
            return json.load(answer)['result']
    if not searches:
        tool_server('initialize', protocolVersion='2025-06-18')
    tools = [{'name': 'WebSearch', 'input_schema': {}}] if searches else [{'name': 'mcp__machine__' + t['name'], 'description': t['description'], 'input_schema': t['inputSchema']} for t in tool_server('tools/list')['tools']]
    line = hear(True)
    if not line:
        return 0
    messages, kept = [], None
    if '--resume' in sys.argv:
        kept = option('--resume')
        try:
            messages = json.load(open(kept))
        except (OSError, ValueError):
            say('result', subtype='error_during_execution', is_error=True, errors=['No conversation found with session ID: x'])
            return 1
        if messages[-1]['role'] == 'assistant' and (open_ := [b for b in messages[-1]['content'] if b['type'] == 'tool_use']):
            messages += [{'role': 'user', 'content': [{'type': 'tool_result', 'tool_use_id': b['id'], 'is_error': True, 'content': '[Tool call interrupted]'} for b in open_]}]
    elif '--session-id' in sys.argv:
        kept = os.path.expanduser('~/.claude/projects/' + re.sub('[^A-Za-z0-9]', '-', os.getcwd()) + '/' + option('--session-id') + '.jsonl')
        os.makedirs(os.path.dirname(kept), exist_ok=True)

    def keep(*_):
        if kept:
            json.dump(messages, open(kept, 'w'))
        if _:
            os._exit(143)
    signal.signal(signal.SIGTERM, keep)
    messages.append(line[0])
    begun = lambda: say('system', subtype='init', tools=[t['name'] for t in tools], apiKeySource='none')  # noqa: E731
    begun()
    model, allowed = option('--model'), theirs().get('availableModels')
    if allowed and model not in allowed:
        say('system', subtype='informational', model_restriction={'requested_model': model, 'effective_model': allowed[-1], 'at': 'start'})
        model = allowed[-1]
    replays = '--replay-user-messages' in sys.argv
    if replays:
        say('user', message=messages[-1], isReplay=True)

    def said_meanwhile():
        for message in hear() if replays else ():
            say('user', message=message, isReplay=True)
            yield message['content']
    tries = 0
    while True:
        body = {'model': model, 'system': [{'text': open(option('--system-prompt-file')).read()}], 'messages': messages, 'tools': tools, 'stream': True}
        try:
            answer = post(os.environ['ANTHROPIC_BASE_URL'] + '/v1/messages', body)
        except urllib.error.HTTPError as failed:
            error, limit = ERRORS.get(failed.code, 'invalid_request'), failed.headers.get('anthropic-ratelimit-unified-status') == 'rejected'
            if failed.code in (429, 529) and not limit and tries < int(os.environ['CLAUDE_CODE_MAX_RETRIES']):
                tries += 1
                say('system', subtype='api_retry', attempt=tries, error=error)
                continue
            words = f"API Error: {failed.code} {json.load(failed)['error']['message']}"
            say('assistant', error=error, message={'content': [{'type': 'text', 'text': words}]}, **({'api_error': 'usage_limit_reached'} if limit else {}))
            say('result', subtype='success', is_error=True, terminal_reason='prompt_too_long' if 'too long' in words else 'api_error', result=words)
            return 1
        blocks, why = [], None
        for line in answer:
            if not line.startswith(b'data: '):
                continue
            event = json.loads(line[6:])
            if event['type'] == 'content_block_start':
                blocks.append({**event['content_block'], 'given': ''})
            if event['type'] == 'content_block_delta':
                blocks[-1]['given'] += event['delta'].get('text') or event['delta'].get('partial_json') or ''
            if event['type'] == 'content_block_stop':
                given, block = blocks[-1].pop('given'), blocks[-1]
                block.update({'text': given} if block['type'] == 'text' else {'input': json.loads(given)})
                say('assistant', message={'content': [block]})
            why = (event.get('delta') or {}).get('stop_reason') or why
            say('stream_event', event=event)
        asked = [b for b in blocks if b['type'] == 'tool_use'] if why == 'tool_use' else []
        messages.append({'role': 'assistant', 'content': blocks})
        if not asked:
            keep()
            say('result', subtype='success', is_error=False, terminal_reason='completed', result='')
            if not replays or not (words := hear(True)):  # hearing, it waits for more until its input is closed
                return 0
            begun()
            messages.append({'role': 'user', 'content': '\n'.join(m['content'] for m in words)})
            say('user', message=messages[-1], isReplay=True)  # all in one
            continue
        results = {}

        def call(block):
            if searches:
                say('user', message={}, tool_use_result={'query': 'x', 'results': [{'content': [{'title': 'A', 'url': 'https://a.example/'}]}]})
                results[block['id']] = {'type': 'tool_result', 'tool_use_id': block['id'], 'content': 'A https://a.example/'}
                return
            done = tool_server('tools/call', name=block['name'].removeprefix('mcp__machine__'), arguments=block['input'], _meta={'claudecode/toolUseId': block['id']})
            results[block['id']] = {'type': 'tool_result', 'tool_use_id': block['id'], 'content': done['content']}
        waits = [threading.Thread(target=call, args=(b,)) for b in asked]
        for wait in waits:
            wait.start()
        for wait in waits:
            while wait.is_alive():  # in steps: a signal is heard in between
                wait.join(0.02)
        messages.append({'role': 'user', 'content': [*[results[b['id']] for b in asked], *[{'type': 'text', 'text': 'The user sent a new message while you were working:\n' + words} for words in said_meanwhile()]]})


if __name__ == '__main__':
    sys.exit(main())
