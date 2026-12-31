"""Whether the AI really answers: one tiny model call with no content of the owner's (model_fallback.PROMPT; on a Claude
sign-in Claude Code's own print mode, the executable and sign-in reviews run on: model_fallback.turn), made when an
AI connects (a sign-in or a key: the main model changed, or nothing was checked yet), before the first look starts.

A sign-in that exists is not enough (models.model_ready reads only that): a first look once started while the Claude
sign-in was still finishing, and the owner then waited hours for a first to-do (2026-10-27). So the first look waits
for a check that passed (models.has_model(answered=db)). A failed check keeps the owner on the AI step with the
provider's own error (short, behind Details), and is made again a minute later, then 2, then every 5 minutes (hourly
while Claude Code says it is signed out: signed_out), and at once when a sign-in changes (a reconnect: file times only,
never what the files hold).

When the main model fails its check, or the first look's last pass failed, another AI the owner has signed in (a
fallback in OpenClaw's config, or a model of another provider the Gateway lists) is checked the same way; the first
look then runs on the first one that answers (App.first_look_model).

The check is stored as the milestone `model_check`: {model, ok, at, error, limit ('quota' or 'limit' when the provider
said so: limit), free_tier (a limit a free-tier key explains: free_tier), key_refused (the provider refused the owner's
own API key: key_refused; no fallback then), no_model (the owner's own key works, but not for this model: NO_MODEL), stamp, failed (failures in a row), fallback, fallback_at}. A check stopped at a usage limit is the
owner's state, not a bug: it stays out of the error reports and says it lifts by itself (an account out of credits:
add credits); it is checked again on the same rounds, so the first look starts within minutes of the reset. Read by the hosted agent for the setup page (health `model.check`).

Once a check passed and before any review ran, the Gateway's agent runtime is readied for the first look (warm_up):
Gateway RPCs only, no model call."""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
import re
import subprocess
import time

from machine.models import budget as model_budget
import model_fallback
from machine import model_family
from machine import ai_training, claude_signin
from machine import openclaw_cli, openclaw_off, ours_first
from machine.credentials.refresh import REVOKED
from machine.credentials.vault import VAULT, folder
from models import claude_plan_route, key_configured, oauth_configured, signin_provider

NAME = 'model_check'
PROMPT = model_fallback.PROMPT  # fixed: nothing of the owner's goes out
RETRY_SECONDS = (60, 120, 300)  # a failed check is made again this long after its 1st, 2nd, 3rd and later failure in a row
# A Claude sign-in that Claude Code says it can't use (claude_signin.said_signed_out) only comes back when the owner signs
# in again, which changes the sign-in's files (checked again at once): till then hourly, not every 5 minutes (hosted
# Machines signed out for days checked all day long, 2026-11)
SIGNED_OUT_SECONDS = 3600
SOON_SECONDS = 20  # never two checks closer than this, also when a sign-in changed in between
FALLBACK_SECONDS = 300  # a fallback is looked for again at most this often
TIMEOUT = model_fallback.TIMEOUT
ERROR_CHARS = 300
FALLBACKS = 3  # at most this many other models checked per round
# A check that never reached the AI, in our own words (the cloud's ai_plan.py knows them too)
NOT_REACHED = (f'No answer within {TIMEOUT} seconds.', 'OpenClaw could not be started.')

# A check that stopped at a limit (limit), from the provider's words. A run's failure is read by the same words
# (preparation-run.mjs USAGE_LIMIT and its rate_limited line; tests/test_model_check.py holds them to it). Out of credits
# first (an API key's insufficient_quota, a billing hard limit, a spending limit): waiting won't help, credits will.
# Gemini's "429 You exceeded your current quota" is its per-minute limit: a limit, not out of credits.
QUOTA = re.compile(r'insufficient_quota|insufficient (?:credits|balance|funds)|out of credits|credit balance|spending limit|'
                   r'billing[ _]hard[ _]limit|payment required|\b402\b|billing error', re.I)
USAGE_LIMIT = re.compile(r'usage limit|(?:reached|hit) (?:your|the) [a-z0-9 -]*limit|limit (?:reached|exceeded)|insufficient_quota|'
                         r'quota exceeded|in cooldown|out of (?:credits|usage)', re.I)
