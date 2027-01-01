"""The morning digest as a short story (flag morning_story, off; docs/help/notifications.md "As a story"): above the same digest, its list
still under it, when it is opened in To-dos. The notification and the email stay as they are. A mixin of App (APP_MIXINS).

Written AHEAD of the digest's time (story_ready, asked by digest_step), per area apart, so Work's story is made from Work's items alone: what
the digest lists, what got done on the last work day, and what each to-do says about itself (story_facts). The model that writes their drafts
writes it; plain code and then the small model hold every sentence to the items it cites (machine/prompts/morning_story.py). What the story
is based on is looked up again when the digest goes (story_into): a to-do done or changed since, a meeting moved, an area without a story
that stands, or no answer in time: no story, and the digest as it always was.

None where titles may not show either: Careful, Text in notifications off, a Work Fleet on Careful."""
import datetime as dt
import json
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import i18n
from machine import ai_text, feature_flags, journal_scrub, locale_prefs, notify, security_levels, todo_areas
from machine.config import LOG
from machine.prompts import morning_story as prompts
from machine.store import row_sides
from machine.store.facts import suggestion_scope
from timeutil import is_work_day, local_tz

FLAG = 'morning_story'
AHEAD = dt.timedelta(minutes=3)  # after the snoozes came back (timeutil.digest_floor: 5 minutes before the digest at the latest)
TURN_SECONDS, WAIT_SECONDS = 40, 75  # a digest that is due waits this long for its story at most (the Machine was off)
LEAST = 2  # items; under that the list says it
MOST = {'done': 4, 'new': 4, 'ready': 5, 'promised': 4, 'due': 5, 'meeting': 5, 'waiting': 3}
WHO, WORDS_LEAST = 2, 45  # people of an item; the words even one item may take


def story_items(parts, done, clock):
    """What the story may name, in the order it is told: [{ref, id, state, title, time, to}]. A to-do is there once, by what matters most
    about it. to: where it opens ('card=<id>', 'promise/<n>', 'meeting/<event>')."""
    title = lambda row: prompts.flat(notify.code_text(row['title']))  # noqa: E731
    seen, found = set(), {state: [] for state in MOST}

    def add(state, rows, to=lambda r: 'card=' + r['id'], also=lambda r: None):
        for r in rows:
            if not {r['id'], also(r)} & seen and title(r):
                seen.update({r['id'], also(r)} - {None})
                found[state].append({'id': also(r) or r['id'], 'state': state, 'title': title(r), 'time': '', 'to': to(r)})
    add('done', done)
    add('ready', parts['ready'])
    add('promised', parts['promised'], lambda p: 'card=' + p['covers'] if p.get('covers') else p['id'].replace(':', '/'), lambda p: p.get('covers'))
    add('due', [r for r in parts['due'] if r.get('status') != 'snoozed'])
    add('new', parts['overnight'])
    add('waiting', [*parts['due'], *parts['top']])
    found['meeting'] = [{'id': m['id'], 'state': 'meeting', 'title': title(m), 'time': clock(m['at']), 'to': f"meeting/{m['id']}"} for m in parts['meetings'] if title(m)]
    out, count = [], {}
    for state, most in MOST.items():
        for item in found[state][:most]:
            letter = {'done': 'd', 'meeting': 'm'}.get(state, 't')
            count[letter] = count.get(letter, 0) + 1
            out.append({**item, 'ref': f'{letter}{count[letter]}'})
    return out


def day_said(day):
    return f'{day:%A, %B} {day.day} ({day:%Y-%m-%d})'  # in English: it goes to the model


def about_said(title, body):
    """A to-do's own summary, short and plain: '' when it holds a sign-in code, its secrets replaced, without links."""
    if ai_text.has_code(title, body):
        return ''
    text = re.sub(r'\(https?:[^)]*\)|https?://\S+', ' ', journal_scrub.text(ai_text.readable(notify.code_text(body or ''))))
    return prompts.flat(re.sub(r'[*_#]+', '', text), prompts.ABOUT_MAX)


