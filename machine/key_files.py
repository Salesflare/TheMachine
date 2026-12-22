"""Files that hold sign-in keys and that no AI run reads (`block_key_files`, off by default): OpenClaw's config, Codex's
sign-in and AWS's credentials, with their backup copies. The list and the words are in openclaw-plugin/key-files.json.
This is the plugin's check (openclaw-plugin/key-files.ts) for The Machine's own code: tests/key_files_cases.json goes
through both.

`refused(tool, params, workspace, config)` is all a caller needs: '' when the call may run, else what the model reads.
A file tool names the file it opens, so there the check holds. A shell command is only read from its text: it stops a run
that opens the file by itself or because a message told it to, not one that hides the name."""
import json
import os
import re
import threading
from pathlib import Path
from urllib.parse import unquote

LAYER = 0  # the list and the check, nothing of the app's (a leaf)

RULES = json.loads((Path(__file__).resolve().parent.parent / 'openclaw-plugin/key-files.json').read_text(encoding='utf-8'))
REFUSAL = RULES['refusal']
SHELL_TOOLS = frozenset(('exec', 'bash', 'shell', 'shell_command', 'exec_command', 'local_shell'))
WAIT = 1.5  # seconds: a network drive that hangs, whose names were checked already
DEPTH, MANY = 5, 400

_TOKENS = re.compile(r'''(?:"(?:\\.|[^"\\])*"|'[^']*'|\\.|[^\s;&|<>])+|&&|\|\||[;&|<>]+''')
_INNER = re.compile(r'\$\(((?:[^()]|\([^()]*\))*)\)|`([^`]*)`')
_HEREDOC = re.compile(r'''<<-?[ \t]*(['"]?)(\w+)\1([^\n]*)\n([\s\S]*?)\n[ \t]*\2(?=\s|\)|\Z)''')
_VARIABLE = re.compile(r'\$(?:(\w+)|\{(\w+)(?::?[-=][^}]*)?\})')
_OPENS = re.compile(r'^(?:\$\(|[(`!{])+')
_GIVEN = re.compile(r'(\w+)=([\s\S]*)\Z')
_WORDS = re.compile(r'''[\s'"`,;()\[\]{}<>|=]+''')


def on(config):
    return (config or {}).get('block_key_files') is True


def _at(folder, path):
    home = os.path.expanduser('~')
    path = re.sub(r'^~(?:' + re.escape(os.path.basename(home)) + r')?(?=/|\Z)', lambda _: home, path)
    return '/' + os.path.normpath(os.path.join(folder, path)).lstrip('/')


def files(config=None):
    """The files themselves, as this Machine has them."""
    found = []
    for file in RULES['files']:
        name = re.match(r'\$(\w+)', file)
        value = os.environ.get(name[1], '').strip() if name else ''
        if not name or value:
            found.append(value + file[name.end():] if name else file)
    config = config or {}
    if config.get('openclaw_config'):
        found.append(str(config['openclaw_config']))
    if config.get('openclaw_state'):
        found.append(os.path.dirname(os.path.dirname(str(config['openclaw_state']))) + '/openclaw.json')
    return list(dict.fromkeys(_at('/', file) for file in found))


def _copy(name, key):
    """auth.json itself, or a copy next to it: auth.json.bak, auth.json~, openclaw.json.last-good, .auth.json.swp"""
    return name == key or name.startswith(key) and not re.match('[A-Za-z0-9]', name[len(key)]) or name == f'.{key}.swp'


def _named(path, keys):
    folder, name = os.path.split(path)
    return any(folder == os.path.dirname(key) and _copy(name, os.path.basename(key)) for key in keys)


def _folders(keys):
    home = os.path.expanduser('~') + '/'
    return [d for d in map(os.path.dirname, keys) if not home.startswith(d.rstrip('/') + '/')]


