"""One-shot model turns on the owner's ChatGPT plan over The Machine's own official sign-in (docs/models.md, Direct calls).

Only with that sign-in (machine/credentials/own_chatgpt.py: off by default) and a model of ChatGPT's as
OpenClaw's: a one-shot turn (model_service.run) asks OpenAI's public Responses API itself instead of running an agent turn
in OpenClaw's Gateway. Do it runs and chats with tools stay on OpenClaw.

A turn is the Machine's own work unless its caller says the owner asked for it (`asked`): that needs the owner's second
yes. Without a yes, for what another person started (OWN), without the plan, with a model the account doesn't list, or when OpenAI didn't take
the call, it raises Down and OpenClaw takes the turn. A turn can have pictures with it, or one look on the web by OpenAI itself
(https://developers.openai.com/siwc/token-sharing-open-source/preview-limitations: no sound, and no other tool of theirs). Once an answer has begun, or may be on its
way, it is never sent again. A usage limit is the owner's to lift: the turn ends there and says so, never around it.

The body holds only what OpenAI's page for this route allows (always streamed, never stored, no output cap). The token is
in the header of calls to URL and MODELS alone: never in a log, an error, an address, or on to another host."""
from __future__ import annotations

import base64
import http.client
import json
import re
import threading
import time
import urllib.error
import urllib.request

import i18n
from machine.models import direct as model_direct
from machine.help.chat import Unavailable, too_long
from machine import feature_flags, openclaw_off
from machine.config import LOG
from machine.credentials import own_chatgpt
from machine.models.direct import Down

LAYER = 1
URL = 'https://api.openai.com/v1/responses'
MODELS = 'https://api.openai.com/v1/models'
AGENT = 'the-machine'
WORD = 'Reply with the single word: ready'
INSTRUCTIONS = 'You are a personal assistant.\nCurrent model identity: {ref}. If asked what model you are, answer with this value for the current run.'
LISTED = 6 * 3600     # seconds the account's model list is kept
LIMIT_REST = 900      # and how long after a usage limit before OpenAI is asked again
REST = (30, 900)      # after a passing failure: the first wait, doubled up to the last
# OpenAI is too busy for this one turn and answered none of it. On a paid plan about one call in seven ended so within a second and the next one
# worked (our own calls on 2026-12-30), so it is asked again after these seconds, before anything rests.
BUSY = frozenset({'server_is_overloaded', 'server_error', 'slow_down'})
AGAIN = (1, 3)
# Too busy again: that turn goes to this model of the same plan, which had room while GPT-6.2 Sol had none (2026-12-30). No other model has one: the
# plan gave the chosen model, so nobody goes further down than this.
WHEN_BUSY = {'gpt-6.2-sol': 'gpt-6.1-sol'}
# So many busy answers of the chosen model within so many seconds, and none of it that worked in between: turns start with that other one for so
# many seconds, then one turn tries the chosen one again (full). Each turn lost 4 to 5 seconds to it before (2026-12-30).
FULL = (2, 120, 300)
LIMIT = 'subscription_sharing_usage_limit_exceeded'
NOT_ELIGIBLE = 'subscription_sharing_user_not_eligible'
UNSUPPORTED = 'subscription_sharing_unsupported_capability'
# What may go over the owner's plan, by the turn's `purpose`: what they ask for, or their own Machine's work on what is theirs.
# OpenAI's terms (https://openai.com/policies/sign-in-with-chatgpt-terms/, 3.1): "Another user's activity must not trigger
# requests to the authenticated user's account." So a turn someone else starts (`family_question`), and a new purpose until it
# is on this list, goes OpenClaw's way. The Slack bot's writer is this Machine's own person (BotApp.bot_refusal).
OWN = frozenset('''
    admin_papers ai_draft batch_review birthday_wished board_stages bot bring_in bug_gate change_lesson discoveries done_elsewhere draft_check draft_language
    experiments fact_ties first_pass goals graph_describe handled_step help history_notes inbox_cleanup kept_lessons lasting learned_skills
    meeting_notes meeting_prep memory_import message_reply missed_work model_check morning_story notes_people one_turn one_turn_change
    opportunities owed_check own_question page_review person_summary photo plan_look private_check project_about project_split project_stalled promise_check promise_look promise_twins
    reading_digest recurring reorder result_check routine_claim routine_trigger same_ask same_item school_days search_answer search_plan secondhand
    settled shop_rank spam_pass stay_in_touch subscriptions trip_extract unsubscribe_page
    words_only
'''.split())
# A plan can lack a model that is chosen here (seen on the free plan through OpenClaw's sign-in on 2026-12-25; this one takes paid plans only): then these, in this order, on the same
# sign-in. Only when OpenAI says that the model isn't there, never at a limit, a timeout or an outage: those pass, and the model stays.
STAND_INS = ('gpt-6.1-sol', 'gpt-6-luna')
NOT_THERE = re.compile(r'model_not_found|model is not supported|model .{0,80}does not exist', re.I)
PART = re.compile(r'image|picture|vision|\btools?\b|web.?search|reasoning|effort', re.I)  # what an answer names when it refuses that part of a turn, not the model
FIELD = re.compile(r'(prompt_cache|input|content|reasoning|text|tool|model|image|instructions|store|stream|include|invalid|unsupported|unknown|missing)(_[a-z]+)+')
SAID = frozenset("""a an and are at be been cannot does effort empty exceeds expected for found from image in input instructions invalid is it length limit
    long maximum message messages missing model must no not of on one only or parameter plan prompt reasoning request required role search
    support supported supports text than the this to too tokens tool tools type unknown unsupported use value verbosity was web when with
    without""".split())  # _plain
