"""The Machine's own Telegram bot (machine/app/telegram_taps.py, telegram_chat.py, machine/delivery/) with the app killed at every point, and with a
Telegram that is slow, refuses, is away or has another reader (tests/telegram_rig.py). Nothing the owner writes is lost, nothing is answered or
done twice, and a yes counts for exactly the draft that was shown. ALL=1 kills at each point and tries all trouble with everything (ten
minutes); without it some of both."""
import contextlib
import json
import os
import re
import signal
import tempfile
import time
import unittest
from pathlib import Path

import telegram_rig as rig
import test_ux as ux
from machine import main as machine_main
from machine.delivery import telegram_bot as bot

ALL = bool(os.environ.get('ALL'))
QUIET = .5   # seconds nothing happens before a scenario is over, once the app has read Telegram and owes no answer (Case.busy)
GOING = 2    # the same while an answer is on its way: it may stay so for good, when Telegram's word on it never came
MOST = 60    # and how long one may take (a busy test server gives this program a core only now and then)
DRAFT = 'Friday at ten works. ALPHA'
MISSING = re.compile(r'lost: .* 0x|0 mails|0 answers|asked 0x')


class Case:
    """One made-up Machine and its Telegram."""

    def __init__(self, kind='own'):
        self.folder = tempfile.TemporaryDirectory(prefix='telegram-killed-')
        self.root = Path(self.folder.name)
        self.address, self.close = rig.telegram()
        self.pid, self.update, self.number, self.polls = None, 0, 200, 0
        self.token = rig.OURS if kind == 'own' else rig.THEIRS
        settings = self.root / 'openclaw.json'
        settings.write_text(json.dumps({'channels': {'telegram': {'botToken': rig.THEIRS}}}))
        self.config = {'telegram_owner': rig.OWNER, 'accounts': [{'id': 'work', 'email': 'pat@larkspur.example', 'client': 'existing', 'service': 'gmail', 'transport': 'gog', 'boundary': 'work:larkspur'}],
                       'dashboard_host': 'machine.example', 'database': str(self.root / 'events.sqlite'), 'openclaw_config': str(settings), 'delivery_enabled': True,
                       'chat_reactions': False, 'prompt_receipts': str(self.root / 'receipts'), 'openclaw_state': str(self.root / 'native.sqlite')}
        if kind == 'own':
            self.connect_own()
        else:
            self.config.update(telegram_direct=True, openclaw_off=True)
        self.store = machine_main.Store(self.root / 'events.sqlite')
        self.store.commit_page('work', {}, [ux.event()])
        self.sid = self.store.suggest('task', 'Answer Robin about Friday', 'I can draft this.', [1])['id']
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO deliveries(suggestion_id,status,message_id,shown_drafts,updated_at) VALUES(?,'sent','40','{\"40\":\"\"}',?)", (self.sid, machine_main.now()))

    def connect_own(self):
        file = self.root / 'telegram-bot.key'
        file.write_text(json.dumps({'token': rig.OURS, 'id': '67890', 'name': 'larkspur_todo_bot', 'title': 'Larkspur To-dos'}))
        file.chmod(0o600)
        self.token = rig.OURS

    # what the owner does
    def message(self, **what):
        self.update, self.number = self.update + 1, self.number + 1
        return {'update_id': self.update, 'message': {'message_id': self.number, 'date': 4102444800, 'from': {'id': int(rig.OWNER)}, 'chat': {'id': int(rig.OWNER)}, **what}}

    def tap(self, does, message=40, tap=None):
        self.update += 1
        return {'update_id': self.update, 'callback_query': {'id': tap or str(900 + self.update), 'data': bot.mark(f'assistant:{self.sid}:{does}'), 'from': {'id': int(rig.OWNER)},
                                                            'message': {'message_id': message, 'chat': {'id': int(rig.OWNER)}}}}

    def gives(self, *updates, faults=()):
        rig.control(self.address, news={self.token: list(updates)}, faults=[list(f) for f in faults])

    # the app
    def start(self, kill=0):
        self.polls = self.polled()
        self.pid = rig.start(self.root, self.address, self.config, kill)

    def ended(self):
        """Its exit code once it ended by itself, else None."""
        if self.pid:
            pid, status = os.waitpid(self.pid, os.WNOHANG)
            if pid:
                self.pid = None
                return os.waitstatus_to_exitcode(status)
        return None

    def kill(self):
        if self.pid:
            with contextlib.suppress(ProcessLookupError):
                os.kill(self.pid, signal.SIGKILL)
            os.waitpid(self.pid, 0)
            self.pid = None

    def seen(self):
        found = rig.control(self.address)
        return found['bots'].get(self.token) or {'news': [], 'messages': {}}, len([c for c in found['calls'] if c[1] != 'getUpdates'])

    def polled(self):
        return rig.control(self.address)['calls'].count([self.token, 'getUpdates'])

    def busy(self):
        """On a busy computer a silence says little: the app may not have read anything since its start, or still have a message to answer."""
        return self.polled() == self.polls or bool(self.rows("SELECT 1 FROM telegram_said WHERE machine_wrote IS NULL OR state IN ('owed','cut')"))

    def going(self):
        return bool(self.rows("SELECT 1 FROM telegram_said WHERE state IN ('sending','unsure')"))

    def settled(self):
        """Until nothing happens any more: 9 when it was killed first."""
        until, still, last = time.time() + MOST, time.time(), None
        while time.time() < until:
            if (code := self.ended()) is not None:
                return code
            points = (self.root / 'points').stat().st_size if (self.root / 'points').exists() else 0
            mine, calls = self.seen()
            now = (points, calls, len(mine['news']))
            if now != last:
                last, still = now, time.time()
            elif time.time() - still > QUIET and not mine['news'] and not self.busy() and (time.time() - still > GOING or not self.going()):
                return None
            time.sleep(.03)
        raise AssertionError('it never became quiet')

    def later(self):
        """Some minutes pass: what was going out as the app ended is old now, and what waits to be tried again may go."""
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET updated_at='2026-01-01T00:00:00+00:00',edit_retry_at=NULL WHERE status IN ('sending','queued')")
            db.execute("UPDATE feedback_prompts SET updated_at='2026-01-01T00:00:00+00:00',retry_at=NULL WHERE status NOT IN ('sent','cancelled')")

    def unsure(self):
        """Whether something ended as "may have gone": the app was cut off while the one request was on its way, and nothing can tell
        whether Telegram or the mail service has it. It is never sent again, and only then may it be missing."""
        return bool(self.rows("SELECT 1 FROM telegram_said WHERE state IN ('sending','cut','unsure') UNION ALL SELECT 1 FROM deliveries WHERE status='uncertain' "
                              "UNION ALL SELECT 1 FROM feedback_prompts WHERE status='uncertain' UNION ALL SELECT 1 FROM action_jobs WHERE status IN ('sending','uncertain')"))

    # what came of it
    def said(self):
        return [m.get('text') or '' for number, m in sorted(self.seen()[0]['messages'].items(), key=lambda kv: int(kv[0])) if int(number) > 100]

    def rows(self, query, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(query, args)]

    def decided(self):
        return [r[0] for r in self.rows('SELECT choice FROM decisions ORDER BY rowid')]

    def mails(self):
        return rig.lines(self.root / 'mail')

    def done(self):
        self.kill()
        self.close()
        self.folder.cleanup()


