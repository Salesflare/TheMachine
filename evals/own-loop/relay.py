"""The model calls of both sides pass here: one place that adds the key, sets the same reasoning effort for both, counts
the tokens against a hard cap and writes what was asked down. The server under test never sees the key.

    python3 with-evals-key.py run python3 evals/own-loop/relay.py --port 18080 --folder DIR --cap 5000000

It listens on 127.0.0.1 only (reach it from a server with ssh -R). Every request goes in DIR/calls.jsonl (label, tokens,
times since the press) and its body in DIR/bodies/. A call that could pass the cap, by the size of its text with what is still
under way, and everything after one 429 from the model, is refused: 403. A call whose usage never came counts by its size.

--dollars 20 instead of --cap: the stop is in dollars at list price, in a new folder per round. A call goes only when it fits at the
full price of its text and of the longest answer it may give. For Claude (/v1/messages): also --claude KEYFILE, without the key program."""
import argparse
import http.client
import http.server
import json
import os
import threading
import time
import urllib.parse
from pathlib import Path

EFFORT = {'gpt-6-luna': 'none', 'gpt-6.1-terra': 'low'}  # what Included AI's own proxy sets (cloud/included_ai.py)
# List prices, $ per million tokens: input, cache write, cache read, output (2026-12-22; Anthropic's price page, OpenAI's as the
# owner's side gave them). A model that isn't here can't be called under a stop in dollars
PRICES = {'claude-opus-5-5': (4, 5, .20, 20), 'claude-sonnet-5-6': (2, 2.5, .10, 10),
          'gpt-6-luna': (.10, .125, .01, .50), 'gpt-6.2-sol': (2, 2.5, .10, 10), 'gpt-6.1-sol': (2, 2.5, .20, 10), 'gpt-6.1-terra': (1, 1.25, .05, 5), 'DeepSeek-V4-Pro': (2, 2, 2, 10)}  # the last three: at or above what we found


def dollars(model, fresh, written, read, output):
    return sum(n * price for n, price in zip((fresh, written, read, output), PRICES[model])) / 1e6


class State:
    """used and cap: input tokens, or dollars when the calls go to Claude."""

    def __init__(self, folder, cap, gap, unit='input'):
        self.unit = unit
        self.folder, self.cap, self.gap, self.lock = Path(folder), cap, gap, threading.Lock()
        (self.folder / 'bodies').mkdir(parents=True, exist_ok=True)
        self.log = self.folder / 'calls.jsonl'
        rows = [json.loads(line) for line in self.log.read_text().splitlines()] if self.log.exists() else []
        self.used, self.n, self.labels, self.stopped, self.last = sum(r.get(unit) or 0 for r in rows), len(rows), {}, '', 0.0
        self.under_way = 0

    def admit(self, size, side=''):
        with self.lock:
            if self.used + self.under_way + size > self.cap:
                self.stopped = self.stopped or 'cap'
            if self.stopped:
                return None
            wait = self.last + self.gap - time.monotonic()
            self.last = time.monotonic() + max(0, wait)
            self.n += 1
            self.under_way += size
            n, label = self.n, self.labels.get(side, ('none', 0.0))
        time.sleep(max(0, wait))
        return n, label

    def done(self, row, size):
        with self.lock:
            self.under_way -= size
            if not row['input'] and row['status'] != 429:
                row.update({self.unit: size, 'estimated': True})
            self.used += row[self.unit]
            with self.log.open('a') as handle:
                handle.write(json.dumps(row) + '\n')