def story_facts(db, items):
    """What each item says about itself, added to it: who it is with, its deadline, its summary (why it is there)."""
    from machine.graph import core as graph  # it imports the store's modules
    ids = [i['id'] for i in items if i['state'] != 'meeting' and i['id']]
    cards = {r['id']: dict(r) for r in db.execute('SELECT id,title,body,due,event_ids FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    guests = {r['id']: json.loads(r['metadata'] or '{}').get('attendees') or [] for r in db.execute(
        "SELECT id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))", (json.dumps([i['id'] for i in items if i['state'] == 'meeting']),))}
    for item in items:
        card, who = cards.get(item['id']) if item['state'] != 'meeting' else None, []
        if card:
            people = graph.card_people(db, json.loads(card['event_ids'] or '[]'), WHO, card=card)[0]
            who = [p['name'] + (', ' + p['org']['name'] if p.get('org') else '') for p in people if p.get('name')]
            item['due'] = day_said(dt.date.fromisoformat(card['due'][:10])) if card['due'] else ''
            item['about'] = about_said(card['title'], card['body'])
        elif item['state'] == 'meeting':
            who = [g['displayName'] for g in guests.get(item['id'], []) if isinstance(g, dict) and g.get('displayName') and not g.get('self')][:WHO + 1]
        item['who'] = prompts.flat('; '.join(who))
    return items


