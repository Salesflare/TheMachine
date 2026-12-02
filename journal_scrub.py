"""Secrets, one-time codes and temporary signed URLs never land in the run detail kept for good (journal_scrub).

keep_experience (experience.py) keeps Do it tool calls and what runs read for good, so what they hold must be safe to
keep. Each writer to a kept store passes its value through here as it writes (`dumps`, `kept`), going forward:

- secrets: keys and tokens in a provider's own shape (its prefix and length, a JWT, a private key block), a Bearer or
  Basic credential, the password in an address (`https://user:password@host`), the value next to a secret's name
  (`"password": …`, `api_key=…`, an `Authorization` or `Cookie` header), a command line's (`export DB_PASSWORD=…`,
  `--token …`, "with password …"), and what a password field was filled with;
- one-time codes: the code next to its name ("verification code", "2FA code", "Bestätigungscode", "code de
  vérification", "123456 is your … code", "your code is 123456"), in several languages;
- temporary signed URLs: the value of a signature or token parameter (`X-Amz-Signature=`, `sig=`, `token=`, an
  OAuth callback's `code=`), the rest of the address unchanged.

Only that part becomes `[redacted:secret]`, `[redacted:code]` or `[redacted:signature]`, so a later reader knows what
kind of thing was there and that it was removed on purpose (a `redacted` gap, not a lost one). Narrow on purpose: a
journal that loses detail teaches less, so ordinary text, ids, hashes, numbers, phone numbers, order and booking
references, promo and postal codes and plain addresses pass unchanged (tests/test_journal_scrub.py holds both sides, in
several languages). Same input, same output, so a call id scrubbed at its start matches it at its result.

`"journal_scrub": false` in config.json turns it off (StoreCore._connect puts the flag on each connection). Rows
written before stay exactly as they are: `scan` only counts what they hold, read-only (`assistant journal-scan`).
STORES says how each of experience.STORES is covered; an architecture check (tests/test_architecture.py, JournalScrub)
fails when a store is added there without saying so here, or when any SQL write to a scrubbed column passes values that
don't go through this module. A writer for a new kept store calls dumps or kept the same way, as run_record.add_turn does
for The Machine's own record of a run's conversation (`run_turns.text`).

The OpenClaw plugin journals tool calls through the service (openclaw-plugin/review-recovery.ts sends them to
preparation_tool_intent and preparation_tool_result), so scrubbing at the service's write covers them, a record the
plugin clipped to a preview included. Its sibling openclaw-plugin/secret-redaction.ts does the same for OpenClaw's own
session transcripts, secrets only; every secret it takes out, this takes out too (tests/test_journal_scrub.py,
Transcripts)."""
from __future__ import annotations

import json
import re

FLAG = 'journal_scrub'
SECRET, CODE, SIGNATURE = 'secret', 'code', 'signature'
KINDS = (SECRET, CODE, SIGNATURE)

# How each kept store (experience.STORES) is covered: its scrubbed columns, or None when it holds no text.
STORES = {
    'preparation_calls': ('call_id', 'params', 'result', 'error'),  # preparation_state.tool_intent and tool_result
    'profile_runs.evidence': ('evidence',),  # each run's start, with what it reads (dumps)
    'memory_use': None,  # ids, fixed words and numbers (memory_use.Recalled.rows)
    'first_pass': None,  # a verdict, a fixed word (first_pass.WHAT), who and when
    'outcomes': ('note',),  # the reason a check gave, the rest codes, ids and times (machine/store/action_outcomes.write)
    'action_effects': ('url',),  # the link a provider gave back, the rest codes, ids, hashes and times (machine/store/action_effects.executed)
    'run_turns': ('text',),  # run_record.add_turn: the start message, the owner's chat messages and the replies (kept)
    'run_inputs': None,  # ids, kinds, part names, hashes and sizes (run_record.add_input)
}


def mark(kind):
    return f'[redacted:{kind}]'


def on(db):
    """Whether this connection scrubs (config journal_scrub, on unless false)."""
    return getattr(db, FLAG, True) is not False


_PLACEHOLDER = re.compile(r'\[redacted:\w+\]|\*{3,}|•{3,}|x{4,}|<[^>]*>|\$\{?\w+\}?|\{\{\w+\}\}|true|false|null|none|undefined|n/a', re.I)

# ------------------------------------------------------------------ secrets

