"""What OpenClaw lends a skill for the time of a run, for the commands of a run in our own engine: `skills.entries.<skill>.env`,
and its `apiKey` under the variable the skill names for it (`primaryEnv`). Read from openclaw.json and the file it points to
for each command. It goes into the environment of that command and nowhere else: a command that says a key gets it back as HIDDEN.

The rules are OpenClaw's (docs/tools/skills.md and docs/gateway/secrets there, the same in 2026.11.10 and 2026.11.33): only the
skills a run is offered, all of theirs for every command, never over a variable that is set already, the first skill that
sets one wins, no variable that changes how programs start, and one that is named like a secret only when the skill asks for it.
What we can't read or tell (Cant) keeps the run on OpenClaw: a key from a variable, a program or its own store among them."""
from __future__ import annotations

import logging
import os
import re
import stat
from dataclasses import dataclass
from pathlib import Path

from machine.engine import route

LAYER = 3
LOG = logging.getLogger(__name__)
HIDDEN = '[redacted:secret]'  # as journal_scrub writes it
LEAST = 4, 6  # characters of what is looked for in what a command says: an apiKey, and a variable that is named like a secret (HIDE)
MOST = 1 << 20  # bytes of a key file, OpenClaw's usual
SECRET = re.compile(r'(API_KEY|TOKEN|PASSWORD|PRIVATE_KEY|SECRET|_ADMIN_KEY)$|^AWS_SECRET_KEY$', re.I)
HIDE = re.compile(SECRET.pattern + r'|_KEY$|_PWD$|(?<!BY)PASS|CREDENTIAL', re.I)
UNSURE = re.compile(r'_KEY$|^(OPENCLAW|CLAW|VAULT|GOOGLE_CLOUD|GCLOUD)_', re.I)  # some of these OpenClaw's plugins keep to themselves: which ones is theirs to say
REDACTED = {'__OPENCLAW_REDACTED__', 'REDACTED', 'xoxb-REDACTED', 'xapp-REDACTED', '***', '[redacted]', '[REDACTED]', '<redacted>', '[REDACTED_PRIVATE_KEY]', '[REDACTED CREDENTIAL]'}
# The names OpenClaw never sets for a skill (its host-env-security-policy.json)
NEVER_START = ('DYLD_', 'LD_', 'BASH_FUNC_', 'GIT_CONFIG_', 'NPM_CONFIG_', 'CARGO_REGISTRIES_', 'TF_VAR_')
NEVER_LIKE = re.compile(r'CARGO_TARGET_[A-Z0-9_]+_(LINKER|RUNNER)')
NEVER = frozenset("""
    ALL_PROXY AMQP_URL ANSIBLE_CALLBACK_PLUGINS ANSIBLE_COLLECTIONS_PATH ANSIBLE_CONFIG ANSIBLE_CONNECTION_PLUGINS ANSIBLE_FILTER_PLUGINS
    ANSIBLE_INVENTORY_PLUGINS ANSIBLE_LIBRARY ANSIBLE_LOOKUP_PLUGINS ANSIBLE_MODULE_UTILS ANSIBLE_REMOTE_TEMP ANSIBLE_ROLES_PATH
    ANSIBLE_STRATEGY_PLUGINS ANT_OPTS AWS_ACCESS_KEY_ID AWS_CONFIG_FILE AWS_CONTAINER_CREDENTIALS_FULL_URI AWS_CONTAINER_CREDENTIALS_RELATIVE_URI
    AWS_SECRET_ACCESS_KEY AWS_SECURITY_TOKEN AWS_SESSION_TOKEN AWS_SHARED_CREDENTIALS_FILE AWS_WEB_IDENTITY_TOKEN_FILE AZURE_AUTH_LOCATION
    AZURE_CLIENT_ID AZURE_CLIENT_SECRET BASHOPTS BASH_ENV BROWSER BUNDLE_GEMFILE BUN_CONFIG_REGISTRY BZR_EDITOR BZR_PLUGIN_PATH BZR_SSH
    CARGO_BUILD_RUSTC CARGO_BUILD_RUSTC_WORKSPACE_WRAPPER CARGO_BUILD_RUSTC_WRAPPER CARGO_BUILD_RUSTDOC CARGO_HOME CATALINA_OPTS CC CFLAGS CGO_CFLAGS
    CGO_LDFLAGS CLASSPATH CMAKE_CXX_COMPILER CMAKE_C_COMPILER CMAKE_TOOLCHAIN_FILE COMPOSER_HOME CONDA_DEFAULT_ENV CONDA_PREFIX CONFIG_SHELL
    CONFIG_SITE CORECLR_PROFILER CORECLR_PROFILER_PATH CPATH CPLUS_INCLUDE_PATH CPP CURL_CA_BUNDLE CURL_HOME CXX CXXCPP C_INCLUDE_PATH DATABASE_URL
    DENO_DIR DOCKER_CERT_PATH DOCKER_CONTEXT DOCKER_HOST DOCKER_TLS_VERIFY DOTNET_ADDITIONAL_DEPS DOTNET_STARTUP_HOOKS EDITOR ELIXIR_ERL_OPTIONS
    EMACSLOADPATH ENV ERL_AFLAGS ERL_FLAGS ERL_ZFLAGS EXINIT FCEDIT FPATH GCONV_PATH GEM_HOME GEM_PATH GH_TOKEN GITHUB_TOKEN GITLAB_TOKEN
    GIT_ALLOW_PROTOCOL GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_ASKPASS GIT_COMMON_DIR GIT_DIR GIT_EDITOR GIT_EXEC_PATH GIT_EXTERNAL_DIFF GIT_HOOK_PATH
    GIT_INDEX_FILE GIT_NAMESPACE GIT_OBJECT_DIRECTORY GIT_PAGER GIT_PROTOCOL_FROM_USER GIT_PROXY_COMMAND GIT_SEQUENCE_EDITOR GIT_SSH GIT_SSH_COMMAND
    GIT_SSL_CAINFO GIT_SSL_CAPATH GIT_SSL_NO_VERIFY GIT_TEMPLATE_DIR GIT_WORK_TREE GLIBC_TUNABLES GOENV GOFLAGS GONOPROXY GONOSUMCHECK GONOSUMDB
    GOOGLE_APPLICATION_CREDENTIALS GOPATH GOPRIVATE GOPROXY GRADLE_OPTS GRADLE_USER_HOME GVIMINIT HELM_HOME HELM_PLUGINS HGEDITOR HGMERGE HGRCPATH
    HISTFILE HOME HOSTALIASES HTTPS_PROXY HTTP_PROXY IFS JAVA_OPTS JAVA_TOOL_OPTIONS JDK_JAVA_OPTIONS JULIA_EDITOR KSH_ENV KUBECONFIG LDFLAGS
    LESSCLOSE LESSOPEN LIBRARY_PATH LUA_CPATH LUA_INIT LUA_INIT_5_1 LUA_INIT_5_2 LUA_INIT_5_3 LUA_INIT_5_4 LUA_PATH MAKE MAKEFLAGS MANPAGER MAVEN_OPTS
    MFLAGS MONGODB_URI MYVIMRC NODE_AUTH_TOKEN NODE_EXTRA_CA_CERTS NODE_OPTIONS NODE_PATH NODE_REDIRECT_WARNINGS NODE_REPL_EXTERNAL_MODULE
    NODE_REPL_HISTORY NODE_TLS_REJECT_UNAUTHORIZED NODE_V8_COVERAGE NO_PROXY NPM_TOKEN OBJC_INCLUDE_PATH OPENSSL_CONF OPENSSL_ENGINES
    PACKER_PLUGIN_PATH PAGER PERL5DB PERL5DBCMD PERL5LIB PERL5OPT PERL5SHELL PERLLIB PHPRC PHP_INI_SCAN_DIR PIP_CONFIG_FILE PIP_EXTRA_INDEX_URL
    PIP_FIND_LINKS PIP_INDEX_URL PIP_PYPI_URL PIP_TRUSTED_HOST PROMPT_COMMAND PS4 PYTHONBREAKPOINT PYTHONHOME PYTHONPATH PYTHONSTARTUP PYTHONUSERBASE
    REDIS_URL REQUESTS_CA_BUNDLE RUBYLIB RUBYOPT RUBYSHELL RUSTC RUSTC_WORKSPACE_WRAPPER RUSTC_WRAPPER RUSTDOC RUSTFLAGS RUSTUP_DIST_ROOT
    RUSTUP_DIST_SERVER RUSTUP_HOME RUSTUP_TOOLCHAIN RUSTUP_UPDATE_ROOT R_ENVIRON R_ENVIRON_USER R_LIBS_USER R_PROFILE R_PROFILE_USER SBT_OPTS SHELL
    SHELLOPTS SSH_ASKPASS SSH_AUTH_SOCK SSLKEYLOGFILE SSL_CERT_DIR SSL_CERT_FILE SUDO_ASKPASS SUDO_EDITOR SVN_EDITOR SVN_SSH SYSTEMROOT TCLLIBPATH
    TF_CLI_CONFIG_FILE TF_PLUGIN_CACHE_DIR UV_DEFAULT_INDEX UV_EXTRA_INDEX_URL UV_INDEX UV_INDEX_URL UV_PYTHON VAGRANT_VAGRANTFILE VIMINIT VIRTUAL_ENV
    VISUAL WGETRC WINDIR XDG_CACHE_HOME XDG_CONFIG_DIRS XDG_CONFIG_HOME XDG_DATA_DIRS XDG_DATA_HOME XDG_RUNTIME_DIR XDG_STATE_HOME YARN_RC_FILENAME
    ZDOTDIR _JAVA_OPTIONS
""".split())