RATE_LIMIT = re.compile(r'rate.?limit|\b429\b|needs a short break|asking us to slow down|usage-limit error', re.I)
# A key on its provider's free tier (Gemini's 429 names the quota, e.g. generate_content_free_tier_requests or
# ...PerModel-FreeTier): limits too low for The Machine that waiting never fixes, only billing or another AI does
# (check's free_tier). FREE_TIER_NAME turns the quota's long name into these words before SECRET would take it out.
FREE_TIER = re.compile(r'free[ _-]?tier', re.I)
FREE_TIER_NAME = re.compile(r'[\w./-]*free[_-]?tier[\w-]*', re.I)
# A request too long for the model ("max tokens", "context length ... limit exceeded"): no wait makes it fit
TOO_LONG = re.compile(r'max(?:imum)?[ _](?:output[ _])?tokens|context[ _](?:length|window)', re.I)
# A sign-in the provider refused: preparation-run.mjs REASONS reads a run's failure as auth_failed by the same words
# (tests/test_model_check.py holds them to it). A plan read full never makes one of these a limit.
AUTH = re.compile(r'unauthori[sz]ed|\b40[13]\b|forbidden|invalid api key|authentication|failed to authenticate|sign in again|not signed in|'
                  r'not logged in|run \/login|re-?authenticate|selected auth profile|(?:oauth|access) (?:token|session) (?:has )?'
                  r'(?:expired|been revoked)|expired and could not be refreshed|sign in to chatgpt again|\btoken_expired\b', re.I)
# OpenClaw rests a key of the owner's own in its config after the provider refused it or its billing (an auth or billing
# failure only, never a rate limit or a timeout), and says so instead of calling the provider: the key's, as AUTH is
KEY_RESTING = re.compile(r'API key for provider .{0,80}temporarily disabled after a provider auth/billing failure', re.I)
# OpenClaw resting a provider or a sign-in after a failure: it asks nobody and says only that, not why. The first cause stays
RESTING = re.compile(KEY_RESTING.pattern + r'|\(skipping all models\)|\bis in cooldown\b|auth_profile_cooldown|MODEL_FALLBACK_SKIPPED', re.I)
# A key that works, whose project or account doesn't have this model (OpenAI: 403 or 404 model_not_found, which OpenClaw words as a
# failed sign-in with the code behind it; Anthropic: 404 not_found_error; Mistral: invalid_model)
NO_MODEL = re.compile(r'model_not_found|invalid_model|does not have access to model|model .{0,80}does not exist|not_found_error|'
                      r'model .{0,80}is not found|no endpoints found', re.I)
# The other models of an OpenAI key that The Machine works well with, in this order, while its project doesn't have the main one
SIBLINGS = {'openai': ('gpt-6.1-sol', 'gpt-6-sol', 'gpt-6-luna')}
# A Gateway still starting or restarting (after a config change, on a new install): the check never reached the AI either
GATEWAY_DOWN = re.compile(r'Gateway not reachable|unavailable during gateway startup', re.I)
DEAD_GRANT = re.compile(r'\b(?:' + '|'.join(sorted(REVOKED)) + r'|token_invalidated)\b|'
                        r'\b(?:invalid refresh token|refresh token (?:has )?(?:expired|been revoked|already been used))\b', re.I)
OAUTH_REFRESH_FAILED = re.compile(r'oauth token refresh failed for ([a-z0-9._-]+):', re.I)

# What never shows from a provider's error: anything like a key or token, an address
SECRET = re.compile(r'(?i)\b(?:sk|rk|pk|key)-[A-Za-z0-9_-]{6,}|\bBearer\s+\S+|\b[A-Za-z0-9_\-]{32,}\b|[\w.+-]+@[\w-]+\.[\w.-]+')
ANSI = re.compile(r'\x1b\[[0-9;]*[A-Za-z]')


