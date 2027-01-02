"""Capture in Chat (docs/main-chat.md, flag `capture`): a line, the one before it and the rows or chart under it, ready for a picture.

This only reads and says which words start hidden (capture_words.py). The picture is drawn on the device (dashboard/main-chat-capture.js): it is
kept, sent and logged nowhere, and neither is that it was asked for.

Not every line can be in one: none of a to-do with a draft, and none a private matter of the owner's went into or is in (machine/learning/private_matters.py). When
that is the line before, the picture goes without it."""
import datetime as dt
import json
import re
import sqlite3

import i18n
import next_actions
from machine import feature_flags, owner_name
from machine.app import answer_parts, capture_words
from machine.app.capture_words import HIDDEN, OTHERS, SHOWN, pieces, whole
from machine.learning import history_notes, private_matters
from machine.owner_error import OwnerError
from machine.store import main_chat as lines
from machine.text import clamp

FLAG = 'capture'
CHARS = 3000      # of one line: more never fits a picture
ROWS = 12         # a picture shows fewer, and the next one comes up when one is taken out
LONG = 220        # a paragraph longer than this is taken out a sentence at a time
AFTER = dt.timedelta(seconds=5)  # a private matter is noted right after the answer that used it
OF_OTHERS = ('messages', 'differences')  # parts whose rows are what somebody else wrote
SENTENCE = re.compile(r'(?<=[.!?…])["”’)]?\s+|(?<=[。!?])')
MARKS = ((re.compile(r'!?\[([^\[\]]{0,300})\]\([^()\s]{0,900}\)'), r'\1'), (re.compile(r'^#{1,6}\s+', re.M), ''), (re.compile(r'(\*\*|__)([^\n]{1,400}?)\1'), r'\2'), (re.compile(r'(?<![\w*])\*([^*\n]{1,400})\*(?![\w*])'), r'\1'),
         (re.compile(r'`([^`\n]{0,400})`'), r'\1'), (re.compile(r'^([ \t]{0,20})[-*][ \t]+', re.M), r'\1• '), (re.compile(r'~~([^~\n]{1,400})~~'), r'\1'))


def on(config):
    return feature_flags.on(config, FLAG)


def look(app, args):
    """main_chat_capture {id}: {'ids', 'lines': [{'who', 'units': [{'p': pieces, 'go': it goes on in the same paragraph}]}], 'part'?, 'cut'?, 'react'?}, or why not, in words."""
    if not on(app.config):
        raise OwnerError('Capture is off on this Machine')
    with app.store.connect() as db:
        line = lines.line(db, args.get('id'))
        if not line or line['who'] not in ('owner', 'machine') or not line['text']:
            raise OwnerError(i18n.t('This message is gone.'))
        around = lines.around(db, line['id'])
        at = next(n for n, r in enumerate(around) if r['id'] == line['id'])
        said = [r for r in around if r['who'] in ('owner', 'machine') and (not r['data'].get('reacted') or r['id'] == line['id'])]
        before = next((r for r in reversed(around[:at]) if r in said and r['text'] and not r['data'].get('sticker')), None)
        below = next((r for r in around[at + 1:at + 2] if r['who'] == 'machine' and not r['text'] and r['data'].get('part')), None)
        names = known(db, app.config)
        private = Private(db, said)
        if has_draft(db, line):
            raise OwnerError(i18n.t('This one can’t be captured: there’s a draft with it.'))
        if private.on(line):
            raise OwnerError(i18n.t('This one can’t be captured: it’s about something private.'))
        if before and (has_draft(db, before) or private.on(before)):
            before = None
    own = [r for r in (before, line) if r]
    holder = line if line['data'].get('part') else below
    part = answer_parts.view(app, holder) if holder and answer_parts.on(app.config) else None
    texts = [plain(r['text'][:2 * CHARS])[:CHARS] for r in own]
    seen = set()
    for _ in range(2):  # a name told apart in one line is hidden in the others too
        drawn = [spans(text, names, r['who'] == 'owner', seen) for r, text in zip(own, texts)]
        table = of_part(part, names, seen) if part else None
        seen = set().union(*(capture_words.hidden_words(p) for p in drawn), capture_words.hidden_words(every(table)) if table else ())
    def within(found):
        """What somebody else wrote comes with its own pieces: once it shows, the names and numbers in it still don't."""
        return [[t, s, [[a, HIDDEN if b else SHOWN] for a, b in pieces(t, names, seen=seen)]] if s == OTHERS else [t, s] for t, s in found]
    if table:
        table['rows'] = [{**r, 'name': within(r['name']), 'line': within(r.get('line', ()))} for r in table['rows']]
    return {'ids': [r['id'] for r in own], 'lines': [{'who': r['who'], 'units': [{**u, 'p': within(u['p'])} for u in units(p)]} for r, p in zip(own, drawn)],
            **({'part': table} if table and table['rows'] else {}),
            **({'cut': True} if any(len(r['text']) > CHARS for r in own) else {}), **({'react': line['data']['react']['emoji']} if line['data'].get('react') else {})}


