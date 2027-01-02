"""Calls with the evals' key, and what they cost (the runners in this folder)."""
import collections
import json
import os
import time
import urllib.error
import urllib.request

SMALL, MAIN = 'gpt-6-luna', 'gpt-6.1-terra'
PRICE = {SMALL: (0.10, 0.50), MAIN: (1.00, 5.00)}  # dollars per million tokens, in and out, list price


class Asked:
    """Calls with the test key, and what they cost; stops before it would pass the most it may spend."""

    def __init__(self, most, free=False):
        self.most, self.free, self.cost, self.calls, self.tokens, self.seconds = most, free, 0.0, 0, collections.Counter(), 0.0

    def __call__(self, text, model=SMALL, effort='low', used=None):
        price = PRICE[model]
        if self.cost + (len(text) / 3.5 * price[0] + 3000 * price[1]) / 1e6 > self.most:
            raise SystemExit(f'stopped: the next call could pass ${self.most}')
        self.calls += 1
        if self.free:
            self.tokens[model, 'in'] += len(text) // 4
            return '{"things": [], "same": []}'
        body = {'model': model, 'input': text, 'reasoning': {'effort': effort}, 'max_output_tokens': 12000}
        began = time.monotonic()
        for attempt in range(6):
            try:
                request = urllib.request.Request(os.environ['OPENAI_BASE_URL'] + '/responses', json.dumps(body).encode(),
                                                 {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
                with urllib.request.urlopen(request, timeout=240) as r:
                    reply = json.load(r)
                break
            except (urllib.error.URLError, OSError, ValueError):
                if attempt == 5:
                    raise
                time.sleep(2 ** attempt)
        self.seconds += time.monotonic() - began
        said = reply.get('usage') or {}
        tokens = said.get('input_tokens', 0), said.get('output_tokens', 0)
        self.tokens[model, 'in'] += tokens[0]
        self.tokens[model, 'out'] += tokens[1]
        self.cost += sum(t * p for t, p in zip(tokens, price)) / 1e6
        if used is not None:
            used.append({'model': model, 'input': tokens[0], 'output': tokens[1]})
        return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
