"""What a shell command does, read from its words, as openclaw-plugin/review-recovery.ts and outbound-urls.ts read it:
whether it sends a message to someone, writes to a protected folder, only reads GitHub or git, and which addresses it
reaches. It catches ordinary mistakes; it is no sandbox. Python and every other program stay available."""
from __future__ import annotations

import posixpath

from machine.engine.tools import js
from machine.engine.tools.js import js as pattern

TOOLS = frozenset(('exec', 'bash', 'shell', 'shell_command', 'exec_command', 'local_shell'))

_TOKENS = pattern(r'''(?:"(?:\\.|[^"\\])*"|'[^']*'|\\.|[^\s;&|<>])+|&&|\|\||[;&|<>]+''')
_BREAK = pattern(r'^[;&|]+$')
_QUOTES = pattern(r'''^(['"])(.*)\1$''')


def command(params):
    given = params.get('command') if params.get('command') is not None else params.get('cmd')
    if isinstance(given, list):
        return ' '.join('' if v is None else js.text(v) for v in given)
    return '' if given is None else js.text(given)


def stages(text):
    """The words of each command in a line."""
    out = [[]]
    for token in _TOKENS.findall(text):
        if _BREAK.search(token):
            out.append([])
        else:
            out[-1].append(_QUOTES.sub(lambda m: m[2], token, count=1))
    return [stage for stage in out if stage]


# --- a message to someone ----------------------------------------------------------------------------------------------

MESSAGE_READS = frozenset(('read', 'search', 'reactions', 'list-pins', 'permissions', 'channel-info', 'channel-list',
                           'member-info', 'role-info', 'emoji-list', 'sticker-search', 'event-list', 'thread-list'))
_SENDING_PROGRAMS = pattern(r'^(?:linkedin[-_]inbox|x[-_]inbox)(?:\.py)?$')
_LINKEDIN = pattern(r'^linkedin[-_]inbox(?:\.py)?$')
_SENDERS = pattern(r'^(?:gog|wacli|signal-cli|openclaw)$')
_GOG_SENDS = pattern(r'^(?:send|reply|forward)$|\.send$')
# Programs that run the command after them, with the options of theirs that take a value
RUNS_NEXT = {
    'env': ('-u', '--unset', '-C', '--chdir'), 'sudo': ('-u', '-g', '-C', '-D'), 'nohup': (), 'exec': ('-a',),
    'command': (), 'nice': ('-n', '--adjustment'), 'time': ('-f', '--format', '-o', '--output'), 'setsid': (),
    'stdbuf': ('-i', '-o', '-e'), 'doas': ('-u',), 'ionice': ('-c', '-n'), 'timeout': ('-s', '--signal', '-k', '--kill-after'),
    'xargs': ('-I', '-n', '-P', '-L', '-d', '-E', '-s', '-a', '--max-args', '--max-procs', '--delimiter', '--arg-file'),
}
_SHELLS = pattern(r'^(?:ba|z|da|k|fi)?sh$')
_SHELL_SCRIPT = pattern(r'^-[a-zA-Z]*c[a-zA-Z]*$')
_CODE = pattern(r'^(?:python[\d.]*|node|nodejs)$')
_INLINE = pattern(r'^(?:-c|-e|-p|--eval|--print)$')
_ASSIGNED = pattern(r'^\w+=')
_LEADS = pattern(r'^(?:[{(!]*|then|do|else|elif|if|while|until|time)$')
_INNER = pattern(r'\$\(((?:[^()]|\([^()]*\))*)\)|`([^`]*)`')
_WORDS = pattern(r'''[^\s'"`,()[\]{};=+]+''')
_OPENS, _CLOSES, _MARKS = pattern(r'^(?:\$\(|[({`])+'), pattern(r'[)}`]+$'), pattern(r'''['"\\]''')
_FOLDERS = pattern(r'^.*\/')
DEPTH = 4  # a shell inside a shell inside …: deeper than this is read as sending


def _bare(token):
    return _MARKS.sub('', _CLOSES.sub('', _OPENS.sub('', token, count=1), count=1))


def _program(token):
    return _FOLDERS.sub('', _bare(token), count=1)


