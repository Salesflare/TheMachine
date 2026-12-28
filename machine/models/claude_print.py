"""One-shot model turns on a Claude sign-in: Claude Code's own print mode (`claude -p`), the executable and sign-in
OpenClaw's Claude CLI route runs reviews and chats on.

`openclaw infer model run` never takes that route: on a Claude sign-in it looks for an Anthropic API key and fails
("No API key found for provider anthropic"), so Help, the bring-in, the bug check, mail cleanup, notes and
subscriptions all failed there, while reviews ran fine. A Gateway agent turn would work but carries OpenClaw's whole
agent prompt, its tools and workspace files: about 48,000 tokens for a short answer, and tools a one-shot turn must not
have.

So a turn here is Claude Code alone: no tools (`--tools ""`), no MCP servers, no skills or slash commands, no settings
files or CLAUDE.md, a one-line system prompt, nothing saved as a session, run in an empty folder. The prompt goes on
stdin. Claude Code's own sign-in is used the way OpenClaw uses it: the variables OpenClaw clears before it starts
Claude Code (an API key, a base URL, a token) are cleared here too. Its sign-in is never read, except a setup-token
sign-in in its user settings, handed on to it (env()); never to the AI's check, which signs in only as OpenClaw's
Gateway does.

`search` is the same turn with one tool, Claude Code's own web search, for one search (machine/signin_search.py).
`image` is the same turn with one photo in the message itself (stream-json on stdin, base64): still no tools, so Claude
Code opens no file; the photo is never written for it.
"""
from __future__ import annotations

import base64
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading
import time

import chat_model
from i18n import t
from machine import claude_plan, claude_signin

SYSTEM = 'Do what the message asks. Answer with the requested text only.'
# What OpenClaw's Claude CLI backend clears before it starts Claude Code, so its own sign-in answers (OpenClaw 2026.11)
CLEAR_ENV = ('ANTHROPIC_API_KEY', 'ANTHROPIC_API_KEY_OLD', 'ANTHROPIC_API_TOKEN', 'ANTHROPIC_AUTH_TOKEN', 'ANTHROPIC_BASE_URL',
             'ANTHROPIC_CUSTOM_HEADERS', 'ANTHROPIC_OAUTH_TOKEN', 'ANTHROPIC_UNIX_SOCKET', 'CLAUDE_CODE_API_KEY_FILE_DESCRIPTOR',
             'CLAUDE_CODE_ENTRYPOINT', 'CLAUDE_CODE_OAUTH_REFRESH_TOKEN', 'CLAUDE_CODE_OAUTH_TOKEN',
             'CLAUDE_CODE_OAUTH_TOKEN_FILE_DESCRIPTOR', 'CLAUDE_CODE_USE_BEDROCK', 'CLAUDE_CODE_USE_FOUNDRY',
             'CLAUDE_CODE_USE_VERTEX', 'MAX_THINKING_TOKENS')
# Nothing but the message: no system prompt of its own, MCP servers, commands, saved session or settings files
ALONE = ('--system-prompt', SYSTEM, '--strict-mcp-config', '--disable-slash-commands', '--no-session-persistence', '--setting-sources', '')
# A turn here is one message nobody asks anything after: not kept in Anthropic's prompt cache, where a plan would keep it
# for an hour at twice the price of reading it once (Claude Code's own setting; nothing of it could be read back, each turn is another text)
# And at most four tries more when Anthropic is busy, some ten seconds: its own ten take minutes, and in an outage whoever asked would only hear of it then
ONCE = {'DISABLE_PROMPT_CACHING': '1', 'CLAUDE_CODE_MAX_RETRIES': '4'}
# OpenClaw's thinking levels as Claude Code's effort
EFFORT = {'off': 'low', 'minimal': 'low', 'low': 'low', 'medium': 'medium', 'adaptive': 'medium', 'high': 'high',
          'xhigh': 'xhigh', 'max': 'max', 'ultra': 'max'}


class Failed(Exception):
    """Claude Code gave no answer: `str()` is its own message, or why there was none."""


class Limited(Failed):
    """The plan is at its limit, as Claude Code says it itself."""


LIMIT_REST = 900  # seconds, when the program doesn't say when the limit is over
_limit = {'until': 0.0, 'at': 0.0, 'guess': True}


def pause(config):
    """Why the Machine's own work on this plan waits at its limit, as chatgpt_plan.pause; None when it may go."""
    return {'window': 'limit', 'until': int(_limit['until']) + 1, 'limited': True, 'at': _limit['at'], 'guess': _limit['guess']} if _limit['until'] > time.time() and ref(config) else None


def ask_again():
    """The next turn asks, also before the limit's time is up: the owner pressed something."""
    _limit['until'] = 0.0


def refused(error):
    """Whether a failed turn was Claude Code saying its sign-in can't be used (claude_signin.said_signed_out). Then it is
    noted as the AI's check notes it (claude_signin.refused), so background work holds (background_pause's `signin`)
    once the check, asked again by the caller (model_check.ask_recheck), says so too, instead of each turn failing."""
    if not claude_signin.said_signed_out(str(error)):
        return False
    claude_signin.refused()
    return True


