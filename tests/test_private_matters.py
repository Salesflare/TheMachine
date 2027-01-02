"""The owner's private matters (machine/learning/private_matters.py, flag `learn_private`): what is kept of their own and their closest
family's health, money, faith and love life, and that nothing takes one that isn't meant to. Made-up people; no model and no network."""
import ast
import json
import re
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import test_history_notes_channels as base
import test_learn_ai_chats as chats
import test_learn_older as older
from machine import owner_tools, talk_live
from machine.ai import records
from machine.app import ask_memory
from machine.app.recall import recall
from machine.app.status import compact_status
from machine.engine.tools import memory as memory_tools
from machine.knowledge import gbrain
from machine.graph import core as graph
from machine.learning import ai_learnings, corrections, history_notes, learn_older, loop as learning_loop, meal_needs, private_apart, private_matters, private_out, team_learnings
from machine.people import person_summary
from machine.projects import about
from machine.search import ask as search_ask
from machine.skills import learned as learned_skills
from machine.store import core
from machine.store.facts import private_fact
from machine.routines import goals, patterns

ROOT = Path(__file__).resolve().parent.parent
NUT, LOAN = 'You are allergic to walnutcanary.', 'In May 2026 you had a mortgagecanary of 1,450 a month; that may have changed since.'
FACTS = re.compile(r'\b(?:FROM|JOIN) facts\b')
NAMES_IT = re.compile(r"kind\s*(?:,'fact'\))?\s*(?:=|IN)\s*(?:'(?:fact|draft|private)'|\('fact','draft'\)|\?)|only_you IS NULL", re.I)

# Reads of `facts` that name no kind, per file: how many, and why none gives a private matter to a model or lets one leave the Machine. A new read names
# the kinds it takes ('fact', 'draft'); one that can't goes here with its reason.
UNNAMED = {
    'machine/app/card_chat.py': (2, "a to-do's chat, by its own decisions: a private matter comes from a message, never from a to-do"),
    'machine/app/prep_context.py': (1, 'a digest, to see that something changed'),
    'machine/app/retained_facts.py': (3, 'ids that changed (the texts come from Store.facts), and the words of ids it was given'),
    'machine/app/setup_card.py': (1, 'whether there is an import'),
    'machine/backup/core.py': (2, "the owner's own backup, by id"),
    'machine/change_log.py': (2, 'what the owner changed, for Undo'),
    'machine/connection_data.py': (2, 'deleting, by id'),
    'machine/export/experience_inspector.py': (1, 'one to-do of theirs, by its own decisions'),
    'machine/export/knowledge.py': (6, 'ids, and who wrote them: the texts are from Store.facts and its own kinds'),
    'machine/graph/core.py': (2, 'known facts by the ids it was given; every text a deleted person is named in, to delete it'),
    'machine/knowledge/gbrain.py': (1, 'only_you is left out (learnings)'),
    'machine/learning/alert_rules.py': (3, "by a to-do's decision, and by id"),
    'machine/learning/bring_in.py': (1, 'whether a text is there already'),
    'machine/learning/corrections.py': (2, 'by an id from its own list, which names the kinds'),
    'machine/learning/history_notes.py': (5, 'ended ones (never a private matter: it is replaced), by id, whether a text is there already, and an old ending taken off in place'),
    'machine/learning/history_untie.py': (1, 'those tied to a page by a pass: a private matter is on no page'),
    'machine/learning/kept_lessons.py': (3, 'by ids of lessons, checked for their kind right after'),
    'machine/learning/learn_older.py': (6, 'ids, for its counts and Undo'),
    'machine/learning/loop.py': (7, 'by an id from its own list, which names the kinds'),
    'machine/learning/source_quotes.py': (1, 'ids, to delete quotes'),
    'machine/learning/team_learnings.py': (6, '_TAUGHT leaves only_you out; counts; by an id it chose; what was set aside as private, to leave it out'),
    'machine/people/contact_facts.py': (1, 'by id'),
    'machine/people/fact_pairs.py': (3, 'by ids of a pair of facts on a page'),
    'machine/people/fact_sort.py': (2, 'facts on a page: a private matter is on none'),
    'machine/people/person_summary.py': (3, 'when a page changed, and by the id a summary cites'),
    'machine/projects/about.py': (4, 'by the id a page cites; which are only_you, to leave them out'),
    'machine/routines/goals.py': (1, 'its kind is in the clause it adds'),
    'machine/routines/what_changed.py': (1, "ids, to leave a removed note's message out"),
    'machine/skills/core.py': (1, 'notes that went into a skill'),
    'machine/store/facts.py': (32, 'by id, whether a text is there already, counts and links: each list of texts names its kinds'),
    'machine/store/row_sides.py': (3, 'sides, by id'),
    'machine/store/views.py': (6, 'the Learning page itself (the owner), and its counts'),
    'machine/store/voices.py': (1, 'which notes became a fact'),
    'machine/todos/recurring.py': (1, "skips every kind but 'fact' as it reads"),
    'machine/work_removal.py': (2, 'deleting, by id'),
}


def constants(path):
    """Every text in a file, an f-string as one with {} for its parts."""
    tree = ast.parse(path.read_text(encoding='utf-8'))
    inside = {id(v) for n in ast.walk(tree) if isinstance(n, ast.JoinedStr) for v in n.values}
    for n in ast.walk(tree):
        if isinstance(n, ast.JoinedStr):
            yield ''.join(v.value if isinstance(v, ast.Constant) else '{}' for v in n.values)
        elif isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in inside:
            yield n.value


def unnamed():
    out = {}
    for path in sorted((ROOT / 'machine').rglob('*.py')):
        n = sum(1 for text in constants(path) if FACTS.search(text) and 'SELECT' in text.upper() and not NAMES_IT.search(text))
        if n:
            out[str(path.relative_to(ROOT))] = n
    return out


class Everywhere(unittest.TestCase):
    def test_a_new_read_of_what_was_learned_names_its_kinds(self):
        self.assertEqual(unnamed(), {k: n for k, (n, _) in UNNAMED.items()},
                         "Name the kinds it takes (kind='fact', or kind IN ('fact','draft')); else say in UNNAMED why it gives no private matter away")