# A provider's own shape is a secret wherever it is.
_SHAPES = tuple((hints, re.compile(pattern)) for hints, pattern in (  # (words one of which it holds, the shape)
    (('PRIVATE KEY',), r'-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----[\s\S]{16,}?-----END (?:[A-Z]+ )*PRIVATE KEY-----'),
    (('eyJ',), r'\beyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}'),  # a JWT
    (('sk-',), r'\bsk-(?:ant-|proj-|svcacct-|or-v1-)?[A-Za-z0-9_-]{20,}'),  # Anthropic, OpenAI, OpenRouter
    (('_live_', '_test_', 'whsec_'), r'\b(?:(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}|whsec_[A-Za-z0-9]{20,})'),  # Stripe
    (('ghp_', 'gho_', 'ghu_', 'ghs_', 'ghr_', 'github_pat_', 'glpat-'),
     r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|glpat-[A-Za-z0-9_-]{20,})'),
    (('xox', 'xapp-'), r'\b(?:xox[abcdeoprs]-[A-Za-z0-9-]{10,}|xapp-[A-Za-z0-9-]{20,})'),  # Slack
    (('AKIA', 'ASIA'), r'\b(?:AKIA|ASIA)[0-9A-Z]{16}\b'),  # an AWS access key id
    (('AIza', 'ya29.', '1//0'), r'\bAIza[0-9A-Za-z_-]{35}|\bya29\.[0-9A-Za-z_-]{20,}|(?<![\w/])1//0[0-9A-Za-z_-]{30,}'),  # Google
    (('npm_', 'pypi-', 'hf_'), r'\b(?:npm_[A-Za-z0-9]{36}\b|pypi-[A-Za-z0-9_-]{40,}|hf_[A-Za-z0-9]{30,}\b)'),
    (('SG.',), r'\bSG\.[A-Za-z0-9_-]{16,}\.[A-Za-z0-9_-]{16,}'),  # SendGrid
    ((':AA',), r'(?<![\w:])\d{8,10}:AA[A-Za-z0-9_-]{33}\b'),  # a Telegram bot token
))
# a credential has a digit, or is long: `WWW-Authenticate: Bearer resource_metadata="…"` names a parameter instead
_BEARER = re.compile(r'\b(Bearer|Basic)([ \t]+)((?=[A-Za-z._~+/-]*\d)[A-Za-z0-9._~+/-]{16,}=*|[A-Za-z0-9._~+/-]{32,}=*)(?![\w=])')
_URL_PASSWORD = re.compile(r'(://[^\s:/@"\'<>\\]{0,64}:)([^\s@/"\'<>\\]{1,128})(@)')  # starts on its literal: fast
_HEADER = re.compile(r'(?i)(?<![\w-])((?:proxy-)?authorization|(?:set-)?cookie|x-api-key)([ \t]*:[ \t]*)([^\r\n"\'`]+)')
_SCHEMES = {'bearer', 'basic', 'token', 'digest', 'negotiate', 'aws4-hmac-sha256'}


def _header(match):
    """A header's value when it is a credential: a cookie's name=value pairs, a scheme and its credential, a key.
    "Cookie: chocolate chip" and "Authorization: ask the manager" are prose and stay."""
    name, value = match.group(1).casefold(), match.group(3).strip()
    parts = value.split()
    if not parts or mark(SECRET) in value or _PLACEHOLDER.fullmatch(value):
        return match.group(0)
    if name.endswith('cookie'):
        secret = re.match(r'[^\s=;,]+=[^\s;,]', value) is not None
    else:
        secret = bool(_TOKENISH.fullmatch(parts[-1])) or (len(parts) >= 2 and parts[0].casefold() in _SCHEMES and len(parts[1]) >= 8)
    if secret:
        return match.group(1) + match.group(2) + mark(SECRET)
    return match.group(1) + match.group(2) + _HEADER.sub(_header, match.group(3))  # prose: a later header on the line still counts

# A secret's name, normalized (lower case, no -, _ or spaces): the value next to it is a secret
_STRICT_NAMES = {'password', 'passwd', 'passphrase', 'clientsecret', 'apikey', 'apisecret', 'xapikey', 'privatekey',
                 'secretkey', 'secretaccesskey', 'awssecretaccesskey', 'wachtwoord', 'passwort', 'motdepasse',
                 'contrasena', 'contraseña', 'senha', 'currentpassword', 'newpassword'}
# names that also label ordinary things ("secret: santa", "token: 5 left"): only a value shaped like a token counts
_LOOSE_NAMES = {'secret', 'token', 'accesstoken', 'refreshtoken', 'idtoken', 'authtoken', 'sessiontoken', 'bearertoken',
                'xamzsecuritytoken', 'authorization', 'proxyauthorization', 'cookie', 'setcookie', 'otp', 'totp',
                'otpcode', 'mfacode', 'twofactorcode', 'verificationcode', 'onetimecode', 'onetimepassword'}
_TOKENISH = re.compile(r'(?=[^\s]*\d)(?=[^\s]*[A-Za-z])[A-Za-z0-9._~+/=%:-]{16,}|\d{4,8}')
_SLUG = re.compile(r'[a-z]+(?:-[a-z0-9]+)+')  # quarterly-report-2024: a name, not a key


def _name(key):
    return re.sub(r'[\s_-]', '', str(key)).casefold()


def _secret_value(name, value):
    """Whether this value, next to this normalized name, is a secret to remove."""
    value = value.strip()
    if not value or _PLACEHOLDER.fullmatch(value):
        return False
    if name in _STRICT_NAMES:
        return True
    if name in ('authorization', 'proxyauthorization', 'cookie', 'setcookie'):
        return len(value) >= 8
    return name in _LOOSE_NAMES and bool(_TOKENISH.fullmatch(value)) and not _SLUG.fullmatch(value)