class MorningStoryApp:
    ACTIONS = {}  # its switch is Notifications' own action (notify_set), its page the digest's (digest_sent)

    def story_wanted(self):
        """Whether a digest that goes now may have a story: the flag, the owner's switch, and titles may show."""
        if not feature_flags.on(self.config, FLAG):
            return False
        with self.store.connect() as db:
            return notify.story_on(db) and security_levels.notify_text(db, True)

    def digest_area(self, kind, row):
        """The one area a row of the digest is in ('work' or 'personal'), or None when that can't be told: then no story has it."""
        accounts = self.config.get('accounts', [])
        if kind == 'school':
            return 'personal'
        if kind == 'promise':
            return row_sides.promise_side(row, accounts)
        if kind == 'meeting':
            area = todo_areas.area_of_account(next((a for a in accounts if a.get('id') == row.get('account')), {}))
            return 'personal' if area == todo_areas.PERSONAL else 'work' if area else None
        if row.get('account_ids') is None or todo_areas.machine_own(row['account_ids'], accounts, row.get('area')):
            return None
        return suggestion_scope(row['account_ids'], accounts, row.get('area'))

    def promises_in(self, area, promised):
        """An area's promises (notify.promised_today), each with its to-do (covers) only when that is in the same area: the owner may
        have moved it since, and its text and people belong where it is now."""
        with self.store.connect() as db:
            here = {r['id'] for r in db.execute('SELECT id,account_ids,area FROM suggestions WHERE id IN (SELECT value FROM json_each(?))',
                                                (json.dumps([p['covers'] for p in promised if p.get('covers')]),)) if self.digest_area('todo', dict(r)) == area}
        return [p if p.get('covers') in here else {**p, 'covers': None} for p in promised]

    def story_parts(self, current):
        """({area: (the digest's parts of that area, its items with what they say about themselves)}, today, the last work day), an
        area without items left out; the days in English, for the model."""
        from machine.app.notifications import done_today, to_read  # it imports this module's caller
        local = current.astimezone(local_tz())
        today = local.replace(hour=0, minute=0, second=0, microsecond=0)
        back = next((n for n in range(1, 8) if is_work_day(today - dt.timedelta(days=n))), 1)
        before = today - dt.timedelta(days=back)
        utc = lambda t: t.astimezone(dt.timezone.utc).isoformat()  # noqa: E731
        with self.store.connect() as db:
            skip = to_read(db)
            done = [r for r in done_today(db, utc(before), utc(today)) if r['id'] not in skip]  # a Daily digest or cleanup is no news
        clock = lambda iso: locale_prefs.clock_text(dt.datetime.fromisoformat(iso).astimezone(local_tz()))  # noqa: E731
        out = {}
        for area in notify.AREAS:
            parts = self.without_opened(self.digest_parts(current, lambda kind, row, area=area: row.get('id') not in skip and self.digest_area(kind, row) == area), current)
            parts['promised'] = self.promises_in(area, parts['promised'])
            items = story_items(parts, [r for r in done if self.digest_area('todo', r) == area], clock)
            if items:
                with self.store.connect() as db:
                    out[area] = (parts, story_facts(db, items))
        return out, day_said(today), day_said(before)

    def story_ready(self, day, current):
        """Whether the digest of `day` can go: its story is written, or won't be. The first ask starts it, for a digest that goes at
        `current`; it runs beside, and a digest that is due waits WAIT_SECONDS for it at most."""
        kept = self.__dict__.get('_morning_story') or {}
        if kept.get('day') != day:
            kept = self._morning_story = {'day': day, 'at': time.monotonic(), 'stories': None}
            if self.story_wanted() and not self.background_pause(job='morning-story'):
                kept['thread'] = threading.Thread(target=self.story_write, args=(kept, current), name='morning-story', daemon=True)
                kept['thread'].start()
        thread = kept.get('thread')
        return not (thread and thread.is_alive() and time.monotonic() - kept['at'] < WAIT_SECONDS)

    def story_write(self, kept, current):
        """Each area's story ({area: (paragraphs, the ids it is based on, items)}) into kept, only when all of them stand."""
        try:
            areas, today, last = self.story_parts(current)
            if sum(len(items) for _, items in areas.values()) < LEAST:
                return
            with ThreadPoolExecutor(len(areas), thread_name_prefix='morning-story') as pool:
                told = dict(zip(areas, pool.map(lambda x: self.story_told(x[1], today, last), areas.values())))
            LOG.info('morning story areas=%d stand=%d', len(told), sum(bool(t[0]) for t in told.values()))
            if all(t[0] for t in told.values()):
                kept['stories'] = {area: (*told[area][:2], items) for area, (_, items) in areas.items()}
        except Exception as error:  # noqa: BLE001 - the digest goes without it
            LOG.warning('morning story error=%s', type(error).__name__)

    def story_told(self, items, today, last):
        """One area's story (prompts.tell)."""
        lang, ask = locale_prefs.language(), self.__dict__.get('morning_story_model')  # tests and the sandbox: (job, prompt) -> reply
        if not ask:
            import model_service
            from models import drafts_model, small_model
            writer = drafts_model(self.config)
            if not writer:
                return None, [], []
            by_job = {'write': writer, 'check': small_model(self.config) or writer}
            ask = lambda job, text: model_service.run(self.config, text, *by_job[job], timeout=TURN_SECONDS, purpose='morning_story')  # noqa: E731
        return prompts.tell(items, i18n.written_in(lang), lang, max(WORDS_LEAST, min(prompts.WORDS, prompts.WORDS_ITEM * len(items))), today, last,
                            lambda text: ask('write', text), lambda text: ask('check', text))

    def story_into(self, digest, day, current):
        """The story of `day` into the digest that goes now: its sections (Work, Personal), each with its story, its own list and what
        Copy gives. Nothing when anything the story links isn't so any more."""
        kept = self.__dict__.get('_morning_story') or {}
        stories = kept.get('stories') if kept.get('day') == day else None
        if not stories or not self.story_wanted():
            return digest
        areas, *_ = self.story_parts(current)
        if set(areas) != set(stories):
            return digest
        sections = []
        for area, (parts, items) in areas.items():
            told, based, written = stories[area]
            given, still = {i['ref']: i for i in written}, [{**i, 'ref': ''} for i in items]
            if any({**given[ref], 'ref': ''} not in still for ref in based):
                LOG.info('morning story dropped reason=changed')
                return digest
            own = self.digest_composed(parts) or {}
            sections.append({'area': area, 'story': [[p if isinstance(p, str) else [p['text'], given[p['ref']]['to']] for p in para] for para in told],
                             'blocks': own.get('blocks') or [], 'copy': '\n\n'.join(filter(None, (own.get('subject'), prompts.plain(told), own.get('read'))))})
        digest['sections'] = sections
        return digest
