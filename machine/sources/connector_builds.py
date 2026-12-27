"""Writing a new connector in our own engine (kind 'connector'): the folder one is written in. That is a copy of the app, so
nothing the model writes is in the running app before every check passed; then its files are put in place, the connector itself last.

root()/<session>/  build.json: what was asked; app/: the copy; texts.json: the new texts, as {key: {language: text}};
                   tests.txt: what the last checks said; files.json: its files once the copy is gone; <job>.json: how that run ended

One session for one request: the owner's answer to a question goes on in it, as a next run (job)."""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

APP = Path(__file__).resolve().parents[2]
SERVICE = re.compile(r'[a-z][a-z0-9_]{1,30}')
LEFT_OUT = ('.git', 'node_modules', '__pycache__', 'target')
KEPT = 7 * 86_400  # seconds a folder waits for an answer or another try
MOST = 4500  # seconds of one build, its copy and start included; its run has 3600
QUESTIONS = 2  # the owner is asked at most, for one request
TEXTS = 200  # new texts of one connector


def root():
    return Path(os.environ.get('XDG_CACHE_HOME') or Path.home() / '.cache') / 'the-machine-connectors'


def session_of(request_id):
    return hashlib.sha256(f'connector {request_id}'.encode()).hexdigest()[:24]


def session_of_job(job):
    session = str(job).partition('-')[0]
    if not re.fullmatch('[0-9a-f]{24}(-[0-9a-f]{12})?', str(job)):
        raise ValueError('No such build.')
    return session


def folder(job):
    return root() / session_of_job(job)


def load(path, missing=None):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return missing


def save(path, data, text=None):
    """Whole or not at all."""
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fresh = path.with_name(f'.{path.name}.new')
    fresh.write_text(json.dumps(data, ensure_ascii=False) if text is None else text, encoding='utf-8')
    os.replace(fresh, path)


def begin(given):
    """The run for this request, made once: the same request, answers and try are the same run. Returns its job."""
    service, name = str(given.get('service') or ''), ' '.join(str(given.get('name') or '').split())[:60]
    if not SERVICE.fullmatch(service) or not name or not given.get('request_id'):
        raise ValueError('A build needs request_id, service and name.')
    answers = [{'question': str(a.get('question') or '')[:500], 'answer': str(a.get('answer') or '')[:2000]} for a in given.get('answers') or [] if isinstance(a, dict)][-8:]
    session = session_of(given['request_id'])
    job = session + '-' + hashlib.sha256(json.dumps([answers, str(given.get('try') or '')]).encode()).hexdigest()[:12]
    build = load(root() / session / 'build.json') or {}
    if build and build['answers'] == answers and result(build['job']) is None and time.time() - build['at'] < MOST:
        return build['job']  # it goes on: the one who asks may have started again meanwhile
    if build.get('job') != job:
        clear()
        save(root() / session / 'build.json', {'job': job, 'service': service, 'name': name, 'details': str(given.get('details') or '')[:4000], 'answers': answers,
                                              'state': 'waiting', 'at': time.time()})
    return job


def update(job, **changed):
    path = folder(job) / 'build.json'
    save(path, {**(load(path) or {}), **changed})


def result(job):
    return load(folder(job) / f'{job}.json')


def ended(job, **said):
    """How this run ended: the first one said counts."""
    if result(job) is None:
        save(folder(job) / f'{job}.json', said)
    return result(job)


def clear():
    """Folders nobody came back to."""
    for old in root().iterdir() if root().is_dir() else ():
        if re.fullmatch('[0-9a-f]{24}', old.name) and time.time() - ((load(old / 'build.json') or {}).get('at') or 0) > KEPT:
            shutil.rmtree(old, ignore_errors=True)


def languages(app=APP):
    return sorted(p.stem for p in (app / 'i18n').glob('*.json') if p.stem not in ('en', 'not-ui'))


def own_files(service, app=APP):
    """The only files a new connector may have (as the agent's contribution() shares them)."""
    slug = service.replace('_', '-')
    return [f'docs/help/{slug}.md', *(f'docs/help/{lang}/{slug}.md' for lang in languages(app)), f'source-notes/{service}.md',
            f'tests/test_connector_{service}.py', f'connectors/{service}.py']  # in the order they are put in place


def service_file(service):
    return f'connectors/{service}.py'


def shipped(app=APP):
    """The files The Machine came with."""
    return set(filter(None, subprocess.run(['git', 'ls-files', '-z'], cwd=app, capture_output=True, timeout=60, check=True).stdout.decode().split('\0')))