NOT_ON_PLAN = 'Your ChatGPT plan doesn’t have this model. | model_not_found'  # the check of a model that is chosen here (model_fallback.turn)
OPTIONAL = {'prompt_cache_key', 'text'}  # left out from then on when OpenAI says it doesn't take one of these

_lock = threading.Lock()
_state = {}  # client id: {'models', 'models_at', 'limited', 'rest', 'fails', 'without', 'lacks': {model: when}, 'busy': {model: [when]}, 'full': {model: until}}, in memory only


class Lacks(Down):
    """The plan doesn't have this model."""


def takes(config, model=None):
    """Whether to try this first: the sign-in is offered here, and the model is one of ChatGPT's (request() has the rest)."""
    ref = own_chatgpt.offered(config) and model_direct.chatgpt_ref(config, model)
    return bool(ref) and ref[0] == model_direct.PROVIDER and not model_direct.api_key_route(config, ref)


def answers(config):
    """Whether this sign-in could do all the AI work, whichever AI is in use now: it answered, and the owner said yes to both."""
    view = own_chatgpt.status(config)
    return all(view.get(k) for k in ('signed_in', 'plan', 'answered', 'background'))


def ready(config):
    """Whether it can do that now: ChatGPT is the AI in use too."""
    return answers(config) and takes(config)


def limited(config):
    """Whether OpenAI said the plan, or its limit for this app, is used up a moment ago (Settings says where to look)."""
    return any(state.get('limited', 0) > time.monotonic() for state in _state.values()) and own_chatgpt.offered(config)


def pause(config):
    """Why the Machine's own work on this plan waits at its limit, as background_pause says it; None when it may go."""
    left = max((state.get('limited', 0) for state in list(_state.values())), default=0) - time.monotonic()
    if left <= 0 or not takes(config):
        return None
    view = own_chatgpt.status(config)
    if not (view.get('plan') and view.get('background')):
        return None  # that work goes through OpenClaw
    return {'window': 'limit', 'until': int(time.time() + left) + 1, 'limited': True}


def ask_again():
    """The next turn asks, also before the limit's rest is over: the owner pressed something."""
    with _lock:
        for state in _state.values():
            state.pop('limited', None)


class Busy(Down):
    """OpenAI had no room for the turn and answered none of it: it can be asked again."""


def forget():
    """After a sign-in or sign-out: what was learned about the last one is over."""
    with _lock:
        _state.clear()


def most(name):
    """The effort for the levels max and ultra: the highest the model takes, as OpenClaw sends it (tests/fixtures/openclaw_thinking.json).
    What ultra adds in OpenClaw is planning and helpers, which a turn without tools has no use for."""
    return 'high' if 'astra' in name else 'max' if 'gpt-6' in name else 'xhigh'