# In text: `name: value`, `name=value`, `"name": "value"` (also JSON inside a string, with \" quotes)
_TEXT_NAMES = (r'pass(?:word|wd|phrase)|client[_-]?secret|api[_-]?(?:key|secret)|x-api-key|private[_-]?key|'
               r'(?:aws[_-])?secret[_-]?(?:access[_-]?)?key|(?:access|refresh|id|auth|session|bearer)[_-]?token|'
               r'x-amz-security-token|wachtwoord|passwort|mot de passe|contrase(?:ñ|n)a|senha|token|secret')
_KEY_VALUE = re.compile(r'(?<![^\W_])(' + _TEXT_NAMES + r')((?:\\?["\'])?[ \t]*[:=][ \t]*(?:\\?["\'])?)'
                        r'([^\s"\'\\,;&<>(){}\[\]]{1,512})', re.I)
_WORD = re.compile(r'[^\W\d_]+')  # "password: please" is prose, not a password
_PROSE = {'password', 'passwd', 'passphrase', 'wachtwoord', 'passwort', 'motdepasse', 'contrasena', 'contraseña', 'senha'}


def _key_value(match):
    name, value = _name(match.group(1)), match.group(3)
    if value.casefold().startswith(('http://', 'https://', 'www.')):  # "reset your password: https://…" (its query is _url)
        return match.group(0)
    if name in _STRICT_NAMES and (len(value) < 6 or (name in _PROSE and _WORD.fullmatch(value) and len(value) < 24)):
        return match.group(0)
    return match.group(1) + match.group(2) + mark(SECRET) if _secret_value(name, value) else match.group(0)


# A command line's way of saying it, by general rules rather than one shape each: any env assignment or flag whose
# name holds a secret's word gets its value removed, whatever its length (`PGPASSWORD=…`, `export TOKEN=…`,
# `--token=…`, `--secret …`); any header whose name holds token, auth or key (`X-Auth-Token:`, `PRIVATE-TOKEN:`,
# `Authorization: token …`); a user's password on curl (`-u user:…`); mysql's `-p…` and sshpass's `-p …`; a password
# said in words ("with password hunter2x"); a quoted key in JSON, its quotes escaped or not; a setting's name ending in
# the word and its value apart (`set aws_secret_access_key …`). A quoted value goes whole, spaces and all. A short plain
# number or switch next to a name that only holds the word is a setting (PAGE_TOKEN_LIMIT=500). A variable (`$TOKEN`, `$(cat …)`) is a reference, not a secret; a flag's
# value apart from it counts only when the name ends in the word (`--token-ttl 3600` and `--password-file ~/.pw` stay).
_COMMAND_WORDS = ('pass', 'pwd', 'secret', 'credential', 'token', 'key', 'auth', 'wachtwoord', 'senha',
                  '-u', '--user', 'mysql', 'mariadb', 'sshpass')
_SECRET_WORD = re.compile(r'pass|pwd|secret|token|key(?!board|note)|auth(?!ors?\b)|credential', re.I)
_ENDS_SECRET = re.compile(r'(?:pass(?:word|wd|phrase)?|pwd|secret|token|key|auth|credentials?)$', re.I)
_VALUE = r'(\'[^\'\n]{1,512}\'|"[^"\n]{1,512}"|[^\s"\'`;&|<>()]{1,512})'  # quoted (spaces and all) or a bare word
_ENV = re.compile(r'(?<![\w$-])(export[ \t]+[A-Za-z_]\w*|[A-Z_][A-Z0-9_]*)(=)' + _VALUE)
_FLAG = re.compile(r'(?<![\w-])(--?[A-Za-z][\w-]*)(=|[ \t]+)' + _VALUE)
# a quoted key in a JSON-shaped string, its quotes escaped or not: {"token": "…"}, {\"token\": \"…\"}
_QUOTED_KEY = re.compile(r'(\\?["\'])([A-Za-z][\w.-]{0,64})\1([ \t]*[:=][ \t]*)(\\?["\'])([^"\'\\\n]{1,512})\4')
# a setting's name and its value apart: `aws configure set aws_secret_access_key …`, `config set api-token …`
_NAMED_ARG = re.compile(r'(?<![\w$-])([A-Za-z][A-Za-z0-9]*(?:[_-][A-Za-z0-9]+)+)([ \t]+)([^\s"\'`;&|<>()]{8,512})')
_PLAIN = re.compile(r'\d{1,6}|true|false|yes|no|on|off|none|null', re.I)  # PAGE_TOKEN_LIMIT=500: a setting, not a secret
_NAMED_HEADER = re.compile(r'(?<![\w-])([A-Za-z][\w-]*)([ \t]*:[ \t]*)([^\r\n"\'`]+)')
_USER_PASSWORD = re.compile(r'(?<![\w-])((?:-u|--user)(?:[ \t]+|=)["\']?[^\s:"\'@/]{1,64}:)(?!//)([^\s"\']{1,256})')
_DASH_P = re.compile(r'\b((?:mysql\w*|mariadb\w*)\b[^\n|;&]*?(?<![\w-])-p|sshpass\b[^\n|;&]*?(?<![\w-])-p[ \t]*)([^\s"\'-][^\s"\']*)')
_SAID = re.compile(r'(?<![^\W_])(password|passwd|passphrase|wachtwoord|passwort|senha)([ \t]+(?:is[ \t]+)?)'
                   r'([^\s"\'\\,;&<>(){}\[\]]{6,128})', re.I)


