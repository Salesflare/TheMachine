"""test_plan_failures.py for a Claude plan: the whole app, our engine's Claude side, and Anthropic's own `claude` program with a
made-up API and sign-in. It needs that program: CLAUDE_PROGRAM=/path/to/claude, HOME somewhere empty and no network
(docs/development.md, "Trying a new version of the Claude program"). KINDS, FAULTS and REPEAT as there."""
import http.server
import json
import os
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_plan_failures as plan  # noqa: E402
from machine import claude_signin  # noqa: E402
from machine.engine import claude_program, route  # noqa: E402
from machine.models import claude_print  # noqa: E402
from model_fallback import PROMPT  # noqa: E402

REAL = os.environ.get('CLAUDE_PROGRAM')
FAULTS = ('limit 5h', 'limit week', 'limit before', 'ended', 'ended before', 'busy', 'restart')
# Not good yet, so only by name (FAULTS='down,model gone'): 'down', the API away for three hours, after which a profile, Find my skills
# and a routine have given up and a review has a failed row for every five minutes; 'model gone', where nothing goes to another model


def limit(claim, reset):
    """What Anthropic's API says at a plan's limit, as the program reads it (seen in its own 2.1.358)."""
    ends = {'five_hour': '5h', 'seven_day': '7d'}
    return {'anthropic-ratelimit-unified-status': 'rejected', 'anthropic-ratelimit-unified-reset': str(int(reset)), 'anthropic-ratelimit-unified-representative-claim': claim,
            **{f'anthropic-ratelimit-unified-{short}-{k}': v for name, short in ends.items()
               for k, v in (('status', 'rejected' if name == claim else 'allowed'), ('reset', str(int(reset))), ('utilization', '1.0' if name == claim else '0.5'))}}


