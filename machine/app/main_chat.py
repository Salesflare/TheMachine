"""Chat: one ongoing conversation with The Machine, over all to-dos (docs/main-chat.md; on unless `main_chat` in config.json is false).

A message is one turn of machine/app/owner_turn.py, the same as a message to its bot. What changes on a to-do is a line of its own with Undo;
the to-do's card shows under the answer, with the same draft and the same Send as everywhere; and what a to-do's run comes back with is
added here. The to-do's own chat only says in a few words what changed, never the conversation."""
import datetime as dt
import hashlib
import json
import re
import secrets
import threading

import i18n
from machine import ai_access, chat_files, feature_flags, owner_tools, stickers, talk_live, todo_states, turn_steps
from machine.app import about_todo, owner_turn, sent_files
from machine.bot import jobs, run
from machine.cards import said_day
from machine.config import LOG
from machine.delivery import hand
from machine.owner_error import OwnerError
from machine.sources import slack_emoji
from machine.store import main_chat as lines, telegram_said
from machine.text import clamp
import timeutil

FLAG = 'main_chat'
IDENT = re.compile(r'[A-Za-z0-9-]{8,64}')
SID = re.compile(r'[a-f0-9]{16}')
TEXT_MAX = 20000     # of one message
CARDS = 3            # under one answer
NOTE_CHARS = 60
LOCK = threading.Lock()
READY = ('Its draft is ready and shows in the chat.', 'It has no draft ready.')
LOOK_BACK = {'name': 'look_in_chat', 'description': 'What was said in this chat longer ago, by its words. For "what did we say about", or when they point back at something '
             'that is not in the turns you have.',
             'inputSchema': {'type': 'object', 'properties': {'words': {'type': 'array', 'items': {'type': 'string'}, 'description': 'A few words that were likely said, '
                             'in the language they were said in'}}, 'required': ['words']}}
UNDO = {'name': 'undo_in_chat', 'description': 'Undoes one change you made in this chat, when they ask for it: the number after "change" in what they asked before. '
        'The same as Undo on its line.', 'inputSchema': {'type': 'object', 'properties': {'change': {'type': 'integer'}}, 'required': ['change']}}
NOTE_KEY = ', "note": string or null'
NOTE_LINE = ('note: only when the message has a draft or other prepared work changed: what will have changed, in 2 to 5 words of their app language, in the past tense '
             '("Made shorter", "Added Friday as an option"). Never who asked, and null for anything else, also for a send.')


def on(config):
    return feature_flags.on(config, FLAG)


