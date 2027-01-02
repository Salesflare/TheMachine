"""One look with tools for a finding: a run of our own engine (kind `finding`) that reads the owner's messages and calendar and
hands over one answer. It can change nothing and reaches nobody: no web, as what it reads is private, no sending, no saving, no sign-in, no browser, no commands, no files.

Whoever asks fixes the area: the run's lookups get that area's connections whatever it asks for (machine/engine/tools/signals.py), and every
message is checked against it once more (App.for_a_finding). The notes memory has no area, so it isn't there.

The run is known here only while somebody waits for it. After a restart nobody does: what is left of it reads nothing and ends."""
import json
import threading

KIND = 'finding'
SECONDS = 300  # the kind's own time (machine/engine/kinds)
ROOM = (60_000, 4_000)  # tokens in and out that have to be left in the purse before one begins
_lock, _now = threading.Lock(), {}
TYPES = {'object': dict, 'array': list, 'string': str, 'boolean': bool, 'null': type(None)}


def begin(job, area, accounts, schema):
    with _lock:
        _now[job] = {'area': area, 'accounts': list(accounts), 'schema': schema, 'answer': None, 'end': None, 'over': threading.Event()}


def of(job):
    with _lock:
        return _now.get(job)


def reads(job):
    """What its lookups may see: {'account_ids', 'area'}."""
    run = of(job)
    if not run:
        raise ValueError('Nobody waits for this look any more. Stop.')
    return {'account_ids': list(run['accounts']), 'area': run['area']}


def give(job, answer):
    """The run's answer, kept when it has the shape that was asked for. What is wrong with it is said back."""
    run = of(job)
    if not run:
        raise ValueError('Nobody waits for this look any more. Stop.')
    wrong = amiss(answer, run['schema'])
    if wrong:
        raise ValueError('Not kept. ' + wrong + ' Call finding_result again with the whole answer.')
    run['answer'] = answer
    return {'kept': True}


def waits(job):
    run = of(job)
    return bool(run) and run['answer'] is None


def ended(job, status, error, tokens, model):
    """The engine is done with it: {'status', 'error', 'tokens_in', 'tokens_out', 'model'} for who waits."""
    run = of(job)
    if run:
        run['end'] = {'status': status, 'error': error, 'tokens_in': tokens[0], 'tokens_out': tokens[1], 'model': model}
        run['over'].set()


def take(job):
    """It is over for who asked: the answer, or None, and how it ended, or None."""
    with _lock:
        run = _now.pop(job, None)
    return (run['answer'], run['end']) if run else (None, None)


def amiss(value, schema, at='answer'):
    """What is wrong with a value against the parts of JSON Schema these looks use: type, enum, properties, required, items, maxItems, maxLength. '' when nothing."""
    types = schema.get('type')
    types = types if isinstance(types, list) else [types] if types else []
    number = type(value) is int or type(value) is float and 'number' in types
    if types and not (number and {'integer', 'number'} & set(types) or any(isinstance(value, TYPES[t]) for t in types if t in TYPES)):
        return f'{at} is {" or ".join(types)}.'
    if 'enum' in schema and value not in schema['enum']:
        return f'{at} is one of {json.dumps(schema["enum"])}.'
    if isinstance(value, str) and len(value) > schema.get('maxLength', len(value)):
        return f'{at} has at most {schema["maxLength"]} characters.'
    if isinstance(value, list):
        if len(value) > schema.get('maxItems', len(value)):
            return f'{at} has at most {schema["maxItems"]} entries.'
        return next((wrong for n, v in enumerate(value) if (wrong := amiss(v, schema.get('items') or {}, f'{at}[{n}]'))), '')
    if isinstance(value, dict):
        known = schema.get('properties') or {}
        lost = [k for k in schema.get('required') or () if k not in value]
        if lost:
            return f'{at} needs {", ".join(lost)}.'
        if schema.get('additionalProperties') is False and (more := [k for k in value if k not in known]):
            return f'{at} has no {", ".join(map(str, more))}.'
        return next((wrong for k, v in value.items() if k in known and (wrong := amiss(v, known[k], f'{at}.{k}'))), '')
    return ''
