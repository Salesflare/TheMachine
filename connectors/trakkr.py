"""Trakkr: how the owner's brands show up in AI answers (ChatGPT, Claude, Perplexity, Gemini and the rest Trakkr asks),
next to their competitors. Read only: Trakkr's public API (https://trakkr.ai/openapi.json), GET only, five endpoints:
get-brands, get-scores, get-competitor-data, get-citations and, for experiments, get-prompts. Nothing is ever written to Trakkr.

The key is a Trakkr API key (Exports, API keys; the REST API comes with the Scale plan), pasted. Trakkr signs in with
OAuth only for its MCP server, which answers a chat model in free text, so the documented API and its key are what
read the numbers. The key is treated as opaque: any printable text without spaces.

    {"id": "trakkr", "service": "trakkr", "transport": "api", "boundary": "work", "credential": "trakkr",
     "poll_seconds": 21600}

What comes in, for each active brand the key can read (at most BRANDS):
- trakkr.day: one per day Trakkr measured: its visibility score (0-100, weighted by where the brand appears in the
  answer), presence (the share of answers that mention it), average rank and mentions, plus the competitors that day
  when Trakkr gives them. Trakkr may restate the last days, so each run reads the last REREAD_DAYS again.
- trakkr.trend: one per brand, rewritten each run: its daily visibility over the last TREND_DAYS days, per AI model
  in the latest scan, the competitors over that window and the sources AI answers cited most.
With experiments on (config `goal_experiments`) also, per tracked question: its share of answers that name the brand, day
by day, and which competitors and pages its answers show (machine/experiments/questions.py). Two more reads a sync, and
once per question its history. A failure there never stops the rest.
Both are reference numbers, never news: they come in as already reviewed, so they never make a to-do. Pages and chat
find them by the brand's name and cite them like any message.

The first run reads bootstrap_days (default 30) back; later runs read on from the last day read. With Pages on (config
`living_pages`) the days before those come in once too, up to a year back. The card is named
after the brand (state account_name).
"""
import datetime as dt
import hashlib
import http.client
import json
import logging
import re
import urllib.error
import urllib.parse
import urllib.request

from machine import kinds as kind_rows
from machine.experiments import questions

KINDS = {kind: row['name'] for kind, row in kind_rows.KINDS.items() if row['service'] == 'trakkr'}  # machine/kinds.py says
# How each kind reads in the message viewer and the app its link opens in (machine/store/message_view.py)
VIEWS = {kind: 'card' for kind in KINDS}
APP = 'Trakkr'
SETUP = {
    'label': 'Trakkr',
    'what': 'How often AI answers mention your brand, next to your competitors.',
    'account': {'id': 'trakkr', 'service': 'trakkr', 'transport': 'api', 'boundary': 'work', 'credential': 'trakkr',
                'poll_seconds': 21600},
    'secret': 'Trakkr API key',
    'note': 'In Trakkr: Exports, API keys (Scale plan). Only reads.',
    'token_url': 'https://trakkr.ai/exports/api-keys',
    'no_oauth': 'Trakkr offers OAuth only for its MCP server, which answers in free text; its API takes an API key.',
    'hints': {'trakkr_key_rejected': 'Trakkr asks for a new API key',
              'trakkr_http:HTTP_402': 'Trakkr’s API needs its Scale plan'},
    # What the owner reads when the check turns the key down (onboarding.connect): plain words and what to do.
    'errors': {'trakkr_key_rejected': ('Trakkr didn’t accept that key', 'copy the API key from Trakkr again and paste it here'),
               'trakkr_http:HTTP_402': ('Trakkr’s API needs its Scale plan', 'upgrade in Trakkr, then connect again'),
               'trakkr_http:HTTP_403': ('Trakkr didn’t allow that key', 'check that the key can read your brand'),
               'trakkr_credential_unavailable': ('That doesn’t look like a Trakkr API key', 'copy it again from Trakkr and paste it here'),
               'trakkr_no_brand': ('This Trakkr account tracks no brand yet', 'add your brand in Trakkr, then connect again'),
               'trakkr_network': ('Trakkr didn’t answer', 'try again in a minute')},
}
BASE = 'https://api.trakkr.ai/'
SITE = 'https://trakkr.ai/'
LOG = logging.getLogger('personal-assistant')
PATHS = ('get-brands', 'get-scores', 'get-competitor-data', 'get-citations', 'get-prompts')
TOKEN = re.compile(r'[\x21-\x7e]{8,4000}')  # opaque: any printable text without spaces
BRANDS = 5           # brands read per account
REREAD_DAYS = 3      # Trakkr may restate the last days
OLDER_DAYS = 365     # with Pages on, once: the days before the first run's, so a page can show a longer period
TREND_DAYS = 30      # also one of the competitor views' windows (7, 14, 30, 90)
COMPETITORS = 8      # competitors named on a day and in the trend
DOMAINS = 10         # most cited sources in the trend


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # never forward the key to a redirect target