def sign_in_stamp(config):
    """When the sign-ins last changed, from the times of the files that hold them, never their contents: OpenClaw's
    config (a key, a ChatGPT sign-in, the model), Claude Code's credentials, and the end file of a setup-token sign-in
    (machine/claude_signin.py TOKEN_ENDS, written with its token), and The Machine's own sign-ins, sealed."""
    paths = (Path((openclaw_off.ai(config) or {}).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json'),
             Path.home() / '.claude' / '.credentials.json', Path.home() / '.claude' / 'the-machine-token.json',
             folder(config or {}) / VAULT)
    stamps = []
    for path in paths:
        try:
            stamps.append(str(int(path.stat().st_mtime)))
        except OSError:
            stamps.append('-')
    return ','.join(stamps)


def short_error(text):
    """A provider's error for Details: its first lines, at most ERROR_CHARS, with anything like a key taken out."""
    text = ANSI.sub('', str(text or ''))
    text = ' '.join(line.strip() for line in text.splitlines() if line.strip())
    text = SECRET.sub('…', FREE_TIER_NAME.sub('free tier', text))
    short = text[:ERROR_CHARS].rstrip()
    if FREE_TIER.search(text) and not FREE_TIER.search(short):  # Gemini names the quota last, past the cut
        short = short[:ERROR_CHARS - 12].rstrip() + ' (free tier)'
    return short or None


def _error(data, stderr):
    """The provider's message from `openclaw infer model run --json` or `openclaw agent --json`: its error, else the
    last lines it wrote."""
    for value in (data.get('error'), data.get('message'), data.get('errorMessage')):
        if isinstance(value, dict):
            value = value.get('message') or value.get('error')
        if isinstance(value, str) and value.strip():
            return short_error(value)
    lines = [line for line in str(stderr or '').splitlines() if line.strip()]
    return short_error('\n'.join(lines[-3:]))


def probe(config, model=None, run=openclaw_cli.run):
    """(ok, error): one tiny turn through the Gateway, on `model` alone when given, else on the main model. `error` is
    the provider's own message, short (short_error), or why there was none. The turn goes the way the model's work does
    (model_fallback.turn): a raw model call for keys and the ChatGPT sign-in, Claude Code's own print mode for a Claude
    sign-in (its Claude CLI route), which `infer model run` never takes. Raises openclaw_cli.SlotBusy when the turn never
    started for want of a slot: not checked, so no failure, no stale sign-in and no fallback (made again on the next round)."""
    try:
        ok, data, stderr = model_fallback.turn(config, model, run)
    except openclaw_cli.SlotBusy:
        raise
    except subprocess.TimeoutExpired:
        return False, NOT_REACHED[0]
    except OSError:
        return False, NOT_REACHED[1]
    if ok:
        return True, None
    return False, _error(data, stderr) or 'The model gave an empty answer.'


def ask_key(config, model):
    """One short question with the owner's own key straight to its provider, past OpenClaw: (ok, error), or None when there is no such
    way or no clear answer (machine/engine/account.py ask_key)."""
    from machine.engine import account  # only here: it is needed after a failure alone
    said = account.ask_key(config, model)
    return said and (said[0], short_error(said[1]))


def ask_by(config, model, by):
    """As ask_key, of an OpenAI model with what the owner chose for it ('plan' or 'key'), never the other one: always an answer."""
    from machine.engine import account  # as above
    ok, error = account.ask_by(config, model, by)
    return ok, short_error(error)


def model_name(ref):
    """gpt-6.1-sol: GPT-6.1 Sol, as the dashboard's modelName."""
    words = re.sub(r'-(?:\d{8}|latest)$', '', str(ref or '').split('@', 1)[0].split('/')[-1]).split('-')
    if words[0].lower() == 'gpt' and len(words) > 1:
        words[:2] = ['GPT-' + words[1]]
    return re.sub(r'(?<=\d) (?=\d)', '.', ' '.join(w if w[:1].isupper() else w.capitalize() for w in words))


def no_model(found):
    """For the page: which model the owner's key can't use, {'no_model': its name, 'provider': 'openai'}, else {}."""
    return {'no_model': model_name(found['model']), 'provider': str(found['model']).split('/')[0]} if found.get('no_model') else {}


def limit(error):
    """'quota' when the provider's error says the account is out of credits, 'limit' for a usage or rate limit that
    lifts by itself, else None. A request too long for the model (TOO_LONG) is neither."""
    text = str(error or '')
    if QUOTA.search(text):
        return 'quota'
    if TOO_LONG.search(text):
        return None
    return 'limit' if USAGE_LIMIT.search(text) or RATE_LIMIT.search(text) else None


def free_tier(found, model):
    """A failed check at a limit that a free tier explains: the provider's words name it (FREE_TIER), or a Gemini API
    key (google/; a Gemini sign-in is google-gemini-cli/) hit a rate limit on one tiny call. OpenClaw rewords Gemini's
    long 429 ("needs a short break"), so its words alone miss most, and a Gemini key that can't take one tiny call can't
    keep up anyway. Out of credits ('quota') says to add credits instead."""
    if found.get('ok') is not False or found.get('limit') != 'limit':
        return False
    return bool(FREE_TIER.search(found.get('error') or '')) or str(model or '').startswith('google/')


def unreached(found):
    """A failed check that never reached the AI (NOT_REACHED, or the Gateway still starting: GATEWAY_DOWN): nothing for
    the owner to do, it is made again within minutes (the dashboard says so instead of asking to sign in again). The same
    while OpenClaw still rests a key that does answer (resting), and while the next model is tried (trying)."""
    found = found or {}
    error = str(found.get('error') or '')
    if found.get('ok') is False and (found.get('resting') or found.get('trying')):
        return True
    return found.get('ok') is False and not found.get('limit') and (error in NOT_REACHED or bool(GATEWAY_DOWN.search(error)))


def plan_full(found, status, at=None):
    """The plan's own windows for this check's model read full until a reset still to come (`status`,
    model_usage.model_status limit_resets_at; not its limit_reached, which a usage reading that stopped early or a revoked
    sign-in's old windows keep true), and the check's error is one a full plan explains: not one that never reached the
    AI (NOT_REACHED), nor a sign-in refused (AUTH, Claude Code's signed-out words among them)."""
    status, error = status or {}, str(found.get('error') or '')
    resets = status.get('limit_resets_at')
    if status.get('model') != found.get('model') or not isinstance(resets, (int, float)) or resets <= (at or time.time()):
        return False
    return not (error in NOT_REACHED or AUTH.search(error))


def limit_note(found, status, at=None):
    """{'limit': 'quota' or 'limit'} for the line under a failed check, else {}: the provider's words (limit), else a
    plan read full (plan_full). The check's stored limit (check) and the health report say the same (review.py)."""
    kind = limit(found.get('error')) or ('limit' if plan_full(found, status, at) else None)
    return {'limit': kind} if kind else {}


def plan_note(found, status):
    """{'plan': 'chatgpt' or 'claude', 'plan_free': True when its provider says the account is free} for the line about
    the plan under a failed check, else {}. Claude needs a paid plan: also when its plan is unknown. Codex comes with
    ChatGPT's free plan too: only when ChatGPT says the account is free. `status` is what Settings shows
    (model_usage.model_status): nothing is read for this. Not for a check that never reached the AI, a limit reached, an
    API key or another provider, nor a plan its provider says is paid."""
    status = status or {}
    if found.get('error') in NOT_REACHED or found.get('limit') or limit_note(found, status) or status.get('model') != found.get('model'):
        return {}
    plan = 'chatgpt' if status.get('chatgpt') else 'claude' if status.get('claude_plan') else None
    kind = ai_training.plan_kind(status.get('plan'))
    if not plan or kind not in (('free',) if plan == 'chatgpt' else (None, 'free')):
        return {}
    return {'plan': plan, **({'plan_free': True} if kind else {})}


WARM_KEY = 'agent:main:assistant-warm-up'


def warm_up(config, run=openclaw_cli.try_run, clock=None):
    """(ok, seconds): readies the Gateway's agent runtime for the first look, with no model call. A new Gateway's first
    agent run loads and builds its tools (the bridge's included) before it reaches the model, about 3.5 of 8 seconds
    on a quiet desktop and more on a busy one. The same work done ahead through the Gateway's own RPCs (a throwaway
    session and its tools.effective, then the session deleted) leaves the first review only the rest. Nothing of the
    owner's is read or sent, and no tokens are spent. Background work: raises openclaw_cli.SlotBusy when another
    `openclaw` command runs, to be tried again (a throwaway session left behind is fine: the next create finds it)."""
    if openclaw_off.on(config) or ours_first.runs(config, model_fallback.configured(config)[0], 'review'):
        return True, 0.0  # nothing to ready: our own engine has no such start
    clock = clock or time.monotonic
    binary = str((config or {}).get('openclaw') or 'openclaw')

    def call(method, params):
        try:
            result = run([binary, 'gateway', 'call', method, '--json', '--timeout', '60000', '--params', json.dumps(params)],
                         capture_output=True, text=True, timeout=TIMEOUT)
            return result.returncode == 0
        except openclaw_cli.SlotBusy:
            raise
        except (OSError, subprocess.TimeoutExpired):
            return False
    start = clock()
    call('sessions.create', {'key': WARM_KEY})  # already there (a warm-up cut off before its delete) is fine too
    ok = call('tools.effective', {'sessionKey': WARM_KEY})
    call('sessions.delete', {'key': WARM_KEY, 'deleteTranscript': True})
    return ok, clock() - start


def last(db):
    """The last check ({model, ok, at, error, ...}), or None before the first."""
    row = db.execute('SELECT detail FROM milestones WHERE name=?', (NAME,)).fetchone()
    try:
        found = json.loads(row[0] or 'null') if row else None
    except ValueError:
        return None
    return found if isinstance(found, dict) else None


def ask_recheck(db):
    """A review failed while the last check passed: check the AI again soon (due), so a sign-in that lapsed since shows
    as a failed check with the provider's own words (ModelCheckFailed in the error reports), and its comeback
    (recovered_at) lets the reviews go again at once. Nothing before a first check, nor when one failed already: those
    are checked again by themselves. A check is of the main model of its time; another main model is checked anew (due)."""
    from machine.store.first_look import note_model_check
    found = last(db)
    if found and found.get('ok') and not found.get('recheck') and found.get('at'):
        note_model_check(db, {**found, 'recheck': True})


AWAY_FRESH = 900  # seconds a failed check says something: it is made again well within this (RETRY_SECONDS)


def away(found, provider, now_text):
    """Whether this check says that the provider doesn't answer: it is down, and it is no limit, sign-in or refused key, and no fallback answers."""
    if not found or found.get('ok') is not False or str(found.get('model') or '').split('/')[0] != provider or found.get('fallback') or any(found.get(k) for k in ('limit', 'signed_out', 'key_refused', 'no_model')):
        return False
    return (dt.datetime.fromisoformat(now_text) - dt.datetime.fromisoformat(found['at'])).total_seconds() < AWAY_FRESH


def answering(db):
    """The AI answered its last check and nothing failed since that asks for another (ask_recheck)."""
    found = last(db)
    return bool(found and found.get('ok') and not found.get('recheck'))


def answered_since(db, at):
    """The AI answered a check made at or after `at` (ISO text): it works, whatever failed before it."""
    found = last(db)
    return bool(found and found.get('ok') and not found.get('recheck') and str(found.get('at') or '') >= str(at or ''))


def recovered_since(db, at):
    """The AI failed its check and answered again after `at` (ISO text): a sign-in or an outage came back."""
    found = last(db)
    return bool(found and found.get('ok') and str(found.get('recovered_at') or '') > str(at or ''))


def passed(db, model):
    """The main model `model` answered its last check."""
    found = last(db)
    return bool(found and found.get('model') == model and found.get('ok'))


def fallback(db, model):
    """The other model the first look runs on while `model` fails its check (or failed the first look's last pass),
    when one answered: its ref, or None."""
    found = last(db)
    return found.get('fallback') if found and found.get('model') == model and isinstance(found.get('fallback'), str) else None


def key_refused(db, model):
    """The main model `model` failed its last check because its provider refused the owner's own API key (check's
    key_refused): no other AI stands in for the first look, which says to add a new key or use another AI."""
    found = last(db)
    return bool(found and found.get('model') == model and found.get('ok') is False and found.get('key_refused'))


def _seconds(found, key, current):
    try:
        return (current - dt.datetime.fromisoformat(found[key])).total_seconds()
    except (KeyError, TypeError, ValueError):
        return float('inf')


def signed_out(found, model):
    """The last check of `model` failed with Claude Code's words for a sign-in it can't use (claude_signin.said_signed_out).
    Only on the Claude CLI route: the caller asks models.claude_plan_route."""
    return bool(model and found and found.get('model') == model and not found.get('ok')
                and claude_signin.said_signed_out(found.get('error')))


def oauth_signed_out(config, found, model):
    """Provider of a confirmed OpenClaw OAuth lapse on the current model, else None.

    A general auth failure, or a refresh that only asks to retry, does not establish a dead grant.
    """
    if not found or found.get('model') != model or found.get('ok'):
        return None
    provider = signin_provider(model)
    error = str(found.get('error') or '').lower()
    if not provider or limit(error):
        return None
    if provider == 'chatgpt' and 'sign in to chatgpt again' in error:
        return provider
    refresh_failed = OAUTH_REFRESH_FAILED.search(error)
    if refresh_failed:
        return provider if signin_provider(refresh_failed[1]) == provider and DEAD_GRANT.search(error) else None
    if (DEAD_GRANT.search(error) or re.search(r'\btoken_expired\b', error)) and (
            str(model).startswith('openai-codex/') or oauth_configured(config, model)):
        return provider
    return None


def oauth_epoch(found, provider):
    """A stable key through retries, including the first failure after a working check.

    Use the same key before the first check so broker revocation and the ensuing failed check are one lapse.
    Older rows use their saved check time until the next check can persist the key.
    """
    if not found or signin_provider(found.get('model')) != provider:
        return 'unchecked'
    return found.get('oauth_epoch') or found.get('at') or 'unchecked'


def due(found, model, stamp, current, claude=False):
    """Whether to check `model` now: not checked yet (a new install, a new sign-in, another main model), or its last check
    failed and either a sign-in changed since (a reconnect: at once) or RETRY_SECONDS passed (SIGNED_OUT_SECONDS while
    Claude Code says it is signed out, `claude`: the main model runs through Claude Code)."""
    if not model:
        return False
    if not found or found.get('model') != model:
        return True
    if found.get('ok') and not found.get('recheck'):
        return False
    since = _seconds(found, 'at', current)
    if found.get('ok'):  # a review failed after it passed (ask_recheck): once, after SOON_SECONDS
        return since >= SOON_SECONDS
    if since < SOON_SECONDS:
        return False
    if found.get('stamp') != stamp:
        return True
    if claude and signed_out(found, model):
        return since >= SIGNED_OUT_SECONDS
    return since >= RETRY_SECONDS[min(max(int(found.get('failed') or 1), 1), len(RETRY_SECONDS)) - 1]


def candidates(config, model, catalog=None):
    """Other AIs the owner has signed in, to fall back to: OpenClaw's fallbacks billed apart from `model`
    (model_fallback.separate), then the first model of each other provider the Gateway lists (chat_model.Catalog rows,
    signed-in ones only, each provider's recommended first). At most FALLBACKS."""
    primary, fallbacks = model_fallback.configured(config)
    found = model_fallback.separate(primary or model, fallbacks, config)
    own = model_budget.provider_of(primary or model)
    seen = {own, *(model_budget.provider_of(m) for m in found)}
    for row in catalog or []:
        ref = row.get('ref') if isinstance(row, dict) else None
        provider = model_budget.provider_of(ref)
        if provider and provider not in seen and not model_family.astra(ref):
            found.append(ref)
            seen.add(provider)
    return found[:FALLBACKS]


def siblings(model, catalog=None):
    """The other models of the same provider to try while the owner's key can't use `model`: SIBLINGS, else the first ones the
    provider lists. Never an Astra model: it is only ever the owner's own pick."""
    own = str(model).split('/')[0]
    listed = [row['ref'] for row in catalog or [] if isinstance(row, dict) and str(row.get('ref')).startswith(own + '/')]
    refs = [f'{own}/{name}' for name in SIBLINGS.get(own, ())] or listed
    return [ref for ref in refs if ref != model and not model_family.astra(ref)][:FALLBACKS]


def check(found, config, model, now_text, run=None, status=None, ask=None):
    """The main model's check, made now: the new state to save. A failure's limit (limit_note, with the plan's windows in
    `status`) is kept with it: the dashboard and the health report (the setup page) read that one.

    ask: ask_key. A model the owner's key can't use is asked for there first, so that OpenClaw doesn't rest the whole
    provider again at every check, and the next model can answer; and so is why, when OpenClaw rests it and says no more."""
    same = bool(found) and found.get('model') == model and not found.get('ok')
    own = key_configured(config, model)
    ask = ask or (ask_key if run is None else lambda *_: None)
    said = ask(config, model) if same and found.get('no_model') and own else None
    if said and not said[0] and NO_MODEL.search(said[1] or ''):
        ok, error = said
    else:
        ok, error = (run or probe)(config, None)
    rests = False
    if not ok and RESTING.search(error or ''):
        said = said or (ask(config, model) if own else None)
        if said and said[0]:
            rests = True  # it answers: only OpenClaw still waits
        elif said:
            error = said[1]
        elif same and found.get('error') and not RESTING.search(found['error']) and not unreached(found):
            error = found['error']  # the first cause, not that OpenClaw waits since
    resting = not ok and bool(KEY_RESTING.search(error or ''))
    if not ok and same and (error == NOT_REACHED[0] and limit(found.get('error')) or resting and limit(found.get('error')) == 'quota'):
        # A key at its provider's limit, a free-tier Gemini key above all, often runs out the clock instead of saying
        # so: the limit it said last still holds (its words kept), so the limit banner and Needs you stay and no error
        # report is made for what is the owner's limit (2026-12: such checks alternated limit and timeout). A key
        # OpenClaw rests after it ran out of credits (KEY_RESTING) still says to add credits.
        error = found['error']
        resting = False
    failed = 0 if ok else (int(found.get('failed') or 0) + 1 if same else 1)
    out = {'model': model, 'ok': ok, 'at': now_text, 'stamp': sign_in_stamp(config), 'failed': failed}
    if error:
        out['error'] = error
    if rests:
        out['resting'] = True
    elif not ok and own and NO_MODEL.search(error or ''):
        out['no_model'] = True  # the key works: another model is tried (look_for_fallback), and the page says what to allow
    elif not ok:
        provider = signin_provider(model)
        if provider:
            out['oauth_epoch'] = oauth_epoch(found, provider)
        if ended := oauth_signed_out(config, out, model):
            out['signed_out'] = ended  # the hosting control plane reads it (cloud/included_lapse.py)
        elif claude_plan_route(config) and signed_out(out, model):
            out['signed_out'] = 'claude'  # Claude Code's own words: its agent reports the AI as signed out by it
        else:
            out.update(limit_note(out, status))  # for the setup page too (health first_cards.model_check)
            if free_tier(out, model):
                out['free_tier'] = True  # Needs you says to use a key with billing on, or Included AI
            elif not out.get('limit') and (AUTH.search(error or '') or resting) and own:
                out['key_refused'] = True  # the owner's own key, refused: Needs you asks for a new one, or Included AI
    if ok and found and found.get('model') == model and not found.get('ok'):
        out['recovered_at'] = now_text  # it failed, now it answers: reviews that failed meanwhile go again at once
    elif ok and found and found.get('model') == model and found.get('recovered_at'):
        out['recovered_at'] = found['recovered_at']
    if found and found.get('model') == model and not ok:  # a fallback that answered stays until it is looked for again
        out.update({k: found[k] for k in ('fallback', 'fallback_at', *(('trying',) if out.get('no_model') else ())) if k in found})
    return out


def due_fallback(found, current):
    """Whether to look for a fallback now: never looked, or FALLBACK_SECONDS since the last look."""
    return _seconds(found or {}, 'fallback_at', current) >= FALLBACK_SECONDS


def look_for_fallback(found, config, model, catalog, now_text, current, run=None, ask=None):
    """While the main model fails (its check, or the first look's last pass): the first other model that answers its
    check, at most every FALLBACK_SECONDS. The new state to save, or None when nothing was looked at. A check that got no
    slot (openclaw_cli.SlotBusy) ends the look with nothing saved, so it is made again on the next round."""
    if not due_fallback(found, current):
        return None
    out = {**found, 'fallback_at': now_text}
    out.pop('fallback', None)
    out.pop('trying', None)
    ask = ask or (ask_key if run is None else lambda *_: None)
    for ref in siblings(model, catalog) if found.get('no_model') else ():  # another model of the same key first
        said = ask(config, ref)
        if said and not said[0]:
            continue  # not that one either: OpenClaw isn't asked, it would rest the provider for it
        if (run or probe)(config, ref)[0]:
            return {**out, 'fallback': ref}
        if said:
            return {**out, 'trying': ref}  # it answers, and OpenClaw will once its rest is over: looked for again
    for ref in candidates(config, model, catalog):
        ok, _ = (run or probe)(config, ref)
        if ok:
            out['fallback'] = ref
            break
    return out