class Case(unittest.TestCase):
    event, model, facts, wa, new_app = base.Channels.event, base.Channels.model, base.Channels.facts, older.LearnOlder.wa, older.LearnOlder.new_app

    def setUp(self):
        older.LearnOlder.setUp(self)

    def keep(self, *texts):
        with self.store.connect() as db:
            learning_loop.ensure(db)
            return [private_fact(db, text, 'money' if 'mortgage' in text else 'health', 900 + n, '2026-05-01', text, 'history:email') for n, text in enumerate(texts)]

    def sql(self, sql, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql, args)]

    def card(self, area, title='Book a table at the walnutcanary mortgagecanary place', **more):
        event = self.event('wa', 'whatsapp.message', 1, f'About {area} {title}', {'chat_name': 'Ann', 'chat_id': older.WALTER, 'from_me': False})
        sid = self.store.suggest('k-' + area + title[:30], title, 'For four on Friday, allergic to walnutcanary.', [event], **more)['id']
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET area=? WHERE id=?', (area, sid))
        return sid


class Kept(Case):
    def setUp(self):
        Case.setUp(self)
        self.app.config['learn_private'] = True
        self.sent = []

    def learn(self, items, check=None, left_out=None):
        """One pass whose model gives each item for the message its quote is in, and answers the check with `check`: {text: changes}."""
        def reply(prompt, thinking=None):
            prompt = str(prompt)
            self.sent.append(prompt)
            if prompt.startswith('Below are messages the owner wrote themselves'):
                found = []
                for head, body in zip(prompt.split('\n'), prompt.split('\n')[1:]):
                    found += [dict(i, message=head.split(' |')[0]) for i in items if re.match(r'H\w+ \|', head) and i['quote'] in body]
                return json.dumps({'items': found, 'left_out': left_out or {}})
            if prompt.startswith('Each note below was made') and '"confided"' in prompt:
                out = {}
                for n, text in re.findall(r'^(N\d+)\. <<<(.*)>>>$', prompt, re.M):
                    item = next(i for i in items if i['text'] == text)
                    out[n] = {'whose': 'owner', 'says': True, 'confided': False, 'matter': item['matter'], 'passing': False, 'right': True, 'same': None, **(check or {}).get(text, {})}
                return json.dumps(out)
            return self.model([])(prompt)
        self.app.history_notes_model = reply
        return self.app.history_notes_run(['wa'])

    def item(self, text, quote, matter='health', lasts='lasting'):
        return {'text': text, 'quote': quote, 'matter': matter, 'lasts': lasts}

    def private(self):
        return self.sql("SELECT text,fact_kind,side,only_you FROM facts WHERE kind='private' AND removed_at IS NULL ORDER BY id")

    def test_kept_apart_personal_and_only_theirs(self):
        self.wa(60, 'No shrimp please, I am allergic to walnuts and shrimp')
        self.wa(50, 'I take ramipril for my heart since the summer')
        self.learn([self.item('You are allergic to walnuts and shrimp.', 'I am allergic to walnuts and shrimp'),
                    self.item('You were taking ramipril for your heart.', 'I take ramipril for my heart', lasts='can change')])
        month = f'{base.NOW - __import__("datetime").timedelta(days=50):%B %Y}'
        self.assertEqual(self.private(), [('You are allergic to walnuts and shrimp.', 'health', 'personal', 1),
                                          (f'In {month} you were taking ramipril for your heart; that may have changed since.', 'health', 'personal', 1)])

    def test_off_nothing_is_asked_and_what_is_kept_stays(self):
        self.keep(NUT)
        self.app.config['learn_private'] = False
        self.wa(60, 'No shrimp please, I am allergic to walnuts and shrimp')
        self.learn([self.item('You are allergic to walnuts and shrimp.', 'I am allergic to walnuts and shrimp')])
        self.assertFalse([p for p in self.sent if 'private life' in p.split('\n\n')[0] and p.startswith('Below are messages')])
        self.assertEqual([r[0] for r in self.private()], [NUT])

    def test_only_what_is_plainly_theirs(self):
        cases = {'whose': 'other', 'says': False, 'confided': True, 'matter': 'other', 'passing': True, 'right': False}
        texts = [f'You have condition number {n}.' for n in 'one two three four five six seven'.split()]
        for n, text in enumerate(texts):
            self.wa(60 - n, 'I have condition number ' + text.split()[-1].rstrip('.') + ' and it is a pity')
        self.learn([self.item(t, 'I have condition number ' + t.split()[-1].rstrip('.')) for t in texts], {t: {k: v} for t, (k, v) in zip(texts, cases.items())})
        self.assertEqual([r[0] for r in self.private()], [texts[-1]])

    def test_the_token_stop_of_the_older_pass_counts_its_extra_turns(self):
        limit = lambda: (self.app.learn_older_action('learn_older', {'do': 'start', 'messages': 100}), learn_older.end(self.store, 'you'),
                         self.sql("SELECT json_extract(value,'$.limit') FROM learning_state WHERE key='learn_older'")[0][0])[-1]
        more = limit()
        self.app.config['learn_private'] = False
        self.assertEqual((more, limit()), (55000, 35000))

    def test_a_check_without_an_answer_keeps_nothing(self):
        self.wa(60, 'No shrimp please, I am allergic to walnuts and shrimp')
        self.learn([self.item('You are allergic to walnuts and shrimp.', 'I am allergic to walnuts and shrimp')], {'You are allergic to walnuts and shrimp.': {'right': None, 'whose': None}})
        self.assertEqual(self.private(), [])

    def test_never_a_number_that_opens_something(self):
        self.wa(60, 'My savings account is 5390 0754 7034 and I have 350 000 euro on it')
        self.wa(59, 'We pay 1,450 a month for our mortgage until 2041-05-01')
        self.learn([self.item('Your savings are on 5390 0754 7034.', 'My savings account is 5390 0754 7034', 'money'),
                    self.item('You had 350 000 euro in savings.', 'I have 350 000 euro on it', 'money', 'can change'),
                    self.item('You paid 1,450 a month for your mortgage until 2041-05-01.', 'We pay 1,450 a month for our mortgage until 2041-05-01', 'money', 'can change')])
        kept = ' '.join(r[0] for r in self.private())
        self.assertNotIn('5390', kept)
        self.assertIn('350 000', kept)
        self.assertIn('1,450', kept)

    def test_what_can_change_never_reads_as_now(self):
        self.wa(60, 'I earn 4200 a month and that is fine by me')
        self.learn([self.item('You earn 4200 a month.', 'I earn 4200 a month', 'money', 'can change')])
        self.assertEqual(self.private(), [])

    def test_its_month_is_said_once(self):
        for text in ('You earned 4200 a month in March 2026.', 'In March 2026, you earned 4200 a month.', 'You earned 4200 a month.'):
            self.assertEqual(private_matters.as_said({'text': text, 'at': '2026-03-09T10:00:00'}), 'In March 2026 you earned 4200 a month; that may have changed since.')

    def test_what_has_its_own_time_in_the_past_can_not_have_changed(self):
        for text, plain in (('You tore your Achilles tendon in 2020.', True), ('You had a loan for the car until May 2024.', True), ('You paid 1450 a month for your mortgage until 2041.', False),
                            ('You owed 2000 euros to the bank.', False)):
            self.assertEqual(private_matters.as_said({'text': text, 'at': '2026-03-09T10:00:00'}) == text, plain, text)

    def test_an_older_pass_says_plainly_what_was_over_and_the_daily_one_asks_as_before(self):
        self.wa(300, 'Sorry to hear it, I had shingles for four weeks in August 2024 myself')
        self.wa(299, 'I take ramipril for my heart since the summer')
        items = [self.item('You had shingles for four weeks in August 2024.', 'I had shingles for four weeks in August 2024', lasts='over'),
                 self.item('You were taking ramipril for your heart.', 'I take ramipril for my heart', lasts='over')]
        def read(older):
            self.learn(items, {items[0]['text']: {'over': True}, items[1]['text']: {'over': False}})
            reader, turn = self.app.private_reader('today', older=older), self.app.history_notes_model
            self.sent.clear()
            with self.store.connect() as db:
                db.execute("DELETE FROM facts WHERE kind='private'")
                rows = learn_older.rows_of(db, older_accounts, {base.ME}, [r[0] for r in db.execute('SELECT id FROM events ORDER BY id')])
            reader.read(rows, turn)
            reader.check(turn)
            with self.store.connect() as db:
                return [s['text'] for s in reader.save(db, {r['key'] for r in rows})]
        older_accounts = older.ACCOUNTS
        month = f'{base.NOW - __import__("datetime").timedelta(days=299):%B %Y}'
        self.assertEqual(read(True), ['You had shingles for four weeks in August 2024.', f'In {month} you were taking ramipril for your heart; that may have changed since.'])
        self.assertTrue(private_matters.OLDER in self.sent[0] and private_matters.CHECK_OLDER in self.sent[1])
        self.assertEqual([text.endswith('that may have changed since.') for text in read(False)], [False, True])  # the shingles have their own time
        self.assertFalse(private_matters.OLDER in self.sent[0] or private_matters.CHECK_OLDER in self.sent[1])

    def test_a_hundred_times_the_same_is_one_the_newest(self):
        self.app.config['learn_private'] = True
        for n in range(12):
            self.wa(100 - n, f'Our mortgage is {1400 + n} a month now, the bank says')
        items = [self.item(f'You had a mortgage of {1400 + n} a month.', f'Our mortgage is {1400 + n} a month', 'money', 'can change') for n in range(12)]
        self.learn(items, {i['text']: {'same': f'N{n}'} for n, i in enumerate(items) if n})
        kept = self.private()
        self.assertEqual(len(kept), 1)
        self.assertIn('1411', kept[0][0])

    def test_said_again_later_it_is_brought_up_to_date_and_a_removed_one_stays_away(self):
        old = self.keep(LOAN)[0]
        self.wa(20, 'Our mortgagecanary is 1150 a month now, great')
        item = self.item('You had a mortgagecanary of 1150 a month.', 'Our mortgagecanary is 1150 a month', 'money', 'can change')
        self.learn([item], {item['text']: {'same': f'K{old}'}})
        kept = self.private()
        self.assertEqual([('1150' in t) for t, *_ in kept], [True])
        new = self.sql("SELECT id FROM facts WHERE kind='private' AND removed_at IS NULL")[0][0]
        self.assertEqual(self.sql('SELECT merged_into FROM facts WHERE id=?', old), [(f'fact:{new}',)])
        self.store.forget_fact(new)
        self.wa(1, 'Our mortgagecanary is 1100 a month now, even better')
        with self.store.connect() as db:
            history_notes.set_since(db, ['wa'], ('', 0))
        item = self.item('You had a mortgagecanary of 1100 a month.', 'Our mortgagecanary is 1100 a month', 'money', 'can change')
        self.learn([item], {item['text']: {'same': f'R{new}'}})
        self.assertEqual(self.private(), [])

    def test_the_owners_own_wording_is_not_replaced(self):
        old = self.keep(LOAN)[0]
        self.store.edit_fact(old, 'Your mortgagecanary is paid off.')
        self.wa(20, 'Our mortgagecanary is 1150 a month now, great')
        item = self.item('You had a mortgagecanary of 1150 a month.', 'Our mortgagecanary is 1150 a month', 'money', 'can change')
        self.learn([item], {item['text']: {'same': f'K{old}'}})
        self.assertEqual([r[0] for r in self.private()], ['Your mortgagecanary is paid off.'])

    def test_a_broken_answer_reads_the_messages_again_later(self):
        self.wa(60, 'No shrimp please, I am allergic to walnuts and shrimp')
        self.app.history_notes_model = lambda prompt, thinking=None: 'sorry' if str(prompt).startswith('Below are messages') else self.model([])(prompt)
        self.assertEqual(self.app.history_notes_run(['wa'])['read'], 0)

    def test_a_deleted_message_takes_it_along(self):
        event = self.wa(60, 'No shrimp please, I am allergic to walnuts and shrimp')
        self.learn([self.item('You are allergic to walnuts and shrimp.', 'I am allergic to walnuts and shrimp')])
        self.assertEqual(len(self.private()), 1)
        with self.store.connect() as db:
            core.forget_learned(db, [r[0] for r in db.execute("SELECT id FROM facts WHERE kind='private'")], [], [f'history:{base.NOW:%Y-%m-%d}:{event}'])
        self.assertEqual(self.private(), [])

    def test_the_clean_up_of_private_notes_leaves_them(self):
        self.keep(NUT)
        with self.store.connect() as db:
            self.assertEqual(private_out.notes(db), [])

    def test_the_owner_sees_them_on_learning(self):
        self.keep(NUT)
        row = next(f for f in self.store.learned() if f['text'] == NUT)
        self.assertEqual((row['kind'], row['fact_kind'], row['said_on']), ('private', 'health', '2026-05-01'))