def _with_copies(keys):
    found = dict.fromkeys(keys)
    for folder in dict.fromkeys(map(os.path.dirname, keys)):
        try:
            found.update(dict.fromkeys(f'{folder}/{n}' for n in os.listdir(folder) if _named(f'{folder}/{n}', keys)))
        except OSError:
            pass
    return list(found)


def _real(path):
    try:
        return os.path.realpath(path, strict=True)
    except (OSError, ValueError):
        return ''


def _second_name(path):
    try:
        found = os.stat(path)
    except (OSError, ValueError):
        return None
    return (found.st_dev, found.st_ino) if os.path.isfile(path) and found.st_nlink > 1 else None


def _ends_there(reads, keys):
    paths = [(real, whole) for path, whole in dict(reads[:MANY]).items() if (real := _real(path))]
    if not paths:
        return False
    ends = [real for real in map(_real, _with_copies(keys)) if real]
    real_keys = [f'{folder}/{os.path.basename(key)}' for key in keys if (folder := _real(os.path.dirname(key)))]
    whole_folders = _folders(real_keys)
    if any(path in ends or _named(path, real_keys) or whole and path in whole_folders for path, whole in paths):
        return True
    linked = {one for one in map(_second_name, ends) if one}
    return bool(linked) and any(_second_name(path) in linked for path, _ in paths)


def _any_key(reads, keys):
    """Whether one of these is a key file: by its name, by where a link ends, or as a second (hard) link to it."""
    whole_folders = _folders(keys)
    if any(_named(path, keys) or whole and path in whole_folders for path, whole in reads):
        return True
    said = []
    look = threading.Thread(target=lambda: said.append(_ends_there(reads, keys)), name='key-files', daemon=True)
    look.start()
    look.join(WAIT)
    return bool(said and said[0])


# --- a shell command, from its text ------------------------------------------------------------------------------------

def _unquoted(token):
    return re.sub(r'''['"\\]''', '', token)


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


def _stages(text):
    out = [[]]
    for token in _TOKENS.findall(text):
        if re.fullmatch('[;&|]+', token):
            out.append([])
        else:
            out[-1].append(re.sub(r'''^(['"])(.*)\1$''', r'\2', token))
    return [stage for stage in out if stage]


def _braces(text):
    out = [text]
    for _ in range(4):
        if len(out) >= 64:
            break
        more = []
        for one in out:
            found = re.search(r'\{([^{}]*,[^{}]*)\}', one)
            more += [one[:found.start()] + part + one[found.end():] for part in found[1].split(',')] if found else [one]
        out = more
    return out


def _glob(pattern):
    def part(found):
        text = found[0]
        if len(text) > 1:
            return text.replace('[!', '[^').replace('\\', '\\\\')
        if text == '*':
            return (r'(?!\.)' if pattern[found.start() - 1:found.start()] == '/' else '') + '[^/]*'
        return '[^/]' if text == '?' else re.escape(text)
    try:
        return re.compile(re.sub(r'\[!?[^\]/]+\]|[\s\S]', part, pattern) + r'\Z')
    except re.error:
        return None


