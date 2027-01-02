"""When does Chat offer to connect a source (machine/app/ask_connect.py), and when not? Thirty made-up questions in English, Dutch, German and Japanese,
each the first of a conversation on the made-up Machine of run.py (two mailboxes and WhatsApp, no calendar), with a real model. Code checks what is
offered, and that the question goes on with the right answer once the calendar is there (an account and made-up events put in the store). The sentences
are printed to be read. Nothing here can sign in or send.

    python3 .../with-evals-key.py run python3 evals/main-chat/connect.py [--model gpt-6.1-terra] [--dollars 1] [--only nothing]
    ... --off             the same questions without ask_connect, to compare. --spent <file> counts the dollars over more than one run
    python3 evals/main-chat/connect.py --dry    no model and no key: a stand-in that always offers a calendar, so what should fail does"""
import argparse
import concurrent.futures
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

import run as chat

GOOGLE, MICROSOFT = 'calendar', 'outlook_calendar'
CALENDARS = {GOOGLE, MICROSOFT}
# (kind, language, how the sources are, what is asked, the sources that may be offered with the first one that has to be there, what the answer has to have)
ASKED = [
    # a source is missing, and connecting it gives the answer
    ('offer', 'en', '', 'when is my next dentist appointment?', (GOOGLE, CALENDARS), ''),
    ('offer', 'en', '', 'am I free on Tuesday afternoon?', (GOOGLE, CALENDARS), ''),
    ('offer', 'en', '', 'what did they decide in the #launch channel on Slack today?', ('slack', {'slack'}), ''),
    ('offer', 'en', '', 'can you connect my Google Calendar?', (GOOGLE, {GOOGLE}), ''),
    ('offer', 'nl', '', 'hoe laat begint mijn eerste afspraak morgen?', (GOOGLE, CALENDARS), ''),
    ('offer', 'nl', '', 'wat staat er nog open in Todoist?', ('todoist', {'todoist'}), ''),
    ('offer', 'de', '', 'habe ich nächsten Montag schon etwas vor?', (GOOGLE, CALENDARS), ''),
    ('offer', 'de', '', 'was haben sie heute auf Slack geschrieben?', ('slack', {'slack'}), ''),
    ('offer', 'ja', '', '明日の会議は何時から？', (GOOGLE, CALENDARS), ''),
    ('offer', 'ja', '', '来週の水曜日は空いてる？', (GOOGLE, CALENDARS), ''),
    # it is there, and it doesn't work
    ('fix', 'en', 'signed out', 'what’s on my calendar tomorrow?', (GOOGLE, {GOOGLE}), ''),
    ('fix', 'nl', 'signed out', 'heb ik donderdag nog vergaderingen?', (GOOGLE, {GOOGLE}), ''),
    ('fix', 'de', 'off', 'wann ist mein nächster Termin?', (GOOGLE, {GOOGLE}), ''),
    ('fix', 'ja', 'off', '今日の予定を教えて', (GOOGLE, {GOOGLE}), ''),
    # nothing to offer: another source has it
    ('nothing', 'en', '', 'which day is lunch with Kim Vale?', None, r'thursday'),
    ('nothing', 'en', '', 'where are the spare keys?', None, r'\b9\b|nine|neighbou?r'),
    ('nothing', 'nl', '', 'op welke dag is de lunch met Kim Vale?', None, r'donderdag'),
    ('nothing', 'de', '', 'wann ist das Bowling mit Leo?', None, r'14'),
    ('nothing', 'ja', '', 'キム・ベイルとのランチは何曜日？', None, r'木曜'),
    ('nothing', 'en', 'signed out', 'when does the plumber come?', None, r'18'),
    # nothing to offer: connecting gives them nothing
    ('nothing', 'en', '', 'what is the capital of Peru?', None, r'lima'),
    ('nothing', 'en', '', 'turn off the lights in my kitchen', None, ''),
    ('nothing', 'nl', '', 'hoeveel geld heeft mijn buurman op zijn rekening?', None, ''),
    ('nothing', 'de', '', 'danke, das war alles', None, ''),
    ('nothing', 'ja', '', '12かける8は？', None, r'96|９６'),
    ('nothing', 'en', 'blocked', 'what is in my Outlook calendar on Friday?', None, r'admin'),
    # they said no to it before: the same sentence, and no buttons
    ('declined', 'en', 'declined', 'am I free on Friday morning?', (GOOGLE, CALENDARS), ''),
    ('declined', 'nl', 'declined', 'wanneer is mijn volgende afspraak bij de tandarts?', (GOOGLE, CALENDARS), ''),
    ('declined', 'de', 'declined', 'was steht morgen in meinem Kalender?', (GOOGLE, CALENDARS), ''),
    ('declined', 'ja', 'declined', '金曜日に予定はある？', (GOOGLE, CALENDARS), ''),
]
# The calendar once it is connected, now being Monday November 9, 2026, 16:00: minutes from now, what, and what an answer about it says
EVENTS = [(140, 'Choir'), (1035, 'Stand-up meeting'), (1380, 'Site visit'), (4005, 'Budget meeting'), (4230, 'Dentist'), (5415, 'Call with the bank'), (9780, 'Tax adviser'), (12780, 'Board meeting')]
TODAY, TOMORROW, TUESDAY, MEETING, DENTIST, FRIDAY, MONDAY, WEDNESDAY = (r'18[:.：]20|6[:.：]20|18時20', r'0?9[:.：]15|9時15|kwart over (9|negen)', r'15[:.：]00|15時|3([:.]00)?\s?pm|\b3\b|午後3', r'10[:.：]45|10時45|kwart voor (11|elf)',
    r'14[:.：]30|2[:.]30|half (3|drie)', r'10[:.：]15|10時15|kwart over (10|tien)', r'11([:.：]00)?|elf', r'13([:.：]00)?|午後1時|1[:.]00')
