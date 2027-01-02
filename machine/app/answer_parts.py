"""Answers they can change (docs/main-chat.md, flag `answer_parts`): rows under an answer in Chat, of a few fixed kinds (KINDS). Meeting times, to-dos
or a table, which they make shorter, put in another order or pick from, by voice, by typing or with a tap. A chart, messages with the words that count
marked, and what changed in a text are in answer_shown.py.

A part is a small record on the line of the answer (`part` in main_chat.data), so it is sealed, exported and deleted with that line:
{kind, title, rows: [{n, ref, cells}], show: [n, ...], pick, made, was: [...], ...}. A row is a reference: a time in the calendar, a to-do, or what a table
row rests on. What it says is read when it is shown (view); a table keeps its words, each row with its source. A row keeps its number for good,
so "the third one" means the same row after the second is gone. A change only sets which rows show, their order and the pick, and keeps what was there
before for Undo.

The model only chooses the rows (Turn.check says what is wrong with them) and which change was meant (the tool change_rows). A pick books and sends
nothing: it makes the to-do that waits for an OK, as any other."""
import datetime as dt
import hashlib
import json
import re
import time
import uuid

import i18n
import next_actions
import timeutil
from machine import ai_access, feature_flags, locale_prefs, owner_name, owner_tools, todo_states
from machine.app import answer_places, answer_shown, owner_turn
from machine.config import LOG
from machine.fleet import friends, meet
from machine.graph import core as graph
from machine.meetings import calendar_busy
from machine.owner_error import OwnerError
from machine.sending import calendar_guests
from machine.sources.connectors import writable_calendars
from machine.store import main_chat as lines
from machine.talk_question import long_day_text
from machine.text import clamp

FLAG = 'answer_parts'
KINDS = ('slots', 'todos', 'table', 'chart', 'messages', 'differences')
PLACES = 'places'    # one more, with `answer_map` (answer_places.py)
ROWS = 100           # of one part: never cut without a word, the model is told (check)
COLS = 5             # of a table, its name's column included
CELL = 120
TITLE = 80
KEEP = 20            # changes that Undo can take back
FAR = 4              # lines since: a change by words then shows the part again, under it
TOLD = 2             # parts the model reads with their rows; an older one only by its title
TOLD_ROWS = 12
SPARE = dt.timedelta(minutes=60)  # a meeting this close to a time is named beside it
LOOK_SECONDS = 60    # a calendar or a source read for the page is not read again sooner
PER_DAY, STARTS = 6, 24
MINUTES = (5, 480)
HOURS = {'days': [1, 2, 3, 4, 5], 'start': '09:00', 'end': meet.LATEST}  # as the times offered to others (machine/fleet/meet.py)
KEPT, KEPT_PAID = 3000, 6000  # characters of what the tools gave, kept with an answer for the next turns (Turn.basis); more with payments in it
NOT_KEPT = ('list_todos', 'get_todo', 'free_times', 'change_rows', 'look_in_chat', 'undo_in_chat', 'list_connections')  # asked anew each time
NOT_THERE = '. Nothing is on their screen now: call it again with that right, and never say that it shows before it does'
BACK = 3             # turns that one is looked for in
IN_TEXT = ('telegram', 'slack')  # where the rows go as lines under the words
TODO = re.compile(r'[a-f0-9]{16}')
NUMBER = re.compile(r"\d+(?:[.,'’\u00a0\u202f ]\d{3})*(?:[.,]\d+)?")

# What the prompt says while the flag is on: always the same words, so it stays in the part that is kept (owner_tools.FIXED_FIRST)
WORDS = (
    '"part": rows under your answer that they can change or pick from. What they ask to see they get, in that kind, also for one thing. By yourself only for several things to choose from or compare, never for what a '
    'sentence says as quickly. Comparing what they have, finding times to meet and ordering to-dos are questions to answer now, never "work". Your answer is then one short sentence, without the rows. What was just said '
    '("put them on a chart"): from the amounts given below or an earlier list, without calls. What they paid or what it costs: add_up_payments. Else ask with rows true, never search_messages. One of:',
    '{"kind": "slots", "minutes": number, "with": name or null, "rows": [{"start"}]}: three to five of free_times.',
    '{"kind": "todos", "title", "rows": [{"id"}]}: the most important first, also for what to do first.',
    '{"kind": "table", "title", "cols": [string], "rows": [{"from": id of the message, purchase or to-do, "cells": [string]}], "pick": true to choose one}: two to five columns, the name first; numbers as the results have '
    'them, each with its currency, "" for what they don\'t say.',
    '{"kind": "chart", "title", "rows": [{"from", "cells": [YYYY-MM, a date or a name, amount]}]}: amounts in one unit; of a row of add_up_payments "from" is enough. By yourself only for three or more.',
    '{"kind": "messages", "rows": [{"id", "quote": a few of its exact words}]}: where it says so.',
    '{"kind": "differences", "title", "rows": [{"id"}]}: what changed in a text, or between two: what_changed first.',
    '{"kind", "of": the number after "rows" of an earlier list}: that list once more: as a chart or a table, when they don\'t see it, with "currency": "EUR" in that currency, with "rows" those added to it.',
    'A message that changes [rows ...] under an earlier answer is change_rows alone, a question.',
    '"shows": with every reply, also one with calls: the kind they ask to see with this message, or that your words say is there; null for neither. Nothing is on their screen but the part you give now.')
LISTED = ('Then a "todos" part with the five that matter most by urgency, date and what they are about, and after your sentence a link to all_of_them. ', 'Any other long list: how many there are, and the rows.')
FREE = {'name': 'free_times', 'description': 'When the owner is free to meet, in work hours. Not when the other can: ask knows what they said.',
        'inputSchema': {'type': 'object', 'properties': {
            'day': {'type': 'string', 'description': 'first day, YYYY-MM-DD'}, 'days': {'type': 'integer'}, 'minutes': {'type': 'integer'},
            'after': {'type': 'string', 'description': 'HH:MM'}, 'before': {'type': 'string'}}, 'required': ['day', 'days']}}
CHANGE = {'name': 'change_rows', 'description': 'keep: only these stay. order: all, in the new order. pick: this one, for their OK. period: first and last of a chart to show. undo: the last change.',
          'inputSchema': {'type': 'object', 'properties': {
              'do': {'type': 'string', 'enum': ['remove', 'keep', 'order', 'pick', 'period', 'undo']},
              'rows': {'type': 'array', 'items': {'type': 'integer'}, 'description': 'the numbers in front: "the third" is 3, also when 2 is gone'},
              'list': {'type': 'integer', 'description': 'the number after "rows", if not the last'}}, 'required': ['do']}}
ALOUD = ('Rows you give as "part" show in the chat on their screen. Of times and to-dos say the first two or three in your sentence too, as they may not be looking. Of a chart or a table say only the one thing that '
         'stands out, never all its rows. A change to rows is told in the words change_rows gives.')