class KeptSealed(Kept):
    protect = True


class FromChats(Case):
    """The same with what they typed to ChatGPT, by its own pass: Undo, a chat that is deleted, also while it is read."""
    chat, do, setUp, learn, item, private = chats.LearnAiChats.chat, chats.LearnAiChats.do, Kept.setUp, Kept.learn, Kept.item, Kept.private

    def learn_chats(self):
        self.app.config['learn_private'] = True
        self.chat(1, 9, ('owner', 'I am allergic to walnuts, what can I bake with instead?'))
        with mock.patch.object(self.app, 'history_notes_run', lambda kinds: self.app.learn_older_run({}, chats.learn_ai_chats.KEY)):
            self.do('start')
            self.learn([self.item('You are allergic to walnuts.', 'I am allergic to walnuts')])

    def test_undo_removes_it(self):
        self.learn_chats()
        self.assertEqual([r[0] for r in self.private()], ['You are allergic to walnuts.'])
        self.assertEqual(self.do('undo')['undone']['removed'], 1)
        self.assertEqual(self.private(), [])

    def test_a_deleted_chat_takes_it_along(self):
        self.learn_chats()
        self.assertEqual(chats.ai_chats.gone(self.store, 'chatgpt', chats.SID.format(1)), 1)
        self.assertEqual(self.sql("SELECT id FROM facts WHERE kind='private'"), [])

    def test_a_chat_deleted_while_it_is_read_teaches_nothing(self):
        run = history_notes.run

        def slow(store, *args, done=None, **more):
            def after(db, found):
                db.execute("DELETE FROM events WHERE account_id='coding-chatgpt'")
                done(db, found)
            return run(store, *args, done=after, **more)
        with mock.patch.object(history_notes, 'run', slow):
            self.learn_chats()
        self.assertEqual(self.sql("SELECT id FROM facts WHERE kind='private'"), [])


