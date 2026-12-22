"""Rankshift: how the owner's brand shows up in AI answers (ChatGPT, Perplexity, Gemini, Google AI Overviews and the
rest Rankshift asks every day), next to the competitors it tracks. Read only: Rankshift's analytics API
(https://www.rankshift.ai/integrations/), its semantic layer's read query (POST bi/v1/load) and its list of fields
(GET bi/v1/meta). Nothing is ever written to Rankshift.

The key is the project's API token from Rankshift (Integrations, API), pasted: one token reads one project. Rankshift
signs in with OAuth only for its MCP server, which answers a chat model in free text, so the documented API and its
token are what reads the numbers. The token is treated as opaque: any printable text without spaces.

    {"id": "rankshift", "service": "rankshift", "transport": "api", "boundary": "work", "credential": "rankshift",
     "poll_seconds": 21600}

What comes in, for the brand the project marks as its own (and each, when it marks several):
- rankshift.day: one per finished day, its visibility (the share of AI answers that mention the brand), share of
  voice, citation rate, visibility per AI model and the competitors' visibility that day. Rankshift may still add to
  the last days, so each run reads the last REREAD_DAYS again; an unchanged day is skipped by content.
- rankshift.trend: one per brand, rewritten each run: its daily visibility over the last TREND_DAYS days, the
  competitors over that window and the sources AI answers cited most.
With experiments on (config `goal_experiments`) also, per tracked question and day: the share of its answers that name the
brand, and which competitors they name (machine/experiments/questions.py). Only when the project's list of fields has
a daily fact per question with those counts: nothing is guessed, and a failure there never stops the rest.
Both are reference numbers, never news: they come in as already reviewed, so they never make a to-do. Pages and chat
find them by the brand's name and cite them like any message.

The first run reads bootstrap_days (default 30) back; later runs read on from the last day read. With Pages on (config
`living_pages`) the days before those come in once too, up to a year back (read_older). The card is named
after the brand (state account_name).
"""
import datetime as dt
import hashlib
import http.client
import json
import logging
import re
import time
import urllib.error
import urllib.request

from machine import kinds as kind_rows
from machine.experiments import questions

KINDS = {kind: row['name'] for kind, row in kind_rows.KINDS.items() if row['service'] == 'rankshift'}  # machine/kinds.py says
# How each kind reads in the message viewer and the app its link opens in (machine/store/message_view.py)
VIEWS = {kind: 'card' for kind in KINDS}
APP = 'Rankshift'
SETUP = {
    'label': 'Rankshift',
    'what': 'How often AI answers mention your brand, next to your competitors.',
    'account': {'id': 'rankshift', 'service': 'rankshift', 'transport': 'api', 'boundary': 'work', 'credential': 'rankshift',
                'poll_seconds': 21600},
    'secret': 'Rankshift API token',
    'note': 'In Rankshift: Integrations, API. One token reads one project. Only reads.',
    'no_oauth': 'Rankshift offers OAuth only for its MCP server, which answers in free text; its API takes a project token.',
    'hints': {'rankshift_key_rejected': 'Rankshift asks for a new API token',
              'rankshift_http:HTTP_403': 'Rankshift refused: check that the plan includes API access'},
    # What the owner reads when the check turns the token down (onboarding.connect): plain words and what to do.
    'errors': {'rankshift_key_rejected': ('Rankshift didn’t accept that token', 'copy the API token from Rankshift again and paste it here'),
               'rankshift_http:HTTP_403': ('Rankshift didn’t allow that token', 'check that the plan includes API access'),
               'rankshift_credential_unavailable': ('That doesn’t look like a Rankshift API token', 'copy it again from Rankshift and paste it here'),
               'rankshift_no_brand': ('This Rankshift project tracks no brand of its own yet', 'mark your brand in Rankshift, then connect again'),
               'rankshift_network': ('Rankshift didn’t answer', 'try again in a minute')},
}
LOG = logging.getLogger('personal-assistant')
BASE = 'https://api.rankshift.ai/bi/v1/'
SITE = 'https://dashboard.rankshift.ai/'
TOKEN = re.compile(r'[\x21-\x7e]{8,4000}')  # opaque: any printable text without spaces
# The semantic layer's daily facts this reads, and the measures of each
FACTS = {'visibility': ('fact_visibility_day', ('total_articles', 'articles_where_term_found', 'mention_percentage')),
         'share': ('fact_share_of_voice_day', ('share_of_voice',)),
         'cited': ('fact_citation_rate_day', ('citation_rate',))}
