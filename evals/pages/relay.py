"""On your own computer only: passes the eval's model calls on with the test key, for the models in PRICES, and stops at a sum in dollars.

    python3 with-evals-key.py run python3 evals/pages/relay.py <port> <dollars> <folder>

GET says what was spent. The sum is kept in <folder>/spent.json, so a next round goes on counting. The run itself (run.py) never sees the key."""
import http.server
import json
import os
import sys
import threading
import urllib.error
import urllib.request
from pathlib import Path

PRICES = {'gpt-6-luna': (.10, .50), 'gpt-6.1-terra': (1, 5), 'text-embedding-3-small': (.02, 0)}  # dollars per million tokens, in and out
MOST_OUT = 8000
EMPTY = dict(dollars=0.0, calls=0, tokens_in=0, tokens_out=0, cached=0)


def serve(port, cap, folder):
    base, key, lock, kept = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY'], threading.Lock(), Path(folder) / 'spent.json'
    seen = json.loads(kept.read_text()) if kept.exists() else dict(dollars=0.0, calls=0, tokens_in=0, tokens_out=0, refused=0, errors=[])

    def name(self):
        return self.path.strip('/').removesuffix('responses').strip('/')
    apart = {}

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def reply(self, status, raw, kind='application/json'):
            self.send_response(status)
            self.send_header('Content-Type', kind)
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):  # /<name>: only what came in there, so that pages made side by side each have their own sum
            self.reply(200, json.dumps(apart.setdefault(name(self), dict(EMPTY)) if name(self) else seen).encode())

        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            if body.get('model') not in PRICES:
                return self.reply(404, b'{"error":{"message":"not this model"}}')
            body['max_output_tokens'] = min(body.get('max_output_tokens') or MOST_OUT, MOST_OUT)
            mine = apart.setdefault(name(self), dict(EMPTY))
            raw, (given, got), used = json.dumps(body).encode(), PRICES[body['model']], None
            most = (len(raw) / 2.5 * given + MOST_OUT * got) / 1e6
            with lock:
                if seen['dollars'] + most > cap:
                    seen['refused'] += 1
                    return self.reply(402, b'{"error":{"message":"the limit of this test"}}')
                seen['dollars'] += most  # held until its real price is known
            try:
                asked = urllib.request.Request(base + '/responses', raw, {'Authorization': key, 'Content-Type': 'application/json'})
                with urllib.request.urlopen(asked, timeout=180) as answer:
                    self.send_response(200)
                    self.send_header('Content-Type', answer.headers.get('Content-Type', 'text/event-stream'))
                    self.end_headers()
                    if not body.get('stream'):
                        whole = answer.read()
                        self.wfile.write(whole)
                        used = json.loads(whole).get('usage')
                    for line in answer:
                        self.wfile.write(line)
                        self.wfile.flush()
                        text = line.removeprefix(b'data: ')
                        if b'"usage"' in line and text[:1] == b'{':
                            whole = json.loads(text)
                            used = (whole.get('response') or whole).get('usage') or used
            except urllib.error.HTTPError as error:
                text, used = error.read()[:300], {}
                seen['errors'].append([error.code, text.decode('utf-8', 'replace')])
                self.reply(error.code, text)
            except (OSError, ValueError) as error:
                seen['errors'].append([type(error).__name__])
            with lock:
                if used is not None:  # a call whose price never came counts as the most it can cost
                    counts = used.get('input_tokens') or 0, used.get('output_tokens') or 0
                    seen['dollars'] += (counts[0] * given + counts[1] * got) / 1e6 - most
                    seen['tokens_in'] += counts[0]
                    seen['tokens_out'] += counts[1]
                    for k, v in dict(dollars=(counts[0] * given + counts[1] * got) / 1e6, tokens_in=counts[0], tokens_out=counts[1], cached=(used.get('input_tokens_details') or {}).get('cached_tokens') or 0).items():
                        mine[k] += v
                seen['calls'] += 1
                mine['calls'] += 1
                kept.write_text(json.dumps(seen))
    http.server.ThreadingHTTPServer(('127.0.0.1', port), Handler).serve_forever()


if __name__ == '__main__':
    serve(int(sys.argv[1]), float(sys.argv[2]), sys.argv[3])
