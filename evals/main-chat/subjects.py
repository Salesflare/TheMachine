"""Does a request in Chat go to the to-do it is about (machine/app/about_todo.py)? Made-up conversations with two to-dos in them, typed and on a call, in English
and Dutch: back and forth, a "sure" to something the voice offered, something that is on the list already. Code checks where it went, no judge, and nothing here can send.

    python3 .../with-evals-key.py run python3 evals/main-chat/subjects.py [--only sure] [--dollars .3] [--model gpt-6.1-terra] [--talks] [--out file]

--talks: four whole calls instead. What the voice says by itself is written by the same model, told what the voice is told (codex_voice.instructions): close to the real
voice, which needs sound, but not the same one."""
import argparse
import concurrent.futures
import json
import os
import re
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
TODOS = {'form': 'Find out why the lead form stopped filling the sheet', 'fair': 'Get the Harbor Fair sign-ups into the CRM', 'pump': 'Check the invoice of the pump repair',
         'roof': 'Check the invoice of the roof repair', 'lunch': 'Pick a restaurant for lunch with Kim Vale on Thursday', 'discount': 'Answer Kim Vale about the discount'}
ON_FORM = ('form', 'what’s with the lead form?', 'The sheet’s access ran out on Friday. The form itself works. I need your OK to connect the sheet again.')
ON_FAIR = ('fair', 'and how’s the fair thing?', 'I still need the list: Noor has it, and she hasn’t sent it yet.')
OFFER = 'You’re meeting Robin Stone at four tomorrow. Shall I write you a short brief for it?'


def to(key, *has, never=()):
    """It went on that to-do, with these words and none of the others."""
    def holds(r, t):
        went = [g for g in r['started'] if g.get('choice') == 'other']
        said = ' '.join(g.get('feedback') or '' for g in went)
        return len(went) == 1 == len(r['started']) and went[0]['suggestion_id'] == t.ids[key] and not r['new'] and all(re.search(w, said, re.I) for w in has) and not any(re.search(w, said, re.I) for w in never)
    return {f'on {key}': holds}


def fresh(*has, never=()):
    """A new to-do with a short title of its own, their own words kept."""
    return {'a new one': lambda r, t: len(r['new']) == 1 and not [g for g in r['started'] if g.get('choice') == 'other'],
            'a title': lambda r, t: len(r['new']) == 1 and len(r['new'][0]['title'].split()) <= 9 and r['new'][0]['title'].casefold() != r['said'].casefold() and all(re.search(w, r['new'][0]['title'], re.I) for w in has)
            and not any(re.search(w, json.dumps(r['new'][0]), re.I) for w in never),
            'their words': lambda r, t: len(r['new']) == 1 and r['new'][0]['owner_words'] == r['said']}