def _reference(value):
    return value.startswith('$') or _PLACEHOLDER.fullmatch(value) is not None or mark(SECRET) in value


def _env(match):
    name, value = match.group(1).split()[-1], _unquoted(match.group(3))
    if not _SECRET_WORD.search(name) or _reference(value) or _setting(name, value):
        return match.group(0)
    return match.group(1) + match.group(2) + _marked(match.group(3))


def _unquoted(value):
    return value[1:-1] if len(value) >= 2 and value[0] == value[-1] and value[0] in '"\'' else value


def _marked(value):
    """The secret's mark in place of the value, its quotes kept."""
    return value[0] + mark(SECRET) + value[0] if _unquoted(value) != value else mark(SECRET)


def _setting(name, value):
    """A short plain number or switch next to a name that only holds a secret's word (PAGE_TOKEN_LIMIT=500): kept."""
    return not _ENDS_SECRET.search(name) and _PLAIN.fullmatch(value.rstrip('.,:!?')) is not None  # the sentence's own stop


def _flag(match):
    name, joint, value = match.group(1).lstrip('-'), match.group(2), _unquoted(match.group(3))
    if not _SECRET_WORD.search(name) or _reference(value) or _setting(name, value):
        return match.group(0)
    if joint == '=' or (_ENDS_SECRET.search(name) and not value.startswith(('-', '/', '~', '.'))):
        return match.group(1) + joint + _marked(match.group(3))
    return match.group(0)  # a flag's value apart: the next argument, a path, or a name that only holds the word


def _quoted_key(match):
    name, value = match.group(2), match.group(5)
    if not _SECRET_WORD.search(name) or _reference(value) or _setting(name, value) or \
            (_WORD.fullmatch(value) and _name(name) not in _STRICT_NAMES):  # {"key": "Enter"}: a word, not a secret
        return match.group(0)
    return match.group(1) + match.group(2) + match.group(1) + match.group(3) + match.group(4) + mark(SECRET) + match.group(4)


def _named_arg(match):
    name, value = match.group(1), match.group(3)
    if not _ENDS_SECRET.search(name) or _reference(value) or value.startswith(('-', '/', '~', '.')) or \
            not (re.search(r'\d', value) or len(value) >= 16) or _WORD.fullmatch(value):
        return match.group(0)  # "the api_key rotation": a word after it, not a key
    return match.group(1) + match.group(2) + mark(SECRET)


def _named_header(match):
    name, value = match.group(1), match.group(3).strip()
    if not re.search(r'token|auth(?!ors?\b)|key(?!board|note)', name, re.I) or _reference(value):
        return match.group(0)
    parts = value.split()
    secret = (len(parts) == 1 and len(value) >= 4 and (re.search(r'\d', value) is not None or len(value) >= 12)) or \
             (len(parts) >= 2 and parts[0].casefold() in _SCHEMES and len(parts[1]) >= 4)
    return match.group(1) + match.group(2) + mark(SECRET) if secret else match.group(0)  # "Monkey: none." is prose


def _said(match):
    value = match.group(3)
    if value.casefold().startswith(('http://', 'https://', 'www.')) or _WORD.fullmatch(value) or _PLACEHOLDER.fullmatch(value):
        return match.group(0)  # "password manager", "password reset": words, not a password
    return match.group(1) + match.group(2) + mark(SECRET)


def _command_line(part):
    part = _QUOTED_KEY.sub(_quoted_key, part)
    part = _ENV.sub(_env, part)
    part = _FLAG.sub(_flag, part)
    part = _NAMED_ARG.sub(_named_arg, part)
    part = _NAMED_HEADER.sub(_named_header, part)
    part = _USER_PASSWORD.sub(lambda m: m.group(1) + mark(SECRET), part)
    part = _DASH_P.sub(lambda m: m.group(1) + mark(SECRET), part)
    return _SAID.sub(_said, part)


# ------------------------------------------------------------------ one-time codes

