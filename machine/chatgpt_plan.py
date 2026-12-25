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
import threading
import time
import urllib.error
import urllib.request

import i18n
import model_direct
from help_chat import Unavailable, too_long
from machine.config import LOG
from machine.credentials import own_chatgpt
from model_direct import Down

LAYER = 1
URL = 'https://api.openai.com/v1/responses'
MODELS = 'https://api.openai.com/v1/models'
AGENT = 'the-machine'
WORD = 'Reply with the single word: ready'
INSTRUCTIONS = 'You are a personal assistant.\nCurrent model identity: {ref}. If asked what model you are, answer with this value for the current run.'
LISTED = 6 * 3600     # seconds the account's model list is kept
LIMIT_REST = 900      # and how long after a usage limit before OpenAI is asked again
REST = (30, 900)      # after a passing failure: the first wait, doubled up to the last
LIMIT = 'subscription_sharing_usage_limit_exceeded'
NOT_ELIGIBLE = 'subscription_sharing_user_not_eligible'
UNSUPPORTED = 'subscription_sharing_unsupported_capability'
# What may go over the owner's plan, by the turn's `purpose`: what they ask for, or their own Machine's work on what is theirs.
# OpenAI's terms (https://openai.com/policies/sign-in-with-chatgpt-terms/, 3.1): "Another user's activity must not trigger
# requests to the authenticated user's account." So a turn someone else starts (`family_question`), and a new purpose until it
# is on this list, goes OpenClaw's way. The Slack bot's writer is this Machine's own person (BotApp.bot_refusal).
OWN = frozenset('''
    ai_draft batch_review board_stages bot bring_in bug_gate change_lesson discoveries done_elsewhere draft_check draft_language
    experiments fact_ties first_pass goals graph_describe handled_step help history_notes kept_lessons learned_skills
    meeting_notes meeting_prep memory_import message_reply missed_work model_check notes_people one_turn one_turn_change
    opportunities owed_check person_summary photo project_about project_split project_stalled promise_check promise_twins
    reading_digest recurring reorder result_check routine_claim routine_trigger same_item search_answer search_plan secondhand
    settled shop_rank spam_pass stay_in_touch subscriptions trip_extract unsubscribe_page
    words_only
'''.split())
OPTIONAL = {'prompt_cache_key', 'text'}  # left out from then on when OpenAI says it doesn't take one of these

_lock = threading.Lock()
_state = {}  # client id: {'models', 'models_at', 'limited', 'rest', 'fails', 'without'}, in memory only


def takes(config, model=None):
    """Whether to try this first: the sign-in is offered here, and the model is one of ChatGPT's (request() has the rest)."""
    ref = own_chatgpt.offered(config) and model_direct.chatgpt_ref(config, model)
    return bool(ref) and ref[0] == model_direct.PROVIDER and not model_direct.api_key_route(config, ref)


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


def forget():
    """After a sign-in or sign-out: what was learned about the last one is over."""
    with _lock:
        _state.clear()


def most(name):
    """The effort for the levels max and ultra: the highest the model takes, as OpenClaw sends it (tests/fixtures/openclaw_thinking.json).
    What ultra adds in OpenClaw is planning and helpers, which a turn without tools has no use for."""
    return 'high' if 'astra' in name else 'max' if 'gpt-6' in name else 'xhigh'


def request(config, text, model, thinking, purpose, client_id, without=(), images=(), search=False):
    """The body for this turn, or Down for a level nobody knows. images: (bytes, type) of each. search: it looks on the web once, in
    OpenAI's index (as openclaw-plugin/web-search.ts), and always does: an answer from memory has no source."""
    name = model_direct.chatgpt_ref(config, model)[1]
    ref = f'{model_direct.PROVIDER}/{name}'
    level = model_direct.level(config, ref, thinking)
    body = {'model': name, 'store': False, 'stream': True, 'instructions': INSTRUCTIONS.format(ref=ref),
            'input': [{'type': 'message', 'role': 'user', 'content': [
                {'type': 'input_text', 'text': text},
                *({'type': 'input_image', 'image_url': f'data:{mime};base64,{base64.b64encode(data).decode()}'} for data, mime in images)]}],
            'text': {'verbosity': 'low'}, 'prompt_cache_key': model_direct.cache_key(client_id, purpose, ref)}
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
    """(code, param) of an error answer, '' where it has none."""
    try:
        found = json.loads(error.read(20_000)).get('error')
        found = found if isinstance(found, dict) else {}
        return str(found.get('code') or ''), str(found.get('param') or '').partition('.')[0]
    except (OSError, ValueError, AttributeError):
        return '', ''
    finally:
        error.close()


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
    token, client_id = own_chatgpt.access(config, not asked)
    with _lock:
        state = _state.setdefault(client_id, {})
    if state.get('limited', 0) > time.monotonic():
        raise at_limit()
    if state.get('rest', 0) > time.monotonic():
        raise Down('resting')
    if images and 'spark' in model_direct.chatgpt_ref(config, model)[1]:
        raise Down('images')  # these read words only
    body = request(config, text, model, thinking, purpose, client_id, state.get('without', ()), images, search)
    kind = bool(images), search, (body.get('reasoning') or {}).get('effort') in ('max', 'xhigh')  # what not every account or model takes
    if state.get(kind, 0) > time.monotonic():
        raise Down('resting')
    sent = False
    for again in (False, True):
        try:
            if not _offers(state, body['model'], token, opener):
                raise Down('model')
            sent = True
            response = _send(URL, token, body, max(1, deadline - time.monotonic()), opener)
            break
        except urllib.error.HTTPError as error:
            status, (code, param) = error.code, _said(error)
            if status == 401 and not again:  # once more with a new token: nothing was answered
                token, client_id = own_chatgpt.access(config, not asked, refused=token)
                continue
            if any(kind) and status in (400, 403, 404, 422) and code not in (LIMIT, NOT_ELIGIBLE):  # this kind of turn only: plain ones go on
                state[kind] = time.monotonic() + LISTED
                raise Down(f'http_{status}') from None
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
        if any(kind):
            state[kind] = time.monotonic() + REST[1]
            raise
        raise _passing(state, str(down)) from None
    state.update(fails=0, rest=0, limited=0)
    return answer


def works(token, opener=None, timeout=30):
    """Whether a new sign-in answers a word, before it takes the place of one that works (own_chatgpt.Attempt)."""
    try:
        with _send(MODELS, token, None, 10, opener) as response:
            names = [m['slug'] for m in json.loads(response.read(2_000_000))['models']]
        name = next((n for n in names if n.endswith('-luna')), names[0])  # the smallest, where it is there
        body = {'model': name, 'store': False, 'stream': True, 'instructions': 'You are a personal assistant.', 'text': {'verbosity': 'low'},
                'input': [{'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': WORD}]}]}
        return bool(model_direct.finish(_send(URL, token, body, timeout, opener), time.monotonic() + timeout, (model_direct.PROVIDER, name)))
    except urllib.error.HTTPError as error:
        error.close()
    except (Down, Unavailable, OSError, http.client.HTTPException, ValueError, KeyError, IndexError, TypeError):
        pass
    return False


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
        _rests(state, REST[1] if status in (401, 403, 404) else None)
    raise Down(f'http_{status}')
