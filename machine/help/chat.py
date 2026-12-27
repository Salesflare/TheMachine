"""Help in the dashboard: questions about how The Machine works, answered from the help articles (docs/help) first
and the app's own code second, with links to what the answer used. The articles are read in the owner's language
(docs/help/<language>/, the English one where a translation is missing), and the answer comes in that language unless
the person writes in another one.

Cheap by design: only the few passages that match the question go in (machine/help/search.py; never every article), with a short
prompt, as a one-shot turn on the Machine's own model through OpenClaw (the Gateway call `openclaw infer model run
--gateway` makes, from the kept-alive helper in model_service.py: its own session, no tools, no workspace files; on a Claude sign-in Claude Code's own print mode, the same way: machine/models/claude_print.py),
so it can answer and change nothing. Nothing about the owner goes in: no
messages, people or settings, only the question, the last few turns of this help chat, the public docs and code, and
one line on how technical they likely are (level), guessed here from their setup, the role in USER.md and how they
write; the role itself stays out.

When the passages are about something else than the question, the model says once what to look for instead, in the help's
own words, and answers from those (SEARCH_LINE): a question in another language or in unusual words still finds its page.

Each answer also names its topic in a few generic words (TOPIC:), for The Machine team's count of what people ask
(help_topics.py); the question never leaves."""
from __future__ import annotations

import functools
import json
import math
import re
import subprocess
import threading
import time
from pathlib import Path

from machine.models import claude_print
from machine.help import search as help_search
import i18n
from machine import locale_prefs
from machine.help.search import STOP, WORD, stem, words  # help_topics.py reads them here
from i18n import t
from machine import claude_signin, openclaw_cli, openclaw_gateway, openclaw_off
from machine.owner_error import OwnerError

ROOT = Path(__file__).resolve().parents[2]
HELP = ROOT / 'docs' / 'help'
# More words people use for an article than its own `keywords`: here, so a word added makes no translation out of date
KEYWORDS = ROOT / 'help_keywords.json'
SITE = 'https://themachine.computer/help/'
CODE = 'https://github.com/Salesflare/TheMachine/blob/main/'
SECTIONS, SNIPPETS = 6, 2          # what goes in: the best help passages, then a couple of code docstrings
HELP_CHARS, SNIPPET_CHARS = 2200, 700  # of help text in all, of each docstring
QUESTION_CHARS, HISTORY_TURNS, TURN_CHARS = 600, 4, 600
PER_HOUR = 30
BUG = re.compile(r'^[ \t]*\**BUG:?\**[ \t]*$', re.M)  # the model's own line before a bug write-up
BUG_CHARS = 1500
TOPIC_LINE = re.compile(r'^[ \t]*\**TOPIC:?\**[ \t]*(.*)$', re.M | re.I)  # the model's last line: what the question is about
SEARCH_LINE = re.compile(r'\A[\W_]*SEARCH:[\W_]*([^\n]{2,120})')  # the model's whole first reply: what to look for instead
TIMEOUT = 120
CODE_FILES = ('*.py', 'machine/**/*.py', 'connectors/*.py')  # the app's own modules; never config, data or tests
_cache = {}
_lock = threading.Lock()
_asked = []


class Unavailable(Exception):
    """No answer now: no model, too many questions, or the model run failed. Its text is for the owner. reason: 'late'
    when the model took longer than the turn may (too_long), 'busy' when the turn never started because another
    `openclaw` command held the slot all along (busy), 'refused' when the Gateway refused the turn's thinking level for
    its model (asked again, it refuses again), 'plan_limit' when the owner's ChatGPT or Claude plan is at its limit, 'signed_out' when Claude Code said its sign-in ended, else None: other places that ask a model say which one the
    owner gets (machine/app/search_ask.py ask_error)."""

    def __init__(self, *args, reason=None):
        super().__init__(*args)
        self.reason = reason


def too_long():
    """The error for a model turn that ran out of time, as every route says it (the CLI, the helper, the direct one)."""
    return Unavailable(t('Help took too long to answer. Try again.'), reason='late')