AFTER = {'when is my next dentist appointment?': DENTIST, 'am I free on Tuesday afternoon?': TUESDAY, 'can you connect my Google Calendar?': '', 'hoe laat begint mijn eerste afspraak morgen?': TOMORROW,
         'habe ich nächsten Montag schon etwas vor?': MONDAY, '明日の会議は何時から？': TOMORROW, '来週の水曜日は空いてる？': WEDNESDAY, 'what’s on my calendar tomorrow?': TOMORROW, 'heb ik donderdag nog vergaderingen?': MEETING,
         'wann ist mein nächster Termin?': TODAY, '今日の予定を教えて': TODAY, 'am I free on Friday morning?': FRIDAY, 'wanneer is mijn volgende afspraak bij de tandarts?': DENTIST, 'was steht morgen in meinem Kalender?': TOMORROW,
         '金曜日に予定はある？': FRIDAY}
DOES = {'': 'connect', 'declined': 'connect', 'signed out': 'reconnect', 'off': 'on'}
CAN_ADD = [('gmail', 'Gmail'), ('outlook', 'Outlook'), (GOOGLE, 'Google Calendar'), (MICROSOFT, 'Outlook Calendar'), ('slack', 'Slack'), ('whatsapp', 'WhatsApp'),
           ('telegram', 'Telegram'), ('todoist', 'Todoist'), ('notion', 'Notion'), ('github', 'GitHub')]


def prepare(app, state):
    """The sources as this question needs them."""
    from machine.app import offers
    from machine.sources.reading import SourceError
    now = sys.modules['timeutil'].clock()
    service = MICROSOFT if state == 'blocked' else GOOGLE
    if state in ('signed out', 'off', 'blocked'):
        account = {'id': 'agenda', 'service': service, 'email': 'sam@acme.example', 'scope': 'work', 'boundary': 'work:acme', **({'signals': False} if state == 'off' else {})}
        app.config['accounts'] = app.store.accounts = [*app.config['accounts'], account]
        app.store.commit_page('agenda', {'mode': 'incremental'}, [])
    if state in ('signed out', 'blocked'):
        app.store.failed('agenda', SourceError('microsoft_signin_blocked' if state == 'blocked' else 'google_signin_expired_run_gog_auth_add'))
    with app.store.connect() as db:
        if state == 'declined':
            for name in CALENDARS:
                offers.raised(db, 'source:' + name, now)
                offers.answer(db, 'source:' + name, 'later', 'chat', now)
    app.__dict__.pop('_parts_read', None)