def times(words, said, wanted=1):
    found = sum(words in s for s in said)
    return [] if found == wanted else [f'{"lost" if found < wanted else "twice"}: "{words}" {found}x, wanted {wanted}']


# ---------------------------------------------------------------- the scenarios: before the app runs, and what is wrong after
def question(case):
    case.gives(case.message(text='What about ALPHA?'))
    return lambda: times('Answer to ALPHA', case.said())


def two_messages(case):
    case.gives(case.message(text='What about ALPHA?'))
    follow = case.message(text='And what about BRAVO?')

    def meanwhile():
        time.sleep(.12)
        case.gives(follow)

    def wrong():
        said = case.said()
        both = sum('Answer to' in s for s in said)
        return times('Answer to BRAVO', said) + ([] if both in (1, 2) else [f'{both} answers'])  # sent together they are one question
    wrong.meanwhile = meanwhile
    return wrong


def photo(case):
    case.gives(case.message(photo=[{'file_id': 'photo/1.jpg', 'file_size': 9}], caption='What is in this?'))
    return lambda: times('Answer to', case.said())


def voice(case):
    case.gives(case.message(voice={'file_id': 'voice/1.oga'}))
    return lambda: times('Answer to SOUND', case.said())


def work(case):
    case.gives(case.message(text='Please BOOK a table'))
    return lambda: times('On it', case.said()) + ([] if len(case.rows("SELECT id FROM suggestions WHERE id<>?", case.sid)) == 1 else ['not one to-do']) \
        + ([] if case.decided().count('accept') == 1 else [f'decided {case.decided()}'])