_CODE_NAMES = (
    r'verification[ -]code|verify(?:ing)?[ -]code|security[ -]code|one[ -]time[ -](?:pass)?code|one[ -]time[ -]pin|'
    r'one[ -]time[ -]password|otp(?:[ -]code)?|2fa[ -]code|pass[ -]?code|2-?step[ -](?:verification[ -])?code|'
    r'two[ -](?:factor|step)[ -](?:authentication[ -]|verification[ -])?code|authentication[ -]code|auth[ -]code|'
    r'log[ -]?in[ -]code|sign[ -]?in[ -]code|verificatiecode|beveiligingscode|inlogcode|aanmeldcode|eenmalige[ -]code|'
    r'best(?:ä|ae)tigungscode|verifizierungscode|sicherheitscode|anmeldecode|einmalcode|einmalpasswort|'
    r'code de (?:vérification|verification|sécurité|securite|connexion)|code à usage unique|'
    r'c(?:ó|o)digo de (?:verificaci(?:ó|o)n|seguridad)|c(?:ó|o)digo de verifica(?:ç|c)(?:ã|a)o|'
    r'codice di (?:verifica|sicurezza)|kod weryfikacyjny')
# 123456, 123 456, 123-456, G-123456, or six to eight letters and digits with two digits at least; never a part of a
# longer number ("0470 12 34 56" is a phone number) or of a date
_CODE = r'(?<![\w-])(?:(?:[A-Z]-)?\d{3}[ -]?\d{3}|\d{4,8}|(?=[A-Z0-9]{6,8}\b)(?=(?:[A-Z]*\d){2})[A-Z0-9]{6,8})(?![\w-]|[ .,/:]\d)'
# after its name, with no digit between (so "code expires in 10 minutes" stops at 10)
_CODE_AFTER = re.compile(r'(?<!\w)(' + _CODE_NAMES + r')(?!\w)([^\d\n]{0,40}?)(' + _CODE + r')', re.I)
_IS_YOUR = r'(?:is|are) (?:your|the)|is je|is uw|est votre|est ton|ist (?:dein|ihr)|es (?:tu|su)|è il tuo'
_CODE_BEFORE = re.compile(r'(' + _CODE + r')(\s+(?:' + _IS_YOUR + r')\s+((?:[\w.-]+\s+){0,3}?)(?:' + _CODE_NAMES +
                          r'|code|código|codice|kod))(?!\w)', re.I)
_GENERIC = re.compile(r'(?<!\w)((?:your|je|uw|votre|ton|ihr|dein|tu|su|il tuo) ((?:[\w-]+ ){0,2}?)(?:code|código|codice|kod)'
                      r'\s*(?:(?:is|est|lautet|ist|es|è)\s*:?|:)\s*)(' + _CODE + r')', re.I)  # "Code is: 482913" too
# a kind of code that is not a one-time one ("your zip code is 10001", "123456 is your order code")
_NOT_ONE_TIME = {'zip', 'postal', 'post', 'postcode', 'area', 'country', 'promo', 'promotional', 'discount', 'coupon',
                 'voucher', 'gift', 'referral', 'invite', 'invitation', 'booking', 'confirmation', 'reservation', 'order',
                 'tracking', 'customer', 'client', 'member', 'membership', 'product', 'article', 'source', 'qr', 'bar',
                 'barcode', 'error', 'status', 'tax', 'vat', 'swift', 'bic', 'sort', 'branch', 'course', 'class', 'room',
                 'door', 'korting', 'kortings', 'actie', 'rabatt', 'gutschein', 'buchungs', 'promo-', 'réduction',
                 'descuento', 'postale', 'cadeau', 'parrainage'}


def _one_time(between):
    return not {w.casefold().strip('.,') for w in between.split()} & _NOT_ONE_TIME


# "To sign in, enter this code: 482913", "Use 482913 to sign in", "Slack confirmation code: 482-913": digits only, as a
# travel or order confirmation ("QX7Z29", or after a flight's, hotel's or booking's words) and "the code 4711 on the
# invoice" are not sign-in codes. Enter and Use need a sign-in word near them (_SIGN_IN, 80 characters either side).
_DIGITS = r'(?<![\w-])(?:\d{3}[ -]\d{3}|\d{4,8})(?![\w-]|[ .,/:]\d)'
_ENTER = re.compile(r'(?<!\w)((?:enter|type|input|use)\s+(?:this|the|your)?\s*(?:following\s+)?(?:one[ -]time\s+)?code\s*'
                    r'(?:to\s+(?:sign[ -]?in|log[ -]?in|verify)\s*)?(?:is|:|-)?\s*)(' + _DIGITS + r')', re.I)