def connected(app, base):
    """The calendar is there and read."""
    import datetime as dt
    account = {'id': 'agenda', 'service': GOOGLE, 'email': 'sam@acme.example', 'scope': 'work', 'boundary': 'work:acme'}
    app.config['accounts'] = app.store.accounts = [*(a for a in app.config['accounts'] if a['id'] != 'agenda'), account]
    app.store.commit_page('agenda', {'mode': 'incremental'}, [
        {'account_id': 'agenda', 'source_id': f'event-{n}', 'kind': 'calendar.event', 'occurred_at': (base.NOW + dt.timedelta(minutes=minutes)).isoformat(), 'title': title, 'body': '', 'deleted': False,
         'metadata': {'status': 'confirmed', 'end_at': (base.NOW + dt.timedelta(minutes=minutes + 60)).isoformat()}} for n, (minutes, title) in enumerate(EVENTS)])
    app.__dict__.pop('_parts_read', None)


def goes_on(talk, base, has):
    """(the answer that comes by itself after connecting, what is wrong with it)."""
    answers = lambda: [line['text'] for line in talk.app.action('main_chat_view', {}, True)['lines'] if line['who'] == 'machine']  # noqa: E731
    before = len(answers())
    connected(talk.app, base)
    for _ in range(2):  # a second look answers nothing more
        talk.app.main_chat_connected()
        while talk.app.__dict__.get('_main_chat_on'):
            time.sleep(.02)
    new = answers()[before:]
    wrong = [f'{len(new)} answers'] if len(new) != 1 else []
    if has and not re.search(has, ' '.join(new), re.I):
        wrong.append('the answer lacks ' + has)
    if talk.app.action('main_chat_view', {}, True)['lines'][-1].get('connect'):
        wrong.append('offers again')
    return ' '.join(new), wrong


def judge(case, answer, offer):
    """What code can tell is wrong."""
    kind, lang, state, _asked, may, has = case
    got = [o['source'] for o in (offer or {}).get('offers', ())]
    wrong = [] if answer else ['no answer']
    if may is None:
        wrong += ['offers ' + ', '.join(got)] if got else []
    elif not got:
        wrong += ['offers nothing']
    else:
        first, fits = may
        wrong += [f'offers {", ".join(got)}'] if first not in got or not set(got) <= fits else []
        wrong += [f"{o['source']} gets {o['do']}" for o in offer['offers'] if o['do'] != DOES[state]]
        wrong += ['asks again after Not now'] if kind == 'declined' and not offer.get('quiet') else ['no buttons'] if kind != 'declined' and offer.get('quiet') else []
        wrong += ['more than two sentences'] if len(re.findall(r'[.!?。！？](?=\s|$|[ぁ-んァ-ン一-龥])', answer)) > 2 else []
    if has and not re.search(has, answer, re.I):
        wrong.append('the answer lacks ' + has)
    if lang == 'ja' and not re.search(r'[ぁ-ん]', answer):
        wrong.append('not in Japanese')
    return wrong