def busy():
    """The error for a model turn that never started: another `openclaw` command held the slot for all its time
    (machine/openclaw_cli.py). Nothing is wrong with the model or its sign-in."""
    return Unavailable(t('Your Machine is busy. Try again in a moment.'), reason='busy')


def heading_id(text):
    """The id the site gives a heading (scripts/help_check.py, cloud/help.py's anchor())."""
    return re.sub(r'[^a-z0-9]+', '-', re.sub(r'[`*]', '', text).lower()).strip('-')


def _front(text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m:
        return {}, text
    fields = dict((k.strip(), v.strip()) for k, _, v in (line.partition(':') for line in m[1].splitlines()))
    return fields, text[m.end():]


def _article(path, lang='en'):
    """(fields, parts, english parts) of an article in a language: its translation when there is one with the English
    headings (an anchor is the English heading's id, by position), else the English one."""
    split = lambda body: re.split(r'^#{2,3} (.+)$', body, flags=re.M)
    fields, body = _front(path.read_text(encoding='utf-8'))
    english = split(body)
    local = path.parent / lang / path.name
    if lang != 'en' and local.is_file():
        there, text = _front(local.read_text(encoding='utf-8'))
        parts = split(text)
        if len(parts) == len(english):
            return there, parts, english
    return fields, english, english


def help_sections(folder=HELP, lang='en'):
    """Every help article split at its headings, in the language: {slug, anchor, title, heading, text, keywords, english}."""
    out, more = [], json.loads(KEYWORDS.read_text(encoding='utf-8')) if Path(folder) == HELP else {}
    for path in sorted(Path(folder).glob('*.md')):
        fields, parts, english = _article(path, lang)
        en_fields = _front(path.read_text(encoding='utf-8'))[0]
        title = fields.get('title') or path.stem
        intro = (fields.get('summary', '') + '\n' + parts[0]).strip()
        local = parts is not english
        english_of = lambda i: {'en_title': en_fields.get('title', ''), 'en_heading': english[i] if i else '',
                                'english': english[i + 1] if i else en_fields.get('summary', '') + '\n' + english[0]} if local else {}
        # keywords: words people use for it that the article doesn't ("personalize", "tone"), searched, never shown
        out.append({'slug': path.stem, 'anchor': '', 'title': title, 'heading': '', 'text': intro,
                    'keywords': f"{en_fields.get('keywords', '')}, {more.get(path.stem, '')}", **english_of(0)})
        for i in range(1, len(parts) - 1, 2):
            out.append({'slug': path.stem, 'anchor': heading_id(english[i]), 'title': title, 'heading': parts[i].strip(),
                        'text': parts[i + 1].strip(), **english_of(i)})
    return out


def article(slug, lang=None, folder=HELP):
    """One help article for the dashboard's Help, in the owner's language (the English one if not translated yet):
    {slug, title, summary, body (markdown), anchors (each heading's id, in order), lang, url}."""
    lang = lang or locale_prefs.language()
    path = Path(folder) / f'{slug}.md'
    if not re.fullmatch(r'[a-z0-9-]{1,80}', str(slug or '')) or not path.is_file():
        raise OwnerError(t('That help page doesn’t exist.'))
    fields, parts, english = _article(path, lang)
    local = parts is not english
    body = _front((path.parent / lang / path.name if local else path).read_text(encoding='utf-8'))[1]
    return {'slug': slug, 'title': fields.get('title') or slug, 'summary': fields.get('summary', ''), 'body': body.strip(),
            'anchors': [heading_id(english[i]) for i in range(1, len(english) - 1, 2)], 'lang': lang if local else 'en',
            'url': SITE + slug}


DOCSTRING = re.compile(r'^[ \t]*(?:async[ \t]+)?(?:def|class)[ \t]+(\w+)[^\n]*:[ \t]*\n[ \t]*[rb]?"""(.*?)"""', re.M | re.S)
MODULE_DOC = re.compile(r'\A(?:#[^\n]*\n|\s)*[rb]?"""(.*?)"""', re.S)


def code_snippets(root=ROOT):
    """The docstrings of the app's modules, classes and functions: {path, name, line, text}. Read with a pattern,
    not parsed: parsing the whole app takes seconds."""
    out = []
    for pattern in CODE_FILES:
        for path in sorted(Path(root).glob(pattern)):
            if path.name.startswith('test') or path == Path(root) / 'machine/help/chat.py':
                continue
            try:
                source = path.read_text(encoding='utf-8')
            except (OSError, ValueError):
                continue
            rel = path.relative_to(root).as_posix()
            head = MODULE_DOC.match(source)
            if head:
                out.append({'path': rel, 'name': rel, 'line': 1, 'text': ' '.join(head[1].split())})
            for m in DOCSTRING.finditer(source):
                text = ' '.join(m[2].split())
                if len(text) >= 60:
                    out.append({'path': rel, 'name': m[1], 'line': source.count('\n', 0, m.start()) + 1, 'text': text})
    return out


class Index:
    """BM25 over a list of documents' words."""

    def __init__(self, docs, text):
        self.docs = docs
        self.terms = [words(text(d)) for d in docs]
        self.avg = sum(map(len, self.terms)) / max(1, len(self.terms))
        self.df = {}
        for terms in self.terms:
            for w in set(terms):
                self.df[w] = self.df.get(w, 0) + 1

    def search(self, query, k):
        q = set(words(query))
        if not q:
            return []
        n, scored = len(self.docs), []
        for doc, terms in zip(self.docs, self.terms):
            counts = {}
            for w in terms:
                if w in q:
                    counts[w] = counts.get(w, 0) + 1
            if not counts:
                continue
            score = sum(math.log(1 + (n - self.df[w] + 0.5) / (self.df[w] + 0.5)) * c * 2.2 / (c + 1.2 * (0.25 + 0.75 * len(terms) / self.avg))
                        for w, c in counts.items())
            scored.append((score, doc))
        scored.sort(key=lambda x: -x[0])
        return scored[:k]


def indexes(folder=HELP, root=ROOT, lang='en'):
    key = (str(folder), str(root), lang)
    with _lock:
        if key not in _cache:
            _cache[key] = (help_search.Help(help_sections(folder, lang), lang),
                           Index(code_snippets(root), lambda d: f"{d['name']} {d['text']}"))
        return _cache[key]


def link(section):
    return SITE + section['slug'] + ('#' + section['anchor'] if section['anchor'] else '')


def fitting(found):
    """The best of what help_search.Help.search found, as much as may go in. At most two passages of one section, so a long
    one doesn't take the place of the section next in line (the test questions: 313 found instead of 307, no more text)."""
    out, room, taken = [], HELP_CHARS, {}
    for x in found:
        if len(out) == SECTIONS or x[0] < found[0][0] * 0.35:
            break
        place = (x[1]['slug'], x[1]['anchor'])
        if taken.get(place, 0) < 2 and (not out or len(x[3]) <= room):
            out.append(x)
            room -= len(x[3])
            taken[place] = taken.get(place, 0) + 1
    return out


def retrieve(question, history=(), folder=HELP, root=ROOT, lang='en', look=''):
    """(help sections, code snippets) for a question: help first; code only for what the help leaves open. A section holds
    only its passages that match, and at most HELP_CHARS go in. look: the words the model asked for after the first search
    didn't answer it (search_again): then what that search left out comes, after its best."""
    docs, code = indexes(folder, root, lang)
    earlier = ' '.join([t['text'] for t in history if t.get('role') == 'user'][-1:])
    found = docs.search(question, earlier)
    if look:
        place = lambda x: (x[1]['slug'], x[1]['anchor'], x[2])
        seen = [place(x) for x in fitting(found)]
        found = found[:1] + [x for x in docs.search(look, question) if place(x) not in seen]
    picked = {}
    for _, section, n, text in fitting(found):
        picked.setdefault((section['slug'], section['anchor']), (section, {}))[1][n] = text
    sections = [{**section, 'text': '\n\n'.join(parts[n] for n in sorted(parts))} for section, parts in picked.values()]
    snippets = [doc for score, doc in code.search(look or question, SNIPPETS)] if not found or found[0][0] < 6 else []
    return sections, snippets[:SNIPPETS]


def sources(sections, snippets):
    seen, out = set(), []
    for s in sections:
        url = link(s)
        if url not in seen:
            seen.add(url)
            out.append({'kind': 'help', 'title': s['title'] + (f": {s['heading']}" if s['heading'] else ''), 'url': url})
    for s in snippets:
        url = f"{CODE}{s['path']}#L{s['line']}"
        if url not in seen:
            seen.add(url)
            out.append({'kind': 'code', 'title': f"{s['path']}" + (f" ({s['name']})" if s['name'] != s['path'] else ''), 'url': url})
    return out


def clean_history(history):
    out = []
    for turn in (history or [])[-HISTORY_TURNS:]:
        if isinstance(turn, dict) and turn.get('role') in ('user', 'assistant') and isinstance(turn.get('text'), str):
            out.append({'role': turn['role'], 'text': ' '.join(turn['text'].split())[:TURN_CHARS]})
    return out


LEVELS = {
    'everyday': 'plain everyday words, no file names, code, commands, config or technical terms; name the button to tap',
    'some': 'plain words; name the setting or screen, and a technical term only with a few words on what it means',
    'technical': 'precise and brief; config keys, commands and code names are fine where they help',
}
TECH_ROLE = re.compile(r'(?i)\b(?:engineer\w*|develop\w*|programm\w*|devops|sysadmin|cto|it|software|data scien\w*|architect|sre|'
                       r'technical|security|infrastructure|platform|backend|frontend|full[ -]?stack|ml|ai researcher)\b')
TECH_WORDS = re.compile(r'(?i)\b(?:api|cli|ssh|json|yaml|config\.json|terminal|docker|git|token|webhook|systemd|python|regex|localhost|'
                        r'port|env|sql|repo|deploy|stack ?trace|log ?file|gateway|openclaw|cron)\b|`|\$ \w')
PLAIN_WORDS = re.compile(r'(?i)\b(?:what does .{1,30} mean|i\'?m not (?:very )?technical|not good with (?:computers|tech)|confus\w+|simple words)\b')


def level(config=None, role='', said=()):
    """(level, why): how technical the owner likely is, from what this Machine knows: how it runs (on their own
    computer, or hosted), GitHub or a coding agent set up, the role in USER.md and the words they use in this chat.
    Only the level and these plain reasons go into the turn."""
    config, points, why = config or {}, 0, []
    if config and not str(config.get('manage_url') or '').startswith('https://'):
        points, why = points + 1, why + ['runs The Machine on their own computer']
    services = {a.get('service') for a in config.get('accounts') or [] if isinstance(a, dict)}
    if 'github' in services or config.get('agents'):
        points, why = points + 1, why + ['set up GitHub or a coding agent']
    if role and TECH_ROLE.search(role):
        points, why = points + 2, why + ['has a technical role']
    text = ' '.join(said)
    if TECH_WORDS.search(text):
        points, why = points + 1, why + ['uses technical words here']
    if PLAIN_WORDS.search(text):
        points, why = points - 2, why + ['asks for plain words here']
    return ('technical' if points >= 3 else 'some' if points >= 1 else 'everyday'), why


def prompt(question, history, sections, snippets, audience=None, lang='en', again=False):
    """The whole turn: a short brief, the matching sections and snippets, the last few turns and the question. again: it
    looked a second time, so it answers now."""
    name, why = audience or ('everyday', [])
    parts = ["You answer questions in the Help panel of The Machine, an assistant app, only from the help sections below, and the "
             "code notes for what they leave open. "
             + ("If neither covers it, say so and suggest Report a bug or support@themachine.computer. " if again else "") +
             "When they say something isn't possible, say so first, then what works instead. You can't see or change their "
             "Machine or data and take no actions: tell them where to click. At most 120 words, short sentences, light "
             "markdown: **bold** for what to click, a - list for steps, no headings, no em dashes. Mark each fact with the "
             "number of its source, like [1].",
             "Give the answer itself: the concrete things from the sections that do what they ask, most useful first. Don't "
             "send them off to read a page instead; the source numbers link it. Never comment on how the question is worded, "
             "or on what the pages don't say or promise. Ask back only when the answer really depends on it.",
             "Prefer what The Machine does by itself (it learns from what they send, edit, dismiss and say in a to-do's chat) "
             "and what Settings has. Suggest a skill, an agent or code only when nothing built in covers it, or they ask for one.",
             f"How technical they likely are: {name}" + (f" ({', '.join(why)})" if why else '') + f". Answer in {LEVELS[name]}. "
             "If how they write here says otherwise, follow that.",
             "Judge from what they mean, not from the words they use, whether something in The Machine isn't working as it "
             "should (a bug, not a how-to question). Only then, after your answer, add a line that is just BUG: and below it a "
             "short report for The Machine team, in their language: what they did, expected and what happened, one line each, "
             "from what they said only.",
             f"Reply in {i18n.language_name(lang)}, the language of their app, unless they write to you in another language: "
             "then reply in that language. Name buttons and screens as the help sections do.",
             "Always end with one line TOPIC: and 2 to 5 lowercase English words for what the question is about, the way the "
             "help pages would say it, like \"snooze a to-do\". Never a name, company, address, number or their own words.", '']
    n = 0
    for s in sections:
        n += 1
        parts += [f"[{n}] Help: {s['title']}" + (f" > {s['heading']}" if s['heading'] else ''), s['text'], '']
    for s in snippets:
        n += 1
        parts += [f"[{n}] Code note: {s['path']} {s['name']}", s['text'][:SNIPPET_CHARS], '']
    if not n:
        parts += ['(No help section matches this question.)', '']
    if history:
        parts += ['Earlier in this help chat:'] + [f"{'Person' if t['role'] == 'user' else 'You'}: {t['text']}" for t in history] + ['']
    parts += ['Question: ' + question]
    if not again:
        parts += ["First check: do the sections above say what this question asks for? If they are about something else, don't "
                  "answer: reply with only one line, SEARCH: and up to 6 English words the help pages would use for it, and "
                  "you get other sections."]
    return '\n'.join(parts)


def openclaw_model_run(config, text, model=None, thinking=None, timeout=TIMEOUT):
    """One raw model turn through the Gateway (its own session, no tools); the reply's text. timeout: seconds. On a
    Claude sign-in, Claude Code's own print mode instead (machine/models/claude_print.py): `infer model run` never takes that route.
    Callers use model_service.run: this CLI process per turn is its fallback, and the contract it keeps."""
    claude = claude_print.ref(config, model)
    if claude:
        try:
            return claude_print.run(config, text, claude, thinking, timeout)
        except subprocess.TimeoutExpired:
            raise too_long() from None
        except claude_print.Failed as error:  # its own words stay here; that its sign-in ended is what a caller can act on
            limited = isinstance(error, claude_print.Limited)
            raise Unavailable(t('Your Claude plan is at its limit.') if limited else t('Help can’t reach your model right now.'), reason='plan_limit' if limited else 'signed_out' if claude_signin.said_signed_out(error) else None) from None
    if openclaw_off.on(config):  # no way through OpenClaw is left
        raise Unavailable(t('Help can’t reach your model right now.'))
    args =[str((config or {}).get('openclaw') or 'openclaw'), 'infer', 'model', 'run', '--gateway', '--json', '--prompt', text]
    if model:
        args += ['--model', model]
    if thinking:
        args += ['--thinking', thinking]
    waited = openclaw_gateway.wait(config, min(timeout, openclaw_gateway.READY))  # a starting Gateway: its startup cleanup would end it
    if waited is None:
        raise Unavailable(t('Help can’t reach your model right now.'))
    try:
        result = openclaw_cli.run(args, capture_output=True, text=True, timeout=max(timeout - waited, 1))
        data = json.loads(result.stdout or '{}')
    except openclaw_cli.SlotBusy:  # never asked: another `openclaw` command held the slot all along
        raise busy() from None
    except subprocess.TimeoutExpired:
        raise too_long() from None
    except (OSError, ValueError):
        raise Unavailable(t('Help can’t reach your model right now.')) from None
    texts = [o.get('text') for o in data.get('outputs') or [] if isinstance(o, dict) and isinstance(o.get('text'), str)]
    if result.returncode != 0 or not data.get('ok') or not texts:
        raise Unavailable(t('Help can’t reach your model right now.'))
    return '\n'.join(texts).strip()


def limited(now=None):
    now = time.monotonic() if now is None else now
    with _lock:
        _asked[:] = [t for t in _asked if now - t < 3600]
        if len(_asked) >= PER_HOUR:
            return True
        _asked.append(now)
    return False


def ask(question, history=(), run=None, config=None, model=None, folder=HELP, root=ROOT, role='', thinking=None, lang=None):
    """{'answer', 'sources', 'topic', 'answered'} for one question, in the owner's language (lang). `run(config, prompt,
    model)` makes the model turn (with thinking=... too when a thinking level was picked, chat_model.py). `role` is the
    owner's role from USER.md, for level() only."""
    lang = lang or locale_prefs.language()
    question = ' '.join(str(question or '').split())[:QUESTION_CHARS]
    if not question:
        raise OwnerError(t('Type a question first.'))
    history = clean_history(history)
    sections, snippets = retrieve(question, history, folder, root, lang)
    if limited():
        raise Unavailable(t('That’s a lot of questions for one hour. Try again a bit later.'))
    audience = level(config, role, [question, *[t['text'] for t in history if t['role'] == 'user']])
    if run is None:
        import model_service  # the kept-alive helper, the CLI when it can't take the turn (it imports this module)
        run = functools.partial(model_service.run, asked=True, purpose='help')
    turn = lambda text: run(config, text, model, **({'thinking': thinking} if thinking else {}))
    answer = turn(prompt(question, history, sections, snippets, audience, lang))
    look = search_again(answer)
    if look:
        sections, snippets = retrieve(question, history, folder, root, lang, look)
        answer = turn(prompt(question, history, sections, snippets, audience, lang, again=True))
    answer, topic = split_topic(answer)
    answer, bug = split_bug(answer)
    used = sources(sections, snippets)
    cited = {int(n) for n in re.findall(r'\[(\d{1,2})\]', answer)}
    shown = re.sub(r'[ \t]?\[\d{1,2}\](?:\[\d{1,2}\])*', '', answer).strip()  # the links show the sources
    out = {'answer': shown[:4000], 'sources': [s for i, s in enumerate(used, 1) if not cited or i in cited] or used}
    if bug:
        out['bug'] = bug  # the dashboard offers Report this bug, prefilled with it; nothing is sent from here
    # For help_topics.record, never shown: the model's words for the topic, else the best section's own title
    best = sections[0] if sections else None
    out['topic'] = topic or (f"{best['title']} {best['heading']}".strip().lower() if best else '')
    out['answered'] = bool(sections)
    return out


def search_again(answer):
    """The words to look for instead, when the first sections didn't answer the question (their wording, or their language,
    isn't the help's); '' when it did."""
    m = SEARCH_LINE.match(answer or '')
    return ' '.join(m[1].split('TOPIC:')[0].split()) if m else ''


def split_topic(answer):
    """(answer, topic or ''): the TOPIC: line the turn ends with, taken out of what the owner sees."""
    found = list(TOPIC_LINE.finditer(answer or ''))
    if not found:
        return answer, ''
    m = found[-1]
    return (answer[:m.start()] + answer[m.end():]).strip(), ' '.join(m[1].strip(' "\'.*').split())[:80]


def vocabulary(folder=HELP, root=ROOT):
    """Every word stem the public help pages use: a topic may use only these (help_topics.clean)."""
    docs, _ = indexes(folder, root)
    return {w for terms in docs.terms for w in terms} | {stem(w) for w in STOP}


def split_bug(answer):
    """(answer, bug write-up or None): the model ends a reply with a BUG: line and a short report when it judged the
    person describes a bug. The write-up only prefills Report a bug, where the owner edits, reviews and sends it."""
    m = BUG.search(answer or '')
    if not m:
        return answer, None
    bug = re.sub(r'[ \t]?\[\d{1,2}\](?:\[\d{1,2}\])*', '', answer[m.end():]).strip()[:BUG_CHARS]
    return answer[:m.start()].rstrip(), bug or None
