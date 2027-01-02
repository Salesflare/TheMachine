"""The standard emojis by Slack's names (machine/emoji_names.py)."""
import unittest

from machine import emoji_names, reactions


class Names(unittest.TestCase):
    def test_a_name_an_alias_and_a_skin_tone_are_the_emoji(self):
        for code, emoji in (('wave', '👋'), (':wave:', '👋'), ('thumbsup', '👍'), ('+1', '👍'), ('wave::skin-tone-3', '👋🏼'), (':+1::skin-tone-6:', '👍🏿'),
                            ('flag-be', '🇧🇪'), ('star', '⭐'), ('simple_smile', '🙂'), ('female-technologist::skin-tone-2', '👩🏻‍💻'), ('v::skin-tone-4', '✌🏽'),
                            ('woman-heart-woman::skin-tone-5', '👩🏾‍❤️‍👩🏾'), ('party-blob', ''), ('', ''), (None, '')):
            self.assertEqual(emoji_names.emoji(code), emoji, code)

    def test_a_kept_one_shows_and_is_told_right(self):
        self.assertEqual([emoji_names.shown(x) for x in (':wave:', '👋', 'wave', ':party-blob:', '')], ['👋', '👋', 'wave', ':party-blob:', ''])
        self.assertEqual([emoji_names.said(x) for x in (':wave:', ':party-blob:', '🎉', None)], ['👋', 'party-blob', '🎉', ''])

    def test_slack_gets_its_own_name_back(self):
        for code in ('wave', '+1', 'wave::skin-tone-3', 'v::skin-tone-4', 'female-technologist::skin-tone-2', 'star', 'flag-england'):
            self.assertEqual(emoji_names.code(emoji_names.emoji(code)), code)
        self.assertEqual([emoji_names.code(x) for x in ('', 'hello', ':party-blob:')], [''] * 3)
        plain = set(emoji_names.names().values())
        self.assertTrue(all(emoji_names.emoji(emoji_names.code(e)) for e in plain))
        self.assertLessEqual(max(map(len, plain)) + 2, reactions.EMOJI)

    def test_the_pickers_own_are_among_them(self):
        for emoji, name in reactions.SLACK_NAMES.items():
            self.assertEqual(emoji_names.emoji(name), emoji)


if __name__ == '__main__':
    unittest.main()