def number(value):
    try:
        found = float(value)
    except (TypeError, ValueError):
        return None
    return found if found == found else None


def score(value):
    """A 0-100 score as '42.3', or ''."""
    found = number(value)
    return f'{found:.1f}' if found is not None else ''


def share(value):
    """A 0-100 share as '42.3%', or ''."""
    found = number(value)
    return f'{found:.1f}%' if found is not None else ''


def day_of(value):
    """The date part of an ISO date or time ('2026-12-20', '2026-12-20T03:00:00Z'), or None."""
    match = re.match(r'(\d{4}-\d{2}-\d{2})', str(value or ''))
    return match.group(1) if match else None


def text(value, limit=120):
    return ' '.join(str(value or '').split())[:limit]


def key(*parts):
    return hashlib.sha256('\n'.join(parts).encode()).hexdigest()[:32]


class Source:
    def __init__(self, config, account, helpers):
        self.helpers = helpers
        try:
            secret = helpers.credential(config, account.get('credential') or 'trakkr')
        except Exception:
            raise helpers.SourceError('trakkr_credential_unavailable') from None
        secret = str(secret or '').strip()
        if not TOKEN.fullmatch(secret):
            raise helpers.SourceError('trakkr_credential_unavailable')
        self.headers = {'Authorization': 'Bearer ' + secret, 'Accept': 'application/json', 'User-Agent': 'TheMachine/1'}
        self.opener = urllib.request.build_opener(NoRedirect())
        self.sites = {}  # {brand: its website}, as get-brands gives it

    def get(self, path, **params):
        """One GET of one of PATHS. Never another path, host or method."""
        SourceError = self.helpers.SourceError
        if path not in PATHS:
            raise SourceError('trakkr_path_not_allowed')
        query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
        request = urllib.request.Request(BASE + path + ('?' + query if query else ''), headers=self.headers, method='GET')
        try:
            with self.opener.open(request, timeout=60) as response:
                raw = response.read(20_000_001)
        except urllib.error.HTTPError as error:
            retry = error.headers.get('Retry-After', '') if error.headers else ''
            error.close()
            if error.code == 401:
                raise SourceError('trakkr_key_rejected', 401) from None
            raise SourceError('trakkr_http', error.code, retry_after=int(retry) if retry.isdigit() else None) from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            raise SourceError('trakkr_network') from None
        if len(raw) > 20_000_000:
            raise SourceError('trakkr_response_too_large')
        try:
            answer = json.loads(raw)
        except (ValueError, UnicodeError):
            raise SourceError('trakkr_invalid_json') from None
        if not isinstance(answer, dict):
            raise SourceError('trakkr_invalid_json')
        return answer

    def brands(self):
        """[(id, name)] of the active brands the key reads, at most BRANDS."""
        found = self.get('get-brands').get('brands')
        out = []
        for row in found if isinstance(found, list) else ():
            if isinstance(row, dict) and row.get('active', True) is not False and row.get('id') and text(row.get('name')):
                out.append((str(row['id']), text(row['name'])))
                if text(row.get('website')):
                    self.sites[text(row['name'])] = text(row['website'], 200)
        return out[:BRANDS]

    def days(self, brand_id, days):
        """{day: point} of the brand's daily visibility over the last days (7 to 365)."""
        found = self.get('get-scores', brand_id=brand_id, days=max(7, min(365, days)), view='time_series').get('time_series')
        out = {}
        for point in found if isinstance(found, list) else ():
            day = day_of(point.get('date')) if isinstance(point, dict) else None
            if day:
                out[day] = point
        return out

    def models(self, brand_id):
        """[(model, visibility, presence)] in the latest scan, most visible first."""
        found = self.get('get-scores', brand_id=brand_id, days=7, view='by_model').get('models')
        out = [(text(m.get('model'), 60), number(m.get('visibility')), number(m.get('presence')))
               for m in (found if isinstance(found, list) else ()) if isinstance(m, dict)]
        return sorted([m for m in out if m[0] and m[1] is not None], key=lambda m: -m[1])

    def rivals(self, brand_id, days=TREND_DAYS):
        """[(name, visibility over the window, {day: visibility})] of the competitors, not the brand itself. days: 7, 14, 30 or 90."""
        found = self.get('get-competitor-data', brand_id=brand_id, view='over_time', days=days, granularity='day').get('brands')
        out = []
        for row in found if isinstance(found, list) else ():
            if not isinstance(row, dict) or row.get('is_you') or not text(row.get('name')):
                continue
            points = {}
            for point in row.get('data_points') or ():
                day = day_of(point.get('date')) if isinstance(point, dict) else None
                if day and number(point.get('visibility')) is not None:
                    points[day] = number(point['visibility'])
            out.append((text(row['name']), number(row.get('visibility')), points))
        return out

    def sources(self, brand_id):
        """[(domain, citations)] AI answers cited most over the window."""
        found = self.get('get-citations', brand_id=brand_id, view='sources', days=TREND_DAYS, limit=DOMAINS).get('sources')
        out = []
        for row in (found if isinstance(found, list) else ())[:DOMAINS]:
            if isinstance(row, dict) and text(row.get('domain')) and number(row.get('total_citations')):
                out.append((text(row['domain']), int(number(row['total_citations']))))
        return out


    def questions(self, brand_id):
        """The questions Trakkr asks for the brand: [{'id', 'text', 'topic', 'rivals', 'pages'}]. The competitors its answers
        name and the pages they cite come from the last TREND_DAYS' citations, most cited first."""
        found = self.get('get-prompts', brand_id=brand_id, active_only='true', limit=min(500, questions.MAX)).get('prompts')
        cited = self.get('get-citations', brand_id=brand_id, view='list', days=TREND_DAYS, limit=500).get('citations')
        pages, rivals = {}, {}
        for row in cited if isinstance(cited, list) else ():
            if not isinstance(row, dict) or not str(row.get('url') or '').startswith(('https://', 'http://')):
                continue
            for asked in row.get('prompts') or ():
                asked = text(asked, 300)
                pages.setdefault(asked, []).append({'url': str(row['url'])[:500], 'domain': text(row.get('domain')), 'names_us': row.get('mentions_brand') is True})
                for name in row.get('competitors') or ():
                    rivals.setdefault(asked, {}).setdefault(text(name, 80), 0)
                    rivals[asked][text(name, 80)] += 1
        out = []
        for row in found if isinstance(found, list) else ():
            if isinstance(row, dict) and row.get('id') and text(row.get('text'), 300):
                asked = text(row['text'], 300)
                out.append({'id': str(row['id']), 'text': asked, 'topic': text(row.get('focus_area')), 'pages': pages.get(asked, []),
                            'rivals': sorted(rivals.get(asked, {}), key=lambda n: -rivals[asked][n])})
        return out

    def question_scan(self, brand_id):
        """[(question id, day, share 0-1, None)] of the latest finished scan."""
        found = self.get('get-scores', brand_id=brand_id, days=7, view='by_prompt')
        day = day_of(found.get('date'))
        return [(str(p['prompt_id']), day, number(p['presence']) / 100, None) for p in found.get('prompts') or ()
                if day and isinstance(p, dict) and p.get('prompt_id') and number(p.get('presence')) is not None]

    def question_days(self, brand_id, question_id, days):
        """{day: share 0-1} of one question over the last days."""
        found = self.get('get-scores', brand_id=brand_id, prompt_id=question_id, days=days, view='time_series').get('time_series')
        return {day_of(p.get('date')): number(p['presence']) / 100 for p in (found if isinstance(found, list) else ())
                if isinstance(p, dict) and day_of(p.get('date')) and number(p.get('presence')) is not None}