def ref(config, model=None):
    """The Claude model a turn on `model` (else the main model) runs on through Claude Code, or None when it doesn't
    take the Claude CLI route (chat_model.claude_code: `claude-cli/*`, or `anthropic/*` pinned to it)."""
    found = model or chat_model.main(config or {})[0]
    return found if found and chat_model.claude_code(config or {}, found) else None


def binary(config):
    """Claude Code: config.json's `claude`, else the one on PATH, else Anthropic's installer's place; None without it."""
    local = Path.home() / '.local' / 'bin' / 'claude'
    return (config or {}).get('claude') or shutil.which('claude') or (str(local) if local.exists() else None)


def env(hand_on=True):
    """The environment Claude Code runs in here: CLEAR_ENV cleared, as OpenClaw does. With `hand_on`, a setup-token
    sign-in the cloud's agent keeps as CLAUDE_CODE_OAUTH_TOKEN in Claude Code's user settings is handed on, since a turn
    here reads no settings file. Passed to Claude Code only, never logged. Without it (gateway: the AI's check), Claude
    Code signs in only as OpenClaw's Gateway starts it, with no settings files either: from its own credentials. The
    Gateway never gets the settings' token, and a check that had it said ok while every Gateway turn was "Not logged
    in" (2026-11-27)."""
    found = {k: v for k, v in os.environ.items() if k not in CLEAR_ENV}
    if not hand_on:
        return found
    try:
        settings = json.loads((Path.home() / '.claude' / 'settings.json').read_text())
    except (OSError, ValueError):
        return found
    token = (settings.get('env') or {}).get('CLAUDE_CODE_OAUTH_TOKEN') if isinstance(settings, dict) else None
    if isinstance(token, str) and token.strip():
        found['CLAUDE_CODE_OAUTH_TOKEN'] = token.strip()
    return found


def missing(line):
    """Whether this line of its output says that the plan doesn't have the model (404 in 2.1.358), not with how its data is kept (400), or that
    the owner's organization keeps it from them."""
    return bool(claude_plan.kept_from(line)) or line.get('type') == 'result' and bool(line.get('is_error')) and (line.get('api_error_type') == 'not_found_error' or claude_plan.refused(line.get('result')))


def _lines(text):
    for line in str(text or '').splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict):
            yield row


def run(config, text, model, thinking=None, timeout=90, call=None, gateway=False):
    """The reply's text for `text`, on the Claude model `model` (a `claude-cli/x` or `anthropic/x` ref), signed in as
    OpenClaw's Gateway is with `gateway` (env). Raises Failed, and subprocess.TimeoutExpired past `timeout` seconds."""
    result = _call(config, text, model, ['--output-format', 'stream-json', '--verbose', '--tools', ''], thinking, timeout, call, not gateway)
    rows = list(_lines(result.stdout))
    data = next((row for row in reversed(rows) if row.get('type') == 'result'), {})
    answer = data.get('result') if isinstance(data.get('result'), str) else ''
    if result.returncode == 0 and not data.get('is_error') and answer.strip():
        _limit['until'] = 0.0
        return answer.strip()
    if data.get('api_error') == 'usage_limit_reached':
        ends = [info.get('resetsAt') for row in rows if row.get('type') == 'rate_limit_event' and (info := row.get('rate_limit_info') or {}).get('status') == 'rejected']
        named = next((end for end in reversed(ends) if isinstance(end, (int, float)) and end > time.time()), None)
        _limit.update(at=time.time(), until=named or time.time() + LIMIT_REST, guess=not named)
        raise Limited(answer)
    lines = [line for line in str(getattr(result, 'stderr', '') or '').splitlines() if line.strip()]
    raise Failed((answer if data.get('is_error') else '') or ' '.join(lines[-3:]) or 'Claude Code gave an empty answer.')


def image(config, text, data, mime, model, timeout=90, call=None):
    """The reply's text for `text` about one photo (`data`: its bytes, `mime`: image/jpeg, png or webp), on the Claude
    model `model`, as run(): no tools, the photo inside the message. Raises Failed, and subprocess.TimeoutExpired past
    `timeout` seconds."""
    message = {'type': 'user', 'message': {'role': 'user', 'content': [
        {'type': 'image', 'source': {'type': 'base64', 'media_type': mime, 'data': base64.b64encode(data).decode()}},
        {'type': 'text', 'text': text}]}}
    result = _call(config, json.dumps(message) + '\n', model, ['--input-format', 'stream-json', '--output-format', 'stream-json', '--verbose',
                                                              '--tools', ''], None, timeout, call)
    answer, error = '', ''
    for line in str(result.stdout or '').splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict) and row.get('type') == 'result' and isinstance(row.get('result'), str):
            answer, error = ('', row['result']) if row.get('is_error') else (row['result'].strip(), '')
    if result.returncode == 0 and answer:
        return answer
    lines = [line for line in str(getattr(result, 'stderr', '') or '').splitlines() if line.strip()]
    raise Failed(error or ' '.join(lines[-3:]) or 'Claude Code gave an empty answer.')