def lacks(client_id, name):
    """OpenAI said that this plan doesn't have the model: remembered as long as the list of models is."""
    with _lock:
        _state.setdefault(client_id, {}).setdefault('lacks', {})[name] = time.monotonic()


def lacking(client_id, name):
    return time.monotonic() - _state.get(client_id, {}).get('lacks', {}).get(name, -LISTED) < LISTED


def there(config, client_id, name):
    """The model for work that is set to `name`: that one, or while the plan lacks it the first of STAND_INS it has, never one above it.
    None: none is left. Where OpenClaw is, it takes what this plan lacks here, as before."""
    if not openclaw_off.on(config):
        return None if lacking(client_id, name) else name
    after = STAND_INS[STAND_INS.index(name) + 1:] if name in STAND_INS else STAND_INS
    return next((n for n in (name, *after) if not lacking(client_id, n)), None)


def when_busy(client_id, name):
    """The model that takes a turn `name` had no room for, twice. None: there is none, or this plan lacks it."""
    other = WHEN_BUSY.get(name)
    return other if other and not lacking(client_id, other) else None


def full(client_id, name):
    """Whether turns start with the other model for now: True, False, or 'try' for the one turn that asks the chosen one again. The others go on
    with the other model until that one is back."""
    with _lock:
        until = _state.setdefault(client_id, {}).setdefault('full', {})
        if name not in until:
            return False
        if until[name] > time.monotonic():
            return True
        until[name] = time.monotonic() + FULL[2]
        return 'try'


def _no_room(client_id, name):
    """The chosen model had no room for a turn once more."""
    with _lock:
        state, at = _state.setdefault(client_id, {}), time.monotonic()
        busy = state.setdefault('busy', {})
        recent = busy[name] = [t for t in busy.get(name, ()) if at - t < FULL[1]] + [at]
        if len(recent) < FULL[0] or name in state.setdefault('full', {}):
            return
        state['full'][name] = at + FULL[2]
    LOG.info('chatgpt plan has no room, turns start with another model busy=%s model=%s', name, WHEN_BUSY[name])


def _had_room(client_id, name, tried):
    with _lock:
        state = _state.setdefault(client_id, {})
        state.get('busy', {}).pop(name, None)
        over = tried and state.get('full', {}).pop(name, None)
    if over:
        LOG.info('chatgpt plan has room again model=%s', name)


def instead(config, model):
    """The model that does the work set to `model` while the plan lacks that one (there), for Settings: from memory alone, no sign-in is asked."""
    ref = model_direct.chatgpt_ref(config, model)
    with _lock:
        clients = list(_state)
    return next((there(config, client, ref[1]) for client in clients if lacking(client, ref[1])), None) if ref else None


def missing(config, model):
    """Whether OpenAI just said that the owner's plan doesn't have this model."""
    ref = model_direct.chatgpt_ref(config, model)
    try:
        return bool(ref) and lacking(own_chatgpt.access(config, False)[1], ref[1])
    except own_chatgpt.Refused:
        return False


def request(config, text, model, thinking, purpose, client_id, without=(), images=(), search=False):
    """The body for this turn, or Down for a level nobody knows. images: (bytes, type) of each. search: it looks on the web once, in
    OpenAI's index (as openclaw-plugin/web-search.ts), and always does: an answer from memory has no source.
    With `prompt_cut`, a text that says how much of its start stays the same (machine/prompts/cut.py) goes as two messages of
    the same person: OpenAI reuses a prompt's start only up to where a message ends. The plan refuses the marks its API has for this inside one
    message ("prompt_cache_options is not supported on this model", and the same for prompt_cache_breakpoint: 2026-12-28). Both stay the
    user's: the first holds what other people wrote too, so it never goes as a developer's message."""
    name = model_direct.chatgpt_ref(config, model)[1]
    ref = f'{model_direct.PROVIDER}/{name}'
    level = model_direct.level(config, ref, thinking)
    fixed = getattr(text, 'fixed', 0) if feature_flags.on(config, 'prompt_cut') else 0
    texts = [text[:fixed], text[fixed:]] if 0 < fixed < len(text) else [text]
    messages = [{'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': one}]} for one in texts]
    messages[-1]['content'] += [{'type': 'input_image', 'image_url': f'data:{mime};base64,{base64.b64encode(data).decode()}'} for data, mime in images]
    body = {'model': name, 'store': False, 'stream': True, 'instructions': INSTRUCTIONS.format(ref=ref),
            'input': messages, 'text': {'verbosity': 'low'}, 'prompt_cache_key': model_direct.cache_key(client_id, purpose, ref)}
    if level == 'off':
        if '-codex' not in name:
            body['reasoning'] = {'effort': 'none'}
    elif level in model_direct.EFFORT:
        body['reasoning'] = {'effort': model_direct.EFFORT[level]}
    elif level in ('max', 'ultra'):
        body['reasoning'] = {'effort': most(name)}
    else:
        raise Down('level')
    if search:
        body.update(tools=[{'type': 'web_search', 'external_web_access': False, 'search_context_size': 'low'}], tool_choice='required')
    return {key: value for key, value in body.items() if key not in without}