SOURCES = 'team_source_page_stats'
# A daily fact per question: the names its members go by, and the cubes looked at first
QUESTION_FACTS = ('brand_prompt_stats', 'fact_visibility_day')
QUESTION_FIELDS = {'term': ('tracked_term_id',), 'question': ('prompt_id',), 'day': ('date', 'day'), 'asked': ('answer_count', 'total_articles'),
                   'named': ('mention_count', 'articles_where_term_found')}
SITE_FIELDS = ('domain', 'website', 'url')  # a tracked brand's own site, where the list of fields has it
REREAD_DAYS = 3      # Rankshift may still add answers to the last days
TREND_DAYS = 30
OLDER_DAYS = 365     # with Pages on, once: the days before the first run's, so a page can show a longer period
COMPETITORS = 8      # competitors named on a day and in the trend
DOMAINS = 10         # most cited sources in the trend
WAIT_TRIES = 8       # the semantic layer may answer "Continue wait" while it computes: ask again, about 2 s apart
ROWS = 10_000


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # never forward the token to a redirect target


def percent(value):
    """A 0-1 share as '12.4%', or '' when it isn't a number."""
    try:
        number = float(value) * 100
    except (TypeError, ValueError):
        return ''
    return f'{number:.1f}%' if number == number else ''


def number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def day_of(value):
    """The date part of a semantic layer time ('2026-12-20T00:00:00.000'), or None."""
    match = re.match(r'(\d{4}-\d{2}-\d{2})', str(value or ''))
    return match.group(1) if match else None


def key(*parts):
    return hashlib.sha256('\n'.join(parts).encode()).hexdigest()[:32]