# ---------------------------------------------------------------- what can't be in one
def has_draft(db, line):
    """Whether it is about a to-do with something written for others on it."""
    about = json.dumps([x for x in (line['suggestion_id'], *line['data'].get('cards', ())) if x])
    for r in db.execute('SELECT next_action FROM suggestions WHERE id IN (SELECT value FROM json_each(?)) AND next_action IS NOT NULL', (about,)):
        try:
            if any(a.get('body') or a.get('message') or a.get('text') for a in next_actions.actions(json.loads(r['next_action'])) if isinstance(a, dict)):
                return True
        except (TypeError, ValueError):
            return True  # not readable: not sure it has none
    return False


class Private:
    """Which of these lines a private matter went into: what was given to the AI for the answer, a talk or a to-do that got one, and the words of what is kept."""

    def __init__(self, db, said):
        self.said = said
        self.talks = self.todos = frozenset()
        self.used, self.kept = [], []
        if not said:
            return
        first, last = said[0]['at'], dt.datetime.fromisoformat(said[-1]['at']) + AFTER
        try:
            given = {r[0][len(private_matters.GIVEN):] for r in db.execute('SELECT key FROM learning_state WHERE key GLOB ?', (private_matters.GIVEN + '*',))}
            self.talks = frozenset(g[5:] for g in given if g.startswith('talk:'))
            self.todos = frozenset(g[5:] for g in given if g.startswith('todo:'))
        except sqlite3.OperationalError:  # no such table: nothing was given
            pass
        try:
            self.used = [dt.datetime.fromisoformat(r[0]) for r in db.execute('SELECT DISTINCT at FROM memory_use WHERE kind=? AND at>=? AND at<=?', (private_matters.KIND, first, last.isoformat()))]
        except sqlite3.OperationalError:
            pass
        self.kept = [words for f in private_matters.current(db) if (words := history_notes._stems(f['text']))]

    def on(self, line):
        if line['suggestion_id'] in self.todos or any(f'talk-{t}-' in line['ident'] for t in self.talks):
            return True
        words = history_notes._stems(line['text'])
        if any(len(words & k) >= max(2, len(k) / 2) for k in self.kept):
            return True
        asked, answered = self.turn(line)
        return any(asked <= at <= answered + AFTER for at in self.used)

    def turn(self, line):
        """From when its question was asked until it was answered."""
        at = self.said.index(line)
        asked = next((r for r in reversed(self.said[:at + 1]) if r['who'] == 'owner'), line)
        answered = next((r for r in self.said[at:] if r['who'] == 'machine'), line)
        return dt.datetime.fromisoformat(asked['at']), dt.datetime.fromisoformat(answered['at'])


# ---------------------------------------------------------------- the words
def known(db, config):
    """Who and what the Graph knows, the closest first, and the owner."""
    try:
        rows = [(r['kind'], r['name']) for r in db.execute("SELECT kind,name FROM graph_nodes ORDER BY strength DESC")]
    except sqlite3.OperationalError:
        rows = []
    return capture_words.Names([owner_name.full_name(config), *(name for kind, name in rows if kind == 'person')], [name for kind, name in rows if kind != 'person'])


