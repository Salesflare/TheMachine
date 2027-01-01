"""Ask, further (`ask_further`): when an answer says it falls short, the question is looked into with more than one search (machine/search/loop.py), and
the page shows what is sure until then. Nothing to switch on per question: one that a search answers never gets here."""
import datetime as dt
import logging
import time

from machine import feature_flags, message_seal, owner_name
from machine.graph import core as graph
from machine.app import ask_heard
from machine.search import ask as search_ask, changed_accounts, embeddings, languages, loop, looks
from machine.sources.calendar_ahead import is_ahead
from machine.store import row_sides
from timeutil import local_tz, now

LOG = logging.getLogger('assistant')
FLAG = 'ask_further'
APART = ('connections', 'web', 'maybe', 'open')  # answered from their own mailbox search or pages, by asking who someone is, or from all that is open


def on(app):
    """Never for a connected AI yet, whose view of the app holds part of what is here (`sees_part`): the looks read records, promises
    and to-dos by the owner's rules (owner_sees), not by what that connection may see."""
    return feature_flags.on(app.config, FLAG) and not getattr(app, 'sees_part', False)


def all_of_them(plan, listed):
    """A plan that picks every connection there is ("across mail, chat and documents") is about none of them in particular."""
    picked = {p for p in plan.get('connections') or () if isinstance(p, int)}
    return {**plan, 'connections': []} if len(listed) > 1 and picked >= set(range(1, len(listed) + 1)) else plan


def fits(scope):
    return not any((scope or {}).get(k) for k in APART)


def nobody(app, scope, found, area):
    """Whether it asked who someone is ("the Atlas people") and none of those who write could be, but a message has that name: then
    it is looked into after all."""
    if not (found and (scope or {}).get('maybe') and not (found.get('who') or {}).get('may') and fits({**scope, 'maybe': None})):
        return False
    words = embeddings.search_words(scope.get('unknown') or '')
    with app.store.connect() as db:
        match = message_seal.match(db, [w for w in words if not w.islower()] or words, ' OR ')  # the name in it, when it is written as one
        return bool(match and embeddings.fts_ids(db, app.search_ask_accounts(area), '', 1, match=match))


def untried(scope):
    """What the first search left out, whatever its answer says: another with the name, or other days than the ones it was narrowed to."""
    scope = scope or {}
    others = [n for n in scope.get('others') or () if n]
    return ', '.join(others) or ('what they wrote on other days, or others on it' if scope.get('empty') else '')


def came_up_empty(scope):
    """Whether what was asked for by its name has nothing at all, on no day: looking again finds nothing either."""
    scope = scope or {}
    return bool(scope.get('none') and (scope.get('name') or scope.get('unknown')) and not scope.get('start'))


def owner_sees(app, area):
    """What the owner sees in this area (machine/search/looks.py Owner), by the rules its own pages and connected AIs follow."""
    accounts = app.config.get('accounts', [])

    def todo(db, row):
        return area is None or app.ai_sees(db, row, {a['id'] for a in accounts if graph.account_side(a) == area}, area)
    return looks.Owner(app.search_ask_accounts(area), lambda view: area is None or (view.get('side') == area if view['kind'] == 'person' else area == 'work'),
                       lambda row: area is None or row_sides.promise_side(row, accounts) == area, todo, lambda rows: app.search_ask_keep(rows, area))


def answer(app, question, area, run, rows, first='', hint='', before=(), later=lambda wait: (), mine=None, sees=None, stands=False):
    """The answer of the loop as search_ask gives one, {'same': True} when it adds nothing, or None when it couldn't be made."""
    def screen(found):
        held, _ = app.search_ask_accounts_held(found, area, mine)
        return [{**r, **{k: changed_accounts.held_back(r[k], held) for k in ('title', 'body')}} for r in found] if held else found

    def ahead(first, last):
        start, end = (dt.datetime.combine(d, dt.time(), local_tz()) for d in (first, last + dt.timedelta(days=1)))
        found = app.calendar_ahead(start, end, only=(sees or owner_sees(app, area)).accounts)
        return found, app.calendar_past_end(first, (last - first).days + 1, found=found, named=True)

    def heard(since, until, words):
        """What was said between two times of the owner's: (what the lines are, [(row, its line)])."""
        when, accounts = (since.replace(tzinfo=local_tz()), until.replace(tzinfo=local_tz())), set(look.sees.accounts)
        found, calls, left = ask_heard.conversations(app.store, [a for a in app.config.get('accounts', []) if a.get('id') in accounts], lambda rows: screen(look.sees.keep(rows)), when, words,
                                                     now=dt.datetime.fromisoformat(now()))
        lines, out = ask_heard.shown(found, calls, loop.LINES_CHARS - 400, local_tz(), words)
        what = 'Recorded conversations, meetings and calls' if found else 'No recording, meeting notes or transcript'
        return f"{what} {ask_heard.between(when, local_tz())}" + (' (more than fit here)' if left or out else '') + ':', [(ask_heard.row(c), line) for c, line in lines]
    began = time.monotonic()
    look = looks.Looks(app.store, sees or owner_sees(app, area), lambda words, days: app.search_ask_rows(words, area, days, pages=False), screen, ahead, heard)
    got = loop.further(question, run, look, app.search_ask_today(), owner_name.full_name(app.config) or '', first, look.read([r['id'] for r in rows]), before, later,
                       languages.named(languages.of_area(app, (area or 'all', look.sees.accounts, area))), hint, stands)
    LOG.info('ask further looks=%s answered=%s missing=%s left_out=%s seconds=%.1f', len((got or {}).get('steps') or ()), bool((got or {}).get('answer')), bool((got or {}).get('missing')),
             ','.join(why for why, _ in (got or {}).get('left_out') or ()) or '-', time.monotonic() - began)
    if not got or got.get('same'):
        return got
    cited = [look.rows[i] for i in got['from'] if i in look.rows]
    records = [look.records[i] for i in got['from'] if i in look.records]
    return {'answer': got['answer'], 'sources': [{k: s[k] for k in ('id', 'kind', 'title', 'from', 'at')} for s in search_ask.sources(cited, limit=len(cited), mine=mine)],
            **({'memory': [{'type': v['kind'], 'id': v['id'], 'title': v['name'], 'from': '', 'at': ''} for v in records]} if records else {}),
            'links': got['links'], 'looked': got.get('looked', ''), 'read': [('signal', i, 'further', None, 0, False) for i in look.rows if not is_ahead(i)],  # ids only, for what its prompts held
            **({'missing': got['missing']} if got.get('missing') else {})}