def handler(state, base, key, claude=False):
    url = urllib.parse.urlsplit(base)

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def reply(self, status, value):
            data = json.dumps(value).encode()
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            self.reply(200, {'used': state.used, 'left': state.cap - state.used - state.under_way, 'calls': state.n, 'stopped': state.stopped})

        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            self.path = self.path.partition('?')[0]  # the program asks at /v1/messages?beta=true
            side = self.path.partition('/v1/')[0].removesuffix('/label')  # runs side by side each have their own: --relay http://127.0.0.1:18080/a
            if self.path == side + '/label':
                state.labels[side] = (str(body['label']), time.time())  # the press: a run's times count from here
                return self.reply(200, {})
            path = '/messages' if claude else '/responses'
            if not self.path.endswith(path) or claude != str(body.get('model')).startswith('claude-') or state.unit == 'dollars' and body.get('model') not in PRICES:
                with (state.folder / 'refused.jsonl').open('a') as handle:
                    handle.write(json.dumps({'path': self.path, 'model': body.get('model')}) + '\n')
                return self.reply(404, {'error': {'message': 'not here'}})
            size = len(json.dumps([body.get('instructions'), body.get('tools'), body.get('input'), body.get('system'), body.get('messages')], ensure_ascii=False)) * 2 // 7  # tokens, never less than it turned out in the pilot
            if state.unit == 'dollars':  # the longest answer: what it may give, or for a model without that limit far more than any so far
                size = dollars(body['model'], 0, size * (2 if claude else 1), 0, body.get('max_tokens') or body.get('max_output_tokens') or 16000)
            admitted = state.admit(size, side)
            if not admitted:
                return self.reply(403, {'error': {'message': 'eval stopped: ' + state.stopped}})
            n, (label, pressed) = admitted
            begun, first, usage, status, failed = time.time(), None, {}, 0, ''
            if body.get('model') in EFFORT:
                body['reasoning'] = {**(body.get('reasoning') or {}), 'effort': EFFORT[body['model']]}
                if EFFORT[body['model']] == 'none':
                    body['reasoning'].pop('summary', None)
            (state.folder / 'bodies' / f'{n:05d}.json').write_text(json.dumps(body, ensure_ascii=False))
            sent = {'Content-Type': 'application/json', **({'x-api-key': key} if claude else {'Authorization': key})}
            if claude:
                sent['anthropic-version'] = self.headers['anthropic-version'] or '2023-06-01'
                if betas := ','.join(b for b in (self.headers['anthropic-beta'] or '').split(',') if b.strip() and 'oauth' not in b):  # ours is a key, not a sign-in
                    sent['anthropic-beta'] = betas
            upstream = http.client.HTTPSConnection(url.netloc, timeout=300)
            try:
                upstream.request('POST', url.path + path, json.dumps(body).encode(), sent)
                answer = upstream.getresponse()
                status = answer.status
                if status != 200:
                    text = answer.read()
                    failed = text[:300].decode('utf-8', 'replace')
                    if status == 429:
                        state.stopped = '429'
                    return self.reply(status, json.loads(text) if text[:1] == b'{' else {'error': {'message': failed}})
                self.send_response(200)
                self.send_header('Content-Type', answer.headers.get('Content-Type') or 'text/event-stream')
                self.send_header('Connection', 'close')
                self.end_headers()
                whole = b''
                for line in answer:
                    if first is None and (b'output_item' in line or b'content_block_start' in line):
                        first = time.time() - begun
                    if body.get('stream') and b'"usage"' in line:
                        found = json.loads(line[5:] if line.startswith(b'data:') else line)
                        usage = {**usage, **((found.get('response') or found.get('message') or found).get('usage') or {})}  # Claude's comes in two parts
                    if b'response.failed' in line:
                        failed = line[:300].decode('utf-8', 'replace')
                        if 'rate' in failed:
                            state.stopped = '429'
                    whole += line
                    self.wfile.write(line)
                    self.wfile.flush()
                if not body.get('stream'):
                    usage = json.loads(whole).get('usage') or {}
                (state.folder / 'bodies' / f'{n:05d}.answer').write_bytes(whole)
            except OSError as error:
                failed = failed or type(error).__name__
            finally:
                upstream.close()
                self.close_connection = True
                read, written = (usage.get('cache_read_input_tokens') or 0, usage.get('cache_creation_input_tokens') or 0) if claude else ((usage.get('input_tokens_details') or {}).get('cached_tokens') or 0, 0)
                hour = ((usage.get('cache_creation') or {}).get('ephemeral_1h_input_tokens') or 0) if claude else 0  # kept an hour: twice the input price, not 1.25 times
                fresh, output = usage.get('input_tokens') or 0, usage.get('output_tokens') or 0  # Claude's counts without the cached ones
                state.done({'n': n, 'label': label, 'model': body.get('model'), 'began': begun - pressed, 'ended': time.time() - pressed, 'first': first, 'seconds': time.time() - begun, 'status': status, 'failed': failed,
                            'tools': sorted(t.get('name') or t.get('type') for t in body.get('tools') or ()),  # what this call really offered the model
                            'input': fresh + read + written if claude else fresh, 'cached': read, 'output': output,
                            **({'written': written, 'written for an hour': hour, 'dollars': dollars(body['model'], fresh if claude else fresh - read, written - hour, read, output) + dollars(body['model'], hour * 2, 0, 0, 0)} if body.get('model') in PRICES else {})}, size)
    return Handler


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--port', type=int, default=18080)
    p.add_argument('--folder', required=True)
    p.add_argument('--cap', type=int, default=5_000_000, help='input tokens in all, cached ones included')
    p.add_argument('--gap', type=float, default=1.0, help='seconds between two calls, at least')
    p.add_argument('--claude', help='the file with an Anthropic API key: the calls go to Claude')
    p.add_argument('--dollars', type=float, help='at list price in all, in place of --cap')
    a = p.parse_args()
    if a.claude and a.dollars is None:
        p.error('--claude needs --dollars')
    state = State(a.folder, a.dollars, a.gap, 'dollars') if a.dollars is not None else State(a.folder, a.cap, a.gap)
    base, key = ('https://api.anthropic.com/v1', Path(a.claude).read_text().strip()) if a.claude else (os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY'])
    server = http.server.ThreadingHTTPServer(('127.0.0.1', a.port), handler(state, base, key, bool(a.claude)))
    print('relay on', a.port, 'used', state.used, flush=True)
    server.serve_forever()


if __name__ == '__main__':
    main()