def _lines(text):
    """The text with a line end outside quotes as ; which ends a command as it does."""
    out, quoted, at = [], '', 0
    while at < len(text):
        c = text[at]
        if c == '\\' and quoted != "'":
            out.append(text[at:at + 2])
            at += 2
            continue
        if quoted:
            quoted = '' if c == quoted else quoted
        elif c in '"\'':
            quoted = c
        out.append(';' if c == '\n' and not quoted else c)
        at += 1
    return ''.join(out)


def _text_sends(text, depth):
    if depth > DEPTH:
        return True
    inner = [m[1] if m[1] is not None else m[2] for m in _INNER.finditer(text)]
    return any(_text_sends(script, depth + 1) for script in inner) or any(_stage_sends(s, depth) for s in stages(_lines(text)))


def _code_sends(code, depth):
    words = _WORDS.findall(code)
    return any(_stage_sends(words[i:], depth + 1) for i, word in enumerate(words)
               if _SENDERS.search(_program(word)) or _SENDING_PROGRAMS.search(_program(word)))


def _next(found, start=0):
    return found[start] if start < len(found) else ''


def _stage_sends(stage, depth=0):
    if depth > DEPTH:
        return True
    at = 0
    while True:
        while at < len(stage) and (_ASSIGNED.search(_bare(stage[at])) or _LEADS.search(_bare(stage[at])) and '$' not in stage[at]):
            at += 1
        name = _program(_next(stage, at))
        if name == 'eval':
            return _text_sends(' '.join(stage[at + 1:]), depth + 1)
        if name not in RUNS_NEXT:
            break
        at += 1
        while at < len(stage) and (stage[at].startswith('-') or _ASSIGNED.search(stage[at])):
            if name == 'env' and stage[at] in ('-S', '--split-string'):
                return _text_sends(' '.join(stage[at + 1:]), depth + 1)
            at += 2 if stage[at] in RUNS_NEXT[name] else 1
        if name == 'timeout':
            at += 1  # its duration
    program, rest = _program(_next(stage, at)), stage[at + 1:]
    if _SHELLS.search(program):
        flag = next((i for i, t in enumerate(rest) if _SHELL_SCRIPT.search(t)), None)
        return flag is not None and _text_sends(_next(rest, flag + 1), depth + 1)
    if _CODE.search(program):
        inline = next((i for i, t in enumerate(rest) if _INLINE.search(t)), None)
        if inline is not None:
            return _code_sends(_next(rest, inline + 1), depth)
        script = next((i for i, t in enumerate(rest) if not t.startswith('-')), None)
        program, rest = ('', rest) if script is None else (_program(rest[script]), rest[script + 1:])
    words = [_bare(t) for t in rest if not t.startswith('-')]
    if program == 'gog':
        return any(_GOG_SENDS.search(w) for w in words[:6])
    if _LINKEDIN.search(program):
        return 'send' in words or 'invite' in words
    if _SENDING_PROGRAMS.search(program) or program in ('wacli', 'signal-cli'):
        return 'send' in words
    if program == 'openclaw' and 'message' in words[:2]:
        return (_next(words, words.index('message') + 1) or 'read') not in MESSAGE_READS
    return False


def sends(tool, params):
    """Whether this step sends a message to someone through the owner's accounts."""
    if tool == 'message':
        return js.text(params['action'] if js.true(params.get('action')) else 'send') not in MESSAGE_READS
    if tool not in TOOLS:
        return False
    given = next((v for v in (params.get('command'), params.get('cmd')) if v is not None), None)
    if given is None and isinstance(params.get('action'), dict):
        given = params['action'].get('command')
    if isinstance(given, list):
        return _stage_sends([js.text(v) for v in given])
    return _text_sends(command(params), 0)


# --- where a command writes --------------------------------------------------------------------------------------------

_REDIRECT = pattern(r'^(?:\d*)>>?$')
_OUTPUT = pattern(r'^(?:--output(?:-file)?|--dump-header|--out)=')