def _send(url, token, body, timeout, opener):
    headers = {'Authorization': f'Bearer {token}', 'User-Agent': AGENT, 'Accept': 'text/event-stream' if body else 'application/json',
               **({'Content-Type': 'application/json'} if body else {})}
    if body and body.get('prompt_cache_key'):
        # The plan reuses the start of a prompt only within a session named here; the key alone did nothing (our own calls on
        # 2026-12-23: 0 of 5 follow-ups without it, all with it; not in OpenAI's docs)
        headers['session-id'] = body['prompt_cache_key']
    call = urllib.request.Request(url, data=json.dumps(body, ensure_ascii=False).encode() if body else None, headers=headers)
    return (opener or own_chatgpt.send)(call, timeout=timeout)


def _said(error):
    """(code, param, whether it says that the model isn't there, its words for the log) of an error answer, '' where it has none."""
    text = ''
    try:
        text = error.read(20_000).decode('utf-8', 'replace')
        found = json.loads(text).get('error')
        found = found if isinstance(found, dict) else {}
        return str(found.get('code') or ''), str(found.get('param') or '').partition('.')[0], _not_there(error.code, text), _plain(found.get('message'))
    except (OSError, ValueError, AttributeError):
        return '', '', _not_there(error.code, text), ''
    finally:
        error.close()


def _plain(words):
    """An error's words for the log: only those that every refusal is made of and a field's own name. Anything else can be a piece of a
    prompt or an account, and is a dot."""
    return ' '.join(w if w.strip('.,:;').casefold() in SAID or FIELD.fullmatch(w.strip('.,:;')) else '·' for w in str(words or '').split()[:30])


def _not_there(status, text):
    said = NOT_THERE.search(text)
    if status not in (400, 403, 404, 422) or not (said or status == 404):
        return False
    # "This model is not supported with image input" is about the picture: the plan has the model
    return bool(said) and 'supported' not in said[0].lower() or not PART.search(text)


def _rests(state, seconds=None):
    state['fails'] = state.get('fails', 0) + 1
    state['rest'] = time.monotonic() + (seconds or min(REST[1], REST[0] * 2 ** (state['fails'] - 1)))


def _offers(state, name, token, opener):
    """Whether the account lists this model. The list is asked for at most every LISTED seconds."""
    if time.monotonic() - state.get('models_at', -LISTED) >= LISTED:
        with _send(MODELS, token, None, 10, opener) as response:
            found = json.loads(response.read(2_000_000))
        state['models'] = {m.get('slug') for m in found['models'] if isinstance(m, dict)}
        state['models_at'] = time.monotonic()
    return name in state['models']


def at_limit():
    return Unavailable(i18n.t('Your ChatGPT plan is at its limit. See Usage in ChatGPT’s settings.'), reason='plan_limit')


def run(config, text, model=None, thinking=None, timeout=120, usage=None, purpose=None, on_text=None, asked=False, opener=None, images=(), search=False):
    """One turn's reply text. Raises Down (OpenAI has not answered any of it: OpenClaw's path) or help_chat.Unavailable
    (its answer had begun or may be on its way, or the plan is at its limit)."""
    try:
        return _run(config, text, model, thinking, timeout, usage, purpose, on_text, asked, opener, images, search)
    except own_chatgpt.Refused as refused:
        LOG.debug('chatgpt plan call left to OpenClaw code=%s', refused)
        raise Down(str(refused)) from None
    except Down as down:
        LOG.info('chatgpt plan call left to OpenClaw code=%s', down)
        raise