class _Command:
    def __init__(self, keys, cwd):
        self.keys, self.cwd, self.reads, self.vars = keys, cwd, [], {}

    def filled(self, token):
        def value(found):
            name = found[1] or found[2]
            return self.vars.get(name, os.environ.get(name, ''))
        return _VARIABLE.sub(value, _unquoted(token))

    def given(self, token):
        found = _GIVEN.match(token)
        if found:
            self.vars[found[1]] = _at('/', found[2]) if found[2].startswith('~') else found[2]
        return bool(found)

    def add(self, word, bases, whole=False):
        for one in _braces(word):
            for base in bases:
                path = _at(base, re.sub('^file://', '', one))
                if not re.search(r'[*?\[]', one):
                    self.reads.append((path, whole))
                elif pattern := _glob(path):
                    self.reads += [(file, False) for file in _with_copies(self.keys) if pattern.match(file)]

    def word(self, token, bases, whole):
        """One argument: the word itself, or the path in --file=path, -d @path, -fpath, a:b"""
        word = re.sub(r'[)`]+$', '', re.sub(r'^(?:\$\(|[(`])+', '', self.filled(token)))
        parts = [word] if re.search(r'\s', word) else [word, re.sub(r'^-\w', '', word), *re.split('[=@:]', word)]
        for part in dict.fromkeys(parts):
            if part:
                self.add(part, bases, whole)

    def code(self, text):
        """Every path written in code, also one joined from pieces next to each other."""
        home, names = os.path.expanduser('~'), {os.path.basename(file) for file in RULES['files']}
        plain = re.sub(r'\$\{?(?:process\.env\.)?HOME\}?', lambda _: home, text)
        for word in _WORDS.split(plain):
            if re.search('[/~]', word) or word in names:
                self.add(word, [self.cwd])
                if word.startswith('/.'):
                    self.add(home + word, ['/'])
        joined = re.sub(r'''/?['"]\s*\)?\s*[,/+]\s*['"]/?''', '/', plain)
        if joined != plain:
            for word in _WORDS.split(joined):
                if re.match(r'~?/?\.\w', word):
                    self.add(home + '/' + re.sub('^~?/?', '', word), ['/'])

    def inner(self, text, depth):
        for found in _INNER.finditer(text):
            self.text(found[1] if found[1] is not None else found[2], depth + 1)

    def text(self, command, depth=0):
        if depth > DEPTH:
            return
        bodies = []

        def taken(found):
            bodies.append((found[4], bool(found[1])))
            return f'<<HEREDOC {found[3]}\n'
        bare = _HEREDOC.sub(taken, command)
        self.inner(bare, depth)
        stages = _stages(_lines(bare))
        xargs = any(_unquoted(token) == 'xargs' for stage in stages for token in stage)
        for stage in stages:
            self.stage(stage, depth, xargs, bodies)

    def stage(self, stage, depth=0, xargs=False, bodies=()):
        at, wrapped = 0, False
        while at < len(stage):
            token = _OPENS.sub('', self.filled(stage[at]))
            if self.given(token):
                pass
            elif os.path.basename(token) in RULES['wrappers']:
                wrapped = True
            elif token and not re.fullmatch('then|do|else|elif|if|while|until', token) and not (wrapped and re.match(r'-|\d', token)):
                break
            at += 1
        program = os.path.basename(_OPENS.sub('', self.filled(stage[at]))) if at < len(stage) else ''
        kept, bases, doc = [], [self.cwd], None
        args = iter(stage[at + (0 if re.match(r'\d*[<>]', program) else 1):])
        for token in args:  # what the command writes to (> file) isn't read; a heredoc belongs to the program it is given to
            if token == '<<':
                doc = bodies.pop(0) if bodies else None
                next(args, None)
            elif re.fullmatch('&?>+', token):
                next(args, None)
            elif token == '-C':
                bases.append(_at(self.cwd, self.filled(next(args, ''))))
            elif not re.fullmatch('<+', token):
                kept.append(token)
        if doc and not doc[1]:
            self.inner(doc[0], depth)
        words = [token for token in kept if not token.startswith('-')]
        if program in ('cd', 'pushd'):
            self.cwd = _at(self.cwd, self.filled(words[0]) if words else '~')
            return
        if program == 'export':
            for token in kept:
                self.given(self.filled(token))
        if program in RULES['shells']:
            if doc:
                self.text(doc[0], depth + 1)
            if program == 'eval':
                self.text(' '.join(map(_unquoted, kept)), depth + 1)
                return
            for token in kept:
                if re.search(r'\s', token):
                    self.text(re.sub(r'\\(["$`\\])', r'\1', token), depth + 1)
        elif re.sub(r'[\d.]+$', '', program) in RULES['interpreters']:
            for text in [*([doc[0]] if doc else []), *(token for token in kept if re.search(r'[\s()]', token))]:
                self.code(text)
        self.arguments(program, kept, words, bases, xargs)

    def arguments(self, program, kept, words, bases, xargs):
        needs = RULES['whole_folder'].get(program)
        whole = (needs is not None and (not needs or any(re.search(needs, token) for token in kept))
                 and not any(re.match('--exclude|--glob|--iglob|-g|-x', token) for token in kept))
        if program in RULES['lookers'] and not whole and not xargs:
            return
        read, searches = list(kept), program in RULES['searchers']
        if searches and len(words) > 1 and not any(re.match('-e|-f|--regexp|--file', token) for token in kept):
            read.remove(words[0])  # what it searches for
        if whole and searches and len(words) < 2:
            self.reads.append((self.cwd, True))
        if program in RULES['copiers'] and len(words) > 1 and not any(re.match('-t|--target-directory', token) for token in kept):
            read = read[:len(read) - 1 - read[::-1].index(words[-1])]  # where it copies to
        for token in read:
            self.word(token, bases, whole)