def written(stage):
    """The files a command's own words say it writes."""
    paths = []
    for i, t in enumerate(stage):
        if _REDIRECT.search(t) or t in ('-o', '--output', '--output-file', '--dump-header', '-D', '--out'):
            paths.append(_next(stage, i + 1))
        if _OUTPUT.search(t):
            paths.append(t[t.index('=') + 1:])
    at = next((i for i, t in enumerate(stage) if t in ('sort', 'uniq', 'tee', 'cp', 'mv', 'install')), None)
    if at is not None:
        args = [t for t in stage[at + 1:] if not t.startswith('-')]
        if stage[at] in ('cp', 'mv', 'install'):
            paths += args[-1:]
        elif stage[at] == 'uniq':
            paths += args[1:2]
        elif stage[at] == 'tee':
            paths += args
    return [p for p in paths if p]


# --- a routine's one gh or git command that only reads -------------------------------------------------------------------

_SUBSTITUTES = pattern(r'[`\n]|\$\(')
_WRITES_OUT = pattern(r'^--output\b|^--web$|^-w$')
_ANGLE = pattern(r'^[<>]+$')
_GH_READS = pattern(r'^(?:pr (?:list|view|diff|checks|status)|issue (?:list|view|status)|release (?:list|view)|run (?:list|view)|repo view|search \S+|api)$')
GIT_READS = frozenset(('log', 'show', 'diff', 'status', 'shortlog', 'rev-parse', 'describe', 'ls-remote'))
GIT_NEVER = ('--upload-pack', '--receive-pack', '--exec', '--exec-path', '--ext-diff', '--textconv', '--output',
             '--config', '--config-env', '--git-dir', '--work-tree', '--namespace', '--open-files-in-pager')
_LONG = pattern(r'^--[^-]')
_UPLOAD_PACK = pattern(r'^-[^-]*u')
_GIT_RUNS = pattern(r'::|core\.sshCommand|core\.pager|GIT_SSH', 'i')
_FIELDS = pattern(r'^(?:-f|-F|--field|--raw-field|--input)(?:=|$)')
_FIELD_SHORT = pattern(r'^-[fF].')
_METHOD, _METHOD_SHORT = pattern(r'^(?:-X|--method)(?:=(.*))?$'), pattern(r'^-X(.+)$')
_GRAPHQL = pattern(r'^graphql$', 'i')


def _git_runs_program(sub, raw):
    arg = _MARKS.sub('', raw)
    name = arg.split('=')[0]
    return bool(_LONG.search(name) and any(never.startswith(name) for never in GIT_NEVER)
                or sub == 'ls-remote' and _UPLOAD_PACK.search(arg) or _GIT_RUNS.search(arg))


def reads_only(params):
    """One gh or git command that only reads: no pipes, redirects, chaining or substitution, and for gh api only GET."""
    text = command(params)
    found = [] if _SUBSTITUTES.search(text) else stages(text)
    if len(found) != 1:
        return False
    tool, *args = found[0]
    if any(_ANGLE.search(a) or _WRITES_OUT.search(a) for a in args):
        return False
    if tool == 'git':
        rest = args[2:] if args[:1] == ['-C'] else args
        return bool(rest) and rest[0] in GIT_READS and not any(_git_runs_program(rest[0], a) for a in rest[1:])
    verb = 'api' if args[:1] == ['api'] else ' '.join(args[:2])
    if tool != 'gh' or not _GH_READS.search(verb):
        return False
    if verb != 'api':
        return True
    for i, arg in enumerate(args[1:], 1):
        if _FIELDS.search(arg) or _FIELD_SHORT.search(arg):
            return False
        method = _METHOD.search(arg) or _METHOD_SHORT.search(arg)
        if method and (method[1] if method[1] is not None else _next(args, i + 1)).upper() != 'GET':
            return False
    return not any(_GRAPHQL.search(a) for a in args[1:])


# --- the addresses a command reaches -----------------------------------------------------------------------------------