def thanks(case):
    case.gives(case.message(text='thanks'))
    return lambda: times('welcome', case.said())


def do_it(case):
    case.gives(case.tap('accept'))
    return lambda: ([] if case.decided() == ['accept'] else [f'decided {case.decided()}']) + told_wrong(case)


def snooze(case):
    case.gives(case.tap('snooze'), case.tap('snooze_2h'))
    return lambda: ([] if case.decided() == ['snooze'] else [f'decided {case.decided()}']) + told_wrong(case)


def undo(case):
    case.store.decide(case.sid, 'complete', '', 'before', 'dashboard')
    case.gives(case.tap('undo'))
    return lambda: ([] if case.decided() == ['complete', 'undo'] else [f'decided {case.decided()}']) + told_wrong(case)


def told_wrong(case):
    return [f'said: {s}' for s in case.said() if 'nothing was done' in s or 'not saved' in s]


def drafted(case):
    """A draft that the message shows whole, with its Send."""
    case.store.decide(case.sid, 'accept', '', 'ahead', 'dashboard')
    app = object.__new__(machine_main.App)
    app.store, app.config = case.store, case.config
    app.action('prepare', {'suggestion_id': case.sid, 'body': 'The reply is ready.', 'next_action': {'kind': 'email', 'account_id': 'work', 'to': ['robin@example.com'],
                                                                                                     'subject': 'Friday', 'body': DRAFT}})
    row = case.store.snapshot([])['suggestions'][0]
    with case.store.connect() as db:
        db.execute("UPDATE deliveries SET status='sent',reminder=0,needs_edit=0,shown_drafts=?", (json.dumps({'40': row['next_action']['revision']}),))
    (case.root / 'mail-on').touch()
    return row['next_action']['revision']


def sent_once(case):
    mails = case.mails()
    return ([] if [m['body'] for m in mails] == [DRAFT] else [f'{len(mails)} mails: {[m["body"] for m in mails]}']) + [f'said: {s}' for s in case.said() if 'Nothing was sent:' in s or 'nothing was' in s]


def send(case):
    revision = drafted(case)
    case.gives(case.tap(f'confirm_{revision}_r'))
    return lambda: sent_once(case)


def change(case):
    """Change, the question it asks, and the answer to it in words."""
    (case.root / 'mail-on').touch()
    case.gives(case.tap('other'))
    state = {}

    def questions():  # one that is asked again after a refusal goes without the open keyboard
        return [n for n, m in case.seen()[0]['messages'].items() if 'What would you like instead?' in (m.get('text') or '')]

    def then():
        if 'sent' not in state:
            asked = questions()
            if asked:
                state['sent'] = True
                case.gives(case.message(text='Make it shorter', reply_to_message={'message_id': int(asked[-1])}))
                return True
        return False

    def wrong():
        asked = questions()
        return ([] if len(asked) == 1 else [f'asked {len(asked)}x']) + ([] if case.decided() == ['other'] or not asked else [f'decided {case.decided()}'])
    wrong.then = then
    return wrong