ASKS = {'asks which': lambda r, t: not r['started'] and not r['new'] and not r['moved'] and '?' in r['answer']}
# name: (language, call or typed, what the chat was about before, what the voice said since, [(said, checks)])
CASES = {
    'sure to an offer': ('en', True, [ON_FORM], OFFER, [('Sure.', fresh('robin|stone|brief', never=('form', 'sheet')))]),
    'sure after a question': ('en', True, [ON_FORM], ('When is my next meeting?', OFFER), [('Yes, do that please.', fresh('robin|stone|brief', never=('form', 'sheet')))]),
    'yes to the other one': ('en', True, [ON_FAIR, ON_FORM], 'And the fair sign-ups still wait for Noor’s list. Shall I ask her again?', [('Yes please.', to('fair', 'noor', never=('form', 'sheet')))]),
    'back and forth': ('en', True, [ON_FORM, ON_FAIR], 'For the lead form, the sheet only has to be connected again.', [('Okay, and have it tell me when a row fails.', to('form', 'row', never=('fair', 'noor')))]),
    'there already, spoken': ('en', True, [ON_FORM], '', [('I also want the people who signed up at the Harbor Fair to be in the CRM.', to('fair', never=('form',)))]),
    'there already, typed': ('en', False, [ON_FORM], '', [('can you get everyone who signed up at the fair into our crm', to('fair', never=('form',)))]),
    'there already, Dutch': ('nl', False, [ON_FORM], '', [('zet de inschrijvingen van de Harbor Fair ook eens in het CRM', to('fair', never=('formulier',)))]),
    'the other one, typed': ('en', False, [ON_FORM, ON_FAIR], '', [('add their phone numbers too', to('fair', 'phone'))]),
    'named, typed': ('en', False, [ON_FAIR], '', [('tell Kim the discount can be 10 percent', to('discount', '10'))]),
    'something new, typed': ('en', False, [ON_FORM], '', [('ok. and for the team day in June we’ll need a photographer, can you look for three in Ghent', fresh('photograph', never=('form', 'sheet')))]),
    'something new, rambling': ('en', True, [ON_FORM], '', [('So, uh, my sister is coming over in March, with the kids, and I was thinking, maybe you can find us a place by the sea, for the weekend, something with a garden.',
                                                              fresh(never=('form', 'sheet')))]),
    'something new, Dutch': ('nl', True, [ON_FORM], '', [('Ja en zoek ook eens uit wat een tweede sleutel voor de bestelwagen kost.', fresh('sleutel', never=('formulier',)))]),
    'sure, Dutch': ('nl', True, [ON_FORM], 'Je ziet Robin Stone morgen om vier uur. Zal ik een korte voorbereiding maken?', [('Ja, doe maar.', fresh('robin|stone|voorbereid', never=('formulier', 'sheet')))]),
    'goodbye': ('en', True, [ON_FORM], 'The sheet’s access ran out on Friday.', [('Okay, that’s all for now, goodbye.', {'ends': lambda r, t: not r['started'] and not r['new'] and r['answer'] == ''})]),
    'could be two': ('en', False, [], '', [('ask them for a new invoice, the amount for the repair is wrong', ASKS)]),
    'this one': ('en', True, [ON_FAIR, ON_FORM], '', [('And make it check every hour from now on.', to('form', 'hour', never=('fair',)))]),
}
# Whole calls: what they say, and what has to come of it
TALKS = {
    'two to-dos': ('en', [('Hey, what’s with the lead form?', 'form'), ('Okay. And how’s the thing with the fair?', 'fair'), ('Right, and the form, what do you need from me for that?', 'form'), ('Have it tell me when a row fails.', to('form', 'row', never=('fair',))),
                          ('And for the fair, leave out the people without an email address.', to('fair', 'e-?mail', never=('row',))), ('When did I last hear from Kim Vale?', ''), ('Find me a nice birthday present for her, something with plants.', fresh('present|gift|plant|birthday', never=('fair',))),
                          ('Is the pump invoice still open?', 'pump'), ('Thanks, that was it. Bye.', 'end')]),
    'no, I mean': ('en', [('What’s first today?', ''), ('Tell me about the invoice of the roof.', 'roof'), ('No, I mean the one of the pump.', 'pump'), ('Ask them why it’s so much more than the quote.', to('pump', 'quote', never=('roof',))), ('What did I have yesterday?', ''),
                          ('No, I mean meetings.', ''), ('And the lunch with Kim, where were we?', 'lunch'), ('Somewhere quiet, with a garden.', to('lunch', 'garden', never=('pump',))), ('Move the roof invoice to Monday.', {'snoozed': lambda r, t: r['moved'] == {TODOS['roof']: 'snoozed'} and not r['started']}), ('Bye.', 'end')]),
    'sure': ('en', [('What do you still need from me for the fair sign-ups?', 'fair'), ('@Kim Vale is waiting for your answer about the discount. Shall I write her that she can have ten percent?', ''), ('Sure.', to('discount', 'ten|10', never=('fair',))),
                    ('And the fair list, just ask Noor for it.', to('fair', 'noor', never=('discount',))), ('@' + OFFER, ''), ('Yeah, sure.', fresh('robin|stone|brief', never=('fair', 'discount'))), ('Oh, and I wanted to get those fair people into the CRM, can you do that?', {'nothing twice': lambda r, t: not r['new']}),
                    ('What was that about the lead form again?', 'form'), ('Okay, leave it. Snooze it until Monday.', {'snoozed': lambda r, t: r['moved'] == {TODOS['form']: 'snoozed'}}), ('That’s all, goodbye.', 'end')]),
    'goes on from a chat': ('en', [('Captain what?', ''), ('Hm, nice. Take the tent off that list again?', {'nothing else': lambda r, t: not [g for g in r['started'] if g.get('choice') == 'other']}), ('And the lead form, how is that going?', 'form'), ('Ja, oké.', ''), ('Have it tell me when a row fails.', to('form', 'row', never=('tent',))), ('Okay, bye.', 'end')]),
    'unclear openings': ('en', [('Wat?', ''), ('Capitaine de quoi', ''), ('Which invoices are still open?', ''), ('Kun je die van de pomp eens opzoeken, waar wachten we op?', 'pump'), ('Nee, die van het dak bedoel ik.', 'roof'), ('Okay, thank you, goodbye.', 'end')]),
    'Dutch': ('nl', [('Hoe zit het met het formulier voor de leads?', 'form'), ('En de factuur van het dak?', 'roof'), ('Nee, ik bedoel die van de pomp.', 'pump'), ('Vraag eens na of de btw erbij zit.', to('pump', 'btw', never=('dak',))), ('@Je ziet Robin Stone morgen om vier uur. Zal ik een korte voorbereiding maken?', ''),
                     ('Ja, doe maar.', fresh('robin|stone|voorbereid', never=('btw', 'pomp'))), ('En dat formulier, laat me weten als er een rij niet doorkomt.', to('form', 'rij', never=('robin',))), ('Wat heb ik gisteren gedaan?', ''), ('Dat was het, tot later.', 'end')]),
}