class Anthropic:
    """`wrong(n)`: (status, type, words, headers) for the n-th question, or None. `live`: whether the sign-in is good."""

    def __init__(self, bench):
        self.bench, self.wrong, self.asked, self.live, self.slow, self.fail, self.lock, fake = bench, lambda n: None, [], True, 0, {}, threading.Lock(), self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def do_HEAD(self):
                self.send_response(200)
                self.end_headers()

            def do_GET(self):
                self.send_error(404)

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers.get('Content-Length') or 0)) or '{}')
                if not self.path.split('?')[0].endswith('/v1/messages'):
                    return self.send_error(404)
                body = {'model': body['model'], 'tools': body.get('tools') or [], 'input': items(body['messages'])}
                with fake.lock:
                    fake.asked.append(body)
                    n = len(fake.asked)
                wrong = fake.wrong(n) or (None if fake.live else (401, 'authentication_error', 'OAuth token has expired. Please obtain a new token or refresh your existing token.', {}))
                if wrong:
                    raw = json.dumps({'type': 'error', 'error': {'type': wrong[1], 'message': wrong[2]}}).encode()
                    self.send_response(wrong[0])
                    for name, value in {**wrong[3], 'Content-Type': 'application/json', 'Content-Length': str(len(raw))}.items():
                        self.send_header(name, value)
                    self.end_headers()
                    return self.wfile.write(raw)
                time.sleep(fake.slow)
                self.send_response(200)
                self.send_header('Content-Type', 'text/event-stream')
                self.end_headers()
                said = fake.bench.said(body)
                self.say('message_start', message={'id': f'msg_{n}', 'type': 'message', 'role': 'assistant', 'model': body['model'], 'content': [], 'stop_reason': None, 'stop_sequence': None,
                                                   'usage': {'input_tokens': 100, 'output_tokens': 1}})
                for at, item in enumerate(said):
                    text = item['type'] == 'message'
                    self.say('content_block_start', index=at, content_block={'type': 'text', 'text': ''} if text else
                             {'type': 'tool_use', 'id': f'toolu_{n}_{at}', 'name': claude_program.PREFIX + item['name'], 'input': {}})
                    self.say('content_block_delta', index=at, delta={'type': 'text_delta', 'text': item['content'][0]['text']} if text else {'type': 'input_json_delta', 'partial_json': item['arguments']})
                    self.say('content_block_stop', index=at)
                self.say('message_delta', delta={'stop_reason': 'tool_use' if any(i['type'] != 'message' for i in said) else 'end_turn', 'stop_sequence': None}, usage={'output_tokens': 5})
                self.say('message_stop')

            def say(self, kind, **more):
                self.wfile.write(f'event: {kind}\ndata: {json.dumps({"type": kind, **more})}\n\n'.encode())
                self.wfile.flush()

        class Server(http.server.ThreadingHTTPServer):
            daemon_threads = True

            def handle_error(self, *_):
                pass
        self.server = Server(('127.0.0.1', 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self):
        self.server.shutdown()
        self.server.server_close()


def items(messages):
    """As the made-up model of test_plan_failures reads them."""
    out = []
    for message in messages:
        for block in [{'type': 'text', 'text': message['content']}] if isinstance(message['content'], str) else message['content']:
            if block['type'] == 'tool_use':
                out.append({'type': 'function_call', 'call_id': block['id'], 'name': block['name'].removeprefix(claude_program.PREFIX), 'arguments': json.dumps(block['input'])})
            elif block['type'] == 'tool_result':
                given = block['content']
                out.append({'type': 'function_call_output', 'call_id': block['tool_use_id'], 'output': given if isinstance(given, str) else ''.join(b.get('text', '') for b in given)})
            elif block['type'] == 'text':
                out.append({'type': 'message', 'role': message['role'], 'content': [{'type': 'input_text', 'text': block['text']}]})
    return out


class Bench(plan.Bench):
    PRIMARY, server, LONG = 'claude-cli/claude-opus-5-5', Anthropic, 5

    def reach(self):
        home, test = self.folder / 'home', self.test
        (home / '.claude').mkdir(parents=True)
        (home / '.claude/settings.json').write_text(json.dumps({'env': {'CLAUDE_CODE_OAUTH_TOKEN': 'made-up-sign-in'}}))
        test.enterContext(mock.patch.dict(os.environ, HOME=str(home)))
        os.environ.pop('CLAUDE_CONFIG_DIR', None)
        found = self.folder / 'claude'  # the program as it is, at the made-up address also where the app clears that
        found.write_text(f'#!/bin/sh\nexport ANTHROPIC_BASE_URL=http://127.0.0.1:{self.openai.server.server_port} CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1\nexec "{REAL}" "$@"\n')
        found.chmod(0o755)
        test.enterContext(mock.patch.dict(route.CHECKED, claude='in this test'))
        claude_signin.reset()
        test.addCleanup(claude_signin.reset)

    def more(self):
        if not self.included:  # else the AI's own check, which is stepped here too, looks whether that one could stand in
            path = self.folder / 'openclaw.json'
            path.write_text(json.dumps({**json.loads(path.read_text()), 'models': {}}))
        return {'claude': str(self.folder / 'claude')}

    def sign_in(self):
        self.openai.live = True
        self.signed = getattr(self, 'signed', 0) + 1
        ends = self.folder / 'home/.claude' / claude_signin.TOKEN_ENDS
        ends.write_text(json.dumps({'expires_at': '2028-01-01T00:00:00Z', 'plan': 'max'}))
        os.utime(ends, (time.time() + self.signed, time.time() + self.signed))

    def start(self):
        if self.app is not None:
            claude_program.of(self.config).close()
            claude_program._hosts.clear()
            claude_signin.reset()
        claude_print._limit.update(at=0.0, until=0.0)
        super().start()

    def step(self):
        super().step()
        self.app.model_check_kick()


@unittest.skipUnless(REAL, "Anthropic's own program: CLAUDE_PROGRAM")
class Works(plan.Works):
    BENCH = Bench


@unittest.skipUnless(REAL, "Anthropic's own program: CLAUDE_PROGRAM")
class Failures(plan.Failures):
    BENCH, ALL, NAMED = Bench, FAULTS, True

    @staticmethod
    def of_the_work(asked):
        return [body for body in asked if PROMPT not in json.dumps(body['input'])]  # the AI's own check looks now and then whether it is over sooner

    def fault(self, bench, fault, hit, first, hours):
        fake, self.began = bench.openai, None
        if fault.startswith('limit'):
            reset = time.time() + hours * 3600 + 900  # after what the test waits for
            fake.wrong = lambda n: (429, 'rate_limit_error', "This request would exceed your account's rate limit. Please try again later.",
                                    limit('five_hour' if fault == 'limit 5h' else 'seven_day', reset)) if hit(n) else None
        elif fault == 'ended before':
            fake.live = False
        elif fault == 'ended':
            fake.wrong = lambda n: setattr(fake, 'live', False) if n - first == self.at else None
        elif fault == 'busy':
            fake.wrong = lambda n: (529, 'overloaded_error', 'Overloaded', {}) if n - first == self.at else None
        elif fault == 'down':
            fake.wrong = lambda n: (529, 'overloaded_error', 'Overloaded', {}) if hit(n) and (self.began is None or bench.clock.ahead < self.began + 3 * 3600) else None
        elif fault == 'model gone':
            fake.wrong = lambda n: (404, 'not_found_error', 'model: claude-opus-5-5', {}) if hit(n) else None


if __name__ == '__main__':
    unittest.main()