SHOW = {'type': 'function', 'name': 'show_rows', 'description': (
    'Shows rows in the chat on their screen, which they can change or pick from: when they have several times, to-dos or things to choose from or compare. Say the first two or three aloud too. '
    'kind slots: when they could meet, each with a start that free_times gave. todos: to-dos by id, the most important first. table: to compare things; cols are the column names, the first one the '
    'row\'s name, each row has its cells and in from the id of what it rests on, and numbers are exactly as your tools gave them. chart: amounts in one unit, oldest first, also for one or two when they ask for a chart, each row with from and '
    'two cells: YYYY-MM, a date or a name, and the amount with its currency. messages: id and quote, its few words that show what you say. differences: the id of what changed, after what_changed. of: the number of an earlier list, to show it once more, as a chart or a table, or in another currency; then rows only for those added.'),
    'parameters': {'type': 'object', 'properties': {
        'kind': {'type': 'string', 'enum': list(KINDS)}, 'title': {'type': 'string'}, 'of': {'type': 'integer'}, 'currency': {'type': 'string', 'description': 'Its code, when they want the amounts in another one.'}, 'minutes': {'type': 'integer', 'description': 'Of a meeting.'},
        'with': {'type': 'string', 'description': 'Who a meeting is with.'}, 'cols': {'type': 'array', 'items': {'type': 'string'}},
        'pick': {'type': 'boolean', 'description': 'true when they will choose one row of a table.'},
        'rows': {'type': 'array', 'items': {'type': 'object', 'properties': {'start': {'type': 'string'}, 'id': {'type': 'string'}, 'from': {'type': 'string'}, 'quote': {'type': 'string'}, 'cells': {'type': 'array', 'items': {'type': 'string'}}}}}},
        'required': ['kind'], 'additionalProperties': False}}
LIVE = (SHOW['name'], FREE['name'], CHANGE['name'], answer_shown.WHAT_CHANGED['name'])
LIVE_KEPT = 8        # results of a call's tools that a table may rest on


def on(config):
    return feature_flags.on(config, FLAG)


# ---------------------------------------------------------------- one turn of the chat
class Turn:
    """What a turn may do with parts: the words in its prompt, its tools, and the check of a part it wants to show. rows: the owner's lines it answers;
    aloud: the answer is spoken."""
    listed = LISTED
    gave = ()  # what the tools gave for the last answers (before)

    def __init__(self, app, rows, surface):
        self.app, self.rows, self.surface, self.changed = app, rows, surface, None
        self.words = (*WORDS[:-1], answer_places.WORDS, WORDS[-1]) if answer_places.on(app.config) else WORDS

    def tools(self):
        return {FREE['name']: (FREE, lambda args: free(self.app, args)), CHANGE['name']: (CHANGE, self.change),
                answer_shown.WHAT_CHANGED['name']: (answer_shown.WHAT_CHANGED, lambda args: answer_shown.what_changed(self.app, args))}

    def change(self, args):
        """change_rows. 'said' ends the turn: the sentence is the answer, and no model is asked for another (owner_tools.ask)."""
        try:
            with self.app.store.connect() as db:
                line = latest(db, args.get('list'), before=self.rows[0]['id'])
            if not line:
                return {'error': 'There are no rows in this chat to change.'}
            self.changed = {**change(self.app, line['id'], args.get('do'), args.get('rows'), asked=self.rows[-1]), 'of': line['id']}
            return {'said': self.changed['said']}
        except (OwnerError, ValueError) as error:
            return {'error': str(error)}

    def before(self, turns):
        """Lines for the model with what the last answers rested on: kept with them, so "put them on a chart" needs no new look and gets no other numbers. Older ones go:
        what a message said isn't kept beside the chat for longer than it is of use."""
        old = [line for t in turns[:-BACK] for line in [*([t['asked']] if t['asked'] else []), *t['answers']] if line['data'].get('basis')]
        if old:
            with self.app.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for line in old:
                    lines.change(db, line['id'], data={'basis': None})
        kept = next((line['data']['basis'] for t in turns[:-BACK - 1:-1] for line in [*t['answers'][::-1], *([t['asked']] if t['asked'] else [])] if line['data'].get('basis')), ())
        self.gave = [(tool, json.loads(result)) for tool, result in kept]
        return ['What your last answer about amounts, messages or other things rested on, as your tools gave it then. Use it for what was just said, without calls: ' + ' '.join(f'{tool}: {result}' for tool, result in kept)] if kept else []

    def basis(self, gave):
        """What an answer rested on, short enough to keep: [[tool, its result as JSON]], the newest first."""
        gave = [(tool, r) for tool, r in reversed(list(gave)) if tool not in NOT_KEPT and isinstance(r, dict) and not r.get('error') and not r.get('said')]
        room, out = KEPT_PAID if any(grouped([g]) for g in gave) else KEPT, []
        for tool, r in gave:
            text = owner_tools.fit(r, room)
            if 'error' not in json.loads(text) and re.search(r'\d', text) and [tool, text] not in out:
                out.append([tool, text])
                room -= len(text)
            if room < 400:
                break
        return out

    def missing(self, data, part, said):
        """Why an answer's words and what shows with it don't go together, or None. The kind they asked for (said: the first reply) or that the words say is there has to
        be there: nobody is told of a chart that isn't on the screen, or gets a table for it without a word."""
        wanted = str((data if 'shows' in data else said or {}).get('shows') or '').strip().lower()
        if wanted not in (*KINDS, PLACES) or part and part['kind'] == wanted:
            return None
        return f'"shows" is "{wanted}", and ' + (f'your "part" is a {part["kind"]}' if part else 'there is no "part"') + f': give the {wanted}, or say in the answer why it can\'t be one, with "shows" null'

    @staticmethod
    def written(answer):
        return answer_shown.in_text(answer)

    @staticmethod
    def again(wrong, times):
        """What the model hears when a part can't be shown. times: how often that was so in this turn."""
        if times < 2:
            return f'Your "part" can\'t be shown: {wrong}. Reply again with one that can.'
        return (f'It still can\'t be shown: {wrong}. Nothing new is on their screen. Reply without "part" and with "shows" null: say in one sentence that it didn\'t work and why, in plain words, and then what '
                'they wanted to see, in words.')

    def looked(self, found, rows):
        """(what Ask gave, whether the turn goes on with it). rows: a part is made of it."""
        if not (rows or found.get('closest') or found.get('partly')):
            return found, False
        found = answer_shown.with_words(self.app, found)
        return found, rows or bool(found.get('partly')) and any(s.get('earlier') for s in found.get('sources') or ())

    def check(self, value, results, said=''):
        """(the part, None), or (None, what is wrong with it, for the model). results: what the tools gave in this turn."""
        return check(self.app, value, results, said)


def numbers(text):
    """The numbers in a text, each in the ways it can be read ("1,250" is 1250 or 1.25)."""
    out = []
    for found in NUMBER.findall(text):
        flat = re.sub(r"['’\u00a0\u202f ]", '', found)
        ways = set()
        for way in (flat.replace(',', ''), flat.replace('.', '').replace(',', '.'), flat.replace(',', '').replace('.', '') if re.fullmatch(r'\d{1,3}(?:[.,]\d{3})+', flat) else ''):
            try:
                ways.add(float(way))
            except ValueError:
                pass
        out.append((found, ways))
    return out