class Told(Case):
    """What the owner tells The Machine itself, on a to-do or in their own chat, goes by the rule for messages."""

    def setUp(self):
        super().setUp()
        self.app.config['learn_private'] = True
        self.asked = []

    def note(self, words, area='work', choice='other', sid=None):
        sid = sid or self.card(area, 'Plan the week ' + words[:20])
        with self.store.connect() as db:
            db.execute('INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,?,?,?,?)', (f'd{len(words)}{words[:3]}', sid, choice, words, 'dashboard', base.NOW.isoformat()))
        return f'd{len(words)}{words[:3]}', sid

    def says(self, matter='health', text='You are allergic to walnutcanary.', **more):
        """The check's answer."""
        reply = {'matter': matter, 'whose': 'owner', 'says': True, 'confided': False, 'passing': False, 'lasts': 'lasting', 'text': text, 'rest': None, 'rest_quote': None, 'same': None, **more}
        self.app.private_model = lambda prompt: self.asked.append(prompt) or json.dumps(reply)

    def save(self, note, text='The owner is allergic to walnutcanary.', quote='allergic to walnutcanary', **more):
        return self.app.remember_fact_action('remember_fact', {'text': text, 'decision_id': note, 'quote': quote, 'kind': 'fact', 'private': True, **more})

    def rows(self, kind):
        return self.sql('SELECT text FROM facts WHERE kind=? AND removed_at IS NULL ORDER BY id', kind)

    def test_kept_apart_with_its_note_whatever_the_run_said_of_it(self):
        for n, private in enumerate((True, False, None)):
            note, sid = self.note(f'Not there number {n}, I am allergic to walnutcanary{"x" * n}')
            self.says(text=f'You are allergic to walnutcanary number {n}.')
            done = self.save(note, private=private)
            self.assertTrue(done['private'], private)
            self.assertEqual(self.sql('SELECT kind,fact_kind,side,only_you,decision_id,suggestion_id,quote FROM facts WHERE id=?', done['id']),
                             [('private', 'health', 'personal', 1, note, sid, 'allergic to walnutcanary')])
        self.assertEqual(self.rows('fact'), [])

    def test_their_own_chat_too(self):
        self.says()
        self.app.owner_said, self.app.owner_said_words = lambda: 'telegram-said:9', lambda note: 'By the way, I am allergic to walnutcanary'
        done = self.app.remember_fact_action('remember_fact', {'text': 'The owner is allergic to walnutcanary.', 'quote': 'allergic to walnutcanary', '_owner_chat': True})
        self.assertTrue(done['private'])
        self.assertEqual((self.rows('fact'), len(self.rows('private'))), ([], 1))

    def test_with_the_flag_off_it_is_as_before(self):
        self.app.config['learn_private'] = False
        self.says()
        self.save(self.note('Not there, I am allergic to walnutcanary')[0])
        self.assertEqual((self.asked, len(self.rows('fact')), self.rows('private')), ([], 1, []))

    def test_anything_else_is_kept_the_ordinary_way(self):
        self.says('other')
        self.save(self.note('I like window seats on a long flight')[0], 'The owner likes window seats.', 'I like window seats', private=False)
        self.assertEqual((self.rows('fact'), self.rows('private')), ([('The owner likes window seats.',)], []))

    def test_a_rule_loses_its_private_reason(self):
        self.says(text='You had walnutcanary dialysis on Thursdays.', lasts='can change', rest='Plan no meetings on Thursday mornings.', rest_quote='No meetings on Thursday mornings')
        done = self.save(self.note('No meetings on Thursday mornings, I have walnutcanary dialysis then')[0], 'No meetings on Thursday mornings (walnutcanary dialysis).',
                         'No meetings on Thursday mornings, I have walnutcanary dialysis', kind='draft')
        self.assertTrue(done['also']['private'])
        self.assertEqual(self.sql("SELECT text,quote FROM facts WHERE kind='draft'"), [('Plan no meetings on Thursday mornings.', 'No meetings on Thursday mornings')])
        self.assertIn('that may have changed since', self.rows('private')[0][0])
        self.assertNotIn('canary', repr(self.sql('SELECT text FROM rule_changes')))

    def test_told_in_confidence_or_not_plainly_said_is_not_kept_at_all(self):
        for n, wrong in enumerate(({'confided': True}, {'says': False}, {'passing': True})):
            self.says(**wrong)
            self.assertFalse(self.save(self.note(f'Take {n}: maybe allergic to walnutcanary' + 'y' * n)[0])['saved'])
        self.assertEqual((self.rows('fact'), self.rows('private')), ([], []))

    def test_without_a_clear_answer_only_what_nothing_speaks_for_is_kept(self):
        self.app.private_model = lambda prompt: 'no idea'
        note = self.note('I like window seats and I am allergic to walnutcanary')[0]
        self.assertTrue(self.save(note)['later'])
        self.assertTrue(self.save(note, private=None)['later'])
        self.assertEqual(self.rows('fact'), [])
        self.save(note, 'The owner likes window seats.', 'I like window seats', private=False)
        self.assertEqual(self.rows('fact'), [('The owner likes window seats.',)])

    def test_said_again_and_brought_up_to_date(self):
        old = self.keep(LOAN)[0]
        self.says('money', 'You had a mortgagecanary of 1,150 a month.', lasts='can change', same=f'K{old}')
        new = self.save(self.note('Our mortgagecanary is 1,150 a month now')[0], 'The mortgagecanary is 1,150.', 'Our mortgagecanary is 1,150 a month now')['id']
        self.assertEqual(self.sql('SELECT merged_into FROM facts WHERE id=?', old), [(f'fact:{new}',)])
        self.store.forget_fact(new)
        self.says('money', 'You had a mortgagecanary of 1,100 a month.', lasts='can change', same=f'R{new}')
        self.assertFalse(self.save(self.note('Our mortgagecanary is 1,100 a month, better')[0], 'The mortgagecanary is 1,100.', 'Our mortgagecanary is 1,100 a month')['saved'])

    def test_an_ordinary_fact_from_before_stays_until_they_correct_it(self):
        with self.store.connect() as db:
            old = db.execute("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,side) VALUES('You earn 4000 a month.','d0',?,'fact','fact','personal')", (base.NOW.isoformat(),)).lastrowid
        self.says()
        self.save(self.note('Not there, I am allergic to walnutcanary')[0])
        self.assertEqual(self.rows('fact'), [('You earn 4000 a month.',)])
        self.says('money', 'You earned 4800 a month.', lasts='can change')
        self.save(self.note('I earn 4800 a month now, not 4000')[0], 'The owner earns 4800 a month.', 'I earn 4800 a month now', replaces=[old])
        self.assertEqual((self.rows('fact'), len(self.rows('private'))), ([], 2))

    def test_the_note_itself_goes_in_no_other_run(self):
        note, sid = self.note('Not there, I am allergic to walnutcanary', choice='reject')
        other = self.note('Not this one, too farcanary', choice='reject')[1]
        with self.store.connect() as db:
            db.execute("INSERT INTO note_kinds SELECT id,suggestion_id,'style','test',created_at FROM decisions")

        def read():
            with self.store.connect() as db:
                since = '2000-01-01'
                return {'learning loop': learning_loop.batch(db, since), 'reviews': self.store.preference_summary(9999), 'notes to learn': self.store.notes_to_learn(9999),
                        'team': (team_learnings.ensure(db), team_learnings.evidence(db, current=base.NOW))[-1],
                        'style': [self.store.style_notes_to_learn(days=9999), self.store.voice_sample()],
                        'patterns': patterns.asks(db, base.NOW.date(), base.dt.timezone.utc),
                        'status': compact_status({'review_health': {}, 'suggestion_counts': {}, 'connectors': [], 'analyses': [],
                                                  'suggestions': [{'id': i, 'status': 'pending', 'latest_feedback': f} for i, f in db.execute('SELECT suggestion_id,feedback FROM decisions')],
                                                  'decisions': [dict(r) for r in db.execute('SELECT * FROM decisions')]}, private_apart.apart(db))}
        self.assertIn('walnutcanary', repr(read()))
        self.says()
        self.save(note)
        for where, found in read().items():
            self.assertNotIn('walnutcanary', repr(found), where)
        for where in ('learning loop', 'reviews', 'notes to learn', 'status'):
            self.assertIn('farcanary', repr(read()[where]), where)  # another to-do's still are
        self.assertNotEqual(sid, other)

    def test_removing_the_to_do_takes_it_along(self):
        self.says()
        note, sid = self.note('Not there, I am allergic to walnutcanary')
        self.save(note)
        with self.store.connect() as db:
            core.forget_learned(db, [r[0] for r in db.execute("SELECT id FROM facts WHERE kind='private'")], [sid], [note])
        self.assertEqual(self.sql("SELECT id FROM facts WHERE kind='private'"), [])


