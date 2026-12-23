"""Stands in for Anthropic's `claude` program where it isn't installed: the same steps, lines and tool server calls, as version
2.1.357 did them. Point CLAUDE_PROGRAM at the real one to run tests/test_engine_claude.py on that (made-up API and sign-in)."""
import json
import os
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


def option(name):
    return sys.argv[sys.argv.index(name) + 1]


def status():
    """`claude auth status --json`, by the settings the test wrote."""
    env = json.load(open(os.path.expanduser('~/.claude/settings.json'))).get('env') or {}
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
    line = sys.stdin.readline()
    if not line:
        return 0
    messages = [json.loads(line)['message']]
    say('system', subtype='init', tools=[t['name'] for t in tools], apiKeySource='none')
    tries = 0
    while True:
        body = {'model': option('--model'), 'system': [{'text': open(option('--system-prompt-file')).read()}], 'messages': messages, 'tools': tools, 'stream': True}
        try:
            answer = post(os.environ['ANTHROPIC_BASE_URL'] + '/v1/messages', body)
        except urllib.error.HTTPError as failed:
            error, limit = ERRORS.get(failed.code, 'invalid_request'), failed.headers.get('anthropic-ratelimit-unified-status') == 'rejected'
            if failed.code in (429, 529) and not limit and tries < int(os.environ['CLAUDE_CODE_MAX_RETRIES']):
                tries += 1
                say('system', subtype='api_retry', attempt=tries, error=error)
                continue
            say('assistant', error=error, message={'content': [{'type': 'text', 'text': 'It failed.'}]}, **({'api_error': 'usage_limit_reached'} if limit else {}))
            say('result', subtype='success', is_error=True, terminal_reason='prompt_too_long' if b'too long' in failed.read() else 'api_error', result='It failed.')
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
        if not asked:
            say('result', subtype='success', is_error=False, terminal_reason='completed', result='')
            return 0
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
            wait.join()
        messages += [{'role': 'assistant', 'content': blocks}, {'role': 'user', 'content': [results[b['id']] for b in asked]}]


if __name__ == '__main__':
    sys.exit(main())