def keep_questions(source, store, account, brand_id, name, last, whole):
    """Experiments' numbers per question (questions.keep), and the history of some that have none yet. whole: the brand's
    own {day: share}: when every question answers with exactly that, the question was ignored and nothing is kept."""
    listed, days = source.questions(brand_id), [d for d in source.question_scan(brand_id) if d[1] <= last]
    with store.connect() as db:
        questions.keep(db, account['id'], name, listed, days)
        waiting = questions.unread(db, account['id'], name)
    read = {q: {d: s for d, s in source.question_days(brand_id, q, questions.HISTORY).items() if d <= last} for q in waiting}
    both = [{d: (s, whole[d]) for d, s in r.items() if d in whole} for r in read.values()]
    if len(read) > 1 and all(b and all(s == w for s, w in b.values()) for b in both):
        return
    with store.connect() as db:
        questions.keep(db, account['id'], name, listed, [(q, d, s, None) for q, found in read.items() for d, s in found.items()])
        questions.history_read(db, account['id'], name, list(read), last)


def day_text(point, day, rivals):
    lines = []
    if score(point.get('visibility')):
        lines.append(f'Visibility score: {score(point["visibility"])} of 100')
    if share(point.get('presence')):
        lines.append(f'Presence: {share(point["presence"])} of AI answers mention it')
    rank = number(point.get('average_rank'))
    if rank:
        lines.append(f'Average rank when mentioned: {rank:.1f}')
    mentions = number(point.get('mentions'))
    if mentions:
        models = number(point.get('models_mentioned'))
        lines.append(f'Mentions: {int(mentions):,}' + (f' across {int(models)} AI models' if models else ''))
    that_day = sorted(((name, points[day]) for name, _, points in rivals if day in points), key=lambda r: -r[1])[:COMPETITORS]
    if that_day and lines:
        lines.append('Competitors: ' + ', '.join(f'{name} {score(value)}' for name, value in that_day))
    return '\n'.join(lines)


