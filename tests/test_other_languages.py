"""Searching in every language the owner's messages are in (machine/search/languages.py). Offline, made-up messages."""
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from machine.app.graph_actions import GraphActionsApp
from machine.app.one_turn import OneTurnApp
from machine.prompts import one_turn as prompts
from machine.search import languages

ACCOUNTS = [{'id': 'work-mail', 'service': 'gmail', 'transport': 'gog', 'email': 'robin@larkspur.example', 'boundary': 'work:Larkspur'},
            {'id': 'home-mail', 'service': 'gmail', 'transport': 'gog', 'email': 'robin@home.example', 'boundary': 'personal'}]
SAID = {
    'English': 'Hi, thanks for your message. We looked at the quote but there are a few things that I do not get. Can you call me after lunch?',
    'Dutch': 'Hallo, bedankt voor je bericht. We hebben de offerte bekeken, maar er zijn een paar dingen die ik niet begrijp. Kan je me na de middag bellen?',
    'French': 'Bonjour, merci pour votre message. Nous avons regardé le devis, mais il y a quelques points que je ne comprends pas. Pouvez-vous appeler dans la journée ?',
    'German': 'Hallo, danke für die Nachricht. Wir haben das Angebot angesehen, aber es gibt ein paar Punkte, die ich nicht verstehe. Können Sie mich nach dem Mittag anrufen?',
    'Danish': 'Hej, tak for din besked. Vi har kigget på tilbuddet, men der er nogle ting, som jeg ikke forstår. Kan du ringe til mig efter frokost?',
    'Norwegian': 'Hei, takk for meldingen. Vi har sett på tilbudet, men det er noen ting jeg ikke forstår. Kan du ringe meg etter lunsj? Hva med fredag?',
    'Czech': 'Dobrý den, děkuji za zprávu. Podívali jsme se na nabídku, ale je tam několik věcí, které mi nejsou jasné. Už to bude ve středu.',
    'Spanish': 'Hola, gracias por tu mensaje. Hemos visto la propuesta, pero hay algunas cosas que no entiendo. ¿Me puedes llamar después de comer? Está todo listo para el lunes.',
    'Portuguese': 'Olá, obrigado pela mensagem. Vimos a proposta, mas há algumas coisas que não entendo. Já está tudo pronto para a reunião.',
    'Japanese': 'ご連絡ありがとうございます。見積もりを確認しました。'}


class OtherLanguages(unittest.TestCase):
    def app(self, bodies, **config):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        app = types.SimpleNamespace(store=machine_main.Store(Path(folder.name) / 'db.sqlite'), config={'database': folder.name, 'accounts': ACCOUNTS, **config})
        with app.store.connect() as db:
            for n, (account, body) in enumerate(bodies):
                db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(?,?,'gmail.message',?,?,?,'{}','x','2026-11-20')",
                           (account, f'm{n}', f'2026-11-20T09:{n % 60:02}:00+00:00', 'Quote', body))
        languages.KEPT.clear()
        return app

    def test_each_language_is_told_and_a_short_or_unclear_text_is_not(self):
        for name, text in SAID.items():
            self.assertEqual(languages.told(text), name)
        for text in ('', 'ok', 'Fjordline 4021', 'https://larkspur.example/a'):
            self.assertIsNone(languages.told(text))

    def test_a_stray_message_in_another_language_does_not_count(self):
        self.assertEqual(languages.spoken([SAID['English']] * 60 + [SAID['German']] * 4), ['English'])
        self.assertEqual(languages.spoken([SAID['English']] * 60 + [SAID['Dutch']] * 9), ['English', 'Dutch'])

    def test_only_the_area_s_own_messages_count_and_only_with_the_setting(self):
        bodies = [('work-mail', SAID['English'])] * 30 + [('work-mail', SAID['Dutch'])] * 10 + [('home-mail', SAID['French'])] * 30
        work, home = ('work', ['work-mail'], 'work'), ('personal', ['home-mail'], 'personal')
        app = self.app(bodies, other_languages=True)
        self.assertEqual(languages.of_area(app, work), ['English', 'Dutch'])
        self.assertEqual(languages.of_area(app, home), [])  # one language: nothing is said
        self.assertEqual(languages.of_area(app, None), [])
        self.assertEqual(languages.of_area(self.app(bodies), work), [])
        app = self.app(bodies, other_languages=True)
        with app.store.connect() as db, patch('machine.store.events.message_check', lambda db, config, area: lambda row: 'private' if row['body'] == SAID['Dutch'] else None):
            self.assertEqual(languages.of_area(app, work), [])  # what is kept private tells nobody its language

    def test_the_one_turn_is_told_only_with_more_than_one_language(self):
        plain = prompts.rules_text(True)
        self.assertNotIn('language:', plain)
        self.assertIn('their messages are in English and Dutch', prompts.rules_text(True, spoken=['English', 'Dutch']))
        self.assertEqual(plain, prompts.rules_text(True, spoken=[]))

    def test_a_run_s_start_says_them_only_with_files_in_search_on_too(self):
        app = self.app([('work-mail', SAID['English'])] * 30 + [('work-mail', SAID['Dutch'])] * 10, other_languages=True)
        app.lookup_side, app.related_found = lambda sid: ('work', ['work-mail'], 'work'), lambda sid, limit: 'LIST'
        self.assertEqual(GraphActionsApp.related_lines(app, 's'), 'LIST')
        app.config['files_in_search'] = True
        self.assertIn('LIST\n\nThe messages here are in English and Dutch', GraphActionsApp.related_lines(app, 's'))
        app.config['other_languages'] = False
        self.assertEqual(GraphActionsApp.related_lines(app, 's'), 'LIST')

    def test_a_draft_in_another_language_than_the_message_it_answers_goes_to_the_full_run(self):
        app = self.app([('work-mail', SAID['English']), ('work-mail', 'ok')], other_languages=True)
        other = lambda text, event: OneTurnApp.one_turn_other_language(app, ('draft', text, {'reply_to': event}))  # noqa: E731
        self.assertTrue(other(SAID['Portuguese'], 1))
        self.assertFalse(other(SAID['English'], 1))
        self.assertFalse(other('4021', 1))  # nothing to tell it by
        self.assertFalse(other(SAID['Portuguese'], 2))
        app.config['other_languages'] = False
        self.assertFalse(other(SAID['Portuguese'], 1))


if __name__ == '__main__':
    unittest.main()