def new_to_do(case):
    with case.store.connect() as db:
        db.execute("UPDATE deliveries SET status='queued',message_id=NULL,shown_drafts='{}',updated_at='2026-01-01T00:00:00+00:00'")
        db.execute("UPDATE suggestions SET created_at='2026-01-01T00:00:00+00:00'")
    (case.root / 'mail-on').touch()
    return lambda: times('Answer Robin about Friday', case.said())


SCENARIOS = {f.__name__: f for f in (question, two_messages, photo, voice, work, thanks, do_it, snooze, undo, send, change, new_to_do)}


def run(name, kill=0, faults=(), kind='own', before=None):
    """(what is wrong at the end, the point it was killed at)."""
    case, at = Case(kind), None
    try:
        wrong = SCENARIOS[name](case)
        again = 3 if faults else 0  # times some minutes pass
        if faults:
            case.gives(faults=faults)
        if before:
            before(case)
        case.start(kill)
        if meanwhile := getattr(wrong, 'meanwhile', None):
            meanwhile()
        while True:
            code = case.settled()
            if code is not None:
                if code != 9 or not kill:
                    raise AssertionError(f'the app ended with {code}')
                at, kill = (case.root / 'points').read_text().splitlines()[-1], 0
                case.later()
                case.start()
                continue
            if (then := getattr(wrong, 'then', None)) and then():
                continue
            if again:
                case.later()
                again -= 1
                continue
            break
        found, until = wrong(), time.time() + MOST
        while time.time() < until and any(MISSING.match(f) for f in found) and not (at and case.unsure()):
            time.sleep(.1)  # a busy test server: what is still to come isn't lost
            found = wrong()
            if not found:
                time.sleep(QUIET)  # and doesn't come twice
                found = wrong()
        if at and case.unsure():
            found = [f for f in found if not MISSING.match(f)]
        return found, 'never' if kill else at
    finally:
        case.done()


class Killed(unittest.TestCase):
    """Each scenario once as it is, then killed at each point it passes; without ALL only at the fourth."""

    def everywhere(self, name):
        if not ALL:
            return self.assertEqual(run(name, 4)[0], [])
        found, _ = run(name)
        self.assertEqual(found, [], 'without a kill')
        kill = 1
        while True:
            with self.subTest(name, kill=kill):
                found, at = run(name, kill)
                if at == 'never':
                    return
                self.assertEqual(found, [], f'killed at {at}')
            kill += 1


