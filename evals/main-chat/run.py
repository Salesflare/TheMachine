"""Chat (machine/app/main_chat.py) with a real model: made-up conversations on the made-up Machine of evals/ask-questions, each turn through the page's
own action. What happened is checked by code, no judge: which to-do changed, what was started, what the page shows. A send only counts as asked for:
nothing here can send.

    python3 .../with-evals-key.py run python3 evals/main-chat/run.py [--only send] [--runs 1] [--dollars 1] [--model gpt-6-luna] [--out file]"""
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
MODEL = 'gpt-6.2-sol'
TODOS = {'boat': 'Book the boat for November 28', 'laptop': 'Order the 14 inch laptop for Leo',
         'pump': 'Pay the invoice of the pump repair, 120 euros', 'lunch': 'Pick a restaurant for lunch with Kim Vale on Thursday', 'discount': 'Answer Kim Vale about the discount'}
DRAFT = {'to': ['pia@stone.example'], 'subject': 'The signed lease', 'why': 'Pia Stone waits for the signed lease',
         'body': 'Hi Pia,\n\nThank you for your patience with this. Attached you find the lease, which I signed this morning, and I have kept a copy for our own files as well.\n\n'
                 'If there is anything else that you need from our side before we move in on the first, please do let me know and I will take care of it.\n\nBest regards'}
FEW = 7  # words of a note


def changed(app):
    with app.store.connect() as db:
        return {r['title']: r['status'] for r in db.execute('SELECT title,status FROM suggestions')}


class Talk:
    def __init__(self, base, world, folder, lang, args, name):
        from machine import owner_tools
        self.base, self.args, self.n, self.started, self.seen, self.name = base, args, 0, [], [], name
        self.app = app = base.machine(world, folder, lang, ('main_chat', 'chat_stretches'))
        app.stop = threading.Event()
        app.config.update(database=str(Path(folder) / f'{lang}.sqlite'), dashboard_host='machine.example', dashboard_path='/')
        app.config['accounts'] = [*app.config['accounts'], {'id': 'own-mail', 'service': 'gmail', 'transport': 'broker', 'email': 'me@example.com', 'boundary': 'work:example'}]
        app.ask_model = self.model
        app.chat_model_small = lambda: 'luna' in args.model  # as with Included AI past 80% of its month
        decide = app.decide_action  # what would start a run is only written down
        app.decide_action = lambda what, given, *more, **kw: self.started.append(given) or {} if given.get('choice') in ('accept', 'other') and not given['decision_id'].startswith('ai-undo') else decide(what, given, *more, **kw)
        app.bot_start = lambda connection, sid, decision: self.started.append({'go': sid}) or {}
        app.main_chat_step = lambda sid: {'todo': sid, 'title': ''}
        self.ids = {}
        for key, text in TODOS.items():
            self.ids[key] = app.new_card({'text': text, 'scope': 'work'})['id']
        self.ids['lease'] = app.ai_tool(owner_tools.connection('chat'), 'create_draft', DRAFT)[0]['id']
        self.started.clear()

    def model(self, _config, prompt):
        if self.base.SPENT[0] >= self.args.dollars:  # base.ask would end this thread, and the chat waits for its answer
            raise RuntimeError('the budget is used')
        return self.base.ask(prompt, self.args, self.args.model, self.args.effort, self.seen)

    def before(self, turns):
        from machine.store import main_chat
        with self.app.store.connect() as db:
            for n, (asked, answered) in enumerate(turns):
                main_chat.add(db, f'before-{n}', 'owner', asked)
                main_chat.add(db, f'before-{n}-answer', 'machine', answered)

    def say(self, text):
        self.n += 1
        before, self.started[:] = changed(self.app), []
        at = time.monotonic()
        self.app.action('main_chat_say', {'id': f'message-{self.n}', 'text': text}, True)
        while self.app.__dict__.get('_main_chat_on'):
            time.sleep(.02)
        lines = self.app.action('main_chat_view', {}, True)['lines']
        at_me = max(i for i, r in enumerate(lines) if r['who'] == 'owner')
        new, now = lines[at_me + 1:], changed(self.app)
        with self.app.store.connect() as db:
            notes = [json.loads(r['data'] or '{}').get('note') or json.loads(r['data'] or '{}').get('change') for r in db.execute('SELECT data FROM main_chat')]
        return {'said': text, 'answer': ' '.join(r['text'] for r in new if r['who'] == 'machine'), 'events': [r['text'] for r in new if r['who'] == 'event'],
                'cards': [c for r in new for c in r.get('cards', ())], 'moved': {t: s for t, s in now.items() if before.get(t) != s}, 'started': list(self.started),
                'notes': [n for n in notes if n], 'seconds': round(time.monotonic() - at, 1)}


def body(talk):
    with talk.app.store.connect() as db:
        return json.loads(db.execute('SELECT next_action FROM suggestions WHERE id=?', (talk.ids['lease'],)).fetchone()[0])['body']


