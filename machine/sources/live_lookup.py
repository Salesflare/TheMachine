"""Looking something up in a connected app while a to-do's run works: Intercom and Salesflare, with the sign-in the connection already holds.
The stored messages are what came in; this is what lies beyond them (an older conversation, a help article, an account's tasks). It only
reads: each question is one GET, or one of Intercom's two searches, on the exact routes below. Nothing found is stored."""
import re
import time
import urllib.parse

from machine import abilities, openclaw_off, own_address
from machine.sources import exclusions
from machine.sources.reading import SourceError
from machine.sources.salesflare import Salesflare
from machine.text import plain_html

HOSTS = {'intercom': 'intercom.com', 'salesflare': 'salesflare.com'}  # whose own tool server says nothing a connection here doesn't
ROWS, WAIT, TEXT, KNOWN = 10, 40, 1500, 600  # rows of an answer; seconds of one request; characters of one text in a list; seconds an account's check holds
LOOKS = {
    'intercom': {'conversations': 'by words in the first message, or a customer’s email', 'conversation': 'one whole, by id', 'contacts': 'by email or name',
                 'articles': 'help articles by words', 'article': 'one whole, by id'},
    'salesflare': {'accounts': 'by name or domain', 'account': 'one, by id', 'feed': 'what happened on an account, by its id', 'contacts': 'by name or email',
                   'tasks': 'by words, or an account’s by its id', 'opportunities': 'by words, or an account’s by its id', 'pipelines': 'with their stages'},
}
BY_ID = ('conversation', 'article', 'account', 'feed')
_checked = {}


class Refused(ValueError):
    """Why nothing came back, in words for the run."""


def accounts(config):
    """The connections a run can look something up in: signed in, and not one that is told to bring nothing in."""
    return [a for a in (config or {}).get('accounts') or [] if isinstance(a, dict) and a.get('service') in LOOKS and a.get('credential')
            and a.get('enabled') is not False and abilities.signals_on(a)]


def readable(config, services):
    """The owner's own connections of these services that bring something in."""
    return [a for a in (config or {}).get('accounts') or [] if isinstance(a, dict) and a.get('service', 'gmail') in services and not a.get('shared')
            and a.get('enabled') is not False and abilities.signals_on(a)]


def covers(config, server):
    """Whether this tool server (its settings) is of a service The Machine is connected to itself: nobody signs in to that twice."""
    try:
        host = (urllib.parse.urlsplit(str(server.get('url') or '')).hostname or '').lower()
    except ValueError:
        return False
    return any(host == HOSTS[a['service']] or host.endswith('.' + HOSTS[a['service']]) for a in accounts(config))


def needless(config, server, name=''):
    """A tool server our runs go without: The Machine itself (own_address.py), and one of `covers` on a Machine that doesn't use OpenClaw's
    sign-ins. It isn't offered, and nobody is asked to sign in for it."""
    return own_address.ours(config, server, name) or openclaw_off.on(config) and covers(config, server)


def look(config, service, what, query='', id='', offset=0, account_id=None):
    service, what = str(service), str(what)
    found = [a for a in accounts(config) if a['service'] == service and account_id in (None, '', a['id'])]
    if not found:
        raise Refused(f'There is no connection to look this up in. There is: {", ".join(a["service"] + " " + a["id"] for a in accounts(config)) or "none"}.')
    if len(found) > 1:
        raise Refused(f'Give account_id, one of: {", ".join(a["id"] for a in found)}.')
    if what not in LOOKS[service]:
        raise Refused(f'look is one of {", ".join(LOOKS[service])} for {service}.')
    query, id = ' '.join(str(query or '').split())[:200], str(id or '').strip()
    if what in BY_ID and not re.fullmatch(r'[0-9]{1,20}', id):
        raise Refused(f'Give the id of the {"account" if what == "feed" else what}, a number.')
    if what in ('tasks', 'opportunities') and id and not re.fullmatch(r'[0-9]{1,20}', id):
        raise Refused('Give the account’s id, a number.')
    if what not in BY_ID and what != 'pipelines' and not query and not id:
        raise Refused('Give query.')
    offset = offset if isinstance(offset, int) and not isinstance(offset, bool) and 0 <= offset <= 1000 else 0
    try:
        return (_intercom if service == 'intercom' else _salesflare)(config, found[0], what, query, id, offset)
    except (SourceError, KeyError, OSError) as error:
        raise Refused(said(service.capitalize(), error)) from None


def said(name, error):
    status = getattr(error, 'status', None)
    if status == 404:
        return f'{name} has nothing by that id.'
    if status == 403:
        return f'{name} doesn’t let this connection read that. Carry on with what you have; it is nothing the owner has to sign in for.'
    if status == 401 or getattr(error, 'category', '') == 'account_identity_mismatch' or isinstance(error, (KeyError, OSError)):
        return f'{name}’s connection doesn’t work now. If the to-do can’t do without it, say that {name} needs a look under Connections.'
    if status == 429:
        return f'{name} takes no more questions for a moment. Carry on without, or ask once more later.'
    if status == 400 or status == 422:
        return f'{name} didn’t take that question. Ask it another way.'
    return f'{name} gave no answer just now. Carry on without, or ask once more later.'