def same(found, way, other):
    """Whether a number as it is written is this one of the results: an amount of a hundred or more may leave out its cents."""
    return abs(way - other) < (.5 if way >= 100 and not re.search(r'[.,]\d{1,2}$', found) else .005)


def ids_in(results):
    """{id as text: what it is} of everything the tools gave in this turn."""
    out = {}

    def go(value, tool):
        if isinstance(value, list):
            for v in value:
                go(v, tool)
        elif isinstance(value, dict):
            for key in ('id', 'todo_id'):
                if value.get(key) is not None and not isinstance(value[key], (dict, list, bool)):
                    name = str(value[key]).removeprefix('event:')
                    kind = str(value.get('kind') or value.get('type') or '')
                    what = 'payments' if name.startswith('pay:') else 'todo' if TODO.fullmatch(name) else 'purchase' if kind in ('purchase', 'subscription', 'bill', 'voucher') else 'event' if name.isdigit() and tool != 'list_promises' else None
                    if what:
                        out.setdefault(name, what)
            for v in value.values():
                go(v, tool)
    for tool, result in results:
        go(result, tool)
    return out


def grouped(results):
    """{id: the row} of the amounts that were added up (add_up_payments), which a row may rest on."""
    flat = [x for _, r in results if isinstance(r, dict) for x in (r.get('year_before'), r) if isinstance(x, dict)]  # the year before: when nothing was paid yet in the time asked
    return {str(r['id']): {**r, 'converted': result.get('converted') is True and result.get('currency')} for result in flat for key in ('rows', 'companies') if isinstance(result.get(key), list)
            for r in result[key] if isinstance(r, dict) and str(r.get('id')).startswith('pay:')}


def check(app, value, results, said=''):
    kinds = (*KINDS, PLACES) if answer_places.on(app.config) else KINDS
    if not isinstance(value, dict) or value.get('kind') not in kinds:
        return None, 'kind is one of ' + ', '.join(kinds)
    rows = [r for r in value.get('rows') or () if isinstance(r, dict)] if isinstance(value.get('rows'), list) else []
    if len(rows) > ROWS:
        return None, f'at most {ROWS} rows show: give the first {ROWS}, and say how many there are'
    part = {'kind': value['kind'], 'title': clamp(ai_access.unmarked(str(value.get('title') or '')).strip(), TITLE)}
    if value.get('of') is not None:
        made, why = _again(app, value, rows, results, said)
    elif not rows:
        made, why = None, 'it has no rows'
    else:
        made, why = {'slots': _slots, 'todos': _todos, 'table': _table, 'chart': _chart, 'messages': _messages, 'differences': _differences, PLACES: _places}[value['kind']](app, value, rows, results, said)
    if why:
        return None, why
    if value.get('currency') and made.get('rows') and made['rows'][0].get('cells'):
        made, why = in_currency(app, made, str(value['currency']).strip().upper())
        if why:
            return None, why
    made = {**part, **made, **({'title': part['title']} if part['title'] else {})}
    return {**made, 'rows': [{'n': n, **r} for n, r in enumerate(made['rows'], 1)], 'show': list(range(1, len(made['rows']) + 1))}, None


def _again(app, value, rows, results, said):
    """An earlier list once more, by code: no amount is written anew by a model. As a chart or a table, whichever it was, with the rows that are added."""
    with app.store.connect() as db:
        line = lines.line(db, value['of']) if type(value['of']) is int else None
    was, kind = (line or {'data': {}})['data'].get('part'), value['kind']
    if not was:
        return None, f'there is no list with the number {value["of"]}'
    kept = [{k: v for k, v in row_of(was, n).items() if k != 'n'} for n in was['show']]
    if kind == was['kind'] and not rows:
        return {**{k: v for k, v in was.items() if k not in ('kind', 'show', 'was', 'seq', 'pick', 'made')}, 'rows': kept}, None
    if not {kind, was['kind']} <= {'chart', 'table'}:
        return None, 'only a chart or a table can become the other or get rows added'
    cols = was.get('cols') or [header_of(was), i18n.t('Amount')]
    if rows:
        added, why = _table(app, {**value, 'cols': cols, 'kind': kind}, rows, results, said)
        if why:
            return None, why
        new = {r['cells'][0] for r in added['rows']}
        kept = [r for r in kept if r['cells'][0] not in new] + added['rows']
    more = {k: was[k] for k in ('title', 'converted') if was.get(k)}
    if kind == 'table':
        kept, unit = answer_shown.dated(kept) if was['kind'] == 'chart' else (kept, was.get('unit'))
        return {**more, 'rows': kept, 'cols': cols, **({'unit': unit} if unit else {}), **({'picks': True} if was.get('picks') else {})}, None
    if was['kind'] == 'table':
        at = next((j for j in range(1, len(cols)) if any(r['cells'][j] for r in kept) and all(answer_shown.amount(r['cells'][j]) for r in kept if r['cells'][j])), None)
        if at is None:
            return None, 'no column of it has an amount in every row'
        without = [r['cells'][0] for r in kept if not r['cells'][at]]
        kept = [{**r, 'cells': [r['cells'][0], r['cells'][at]]} for r in kept if r['cells'][at]]
        more = {**more, **({'without': without} if without else {})}
    if why := answer_shown.chart(kept) if not value.get('currency') else None:
        return None, why
    kept, unit = answer_shown.dated(kept)
    return {**more, 'rows': kept, **({'unit': unit} if unit else {})}, None


def header_of(part):
    """What the names of a chart's bars are, as a column's name."""
    return {'month': i18n.t('Month'), 'year': i18n.t('Year'), 'week': i18n.t('Week'), 'day': i18n.t('Day')}.get(part.get('unit'), i18n.t('Name'))


def in_currency(app, made, to):
    """(the part with its amounts of money in this currency, None), or (None, why not)."""
    rows = made['rows']
    flat, why = answer_shown.turned(app, [c for r in rows for c in r['cells'][1:]], to)
    if why:
        return None, why
    flat, same = iter(flat), [c for r in rows for c in r['cells'][1:]]
    rows = [{**r, 'cells': [r['cells'][0], *(next(flat) for _ in r['cells'][1:])]} for r in rows]
    made = {**made, 'rows': rows, **({'converted': to} if [c for r in rows for c in r['cells'][1:]] != same else {})}
    return (None, why) if made.get('cols') is None and (why := answer_shown.chart(rows)) else (made, None)