class MainChatApp:
    ACTIONS = dict.fromkeys(('main_chat_view', 'main_chat_say', 'main_chat_undo', 'main_chat_react', 'main_chat_remove', 'main_chat_clear', 'main_chat_stop', 'main_chat_part', 'main_chat_show', 'main_chat_connect', 'main_chat_capture'), 'main_chat_action')

    def map_piece(self, z, x, y):
        return answer_places.tile(self, z, x, y)

    def main_chat_action(self, name, args, owner_dashboard):
        if not owner_dashboard:
            raise OwnerError('Chat is only for the owner, on the dashboard')
        if not on(self.config):
            raise OwnerError('Chat is off on this Machine')
        return {'main_chat_view': self.main_chat_view, 'main_chat_say': self.main_chat_say, 'main_chat_undo': self.main_chat_undo,
                'main_chat_remove': self.main_chat_remove, 'main_chat_clear': self.main_chat_clear, 'main_chat_stop': self.main_chat_stop, 'main_chat_show': self.main_chat_show,
                'main_chat_part': lambda args: answer_parts.tapped(self, args),
                'main_chat_capture': lambda args: chat_capture.look(self, args),
                'main_chat_connect': lambda args: ask_connect.pressed(self, args),
                'main_chat_react': lambda args: chat_reactions.in_app(self, args)}[name](args)

    # ------------------------------------------------------------------ the page

    def main_chat_view(self, args):
        """The last lines, or those before one. mark: what the page has already; the same again is only said."""
        with LOCK:
            main_chat_voice.earlier(self)
            settle(self)
            voice = main_chat_voice.left(self)
        ask_connect.wake(self, fresh=False)
        self.main_chat_wake()
        before, until = (args[k] if type(args.get(k)) is int else None for k in ('before', 'until'))
        with self.store.connect() as db:
            rows, older = lines.page(db, before, until)
            rows, reacts = [r for r in rows if not r['data'].get('reacted')], chat_reactions.on(self.config)
            busy = bool(lines.waiting(db))
            works = lines.working(db)
            about = sorted({sid for r in rows for sid in (r['suggestion_id'], *r['data'].get('cards', ())) if sid})
            todos = {r['id']: {'title': r['title'], 'status': r['status']} for r in db.execute(
                'SELECT id,title,status FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(about),))}
            undone = {r['id'] for r in rows if r['data'].get('undone')}
        # the workspace of each message from Slack, also for its answers ('answer-' and 'came-' before its ident); one from before says none
        teams, lone = {r['ident']: r['data']['team'] for r in rows if r['data'].get('team')}, slack_emoji.only_team(self.config)
        emoji = {r['id']: slack_emoji.used(self.config, teams.get(re.sub('^(?:answer|came)-', '', r['ident'])) or lone, r['text'], chat_reactions.shown(r))
                 for r in rows if r['via'] == 'slack' and r['who'] != 'event'}
        parts = answer_parts.in_view(self, rows) if answer_parts.on(self.config) else {}
        connects = {}
        if ask_connect.on(self.config):
            with self.store.connect() as db:
                connects = ask_connect.in_view(db, rows)
        there = {r['id']: show_there.in_view(self, r) for r in rows if r['data'].get('elsewhere')}
        out = {'lines': [{'id': r['id'], 'ident': r['ident'], 'at': r['at'], 'who': r['who'], 'via': r['via'], 'text': r['text'],
                          **({'todo': r['suggestion_id']} if r['suggestion_id'] else {}), **({'cards': r['data']['cards']} if r['data'].get('cards') else {}),
                          **({'files': r['data']['files']} if r['data'].get('files') else {}),
                          **({'react': [chat_reactions.shown(r), r['data']['react']['at']]} if reacts and r['data'].get('react') else {}),
                          **({'record': r['data']['record']} if r['data'].get('record') else {}), **({'sticker': stickers.shown(r['data']['sticker']) or {}} if r['data'].get('sticker') else {}), **({'emoji': emoji[r['id']]} if emoji.get(r['id']) else {}),
                          **({'undone': True} if r['id'] in undone else {'undo': True} if r['data'].get('write') or r['data'].get('back') else {}), **parts.get(r['id'], {}), **connects.get(r['id'], {}), **there.get(r['id'], {})} for r in rows],
               'older': older, **({'reactions': True} if reacts else {}), **({'capture': True} if chat_capture.on(self.config) else {}), 'todos': todos, 'thinking': (self.__dict__.get('_main_chat_step') or True) if busy else voice or False, 'working': self.main_chat_doing(works[-1]['suggestion_id']) if works else None}
        mark = hashlib.sha256(json.dumps(out, sort_keys=True).encode()).hexdigest()[:16]
        now = {'mark': mark, 'now': timeutil.now()}  # the page's own clock may be off: what it shows before it is kept here stands by this one
        return {'same': True, **now} if args.get('mark') == mark else {**out, **now}

    def main_chat_doing(self, sid):
        """What the to-do does now: {'todo', 'title', 'look'}, as its own chat says it."""
        try:
            now = self.preparation_progress(sid)
        except OwnerError:
            now = {}
        steps = now.get('steps') or []
        return {'todo': sid, **({'at': now['started_at']} if now.get('started_at') else {}), 'title': clamp(steps[-1].get('title') or '', 200) if steps else '', **({'look': steps[-1]['look']} if steps and steps[-1].get('look') else {})}

    def main_chat_say(self, args):
        """What the owner wrote, kept at once; the answer comes after it (main_chat_wake). The page sends one again under the same id."""
        ident, text, files = str(args.get('id') or ''), str(args.get('text') or '').strip(), args.get('files') or []
        if not IDENT.fullmatch(ident):
            raise ValueError('id is the page\'s own id for this message')
        if sticker := args.get('sticker'):
            if sticker not in stickers.STICKERS or not feature_flags.on(self.config, stickers.PICK):
                raise ValueError('sticker is the name of one of the robot\'s')
            text, files = stickers.emoji(sticker), []
        if len(text) > TEXT_MAX:
            raise OwnerError(i18n.t('That is too long for one message: 20,000 characters at most. Add it as a file instead.'))
        if not text and not files:
            raise OwnerError(i18n.t('Write a message first.'))
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            kept = db.execute('SELECT 1 FROM main_chat WHERE ident=?', (ident,)).fetchone()
            found = [] if kept else chat_files.waiting(db, self.config, 'new:' + str(args.get('draft') or ''), files)
            lines.add(db, ident, 'owner', text, state='waits', data={'files': [name for _, name, _ in found], 'draft': str(args.get('draft')), 'ids': [i for i, _, _ in found]} if found else {'sticker': sticker} if sticker else None)
        self.main_chat_wake()
        return {'ok': True}

    def main_chat_undo(self, args):
        """Undo on a line: what it changed goes back, with Undo's own checks (App.ai_undo)."""
        with self.store.connect() as db:
            line = lines.line(db, args.get('id'))
        if line and line['data'].get('rows') and not line['data'].get('undone'):
            answer_parts.undo(self, line['data']['rows']['of'], line['data']['rows']['seq'])
            return {'ok': True}
        if line and line['data'].get('elsewhere'):
            show_there.undo(self, line)
            return {'ok': True}
        if not line or not line['data'].get('write') and not line['data'].get('back') and not line['data'].get('rows'):
            raise OwnerError(i18n.t('This change is gone'))
        if line['data'].get('undone'):
            return {'ok': True}
        if line['data'].get('back'):
            main_chat_voice.undo(self, line)
        else:
            self.ai_undo({'id': line['data']['write']})
            with self.store.connect() as db:
                lines.change(db, line['id'], data={'undone': True})
        return {'ok': True}

    def main_chat_remove(self, args):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if line := lines.line(db, args.get('id')):
                if line['data'].get('counted') and (turn := lines.newest(db, 'owner', None, lambda r: r['data'].get('reacted') == line['id'])):
                    lines.remove(db, turn['id'])
                    jobs.in_chat_gone(db, turn['ident'])
                talk_live.forget(db, lines.remove(db, args['id']))
                jobs.in_chat_gone(db, line['ident'].removeprefix('answer-'))
        main_chat_voice.unsaid(self)
        return {'ok': True}

    def main_chat_clear(self, args):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            talk_live.forget(db, lines.clear(db))
            jobs.in_chat_gone(db)
            telegram_said.clear(db)  # what was said there before it was one conversation
        main_chat_voice.unsaid(self)
        return {'ok': True}

    def main_chat_stop(self, args):
        """Stop on the working row: the to-do's own Stop."""
        with self.store.connect() as db:
            works = lines.working(db)
        return self.chat_stop(works[-1]['suggestion_id']) if works else {'stopped': False}

    def main_chat_show(self, args):
        """Show me, where he raised his hand (machine/delivery/hand.py): the chat goes on about that to-do, with what it came back with and its
        card. {'line': where that is}. The line that says it already, while the chat is still about it; else one more."""
        sid = str(args.get('id') or '')
        with LOCK:
            settle(self)
        with self.store.connect() as db:
            card = db.execute('SELECT title,body,status FROM suggestions WHERE id=?', (sid,)).fetchone()
            ran = db.execute('SELECT job_id,status,reason,questions,error FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
        if not card:
            raise OwnerError(i18n.t('This to-do is gone.'))
        words = run.blocked_words(ran) if ran and ran['status'] == 'blocked' else run.said_text(self, sid, ran['job_id'] if ran else None, card)[0]
        cards = shown(self, [sid])
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            hand.opened(db, sid)
            there = lines.last_about(db, sid)
            if there and there['text'] == words:
                return {'line': there['id']}
            return {'line': lines.add(db, 'hand-' + secrets.token_hex(8), 'machine', words, suggestion_id=sid, data={'cards': cards} if cards else None)}

    # ------------------------------------------------------------------ answering

    def main_chat_wake(self):
        """One thread answers, for as long as something waits: also what a restart cut off, once the page is open again."""
        with LOCK:
            if self.__dict__.get('_main_chat_on'):
                return
            with self.store.connect() as db:
                if not lines.waiting(db):
                    return
            self._main_chat_on = True
        threading.Thread(target=self.main_chat_answers, name='main-chat', daemon=True).start()

    def main_chat_connected(self):
        """The worker's round: a question whose source is connected by now goes on, also with no page open."""
        if on(self.config) and ask_connect.wake(self):
            self.main_chat_wake()

    def main_chat_ended(self, line, words):
        """A question that goes on no more, said where it was asked too."""
        if line['via'] == 'telegram':
            telegram_chat.went_on(self, ask_connect.asked_as(line), words, {})
        elif line['via'] == 'slack':
            self.bot_went_on(ask_connect.asked_as(line), words, {})

    def main_chat_answers(self):
        try:
            self.main_chat_each()
        except BaseException:
            with LOCK:
                self._main_chat_on = False  # whatever ended this thread: the page's next look starts another for what still waits
            raise

    def main_chat_each(self):
        while True:
            with LOCK:
                with self.store.connect() as db:
                    rows = [ask_connect.answered(r) for r in ask_connect.one_question(lines.waiting(db))]
                if not rows or self.stop.is_set():
                    self._main_chat_on = False
                    return
            began, last = timeutil.now(), rows[-1]['at']
            doing = {'title': '', 'at': began}
            self._main_chat_step = {**doing}

            def now(doing=doing, **more):
                doing.update(more)
                self._main_chat_step = {**doing}
            try:
                with turn_steps.showing(lambda words, look, now=now: now(title=clamp(words, 120), look=look), tell=lambda text, further=False, now=now: now(words=text)):
                    problem = turn(self, rows)
            except OwnerError as error:
                problem = str(error)
            except (Exception, SystemExit) as error:  # noqa: BLE001 - the owner is waiting: never silence
                LOG.warning('main chat error=%s', type(error).__name__)
                problem = i18n.t('Something went wrong on your Machine. Try again.')
            finally:
                self._main_chat_step = None
            LOG.info('main chat waited=%.1f seconds=%.1f', since(last, began), since(began, timeutil.now()))  # with owner_tools' own line: where the time went
            if problem and self.stop.is_set():
                self._main_chat_on = False
                return  # the stop cut it off: answered when it is back
            if problem:
                end(self, rows, {'words': problem}, problem)


def since(start, end):
    return (dt.datetime.fromisoformat(end) - dt.datetime.fromisoformat(start)).total_seconds()


def end(app, rows, found, tell):
    """finish, and the same answer where a question that waited for a source was asked (Telegram, Slack). Kept in one write with it, or before it
    where a second one is not taken: a restart in between neither loses it nor says it twice."""
    place, ident = ask_connect.place_of(rows), ask_connect.asked_as(rows[-1])
    if place == 'slack' and not found.get('connect'):
        app.bot_went_on(ident, tell, found)  # once its job is over it takes no more
    owed = finish(app, rows, **found, away=(lambda db: telegram_chat.owe(db, ident, tell, found)) if place == 'telegram' else None)
    if place == 'slack' and found.get('connect'):
        app.bot_went_on(ident, tell, found)
    if owed:
        telegram_chat.tell(app, ident.removeprefix(telegram_chat.line_of('')))


def finish(app, rows, words, *, sid=None, state=None, data=None, react=None, sticker=None, connect=None, away=None):
    """The answer to these messages, once: a line deleted meanwhile takes its answer along. react: The Machine's reaction on the last one, which may be all of it (chat_reactions.given).
    sticker: one they asked for, as a line of its own before the words, if any. connect: what would help, for which the question then waits (ask_connect).
    away: keeps the answer for another place too, in the same write. Returns what it says."""
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        there = [r for r in rows if lines.line(db, r['id'])]
        if there and connect:
            state, data = 'needs', {**(data or {}), 'connect': ask_connect.offered(db, there, connect)}
        for r in there:
            lines.change(db, r['id'], state=state if r is there[-1] else None, suggestion_id=sid if r is there[-1] else None)
        if there and react:
            lines.change(db, there[-1]['id'], data={'react': {'emoji': react['emoji'], 'at': timeutil.now()}})
        if there and sticker:
            lines.add(db, 'sticker-' + rows[-1]['ident'], 'machine', stickers.emoji(sticker), via=rows[-1]['via'], data={'sticker': sticker})
        if there and words and not (react and react['only']):
            lines.add(db, 'answer-' + rows[-1]['ident'], 'machine', words, via=rows[-1]['via'], suggestion_id=sid, data=data)
        return away(db) if there and away else None


def turn(app, rows):
    """Answers these messages, or does what they ask. Returns why it couldn't, in words, or None."""
    stuck = sticker_back.picked(rows)  # beside words a sticker isn't in the message: it would read as their word
    text = '\n'.join(r['text'] for r in rows if r['text'] and (stuck or not r['data'].get('sticker')))
    if not any(r['data'].get('reacted') for r in rows) and sticker_back.in_chat(app, rows):
        return None
    if not any(r['data'].get('ids') for r in rows) and (quick := run.quick(text, help_text())):
        return finish(app, rows, quick, react=chat_reactions.thanks(app, rows, text))
    files, read = [], []
    for r in rows:
        with app.store.connect() as db:
            found = chat_files.waiting(db, app.config, 'new:' + r['data']['draft'], r['data']['ids']) if r['data'].get('ids') else []
        said = [sent_files.words(app, name, data, r['text']) for _, name, data in found]
        files, read = files + [(name, data) for _, name, data in found], read + [w for w in said if w]
        if said:
            with app.store.connect() as db:
                lines.change(db, r['id'], data={'read': said})
    place = ask_connect.place_of(rows)
    found = respond(app, rows, text, files, read, nod=stuck, **({'surface': place} if place else {}))
    tell = found.pop('tell', None) or found.get('words')
    if not found.get('problem'):
        end(app, rows, found, tell)
    return found.get('problem')


def respond(app, rows, text, files, read, *, surface='chat', about=None, own=None, here=(), did=None, nod=False, reacts=True):
    """What these messages come to: finish's words and more, or {'problem': why not, in words}. read: what others wrote that came along.
    about: the to-do whose message they reply to, where a place knows that (Telegram). own, here, did: that place's own tools, lines for the model, and what the tools did. nod: owner_turn.answer's.
    reacts: whether a reaction can be put on a message there. Then 'react' may come back too (chat_reactions.given), and 'sticker' where one can go along (sticker_back.may)."""
    last = rows[-1]
    with LOCK:
        settle(app)  # what a to-do came back with goes before this
        main_chat_voice.left(app)
    with app.store.connect() as db:
        before = lines.recent(db, rows[0]['id'])
        sid, old = (about, False) if about else lines.focus(db, rows[0]['id'])
        card = db.execute('SELECT id,title,status FROM suggestions WHERE id=?', (sid,)).fetchone() if sid else None
        card = dict(card) if card and card['status'] not in todo_states.CLOSED else None
        waits = run.asked(db, card['id']) if card else []
        seen = chat_reactions.on(app.config)
        here = [*here, *(chat_reactions.about(db, rows) + chat_reactions.further_back(db, before, rows[0]['id']) if seen else [])]
    here = [*where(app, card, old, surface == 'voice'), *here]
    may = reacts and not nod and chat_reactions.may(app, rows, surface)
    parts = answer_parts.Turn(app, rows, surface) if answer_parts.on(app.config) and not nod else None
    under = answer_parts.told(app, before) if parts else {}
    here += parts.before(before) if parts else []
    if parts and (offer := answer_parts.offered(before)):
        here.append(answer_parts.offer_line(offer))
        with app.store.connect() as db:
            lines.change(db, last['id'], data={'offer_of': offer['suggestion_id']})
    there = show_there.Turn(app, rows, surface) if show_there.on(app.config) and not nod and surface in ('chat', 'voice') else None
    sticks = not nod and sticker_back.may(app, surface)
    could = ask_connect.Turn(app, rows) if ask_connect.on(app.config) and not nod and surface in ask_connect.PLACES else None
    here, held = [*here, *(could.here() if could else ())], ask_connect.done_already(rows) if could else None
    earlier = [words for t in before if t['asked'] for words in t['asked']['data'].get('read') or ()]
    did = [] if did is None else did

    def look(args):
        words = args.get('words') if isinstance(args.get('words'), list) else str(args.get('words') or '').split()
        with app.store.connect() as db:
            found = lines.said_before(db, rows[0]['id'], [w for x in words for w in str(x).split()])
        return {'lines': [{'at': at[:16], 'who': 'you' if who == 'machine' else 'the owner', 'text': ai_access.untrusted(said, 'chat')} for at, who, said in found]}

    def undo(args):
        try:
            return app.main_chat_undo({'id': args['change'] if isinstance(args.get('change'), int) else None})
        except OwnerError as error:
            return {'error': str(error)}
    try:
        found = owner_turn.answer(app, surface, text, card=card, waits=waits, before=[told(t, seen, under) for t in before], given=read, files=earlier + read,
                                  keys=NOTE_KEY + (chat_reactions.KEYS if may else '') + (sticker_back.KEY if sticks else ''),
                                  lines=[NOTE_LINE, *(chat_reactions.LINES if may else ()), *([sticker_back.LINE] if sticks else [sticker_back.NOT_IN_SLACK] if surface == 'slack' else [])],
                                  about=True, here=here, own={LOOK_BACK['name']: (LOOK_BACK, look), UNDO['name']: (UNDO, undo), **(parts.tools() if parts else {}), **(there.tools() if there else {}), **(own or {})}, did=did, nod=nod, **({'parts': parts} if parts else {}), **({'offer': could} if could else {}), **({'sure': held} if held else {}))
    finally:
        changed = events(app, last, did)
    note = short(found.get('note'))
    if note:
        with app.store.connect() as db:
            for number, tool, _ in changed:
                if tool == 'ask_for_changes':
                    lines.change(db, number, data={'note': note})
    if found.get('problem'):
        return {'problem': found['problem']}
    if parts and parts.changed and found.get('answer'):
        return answer_parts.changed(app, parts.changed, found['answer'], surface)
    if there and there.quiet(found.get('answer')):
        return {'words': '', 'sid': None, 'data': None}
    if held and ('work' in found or found.get('go')):
        return {'words': i18n.t('{}. Tell me again what I should do with it.', rows[-1]['data']['went']['now'])}
    if 'work' in found or found.get('go'):
        go = {'id': found['go']} if found.get('go') else None
        if found.get('work') and (meant := about_todo.meant(text, found.get('ask', ''))):
            with app.store.connect() as db:  # before its run starts, which reads it (lines.meant)
                lines.change(db, last['id'], data={'meant': [owner_turn.decision_of(surface, last['ident']), meant]})
        sid, held = owner_turn.start(app, surface, last['ident'], chat_reactions.for_the_run(rows, text), files, go or found['work'], bool(go), found.get('title', ''), found.get('ask', ''))
        if not sid:
            return {'problem': i18n.t('This to-do is gone.')}
        if note:
            with app.store.connect() as db:
                lines.change(db, last['id'], data={'change': note})
        return {'words': owner_turn.under_way(held) if held else '', 'sid': sid, 'state': 'working'}
    part = found.get('part')
    on = about_todo.subject(app, found, text) if surface == 'voice' else None  # a call goes on about the to-do they just asked about
    cards = shown(app, [*([on] if on else ()), *(sid for _, tool, sid in changed if tool in ('ask_for_changes', 'create_todo', 'create_draft')), *(found.get('about') or ())])
    data = {**({'rests': found['rests']} if found.get('rests') else {}), **({'basis': found['basis']} if found.get('basis') else {}), **({'cards': cards} if cards and not part else {}), **({'part': part} if part else {})}
    sticker = sticker_back.wanted(found, sticker_back.lately(app)[0]) if sticks else None
    react = chat_reactions.given(found, data or changed or sticker) if may else None
    return {'words': found.get('answer') or (react['emoji'] if react else '' if sticker else run.no_answer()), 'sid': cards[0] if len(cards) == 1 or cards and cards[0] == on else None, 'data': data or None, **({'react': react} if react else {}), **({'sticker': sticker} if sticker else {}), **({'connect': found['connect']} if found.get('connect') else {}),
            **({'tell': found['answer'] + '\n\n' + answer_parts.as_text(app, part)} if part and surface in answer_parts.IN_TEXT else {})}


def elsewhere(app, via, ident, text, *, files=(), read=(), fleet=None, team=None, sticker=None):
    """What the owner wrote in another place that has this chat (their Telegram bot, the private chat in Slack), as its line here. fleet: the one it came through; team: the Slack workspace; sticker: sticker_back.theirs. After a restart the one that is there."""
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        lines.add(db, ident, 'owner', text, via=via, data={k: v for k, v in (('files', list(files)), ('read', list(read)), ('fleet', fleet), ('team', team), ('sticker', sticker)) if v} or None)
        return lines.by_ident(db, ident)


def came_to(app, line, words):
    """An exchange in another place that needed no model, or didn't work out."""
    if line:
        finish(app, [line], words)


def help_text():
    return i18n.t('Ask me anything about your messages, meetings and people, or tell me what to do. Nothing is sent without your OK.')


def short(note):
    note = ' '.join(ai_access.unmarked(note).split()).rstrip('.') if isinstance(note, str) else ''
    return note if len(note) <= NOTE_CHARS else ''


def shown(app, ids):
    """The to-dos whose card goes under an answer: there, not closed, each once."""
    ids = list(dict.fromkeys(str(i) for i in ids if SID.fullmatch(str(i))))
    with app.store.connect() as db:
        there = {r['id'] for r in db.execute('SELECT id,status FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))
                 if r['status'] not in todo_states.CLOSED_OR_SNOOZED}
    return [i for i in ids if i in there][:CARDS]


def where(app, card, old, aloud=False):
    """What "it" in the message most likely is."""
    if not card:
        return []
    ready = bool(app.talk_drafts(card['id']))
    return [f"The chat was last about this to-do, id {card['id']}: {ai_access.untrusted(clamp(card['title'], 200), 'messages')}. {READY[not ready]}",
            '"It", "that" or a change without a name means this one, unless something else was spoken of or offered since: then it means that' + ('. This one was a while ago: ask when in doubt.' if old else '.')
            + ' When their words fit two to-dos and what was said before doesn\'t tell which, ask which one they mean, never guess.',
            *([] if not ready else ['Only its email draft\'s words changed ("make it shorter"): that is a "question", never "more", with the ask_for_changes call on it in this first reply. So is '
               'hearing its draft (read_draft) or sending it (ask_to_send).'] if aloud else ['Only its email draft\'s words changed ("make it shorter"): that is a "question", never "more", with the ask_for_changes call on it in this first reply. A yes to sending it, '
               'or other work on it, is "more": you can\'t send, and never say that it went.'])]


def told(t, seen=False, under={}):  # noqa: B006 - only read
    """An earlier turn as the model reads it. What others wrote stays marked, also in an answer. seen: with the reactions on it. under: the rows under its answers (answer_parts.told)."""
    mark = chat_reactions.told if seen else lambda line: ''
    asked, said = t['asked'], []
    for r in t['answers']:
        ids = [i for i in r['data'].get('cards') or () if i] or ([r['suggestion_id']] if r['suggestion_id'] else [])
        said.append(('changed: ' if r['who'] == 'event' else '') + (r['text'] or (r['data'].get('record') or {}).get('title', ''))[:lines.ANSWER_CHARS] + (' (undone since)' if r['data'].get('undone') else f" [change {r['id']}]" if r['data'].get('write') or r['data'].get('back') else '')
                    + (f" [your sticker {r['data']['sticker']}]" if r['data'].get('sticker') else '') + (f" [to-do {', '.join(ids)}]" if ids else '') + under.get(r['id'], '') + mark(r))
    along = ''.join(' [sent along: ' + ai_access.untrusted(str(w)[:lines.ANSWER_CHARS], 'chat') + ']' for w in asked['data'].get('read') or ())
    rests = [x for r in t['answers'] for x in r['data'].get('rests') or ()]
    return f"{asked['text']}{' (their reaction to your message)' if asked['data'].get('reacted') else ''}{along}" + (f" (you answered: {ai_access.untrusted(' | '.join(said), 'chat')})" if said else '') + mark(asked) + owner_tools.rested(rests)


# ---------------------------------------------------------------- what changed, as lines
def events(app, last, did):
    """A line for each thing the tools changed: [(its id, the tool, the to-do)]."""
    out = []
    with app.store.connect() as db:
        for n, done in enumerate(did):
            words, sid = said(db, done['tool'], done['result'])
            if not words:
                continue
            data = {k: v for k, v in (('write', done['write']), ('tool', done['tool']), ('note', words if done['tool'] == 'ask_for_changes' else None)) if v}
            if number := lines.add(db, f"did-{n}-{last['ident']}", 'event', words, via=last['via'], suggestion_id=sid, data=data):
                out.append((number, done['tool'], sid))
    return out


def said(db, tool, result):
    """(what a tool changed, in the owner's words, and on which to-do), or (None, None) for one that only read."""
    result = result if isinstance(result, dict) else {}
    sid = result.get('id') if SID.fullmatch(str(result.get('id') or '')) else None
    row = db.execute('SELECT title FROM suggestions WHERE id=?', (sid,)).fetchone() if sid else None
    title = clamp(row['title'], 80) if row else ''
    if tool == 'mark_done' or tool == 'dismiss_todo' and result.get('status') == 'done':
        return i18n.t('“{}” marked done', title), sid
    if tool == 'dismiss_todo':
        return i18n.t('“{}” marked not needed', title), sid
    if tool == 'snooze_todo' and result.get('until'):
        return i18n.t('“{}” snoozed until {}', title, said_day(result['until'])), sid
    if tool == 'rename_todo':
        return i18n.t('Renamed to “{}”', title), sid
    if tool == 'move_todo':
        return i18n.t('“{}” moved to {}', title, result.get('label') or ''), sid
    if tool == 'create_todo':
        return i18n.t('“{}” added to your to-dos', title), sid
    if tool == 'create_draft':
        return i18n.t('Draft ready on “{}”', title), sid
    if tool == 'ask_for_changes':
        return i18n.t('Draft changed'), sid
    if tool == 'close_promise':
        return i18n.t('Promise closed'), None
    if tool == 'move_promise_due' and result.get('due'):
        return i18n.t('Promise moved to {}', result['due']), None
    if tool in ('pause_routine', 'resume_routine', 'change_routine'):
        return {'pause_routine': i18n.t('Routine paused'), 'resume_routine': i18n.t('Routine on again'), 'change_routine': i18n.t('Routine changed')}[tool], None
    return None, None


# ---------------------------------------------------------------- what a to-do comes back with
def settle(app):
    """The to-dos that a message started and that are ready, wait for an answer or stopped: said in the chat, once. Read when the page asks and
    before each turn, so nothing has to watch them."""
    with app.store.connect() as db:
        works = lines.working(db)
    for line in works:
        came = outcome(app, line)
        if came is None:
            continue
        words, cards, note, at = came
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            now = lines.line(db, line['id'])
            if not now or now['state'] != 'working':
                continue
            lines.change(db, line['id'], state=None)
            if words or cards:
                lines.add(db, 'came-' + line['ident'], 'machine', words, via=line['via'], suggestion_id=line['suggestion_id'], data={'cards': cards} if cards else None, at=at)
            if note:  # only for the to-do's own chat
                lines.add(db, 'note-' + line['ident'], 'event', '', via=line['via'], suggestion_id=line['suggestion_id'], state='gone', data={'note': note}, at=at)


def outcome(app, line):
    """(what to say, the cards, what the to-do's own chat says, when), or None while it works."""
    sid = line['suggestion_id']
    with app.store.connect() as db:
        card = db.execute('SELECT title,body,status FROM suggestions WHERE id=?', (sid,)).fetchone()
        ran = db.execute('SELECT job_id,decision_id,status,reason,questions,error FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
        own = ran and run.its_run(app, db, ran, {'id': line['ident'], 'decision': line['data'].get('decision') or owner_turn.decision_of(owner_turn.surface_of(line['via']), line['ident']), 'suggestion_id': sid})
        ended = ran and db.execute('SELECT finished_at FROM preparation_runs WHERE job_id=?', (ran['job_id'],)).fetchone()
    at = (ended and ended['finished_at']) or timeutil.now()
    if not card:
        return i18n.t('This to-do is gone.'), [], None, at
    if not own:  # they went on with it in the to-do itself, or with a newer message
        return '', [], None, at
    if ran['status'] == 'done':
        if app.routine_claim_waiting(ran['job_id']):
            return None
        aloud = line['data'].get('talk') and line['data']['talk'] in app.talk.open  # the voice says it
        return '' if aloud else run.said_text(app, sid, ran['job_id'], card)[0], shown(app, [sid]), line['data'].get('change'), at
    if ran['status'] == 'blocked':
        return i18n.t('Stopped.') if ran['error'] == 'stopped' else run.blocked_words(ran), shown(app, [sid]), None, at
    if card['status'] in todo_states.CLOSED_OR_SNOOZED or ran['status'] == 'cancelled':
        return i18n.t('Snoozed.') if card['status'] == todo_states.SNOOZED else i18n.t('This to-do is closed.') if card['status'] in todo_states.CLOSED else i18n.t('Stopped.'), [], None, at
    return None


def in_todo(db, sid):
    """What the chat changed on a to-do, for the to-do's own chat: [(when, the words)]."""
    return [(at, i18n.t('{}, as you asked in Chat', note)) for at, note in lines.changed(db, sid)]


from machine.app import answer_parts, answer_places, ask_connect, chat_capture, main_chat_voice, show_there, sticker_back, chat_reactions, telegram_chat  # noqa: E402 - they build on what is above