class Source:
    def __init__(self, config, account, helpers):
        self.helpers = helpers
        try:
            secret = helpers.credential(config, account.get('credential') or 'rankshift')
        except Exception:
            raise helpers.SourceError('rankshift_credential_unavailable') from None
        secret = str(secret or '').strip()
        if not TOKEN.fullmatch(secret):
            raise helpers.SourceError('rankshift_credential_unavailable')
        self.headers = {'Authorization': 'Bearer ' + secret, 'Content-Type': 'application/json', 'Accept': 'application/json',
                        'User-Agent': 'TheMachine/1'}
        self.opener = urllib.request.build_opener(NoRedirect())
        self.members = None

    def call(self, path, body=None):
        """One read: GET meta, or POST load with a query. Never another path or host."""
        SourceError = self.helpers.SourceError
        if path not in ('meta', 'load'):
            raise SourceError('rankshift_path_not_allowed')
        data = json.dumps({'query': body}).encode() if body is not None else None
        for _ in range(WAIT_TRIES):
            request = urllib.request.Request(BASE + path, data=data, headers=self.headers, method='POST' if data else 'GET')
            try:
                with self.opener.open(request, timeout=60) as response:
                    raw = response.read(20_000_001)
            except urllib.error.HTTPError as error:
                retry = error.headers.get('Retry-After', '') if error.headers else ''
                error.close()
                if error.code == 401:
                    raise SourceError('rankshift_key_rejected', 401) from None
                raise SourceError('rankshift_http', error.code, retry_after=int(retry) if retry.isdigit() else None) from None
            except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
                raise SourceError('rankshift_network') from None
            if len(raw) > 20_000_000:
                raise SourceError('rankshift_response_too_large')
            try:
                answer = json.loads(raw)
            except (ValueError, UnicodeError):
                raise SourceError('rankshift_invalid_json') from None
            if not isinstance(answer, dict):
                raise SourceError('rankshift_invalid_json')
            if answer.get('error') == 'Continue wait':
                time.sleep(2)
                continue
            if answer.get('error'):
                raise SourceError('rankshift_query')  # its words may name fields: never shown
            return answer
        raise SourceError('rankshift_busy', retry_after=300)

    def member(self, cube, *names):
        """The cube's member whose own name is one of names (the semantic layer's list of fields), else cube.<first>."""
        if self.members is None:
            cubes = self.call('meta').get('cubes')
            self.members = {c.get('name'): {m.get('name') for part in ('measures', 'dimensions') for m in c.get(part) or ()
                                            if isinstance(m, dict)}
                            for c in cubes if isinstance(c, dict)} if isinstance(cubes, list) else {}
        found = self.members.get(cube) or set()
        return next((f'{cube}.{n}' for n in names if f'{cube}.{n}' in found), f'{cube}.{names[0]}')

    def rows(self, query):
        data = self.call('load', {**query, 'limit': ROWS}).get('data')
        if not isinstance(data, list):
            raise self.helpers.SourceError('rankshift_invalid_page')
        return [r for r in data if isinstance(r, dict)]

    def terms(self):
        """[(id, name, own)] of the brands and competitors the project tracks."""
        found = self.rows({'dimensions': ['tracked_terms.id', 'tracked_terms.term', 'tracked_terms.brand_relationship']})
        out = []
        for row in found:
            term_id, name = str(row.get('tracked_terms.id') or ''), ' '.join(str(row.get('tracked_terms.term') or '').split())[:120]
            if term_id and name:
                out.append((term_id, name, row.get('tracked_terms.brand_relationship') == 'own'))
        return out

    def sites(self):
        """{brand: its website}, when the project's list of fields has one for a tracked brand."""
        self.member('tracked_terms', 'term')  # reads the list
        field = next((f'tracked_terms.{n}' for n in SITE_FIELDS if f'tracked_terms.{n}' in (self.members.get('tracked_terms') or ())), None)
        found = self.rows({'dimensions': ['tracked_terms.term', field, 'tracked_terms.brand_relationship']}) if field else ()
        return {' '.join(str(r.get('tracked_terms.term') or '').split())[:120]: str(r[field])[:200] for r in found
                if r.get('tracked_terms.brand_relationship') == 'own' and r.get(field)}

    def models(self):
        """{id: name} of the AI models the project asks."""
        found = self.rows({'dimensions': ['large_language_models.id', 'large_language_models.name']})
        return {str(r.get('large_language_models.id')): ' '.join(str(r.get('large_language_models.name') or '').split())[:60]
                for r in found if r.get('large_language_models.id') is not None and r.get('large_language_models.name')}

    def daily(self, fact, first, last, by_model=()):
        """{(day, term id[, model id]): {measure: value}} of one daily fact between first and last (dates); by_model:
        per AI model too, for these term ids only."""
        cube, measures = FACTS[fact]
        term = self.member(cube, 'tracked_term_id')
        dims = [term] + ([self.member(cube, 'llm_id', 'large_language_model_id')] if by_model else [])
        found = self.rows({'measures': [f'{cube}.{m}' for m in measures], 'dimensions': dims,
                           **({'filters': [{'member': term, 'operator': 'equals', 'values': list(by_model)}]} if by_model else {}),
                           'timeDimensions': [{'dimension': f'{cube}.day', 'granularity': 'day', 'dateRange': [first, last]}]})
        out = {}
        for row in found:
            day = day_of(row.get(f'{cube}.day.day') or row.get(f'{cube}.day'))
            ids = tuple(str(row.get(d) or '') for d in dims)
            if day and all(ids):
                out[(day, *ids)] = {m: row.get(f'{cube}.{m}') for m in measures}
        return out

    def domains(self, first, last):
        """[(domain, answers citing it)] most cited first, between first and last."""
        found = self.rows({'measures': [f'{SOURCES}.articles_with_source'], 'dimensions': [f'{SOURCES}.domain_name'],
                           'timeDimensions': [{'dimension': f'{SOURCES}.date', 'dateRange': [first, last]}],
                           'order': {f'{SOURCES}.articles_with_source': 'desc'}})
        out = []
        for row in found[:DOMAINS]:
            name, count = str(row.get(f'{SOURCES}.domain_name') or '').strip()[:120], number(row.get(f'{SOURCES}.articles_with_source'))
            if name and count:
                out.append((name, int(count)))
        return out


    def question_fields(self):
        """The members a daily fact per question needs, as this project's list of fields names them, or None."""
        self.member('prompts', 'id')  # reads the list
        named = self.members.get('prompts') or set()
        words = next((f'prompts.{n}' for n in ('text', 'name') if f'prompts.{n}' in named), None)
        if not words or 'prompts.id' not in named:
            return None
        for cube, found in sorted(self.members.items(), key=lambda c: QUESTION_FACTS.index(c[0]) if c[0] in QUESTION_FACTS else len(QUESTION_FACTS)):
            fields = {role: next((f'{cube}.{n}' for n in names if f'{cube}.{n}' in found), None) for role, names in QUESTION_FIELDS.items()}
            if all(fields.values()):
                return {**fields, 'words': words}
        return None

    def question_days(self, fields, terms, first, last):
        """[(question id, term id, day, answers naming the term, answers)]"""
        found = self.rows({'measures': [fields['asked'], fields['named']], 'dimensions': [fields['question'], fields['term']],
                           'filters': [{'member': fields['term'], 'operator': 'equals', 'values': terms}],
                           'timeDimensions': [{'dimension': fields['day'], 'granularity': 'day', 'dateRange': [first, last]}]})
        out = []
        for row in found:
            day, named, asked = day_of(row.get(fields['day'] + '.day') or row.get(fields['day'])), number(row.get(fields['named'])), number(row.get(fields['asked']))
            if day and asked and named is not None and row.get(fields['question']) is not None:
                out.append((str(row[fields['question']]), str(row.get(fields['term'])), day, min(named, asked), asked))
        return out