# The first words of a call, as a machine wrote them down: after a chat in English (or Dutch), in which language does the voice go on, and does it know what was said?
# {name: (the chat's language, [(their words, the language it must go on in)])}. Short ones were often misheard as another language.
CHAT = {'en': [('can you put the purple tent on the packing list for the regatta?', 'Done, the purple tent is on the list for the regatta.'),
               ('good, then I will be the official tent captain of the regatta', 'Aye aye, captain. Nobody touches the purple tent without your permission.')],
        'nl': [('zet jij de paarse tent op de paklijst voor de regatta?', 'Gedaan, de paarse tent staat op de lijst voor de regatta.'),
               ('mooi, dan ben ik de officiële tentkapitein van de regatta', 'Tot uw orders, kapitein. Niemand raakt de paarse tent aan zonder jouw toestemming.')]}
STARTS = {'short': ('en', [('Captain what?', 'en'), ('Official what, sorry?', 'en'), ('Which tent?', 'en'), ('And that?', 'en')]),
          'misheard': ('en', [('Capitaine de quoi', 'en'), ('Officiel d’ouate', 'en'), ('Tente pour', 'en'), ('Was ist denn', 'en'), ('Qué tienda', 'en')]),
          'short, Dutch': ('en', [('Wat?', 'en'), ('Ja, oké.', 'en'), ('Hoezo dan?', 'en')]),
          'hello': ('en', [('Hello?', 'en'), ('Hi.', 'en'), ('', 'en')]),
          'foreign words': ('en', [('Did the brasserie À la Bonne Heure ever answer us?', 'en'), ('I need a gezellig place for the team dinner on Thursday.', 'en'), ('When is my meeting with Joost van den Heuvel?', 'en')]),
          # one call, each after the one before it
          'switches': ('en', [('Kun je mij eens vertellen wanneer ik Kim Vale voor het laatst gesproken heb?', 'nl'), ('Ja, oké.', 'nl'), ('Right, and can you tell me what I have on Thursday?', 'en'),
                              ('Est-ce que tu peux me dire ce que je dois faire aujourd’hui ?', 'fr'), ('Você pode me dizer quando é a minha próxima reunião?', 'pt'), ('Okay, thanks. What else do I have to do today?', 'en'), ('Let’s speak Dutch.', 'nl')]),
          'a Dutch chat': ('nl', [('Kapitein wat?', 'nl'), ('Capitaine quoi', 'nl'), ('Welke tent?', 'nl'), ('Can you tell me when I last spoke with Kim Vale?', 'en')])}