class Given(Case):
    def setUp(self):
        super().setUp()
        self.ids = self.keep(NUT, LOAN)
        self.asked = []

    def answer(self, reply):
        self.app.private_model = lambda prompt: '{"food": false, "needs": []}' if prompt.startswith('Someone (the owner)') else self.asked.append(prompt) or (reply if isinstance(reply, str) else json.dumps(reply))

    def readers(self):
        """{where: what it gives} of all that puts what was learned in a prompt or takes it off the Machine."""
        app, accounts = self.app, self.app.config['accounts']
        work, personal = self.card('work'), self.card('personal')
        with self.store.connect() as db:
            db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) SELECT id,?,'owner',created_at FROM facts", ('wa:' + older.WALTER.split('@')[0],))
        out = {}
        with self.store.connect() as db:
            node = db.execute("SELECT * FROM graph_nodes WHERE kind='person'").fetchone()
            for linked in (True, False):
                if not linked:
                    db.execute('DELETE FROM fact_about')
                out |= {('learning loop', linked): learning_loop.evidence(db, [], base.NOW, accounts=accounts),
                        ('GBrain', linked): gbrain.learnings(db, app.config), ('connected AIs', linked): ai_learnings.rows(db, accounts, None),
                        ('project page', linked): about._facts(db, node['id']), ('corrections', linked): corrections.sources(db, personal, 'walnutcanary')['facts'], ('goals', linked): goals.inputs(db, []),
                        ('a person’s page', linked): [graph.open_between(db, node['id']), records._facts(db, SimpleNamespace(area=None, messages=False), node['id'], accounts)],
                        ('summary', linked): person_summary.evidence(db, mock.Mock(), {'id': node['id'], 'kind': 'person', 'name': node['name'], 'info': {}}, lambda *a: [])['facts'],
                        ('team', linked): [team_learnings._rows(db, sql.replace('?', "'2000'")) for form, sql in team_learnings._TAUGHT_SINCE.items() if form[0]]}
        for area in ('work', 'personal'):
            sid = {'work': work, 'personal': personal}[area]
            for block in ('rules', 'facts', 'retained'):
                out['preparation', area, block] = recall(app, 'preparation', {'todo': sid}).text(block)
        out['review'] = recall(app, 'review', {'run': 'r'}, 30000).text('facts')
        for area in (None, 'work', 'personal'):
            out['routine', area] = recall(app, 'routine', {'title': 'walnutcanary', 'text': 'mortgagecanary', **({'area': area} if area else {})}).text('facts')
        out['main chat'] = ask_memory.for_chat(app, 'walnutcanary mortgagecanary')
        out['talk'] = [ask_memory.learned(self.store, 'walnutcanary mortgagecanary'), ask_memory.learned(self.store, 'walnutcanary', own=True)]
        out['forget'] = ask_memory.to_forget(app, 'walnutcanary')
        out['condense'] = self.store.condense_text(least=1)
        out['all facts'], out['full'], out['text'] = self.store.facts(), self.store.facts(full=True), self.store.facts_text()
        return out

    def test_nothing_that_reads_what_was_learned_has_one(self):
        for where, found in self.readers().items():
            self.assertNotIn('canary', repr(found), where)

    def test_and_each_of_those_does_read_an_ordinary_fact(self):
        with self.store.connect() as db:
            db.execute("UPDATE facts SET kind='fact',fact_kind='fact',only_you=NULL,source='review',not_private=1")
        found = {where[0] if isinstance(where, tuple) else where for where, got in self.readers().items() if 'canary' in repr(got)}
        self.assertEqual({'learning loop', 'GBrain', 'connected AIs', 'project page', 'corrections', 'goals', 'a person’s page', 'summary', 'team', 'preparation', 'review', 'routine', 'main chat',
                          'talk', 'forget', 'condense', 'all facts', 'full', 'text'} - found, set())

    def test_a_personal_to_do_about_it_gets_it_and_no_other(self):
        self.answer({'for': 'service', 'needs': ['P1', 'P2']})
        personal, work = self.card('personal'), self.card('work')
        text = recall(self.app, 'preparation', {'todo': personal}).text('private')
        self.assertIn(NUT, text)
        self.assertIn('(said May 2026)', text)
        self.asked.clear()
        self.assertEqual(recall(self.app, 'preparation', {'todo': work}).text('private'), '')
        self.assertEqual(self.asked, [])  # a Work to-do isn't even asked about

    def test_never_for_what_goes_to_someone_they_know_nor_when_unsure(self):
        for n, reply in enumerate(({'for': 'person', 'needs': ['P1']}, {'needs': ['P1']}, {'for': 'service'}, 'no idea', '')):
            self.answer(reply)
            self.assertEqual(self.app.private_lines(self.card('personal', f'Reply number {n} to Mum')), '', reply)
        self.app.private_model = lambda prompt: 1 / 0
        self.assertEqual(self.app.private_lines(self.card('personal', 'Another one')), '')
        self.assertEqual(self.sql("SELECT count(*) FROM learning_state WHERE key LIKE 'private_given%'"), [(0,)])

    def test_asked_once_as_long_as_nothing_changed(self):
        self.answer({'for': 'service', 'needs': []})
        sid = self.card('personal')
        self.app.private_lines(sid), self.app.private_lines(sid)
        self.assertEqual(len(self.asked), 1)
        self.keep('You have hay fever.')
        self.app.private_lines(sid)
        self.assertEqual(len(self.asked), 2)

    def test_its_draft_teaches_no_other_to_do(self):
        self.answer({'for': 'service', 'needs': ['P1']})
        sid, other = self.card('personal'), self.card('personal', 'Order a cake')
        with self.store.connect() as db:
            for n, todo in enumerate((sid, other)):
                db.execute("INSERT INTO draft_edits(id,suggestion_id,created_at,kind,before_body,after_body,source,old_revision,new_revision) VALUES(?,?,?,'email',?,?,'dashboard',?,?)",
                           (f'e{n}', todo, base.NOW.isoformat(), 'before', f'after {("walnutcanary", "cake")[n]}', f'o{n}', f'n{n}'))
        self.assertIn('walnutcanary', self.store.draft_edits_text())
        self.app.private_lines(sid)
        self.assertNotIn('walnutcanary', self.store.draft_edits_text())
        self.assertIn('after cake', self.store.draft_edits_text())
        with self.store.connect() as db:
            self.assertEqual([r['ref'] for r in learning_loop.batch(db, '2000-01-01') if r['kind'] == 'edit'], ['e1'])

    def test_its_conversation_is_found_by_no_other_run(self):
        hits = [{'source': 'talk', 'doc': 't1'}, {'source': 'talk', 'doc': 't2'}, {'source': 'turn', 'doc': 'r1'}, {'source': 'turn', 'doc': 'r2'}, {'source': 'file', 'doc': 'MEMORY.md'}]
        with self.store.connect() as db:
            for run, todo in (('r1', 'a'), ('r2', 'b')):
                db.execute("INSERT INTO run_turns(run_id,attempt,n,role,text,at,ref,suggestion_id) VALUES(?,1,1,'reply','x','2026-12-01',?,?)", (run, run, todo))
            self.assertEqual(private_matters.held_back(db, hits), hits)
            private_matters.given(db, 'talk:t1')
            private_matters.given(db, 'todo:b')
            self.assertEqual([h['doc'] for h in private_matters.held_back(db, hits)], ['t2', 'r1', 'MEMORY.md'])
        self.assertIn('held_back(db, said)', Path(memory_tools.__file__).read_text(encoding='utf-8'))

    def test_talk_only_when_they_ask_about_it(self):
        self.app.memory_search = lambda request: {'results': []}
        said = lambda **more: json.dumps(self.app.talk_recall('walnutcanary', **more))
        self.assertNotIn(NUT, said(talk_id='t1'))
        self.assertNotIn(NUT, said(own=True, talk_id='t1'))
        self.assertNotIn(NUT, said(wanted=('money',), talk_id='t1'))
        self.assertEqual(self.sql("SELECT key FROM learning_state WHERE key='private_given:talk:t2'"), [])
        self.assertIn(NUT, said(wanted=('health',), talk_id='t2'))
        self.assertEqual(self.sql("SELECT key FROM learning_state WHERE key='private_given:talk:t2'"), [('private_given:talk:t2',)])
        recalled = lambda tools: next(t for t in tools if t['name'] == 'recall')['parameters']['properties']
        self.assertNotIn('private', recalled(talk_live.main_tools(False)))
        self.assertIn('private', recalled(self.app.talk_main_tools()))

    def test_the_first_turn_of_ask_says_which_and_only_these(self):
        self.assertNotIn('- private:', search_ask.plan_prompt('x', base.NOW.date()))
        self.assertIn('- private:', search_ask.plan_prompt('x', base.NOW.date(), private=True))
        self.assertEqual(search_ask.parse_plan('{"question": true, "private": ["money", "politics", "health"]}')['private'], ('health', 'money'))
        self.assertEqual(search_ask.plan('What do I owe the bank?', lambda text: '{"question": true, "private": ["money"]}', base.NOW.date(), counted=True)['private'], ())

    def test_ask_gives_it_only_for_its_own_matter_and_never_at_work(self):
        about_it = lambda area, wanted: {'area': area, 'subjects': [], 'accounts': ['wa'], 'question': 'what do I owe the bank', 'private': wanted, 'past': False, 'own': None}
        text = lambda *a: str(ask_memory.facts(self.app, about_it(*a), 3000))
        self.assertIn('mortgagecanary', text(None, ('money',)))
        self.assertNotIn('walnutcanary', text(None, ('money',)))
        for a in ((None, ()), ('work', ('money',)), (None, ('faith',))):
            self.assertNotIn('canary', text(*a))

    def test_only_surfaces_that_nobody_else_reads(self):
        seen = {}

        class App:
            def ask_tool(self, question, **more):
                seen[self.surface] = more.get('own')
                return {'answer': 'x', 'sources': []}
        for surface in owner_tools.SURFACES:
            app = App()
            app.surface = surface
            owner_tools.call(app, surface, 'ask', {'question': 'What am I allergic to?'}, {'ask'})
        self.assertEqual(seen, {'chat': True, 'voice': True, 'slack': None, 'telegram': True, 'siri': True, 'android': True})