def prepare(job, app=APP):
    """A fresh copy of the app as it is now, with what an earlier run of this build wrote, or else the template."""
    here, build = folder(job), load(folder(job) / 'build.json')
    service, copy, fresh = build['service'], here / 'app', here / 'app.new'
    before = written(job)
    shutil.rmtree(fresh, ignore_errors=True)
    ours, new = shipped(app), subprocess.run(['git', 'ls-files', '-zo', '--exclude-standard'], cwd=app, capture_output=True, timeout=60, check=False).stdout.decode().split('\0')
    if service_file(service) in ours:
        raise ValueError('The Machine has a connector for this already.')
    for path in ours | set(filter(None, new)):  # what git leaves out, such as someone's own settings, is never the model's to read
        if not set(path.split('/')) & set(LEFT_OUT) and os.path.lexists(app / path):
            (fresh / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(app / path, fresh / path, follow_symlinks=False)
    for path, text in before.items():
        save(fresh / path, None, text)
    shutil.rmtree(copy, ignore_errors=True)
    os.replace(fresh, copy)
    if not (copy / f'connectors/{service}.py').exists():
        name = build['name'] if re.fullmatch(r'[\w .&+-]{1,40}', build['name']) else service.replace('_', ' ').title()
        subprocess.run([sys.executable, str(copy / 'scripts/new_connector.py'), service, '--name', name], cwd=copy, capture_output=True, timeout=60, check=False)
    # a test asks git which files there are
    for line in (['init', '-q'], ['add', '-N', '.']):
        subprocess.run(['git', *line], cwd=copy, capture_output=True, timeout=120, check=False)
    fill_catalogs(copy, load(here / 'texts.json') or {})


def written(job):
    """{path: text} of its own files in the copy, or as they were when that went (tidy)."""
    copy, build = folder(job) / 'app', load(folder(job) / 'build.json') or {}
    if not copy.is_dir():
        return load(folder(job) / 'files.json') or {}
    return {path: (copy / path).read_text(encoding='utf-8') for path in own_files(build['service'], copy) if (copy / path).is_file()} if build else {}


def tidy(job):
    """It is over: the copy goes, some 150 MB; what it wrote stays for another try."""
    here = folder(job)
    if (here / 'app').is_dir():
        save(here / 'files.json', written(job))
        for name in ('app', 'app.new', 'home'):
            shutil.rmtree(here / name, ignore_errors=True)


def mark(job):
    """Changes with anything it wrote: what the checks said is about this."""
    return hashlib.sha256(json.dumps([written(job), load(folder(job) / 'texts.json')], sort_keys=True).encode()).hexdigest()


# ------------------------------------------------------------------ the string catalogs

def _same_shape(value, key):
    """A text, or its count forms, with the same {} as its key."""
    forms = list(value.values()) if isinstance(value, dict) else [value]
    return bool(forms) and all(isinstance(f, str) and f.strip() and sorted(re.findall(r'\{\w*\}', f)) == sorted(re.findall(r'\{\w*\}', key)) for f in forms)


def add_texts(job, given):
    """New texts in every catalog of the copy. One that is there already stays as it is: only new ones are added. Returns (added, there already)."""
    here = folder(job)
    copy, texts = here / 'app', load(here / 'texts.json') or {}
    langs, there = languages(copy), load(copy / 'i18n/en.json') or {}
    wrong, added, known = [], [], []
    for item in given:
        key = item.get('text') if isinstance(item, dict) else None
        if not isinstance(key, str) or not key.strip() or len(key) > 1000:
            wrong.append('a text without words')
        elif key in there and key not in texts:
            known.append(key)
        elif missing := [lang for lang in langs if not _same_shape(item.get(lang), key)]:
            wrong.append(f'“{key[:80]}” needs {", ".join(missing)}, each with the same {{}} as the text')
        else:
            added.append(key)
            texts[key] = {'en': item['en'] if _same_shape(item.get('en'), key) else key, **{lang: item[lang] for lang in langs}}
    if wrong:
        raise ValueError('Nothing was added: ' + '; '.join(wrong[:20]))
    if len(texts) > TEXTS:
        raise ValueError(f'That is over {TEXTS} new texts for one connector: a connector needs a few.')
    save(here / 'texts.json', texts)
    fill_catalogs(copy, texts)
    return added, known


def fill_catalogs(app, texts, keep=False):
    """These texts in every catalog of `app`, in the catalogs' own form (scripts/i18n_extract.py canonical). keep: one that is there stays."""
    for lang in ['en', *languages(app)] if texts else ():
        path = app / 'i18n' / f'{lang}.json'
        now = load(path)
        if not isinstance(now, dict):
            raise ValueError(f'The texts in {lang} can’t be read.')
        new = {key: by[lang] for key, by in texts.items() if lang in by and not (keep and key in now)}
        if any(now.get(key) != text for key, text in new.items()):
            save(path, None, json.dumps({**now, **new}, ensure_ascii=False, indent=1, sort_keys=True) + '\n')


def put_in_place(job, app=APP):
    """Every check passed: its files go into the running app, the connector last. Done twice it comes to the same. Returns their paths."""
    files = written(job)
    fill_catalogs(app, load(folder(job) / 'texts.json') or {}, keep=True)
    for path, text in files.items():
        save(app / path, None, text)
    return list(files)


def message(job, language=''):
    """What the run is asked, whole: the session may be gone when an answer comes."""
    build, copy = load(folder(job) / 'build.json'), folder(job) / 'app'
    service = build['service']
    slug, langs = service.replace('_', '-'), languages(copy)
    tested = tests_said(job)
    own = [f'docs/help/{language}/{slug}.md'] if language in langs else []
    return '\n'.join(x for x in [
        f'Write a connector for The Machine. Service: {service}',
        f'What the owner asked for: {build["name"]}', f'Details from the owner:\n{build["details"]}' if build['details'] else '',
        *(f'You asked: {a["question"]}\nThe owner answered: {a["answer"]}' for a in build['answers']),
        f'It is complete with connectors/{service}.py, tests/test_connector_{service}.py, docs/help/{slug}.md' + (f', the same article in the owner’s language as {own[0]}' if own else '')
        + f' and every new text it shows, added with add_texts in {", ".join(langs)}.',
        'These files are there already, from the template or from your last try: ' + ', '.join(written(job)),
        'The last checks said:\n' + tested if tested else '',
    ] if x)


def tests_said(job):
    try:
        return (folder(job) / 'tests.txt').read_text(encoding='utf-8')[-4000:]
    except OSError:
        return ''