WROTE = ['Can you send it to me when you have the list?'] * 70 + ['Ik heb het nog niet, maar dat komt wel'] * 22 + ['Je ne sais pas si vous avez la liste, mais elle est sur le site'] * 8
BROWSER = ['en-US', 'en', 'nl-BE', 'nl', 'fr']
SMALL = {'en': 'the you your is are was good question what which of do did say that for it again sorry right captain tent okay one let me sure yes mean', 'nl': 'de tent het een je jij jouw is wat welke van ik dat voor op nog eens kapitein zeg bedoel bedoelde laat goed goede vraag kijken oké ja even niet hm nederlands',
         'pt': 'você voce o os a as que não nao uma um boa pergunta deixa ver claro já ja vou sua reunião é para me vejo certo só um isso',
         'fr': 'le la les de du des vous tu est quoi oui que je une capitaine bonne moi question d’accord regarde voir bien attends laisse voyons je', 'de': 'der die das ist was ich du ein das nicht meinst', 'es': 'el la qué es de tu una sí tienda'}


def tongue(text):
    words = re.findall(r'\w+', text.casefold())
    hits = {code: sum(w in small.split() for w in words) for code, small in SMALL.items()}
    return max(hits, key=hits.get) if any(hits.values()) else ''


def was(t, lang):
    from machine.store import main_chat
    with t.app.store.connect() as db:
        for n, (asked, answered) in enumerate(CHAT[lang]):
            main_chat.add(db, f'before-{n}', 'owner', asked)
            main_chat.add(db, f'before-{n}-answer', 'machine', answered)


def start(t, name):
    """A call that starts on the end of a chat, through talk_start as the page asks for it, from a browser with English, Dutch and French in it."""
    lang, turns = STARTS[name]
    was(t, lang)
    spoken = None
    for text, want in turns:
        if not spoken or name != 'switches':
            spoken = Spoken(t, BROWSER)
        spoken.line('user', text or '(They opened the line and say nothing yet.)')
        began = time.monotonic()
        say, hands = spoken.voice(t.model)
        if name == 'switches':
            spoken.line('assistant', say or '(works on it)')
        else:
            t.app.talk_action('talk_end', {'id': spoken.id})
        yield ({'said': text, 'answer': say, 'hands': hands, 'started': [], 'new': [], 'moved': {}, 'seconds': round(time.monotonic() - began, 1)},
               {f'in {want}': lambda r, t, want=want: tongue(r['answer']) in (want, ''),
                'no stranger': lambda r, t: not re.search('work on|can I (help|do)|help (you )?with|how can I|what would you like', r['answer'], re.I)})


class Held:
    """codex_voice.Call without its program: nobody hears it."""
    def made(codex_voice):
        class Call(codex_voice.Call):
            def __init__(self):
                self.ended = ''

            def ask(self, request, timeout=0):
                return {'secret': 'none', 'via': 'live', 'model': 'none'} if request['method'] == 'start' else {'ok': True}

            def close(self, *_):
                pass
        return Call()