def plain(text):
    """Without the marks of Markdown. A link keeps its words."""
    for mark, to in MARKS:
        text = mark.sub(to, text)
    return text.strip()


def spans(text, names, own, seen):
    """The pieces of a line. What it quotes with ">" is somebody else's, and code is hidden whole."""
    out, open_, code = [], [], False

    def flush():
        if open_:
            out.extend(pieces('\n'.join(open_) + '\n', names, own=own, seen=seen))
            open_.clear()
    for row in text.split('\n'):
        fence = row.lstrip().startswith('```')
        if fence or code or row.startswith('>'):
            flush()
            code ^= fence
            if not fence and row.strip('> '):
                out.extend([[row.lstrip('> '), HIDDEN if code else OTHERS], ['\n', SHOWN]])
        else:
            open_.append(row)
    flush()
    return out


def units(found):
    """What can be taken out on its own: a paragraph, and of a long one each sentence."""
    paragraphs = [[]]
    for text, state in found:
        for n, bit in enumerate(text.split('\n')) if state == SHOWN else ((0, text),):
            if n:
                paragraphs.append([])
            if bit:
                paragraphs[-1].append([bit, state])
    out = []
    for p in paragraphs:
        if not ''.join(t for t, _ in p).strip():
            continue
        if sum(len(t) for t, _ in p) <= LONG:
            out.append({'p': p})
            continue
        parts = [[]]
        for text, state in p:
            for n, bit in enumerate(SENTENCE.split(text)) if state == SHOWN else ((0, text),):
                if n:
                    parts.append([])
                if bit:
                    parts[-1].append([bit, state])
        parts = [q for q in parts if q]
        out += [{'p': q, **({'go': True} if n else {})} for n, q in enumerate(parts)]
    return out


def one(found):
    """A name or an amount in a table is hidden as one: which part of it is known says something."""
    return whole(''.join(t for t, _ in found)) if any(state != SHOWN for _, state in found) else found


def of_part(part, names, seen):
    """Its title and rows. Of a chart each bar's height, from 0 to 1."""
    kind, chart = part['kind'], part['kind'] == 'chart'
    say = lambda text, **more: pieces(text, names, seen=seen, **more) if text else []  # noqa: E731
    rows = [r for r in part['rows'] if not r.get('gone') and not (chart and r.get('value') is None)]
    out = {'kind': 'chart' if chart else 'rows', 'title': say(part.get('name') or ''), 'rows': []}
    if chart:
        values = [r['value'] for r in rows] or [0]
        low, size = min(0, *values), (max(0, *values) - min(0, *values)) or 1
        for r in rows:
            label = r.get('short') or r['name']
            dated = r.get('short') and re.fullmatch(r'[\W\d]*[^\W\d_]{0,12}\.?[\W\d]*', label)
            out['rows'].append({'name': [[t, HIDDEN if re.search(r'\d', t) else SHOWN] for t in re.findall(r'\d+|\D+', label)] if dated else one(say(label, label=True)),
                                'cells': [whole(r['cells'][0])], 'from': round((min(0, r['value']) - low) / size, 4), 'high': round(abs(r['value']) / size, 4)})
        return out
    for r in rows[:ROWS]:
        text, extra = r.get('name') or '', r.get('line') or ''
        if kind in OF_OTHERS:
            quote = ''.join(r.get('quote') or [t for _, t in r.get('marks') or ()]).strip()
            out['rows'].append({'name': whole(clamp(text, 120), OTHERS), 'line': whole(clamp(quote or extra, 300), OTHERS), 'cells': []})
        elif kind == answer_parts.PLACES:
            out['rows'].append({'name': whole(text), 'line': whole(extra), 'cells': []})
        elif kind == 'table':
            out['rows'].append({'name': one(say(text, label=True)), 'line': [], 'cells': [one(say(c, label=True)) for c in r.get('cells') or ()]})
        else:
            out['rows'].append({'name': say(text), 'line': say(extra), 'cells': []})
    if len(rows) > ROWS:
        out['more'] = True
    return out


def every(table):
    return [p for r in table['rows'] for p in [*r['name'], *r.get('line', ()), *(p for c in r['cells'] for p in c)]] + table['title']