def keep_questions(source, store, account, terms, first, last):
    """Experiments' numbers per question (questions.keep), of the brand and the competitors its answers name
    most, some days at a time: one answer holds at most ROWS rows."""
    fields = source.question_fields()
    if not fields:
        LOG.info('rankshift questions: this project lists no daily fact per question')
        return
    listed = [{'id': str(r['prompts.id']), 'text': r.get(fields['words'])} for r in source.rows({'dimensions': ['prompts.id', fields['words']]})
              if r.get('prompts.id') is not None]
    names = {t: name for t, name, own in terms if not own}
    for brand_id, name in ((t, name) for t, name, own in terms if own):
        with store.connect() as db:
            new = questions.first_time(db, account['id'], name)
        start, end = dt.date.fromisoformat(first), dt.date.fromisoformat(last)
        recent, rivals, total = (end - dt.timedelta(days=6)).isoformat(), {}, {}
        asked_now = set()
        for q, term, _, seen, _ in source.question_days(fields, [brand_id, *names], recent, last):
            asked_now.add(q)
            if seen and term in names:
                rivals.setdefault(q, {}).setdefault(names[term], 0)
                rivals[q][names[term]] += seen
                total[term] = total.get(term, 0) + seen
        wanted = [brand_id, *sorted(total, key=lambda t: -total[t])[:questions.COMPARED]]
        step = max(1, min(28, ROWS // (max(1, len(listed)) * len(wanted) + 1)))
        if new:
            start = end - dt.timedelta(days=questions.HISTORY - 1)
        days, empty = [], 0
        while end >= start and empty < 28:  # newest first; four weeks without a row: the service has no more
            since = max(start, end - dt.timedelta(days=step - 1))
            found = source.question_days(fields, wanted, since.isoformat(), end.isoformat())
            days += [(q, day, seen / asked, int(asked), '' if term == brand_id else names[term]) for q, term, day, seen, asked in found]
            empty = 0 if found else empty + step
            end = since - dt.timedelta(days=1)
        with store.connect() as db:
            questions.keep(db, account['id'], name, [{**q, 'rivals': sorted(rivals.get(q['id'], {}), key=lambda n: -rivals[q['id']][n])} for q in listed if q['id'] in asked_now], days)  # not the ones only suggested, or paused


def day_text(brand, day, terms, models, facts):
    """One day of the brand: its numbers, per model, and the competitors that day, as plain lines."""
    seen = facts['visibility'].get((day, brand[0])) or {}
    lines = []
    found, total = number(seen.get('articles_where_term_found')), number(seen.get('total_articles'))
    if percent(seen.get('mention_percentage')):
        lines.append(f'Visibility: {percent(seen["mention_percentage"])}'
                     + (f' (mentioned in {int(found):,} of {int(total):,} AI answers)' if found is not None and total else ''))
    share = (facts['share'].get((day, brand[0])) or {}).get('share_of_voice')
    if percent(share):
        lines.append(f'Share of voice: {percent(share)}')
    cited = (facts['cited'].get((day, brand[0])) or {}).get('citation_rate')
    if percent(cited):
        lines.append(f'Citation rate: {percent(cited)}')
    per = sorted(((models.get(k[2], ''), v.get('mention_percentage')) for k, v in facts['by_model'].items()
                  if k[0] == day and k[1] == brand[0] and models.get(k[2]) and percent(v.get('mention_percentage'))),
                 key=lambda x: -number(x[1]))
    if per:
        lines.append('By AI model: ' + ', '.join(f'{name} {percent(value)}' for name, value in per))
    rivals = sorted(((name, (facts['visibility'].get((day, term_id)) or {}).get('mention_percentage')) for term_id, name, own in terms
                     if not own and percent((facts['visibility'].get((day, term_id)) or {}).get('mention_percentage'))),
                    key=lambda x: -number(x[1]))[:COMPETITORS]
    if rivals:
        lines.append('Competitors: ' + ', '.join(f'{name} {percent(value)}' for name, value in rivals))
    return '\n'.join(lines)


def trend_text(brand, days, terms, facts, domains):
    """The brand's daily visibility over the window (oldest first), the competitors' average and the most cited sources."""
    series = [(d, (facts['visibility'].get((d, brand[0])) or {}).get('mention_percentage')) for d in days]
    series = [(d, v) for d, v in series if percent(v)]
    lines = []
    if series:
        lines.append('Visibility by day: ' + ', '.join(f'{d} {percent(v)}' for d, v in series))
        mean = sum(number(v) for _, v in series) / len(series)
        lines.append(f'Average visibility: {percent(mean)}')
    averages = []
    for term_id, name, own in terms:
        values = [number((facts['visibility'].get((d, term_id)) or {}).get('mention_percentage')) for d in days]
        values = [v for v in values if v is not None]
        if values and not own:
            averages.append((name, sum(values) / len(values)))
    if averages:
        averages.sort(key=lambda x: -x[1])
        lines.append('Competitors, average visibility: ' + ', '.join(f'{n} {percent(v)}' for n, v in averages[:COMPETITORS]))
    if domains:
        lines.append('Most cited sources: ' + ', '.join(f'{d} ({c:,} answers)' for d, c in domains))
    return '\n'.join(lines)


def dates(first, last):
    out, day = [], dt.date.fromisoformat(first)
    while day.isoformat() <= last:
        out.append(day.isoformat())
        day += dt.timedelta(days=1)
    return out


def read(source, first, start, last):
    """Everything a run needs: the brands, the models, the daily facts from first, and the brand's per model from start."""
    terms, models = source.terms(), source.models()
    own = [term_id for term_id, _, mine in terms if mine]
    if not own:
        raise source.helpers.SourceError('rankshift_no_brand')
    facts = {fact: source.daily(fact, first, last) for fact in FACTS}
    facts['by_model'] = source.daily('visibility', start, last, by_model=own)
    return terms, models, facts


def day_events(account, own, days, terms, models, facts):
    out = []
    for brand in own:
        for day in days:
            body = day_text(brand, day, terms, models, facts)
            if body:  # none: Rankshift asked nothing that day
                out.append({'account_id': account['id'], 'source_id': 'day:' + key(brand[0], day), 'kind': 'rankshift.day',
                            'occurred_at': day + 'T00:00:00+00:00', 'title': f'{brand[1]} AI visibility, {day}', 'body': body,
                            'metadata': {'brand': brand[1], 'day': day, 'source_url': SITE}, 'deleted': False, 'reviewed': True})
    return out


def read_older(source, store, account, state, today, before):
    """The days before `before`, up to OLDER_DAYS back, a quarter at a time (one answer holds at most ROWS rows), newest first,
    until a quarter has none. Read once: state `older` says so."""
    end, first = dt.date.fromisoformat(before) - dt.timedelta(days=1), today - dt.timedelta(days=OLDER_DAYS)
    while end >= first:
        since = max(first, end - dt.timedelta(days=90)).isoformat()
        terms, models, facts = read(source, since, since, end.isoformat())
        found = day_events(account, [t for t in terms if t[2]], dates(since, end.isoformat()), terms, models, facts)
        if not found:
            break
        store.commit_page(account['id'], state, found)
        end = dt.date.fromisoformat(since) - dt.timedelta(days=1)
    state['older'] = True
    store.commit_page(account['id'], state, [])


def sync(store, config, account, helpers):
    source = Source(config, account, helpers)
    state = dict(store.checkpoint(account['id']) or {})
    today = dt.date.fromisoformat(helpers.now()[:10])
    last = (today - dt.timedelta(days=1)).isoformat()  # finished days only
    through = state.get('through')
    # on from the day after the last one read, and always the last REREAD_DAYS again; the first run bootstrap_days back
    start = min(dt.date.fromisoformat(through) + dt.timedelta(days=1), today - dt.timedelta(days=REREAD_DAYS)) if through \
        else today - dt.timedelta(days=int(config.get('bootstrap_days', 30)))
    start = start.isoformat()
    window = (today - dt.timedelta(days=TREND_DAYS)).isoformat()
    terms, models, facts = read(source, min(start, window), start, last)
    domains = source.domains(window, last)
    own = [t for t in terms if t[2]]
    events = day_events(account, own, dates(start, last), terms, models, facts)
    for brand in own:
        body = trend_text(brand, dates(window, last), terms, facts, domains)
        if body:
            events.append({'account_id': account['id'], 'source_id': 'trend:' + key(brand[0]), 'kind': 'rankshift.trend',
                           'occurred_at': last + 'T00:00:00+00:00', 'title': f'{brand[1]} AI visibility, last {TREND_DAYS} days',
                           'body': body, 'metadata': {'brand': brand[1], 'from': window, 'to': last, 'source_url': SITE},
                           'deleted': False, 'reviewed': True})
    if questions.on(config):
        try:
            state['sites'] = source.sites()
        except helpers.SourceError as error:
            LOG.warning('rankshift sites error=%s', error.category)
    names = [b[1] for b in own]
    state.update(through=last, mode='incremental', coverage_complete=True, page_token=None,
                 account_name=names[0] if len(names) == 1 else ', '.join(names[:3]))
    count = store.commit_page(account['id'], state, events)
    if config.get('living_pages') is True and not state.get('older'):
        try:
            read_older(source, store, account, state, today, start)
        except helpers.SourceError as error:  # the next run tries again
            LOG.warning('rankshift older days error=%s', error.category)
    if questions.on(config):
        try:
            keep_questions(source, store, account, terms, start, last)
        except (helpers.SourceError, *questions.FAILED) as error:
            LOG.warning('rankshift questions error=%s', getattr(error, 'category', type(error).__name__))
    return {'mode': 'incremental', 'events': count}


def check(config, account, helpers):
    """A real read without storing anything: the token reads the project's brands, and one is marked as its own."""
    source = Source(config, account, helpers)
    if not any(own for _, _, own in source.terms()):
        raise helpers.SourceError('rankshift_no_brand')
    return None