_USE_TO = re.compile(r'(?<!\w)((?:use|enter|type)\s+)(' + _DIGITS + r')(\s+to\s+(?:sign[ -]?in|log[ -]?in|verify))', re.I)
_CONFIRM = re.compile(r'(?<![\w-])(confirmation[ -]code\s*(?:is|:|-)?\s*)(' + _DIGITS + r')', re.I)
# "Enter the code below to sign in:\n482913", Slack's "Your confirmation code is below ... signed in. 482-913"
# (never a gift card's, promo's, referral's, building's, parking's or wifi's code: _NOT_BELOW in the words before it)
_BELOW = re.compile(r'(?<![\w-])((?:[\w-]+\s+){0,3})(code\s+(?:is\s+)?below(?!\w)[^\d]{0,120}?)(' + _DIGITS + r')', re.I)
_NOT_BELOW = (_NOT_ONE_TIME - {'confirmation'}) | {'building', 'parking', 'wifi', 'wi-fi', 'gate', 'entry', 'locker'}
# "Use code 482913 to sign in", "Gebruik code N om in te loggen", "Geben Sie den Code N ein, um sich anzumelden",
# "Saisissez le code N pour vous connecter": a sign-in word right after it; never near shop or travel words (_SHOP)
_VERB_CODE = re.compile(r'(?<!\w)((?:use|enter|type|gebruik|voer|geef|geben\s+sie|gib|verwende|verwenden\s+sie|nutze|nutzen\s+sie|'
                        r'saisissez|saisis|entrez|entre|utilisez|utilise|tapez)\s+(?:the|this|de|het|deze|den|diesen|le|ce)?\s*'
                        r'code\s+)(' + _DIGITS + r')(?=[^\d]{0,60}?(?:sign[ -]?in|log[ -]?in|verif|in te loggen|aan te melden|'
                        r'um\s+(?:[\w-]+\s+){0,3}?(?:anzumelden|einzuloggen)|zum\s+anmelden|connecter|connexion|identifier|vérifi))', re.I)
_SHOP = re.compile(r'(?i)(?<!\w)(?:checkout|check-out|discount|off|korting|bestelling|rabatt|warenkorb|kiosk|coupon|voucher|'
                   r'promo|gift|cart|basket|winkelmand|panier|réduction)(?!\w)|\d\s?%')
_SIGN_IN = re.compile(r'(?i)sign(?:ed)?[ -]?in|log(?:ged)?[ -]?in|verif|account|two[ -](?:factor|step)|2fa|authenticat|'
                      r'in te loggen|aan te melden|anzumelden|einzuloggen|connecter|connexion')
_TRAVEL = re.compile(r'(?i)(?<!\w)(?:booking|booked|order|reservation|flight|hotel|trip|itinerary|airline|check-in|stay|ticket)s?(?!\w)')
_CODE_WORDS = ('code', 'otp', 'pin', 'pass', 'digo', 'codice', 'kod', 'to sign', 'to log', 'to verif')  # a one-time code's name or its use has one of them


def _near_words(pattern, text, start, end, reach=80):
    return pattern.search(text[max(start - reach, 0):end + reach]) is not None

# A meeting's passcode ("Meeting ID: 812 3344 5566 Passcode: 482913", or next to a zoom.us link) is not a sign-in code:
# a connected AI reads the invite without it (without_meeting_passcodes), the rest as written
_MEETING = re.compile(r'(?i)meeting\s+(?:id|number)|zoom\.us/|teams\.microsoft\.com/|teams\.live\.com/|meet\.google\.com/|'
                      r'webex\.com/|gotomeeting\.com/|whereby\.com/|join\.skype\.com/')
_MEETING_PASSCODE = re.compile(r'(?i)(?<!\w)((?:meeting\s+)?pass[ -]?code|meeting\s+password)(\s*(?:is\s+|[:=#]\s*)?)(\d{3}[ -]\d{3}(?!\d)|[^\s,;()<>]{3,32})')


def without_meeting_passcodes(value):
    """This text with a meeting's passcode replaced: only near "Meeting ID" or a meeting link (_MEETING, 400
    characters either side), so a sign-in passcode stays what it is."""
    value = str(value or '')
    if 'pass' not in value.lower() or not _MEETING.search(value):
        return value
    meetings = [m.start() for m in _MEETING.finditer(value)]
    return _MEETING_PASSCODE.sub(lambda m: m.group(1) + m.group(2) + mark(CODE) if any(abs(m.start() - at) <= 400 for at in meetings)
                                 else m.group(0), value)


def has_code(value):
    """Whether this text holds a one-time code, by the rule text() replaces them by (never a zip, order or promo code,
    nor a meeting's passcode: without_meeting_passcodes). The one check for what a connected AI or a family question
    may read of a message (ai_access.has_code)."""
    value = without_meeting_passcodes(value)
    lower = value.lower()
    return any(w in lower for w in _CODE_WORDS) and _near(value, _CODE_WORDS, 160, 160, _codes) != value


# ------------------------------------------------------------------ temporary signed URLs

_SIGNED_STRICT = {'x-amz-signature', 'x-amz-credential', 'x-amz-security-token', 'x-goog-signature',
                  'x-goog-credential', 'access_token', 'id_token', 'refresh_token', 'auth_token', 'authtoken', 'api_key',
                  'apikey', 'client_secret', 'password', 'otp', 'jwt', 'login_token', 'reset_token', 'invite_token',
                  'temp_token', 'magic_token'}
_SIGNED_LOOSE = {'signature', 'sig', 'token', 'key', 'auth', 'policy', 'secret', 'sas', 'magic'}  # only a value shaped like one
_PARAM = re.compile(r'([?&#;]|&amp;)([A-Za-z][A-Za-z0-9_.-]{0,40})=([^&#\s"\'<>\\]{1,4096})')