class Meals(Case):
    """What they can't eat goes along where food is arranged for them, at work too: the need, never what is behind it."""

    def setUp(self):
        super().setUp()
        self.app.config['learn_private'] = True
        self.ids = self.keep('You have celiac disease.', 'You are allergic to peanuts.', 'Your daughter Lou is allergic to milk.', LOAN)
        self.asked = []

    def meal(self, *answers, **more):
        """The question's answers, in turn; the last one stays."""
        base_ = {'food': True, 'owner_eats': True, 'family_eats': [], 'written_to': 'maker', 'needs': [self.need('celiac', 'gluten'), self.need('peanuts', 'peanuts', allergy=True)], **more}
        answers = [{**base_, **a} for a in answers] or [base_]

        def turn(prompt):
            if not prompt.startswith('Someone (the owner)'):
                return '{"for": "person", "needs": []}'
            self.asked.append(prompt)
            reply = answers.pop(0) if len(answers) > 1 else answers[0]
            line = lambda word: next((n for n, text in re.findall(r'^(P\d+)\. <<<(.*)>>>$', prompt, re.M) if word in text), 'P99')
            return json.dumps({**reply, 'needs': [{**n, 'line': line(n['line'])} for n in reply['needs']]})
        self.app.private_model = turn

    @staticmethod
    def need(word, *avoid, whose='owner', **more):
        return {'line': word, 'whose': whose, 'avoid': list(avoid), 'diet': None, 'allergy': False, 'told': False, **more}

    def start(self, area='work', title='Order lunch for the team', **more):
        return recall(self.app, 'preparation', {'todo': self.card(area, title, **more)}).text('private')

    def test_at_work_and_at_home_the_need_and_nothing_behind_it(self):
        for area in ('work', 'personal'):
            self.meal()
            text = self.start(area, 'Order lunch ' + area)
            self.assertIn('- The owner: no gluten\n- The owner: no peanuts (allergy)', text)
            for behind in ('celiac', 'mortgage', 'Lou'):
                self.assertNotIn(behind, text)

    def test_nobody_else_and_no_other_message(self):
        for n, more in enumerate(({'food': False}, {'owner_eats': False}, {'written_to': 'guest'}, {'written_to': 'other'}, {'written_to': None}, {'needs': [self.need('peanuts', 'peanuts', whose='other')]},
                                  {'needs': [self.need('mortgage', 'debt')]}, {'needs': 'P1'}, {'family_eats': ['Lou'], 'owner_eats': False})):
            self.meal(**({**more, 'needs': []} if more.get('needs') == 'P1' else more))
            self.assertEqual(self.start(title=f'Meal {n}'), '', more)
        self.app.private_model = lambda prompt: 'no idea'
        self.assertEqual(self.start(title='Unclear'), '')

    def test_family_that_eats_along_and_at_work_only_when_they_are_named(self):
        lou = {'family_eats': ['Lou'], 'needs': [self.need('Lou', 'milk', whose='Lou', allergy=True)]}
        self.meal(**lou)
        self.assertIn('- Lou: no milk (allergy)', self.start('personal', 'Lunch with the family'))
        self.assertEqual(self.start('work', 'Lunch with the team'), '')
        self.assertIn('- Lou: no milk (allergy)', self.start('work', 'Company family day, Lou comes along'))
        self.meal(**{**lou, 'family_eats': []})
        self.assertEqual(self.start('personal', 'Dinner for two'), '')

    def test_what_they_know_already_is_not_said_again(self):
        self.meal(needs=[self.need('celiac', 'gluten', told=True), self.need('peanuts', 'peanuts', told=True)])
        text = self.start()
        self.assertIn('was told already', text)
        self.assertNotIn('gluten', text)
        self.meal(needs=[self.need('celiac', 'gluten', told=True), self.need('peanuts', 'peanuts')])
        text = self.start(title='Order dinner')
        self.assertIn('no peanuts', text)
        self.assertNotIn('gluten', text)

    def test_two_of_three_answers_decide(self):
        self.meal({'written_to': 'other'}, {}, {})
        self.assertIn('no gluten', self.start(title='Two for it'))
        self.meal({}, {'written_to': 'guest'}, {'written_to': 'guest'})
        self.assertEqual(self.start(title='Two against it'), '')
        self.asked.clear()
        self.meal(food=False, needs=[])
        self.start(title='A meeting')
        self.assertEqual(len(self.asked), 1)  # no food: asked once

    def test_the_words_are_made_here(self):
        say = lambda text='You are allergic to it.', **need: meal_needs.say({'avoid': [], 'diet': None, 'allergy': False, **need}, text)
        self.assertEqual(say(avoid='peanuts or shellfish', allergy=True), 'no peanuts or shellfish (allergy)')
        self.assertEqual(say('You are vegan.', avoid=['gluten'], diet='vegan', allergy=True), 'vegan, no gluten')
        for word in ('celiac disease', 'pork because of islam', 'high blood pressure', 'gluten: he is ill', 'see http://x', 'salt during the pregnancy', 'one two three four'):
            self.assertEqual(say(avoid=[word]), '', word)
        self.assertEqual(say(diet='muslim'), '')

    def test_an_ordinary_diet_fact_counts_and_a_colleagues_does_not(self):
        with self.store.connect() as db:
            for text, about in (('The owner is vegetarian.', None), ('Kim is allergic to shellfish.', 'x'), ('The owner likes window seats.', None)):
                fact = db.execute("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind) VALUES(?,'d',?,'fact','fact')", (text, base.NOW.isoformat())).lastrowid
                if about:
                    db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,'wa:1','owner',?)", (fact, base.NOW.isoformat()))
            texts = [f['text'] for f in meal_needs.known(db, True)]
            self.assertIn('The owner is vegetarian.', texts)
            self.assertNotIn('Kim is allergic to shellfish.', texts)
            self.assertNotIn('The owner likes window seats.', texts)
            self.assertFalse([t for t in texts if 'mortgage' in t])
            self.assertNotIn('The owner is vegetarian.', [f['text'] for f in meal_needs.known(db, False)])

    def test_off_work_gets_nothing(self):
        self.app.config['learn_private'] = False
        self.meal()
        self.assertEqual((self.start(), self.asked), ('', []))

    def test_nothing_of_it_teaches_or_goes_to_a_team_by_itself(self):
        self.meal()
        title = 'Order lunch and mind the glutencanary'
        self.assertIn('no gluten', self.start(title=title))
        with self.store.connect() as db:
            sid = db.execute('SELECT id FROM suggestions WHERE title=?', (title,)).fetchone()[0]
            self.assertIn(sid, private_apart.apart(db))
        self.assertIsNone(self.app.learned_saved(sid, {'label': 'x'}, {'state': next(iter(learned_skills.SUCCESS))}))
        source = (ROOT / 'machine/shared_graph/core.py').read_text(encoding='utf-8')
        self.assertIn("ok(ids) and c['id'] not in private_apart.apart(db)", source)  # its title is on no shared timeline

    def test_what_was_said_early_in_a_longer_talk_is_read(self):
        chat = {'chat_name': 'Osteria', 'chat_id': older.WALTER}
        self.event('wa', 'whatsapp.message', 20, 'Early on: glutencanary for me please', {**chat, 'from_me': True})
        for n in range(19, 9, -1):
            self.event('wa', 'whatsapp.message', n, f'Message {n}', {**chat, 'from_me': False})
        last = self.event('wa', 'whatsapp.message', 1, 'Is 20:00 fine too?', {**chat, 'from_me': False})
        self.meal()
        self.app.meal_lines('work', 'Reply to Osteria', '', [last])
        self.assertIn('The owner: <<<Early on: glutencanary', self.asked[0].split('The conversation, oldest first:')[1])

    def test_the_reply_window_too_and_only_with_the_flag(self):
        event = self.event('wa', 'whatsapp.message', 1, 'I am ordering lunch, what do you want?', {'chat_name': 'Pat', 'chat_id': older.WALTER, 'from_me': False})
        self.meal()
        self.assertIn('no gluten', self.app.meal_lines(None, '', '', [event], reply=True))
        self.assertIn('I am ordering lunch', self.asked[0])
        self.app.config['learn_private'] = False
        self.assertEqual(self.app.meal_lines(None, '', '', [event], reply=True), '')


if __name__ == '__main__':
    unittest.main()