def _run(config, text, model, thinking, timeout, usage, purpose, on_text, asked, opener, images=(), search=False):
    if purpose not in OWN:
        raise Down('not_own')
    deadline = time.monotonic() + float(timeout)
    client_id = own_chatgpt.access(config, not asked)[1]
    name = model_direct.chatgpt_ref(config, model)[1]
    # The check asks about the chosen model alone, so that Settings and the hosting service hear that the plan doesn't have it
    found = name if purpose == 'model_check' else there(config, client_id, name)
    # The check never: it says whether the chosen model answers
    other = when_busy(client_id, found) if found == name and purpose != 'model_check' else None
    waits, busy_on = list(AGAIN[:1] if other else AGAIN), None
    chosen, now_full = found, bool(other) and full(client_id, found)
    if now_full == 'try':
        waits = []  # it was busy all along: no second try before the other one takes this turn
    elif now_full:
        found, other = other, found  # and should that one be busy too, the chosen one is asked after all
    while found:
        try:
            answer = _asked(config, text, f'{model_direct.PROVIDER}/{found}', thinking, deadline, usage, purpose, on_text, asked, opener, images, search)
            if found == chosen:
                _had_room(client_id, found, now_full == 'try')
            elif busy_on and not now_full:
                LOG.info('chatgpt plan was busy, another model answered purpose=%s busy=%s model=%s', purpose, busy_on, found)
            return answer
        except Lacks:
            lacks(client_id, found)
            if busy_on:  # the plan has the chosen model, so this turn waits for that one instead of going further down
                raise _passing(_state.setdefault(client_id, {}), 'busy') from None
            other, waits = None, list(AGAIN)
            found = None if purpose == 'model_check' else there(config, client_id, name)
        except Busy as busy:
            if found == chosen and when_busy(client_id, found) and purpose != 'model_check':
                _no_room(client_id, found)
            if not waits and other:
                busy_on, found, other, waits = found, other, None, list(AGAIN[:1])
                continue
            wait = waits.pop(0) if waits else None
            if wait is None or time.monotonic() + wait >= deadline:
                with _lock:
                    state = _state.setdefault(client_id, {})
                raise _passing(state, str(busy)) from None
            LOG.info('chatgpt plan is busy, asked again purpose=%s code=%s', purpose, busy)
            time.sleep(wait)
    raise Down('model')