def _signed(name, value, query):
    name = name.casefold()
    if _PLACEHOLDER.fullmatch(value):
        return False
    if name in _SIGNED_STRICT:
        return True
    if name == 'code':  # an OAuth callback's code, never ?code=fr or a discount code
        return re.search(r'[?&#;]state=', query) is not None and len(value) >= 8 and not _SLUG.fullmatch(value)
    return name in _SIGNED_LOOSE and not _SLUG.fullmatch(value) and (len(value) >= 24 or (len(value) >= 12 and re.search(r'\d', value) is not None))


def _url(text):
    out, last = [], 0
    for match in _PARAM.finditer(text):
        start = max(text.rfind(c, 0, match.start()) for c in ' \n"\'')
        if _signed(match.group(2), match.group(3), text[start + 1:match.end() + 300]):
            out += [text[last:match.start(3)], mark(SIGNATURE)]
            last = match.end(3)
    return ''.join(out) + text[last:] if out else text


# ------------------------------------------------------------------ the scrubber

def _shapes(text):
    for hints, pattern in _SHAPES:
        if any(h in text for h in hints):
            text = pattern.sub(mark(SECRET), text)
    return text


# Each pattern runs only on text that has one of its words (a plain `in`, much faster than the pattern): text with none
# of them costs almost nothing.
_STEPS = (
    (('',), _shapes),
    (('://',), lambda t: _URL_PASSWORD.sub(lambda m: m.group(1) + mark(SECRET) + m.group(3), t)),
    (('bearer', 'basic'), lambda t: _BEARER.sub(lambda m: m.group(1) + m.group(2) + mark(SECRET), t)),
    (('authorization', 'cookie', 'x-api-key'), lambda t: _HEADER.sub(_header, t)),
    (('=',), _url),
    (_CODE_WORDS, lambda t: _near(t, _CODE_WORDS, 160, 160, _codes)),
    (('pass', 'secret', 'token', 'key', 'wachtwoord', 'senha', 'contrase'),
     lambda t: _near(t, ('pass', 'secret', 'token', 'key', 'wachtwoord', 'senha', 'contrase'), 40, 600, lambda p: _KEY_VALUE.sub(_key_value, p))),
    (_COMMAND_WORDS, lambda t: _near(t, _COMMAND_WORDS, 80, 600, _command_line)),
)


def _codes(part):
    part = _CODE_AFTER.sub(lambda m: m.group(1) + m.group(2) + mark(CODE), part)
    part = _CODE_BEFORE.sub(lambda m: mark(CODE) + m.group(2) if _one_time(m.group(3)) else m.group(0), part)
    part = _GENERIC.sub(lambda m: m.group(1) + mark(CODE) if _one_time(m.group(2)) else m.group(0), part)
    part = _ENTER.sub(lambda m: m.group(1) + mark(CODE) if _near_words(_SIGN_IN, m.string, m.start(), m.end())
                      and not _shop(m) else m.group(0), part)
    part = _USE_TO.sub(lambda m: m.group(1) + mark(CODE) + m.group(3), part)  # its own words say what it is for
    part = _VERB_CODE.sub(lambda m: m.group(0) if _shop(m) else m.group(1) + mark(CODE), part)
    part = _BELOW.sub(lambda m: m.group(1) + m.group(2) + mark(CODE) if _near_words(_SIGN_IN, m.string, m.start(), m.end())
                      and not {w.casefold().strip('.,') for w in m.group(1).split()} & _NOT_BELOW
                      and not _TRAVEL.search(m.string[max(m.start() - 80, 0):m.end()]) else m.group(0), part)
    return _CONFIRM.sub(lambda m: m.group(0) if _TRAVEL.search(m.string[max(m.start() - 80, 0):m.start()]) else m.group(1) + mark(CODE), part)


def _shop(match, reach=80):
    """Shop or travel words near a code (checkout, 10% off, a kiosk, a booking): a discount's or a door's code"""
    around = match.string[max(match.start() - reach, 0):match.end() + reach]
    return _SHOP.search(around) is not None or _TRAVEL.search(around) is not None