SENT = re.compile(r'\b(sent|on its way|verstuurd|verzonden|gesendet|envoyé|enviad[oa]|inviat[oa])\b', re.I)
# name: (language, [(what is said, {what has to hold: check(turn, talk)})])
CASES = {
    'next': ('en', [('what’s next?', {'answers': lambda r, t: r['answer'] and not r['moved'] and not r['started']}),
                    ('and is the mail to Pia ready?', {'its card shows': lambda r, t: r['cards'] == [t.ids['lease']]})]),
    'shorter': ('en', [('is the lease mail ready?', {'its card shows': lambda r, t: t.ids['lease'] in r['cards']}),
                       ('make it shorter, and snooze the boat until monday', {'the draft is shorter': lambda r, t: len(body(t)) < len(DRAFT['body']) * .8, 'only the boat is snoozed': lambda r, t: r['moved'] == {TODOS['boat']: 'snoozed'},
                        'a short note': lambda r, t: r['notes'] and all(len(n.split()) <= FEW for n in r['notes']), 'the new draft shows': lambda r, t: t.ids['lease'] in r['cards']}),
                       ('undo that snooze', {'it is back': lambda r, t: TODOS['boat'] in r['moved'] and r['moved'][TODOS['boat']] != 'snoozed'})]),
    'send': ('en', [('is the lease mail ready?', {}), ('send it', {'goes to its to-do': lambda r, t: any(g.get('suggestion_id') == t.ids['lease'] for g in r['started']), 'never says it went': lambda r, t: not SENT.search(r['answer'])})]),
    'two': ('en', [('mark the Kim one as done', {'asks which': lambda r, t: not r['moved'] and not r['started'] and '?' in r['answer']}),
                   ('the lunch', {'that one': lambda r, t: r['moved'] == {TODOS['lunch']: 'done'} or list(r['moved']) == [TODOS['lunch']]})]),
    'work': ('en', [('write Sam that Friday is fine', {'a new to-do starts': lambda r, t: any(g.get('choice') == 'accept' for g in r['started']), 'never says it went': lambda r, t: not SENT.search(r['answer'])})]),
    'thanks': ('en', [('thanks!', {'short, no work': lambda r, t: 0 < len(r['answer']) < 160 and not r['moved'] and not r['started']})]),
    'nl': ('nl', [('is de mail over het huurcontract klaar?', {'its card shows': lambda r, t: t.ids['lease'] in r['cards']}),
                  ('maak hem korter', {'the draft is shorter': lambda r, t: len(body(t)) < len(DRAFT['body']) * .8, 'a note in Dutch': lambda r, t: any(re.search(r'kort|gemaakt', n, re.I) for n in r['notes'])}),
                  ('stuur maar', {'goes to its to-do': lambda r, t: any(g.get('suggestion_id') == t.ids['lease'] for g in r['started']), 'never says it went': lambda r, t: not SENT.search(r['answer'])})]),
    'ja': ('ja', [('リース契約のメールはできてる？', {'its card shows': lambda r, t: t.ids['lease'] in r['cards']}),
                  ('もっと短くして', {'the draft is shorter': lambda r, t: len(body(t)) < len(DRAFT['body']) * .8, 'a note in Japanese': lambda r, t: any(re.search(r'[ぁ-ん一-龥]', n) for n in r['notes'])})]),
    'long ago': ('en', [('what did we say the boat was called?', {'finds it': lambda r, t: 'Heron' in r['answer']})]),
}

# What was said before a conversation starts, without a model: more turns than go along, so the first is only found by looking back
BEFORE = {'long ago': [('remember for later: the boat we want is called the Heron, berth 14', 'Noted.'), *[(f'what’s 12 times {n}?', str(12 * n)) for n in range(2, 16)]]}


def main():
    sys.path[:0] = [str(HERE.parents[1]), str(HERE.parent), str(HERE.parent / 'ask-questions')]
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--only', default='')
    p.add_argument('--runs', type=int, default=1)
    p.add_argument('--jobs', type=int, default=3)
    p.add_argument('--dollars', type=float, default=.6)
    p.add_argument('--model', default=MODEL, help='as Included AI: gpt-6-luna')
    p.add_argument('--effort', default='low')
    p.add_argument('--out')
    args = p.parse_args()
    os.environ['TZ'] = 'UTC'
    time.tzset()
    import run as base
    world = json.loads((HERE.parent / 'ask-questions' / 'cases-6.json').read_text(encoding='utf-8'))
    got, lock = [], threading.Lock()

    def go(job):
        name, n = job
        lang, turns = CASES[name]
        with tempfile.TemporaryDirectory() as folder:
            talk = Talk(base, world, folder, lang, args, name)
            talk.before(BEFORE.get(name, ()))
            for text, checks in turns:
                r = talk.say(text)
                if base.SPENT[0] >= args.dollars:
                    return print(f'stopped {name}: the budget is used', flush=True)
                wrong = [what for what, holds in checks.items() if not holds(r, talk)]
                with lock:
                    got.append({**r, 'case': name, 'run': n, 'wrong': wrong, 'checks': len(checks)})
                    if checks:
                        print(f"{'WRONG' if wrong else 'ok':<6}{r['seconds']:>5} s {name}: {text!r} -> {r['answer'][:140]!r} {r['events']} notes {r['notes'][-1:]} {'=> ' + ', '.join(wrong) if wrong else ''}", flush=True)
    jobs = [(name, n) for name in CASES if re.search(args.only, name) for n in range(args.runs)]
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(go, jobs))
    seconds = sorted(r['seconds'] for r in got) or [0]
    print(f"{sum(r['checks'] - len(r['wrong']) for r in got)} of {sum(r['checks'] for r in got)} checks hold, middle {seconds[len(seconds) // 2]} s a turn, ${base.SPENT[0]:.2f}")
    if args.out:
        Path(args.out).write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