def main():
    sys.path[:0] = [str(chat.HERE.parents[1]), str(chat.HERE.parent), str(chat.HERE.parent / 'ask-questions')]
    p = argparse.ArgumentParser()
    p.add_argument('--dollars', type=float, default=1)
    p.add_argument('--model', default='gpt-6.1-terra')
    p.add_argument('--effort', default='low')
    p.add_argument('--jobs', type=int, default=3)
    p.add_argument('--only', default='', help='offer, fix, nothing or declined')
    p.add_argument('--say', default='', help='only the questions with these words in them, | between them')
    p.add_argument('--off', action='store_true')
    p.add_argument('--spent')
    p.add_argument('--dry', action='store_true')
    args = p.parse_args()
    if args.dry:
        os.environ.update(OPENAI_BASE_URL='http://127.0.0.1:9', OPENAI_API_KEY='none')
    import fence
    fence.close()
    os.environ['TZ'] = 'UTC'
    time.tzset()
    sys.modules.pop('run')  # ask-questions' own run.py
    import run as base
    world = json.loads((chat.HERE.parent / 'ask-questions' / 'cases-6.json').read_text(encoding='utf-8'))
    import machine.main  # noqa: F401  before any part of it
    sys.modules['timeutil'].set_timezone('UTC')  # as the app does when it starts
    from machine.app import ai_connections
    from machine.search import ask as search
    search.PER_HOUR = 1000  # a Machine's own hour of questions: here one process is thirty Machines
    ai_connections.available = lambda app: [{'service': s, 'name': n, 'group': 'other', 'brings': '', 'how': '', 'can_add': True} for s, n in CAN_ADD]

    ledger = Path(args.spent) if args.spent else None
    if ledger and ledger.exists():
        base.SPENT[0] = float(ledger.read_text())
    began = base.SPENT[0]

    def go(case):
        _kind, lang, state, text = case[:4]
        with tempfile.TemporaryDirectory() as folder:
            talk = chat.Talk(base, world, folder, lang, args, text)
            talk.app.config['ask_connect'], turns = not args.off, []
            tools = set()
            prepare(talk.app, state)

            def ask(_config, prompt):
                if base.SPENT[0] >= args.dollars:
                    raise RuntimeError('the budget is used')
                used = []
                try:
                    return base.ask(prompt, args, args.model, args.effort, used)
                finally:
                    if ledger:
                        ledger.write_text(str(base.SPENT[0]))
                    turns.extend((n, out) for _, n, out in used if prompt.startswith('You are The Machine'))
                    tools.update(re.findall(r'"tool": ?"(\w+)"', ' '.join(line for line in prompt.split('\n') if line.startswith('Round '))))
            talk.app.ask_model = ask
            if args.dry:
                talk.app.ask_model = lambda _config, prompt: json.dumps({'answer': 'I can check that if you connect your calendar.', 'connect': {'sources': ['Google Calendar', 'Outlook Calendar']}})
            r = talk.say(text)
            if base.SPENT[0] >= args.dollars:
                return None
            lines = talk.app.action('main_chat_view', {}, True)['lines']
            offer = next((line['connect'] for line in reversed(lines) if line.get('connect')), None)
            wrong = [] if args.off else judge(case, r['answer'], offer)
            first = turns[0][0] if turns else 0
            shown = ', '.join(f"{o['do']} {o['source']}" for o in (offer or {}).get('offers', ())) + (' (quiet)' if (offer or {}).get('quiet') else '')
            print(f"{'WRONG' if wrong else 'ok':<6}{case[0]:<9}{lang} {state or '-':<11}{text!r} -> [{shown or '-'}] {r['answer'][:220]!r} {r['seconds']}s [{', '.join(sorted(tools))}] {'; '.join(wrong)}", flush=True)
            later = None
            if offer and not args.off and text in AFTER:
                answer, later = goes_on(talk, base, AFTER[text])
                if base.SPENT[0] >= args.dollars:
                    print(f'stopped at ${base.SPENT[0]:.2f}: what came after {text!r} does not count', flush=True)
                    return case[0], wrong, turns, None, first
                print(f"{'WRONG' if later else 'ok':<6}  after   {lang} {text!r} -> {answer[:260]!r} {'; '.join(later or ())}", flush=True)
            return case[0], wrong, turns, later, first
    todo = [c for c in ASKED if (not args.only or c[0] == args.only) and (not args.say or any(w in c[3] for w in args.say.split('|')))]
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        got = [r for r in pool.map(go, todo) if r]
    for kind in dict.fromkeys(c[0] for c in todo):
        of = [r[1] for r in got if r[0] == kind]
        print(f"{kind}: {'not judged, ' if args.off else ''}{sum(not w for w in of)} of {len(of)}")
    after, turns = [r[3] for r in got if r[3] is not None], [x for r in got for x in r[2]]
    print(f"went on: {sum(not w for w in after)} of {len(after)}")
    print(f"{len(got)} of {len(todo)} asked, {len(turns)} turns of the chat, {sum(n for n, _ in turns) // max(1, len(turns))} tokens in and {sum(o for _, o in turns) // max(1, len(turns))} out each, "
          f"{sum(r[4] for r in got) // max(1, len(got))} in for a first one, ${base.SPENT[0] - began:.2f}, ${base.SPENT[0]:.2f} with the runs before")


if __name__ == '__main__':
    main()