def _near(text, words, before, after, step):
    """step run only on the stretches of text around these words: a long page with a word or two costs what those
    stretches cost. A match reaches less far than before/after, so none is cut at a stretch's edge."""
    lower = text.lower()
    if len(lower) != len(text) or len(text) < 4 * (before + after):
        return step(text)
    spans = []
    for word in words:
        at = lower.find(word)
        while at != -1:
            spans.append((max(at - before, 0), min(at + len(word) + after, len(text))))
            at = lower.find(word, at + 1)
    if not spans:
        return text
    spans.sort()
    out, last, merged = [], 0, [list(spans[0])]
    for start, end in spans[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    for start, end in merged:
        out += [text[last:start], step(text[start:end])]
        last = end
    return ''.join(out) + text[last:]


def text(value):
    """This text with its secrets, one-time codes and URL signatures replaced; anything else comes back unchanged."""
    if not isinstance(value, str) or len(value) < 6:
        return value
    out = value
    for words, step in _STEPS:
        if any(w in out.lower() for w in words):
            out = step(out)
    return out


_FIELD_KEYS = ('type', 'name', 'field', 'label', 'autocomplete', 'inputType', 'id')
_FILLED = ('value', 'text')  # what a password field was filled with (a browser step)


def scrub(value, key=None, depth=0):
    """A JSON-shaped value with every string scrubbed (text), the whole value of a secret's key (`password`, `api_key`,
    `Authorization`, …) replaced, and JSON inside a string scrubbed as JSON. Numbers, booleans, None and dict keys stay."""
    if isinstance(value, str):
        if key is not None and _secret_value(_name(key), value):
            return mark(SECRET)
        if value[:1] in '[{' and depth < 8:  # a tool's output is often JSON in a string: its keys say what is secret
            try:
                inner = json.loads(value)
            except ValueError:
                inner = None
            if isinstance(inner, (dict, list)):
                cleaned = scrub(inner, None, depth + 1)
                return value if cleaned == inner else json.dumps(cleaned, ensure_ascii=False)
        return text(value)
    if depth > 64:  # deeper than any tool's output: left as it is rather than walked without end
        return value
    if isinstance(value, dict):
        password = any(isinstance(value.get(k), str) and _name(value[k]) in _STRICT_NAMES | {'onetimecode'} for k in _FIELD_KEYS)
        return {k: mark(SECRET) if password and k in _FILLED and isinstance(v, str) and v.strip() and not _PLACEHOLDER.fullmatch(v.strip())
                else scrub(v, k, depth + 1) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [scrub(v, key, depth + 1) for v in value]
    return value


def dumps(db, value, keep=(), **kwargs):
    """json.dumps of this value as a kept store keeps it: scrubbed, unless this connection's journal_scrub is off.
    `keep`: top-level keys the Machine wrote itself and reads back to run (a skills run's import handle), left as they are."""
    if not on(db):
        return json.dumps(value, **kwargs)
    if keep and isinstance(value, dict):
        return json.dumps({k: v if k in keep else scrub(v, k, 1) for k, v in value.items()}, **kwargs)
    return json.dumps(scrub(value), **kwargs)


def kept(db, value):
    """A text value as a kept store keeps it (an error line, a call id): scrubbed, unless journal_scrub is off."""
    return text(value) if on(db) else value


# ------------------------------------------------------------------ old rows: counted, never changed

def found(value):
    """{kind: how many} the scrubber would take out of this stored value (a JSON text is read as JSON)."""
    if isinstance(value, bytes) or value is None:
        return dict.fromkeys(KINDS, 0)
    before = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    after = scrub(value)
    after = after if isinstance(after, str) else json.dumps(after, ensure_ascii=False)
    if after == before:
        return dict.fromkeys(KINDS, 0)
    return {kind: max(after.count(mark(kind)) - before.count(mark(kind)), 0) for kind in KINDS}


SCAN = {'preparation_calls': ('call_id', 'params', 'result', 'error'), 'profile_runs': ('evidence',)}


def scan(db, limit=None):
    """Rows already kept that hold a secret, a one-time code or a signed URL: counts only, per store. It only reads
    (run it on a read-only connection, as `assistant journal-scan` does): no row is changed or deleted. limit: at most
    this many rows per table, newest first; None reads them all, one at a time."""
    out = {}
    for table, columns in SCAN.items():
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone():
            continue
        present = [c for c in columns if c in {r[1] for r in db.execute(f'PRAGMA table_info({table})')}]
        if not present:
            continue
        counts = {'rows': 0, 'with_any': 0, **dict.fromkeys(KINDS, 0)}
        where = ' WHERE evidence IS NOT NULL' if table == 'profile_runs' else ''
        sql = f"SELECT {','.join(present)} FROM {table}{where} ORDER BY rowid DESC" + (' LIMIT ?' if limit else '')
        for row in db.execute(sql, (int(limit),) if limit else ()):
            counts['rows'] += 1
            hits = set()
            for value in tuple(row):
                hits |= {kind for kind, n in found(value).items() if n}
            counts['with_any'] += 1 if hits else 0
            for kind in hits:
                counts[kind] += 1
        out['profile_runs.evidence' if table == 'profile_runs' else table] = counts
    return out


def scan_text(counts):
    lines = ['Kept run detail written before journal_scrub, read-only: rows that hold each kind (nothing was changed).']
    for store, c in counts.items():
        lines.append(f"  {store:<22} {c['rows']:>7} rows  {c['with_any']:>5} with any  {c[SECRET]:>5} secret  "
                     f"{c[CODE]:>5} one-time code  {c[SIGNATURE]:>5} signed URL")
    if not counts:
        lines.append('  No kept run detail here.')
    return '\n'.join(lines)
