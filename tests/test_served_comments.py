"""The scanner that takes the comments out of what a browser gets (machine/web/comments.py): what it leaves alone, that
lines keep their numbers, and that a file it isn't sure of goes out as it was. tests/test_served_comments.mjs checks the
app's own files with a real parser."""
import unittest

from machine.ai import apps as ai_apps
import dashboard_parts
from machine.web import comments, serving


class ServedComments(unittest.TestCase):
    def js(self, text):
        return comments.without_comments(text, 'js')

    def test_comments_go_and_lines_keep_their_numbers(self):
        self.assertEqual(self.js('// a\nlet a=1; // b\n  /* c\n d */\nlet b=a/* e */+2;\n// end'), '\nlet a=1;\n\n\nlet b=a +2;\n')
        self.assertEqual(self.js('return/* a\n */1'), 'return\n1')  # a comment with a line end still ends the statement
        self.assertEqual(comments.without_comments('/* a\n b */\n.x{color:red} /* c */\n', 'css'), '\n\n.x{color:red}\n')
        self.assertEqual(comments.without_comments('.x{}/* a\n b */.y{}', 'css'), '.x{}\n.y{}')

    def test_strings_templates_and_regular_expressions_stay(self):
        for text in ("a='// no';", 'a="/* no */";', "a='it\\'s // no';", 'a=`// no ${b+`/* ${c} */`} // no`;', 'a=`${{b:{c:1}}.b.c} // no`;',
                     'a=/[/*]\\/\\//g;', 'if(a)/\\/\\//.test(b);', 'return /[\'"`]/.exec(a);', 'a=b.return/c/d;', 'a=(b+c)/2/d;',
                     'a=b[0]/c;', 'x=>/"/.test(x);', 'a=`\\`// no`;', "a=1/2;b='//';"):
            with self.subTest(text=text):
                self.assertEqual(self.js(text + ' // gone'), text)
        self.assertEqual(self.js('a=/* x */ // y\n /"/.test(b)'), 'a=\n /"/.test(b)')
        for text in ('.a/**/.b{}', 'a{content:"/* no */"}', 'a{background:url(data:x/*y*/z)}'):
            with self.subTest(text=text):
                self.assertEqual(comments.without_comments(text, 'css'), text)

    def test_notices_and_marks_stay(self):
        for text in ('/*! Somebody 2026 */', '/* @license MIT */', '// Copyright Somebody', '// SPDX-License-Identifier: MIT',
                     '/*@include dashboard/a.js*/'):
            self.assertEqual(self.js(text + '\na'), text + '\na')

    def test_a_file_it_is_not_sure_of_goes_out_as_it_was(self):
        for text in ('// a\nb={}/c/d', '// a\nb++/c', "// a\nb='c", '// a\nb=`c', '// a\nf(b', '// a\nb)', '// a\n/* b', '/* b'):
            with self.subTest(text=text), self.assertLogs('machine.web.comments', 'WARNING'):
                self.assertEqual(comments.clean('a.js', text), text)
        self.assertEqual(comments.clean('a.txt', '// a'), '// a')

    def test_every_file_keeps_its_lines_and_none_falls_back(self):
        with self.assertNoLogs('machine.web.comments', 'WARNING'):
            first, lazy = dashboard_parts.assemble_split(clean=comments.clean)
            ai_apps._page('todos', ai_apps.APPS['todos'])
        plain, plain_lazy = dashboard_parts.assemble_split()
        self.assertEqual(first.count('\n'), plain.count('\n'))
        self.assertEqual({g: s.count('\n') for g, s in lazy.items()}, {g: s.count('\n') for g, s in plain_lazy.items()})
        # an error report's line is still the line of the source as assembled
        line = next(n for n, x in enumerate(plain.split('\n')) if x.startswith('function suggestionCard('))
        self.assertTrue(first.split('\n')[line].startswith('function suggestionCard('))
        page, files = serving.dashboard_files('token', 'owner', '/')
        self.assertLess(len(page) + sum(map(len, files.values())), .85 * (len(plain) + sum(map(len, plain_lazy.values()))))


if __name__ == '__main__':
    unittest.main()
