"""Siri on the iPhone app (mobile/ios/App/App/MachineSiri.swift, mobile/README.md): the rules that are easy to break
by accident. Every shortcut needs the phone unlocked, a send only goes after Siri's own Send confirmation and through
the Machine's siri_send (never a notification button), each phrase says the app's name, at most 10 shortcuts, and the
file is in the app target."""
import pathlib
import re
import unittest

IOS = pathlib.Path(__file__).resolve().parent.parent / 'mobile/ios/App'


class IOSSiri(unittest.TestCase):
    siri = (IOS / 'App/MachineSiri.swift').read_text()

    def test_every_intent_needs_the_phone_unlocked_and_stays_in_siri(self):
        intents = re.findall(r'struct (\w+): AppIntent \{(.*?)\n\}', self.siri, re.S)
        self.assertGreaterEqual(len(intents), 6)
        for name, body in intents:
            self.assertIn('authenticationPolicy: IntentAuthenticationPolicy = .requiresAuthentication', body, name)
            self.assertIn('openAppWhenRun = false', body, name)

    def test_a_send_only_after_siris_own_confirmation_of_the_pinned_draft(self):
        send = re.search(r'struct MachineSendDraft: AppIntent \{(.*?)\n\}', self.siri, re.S).group(1)
        confirm, sent = send.index('requestConfirmation('), send.index('"siri_send"')
        self.assertLess(send.index('"siri_draft"'), confirm)
        self.assertLess(confirm, sent)
        self.assertIn('confirmationActionName: .send', send)
        self.assertIn('["id": todo.id, "confirm": confirm]', send)    # the Machine's one-time id, never a pin of its own
        for shown in ('list("cc")', 'list("bcc")', 'list("attachments")'):
            self.assertIn(shown, send)
        self.assertIn('== "changed"', send)              # a changed draft is asked again, never sent unseen
        self.assertEqual(self.siri.count('"siri_send"'), 1)
        self.assertNotIn('"send"', (IOS / 'Shared/MachineNotice.swift').read_text())  # notification buttons never send
        self.assertNotIn('lineLimit', self.siri)         # the whole draft shows

    def test_shortcuts_say_the_apps_name_at_most_ten(self):
        shortcuts = self.siri[self.siri.index('struct MachineShortcuts: AppShortcutsProvider'):]
        made = re.findall(r'AppShortcut\(intent: \w+\(\), phrases: \[(.*?)\]', shortcuts, re.S)
        self.assertTrue(1 <= len(made) <= 10)
        for phrases in made:
            for phrase in re.findall(r'"((?:[^"\\]|\\.)*)"', phrases):
                self.assertIn(r'\(.applicationName)', phrase)

    def test_snooze_and_done_are_the_notification_buttons_decide_as_siri(self):
        self.assertIn('MachineNotice.decide(id, button, by: "siri-")', self.siri)
        shared = (IOS / 'Shared/MachineNotice.swift').read_text()
        self.assertIn('by: String = "notify-"', shared)

    def test_in_the_app_target_only(self):
        project = (IOS / 'App.xcodeproj/project.pbxproj').read_text()
        self.assertEqual(project.count('MachineSiri.swift in Sources */ = {isa = PBXBuildFile'), 1)
        self.assertEqual(project.count('/* MachineSiri.swift in Sources */,'), 1)


if __name__ == '__main__':
    unittest.main()