def trend_text(points, models, rivals, sources):
    series = [(day, number(points[day].get('visibility'))) for day in sorted(points)]
    series = [(day, value) for day, value in series if value is not None]
    lines = []
    if series:
        lines.append('Visibility score by day: ' + ', '.join(f'{day} {score(value)}' for day, value in series))
        lines.append(f'Average visibility score: {score(sum(v for _, v in series) / len(series))}')
    if models:
        lines.append('By AI model, latest scan: ' + ', '.join(f'{name} {score(value)}' for name, value, _ in models))
    ranked = sorted(((name, value) for name, value, _ in rivals if value is not None), key=lambda r: -r[1])[:COMPETITORS]
    if ranked:
        lines.append('Competitors, visibility score: ' + ', '.join(f'{name} {score(value)}' for name, value in ranked))
    if sources:
        lines.append('Most cited sources: ' + ', '.join(f'{domain} ({count:,} citations)' for domain, count in sources))
    return '\n'.join(lines)


def day_events(account, brand_id, name, points, rivals):
    out = []
    for day in sorted(points):
        body = day_text(points[day], day, rivals)
        if body:
            out.append({'account_id': account['id'], 'source_id': 'day:' + key(brand_id, day), 'kind': 'trakkr.day',
                        'occurred_at': day + 'T00:00:00+00:00', 'title': f'{name} AI visibility, {day}', 'body': body,
                        'metadata': {'brand': name, 'day': day, 'source_url': SITE}, 'deleted': False, 'reviewed': True})
    return out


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
    brands = source.brands()
    if not brands:
        raise helpers.SourceError('trakkr_no_brand')
    events, series = [], {}
    for brand_id, name in brands:
        reach = (today - min(dt.date.fromisoformat(start), dt.date.fromisoformat(window))).days
        points = series[brand_id] = source.days(brand_id, reach)
        models, rivals, cited = source.models(brand_id), source.rivals(brand_id), source.sources(brand_id)
        events += day_events(account, brand_id, name, {d: p for d, p in points.items() if start <= d <= last}, rivals)
        body = trend_text({d: p for d, p in points.items() if window <= d <= last}, models, rivals, cited)
        if body:
            events.append({'account_id': account['id'], 'source_id': 'trend:' + key(brand_id), 'kind': 'trakkr.trend',
                           'occurred_at': last + 'T00:00:00+00:00', 'title': f'{name} AI visibility, last {TREND_DAYS} days',
                           'body': body, 'metadata': {'brand': name, 'from': window, 'to': last, 'source_url': SITE},
                           'deleted': False, 'reviewed': True})
    if questions.on(config):
        state['sites'] = source.sites
    names = [name for _, name in brands]
    state.update(through=last, mode='incremental', coverage_complete=True, page_token=None,
                 account_name=names[0] if len(names) == 1 else ', '.join(names[:3]))
    count = store.commit_page(account['id'], state, events)
    if config.get('living_pages') is True and not state.get('older'):
        try:  # once: the days before these, their competitors as far back as Trakkr gives them
            older = [e for brand_id, name in brands for e in day_events(
                account, brand_id, name, {d: p for d, p in source.days(brand_id, OLDER_DAYS).items() if d < start}, source.rivals(brand_id, 90))]
            state['older'] = True
            store.commit_page(account['id'], state, older)
        except helpers.SourceError as error:  # the next run tries again
            LOG.warning('trakkr older days error=%s', error.category)
    if questions.on(config):
        for brand_id, name in brands:
            try:
                keep_questions(source, store, account, brand_id, name, last, {d: number(p.get('presence')) / 100 for d, p in series[brand_id].items()
                                                                              if number(p.get('presence')) is not None})
            except (helpers.SourceError, *questions.FAILED) as error:
                LOG.warning('trakkr questions error=%s', getattr(error, 'category', type(error).__name__))
    return {'mode': 'incremental', 'events': count}


def check(config, account, helpers):
    """A real read without storing anything: the key reads at least one active brand."""
    if not Source(config, account, helpers).brands():
        raise helpers.SourceError('trakkr_no_brand')
    return None