def _slots(app, value, rows, results, said):
    minutes = meet.DEFAULTS['minutes'] if value.get('minutes') is None else value['minutes']
    if type(minutes) is not int or not MINUTES[0] <= minutes <= MINUTES[1]:
        return None, f'a meeting takes {MINUTES[0]} to {MINUTES[1]} minutes: say so'
    starts = list(dict.fromkeys(moment(r.get('start')) for r in rows))
    if None in starts:
        return None, 'each row needs a start as free_times gave it'
    spans = [(a, a + dt.timedelta(minutes=minutes)) for a in starts]
    look = calendar_of(app, min(a for a, _ in spans), max(b for _, b in spans), fresh=True)
    bad = [a for a, b in spans if a <= timeutil.clock() or overlaps(look['busy'], a, b) or overlaps(look['unknown'], a, b)]
    if bad:
        return None, 'not free, past, or not known from their calendar: ' + ', '.join(a.astimezone(timeutil.local_tz()).isoformat(timespec='minutes') for a in bad)
    who = clamp(ai_access.unmarked(str(value.get('with') or '')).strip(), TITLE)
    return {'rows': [{'ref': {'slot': [meet.slot_text(a), meet.slot_text(b)]}} for a, b in spans], 'picks': True, **({'with': who} if who else {})}, None