def _asked(config, text, model, thinking, deadline, usage, purpose, on_text, asked, opener, images=(), search=False):
    token, client_id = own_chatgpt.access(config, not asked)
    with _lock:
        state = _state.setdefault(client_id, {})
    if state.get('limited', 0) > time.monotonic():
        raise at_limit()
    if state.get('rest', 0) > time.monotonic() and not (asked and openclaw_off.on(config)):  # someone waits, and nothing else can answer them
        raise Down('resting')
    if images and 'spark' in model_direct.chatgpt_ref(config, model)[1]:
        raise Down('images')  # these read words only
    body = request(config, text, model, thinking, purpose, client_id, state.get('without', ()), images, search)
    special = bool(images), search, (body.get('reasoning') or {}).get('effort') in ('max', 'xhigh')  # what not every account or model takes
    kind = (body['model'], *special)
    if state.get(kind, 0) > time.monotonic():
        raise Down('resting')
    sent = False
    for again in (False, True):
        try:
            if not _offers(state, body['model'], token, opener):
                raise Lacks('model')
            sent = True
            response = _send(URL, token, body, max(1, deadline - time.monotonic()), opener)
            break
        except urllib.error.HTTPError as error:
            status, (code, param, gone, words) = error.code, _said(error)
            if status == 401 and not again:  # once more with a new token: nothing was answered
                token, client_id = own_chatgpt.access(config, not asked, refused=token)
                continue
            if gone and sent:  # first: also for a photo or a search it is the model that the plan lacks, and the stand-in may take it
                raise Lacks('model') from None
            if status in (400, 422) and code not in (LIMIT, NOT_ELIGIBLE):  # it names what it doesn't take: without that nobody knows what to mend
                LOG.warning('chatgpt plan refused a turn purpose=%s status=%s code=%s param=%s said=%s', purpose, status, _plain(code) or '-', _plain(param.partition('[')[0]) or '-', words or '-')
            if any(special) and status in (400, 403, 404, 422) and code not in (LIMIT, NOT_ELIGIBLE):  # this kind of turn only: plain ones go on
                state[kind] = time.monotonic() + LISTED
                raise Down(f'http_{status}') from None
            if sent and status >= 500 and code not in (LIMIT, NOT_ELIGIBLE):
                raise Busy(f'http_{status}') from None
            _turned_down(config, state, client_id, status, code, param)
        except TimeoutError:
            if sent:
                raise too_long() from None  # it may be answering: never again
            raise _passing(state, 'models_timeout') from None
        except urllib.error.URLError as error:  # never the whole turn sent
            raise _passing(state, type(error.reason).__name__) from None
        except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError):
            if sent:
                raise model_direct.gone() from None
            raise _passing(state, 'models') from None
    try:
        answer = model_direct.finish(response, deadline, (model_direct.PROVIDER, body['model']), usage, on_text)
    except Down as down:
        if getattr(down, 'code', None) == LIMIT:
            state['limited'] = time.monotonic() + LIMIT_REST
            raise at_limit() from None
        if NOT_THERE.search(str(getattr(down, 'code', None))):
            raise Lacks('model') from None
        if getattr(down, 'code', None) in BUSY:
            raise Busy(str(down)) from None
        if any(special):
            state[kind] = time.monotonic() + REST[1]
            raise
        raise _passing(state, str(down)) from None
    state.update(fails=0, rest=0, limited=0)
    state.get('lacks', {}).pop(body['model'], None)
    return answer


def works(token, opener=None, timeout=30):
    """Whether a new sign-in answers a word, before it takes the place of one that works (own_chatgpt.Attempt)."""
    return answers_on(token, None, opener, timeout) is True


def answers_on(token, name, opener=None, timeout=30):
    """Whether it answers a word on this model (None: the smallest it has). False: this plan doesn't have that model. None: no answer, for
    whatever reason, so it says nothing about the model."""
    try:
        with _send(MODELS, token, None, 10, opener) as response:
            names = [m['slug'] for m in json.loads(response.read(2_000_000))['models']]
    except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError) as error:
        if isinstance(error, urllib.error.HTTPError):
            error.close()
        return None
    if name:
        return _word(token, name, opener, timeout) if name in names else False
    said = None
    for one in sorted(names, key=lambda n: not n.endswith('-luna'))[:3]:  # the list can name one that this plan doesn't have
        if (said := _word(token, one, opener, timeout)) is not False:
            break
    return said


def _word(token, name, opener, timeout):
    body = {'model': name, 'store': False, 'stream': True, 'instructions': 'You are a personal assistant.', 'text': {'verbosity': 'low'},
            'input': [{'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': WORD}]}]}
    try:
        return bool(model_direct.finish(_send(URL, token, body, timeout, opener), time.monotonic() + timeout, (model_direct.PROVIDER, name))) or None
    except urllib.error.HTTPError as error:
        return False if _said(error)[2] else None
    except Down as down:
        return False if NOT_THERE.search(str(getattr(down, 'code', None))) else None
    except (Unavailable, OSError, http.client.HTTPException, ValueError, KeyError, IndexError, TypeError):
        return None


def _passing(state, code):
    _rests(state)
    return Down(code)


def _turned_down(config, state, client_id, status, code, param):
    """What an error answer means for the next turns. Always raises."""
    if code == LIMIT:
        state['limited'] = time.monotonic() + LIMIT_REST
        raise at_limit()
    if code == NOT_ELIGIBLE:
        own_chatgpt.not_eligible(config, client_id)  # asking again changes nothing until they sign in again
    elif code == UNSUPPORTED and param in OPTIONAL:
        state['without'] = {*state.get('without', ()), param}
    else:
        _rests(state, REST[1] if status in (401, 403) else None)
    raise Down(f'http_{status}')
