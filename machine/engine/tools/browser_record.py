"""What is saved of a run's browser calls (the to-do's steps, and the conversation it can go on from): what was typed only where
the page says the field is no secret, and of a script only its length. A code from the owner's mail or a password typed by a
reference has no name beside it, so journal_scrub can't know it. The model itself reads everything as it is."""
from __future__ import annotations

import json
import re

LAYER = 3
KINDS = ('click', 'clickCoords', 'resize', 'type', 'fill', 'select', 'press', 'hover', 'scrollIntoView', 'drag', 'wait', 'evaluate', 'batch')
GONE = '[not kept]'
CODE = re.compile(r'\d(?:[ -]?\d){3,7}')  # also in a field that says nothing of a code
LITERAL = re.compile(r"""(['"`])((?:(?!\1)[^\\\n]|\\.)*)\1""")
PUT = re.compile(r'(?:value|textContent|innerText|innerHTML)\W{0,4}$|(?:insertText|setAttribute|setRangeText)\W')
SCRIPT = re.compile(r'The script gave <<<PAGE.*?\nPAGE>>>', re.S)
FAILED = re.compile(r'The script failed: [^\n]*')


def call(run, params):
    return _step(run, params) if isinstance(params, dict) else params


def said(run, text):
    """A result, an error or the model's own words, without what was typed in secret and without what a script gave."""
    if not isinstance(text, str):
        return text
    text = FAILED.sub('The script failed (its words are not kept)', SCRIPT.sub(lambda m: f'The script gave {len(m[0])} characters (not kept)', text))
    for word in sorted(_typed(run), key=len, reverse=True):
        for form in {word, json.dumps(word, ensure_ascii=False)[1:-1]}:
            text = re.sub(r'(?<!\w)' + re.escape(form) + r'(?!\w)', GONE, text)
    return text


def _typed(run):
    if getattr(run, 'typed', None) is None:
        run.typed = set()
    return run.typed


def _step(run, step):
    inner = step.get('request') if isinstance(step.get('request'), dict) else {}
    whole = {**step, **inner}
    kind = whole.get('kind') or (step.get('action') if step.get('action') in KINDS else None)
    open_field = kind == 'wait' or _open(run, whole)
    out = {key: _value(run, key, value, open_field) for key, value in step.items()}
    if inner:
        out['request'] = {key: _value(run, key, value, open_field) for key, value in inner.items()}
    return out


def _value(run, key, value, open_field):
    if key in ('actions', 'fields') and isinstance(value, list):
        return [_step(run, v) if isinstance(v, dict) else v for v in value]
    if key in ('text', 'value', 'promptText') and isinstance(value, (str, int, float)) and not isinstance(value, bool):
        if open_field and key != 'promptText' and not CODE.fullmatch(str(value).strip()) or value == '':
            return value
        return _hidden(run, str(value))
    if key == 'key' and isinstance(value, str) and len(value) == 1:  # a code can be typed key by key
        return GONE
    if key == 'fn' and isinstance(value, str):
        for word in LITERAL.finditer(value):  # what it types is hidden in the answers after it too
            if word[2] and (CODE.fullmatch(word[2].strip()) or PUT.search(value[max(0, word.start() - 40):word.start()])):
                _hidden(run, word[2])
        return f'[a script of {len(value)} characters, not kept]'
    return value


def _hidden(run, value):
    if len(value.strip()) >= 4:
        _typed(run).add(value.strip())
    return GONE


def _open(run, step):
    """Whether the page says this step's field is no secret. One that isn't known is taken for one."""
    browser = getattr(run, 'browser', None)
    tabs = list(browser.chrome.tabs.values()) if browser and browser.chrome else []
    ref = re.fullmatch(r'\[?e?(\d+)\]?', str(step.get('ref') or '').strip())
    if ref:
        return next((tab.secret[int(ref[1])] is False for tab in tabs if int(ref[1]) in tab.secret), False)
    want = ' '.join(str(step.get('name') or '').split()).replace('"', "'").casefold()
    alike = [c for c in list(browser.tab.controls.values()) if want in c['name'].casefold()] if want and tabs and browser.tab else []
    return bool(alike) and not any(c['secret'] for c in alike)