LOCAL_HOST = pattern(r'^(?:localhost|.*\.localhost|127(?:\.\d{1,3}){3}|\[?::1\]?|0\.0\.0\.0)$', 'i')
_HTTP = pattern(r'^(?:curl|wget2?|https?|xh|xhs|curlie)$')
_HTTPIE = pattern(r'^(?:https?|xhs?)$')
_SOCKETS = pattern(r'^(?:nc|ncat|netcat|socat|telnet)$')
_INTERPRETERS = pattern(r'^(?:python[\d.]*|node|nodejs|deno|bun|ruby|perl|php)$')
_SENDS_SHORT = pattern(r'^-[a-zA-Z]*[dFTHAebuKxXU]')
_SENDS_LONG = pattern(r'^--(?:data|form|upload|header|user-agent|referer|cookie|load-cookies|user|password|json|request|method|post|body|config|proxy|socks|preproxy|resolve|connect-to|url-query|variable|input-file|execute|raw|multipart|auth)')
_SCHEME = pattern(r'^[a-z][a-z0-9+.-]*:\/\/', 'i')
_SITE = pattern(r'^[\w.-]+\.[a-z]{2,}(?::\d+)?(?:[/?#]|$)', 'i')
_LOCAL_WORD, _MADE, _MORE = pattern(r'^localhost\b'), pattern(r'^[$`]'), pattern(r'[=:@]')
_BUILT = pattern(r'''[a-z][a-z0-9+.-]*:\/\/(?=["'`{\s$]|$)''', 'i')
_AFTER = pattern(r'''^(?:[{$%]|["'`]\s*(?:[+%.]|,\s*\w+\s*=(?!=)))''')
_INLINE_CODE = pattern(r'^-[a-zA-Z]*[ceEr]$')
_SOCKET_KIND, _PORT = pattern(r'^(?:tcp|udp|ssl|openssl|tcp4|tcp6)[^:]*:', 'i'), pattern(r':\d+$')
_LETTER, _NUMBERS = pattern(r'[a-z]', 'i'), pattern(r'^\d{1,3}(?:\.\d{1,3}){3}$')
_VARIABLE = pattern(r'[$`]')


class Reach:
    """urls: the addresses a command names; sends: those it hands more to than the address; refuse: one of them can't be
    read from the command (a variable, an address the code builds, a raw connection off this computer)."""

    def __init__(self, params):
        self.urls, self.sends, self.refuse = [], [], False
        text = command(params)
        for stage in stages(text):
            programs = [_FOLDERS.sub('', t, count=1) for t in stage]
            code = next((i for i, p in enumerate(programs) if _INTERPRETERS.search(p)), None)
            for at, program in enumerate(programs):
                if _HTTP.search(program):
                    self.request(program, stage[at + 1:])
                elif _SOCKETS.search(program):
                    self.refuse = self.refuse or any(map(self.outside, (a for a in stage[at + 1:] if not a.startswith('-'))))
                elif at == code and ('<<' in text or any(_INLINE_CODE.search(a) or a == '-' for a in stage[at + 1:])):
                    self.code(js.unescaped(text))

    def request(self, program, rest):
        named = [a for a in rest if not a.startswith('-') and (_SCHEME.search(a) or _SITE.search(a) or _LOCAL_WORD.search(a) or _MADE.search(a))]
        for token in named:
            url = None if _VARIABLE.search(token) else js.url(token if _SCHEME.search(token) else 'https://' + token)
            if url:
                self.urls.append(url.href)
            else:
                self.refuse = True
        if any(_SENDS_SHORT.search(a) or _SENDS_LONG.search(a) for a in rest) or (
                _HTTPIE.search(program) and any(not a.startswith('-') and a not in named and _MORE.search(a) for a in rest)):
            self.sends += self.urls[max(0, len(self.urls) - len(named)):]

    @staticmethod
    def outside(arg):
        host = _PORT.sub('', _SOCKET_KIND.sub('', arg, count=1), count=1)
        return bool(_VARIABLE.search(host) or not LOCAL_HOST.search(host) and (_LETTER.search(host) and '.' in host or _NUMBERS.search(host)))

    def code(self, code):
        self.refuse = self.refuse or bool(_BUILT.search(code))
        for found in js.URL_IN_TEXT.finditer(code):
            url = js.url(js.TRAILING.sub('', found[0], count=1))
            if url:
                if _AFTER.search(code[found.end():]):
                    self.sends.append(url.href)
                self.urls.append(url.href)


def resolved(folder, path, home):
    """path.resolve(folder, path), with ~ as the home folder."""
    if path == '~' or path.startswith('~/'):
        path = home + path[1:]
    return '/' + posixpath.normpath(posixpath.join(folder, path)).lstrip('/')
