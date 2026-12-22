"""The model calls of both sides pass here: one place that adds the key, sets the same reasoning effort for both, counts
the tokens against a hard cap and writes what was asked down. The server under test never sees the key.

    python3 with-evals-key.py run python3 evals/own-loop/relay.py --port 18080 --folder DIR --cap 5000000

It listens on 127.0.0.1 only (reach it from a server with ssh -R). Every request goes in DIR/calls.jsonl (label, tokens,
times since the press) and its body in DIR/bodies/. A call that could pass the cap, by the size of its text with what is still
under way, and everything after one 429 from the model, is refused: 403. A call whose usage never came counts by its size."""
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


class State:
    def __init__(self, folder, cap, gap):
        self.folder, self.cap, self.gap, self.lock = Path(folder), cap, gap, threading.Lock()
        (self.folder / 'bodies').mkdir(parents=True, exist_ok=True)
        self.log = self.folder / 'calls.jsonl'
        rows = [json.loads(line) for line in self.log.read_text().splitlines()] if self.log.exists() else []
        self.used, self.n, self.label, self.stopped, self.last = sum(r['input'] for r in rows), len(rows), ('none', 0.0), '', 0.0
        self.under_way = 0

    def admit(self, size):
        with self.lock:
            if self.used + self.under_way + size > self.cap:
                self.stopped = self.stopped or 'cap'
            if self.stopped:
                return None
            wait = self.last + self.gap - time.monotonic()
            self.last = time.monotonic() + max(0, wait)
            self.n += 1
            self.under_way += size
            n, label = self.n, self.label
        time.sleep(max(0, wait))
        return n, label

    def done(self, row, size):
        with self.lock:
            self.under_way -= size
            if not row['input'] and row['status'] != 429:
                row.update(input=size, estimated=True)
            self.used += row['input']
            with self.log.open('a') as handle:
                handle.write(json.dumps(row) + '\n')


def handler(state, base, key):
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
            if self.path == '/label':
                state.label = (str(body['label']), time.time())  # the press: a run's times count from here
                return self.reply(200, {})
            if not self.path.endswith('/responses'):
                return self.reply(404, {'error': {'message': 'not here'}})
            size = len(json.dumps([body.get('instructions'), body.get('tools'), body.get('input')], ensure_ascii=False)) * 2 // 7  # tokens, never less than it turned out in the pilot
            admitted = state.admit(size)
            if not admitted:
                return self.reply(403, {'error': {'message': 'eval stopped: ' + state.stopped}})
            n, (label, pressed) = admitted
            begun, first, usage, status, failed = time.time(), None, {}, 0, ''
            if body.get('model') in EFFORT:
                body['reasoning'] = {**(body.get('reasoning') or {}), 'effort': EFFORT[body['model']]}
                if EFFORT[body['model']] == 'none':
                    body['reasoning'].pop('summary', None)
            (state.folder / 'bodies' / f'{n:05d}.json').write_text(json.dumps(body, ensure_ascii=False))
            upstream = http.client.HTTPSConnection(url.netloc, timeout=300)
            try:
                upstream.request('POST', url.path + '/responses', json.dumps(body).encode(), {'Authorization': key, 'Content-Type': 'application/json'})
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
                    if first is None and b'output_item' in line:
                        first = time.time() - begun
                    if body.get('stream') and b'"usage"' in line:
                        found = json.loads(line[5:] if line.startswith(b'data:') else line)
                        usage = (found.get('response') or found).get('usage') or usage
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
                state.done({'n': n, 'label': label, 'model': body.get('model'), 'began': begun - pressed, 'ended': time.time() - pressed, 'first': first, 'seconds': time.time() - begun, 'status': status, 'failed': failed,
                            'input': usage.get('input_tokens') or 0, 'cached': (usage.get('input_tokens_details') or {}).get('cached_tokens') or 0, 'output': usage.get('output_tokens') or 0}, size)
    return Handler


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--port', type=int, default=18080)
    p.add_argument('--folder', required=True)
    p.add_argument('--cap', type=int, default=5_000_000, help='input tokens in all, cached ones included')
    p.add_argument('--gap', type=float, default=1.0, help='seconds between two calls, at least')
    a = p.parse_args()
    state = State(a.folder, a.cap, a.gap)
    server = http.server.ThreadingHTTPServer(('127.0.0.1', a.port), handler(state, os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']))
    print('relay on', a.port, 'used', state.used, flush=True)
    server.serve_forever()


if __name__ == '__main__':
    main()