class Cant(ValueError):
    """Only OpenClaw can say what this skill gets."""


@dataclass(frozen=True)
class Lent:
    """A skill the run is offered that has settings of its own. No value is in it."""
    name: str
    key: str  # its name under skills.entries
    primary: str = ''  # the variable its apiKey goes by
    head: str = ''  # the top of its SKILL.md: which variables it asks for
    on: bool = False  # turned on in The Machine, whatever OpenClaw's settings say


def _asked(head):
    """The variables a skill says it needs (requires.env)."""
    return {name for listed in re.findall(r'\benv["\']?\s*:\s*\[([^\]]*)\]', head) for name in re.findall(r'[A-Za-z_]\w*', listed)}


def _never(name):
    name = name.upper()
    return name in NEVER or name.startswith(NEVER_START) or bool(NEVER_LIKE.fullmatch(name))


def _from_file(path, most):
    """A key file as OpenClaw takes one: the owner's own, for nobody else to read, and the file itself, not a link to it."""
    path = Path(path).expanduser()
    if not path.is_absolute():
        raise Cant
    try:
        file = os.open(path, os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_NONBLOCK', 0))
    except OSError:
        raise Cant from None
    try:
        found = os.fstat(file)
        if not stat.S_ISREG(found.st_mode) or found.st_nlink != 1 or found.st_uid != os.geteuid() or found.st_mode & 0o077:
            raise Cant
        with open(file, 'rb', closefd=False) as text:
            text = text.read(most + 1)
    finally:
        os.close(file)
    if len(text) > most:
        raise Cant
    return text


def _key(config, found, given):
    """The value of an apiKey: written there, or in a file with nothing else in it."""
    if isinstance(given, str):
        if given and (given != given.strip() or route.secret(config, found, given) != given):  # a variable by its name
            raise Cant
        value = given
    elif given is None:
        return ''
    else:
        if not isinstance(given, dict) or given.get('source') != 'file' or given.get('id') != 'value':
            raise Cant
        store = ((found.get('secrets') or {}).get('providers') or {}).get(given.get('provider'))
        if not isinstance(store, dict) or store.get('source') != 'file' or store.get('mode') != 'singleValue' or not isinstance(store.get('path'), str):
            raise Cant
        most = store.get('maxBytes', MOST)
        if not isinstance(most, int) or isinstance(most, bool) or most < 1:
            raise Cant
        try:
            value = _from_file(store['path'], most).decode('utf-8').removeprefix('\ufeff').strip()
        except ValueError:
            raise Cant from None
        if not value:
            raise Cant
    if value in REDACTED or '\0' in value:
        raise Cant
    return value


def _one(config, found, lent, there):
    """{variable: value} of one skill. there: what is set already."""
    entry = found['skills']['entries'][lent.key]
    env, wanted = entry.get('env') or {}, {}
    if not isinstance(env, dict):
        raise Cant
    key = _key(config, found, entry.get('apiKey'))  # also when the skill names no variable for it: one that can't be read costs it all of them there
    for name, value in env.items():
        name = name.strip()
        if not isinstance(value, str) or '${' in value:
            raise Cant
        if name and value and name not in there:
            wanted[name] = value
    if lent.primary and key and lent.primary not in there:
        wanted.setdefault(lent.primary, key)
    out, asked = {}, {lent.primary, *_asked(lent.head)}
    for name, value in wanted.items():
        if '\0' in value or _never(name):
            continue
        if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', name):
            raise Cant
        if name not in asked and (SECRET.search(name) or UNSURE.search(name)):
            if UNSURE.search(name) and not SECRET.search(name) or name in lent.head:  # asked for in a way we don't read
                raise Cant
            continue
        out[name] = value
    return out


def doubt(config, found, lent):
    """Whether this skill's settings keep a run with commands on OpenClaw."""
    try:
        _one(config, found, lent, {})
    except (Cant, AttributeError, TypeError, KeyError):
        return True
    return False


def variables(config, lends):
    """({variable: value}, the values that are secret) for a command that starts now."""
    if not lends:
        return {}, ()
    found = route.theirs(config)
    there, out, hidden = {**route.environment(config, found), **os.environ}, {}, set()
    for lent in lends:
        try:
            entry = found['skills']['entries'][lent.key]
            if entry.get('enabled') is False and not lent.on:
                continue
            its = _one(config, found, lent, there)
            given = _key(config, found, entry.get('apiKey'))
        except (Cant, AttributeError, TypeError, KeyError):  # changed since the run began: its commands go on without it
            LOG.warning('the variables of a skill could not be read')
            continue
        for name in {*its, *(n.strip() for n in entry.get('env') or {}), lent.primary} & there.keys():
            if not _never(name):
                its[name] = there[name]  # OpenClaw's commands have that one; ours start with few of the app's variables
        for name, value in its.items():
            out.setdefault(name, value)
            if len(value) >= LEAST[0] and value == given or len(value) >= LEAST[1] and HIDE.search(name):
                hidden.add(value)
    return out, tuple(sorted(hidden, key=len, reverse=True))


class Veil:
    """What a command says, with the keys it was lent taken out, also one that comes in two parts."""

    def __init__(self, hidden):
        self.hidden, self.held = [value.encode() for value in hidden], b''

    def __call__(self, part, last=False):
        """What can be passed on of all it said so far. last: nothing more comes for now, so nothing is held back."""
        if not self.hidden:
            return part
        part = self.held + part
        for value in self.hidden:
            part = part.replace(value, HIDDEN.encode())
        keep = 0 if last else max(next((n for n in range(min(len(value) - 1, len(part)), 0, -1) if part.endswith(value[:n])), 0) for value in self.hidden)
        self.held = part[len(part) - keep:]
        return part[:len(part) - keep]