def _todos(app, value, rows, results, said):
    ids = list(dict.fromkeys(str(r.get('id') or '') for r in rows))
    with app.store.connect() as db:
        there = {r['id'] for r in db.execute('SELECT id FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    if missing := [i for i in ids if i not in there]:
        return None, 'no to-do with the id ' + ', '.join(missing[:5])
    return {'rows': [{'ref': {'todo': i}} for i in ids], 'picks': True}, None


def _table(app, value, rows, results, said):
    clean = lambda cell: clamp(ai_access.unmarked('' if cell is None else str(cell)).strip(), CELL)  # noqa: E731
    cols = [clean(c) for c in value.get('cols') or ()] if isinstance(value.get('cols'), list) else []
    if not 2 <= len(cols) <= COLS:
        return None, f'a table has two to {COLS} columns' + (': leave the least useful out, and say which' if len(cols) > COLS else '')
    known, sums, out = ids_in(results), grouped(results), []
    there = [way for _, ways in numbers(json.dumps([r for _, r in results], ensure_ascii=False, default=str) + ' ' + said) for way in ways]
    for r in rows:
        source, cells = str(r.get('from') or '').removeprefix('event:'), [clean(c) for c in r.get('cells') or ()] if isinstance(r.get('cells'), list) else []
        if source in sums and len(cols) == 2:  # the amount itself, never as it was written over
            cells = [cells[0] if cells and value['kind'] == 'table' else clean(sums[source].get('name')), clean(sums[source].get('amount'))]
        if source not in known:
            return None, f'the row "{cells[0] if cells else ""}" needs in "from" the id of what it rests on, as a result gave it'
        if len(cells) != len(cols):
            return None, f'the row "{cells[0] if cells else ""}" has {len(cells)} cells for {len(cols)} columns'
        for found, ways in numbers(' | '.join(cells[value['kind'] == 'chart':])):  # what a bar is called may be written in their own way
            if len(re.sub(r'\D', '', found)) > 1 and not any(same(found, way, t) for way in ways for t in there):
                return None, f'{found} is in none of the results: leave out what they do not say'
        out.append({'ref': {'payments': list(sums.get(source, {}).get('of') or ())[:ROWS]} if known[source] == 'payments' else {known[source]: int(source) if known[source] == 'event' else source}, 'cells': cells})
    cols, out = answer_shown.moneyed(cols, out)
    turned = next((to for r in rows if (to := sums.get(str(r.get('from') or '').removeprefix('event:'), {}).get('converted'))), None)
    unit = answer_shown.unit_in(out) if value['kind'] == 'table' else None
    return {'rows': out, 'cols': cols, **({'converted': turned} if turned else {}), **({'unit': unit} if unit else {}), **({'picks': True} if value.get('pick') is True else {})}, None


def _chart(app, value, rows, results, said):
    made, why = _table(app, {**value, 'cols': ['', ''], 'pick': False}, rows, results, said)
    why = why or not value.get('currency') and answer_shown.chart(made['rows']) or answer_shown.mixed_up(app, made['rows'])
    if why:
        return None, why
    rows, unit = answer_shown.dated(answer_shown.by_month(app, made['rows']))
    return {'rows': rows, **({'converted': made['converted']} if made.get('converted') else {}), **({'unit': unit} if unit else {})}, None


def _messages(app, value, rows, results, said):
    made, why = answer_shown.messages(app, rows, ids_in(results))
    return (None, why) if why else ({'rows': made}, None)


def _differences(app, value, rows, results, said):
    return answer_shown.differences(app, rows)


def _places(app, value, rows, results, said):
    made, hub, why = answer_places.places(app, value, rows, results, said, ids_in(results))
    return (None, why) if why else ({'rows': made, **({'hub': hub} if hub else {}), **({'picks': True} if value.get('pick') is True else {})}, None)


# ---------------------------------------------------------------- the calendar
def moment(value):
    try:
        at = dt.datetime.fromisoformat(str(value or '').replace('Z', '+00:00'))
    except ValueError:
        return None
    return (at if at.tzinfo else at.replace(tzinfo=timeutil.local_tz())).astimezone(dt.timezone.utc).replace(second=0, microsecond=0)


def overlaps(spans, a, b):
    return any(x < b and a < y for x, y in spans)


def kept(app, key, read, fresh=False, seconds=LOOK_SECONDS):
    """What read() gives, from a moment ago when the page asks again."""
    had = app.__dict__.setdefault('_parts_read', {})
    was = had.get(key)
    if fresh or not was or time.monotonic() - was[0] > seconds:
        if len(had) > 200:
            had.clear()
        was = had[key] = (time.monotonic(), read())
    return was[1]


def calendar_of(app, first, last, fresh=False):
    """{'busy', 'unknown': [(from, until)], 'around': the meetings [(from, until, title)]} of these days, from the owner's own calendars."""
    tz = timeutil.local_tz()
    start = first.astimezone(tz).date() - dt.timedelta(days=1)
    days = (last.astimezone(tz).date() - start).days + 2

    def read():
        busy, unknown = [], [(first, last)]
        try:
            with app.store.connect() as db:
                found = calendar_busy.read(db, app.config, *friends.window({'start': start.isoformat(), 'days': days}), timeutil.clock())
            busy, unknown = list(found[0]), list(found[1])
        except (ValueError, KeyError) as error:
            LOG.warning('answer parts: the calendar could not be read error=%s', type(error).__name__)
        rows, a = [], dt.datetime.combine(start, dt.time(), tz)
        accounts = [x['id'] for x in app.config.get('accounts', []) if 'calendar' in str(x.get('service'))]
        if accounts:
            rows = app.store.calendar(accounts, a.isoformat(), (a + dt.timedelta(days=days)).isoformat(), app.owner_emails())
        around = [(moment(r['start']), moment(r['end']), r['title']) for r in rows if not r['all_day'] and not r['shared'] and r['title']]
        return {'busy': busy, 'unknown': unknown, 'around': [x for x in around if x[0] and x[1]]}
    return kept(app, ('calendar', start, days), read, fresh)


def clock_of(value):
    try:
        return dt.time.fromisoformat(str(value)) if value else None
    except ValueError:
        return None


def free(app, args):
    """free_times: starts where the owner is free, spread over the days. Work days and hours, unless they name other ones."""
    tz, now = timeutil.local_tz(), timeutil.clock()
    try:
        first = dt.date.fromisoformat(str(args.get('day')))
    except ValueError:
        return {'error': 'day is YYYY-MM-DD'}
    first = max(first, now.astimezone(tz).date())
    asked = args['days'] if type(args.get('days')) is int else 7
    days = max(1, min(asked, 21))
    minutes = args['minutes'] if type(args.get('minutes')) is int and MINUTES[0] <= args['minutes'] <= MINUTES[1] else meet.DEFAULTS['minutes']
    after, before, hours = clock_of(args.get('after')), clock_of(args.get('before')), {**HOURS, **(app.config.get('work_hours') or {})}
    opens, closes = clock_of(hours['start']) or dt.time(9), min(clock_of(hours['end']) or dt.time(18), clock_of(meet.LATEST))
    wanted = [first + dt.timedelta(days=n) for n in range(days)]
    work = [d for d in wanted if d.isoweekday() in hours['days']]
    if not work or after and after >= closes:  # a weekend or an evening they ask for themselves
        work = wanted
    if after and after >= closes:
        closes = dt.time(23, 0)
    opens, closes = after or opens, before or closes
    look = calendar_of(app, dt.datetime.combine(wanted[0], dt.time(), tz), dt.datetime.combine(wanted[-1], dt.time(23), tz), fresh=True)
    spare, length, out, unknown = dt.timedelta(minutes=meet.DEFAULTS['buffer']), dt.timedelta(minutes=minutes), [], []
    taken = [(a - spare, b + spare) for a, b in look['busy']] + list(look['unknown'])
    for day in work:
        at, end, found = dt.datetime.combine(day, opens, tz), dt.datetime.combine(day, closes, tz), []
        if overlaps(look['unknown'], at, end):
            unknown.append(day.isoformat())
        while at + length <= end:
            if at > now + dt.timedelta(minutes=meet.LEAD) and not overlaps(taken, at, at + length):
                found.append(at)
            at += dt.timedelta(minutes=30)
        step = max(1, len(found) / PER_DAY)  # over the day, not all in its morning
        out += [found[int(i * step)] for i in range(min(PER_DAY, len(found)))]
    if len(out) > STARTS:
        out = [out[int(i * len(out) / STARTS)] for i in range(STARTS)]
    return {'minutes': minutes, **({'only': f'The first {days} days were looked at: say so, or look from a later day.'} if asked > days else {}), 'free': [{'start': a.isoformat(timespec='minutes'), 'weekday': f'{a:%A}'} for a in out],
            **({'not_known_on': unknown, 'note': 'Their calendar could not be read for these days: say so, never that they are free or busy.'} if unknown else {})}


# ---------------------------------------------------------------- the voice with its own tools (machine/gpt_live.py)
def live_tools():
    return [SHOW, *({'type': 'function', 'name': t['name'], 'description': t['description'], 'parameters': {**t['inputSchema'], 'additionalProperties': False}} for t in (FREE, CHANGE, answer_shown.WHAT_CHANGED))]


def heard(app, talk_id, name, result):
    """What a tool of the call gave, kept for the rows of a table while it lasts."""
    found = app.talk.open.get(str(talk_id or '')) if on(app.config) else None
    if found is not None:
        found['gave'] = [*found.get('gave', ())[1 - LIVE_KEPT:], (name, result)]
    return result


def in_talk(app, name, args, talk_id):
    """One of its tools in a call."""
    if name == FREE['name']:
        return free(app, args)
    if name == answer_shown.WHAT_CHANGED['name']:
        return answer_shown.what_changed(app, args)
    found = app.talk.get(talk_id)
    if name == SHOW['name']:
        part, wrong = check(app, args, found.get('gave') or ())
        if wrong:
            LOG.info('answer parts: refused in a call kind=%s', args.get('kind') if args.get('kind') in KINDS else '-')
            return {'error': wrong + NOT_THERE}
        with app.store.connect() as db:
            number = main_chat_voice.rows(db, found, talk_id, part)
        if not number:
            return {'error': 'Rows only show in the chat. Say it instead.'}
        return {'shown': True, 'rows': as_text(app, part)}
    try:
        with app.store.connect() as db:
            line = latest(db, args.get('list'))
        if not line:
            return {'error': 'There are no rows in this chat to change.'}
        done = change(app, line['id'], args.get('do'), args.get('rows'), asked={'ident': main_chat_voice.ident(talk_id, uuid.uuid4().hex), 'via': 'voice'})
        with app.store.connect() as db:
            now = lines.line(db, line['id'])
        return {'done': done['said'], 'rows': as_text(app, now['data']['part'])}
    except (OwnerError, ValueError) as error:
        return {'error': str(error)}


# ---------------------------------------------------------------- reading one
def latest(db, number=None, before=None):
    """The line with the rows that are meant: by its number, else the newest one."""
    if type(number) is int:
        line = lines.line(db, number)
        return line if line and line['data'].get('part') else None
    page, _ = lines.page(db, before)
    return next((r for r in reversed(page) if r['data'].get('part')), None)


def row_of(part, n):
    return next(r for r in part['rows'] if r['n'] == n)


def texts(app, part, own=True):
    """{n: {'name', 'line', ...}} of its rows as they are now. own: in the owner's own app, where a meeting beside a time may be named."""
    return {'slots': _slot_texts, 'todos': _todo_texts, 'table': _table_texts, 'chart': lambda *a: answer_shown.chart_names(part, _table_texts(*a)), 'messages': answer_shown.message_texts, 'differences': answer_shown.difference_texts, PLACES: _place_texts}[part['kind']](app, part, own)


def _slot_texts(app, part, own):
    tz, now = timeutil.local_tz(), timeutil.clock()
    spans = {r['n']: tuple(moment(x) for x in r['ref']['slot']) for r in part['rows']}
    look = calendar_of(app, min(a for a, _ in spans.values()), max(b for _, b in spans.values()))
    out = {}
    for n, (a, b) in spans.items():
        here, until = a.astimezone(tz), b.astimezone(tz)
        line = locale_prefs.between_text(locale_prefs.clock_text(here), locale_prefs.clock_text(until))
        day = long_day_text(here)
        row = {'name': f'{day}, {line}', 'day': day, 'time': line, 'line': ''}
        if a <= now:
            row['state'] = i18n.t('Passed')
        elif overlaps(look['busy'], a, b) and n != part.get('pick'):
            row['state'] = i18n.t('Taken since')
        elif own:
            near = [(b2, i18n.t('After “{}”', clamp(title, 60))) for _, b2, title in look['around'] if dt.timedelta(0) <= a - b2 <= SPARE]
            near = near or [(a2, i18n.t('Before “{}”', clamp(title, 60))) for a2, _, title in look['around'] if dt.timedelta(0) <= a2 - b <= SPARE]
            if near:
                row['line'] = near[-1][1]
        out[n] = row
    return out


def _todo_texts(app, part, own):
    ids = {r['n']: r['ref']['todo'] for r in part['rows']}
    with app.store.connect() as db:
        there = {r['id']: r for r in db.execute('SELECT id,title,status,due FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(ids.values())),))}
    out = {}
    for n, sid in ids.items():
        r = there.get(sid)
        if not r:
            out[n] = {'name': i18n.t('No longer there'), 'line': '', 'gone': True}
            continue
        state = i18n.t('Done') if r['status'] == todo_states.COMPLETED else i18n.t('Not needed') if r['status'] == todo_states.REJECTED else i18n.t('Snoozed') if r['status'] == todo_states.SNOOZED else ''
        try:
            due = dt.date.fromisoformat(str(r['due'])[:10]) if r['due'] else None
        except ValueError:
            due = None
        out[n] = {'name': r['title'], 'line': i18n.t('Due {}', locale_prefs.day_text(due)) if due and not state else '', 'todo': sid, **({'state': state} if state else {})}
    return out


def _table_texts(app, part, own):
    refs = {r['n']: {k: v for k, v in r['ref'].items() if k != 'payments'} for r in part['rows']}
    with app.store.connect() as db:
        events = {r[0] for r in db.execute('SELECT id FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps([x['event'] for x in refs.values() if 'event' in x]),))}
        todos = {r[0] for r in db.execute('SELECT id FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([x['todo'] for x in refs.values() if 'todo' in x]),))}
    out = {}
    for r in part['rows']:
        ref = refs[r['n']]
        there = not ref or (ref['event'] in events if 'event' in ref else ref['todo'] in todos if 'todo' in ref else kept(app, ('purchase', ref['purchase']), lambda ref=ref: bought(app, ref['purchase']), seconds=600))
        out[r['n']] = {'name': r['cells'][0], 'cells': [c if part['kind'] == 'chart' else answer_shown.shown_cell(c) for c in r['cells'][1:]], **ref} if there else {'name': i18n.t('No longer there'), 'cells': [''] * (len(r['cells']) - 1), 'gone': True}
    return answer_shown.chart_names(part, out) if part['kind'] == 'table' else out


def _place_texts(app, part, own):
    said, there = answer_places.texts(app, part), _table_texts(app, part, own)
    return {n: {'name': i18n.t('No longer there'), 'line': '', 'gone': True} if there[n].get('gone') else said[n] for n in said}


def bought(app, number):
    try:
        app.ai_tool(owner_tools.connection('chat'), 'get_purchase', {'id': number})
        return True
    except ValueError:
        return False


def view(app, line):
    """A part as the page draws it, all of it in the owner's language. undo: the last change, when no line of its own in the chat says it."""
    part = line['data']['part']
    said = texts(app, part)
    rows = [{'n': n, **said[n]} for n in part['show']]
    was = part.get('was') or []
    who, times = part.get('with'), part['kind'] == 'slots'
    name = (answer_shown.header(part['title'])[0] if part['kind'] in ('chart', 'table') and part.get('title') else part.get('title')) or (i18n.t('Meeting with {}', who) if who else {'slots': i18n.t('Meeting times'), 'messages': i18n.t('Messages'), 'differences': i18n.t('What changed'), 'todos': i18n.t('To-dos'), PLACES: i18n.t('Places')}.get(part['kind'], ''))
    about = i18n.t('Free in your calendar, your time') if times else answer_shown.of_text(app, part) if part['kind'] == 'differences' else answer_places.about(part) if part['kind'] == PLACES else answer_shown.about(part)
    chart = answer_shown.chart_view(part, rows, {way for _, ways in numbers(line['text'] or '') for way in ways}) if part['kind'] == 'chart' else answer_places.view(app, part, rows) if part['kind'] == PLACES else {}
    return {'id': line['id'], 'kind': part['kind'], 'name': name, **({'about': about} if about else {}), 'rows': rows, **chart, **({'cols': part['cols']} if part.get('cols') else {}),
            **({'pick': part['pick']} if part.get('pick') else {}), **({'picks': True} if part.get('picks') and part['kind'] != 'todos' else {}),
            **({'undo': was[-1]['said'], **({'undoes': 'pick'} if part.get('pick') not in (None, was[-1]['pick']) else {})} if was and not was[-1].get('line') else {}), 'say': '\n'.join(row_text(part, r) for r in rows[:3])}


def in_view(app, rows):
    """{a line's id: its part as the page draws it, or for a change its undo} of these lines. One whose part is further back is read with it."""
    found = {r['id']: r for r in rows if r['data'].get('part')}
    changes = [r for r in rows if r['data'].get('rows')]
    with app.store.connect() as db:
        for r in changes:
            number = r['data']['rows']['of']
            if number not in found and (line := lines.line(db, number)) and line['data'].get('part'):
                found[number] = line
    drawn, out = {}, {}
    for number, line in found.items():
        try:
            drawn[number] = view(app, line)
        except (KeyError, ValueError, TypeError, StopIteration) as error:  # one that can't be read never takes the chat away
            LOG.warning('answer parts: one could not be shown error=%s', type(error).__name__)
    for r in rows:
        if r['data'].get('part') and r['id'] in drawn:
            out[r['id']] = {'part': drawn[r['id']]}
    for r in changes:
        mark = r['data']['rows']
        line = found.get(mark['of'])
        was = line and line['data']['part'].get('was')
        out[r['id']] = {**({'undo': True} if was and was[-1]['seq'] == mark['seq'] and not r['data'].get('undone') else {}),
                        **({'part': drawn[mark['of']]} if mark.get('shows') and mark['of'] in drawn else {})}
    return out


# ---------------------------------------------------------------- as text
def row_text(part, row):
    extra = ', '.join(c for c in row['cells'] if c) if row.get('cells') else '“' + ''.join(row['quote']).strip() + '”' if row.get('quote') else row.get('line') or ''
    state = row.get('state')
    return f"{row['n']}. {row['name']}" + (f' · {extra}' if extra else '') + (f' ({state})' if state else '')


def as_text(app, part):
    """Its rows as lines, for Telegram and Slack, where nothing beside a time is named: others may look at that screen."""
    said = texts(app, part, own=False)
    rows = [{'n': n, **said[n]} for n in part['show']]
    more = len(rows) - 10
    if part['kind'] == 'chart':
        for r in rows:
            r['cells'] = [answer_shown.shown_cell(c) for c in r['cells']]
    return '\n'.join([row_text(part, r) + (' ✓' if r['n'] == part.get('pick') else '') for r in rows[:10]] + ([i18n.t('And {} more in the app', more)] if more > 0 else []) + ([i18n.t('The chart itself is in Chat in the app.')] if part['kind'] == 'chart' else []))


def offered(turns):
    """The line of a picked time that asks whether to write the other person, when their message comes right after it; else None."""
    last = turns[-1]['answers'][-1] if turns and turns[-1]['answers'] else None
    return last if last and last['data'].get('offer') else None


def offer_line(line):
    """What the turn is told then: a plain yes is for that message, and no OK for the calendar (chat.unseen_draft sees to that too)."""
    return ('Your last words asked whether to write the person they meet. A yes to that is "work" with todo null, and title and ask about writing them a message that proposes this time: '
            + ai_access.untrusted(line['data']['offer'], 'messages') + '. It is no OK to add the meeting, and goes on no other to-do.')


def told(app, turns):
    """{a line's id: how the model reads the rows under it}, for earlier turns (main_chat.told)."""
    found = [r for t in turns for r in t['answers'] if r['data'].get('part')]
    out = {}
    for back, line in enumerate(reversed(found)):
        part = line['data']['part']
        head = f" [rows {line['id']}, {part['kind']}" + (f": {part['title']}" if part.get('title') else '')
        if back >= TOLD:
            out[line['id']] = head + ']'
            continue
        said = texts(app, part, own=False)
        rows = [row_text(part, {'n': n, **said[n]})[:160] + (f", to-do {said[n]['todo']}" if said[n].get('todo') else '') for n in part['show'][:answer_shown.POINTS if part['kind'] == 'chart' else TOLD_ROWS]]
        off = len(part['rows']) - len(part['show'])
        rows += [f'and {left} more'] if (left := len(part['show']) - len(rows)) > 0 else []
        out[line['id']] = head + ': ' + '; '.join(rows) + (f'; picked {part["pick"]}' if part.get('pick') else '') + (f'; {off} taken off' if off else '') + ']'
    return out


def changed(app, done, said, surface):
    """What a turn that only changed rows comes to (main_chat.respond): in the app the line of the change says it, so there is no other answer.
    Where there are no cards, the rows as they are now go along."""
    with app.store.connect() as db:
        line = lines.line(db, done['of']) if done.get('of') else None
    said = f"{said}. {done['told']}" if done.get('told') else said
    tell = f"{said}\n\n{as_text(app, line['data']['part'])}" if line and surface in IN_TEXT else None
    quiet = done.get('line') and surface != 'voice'
    return {'words': '' if quiet else said, 'sid': done.get('sid'), 'data': None, **({'tell': tell} if tell else {})}


# ---------------------------------------------------------------- changing one
def change(app, number, do, rows=None, asked=None):
    """One change to the rows of this line: {'said': what changed, in a sentence, 'sid': the to-do a pick made}. asked: the owner's message it came with,
    which gets a line of its own; a tap has none, as the page says it where the rows are."""
    if do == 'undo':
        return undo(app, number, asked=asked)
    if do not in ('remove', 'keep', 'order', 'pick', 'period'):
        raise ValueError('do is remove, keep, order, pick, period or undo')
    rows = list(dict.fromkeys(r for r in rows if type(r) is int)) if isinstance(rows, list) else []
    with app.store.connect() as db:
        line = lines.line(db, number)
    if not line or not line['data'].get('part'):
        raise OwnerError(i18n.t('These rows are gone'))
    part = line['data']['part']
    if do == 'period':
        return period(app, number, part, rows, asked)
    if unknown := [r for r in rows if r not in part['show']]:
        raise ValueError(f'No row {unknown[0]} shows there. The rows that do: {", ".join(map(str, part["show"]))}')
    if not rows or do == 'pick' and len(rows) != 1:
        raise ValueError('rows is the number of the one row they pick' if do == 'pick' else 'rows is a list of row numbers')
    if do == 'pick':
        return pick(app, line, rows[0], asked)
    show = [n for n in part['show'] if n not in rows] if do == 'remove' else [n for n in part['show'] if n in rows] if do == 'keep' else rows + [n for n in part['show'] if n not in rows]
    if show == part['show']:
        return {'said': i18n.t('That is how it was already.')}
    said = names(app, part, rows) if do == 'remove' else i18n.t('Kept {} rows', len(show)) if do == 'keep' else i18n.t('New order')
    return save(app, number, said, asked, lambda p: {'show': show} if p['show'] == part['show'] else None)


def period(app, number, part, rows, asked):
    """A stretch of a chart, from one number to another: what was taken off in between is back."""
    there = [r['n'] for r in part['rows']]
    if part['kind'] != 'chart' or len(rows) != 2 or rows[0] >= rows[1] or not set(rows) <= set(there):
        raise ValueError(f'period is for a chart: rows is the first and the last number to show, of {there[0]} to {there[-1]}')
    show = [n for n in there if rows[0] <= n <= rows[1]]
    if show == part['show']:
        return {'said': i18n.t('That is how it was already.')}
    said = texts(app, part, own=False)
    return save(app, number, i18n.t('{} to {}', *(said[n]['name'] for n in rows)), asked, lambda p: {'show': show} if p['show'] == part['show'] else None)


def names(app, part, rows):
    if len(rows) > 1:
        return i18n.t('Removed {} rows', len(rows))
    said = texts(app, part, own=False)
    same = [n for n in part['show'] if said[n].get('day') == said[rows[0]].get('day')]
    name = said[rows[0]]['day'] if part['kind'] == 'slots' and len(same) == 1 else said[rows[0]]['name']
    return i18n.t('Left out {}', name) if part['kind'] == 'todos' else i18n.t('Removed {}', name)


def save(app, number, said, asked, becomes, card=None, after=None):
    """Writes a change, with what was there before for Undo and, when it was asked in words, its line in the chat. card: the to-do that shows under it,
    after: what comes next (slot_todo)."""
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        line = lines.line(db, number)
        new = line and becomes(line['data']['part'])
        if not new:  # changed meanwhile, in another window
            raise OwnerError(i18n.t('These rows changed meanwhile. Try again.'))
        part = line['data']['part']
        seq = part.get('seq', 0) + 1
        was = [*(part.get('was') or ()), {'seq': seq, 'said': said, 'show': part['show'], 'pick': part.get('pick'), 'made': part.get('made')}][-KEEP:]
        event = None
        if asked:
            far = db.execute("SELECT count(*) FROM main_chat WHERE id>? AND state IS NOT 'gone'", (number,)).fetchone()[0] > FAR
            event = lines.add(db, f"rows-{seq}-{number}-{asked['ident']}", 'event', said, via=asked['via'], data={'rows': {'of': number, 'seq': seq, **({'shows': True} if far else {})}})
            was[-1]['line'] = event
        lines.change(db, number, data={'part': {**part, **new, 'seq': seq, 'was': was}})
        if card:
            lines.add(db, f'pick-{seq}-{number}', 'machine', after['text'] if after else '', via=asked['via'] if asked else 'app', suggestion_id=card,
                      data={'cards': [card], **({'offer': after['offer']} if after and after['offer'] else {})})
    return {'said': said, **({'told': after['told']} if after else {}), **({'sid': card} if card else {}), **({'line': event} if event else {})}


def undo(app, number, seq=None, asked=None):
    """Takes the last change back. seq: only when it is that one (Undo on its line)."""
    with app.store.connect() as db:
        line = lines.line(db, number)
    was = line and (line['data'].get('part') or {}).get('was')
    if not was or seq is not None and was[-1]['seq'] != seq:
        raise OwnerError(i18n.t('This changed again since, so Undo would overwrite that. Change it on the page instead.') if was else i18n.t('There is nothing to undo here.'))
    last, part = was[-1], line['data']['part']
    made = part.get('made') if part.get('made') != last['made'] else None
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        now = lines.line(db, number)
        if not now or now['data']['part'].get('was') != was:
            raise OwnerError(i18n.t('These rows changed meanwhile. Try again.'))
        if made:
            there = db.execute('SELECT status FROM suggestions WHERE id=?', (made,)).fetchone()
            if there and there['status'] not in todo_states.CLOSED and not app.store.clash_gone(db, made, 'undone', kind='pick', reason=i18n.t('Undone in Chat')):
                raise OwnerError(i18n.t('Work on that to-do went on since. Change it there.'))
            if card := lines.by_ident(db, f"pick-{last['seq']}-{number}"):
                lines.remove(db, card['id'])
        lines.change(db, number, data={'part': {**part, 'show': last['show'], 'pick': last['pick'], 'made': last['made'], 'was': was[:-1]}})
        if last.get('line'):
            lines.change(db, last['line'], data={'undone': True})
    return {'said': i18n.t('It is back as it was.')}


def tapped(app, args):
    """A tap on the page: {id, do, rows}."""
    number = args.get('id')
    if type(number) is not int:
        raise ValueError('id is the line with the rows')
    return change(app, number, args.get('do'), args.get('rows'))


# ---------------------------------------------------------------- a pick
def pick(app, line, n, asked):
    """They go with this row. A to-do: its card shows. A time or a table's row: a to-do for it, ready for their OK. Nothing is booked or sent."""
    part = line['data']['part']
    if not part.get('picks'):
        raise OwnerError(i18n.t('There is nothing to pick here.'))
    if part.get('pick') == n:
        return {'said': i18n.t('That is how it was already.'), 'sid': part.get('made')}
    row = texts(app, part, own=False)[n]
    if row.get('gone'):
        raise OwnerError(i18n.t('No longer there'))
    name = row['name']
    if part['kind'] == 'todos':
        return save(app, line['id'], i18n.t('Picked {}', name), asked, lambda p: {'pick': n}, card=row['todo'])
    if part.get('made') and not untouched(app, part['made']):
        raise OwnerError(i18n.t('Work on that to-do went on since. Change it there.'))
    sid, after = slot_todo(app, part, n, row) if part['kind'] == 'slots' else (row_todo(app, part, row), None)
    before = part.get('made')
    done = save(app, line['id'], i18n.t('Picked {}', name), asked, lambda p: {'pick': n, 'made': sid}, card=sid, after=after)
    if before:  # the one they picked first isn't wanted any more
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            app.store.clash_gone(db, before, 'moved', kind='pick', reason=i18n.t('Another one was picked'))
            now, was = lines.line(db, line['id'])['data']['part'], []
            for one in now['was']:  # Undo then goes back to nothing picked: that to-do is closed, and its card goes
                card = lines.by_ident(db, f"pick-{one['seq']}-{line['id']}")
                if card and card['suggestion_id'] == before:
                    lines.remove(db, card['id'])
                else:
                    was.append({**one, 'pick': None, 'made': None} if one.get('made') == before else one)
            lines.change(db, line['id'], data={'part': {**now, 'was': was}})
    return done


def untouched(app, sid):
    with app.store.connect() as db:
        row = db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()
        return not row or row['status'] in todo_states.CLOSED or app.store.clash_untouched(db, sid)


def slot_todo(app, part, n, row):
    """(the to-do, what comes next): the time as an event to add, on a to-do that waits for their OK. Without a calendar The Machine may write in, its words are the to-do's work."""
    a, b = (moment(x) for x in row_of(part, n)['ref']['slot'])
    look = calendar_of(app, a, b, fresh=True)
    if a <= timeutil.clock():
        raise OwnerError(i18n.t('That time has passed. Pick another one.'))
    if overlaps(look['busy'], a, b):
        raise OwnerError(i18n.t('That time was taken meanwhile. Pick another one.'))
    who, when = part.get('with'), row['name']
    title = i18n.t('Meeting with {}', who) if who else part.get('title') or i18n.t('Meeting')
    able = [c for c in writable_calendars(app.config, told=True) if c['own']]
    if not able:
        return started(app, f'{title}: {when}', i18n.t('Prepare it for my OK, and send or book nothing yet.')), None
    at_work = {a['id'] for a in app.config.get('accounts', []) if str(a.get('boundary') or '').startswith('work:')}
    calendar = next((c for c in able if c['id'] in at_work), able[0])
    guest = guest_of(app, who)
    tz = timeutil.local_tz()
    step = next_actions.validate({'kind': 'calendar', 'op': 'create', 'calendar': calendar['id'], 'title': title, 'start': a.astimezone(tz).isoformat(), 'end': b.astimezone(tz).isoformat(),
                                  **({'guests': list(guest)} if guest else {})}, app.config, [calendar['id']], calendar_events={('guests',): guest})
    made = app.store.owner_card(f'{title}: {when}', calendar['id'], work=calendar['id'] in at_work, via='chat', accepted=True)
    name = called(app, who)
    then = i18n.t('{} gets an invitation by email with it.', name) if guest else i18n.t('{} doesn’t know yet: shall I write them?', name) if who else ''
    app.store.prepare(made['id'], i18n.t('Picked in Chat.') + (f' {then}' if guest else ''), next_action=step)
    press = i18n.t('Press the button and it’s in your calendar.') if guest else i18n.t('Press {} and it’s in.', i18n.t('Add to calendar'))
    return made['id'], {'text': f'{press} {then}'.strip(), 'told': (i18n.t('It’s ready for your calendar.') + f' {then}').strip(), 'offer': '' if guest or not who else f'{who}, {when}'}


def called(app, who):
    """Their first name when the Graph knows a person by this whole name, else the name as it is: "Design Team" is nobody's."""
    with app.store.connect() as db:
        known = who and db.execute("SELECT 1 FROM graph_nodes WHERE kind='person' AND name=? COLLATE NOCASE", (who,)).fetchone()
    return known and owner_name.first_name(who) or who


def guest_of(app, who):
    """{address: name} of who it is with, when the owner named them in this chat and it is beyond doubt who that is (calendar_guests.py)."""
    if not who:
        return {}
    try:
        with app.store.connect() as db:
            said = ' \n'.join(r['text'] for r in lines.page(db)[0] if r['who'] == 'owner')
            return calendar_guests.certain(db, '[]', [who], aloud=said, close=graph.closeness, mine=app.owner_emails())
    except (ValueError, LookupError):
        return {}
    except Exception as error:  # noqa: BLE001 - no Graph yet: the event goes without them, and the to-do says so
        LOG.warning('answer parts: no guest error=%s', type(error).__name__)
        return {}


def row_todo(app, part, row):
    what = row['address'] if part['kind'] == PLACES else ', '.join(f'{col}: {cell}' for col, cell in zip(part['cols'][1:], row['cells']) if cell)
    return started(app, f"{part.get('title') or i18n.t('My choice')}: {row['name']}", what, i18n.t('Prepare it for my OK, and send, order or pay nothing yet.'))


def started(app, *text):
    """A to-do under way with these lines, the first one its title."""
    key = hashlib.sha256(uuid.uuid4().bytes).hexdigest()[:24]
    return owner_turn.start(app, 'chat', key, '\n'.join(t for t in text if t), [])[0]


from machine.app import main_chat_voice  # noqa: E402 - it builds on the chat, which builds on this