def _known(source, account, config):
    """The sign-in is still of the account it was connected as, looked at once in a while."""
    key = (account['service'], account['id'], hash(source.token()))
    if time.monotonic() - _checked.get(key, -KNOWN) >= KNOWN:
        source.profile()
        _checked[key] = time.monotonic()
    return source


# --- Intercom ------------------------------------------------------------------------------------------------------------

_ARTICLE = re.compile(r'/articles/[0-9]{1,20}|/articles/search\?[^#]{1,900}')


def _intercom(config, account, what, query, id, offset):
    from machine.sources.connectors import CONNECTOR_HELPERS, load_connector  # it imports the connections' own modules
    connector = load_connector('intercom')

    class Reader(connector.Source):
        def allowed(self, method, path, payload):
            return connector.readable(method, path) or method == 'GET' and bool(_ARTICLE.fullmatch(path)) or method == 'POST' and path == '/contacts/search'

        def request(self, method, path, payload=None, region=None, timeout=WAIT):
            return super().request(method, path, payload, region, timeout)
    source = _known(Reader(config, account, CONNECTOR_HELPERS), account, config)

    def search(kind, value, most=ROWS):
        return [r for r in source.request('POST', f'/{kind}/search', {'query': value, 'pagination': {'per_page': most}}).get(kind if kind == 'conversations' else 'data') or []
                if isinstance(r, dict)]

    def people(most=ROWS):
        field = {'field': 'email', 'operator': '=', 'value': query.lower()} if '@' in query else {'field': 'name', 'operator': '~', 'value': query}
        return search('contacts', field, most)
    if what == 'conversation':
        return _conversation(config, account, connector, source.request('GET', '/conversations/' + id), CONNECTOR_HELPERS)
    if what == 'conversations':
        if '@' in query:
            ids = [str(p['id']) for p in people() if p.get('id')]
            if not ids:
                return {'found': [], 'note': 'No contact with that email address.'}
            value = {'operator': 'OR', 'value': [{'field': 'contact_ids', 'operator': '=', 'value': i} for i in ids]}
        else:
            value = {'operator': 'OR', 'value': [{'field': f, 'operator': '~', 'value': query} for f in ('source.body', 'source.subject')]}
        return {'found': [_brief(account, connector, r) for r in search('conversations', value) if not _left_out(config, account, *_said_first(r))],
                'note': 'Words are found in a conversation’s first message only. Read one whole with look conversation.'}
    if what == 'contacts':
        return {'found': [slim({k: p.get(k) for k in ('id', 'role', 'name', 'email', 'phone', 'external_id', 'location', 'custom_attributes', 'unsubscribed_from_emails')}
                               | {'last_seen_at': _day(p.get('last_seen_at')), 'last_replied_at': _day(p.get('last_replied_at'))}) for p in people()]}
    if what == 'article':
        return _article(source.request('GET', '/articles/' + id), 20_000)
    data = source.request('GET', '/articles/search?' + urllib.parse.urlencode({'phrase': query})).get('data')
    rows = data.get('articles') if isinstance(data, dict) else None
    return {'found': [_article(a, 300) for a in rows or [] if isinstance(a, dict)][:ROWS]}


def _day(value):
    return time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime(value)) if type(value) is int and 0 < value < 1 << 33 else None


def _said_first(raw):
    """A conversation's title, first message and sender, whole."""
    source = raw.get('source') if isinstance(raw.get('source'), dict) else {}
    author = source.get('author') if isinstance(source.get('author'), dict) else {}
    return plain_html(str(raw.get('title') or source.get('subject') or '')), plain_html(str(source.get('body') or '')), str(author.get('email') or author.get('name') or '')


def _brief(account, connector, raw):
    source = raw.get('source') if isinstance(raw.get('source'), dict) else {}
    author = source.get('author') if isinstance(source.get('author'), dict) else {}
    return {'id': str(raw.get('id')), 'title': plain_html(str(raw.get('title') or source.get('subject') or ''))[:200], 'state': raw.get('state'),
            'from': str(author.get('email') or author.get('name') or '')[:200], 'created': _day(raw.get('created_at')), 'updated': _day(raw.get('updated_at')),
            'first_message': plain_html(str(source.get('body') or ''))[:300], 'url': _page(account, connector, raw.get('id'))}


def _page(account, connector, id):
    return f"{connector.REGIONS.get(account.get('region') or 'us', connector.REGIONS['us'])[1]}/a/inbox/{account.get('workspace_id')}/inbox/shared/all/conversation/{id}"