class Troubled(unittest.TestCase):
    """A Telegram that is slow, refuses, is away or has another reader; buttons pressed twice and old ones; one bot after the other."""

    def case(self, kind='own'):
        case = Case(kind)
        self.addCleanup(case.done)
        return case

    def goes(self, case):
        self.assertIsNone(case.settled())

    def test_a_refusal_or_a_wait_loses_nothing(self):
        for name in ('question', 'voice', 'work', 'do_it', 'undo', 'send', 'change', 'new_to_do') if ALL else ('question',):
            for faults in ([['getUpdates', 3, 'code', 409]], [['getUpdates', 2, 'code', 429]], [['getUpdates', 2, 'code', 502]], [['sendMessage', 2, 'code', 429]],
                           [['editMessageText', 2, 'code', 429], ['editMessageReplyMarkup', 2, 'code', 429]], [['answerCallbackQuery', 1, 'code', 400]]):
                with self.subTest(name, faults=faults):
                    self.assertEqual(run(name, faults=faults)[0], [])

    def test_an_edit_that_takes_too_long_never_says_that_nothing_was_done(self):
        for name in ('do_it', 'undo', 'snooze', 'send') if ALL else ('snooze', 'send'):
            for how in ('slow', 'lost') if ALL else ('lost',):
                for method in ('editMessageText', 'editMessageReplyMarkup', 'answerCallbackQuery'):
                    with self.subTest(name, how=how, method=method):
                        self.assertEqual(run(name, faults=[[method, 1, how, 1]])[0], [])

    def test_an_answer_or_a_to_do_telegram_may_have_got_is_not_sent_again(self):
        for name in ('question', 'work', 'new_to_do'):
            with self.subTest(name):
                self.assertEqual(run(name, faults=[['sendMessage', 1, 'lost', 0]])[0], [])

    def test_ten_minutes_without_a_network(self):
        for name in ('question', 'voice', 'photo', 'new_to_do', 'change') if ALL else ('question', 'new_to_do'):
            for after in ('start', 'answer'):  # away from the start, or from the moment the answer is there
                with self.subTest(name, after=after):
                    case = self.case()
                    wrong = SCENARIOS[name](case)
                    if after == 'start':
                        (case.root / 'offline').touch()
                    else:
                        (case.root / 'offline-at').write_text('before sendMessage')
                    case.start()
                    time.sleep(2.5)
                    (case.root / 'offline-at').unlink(missing_ok=True)
                    (case.root / 'offline').unlink(missing_ok=True)
                    self.goes(case)
                    for _ in range(2):
                        case.later()
                        self.goes(case)
                    if (then := getattr(wrong, 'then', None)) and then():
                        self.goes(case)
                    self.assertEqual(wrong(), [])

    def test_an_answer_that_waits_for_the_network_goes_after_a_restart(self):
        case = self.case()
        wrong = question(case)
        (case.root / 'offline-at').write_text('before sendMessage')
        case.start()
        until = time.time() + MOST
        while not case.rows("SELECT 1 FROM telegram_said WHERE state='owed'") or not (case.root / 'offline').exists():  # it tried, and knows that it didn't go
            self.assertLess(time.time(), until)
            time.sleep(.02)
        case.kill()
        waits = bool(case.rows("SELECT 1 FROM telegram_said WHERE state='owed'"))  # else it was trying again just then
        (case.root / 'offline-at').unlink()
        (case.root / 'offline').unlink(missing_ok=True)
        case.start()
        self.goes(case)
        self.assertEqual(wrong() if waits else times('may not have reached you', case.said()), [])

    def test_an_answer_cut_off_on_its_way_is_not_sent_again_but_said(self):
        for how in ('lost', 'slow'):  # Telegram's word on it never came, or the app ended while it waited for that
            with self.subTest(how):
                case = self.case()
                case.gives(case.message(text='What about ALPHA?'), faults=[['sendMessage', 1, how, 3]])
                case.start()
                until = time.time() + MOST
                while how == 'slow' and not case.rows("SELECT 1 FROM telegram_said WHERE state='sending'"):
                    self.assertLess(time.time(), until)
                    time.sleep(.02)
                if how == 'slow':
                    case.kill()
                    case.start()
                while not any('may not have reached you' in s for s in case.said()):
                    self.assertLess(time.time(), until)
                    time.sleep(.05)
                self.goes(case)
                self.assertEqual(times('My answer to “What about ALPHA?” may not have reached you', case.said()), [])
                self.assertLessEqual(sum('Answer to ALPHA' in s for s in case.said()), 1)

    def test_a_button_pressed_twice_counts_once(self):
        for does in ('accept', 'complete', 'snooze_2h', 'dismiss_none'):
            with self.subTest(does):
                case = self.case()
                case.gives(case.tap(does), case.tap(does))
                case.start()
                self.goes(case)
                first = case.rows('SELECT id FROM decisions ORDER BY rowid LIMIT 1')[0]
                self.assertEqual(case.rows('SELECT decision_id FROM preparations'), [first] if does == 'accept' else [])  # one run, the first press's
                self.assertLessEqual(len(set(case.decided())), 1)
        case = self.case()
        revision = drafted(case)
        case.gives(*(case.tap(f'confirm_{revision}{end}') for end in ('', '_r', '')))
        case.start()
        self.goes(case)
        self.assertEqual([m['body'] for m in case.mails()], [DRAFT])

    def test_an_old_button_sends_nothing(self):
        """The draft was changed since: the message may still show the old words."""
        case = self.case()
        old = drafted(case)
        app = object.__new__(machine_main.App)
        app.store, app.config = case.store, case.config
        case.store.decide(case.sid, 'other', 'Shorter', 'again', 'dashboard')
        app.action('prepare', {'suggestion_id': case.sid, 'body': 'Shorter now.', 'next_action': {'kind': 'email', 'account_id': 'work', 'to': ['robin@example.com'], 'subject': 'Friday', 'body': 'Ten works.'}})
        case.gives(case.tap(f'confirm_{old}'), case.tap(f'confirm_{old}_r'), case.tap('accept', message=39))
        case.start()
        self.goes(case)
        self.assertEqual(case.mails(), [])
        self.assertNotIn('send', case.decided())

    def test_the_reader_waits_while_openclaw_reads_that_bot(self):
        """OpenClaw's own bot, read by us once it is off: what came meanwhile is taken, once, and what we took isn't there for OpenClaw again."""
        case = self.case('openclaw')
        (case.root / 'openclaw-runs').touch()
        case.gives(case.message(text='What about ALPHA?'))
        case.start()
        time.sleep(.6)
        self.assertEqual((case.said(), len(case.seen()[0]['news'])), ([], 1))
        (case.root / 'openclaw-runs').unlink()
        until = time.time() + MOST
        while not case.said() and time.time() < until:
            time.sleep(.02)
        self.goes(case)
        self.assertEqual(times('Answer to ALPHA', case.said()), [])

    def test_back_to_openclaw_right_after_a_message(self):
        """It is stopped, or OpenClaw comes back, while Telegram doesn't know yet that we have it: OpenClaw would answer it again."""
        for way in ('stop', 'openclaw-runs'):
            with self.subTest(way):
                case = self.case('openclaw')
                case.gives(case.message(text='thanks'), faults=[['getUpdates', 0, '', 0]])
                (case.root / 'at-news').write_text(way)
                case.start()
                until = time.time() + 3
                while time.time() < until and not case.said():
                    time.sleep(.02)
                time.sleep(.6)
                case.kill()
                case.start() if way == 'stop' and not case.said() else None
                until = time.time() + MOST
                while time.time() < until and (times('welcome', case.said()) or case.seen()[0]['news']):  # said, and Telegram knows we have it
                    time.sleep(.05)
                time.sleep(.6)  # and not once more
                self.assertEqual(times('welcome', case.said()), [])
                self.assertEqual(case.seen()[0]['news'], [])

    def test_from_openclaws_bot_to_ours_and_back(self):
        """With an update (a new start) in between: each to-do's message is in one bot, and no tap in the other one counts."""
        case = self.case('openclaw')
        case.gives(case.tap('snooze_2h'))
        case.start()
        self.goes(case)
        self.assertEqual(case.decided(), ['snooze'])
        case.kill()
        case.connect_own()
        with case.store.connect() as db:  # what the switch does (telegram_own_switch): the messages there are no longer ours
            from machine.delivery import deliver
            deliver.bot_changed(db, '2020-01-01')
        case.gives(case.tap('accept'), case.message(text='What about ALPHA?'))  # 40 is not a message of this bot
        case.start()
        self.goes(case)
        self.assertEqual((case.decided(), times('Answer to ALPHA', case.said())), (['snooze'], []))
        case.kill()
        (case.root / 'telegram-bot.key').unlink()
        with case.store.connect() as db:
            deliver.bot_changed(db, '2020-01-01')
        case.token = rig.THEIRS
        case.gives(case.message(text='What about BRAVO?'))
        case.start()
        self.goes(case)
        self.assertEqual((case.decided(), times('Answer to BRAVO', case.said())), (['snooze'], []))


for scenario in SCENARIOS:
    setattr(Killed, 'test_' + scenario, lambda self, name=scenario: self.everywhere(name))


if __name__ == '__main__':
    unittest.main()