# --- a tool call -------------------------------------------------------------------------------------------------------

def refused(tool, params, workspace, config=None):
    """What the model reads when this call would read a key file; '' when it may run, and always while the flag is off."""
    return REFUSAL if on(config) and reads(tool, params, workspace, config) else ''


def reads(tool, params, workspace, config=None):
    if tool in RULES['only_names_or_writes'] or not isinstance(params, dict):
        return False
    keys, found = files(config), []
    cwd = _at(str(workspace), str(params.get('cwd') or params.get('workdir') or '.'))

    def run(command):
        shell = _Command(keys, cwd)
        if isinstance(command, list):
            shell.stage([str(part) for part in command])
        else:
            shell.text(str(command))
        found.extend(shell.reads)

    whole = tool in RULES['whole_folder_tools']

    def walk(value, key, depth):
        if depth > 6 or len(found) > MANY:
            return
        if (key in ('command', 'cmd') or tool == 'process' and key in ('data', 'text')) and isinstance(value, (str, list)):
            run(value)
        elif isinstance(value, str):
            if key in RULES['text_params'] or len(value) > 4096 or re.search(r'[\n\0]', value) or re.match(r'(?!file:)[a-z][a-z0-9+.-]+://', value, re.I):
                return
            path = re.sub(r'^@(?=[/~.])', '', re.sub(r'^MEDIA\s*:\s*', '', value.strip(), flags=re.I))
            if re.match('file:', path, re.I):
                path = unquote(re.sub(r'[?#].*$', '', re.sub(r'^file:(?://(?:localhost)?(?=/))?', '', path, flags=re.I)))
            if path and '\0' not in path:
                found.append((_at(cwd, path), whole))
        elif isinstance(value, list):
            for item in value:
                walk(item, key, depth + 1)
        elif isinstance(value, dict):
            for name, item in value.items():
                walk(item, name, depth + 1)

    if tool in SHELL_TOOLS:
        action = params.get('action')
        run(next((v for v in (params.get('command'), params.get('cmd'), action.get('command') if isinstance(action, dict) else None) if v is not None), ''))
    else:
        walk(params, '', 0)
        if tool == 'apply_patch':  # a changed file comes back with the lines around the change; a new or deleted one doesn't
            found += [(_at(cwd, name.strip()), False) for value in params.values() if isinstance(value, str)
                      for name in re.findall(r'^\*\*\* Update File: (.+)$', value, re.M)]
    return bool(found) and _any_key(found, keys)


def claude_deny(config):
    """Claude Code's own rules for its jobs: its Read tool and the file commands it knows (cat, head, sed) don't open these."""
    return [f'Read(/{file}{copy})' for file in files(config) for copy in ('', '.*', '~')] if on(config) else []