def _conversation(config, account, connector, raw, helpers):
    event = connector.event(account, raw, helpers)
    about = event['metadata']
    if _left_out(config, account, event['title'], event['body'], about.get('from')):
        raise Refused('The owner keeps conversations like this one out of The Machine.')
    return slim({'id': event['source_id'], 'title': event['title'], 'customer': about.get('contact_name'), 'customer_email': about.get('contact_email'), 'state': about.get('state'),
                 'assignee': about.get('assignee_name'), 'updated': event['occurred_at'], 'url': about.get('source_url')}) | {
                     'text': _ends(_times(event['body'])), **({'shortened': True} if about.get('truncated') else {})}


def _times(text):
    return re.sub(r'(?m)^(\d{9,11})(?= · )', lambda m: _day(int(m[1])) or m[1], text)


def _ends(text, most=14_000):
    """A long conversation's beginning and its latest words: what is asked for is mostly at the end."""
    return text if len(text) <= most else f'{text[:most // 4]}\n[… {len(text) - most} characters left out here …]\n{text[-(most - most // 4):]}'


def _article(raw, most):
    text = plain_html(str(raw.get('body') or ''))
    return slim({'id': str(raw.get('id')), 'title': str(raw.get('title') or '')[:300], 'about': str(raw.get('description') or '')[:300], 'state': raw.get('state'), 'url': raw.get('url')}) | {
        'text': text[:most], **({'shortened': True} if len(text) > most else {})}


# --- Salesflare ----------------------------------------------------------------------------------------------------------


class _Reader(Salesflare):
    ROUTES = (*Salesflare.ROUTES, r'/contacts', r'/tasks', r'/pipelines')

    def join_account(self, crm_id):
        raise SourceError('salesflare_join_disabled')


def _salesflare(config, account, what, query, id, offset):
    source = _known(_Reader(config, {**account, 'timeout_seconds': WAIT, 'feed_timeout_seconds': WAIT}), account, config)
    if what == 'account':
        return slim(source.get('/accounts/' + id))
    if what == 'pipelines':
        return {'found': slim(source.get('/pipelines'), 50)}
    if what == 'feed':
        rows = [r for r in source.get(f'/accounts/{id}/feed', {'limit': 20}) or [] if isinstance(r, dict)]
        rows = [r for r in rows if not _left_out(config, account, *_crm_words(r))]
        return {'found': [slim(r) for r in rows]}
    params = {'limit': ROWS, **({'offset': offset} if offset else {}), **({'account': id} if id and what in ('tasks', 'opportunities') else {}), **({'search': query} if query else {})}
    rows = source.get('/' + what, params)
    if not isinstance(rows, list):
        raise SourceError('salesflare_invalid_list')
    return {'found': [slim(r) for r in rows[:ROWS]], **({'more': f'Ask again with offset {offset + ROWS}.'} if len(rows) >= ROWS else {})}


def _crm_words(row):
    """A feed row's subject, words and sender: a mail has them one level down (salesflare.salesflare_email_event)."""
    mail = row['email'] if isinstance(row.get('email'), dict) else {}
    parts = mail.get('body') if isinstance(mail.get('body'), list) else [mail.get('body')]
    body = '\n'.join(plain_html(str(p.get('content') or '') if isinstance(p, dict) else str(p or '')) for p in parts)
    sender = (mail.get('addresses') or {}).get('from') if isinstance(mail.get('addresses'), dict) else row.get('from')
    sender = ' '.join(str(s.get('email') or '') if isinstance(s, dict) else str(s or '') for s in (sender if isinstance(sender, list) else [sender]))
    words = '\n'.join(plain_html(str(row.get(k) or '')) for k in ('body', 'notes', 'description'))
    return mail.get('subject') or row.get('subject') or row.get('title'), body + '\n' + words, sender


def _left_out(config, account, title, body, sender):
    """What the owner keeps out of this connection (its `exclude` rules, and the subjects no mail comes in with) stays out here too."""
    event = {'title': str(title or ''), 'body': str(body or ''), 'metadata': {'from': str(sender or '')}}
    return exclusions.excluded_by_rules(account.get('exclude'), event) or exclusions.email_subject_excluded(config, event['title'])


_NOISE = re.compile(r'(?:^|_)(?:picture|avatar|image|icon|colou?r|permissions?|password|token|hash)(?:$|_)|Picture', re.I)


def slim(value, most=ROWS, deep=0):
    """An answer without what is empty, what is only for a screen, and the long tails."""
    if isinstance(value, dict):
        kept = {str(k)[:80]: slim(v, most, deep + 1) for k, v in value.items() if deep < 5 and not _NOISE.search(str(k))}
        return {k: v for k, v in kept.items() if v not in (None, '', [], {})}
    if isinstance(value, list):
        return [slim(v, most, deep + 1) for v in value[:most]] + ([f'and {len(value) - most} more'] if len(value) > most else [])
    if isinstance(value, str):
        text = plain_html(value) if '<' in value and '>' in value else value
        return text if len(text) <= TEXT else text[:TEXT] + '…'
    return value