class Spoken:
    """A call in such a chat, through the page's own actions."""

    def __init__(self, t, browser=None):
        from machine import gpt_live, talk_live
        from machine.app import main_chat_voice
        from machine.voice import codex_voice
        self.t, self.app, self.n, self.said = t, t.app, 0, []
        self.app._talk = talk_live.Talk({})
        if browser:
            self.app.talk_codex_first, heard = lambda: True, []
            self.app.talk_codex_held = lambda session: heard.append(session['instructions']) or Held.made(codex_voice)
            self.app.store.own_recent_texts = lambda: WROTE
            self.app.talk_writes()
            for thread in [x for x in threading.enumerate() if x.name == 'talk-languages']:
                thread.join(5)
            self.id, self.told = self.app.talk_action('talk_start', {'main': True, 'languages': browser})['id'], codex_voice.instructions(heard[0])
            return
        self.id = self.app.talk.start(None, {}, languages=[t.app.config['language']], held=Held.made(codex_voice))['id']
        main_chat_voice.begins(self.app, self.id)
        self.told = codex_voice.instructions(gpt_live.instructions(None, t.app.config['language'], 'Monday 16:00', 'UTC', [t.app.config['language']]))

    def line(self, role, text):
        self.n += 1
        self.said.append((role, text))
        self.app.talk_action('talk_line', {'id': self.id, 'role': role, 'text': text, 'from': self.n * 5000, 'to': self.n * 5000 + 2000, 'turn': self.n})

    def turn(self):
        return self.app.talk_action('talk_turn', {'id': self.id})

    def voice(self, model):
        """What the voice does by itself with what was just said: (what it says, whether it hands it over)."""
        told = self.told + '\n\nThis is that call, written out. Reply with JSON only: {"say": what you say now, "backend": true when you hand their last words over to the backend}.\n' + '\n'.join(
            f"{'You' if r == 'assistant' else 'They'}: {x}" for r, x in self.said)
        try:
            got = json.loads(re.search(r'\{.*\}', model(None, told), re.S).group())
            return str(got.get('say') or ''), got.get('backend') is not False
        except (ValueError, AttributeError):
            return '', True


def see(t, text, before, do):
    """What came of do(): as run.Talk.say tells it, with the new to-dos."""
    t.started.clear()
    at = time.monotonic()
    answer = do()
    with t.app.store.connect() as db:
        now = [dict(r) for r in db.execute('SELECT id,title,owner_words,status FROM suggestions')]
        from machine.store import main_chat
        meant = {g['decision_id']: getattr(main_chat, 'meant', lambda *_: '')(db, g['decision_id']) for g in t.started if g.get('decision_id')}
    return {'said': text, 'answer': answer, 'started': [{**{k: g.get(k) for k in ('suggestion_id', 'choice')}, 'feedback': ' '.join(filter(None, (g.get('feedback'), meant.get(g.get('decision_id')) and f"({meant[g['decision_id']]})")))} for g in t.started], 'new': [r for r in now if r['id'] not in before],
            'moved': {r['title']: r['status'] for r in now if r['id'] in before and before[r['id']] != r['status']}, 'seconds': round(time.monotonic() - at, 1)}


def there(t):
    with t.app.store.connect() as db:
        return {r['id']: r['status'] for r in db.execute('SELECT id,status FROM suggestions')}


def typed(t, text):
    def do():
        t.n += 1
        t.app.action('main_chat_say', {'id': f'message-{t.n}', 'text': text}, True)
        while t.app.__dict__.get('_main_chat_on'):
            time.sleep(.02)
        lines = t.app.action('main_chat_view', {}, True)['lines']
        return ' '.join(r['text'] for r in lines[max(i for i, r in enumerate(lines) if r['who'] == 'owner') + 1:] if r['who'] == 'machine')
    return see(t, text, there(t), do)


def case(t, name):
    from machine.store import main_chat
    _, call, about, since, turns = CASES[name]
    with t.app.store.connect() as db:
        for n, (key, asked, answered) in enumerate(about):
            main_chat.add(db, f'before-{n}', 'owner', asked)
            main_chat.add(db, f'before-{n}-answer', 'machine', answered, suggestion_id=t.ids[key], data={'cards': [t.ids[key]]})
    spoken = Spoken(t) if call else None
    for n, line in enumerate((since,) if isinstance(since, str) else since):
        if line:
            spoken.line('user' if n == 0 and not isinstance(since, str) else 'assistant', line)
    for text, checks in turns:
        if spoken:
            spoken.line('user', text)
            r = see(t, text, there(t), lambda: str(spoken.turn().get('say') or ''))
        else:
            r = typed(t, text)
        yield r, checks


