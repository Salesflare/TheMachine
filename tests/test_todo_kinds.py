"""machine/todo_kinds.py: the core paths ask the registry, and each kind's traits keep what those paths did before."""
import ast
import pathlib
import sqlite3
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from machine import todo_kinds  # noqa: E402

# The paths that once named each kind's module, and the modules they named
CORE = ('machine/delivery/deliver.py', 'machine/cards.py', 'machine/store/views.py', 'machine/app/card_actions.py',
        'machine/app/notifications.py')


class TodoKindsTest(unittest.TestCase):
    def test_each_kind_names_functions_its_module_has(self):
        for kind in todo_kinds.KINDS:
            with self.subTest(kind=kind.key):
                code = kind.code()
                self.assertTrue(callable(getattr(code, kind.view_name)))
                if kind.test_name:
                    self.assertTrue(callable(getattr(code, kind.test_name)))

    def test_the_traits_keep_what_each_path_did(self):
        traits = {k.key: (k.quiet, k.reading, k.close_only, bool(k.refused), bool(k.reads), k.chat) for k in todo_kinds.KINDS}
        self.assertEqual(traits, {
            'cleanup': (True, True, True, True, True, False),
            # an area's digest keeps it: a trial about to charge needs the owner; its chat can ask for a cancel on their site
            'subs': (True, False, True, True, False, True),
            'digest': (True, True, True, True, True, False),
            'facebook_birthdays': (False, False, False, False, False, False),  # only its view is its own
            'secondhand': (False, False, True, True, False, False),  # it buzzes: a good listing goes fast
            'reorder': (True, False, True, True, False, False),  # due again: quiet, and its link opens the store
            'experiment': (False, False, True, True, False, False),  # a test of a goal: only the owner's own press on it (machine/experiments)
            'goal': (True, False, True, True, False, False),  # a goal proposal: quiet, answered on the to-do (machine/routines/goals.py)
            'matter': (False, False, True, False, True, False),  # everything one change touches: approved per line on the dashboard
            'takeover': (False, False, False, False, True, False),  # a piece of work that comes back: a to-do like any other, with one line under it (machine/routines/takeover_offer.py)
            'takeover_ask': (True, False, True, True, False, False),  # it paused itself: quiet, answered on the to-do (machine/routines/takeover_follow.py)
            'notion_heads_up': (True, False, False, False, False, False),  # a page changed as asked: quiet, a to-do like any other
        })
        # the owner's decision asked cleanup, then Subscriptions, then the digest
        self.assertEqual([k.key for k in todo_kinds.KINDS if k.refused], ['cleanup', 'subs', 'digest', 'secondhand', 'reorder', 'goal', 'experiment', 'takeover_ask'])

    def test_core_paths_ask_the_registry_not_a_kinds_module(self):
        modules = {k.module for k in todo_kinds.KINDS}
        self.assertTrue(modules and CORE)

        def imported(source):
            found = set()
            for n in ast.walk(ast.parse(source)):
                if isinstance(n, ast.ImportFrom):
                    found |= {n.module or ''} | {f'{n.module}.{a.name}' if n.module else a.name for a in n.names}
                elif isinstance(n, ast.Import):
                    found |= {a.name for a in n.names}
            return found
        for rel in CORE:
            with self.subTest(path=rel):
                self.assertEqual(imported((ROOT / rel).read_text(encoding='utf-8')) & modules, set())
        self.assertLessEqual({'a', 'b', 'c.d'}, imported('import a\ndef f():\n    from b import x\n    from c import d\n'))

    def test_the_kept_todo_list_waits_on_every_kinds_table(self):
        """A kind's view reads its table: the to-dos' views kept between polls (views.CARD_TABLES) must change with it."""
        from machine.store import views
        self.assertEqual({k.table for k in todo_kinds.KINDS} - set(views.CARD_TABLES), set())

    def test_a_database_before_the_tables(self):
        db = sqlite3.connect(':memory:')
        db.row_factory = sqlite3.Row
        db.execute('CREATE TABLE events(id INTEGER PRIMARY KEY,deleted INTEGER)')
        self.assertFalse(todo_kinds.quiet(db, 's1'))
        self.assertIsNone(todo_kinds.refused(db, 's1'))
        self.assertEqual(todo_kinds.reads(db, '["s1"]'), {})
        self.assertEqual(todo_kinds.reading_ids(db), set())
        self.assertEqual(todo_kinds.views(db, 's1', []), {})

    def test_reads_and_views_agree_with_one_by_one(self):
        from machine.routines import mail_cleanup
        from machine.routines import reading_digest
        from machine.routines import subscriptions
        db = sqlite3.connect(':memory:')
        db.row_factory = sqlite3.Row
        db.execute('CREATE TABLE events(id INTEGER PRIMARY KEY,deleted INTEGER)')
        for module in (mail_cleanup, reading_digest, subscriptions):
            module.ensure(db)
        mail_cleanup.record(db, 'c1', 'newsletters', [{'account': 'a', 'address': 'n@x.example'}], 'T')
        reading_digest.record(db, 'd1', [{'event': None, 'account': 'a', 'address': 'n@x.example', 'topic': 't'}], 'T')
        subscriptions.record(db, 'u1', [{'key': 'k', 'next': '2026-12-01'}], 'T')
        metas = {'c1': [{'cleanup': 'newsletters', 'items': [{'from': 'N', 'address': 'n@x.example'}]}],
                 'd1': [{'digest': True, 'items': [{'title': 'A piece'}]}],
                 'u1': [{'subs': True, 'rows': [{'name': 'S', 'amount': '1', 'currency': 'EUR'}]}]}
        pre = todo_kinds.reads(db, '["c1","d1","u1"]')
        self.assertEqual(set(pre), {'cleanup', 'digest', 'of_kind'})
        self.assertEqual(pre['of_kind'], {'subs': {'u1'}})  # only that to-do asks Subscriptions
        self.assertEqual(todo_kinds.views(db, 'c1', metas['u1'], pre), {})
        for sid, key in (('c1', 'cleanup'), ('d1', 'digest'), ('u1', 'subs')):
            with self.subTest(todo=sid):
                one = todo_kinds.views(db, sid, metas[sid])
                self.assertEqual(list(one), [key])
                self.assertEqual(one, todo_kinds.views(db, sid, metas[sid], pre))
                self.assertTrue(todo_kinds.quiet(db, sid))
                self.assertTrue(todo_kinds.refused(db, sid))
                self.assertTrue(todo_kinds.refused(db, sid, 'accept'))
                # a message in its chat, and Try again on that run: only Subscriptions' chat works like any to-do's
                for choice in todo_kinds.CHAT:
                    self.assertEqual(todo_kinds.refused(db, sid, choice) is None, key == 'subs', choice)
                self.assertTrue(todo_kinds.close_only(one))
        self.assertEqual(todo_kinds.reading_ids(db), {'c1', 'd1'})
        self.assertFalse(todo_kinds.quiet(db, 'other'))


if __name__ == '__main__':
    unittest.main()
