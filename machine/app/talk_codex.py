"""Chat's voice through the Codex program (machine/voice/codex_voice.py, `voice_codex`): what has to be there first, and Chat's own answer to what
was said. The voice only talks. Each question it hands over is a message of Chat's (main_chat.respond), with the same conversation, tools and rules as
a typed one; the page has the answer said (dashboard/todos-chat-talk-codex.js). A send goes the way of every Talk: read out and asked by the app, and
the yes judged from the owner's own words (talk_live.Talk.judge), never by Chat's model or the voice."""
import threading
import time
import uuid

import i18n
from machine import ai_access, feature_flags, gpt_live, owner_tools, talk_live, turn_steps
from machine.app import ai_ask, answer_parts, ask_connect, main_chat, main_chat_voice, owner_turn
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.store import main_chat as lines
from machine.text import clamp
from machine.voice import codex_voice

SAY_MAX = 6000
LIST_CHARS = 8000   # of the to-dos that go along with each question
SAY = 'Tell them now, in these words: {}'   # how the page gives the voice Chat's answer
NOTHING = 'Nothing has been sent or added yet. Say exactly that, in a few words.'   # after the voice claimed a send by itself
ON_PLAN = 'Talking uses your ChatGPT plan.'
PLAN = 'Talking uses your ChatGPT plan. When it’s used up, typing keeps working.'   # Settings, Voice input
WHOSE = {'type': 'string', 'description': 'The id of the to-do they mean now. When they name someone or something else than the to-do you last spoke of, it is another one: find it first.'}
ABOUT_IT = ('todo_details', 'read_draft', 'ask_to_send', 'pick_items', 'send_status')   # Talk's own tools about one to-do: what Chat does with a press, the voice does with these
RULES = [
    'You are on a call with them: your answer is said aloud. One or two short sentences, the way a person talks; no lists or links. Never say it is on its way or that you will look.',
    'Your words are also read in the chat: numbers in digits with their sign, never in words, and an amount rounded, as people say it ("about $3,800"); exact only when they ask for that.',
    'Your answer has no card or buttons under it, so an answer about a to-do says what matters in it, and whether a draft is ready.',
    'To let them hear a draft: read_draft. To send one, or do any other step that waits for their OK: ask_to_send, as soon as they want it. Call either alone. The app then reads '
    'the text and asks for their yes itself, so never write out or sum up a draft, and never say that something was sent.',
    'They say goodbye, or that they are done: end_talk. One unclear word is never a goodbye.',
]
# `talk_delivery`: the voice says Chat's words as they are, so the remark and the stop before it have to be in them
REMARK = ('When something they say is bad news (somebody ill, a death, a loss), even next to something light or a question about something else: a short kind word about it comes first, then the answer, and no joke or quip '
          'in any of it, not about the light part either. Only when all of it is light, what they say now and what came just before, and they are in no hurry and no yes is asked: if something in it is funny (far too '
          'much of something, a lot of effort for very little), one short dry remark comes after the whole answer, as a last sentence of its own. The voice stops a moment before it. Never the same kind twice. Every '
          'other answer is what it would be without this line, with its days and times.')
JUDGED = ('You had just asked for their yes to a send or another step, and what they say now was no plain yes to it: nothing was sent or added. When they want it with a change, make that change now and then '
          'call ask_to_send: it asks about the change only. If they still want it as it is, ask_to_send asks again.')
HEARD_IN = ('Speech is written down by a machine: a few words in another language, or that make no sense, were misheard: take them as what fits what was said '
            'last, or ask them to say it again, in the language of this call so far (it began in {}). One clear sentence in any other language, or asking for one, changes it from then on.')
SINCE = ('Said on this call since your last answer, by the voice ("You", it speaks for you) and by them. It is done with; what they say now comes after it, so "sure", "that" and "it" go with the end of '
         'it, also when that is about another to-do than the one you were on. Do only what they ask now:\n')
UNDO = 'undo_send'
OVER = ('They ended the call meanwhile, so nothing can be read out, sent, approved or undone in it. Your answer is written in the chat: say what you found, and that they can '
        'do this one on the to-do itself.')