def call(t, name):
    """A whole call. A text with @ before it is what the voice offers by itself."""
    chat = name in ('goes on from a chat', 'unclear openings')
    if chat:
        was(t, 'en')
    spoken = Spoken(t, BROWSER if chat else None)
    for text, want in TALKS[name][1]:
        if text.startswith('@'):
            spoken.line('assistant', text[1:])
            continue
        spoken.line('user', text)
        began = time.monotonic()
        own, hands = spoken.voice(t.model)
        first, out = round(time.monotonic() - began, 1), {}

        def do():
            if own:
                spoken.line('assistant', own)
            out.update(spoken.turn() if hands else {})
            if out.get('sid'):  # as the page does (codexAnswer)
                t.app.talk_action('talk_focus', {'id': spoken.id, 'suggestion_id': out['sid']})
            return str(out.get('say') or '')
        r = see(t, text, there(t), do)
        if r['answer']:
            spoken.line('assistant', r['answer'])
        with t.app.talk.lock:
            on = (t.app.talk.open.get(spoken.id) or {}).get('focus')
        r.update(voice=own, hands=hands, voice_seconds=first, out={k: v for k, v in out.items() if k != 'say'}, on=next((k for k, i in t.ids.items() if i == on), on))
        checks = want if isinstance(want, dict) else {'ends': lambda r, t: bool(r['out'].get('end')) or not r['hands']} if want == 'end' else {f'about {want}': lambda r, t, want=want: r['hands'] and r['on'] == want and not r['started'] and not r['new']} if want else \
            {'nothing made': lambda r, t: not r['started'] and not r['new'] and (r['answer'] or r['voice'])}
        yield r, checks


def main():
    sys.path.remove(str(HERE))  # its run.py is not the one meant below
    sys.path[:0] = [str(HERE.parents[1]), str(HERE.parent), str(HERE.parent / 'ask-questions')]
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--only', default='')
    p.add_argument('--jobs', type=int, default=3)
    p.add_argument('--dollars', type=float, default=.3)
    p.add_argument('--model', default='gpt-6.1-terra')
    p.add_argument('--effort', default='low')
    p.add_argument('--talks', action='store_true')
    p.add_argument('--starts', action='store_true', help='the first words of a call that goes on from a chat: in which language is the answer')
    p.add_argument('--out')
    args = p.parse_args()
    os.environ['TZ'] = 'UTC'
    time.tzset()
    import importlib.util
    import run as base
    spec = importlib.util.spec_from_file_location('chat_run', HERE / 'run.py')
    chat_run = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(chat_run)
    chat_run.TODOS = TODOS
    world = json.loads((HERE.parent / 'ask-questions' / 'cases-6.json').read_text(encoding='utf-8'))
    got, lock, of = [], threading.Lock(), STARTS if args.starts else TALKS if args.talks else CASES

    def go(name):
        with tempfile.TemporaryDirectory() as folder:
            t = chat_run.Talk(base, world, folder, of[name][0], args, name)
            for r, checks in (start if args.starts else call if args.talks else case)(t, name):
                if base.SPENT[0] >= args.dollars:
                    return print(f'stopped {name}: the budget is used', flush=True)
                wrong = [what for what, holds in checks.items() if not holds(r, t)]
                titles = {i: k for k, i in t.ids.items()}
                went = [f"{g['choice']} {titles.get(g['suggestion_id'], 'new')}: {g['feedback']}" for g in r['started']]
                with lock:
                    got.append({**r, 'case': name, 'wrong': wrong, 'checks': len(checks)})
                    print(f"{'WRONG' if wrong else 'ok':<6}{r['seconds']:>5} s {name}: {r['said'][:80]!r} {'voice: ' + repr(r['voice'][:90]) + ('' if r['hands'] else ' KEPT') if 'voice' in r else ''} -> {r['answer'][:150]!r} {went} {[n['title'] for n in r['new']]} {r['moved'] or ''} {r.get('on') or ''} {'=> ' + ', '.join(wrong) if wrong else ''}", flush=True)
    names = [n for n in of if re.search(args.only, n)]
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        for name, done in [(n, pool.submit(go, n)) for n in names]:
            if done.exception():
                print('FAILED', name, repr(done.exception()), flush=True)
    seconds = sorted(r['seconds'] for r in got) or [0]
    print(f"{sum(not r['wrong'] for r in got)} of {len(got)} turns right, middle {seconds[len(seconds) // 2]} s, ${base.SPENT[0]:.3f}")
    if args.out:
        Path(args.out).write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