def _call(config, text, model, how, thinking, timeout, call, hand_on=True):
    """Its whole answer; from the next model down when the plan doesn't have this one (claude_plan.there)."""
    began, left, name = time.monotonic(), timeout, claude_plan.there(config, model) or claude_plan.bare(model)
    while True:
        result = _once(config, text, name, how, thinking, left, call, hand_on)
        if not any(map(missing, _lines(result.stdout))):
            return result
        claude_plan.lacks(name)
        if not (other := claude_plan.there(config, name)):
            return result
        name, left = other, max(1, timeout - (time.monotonic() - began))


def _once(config, text, name, how, thinking, timeout, call, hand_on):
    claude = binary(config)
    if not claude:
        raise Failed(t('Claude Code is not installed.'))
    args = [str(claude), '-p', '--model', name, *how, *ALONE]
    if EFFORT.get(thinking):
        args += ['--effort', EFFORT[thinking]]
    with tempfile.TemporaryDirectory(prefix='claude-turn-') as folder:
        try:
            return (call or subprocess.run)(args, input=text, capture_output=True, text=True, timeout=timeout, env={**env(hand_on), **({} if 'WebSearch' in how else ONCE)}, cwd=folder)
        except OSError:
            raise Failed(t('Claude Code could not be started.')) from None


class HasTools(Failed):
    """Claude Code said it has tools in a turn that must have none: stopped, and its answer not used."""


def without_tools(config, text, model, timeout=90, start=None):
    """run(), for text that may try to talk the model into something. The command line leaves it no tools and no
    MCP servers (--tools '' and --strict-mcp-config without a config), nor settings or hooks. A second lock: its init line, before it
    asks the model, has to say so too, or it is stopped. Raises HasTools, Failed and
    subprocess.TimeoutExpired."""
    claude = binary(config)
    if not claude:
        raise Failed(t('Claude Code is not installed.'))
    args = [str(claude), '-p', '--model', claude_plan.there(config, model) or claude_plan.bare(model), '--output-format', 'stream-json', '--verbose', '--tools', '', *ALONE]
    with tempfile.TemporaryDirectory(prefix='claude-turn-') as folder:
        try:
            proc = (start or subprocess.Popen)(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, env={**env(), **ONCE}, cwd=folder)
        except OSError:
            raise Failed(t('Claude Code could not be started.')) from None
        late, timer = threading.Event(), None
        try:
            timer = threading.Timer(timeout, lambda: (late.set(), proc.kill()))
            timer.start()
            threading.Thread(target=_say, args=(proc.stdin, text), daemon=True).start()
            clear, answer, error = False, '', ''
            for line in proc.stdout:
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(row, dict):
                    continue
                if row.get('type') == 'system' and row.get('subtype') == 'init':
                    if row.get('tools') != [] or row.get('mcp_servers') != []:
                        raise HasTools('tools')
                    clear = True
                elif not clear and row.get('type') in ('assistant', 'result'):
                    raise HasTools('unsaid')  # it never said: no proof
                elif row.get('type') == 'result' and isinstance(row.get('result'), str):
                    answer, error = ('', row['result']) if row.get('is_error') else (row['result'].strip(), '')
            proc.wait()
        finally:
            if timer:
                timer.cancel()
            if proc.poll() is None:
                proc.kill()
                proc.wait()
            proc.stdout.close()
        if late.is_set():
            raise subprocess.TimeoutExpired(args[:1], timeout)
    if not answer:
        raise Failed(error or 'Claude Code gave an empty answer.')
    return answer


def _say(pipe, text):
    try:
        pipe.write(text)
        pipe.close()
    except (OSError, ValueError):
        pass  # it ended first


def search(config, text, model, timeout=90, call=None):
    """(the reply's text, {address: title} of what the search returned) of a turn whose only tool is Claude Code's web
    search, used once (two model turns: the search, then the answer). Raises Failed when it didn't search or gave no
    answer, and subprocess.TimeoutExpired past `timeout` seconds."""
    result = _call(config, text, model, ['--output-format', 'stream-json', '--verbose', '--tools', 'WebSearch', '--allowedTools', 'WebSearch',
                                         '--max-turns', '2'], None, timeout, call)
    answer, links, searched = '', {}, 0
    for line in str(result.stdout or '').splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        row = row if isinstance(row, dict) else {}
        found = row.get('tool_use_result')
        if isinstance(found, dict) and isinstance(found.get('results'), list):
            searched += 1
            for part in found['results']:
                for hit in part.get('content') or () if isinstance(part, dict) and isinstance(part.get('content'), list) else ():
                    if isinstance(hit, dict) and isinstance(hit.get('url'), str):
                        links[hit['url']] = str(hit.get('title') or '')
        if row.get('type') == 'result' and not row.get('is_error') and isinstance(row.get('result'), str):
            answer = row['result'].strip()
    if result.returncode != 0 or not answer or not searched:
        raise Failed('Claude Code gave no search results.')
    return answer, links