STOPPED = 'At these words the app itself canceled the send that waited, or found it too late, and tells them which: say nothing about that. Do what else they ask; if that is nothing, answer only that it’s fine.'
STOP_WORDS = 5   # that many words said no more than stop
DRAFTS = ('create_draft', 'ask_for_changes')   # a draft still waits for their yes: nothing is finished with it


WHO = {'type': 'string', 'description': 'The person or company they say it goes to, as in their last words; empty when those name none.'}


def tool(name):
    made = talk_live.TOOL[name]
    more = {'id': WHOSE, **({'who': WHO} if name in ('read_draft', 'ask_to_send') else {})}
    return {'name': name, 'description': made['description'], 'inputSchema': {**made['parameters'], 'properties': {**more, **made['parameters']['properties']},
                                                                              'required': [*more, *made['parameters'].get('required', ())]}}


class TalkCodex:
    @property
    def codex_setup(self):
        if getattr(self, '_codex_setup', None) is None:
            self._codex_setup = codex_voice.Setup(self.config)
        return self._codex_setup

    def talk_codex_first(self):
        return codex_voice.first(self.config)

    def talk_codex(self, args):
        """What is missing before the first call. do: 'get' (the one press), 'sign_in' or 'stop' (the panel closed); here: the browser is on this computer."""
        if not codex_voice.on(self.config):
            raise OwnerError('Talk doesn’t work on this Machine right now.')
        if args.get('do') == 'stop':
            self.codex_setup.leave()
        elif args.get('do') == 'get':
            self.codex_setup.fetch(args.get('here') is True)
        elif args.get('do') == 'sign_in':
            self.codex_setup.sign_in(args.get('here') is True)
        return self.codex_setup.view()

    def talk_codex_view(self, check=False):
        """For Settings: what talking uses, and `voice`, the name of the voice they picked in ChatGPT: None until the program answered, left out when it can't
        say. Asked in the background, once per look at Settings (`check`), kept a minute."""
        kept = getattr(self, '_codex_speaks', None)
        if check and (not kept or kept[0] < time.monotonic()) and codex_voice.program(self.config).exists():
            self._codex_speaks = (time.monotonic() + 60, kept[1] if kept else None)

            def ask():
                name, found = '', None
                try:
                    if found := codex_voice.signed_in(self.config):
                        name = found.voice()
                except (codex_voice.Gone, OSError):
                    pass
                finally:
                    if found:
                        found.close()
                    self._codex_speaks = (time.monotonic() + 60, name)
            threading.Thread(target=ask, name='codex-voice-name', daemon=True).start()
        name = self._codex_speaks[1] if getattr(self, '_codex_speaks', None) else ''
        return {'plan': PLAN, **({} if name == '' else {'voice': name})}

    def talk_codex_held(self, session):
        """The program, running and signed in, for one call; else what is missing, which the page shows with its one button."""
        held = codex_voice.Call(self.config, {**session, 'instructions': codex_voice.instructions(session['instructions'])}) if codex_voice.program(self.config).exists() else None
        if held and held.ready():
            self.codex_setup.forget()
            return held
        if self.codex_setup.view()['step'] == 'ready':   # it was signed in, and no longer is
            self.codex_setup.forget()
        raise OwnerError(ON_PLAN, field='talk_codex')

    def codex_call(self, talk_id):
        found = self.talk.get(talk_id)
        if not isinstance(found['held'], codex_voice.Call):
            raise OwnerError('This live conversation has ended.')
        return found

    def talk_shows(self, talk_id):
        """What Chat does for this call's question right now, as typed Chat shows it: {'step': {'title', 'look'}}, or {}."""
        step = (self.talk.open.get(str(talk_id or '')) or {}).get('step')
        return {'step': step} if step else {}

    def talk_say(self, args):
        """What the page gives the voice, in order."""
        found = self.codex_call(args.get('id'))
        try:
            found['held'].say(str(args.get('text') or '')[:SAY_MAX])
        except codex_voice.Gone as gone:
            return {'gone': True, 'why': codex_voice.LOST[gone.reason]}
        return {'ok': True}

    def talk_turn(self, args):
        """talk_answer, for a page that takes it in parts (it says `more`): 'more' with one means another follows, which it asks for with more: true."""
        if args.get('more') is True:
            saying = self.codex_call(args.get('id')).get('saying')
            return saying.next() if saying else {}
        if args.get('more') is not False or not feature_flags.on(self.config, ai_ask.FIRST_WORDS):
            return self.talk_answer(args)
        saying = self.codex_call(args.get('id'))['saying'] = main_chat_voice.Saying(lambda tell: self.talk_answer(args, tell))
        return saying.next()

    def talk_answer(self, args, tell=None):
        """Chat's answer to what the owner said since the last one: {'say'}, {'readout', 'question'} (a draft to read, a yes to ask), {'call': 'undo_send'}, {'end'},
        with 'sid' (the to-do it is about now), 'follow' (to-dos whose own chat comes back with an answer) and 'did' (it changed something for them: finished). judged: they answered a question, and it was no yes."""
        talk_id = args.get('id')
        found = self.codex_call(talk_id)
        with found.setdefault('turning', threading.Lock()):
            with self.store.connect() as db:
                row, text, earlier = main_chat_voice.said_since(db, found, talk_id)
            if not row:
                return {}
            stopped = args.get('stopped') is True   # the page canceled a send at these words (todos-chat-talk-stop.js)
            if stopped and len(talk_live.answer_words(text)) <= STOP_WORDS:
                return {}
            began, turn = time.monotonic(), main_chat_voice.begun(self, talk_id, found, row)

            def first(text, further=False):
                if 'since' not in turn:
                    with self.store.connect() as db:
                        turn['since'] = main_chat_voice.last(db, talk_id)
                tell(text, further)
            try:
                out = self.talk_chat(found, talk_id, row, text, [HEARD_IN.format(gpt_live.names(found['languages'][:1])), *([SINCE + ai_access.untrusted(earlier, 'chat')] if earlier else []), *([JUDGED] if args.get('judged') is True else []), *([STOPPED] if stopped else [])], tell and first)
            except OwnerError as error:
                out = {'say': str(error)}
            except (Exception, SystemExit) as error:  # noqa: BLE001 - they are on the line: never silence
                LOG.warning('talk codex turn error=%s', type(error).__name__)
                out = {'say': i18n.t('Something went wrong on your Machine. Try again.')}
            if not turn.get('done'):
                main_chat_voice.came(self, talk_id, turn, out.get('say'))
            LOG.info('talk codex turn seconds=%.1f to=%s', time.monotonic() - began, ','.join(sorted(out)))
            return out

    def talk_codex_other(self, talk_id, sid, who):
        """The error when they named somebody this to-do's drafts don't go to: "send it to Mila" while another one is open was once taken for that one."""
        said = {w for w in talk_live.answer_words(who) if len(w) > 1}
        steps = [s['action'] for s in self.talk_waiting(sid, talk_id)] if said else []
        if not steps:
            return None
        with self.store.connect() as db:
            title = db.execute('SELECT title FROM suggestions WHERE id=?', (sid,)).fetchone()[0]
        goes = [self.talk_who(a)[1] for a in steps]
        if said & set(talk_live.answer_words(' '.join([title, *goes, *(str(x) for a in steps for x in (a.get('to_name') or '', *(a.get('to') or ())))]))):
            return None
        return {'error': 'This one goes to %s, and they said %s. Find the to-do for %s. Only if it is the same one, call this again with who as "%s".' % (', '.join(goes), who, who, goes[0])}

    def talk_on(self, talk_id, sid):
        """The call goes on about this to-do; False when it has ended."""
        try:
            return bool(self.talk.focus(talk_id, sid))
        except OwnerError:
            return False

    def talk_list(self):
        """Their open to-dos, along with the question: most of what is said on a call is about one of them, and asking for the list first took two seconds."""
        found = owner_tools.call(self, 'voice', 'list_todos', {}, {'list_todos'})
        return 'Their open to-dos now, as list_todos gives them, so don’t call it for these: ' + owner_tools.fit(found, LIST_CHARS)

    def talk_chat(self, found, talk_id, row, text, now, tell=None):
        def about(name):
            def run(given):
                sid = str(given.get('id') or '')   # never the one they were on by itself: "send it to Mila" may be about another
                if not main_chat.SID.fullmatch(sid):
                    return {'error': 'Which to-do? Give its id.'}
                with self.store.connect() as db:
                    if not db.execute('SELECT 1 FROM suggestions WHERE id=?', (sid,)).fetchone():
                        return {'error': 'No to-do with that id.'}
                if not self.talk_on(talk_id, sid):
                    return self.talk_tool(sid, name, {}, ids=True) if name in ('todo_details', 'send_status') else {'error': OVER}
                if other := self.talk_codex_other(talk_id, sid, str(given.get('who') or '')):
                    return other
                given = {k: v for k, v in given.items() if k not in ('id', 'who')}
                if name in ('read_draft', 'ask_to_send'):
                    made = self.talk_said(talk_id, self.talk_ask_send({**given, 'id': talk_id, **({'read': True} if name == 'read_draft' else {})}))
                elif name == 'pick_items':
                    made = self.talk_said(talk_id, self.talk_pick_items(talk_id, sid, given))
                else:
                    return self.talk_tool(sid, name, given, ids=True, talk_id=talk_id)
                if made.get('readout'):
                    with self.store.connect() as db:
                        main_chat_voice.card(db, found, talk_id, sid, again=True)
                    raise owner_tools.HandedOver({**{k: v for k, v in made.items() if k not in ('note', 'say')}, 'sid': sid, **({'args': given} if name != 'pick_items' else {})})
                return made
            return run

        def bye(given):
            raise owner_tools.HandedOver({'end': True})

        def undo(given):
            if main_chat_voice.over(self, talk_id, found):
                return {'error': OVER}
            raise owner_tools.HandedOver({'call': UNDO})
        plain = lambda name, run: ({'name': name, 'description': talk_live.TOOL[name]['description'], 'inputSchema': talk_live.NONE}, run)  # noqa: E731
        own = {**{name: (tool(name), about(name)) for name in ABOUT_IT}, 'end_talk': plain('end_talk', bye), UNDO: plain(UNDO, undo)}
        did, listed = [], self.talk_list()  # read before its steps show: a look at the list with every question is nothing it does for this one
        try:
            with turn_steps.showing(lambda words, look: found.update(step={'title': clamp(words, 120), 'look': look}), tell=tell):   # the page asks for it (talk_alive)
                came = main_chat.respond(self, [row], text, [], [], surface='voice', own=own, here=[*RULES, *([REMARK] if feature_flags.on(self.config, gpt_live.DELIVERY) else []), *([answer_parts.ALOUD] if answer_parts.on(self.config) else []), *([ask_connect.ALOUD.get(found.get('surface'), ask_connect.ALOUD[''])] if ask_connect.on(self.config) else []), *now, listed], did=did)
        except owner_tools.HandedOver as handed:
            return handed.out
        finally:
            found.pop('step', None)
        if came.get('problem'):
            return {'say': came['problem']}
        sid = came.get('sid')
        on = self.talk_on(talk_id, sid) if sid and came.get('state') != 'working' else True
        part = (came.get('data') or {}).get('part')
        if part and not found.get('chat'):  # no chat on this screen: never told of what isn't there
            part, came['words'] = None, i18n.t('I can only show that in Chat.')
        main_chat_voice.came(self, talk_id, found['turn'], came['words'], {k: v for k, v in (came.get('data') or {}).items() if k not in ('part', 'basis') and (k != 'cards' or not on)} or None)
        with self.store.connect() as db:
            if (basis := (came.get('data') or {}).get('basis')) and lines.line(db, row['id']):  # on their question, as the line of the answer is the voice's
                lines.change(db, row['id'], data={'basis': basis})
            main_chat_voice.rows(db, found, talk_id, part)
            if came.get('connect') and lines.line(db, row['id']):
                ask_connect.aloud(db, row, came['connect'], main_chat_voice.ident(talk_id, uuid.uuid4().hex))
            if came.get('state') == 'working':   # the page follows its own chat, and the voice says what came of it (main_chat.outcome)
                lines.add(db, main_chat_voice.ident(talk_id, 'work-' + sid), 'machine', '', via='voice', suggestion_id=sid, state='working', data={'decision': owner_turn.decision_of('voice', row['ident']), 'talk': talk_id})
                return {'say': came['words'] or i18n.t('On it'), 'sid': sid, 'follow': [sid]}
            if sid and on:
                main_chat_voice.card(db, found, talk_id, sid)
            finished = any(d['tool'] not in DRAFTS and main_chat.said(db, d['tool'], d['result'])[0] for d in did)
        return {'say': came['words'], **({'sid': sid} if sid else {}), **({'did': True} if finished else {})}
