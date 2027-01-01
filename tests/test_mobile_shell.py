"""The phone app (mobile/, mobile/README.md): its JavaScript tests (mobile/tests), and the rules around it that are easy to
break by accident: exact dependency pins, which sites the app's WebView may open, the iOS build only ever started by
hand (macOS minutes cost 10x), and no sign-up or buying anywhere in the app's own pages."""
import json
import os
import pathlib
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
MOBILE = ROOT / 'mobile'

# The few JUnit 4 calls the app's pure unit tests use, and a runner for their @Test methods: the JDK alone runs them.
JUNIT_SHIM = {
    'org/junit/Test.java': '''package org.junit;
import java.lang.annotation.*;
@Retention(RetentionPolicy.RUNTIME) @Target(ElementType.METHOD) public @interface Test {}
''',
    'org/junit/Assert.java': '''package org.junit;
import java.util.Objects;
public final class Assert {
    private Assert() {}
    public static void fail(String m) { throw new AssertionError(m); }
    public static void assertTrue(boolean v) { assertTrue(null, v); }
    public static void assertTrue(String m, boolean v) { if (!v) fail(m == null ? "expected true" : m); }
    public static void assertFalse(boolean v) { assertFalse(null, v); }
    public static void assertFalse(String m, boolean v) { if (v) fail(m == null ? "expected false" : m); }
    public static void assertNull(Object v) { assertNull(null, v); }
    public static void assertNull(String m, Object v) { if (v != null) fail((m == null ? "" : m + ": ") + "expected null, got " + v); }
    public static void assertNotNull(Object v) { if (v == null) fail("expected a value"); }
    public static void assertEquals(Object a, Object b) { assertEquals(null, a, b); }
    public static void assertEquals(String m, Object a, Object b) { if (!Objects.equals(a, b)) fail((m == null ? "" : m + ": ") + "expected <" + a + "> got <" + b + ">"); }
    public static void assertEquals(long a, long b) { assertEquals(null, a, b); }
    public static void assertEquals(String m, long a, long b) { if (a != b) fail((m == null ? "" : m + ": ") + "expected <" + a + "> got <" + b + ">"); }
}
''',
    'ShimRunner.java': '''import java.lang.reflect.*;
public final class ShimRunner {
    public static void main(String[] args) throws Exception {
        int ran = 0, failed = 0;
        for (String name : args) {
            Class<?> c = Class.forName(name);
            for (Method m : c.getDeclaredMethods()) {
                if (!m.isAnnotationPresent(org.junit.Test.class)) continue;
                ran++;
                try {
                    m.invoke(c.getDeclaredConstructor().newInstance());
                } catch (InvocationTargetException e) {
                    failed++;
                    System.out.println("FAIL " + name + "." + m.getName() + ": " + e.getCause());
                }
            }
        }
        System.out.println("ran " + ran + " tests, " + failed + " failed");
        System.exit(failed == 0 && ran > 0 ? 0 : 1);
    }
}
''',
}


class MobileShellTest(unittest.TestCase):
    @unittest.skipUnless(shutil.which('node'), 'needs node')
    def test_javascript(self):
        files = sorted(str(f.relative_to(MOBILE)) for f in (MOBILE / 'tests').glob('*.test.js'))
        self.assertTrue(files)
        # Explicit files: node 24 (CI) takes a directory argument as a module to run, not a folder of tests
        run = subprocess.run(['node', '--test', *files], cwd=MOBILE, capture_output=True, text=True, timeout=120)
        self.assertEqual(run.returncode, 0, run.stdout[-3000:] + run.stderr[-2000:])

    def test_share_and_open_with_reach_new_to_do(self):
        # Android: Share (one or more files, text) and Open with on a PDF, an image or a text file, only as content://
        # links the opening app grants; read off the main thread, with the type's extension when the name has none.
        import xml.etree.ElementTree as ET
        ns = '{http://schemas.android.com/apk/res/android}'
        manifest = ET.parse(MOBILE / 'android/app/src/main/AndroidManifest.xml').getroot()
        filters = {}
        for f in manifest.iter('intent-filter'):
            action = f.find('action').get(ns + 'name').rsplit('.', 1)[-1]
            filters.setdefault(action, []).append([{k.replace(ns, ''): v for k, v in d.attrib.items()} for d in f.findall('data')])
        self.assertIn({'mimeType': 'application/pdf'}, filters['SEND'][0])
        self.assertTrue({'mimeType': 'text/*'} in filters['SEND_MULTIPLE'][0] and {'mimeType': 'application/*'} in filters['SEND_MULTIPLE'][0])
        opened = next(d for d in filters['VIEW'] if {'scheme': 'content'} in d)
        self.assertEqual(sorted(x['mimeType'] for x in opened if 'mimeType' in x), ['application/pdf', 'image/*', 'text/plain'])
        self.assertFalse(any({'scheme': 'file'} in d or {'scheme': 'http'} in d for d in filters['VIEW']))
        # https only for a hosted Machine's front page (test_hosted_machine_links_open_in_the_app)
        self.assertEqual([d for d in filters['VIEW'] if {'scheme': 'https'} in d],
                         [[{'scheme': 'https'}, {'host': '*.app.themachine.computer'}, {'path': '/'}]])
        java = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java').read_text()
        self.assertIn('Intent.ACTION_VIEW.equals(action) && data != null && "content".equals(data.getScheme())', java)
        self.assertIn('new Thread(() -> {\n                JSONObject share = readShare(shared);', java)
        self.assertIn('ShareName.of(displayName(resolver, uri), type)', java)
        # iOS: the share extension keeps the file itself, never the link to it, with its extension once
        swift = (MOBILE / 'ios/App/ShareExtension/ShareViewController.swift').read_text()
        self.assertIn('let type = Self.fileType(p)', swift)
        self.assertIn('$0.conforms(to: .data) && !$0.conforms(to: .url)', swift)
        self.assertIn('Self.fileName(p.suggestedName ?? "file", ut?.preferredFilenameExtension)', swift)
        # iOS: two shares before the app opens are both there. Each keeps a folder of its own (Shared/ShareBox.swift, run by
        # ios.yml's tests/ShareBoxTest.swift); the extension deletes nothing, and the app takes them only for a page that is in
        self.assertNotIn('removeItem', swift)
        self.assertIn('finish(ok: box.keep(dir, text: text, files: files))', swift)
        plugin = (MOBILE / 'ios/App/App/MachineShellPlugin.swift').read_text()
        self.assertEqual(plugin.count('ShareBox.shared()?.next()'), 1)
        self.assertIn('tests/ShareBoxTest.swift', (MOBILE.parent / '.github/workflows/ios.yml').read_text())
        self.assertEqual((MOBILE / 'ios/App/App.xcodeproj/project.pbxproj').read_text()
                         .count('ShareBox.swift in Sources */ = {isa = PBXBuildFile'), 2)  # the app and the extension

    def test_a_share_waits_on_the_phone_until_the_dashboard_can_take_it(self):
        """Shared while the Machine was starting (its short note instead of the dashboard) or while the dashboard's
        sign-in had run out, the share went to that page and was gone with it. Both apps ask the page first, with the
        same probe, and let go of the share only after a yes; on Android a second share waits behind the first."""
        java = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java').read_text()
        swift = (MOBILE / 'ios/App/App/MachineShellPlugin.swift').read_text()
        probe = re.search(r'static final String TAKES_SHARE = "(.*?)";', java)[1]
        self.assertEqual(re.search(r'static let takesShare = "(.*?)"\n', swift)[1], probe)
        hand = java[java.index('private void handShares('):java.index('boolean settled()')]
        self.assertLess(hand.index('evaluateJavascript(TAKES_SHARE'), hand.index('shares.remove()'))
        self.assertIn('if ("true".equals(takes)', hand)
        self.assertIn('if (share != null) shares.add(share);', java)
        hand = swift[swift.index('private func handShare('):swift.index('extension MachineShellPlugin {')]
        self.assertRegex(hand, r'evaluateJavaScript\(MachineShellPlugin\.takesShare\)[\s\S]*if takes as\? Bool == true \{\s*if let share = ShareBox\.shared\(\)\?\.next\(\)')
        for page in (java[java.index('private void onMachinePage('):java.index('private void handShares(')],
                     swift[swift.index('private func onMachinePage('):swift.index('private func inject(')]):
            self.assertNotIn('"share"', page)  # never with the page's first script, which no one answers for
        # The dashboard's own names the probe reads
        self.assertIn('window.machineShare=function', (ROOT / 'dashboard/new-todo.js').read_text())
        self.assertRegex((ROOT / 'dashboard/shell-network.js').read_text(), r'(?m)^let csrfLive=')

    def test_android_reopened_does_not_repeat_the_tap_or_share_it_first_started_with(self):
        """Android keeps the intent that first opened the app and gives it again when it opens the app anew: its process
        ended in the background, or it was picked from the recent apps. Yesterday's notification or share then opened
        again. Taken as an ordinary start, before Capacitor and the plugin read it, unless it never reached the page."""
        activity = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MainActivity.java').read_text()
        create = activity[activity.index('public void onCreate('):activity.index('attach();')]
        self.assertIn('Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY', create)
        self.assertIn('savedInstanceState.getBoolean(SETTLED)', create)
        self.assertLess(create.index('setIntent(new Intent(Intent.ACTION_MAIN))'), create.index('super.onCreate('))
        self.assertIn('out.putBoolean(SETTLED,', activity)

    def test_android_a_sign_in_left_from_the_dashboard_goes_to_the_start_page(self):
        """Signed out on an open dashboard, the app opened the sign-in over it; closing that left the dashboard, which
        reloaded and opened the sign-in again every minute. As on iOS (stopped), the start page says so instead."""
        java = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java').read_text()
        back = java[java.index('protected void handleOnResume()'):java.index('private boolean returning;')]
        self.assertIn('loadUrl(bridge.getLocalUrl() + "/index.html");', back)
        self.assertNotIn('onStartPage()', back)

    def test_ios_a_tap_on_the_apps_own_notification_opens_its_to_do(self):
        """After Do it the app shows "Preparing it" (or that the Machine couldn't be reached) itself. Capacitor passes
        only a push's tap to the page, so tapping this one opened the app and not the to-do."""
        app = (MOBILE / 'ios/App/App/AppDelegate.swift').read_text()
        self.assertRegex(app, r'UNNotificationDefaultActionIdentifier, !\(response\.notification\.request\.trigger is UNPushNotificationTrigger\),\s+'
                              r'let tag = content\.userInfo\["tag"\] as\? String \{ MachineShellPlugin\.tapped\(tag\) \}')
        swift = (MOBILE / 'ios/App/App/MachineShellPlugin.swift').read_text()
        self.assertIn('pendingPlace = todo ? "card=\\(tag)&or=chat" : "chat=\\(tag)"', swift)  # as www/inject.js tapped
        self.assertIn('private static var pendingPlace', swift)  # the tap can start the app

    def test_a_sign_in_says_which_machine_the_app_was_on(self):
        """The browser signed in to another account took the app to that account's Machine without a word. With the
        address the app was on, the account's page says which account it is first (cloud docs/mobile-app.md)."""
        java = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java').read_text()
        start = java[java.index('private void startSignIn('):java.index('private static String b64(')]
        self.assertIn('if (hostedHost(was)) open.appendQueryParameter("was", was);', start)
        swift = (MOBILE / 'ios/App/App/MachineShellPlugin.swift').read_text()
        start = swift[swift.index('private func startSignIn('):swift.index('let session = ASWebAuthenticationSession(')]
        self.assertIn('MachineShellPlugin.hostedHost(was)', start)
        self.assertIn('URLQueryItem(name: "was", value: was)', start)

    def test_android_every_notification_of_its_own_has_its_own_number(self):
        """The sign-in's and the recording's had one: signing in during a recording replaced its Pause and Stop."""
        numbers = [n for f in (MOBILE / 'android/app/src/main/java').rglob('*.kt')
                   for n in re.findall(r'NOTIFICATION_ID = (\d+)', f.read_text())]
        self.assertGreater(len(numbers), 3)
        self.assertEqual(len(numbers), len(set(numbers)))

    def test_a_sign_out_forgets_that_the_phone_registered_for_notifications(self):
        """The app registers its push token again after a week, or when its note of the last time is gone. The account
        drops the registration at a sign-out, so with the note kept, a phone signed in again got nothing for days."""
        key = re.search(r"const KEY = '([\w-]+)'", (MOBILE / 'www/inject.js').read_text())[1]
        shell = (ROOT / 'dashboard/shell-network.js').read_text()
        wipe = shell[shell.index('async function wipe()'):shell.index('return {on,put,read,wipe}')]
        self.assertIn(f"'{key}'", re.search(r'for\(const k of \[(.*?)\]\)localStorage\.removeItem', wipe)[1])

    def test_exact_pins(self):
        pkg = json.loads((MOBILE / 'package.json').read_text())
        for name, version in {**pkg['dependencies'], **pkg.get('devDependencies', {})}.items():
            self.assertRegex(version, r'^\d+\.\d+\.\d+$', name)
        self.assertEqual(pkg['license'], 'AGPL-3.0-only')
        self.assertRegex(pkg['scripts']['cap'], r'@capacitor/cli@\d+\.\d+\.\d+$')
        # The lockfile holds only the app's own packages, with licenses that fit AGPL (the CLI runs through npx)
        lock = json.loads((MOBILE / 'package-lock.json').read_text())['packages']
        for name, entry in lock.items():
            if name:
                self.assertIn(entry.get('license'), {'MIT', 'ISC', 'Apache-2.0', 'BSD-2-Clause', 'BSD-3-Clause', '0BSD'}, name)

    def test_webview_only_opens_machines(self):
        config = json.loads((MOBILE / 'capacitor.config.json').read_text())
        self.assertEqual(config['appId'], 'computer.themachine.app')
        self.assertEqual(sorted(config['server']['allowNavigation']), ['*.app.themachine.computer', '*.ts.net'])
        self.assertNotIn('url', config['server'])  # the start page is the app's own; the Machine is opened from it
        self.assertFalse(config['android']['allowMixedContent'])
        self.assertFalse(config['android']['webContentsDebuggingEnabled'])

    def test_release_build_needs_push_config(self):
        gradle = (MOBILE / 'android/app/build.gradle').read_text()
        guard = gradle[gradle.index("tasks.matching { it.name == 'preReleaseBuild' }"):]
        self.assertIn("if (!file('google-services.json').exists())", guard)
        self.assertIn('throw new GradleException', guard)
        self.assertIn('android/app/google-services.json', (MOBILE / '.gitignore').read_text())

    def test_the_one_build_asks_for_the_call_log_and_never_texts(self):
        """Play gets READ_CALL_LOG under its CRM declaration (mobile/README.md, Calls): one build, no flavors. The app
        still reads nothing until the owner's yes and Android's (CallLogReader.on)."""
        app = MOBILE / 'android/app'
        gradle, manifest = (app / 'build.gradle').read_text(), (app / 'src/main/AndroidManifest.xml').read_text()
        self.assertIn('<uses-permission android:name="android.permission.READ_CALL_LOG" />', manifest)
        self.assertNotIn('productFlavors', gradle)
        self.assertFalse((app / 'src/full').exists() or (app / 'src/play').exists())
        self.assertNotIn('READ_SMS', gradle + manifest)
        reader = (app / 'src/main/java/computer/themachine/app/CallLogReader.java').read_text()
        self.assertIn('return consented(c) && allowed(c) && PhoneUpload.token(c) != null;', reader)

    def test_call_log_permission_taken_away_still_says_off(self):
        """The permission gone (CallLogReader.check, from an upload or from the calls page) drops the yes to calls, and
        on a phone that sends only its calls the token went with it (linked): no upload ever said off, and the Machine
        kept saying Connected. The token stays for that Machine (calls_off) until the phone is removed, another
        Machine is saved or the app signs out, and an upload goes soon; after a restart, any phone with a token gets
        its uploads again (PhoneBoot), not only one still sending calls."""
        app = MOBILE / 'android/app/src/main/java/computer/themachine/app'
        upload, reader, boot = ((app / n).read_text() for n in ('PhoneUpload.java', 'CallLogReader.java', 'PhoneBoot.java'))
        check = re.search(r'static void check\(Context c\) \{(.*?)\n    \}', reader, re.S)[1]
        keep, drop = check.index('PhoneLink.put(c, "calls_off", MachinePushService.machine(c));'), check.index('unlink(c);')
        self.assertLess(check.index('if (PhoneUpload.token(c) != null)'), keep)
        self.assertLess(keep, drop)  # read while the yes still links the token
        self.assertIn('PhoneUpload.soon(c);', check[drop:])
        pairing = (app / 'Pairing.java').read_text()
        linked = re.search(r'static boolean linked\(Map<String, Object> link, String machine\) \{(.*?)\n    \}', pairing, re.S)[1]
        self.assertIn('machine.equals(text(link, "calls_off"))', linked)
        self.assertIn('return PhoneLink.edit(c, link -> Pairing.linked(link, machine));', upload)
        forget = re.search(r'static void forget\(Map<String, Object> link, boolean ended\) \{(.*?)\n    \}', pairing, re.S)[1]
        self.assertIn('"calls_off"', forget)
        self.assertIn('private static final String[] YES = {"consent", "calls", "calls_machine", "calls_off"};', pairing)
        self.assertIn('for (String key : YES) if (from.equals(text(link, key))) link.put(key, to);', pairing)
        on_boot = boot[boot.index('CallLogReader.revive(c);'):]
        self.assertIn('if (PhoneUpload.token(c) != null) {', on_boot)
        self.assertIn('PhoneUpload.heartbeat(c);', on_boot)

    def test_removing_the_phone_clears_the_yes_to_calls(self):
        """The phone removed or Android off on the Machine (forget, ended) also ends the yes to calls and where reading
        stood, and a permission gone does too (check, before each upload and in setup): the calls screen asks again."""
        app = MOBILE / 'android/app/src/main/java/computer/themachine/app'
        upload, reader = (app / 'PhoneUpload.java').read_text(), (app / 'CallLogReader.java').read_text()
        forget = re.search(r'static void forget\(Context c, boolean ended\) \{(.*?)\n    \}', upload, re.S)
        self.assertIsNotNone(forget)
        self.assertIn('Pairing.forget(link, ended);', forget[1])
        self.assertIn('cleared(c);', forget[1])
        # in the same step as the token: Pairing.forget lets go of the yes to calls and where reading stood (CALLS)
        pairing = (app / 'Pairing.java').read_text()
        self.assertIn('private static final String[] CALLS = {"calls", "calls_machine", "calls_after", "calls_since"};', pairing)
        self.assertIn('for (String key : CALLS) link.remove(key);', re.search(r'static void forget\(Map<String, Object> link, boolean ended\) \{(.*?)\n    \}', pairing, re.S)[1])
        cleared = re.search(r'private static void cleared\(Context c\) \{(.*?)\n    \}', upload, re.S)[1]
        self.assertIn('CallLogReader.stop(c);', cleared)
        check = re.search(r'static void check\(Context c\) \{(.*?)\n    \}', reader, re.S)
        self.assertIn('if (!consented(c) || allowed(c)) return;', check[1])
        self.assertIn('unlink(c);', check[1])
        self.assertIn('CallLogReader.check(c);', upload)
        self.assertIn('CallLogReader.check(c);', (app / 'MachineShellPlugin.java').read_text())

    def test_set_up_again_after_a_remove_needs_no_reinstall(self):
        """Removed on the Machine, the phone keeps its old token until its next upload is turned away, and its
        notification access and listener stay as they were. A tap on the page then always gets a new token (replacing
        the old one), never "on" with the old one; the new token's first upload goes at once (the listener doesn't
        connect again to start it); and an old upload turned away meanwhile never forgets the new token. Each load
        (no tap) still keeps the token it has. Only a reinstall cleared it before."""
        app = MOBILE / 'android/app/src/main/java/computer/themachine/app'
        shell, upload = (app / 'MachineShellPlugin.java').read_text(), (app / 'PhoneUpload.java').read_text()
        method = lambda text, name: re.search(r'(?:private |static )*void ' + name + r'\((.*?)\n    \}', text, re.S)[1]
        answer = method(shell, 'answerNotes')
        self.assertIn('if (!tapped && PhoneUpload.token(c) != null) answer(reply, id, "on", null, PhoneUpload.device(c));', answer)
        self.assertIn('else if (!tapped && PhoneUpload.ended(c)) answer(reply, id, "off", null);', answer)
        self.assertIn('else answer(reply, id, "token", null, PhoneUpload.device(c));', answer)
        self.assertIn('answerNotes(reply, id, true);', method(shell, 'notesAllow'))
        self.assertIn('answerNotes(reply, notesId, true);', method(shell, 'notesBack'))
        self.assertIn('answerNotes(reply, id, false);', method(shell, 'notes'))
        keep = re.search(r'static boolean keep\((.*?)\n    \}', upload, re.S)[1]
        self.assertIn('now(c);', keep)
        self.assertNotIn('soon(c);', keep)
        self.assertNotIn('setMinimumLatency', method(upload, 'now'))
        self.assertNotIn('forget(c, true);\n                    return false;', upload)
        self.assertEqual(upload.count('ended(c, p);'), 2)
        ended = re.search(r'private static void ended\(Context c, Pairing p\) \{(.*?)\n    \}', upload, re.S)[1]
        self.assertIn('if (!p.current(link)) return false;', ended)  # the token and pairing it went with, only

    def test_notifications_and_calls_are_separate_connections(self):
        """Each starts from its own page in Connections with its own yes and its own Android permission: notification
        access never chains on to the calls screen or the call log question (it once asked them all in a row), and
        the calls screen is only reached from the calls page (ask "calls" with show)."""
        app = MOBILE / 'android/app/src/main/java/computer/themachine/app'
        shell, upload = (app / 'MachineShellPlugin.java').read_text(), (app / 'PhoneUpload.java').read_text()
        self.assertNotIn('callsOffer', shell)
        method = lambda name: re.search(r'(?:private |static )*void ' + name + r'\((.*?)\n    \}', shell, re.S)[1]
        for name in ('notes', 'notesAllow', 'notesBack', 'answerNotes', 'notesSettings'):
            self.assertNotIn('calls', method(name).replace('callsReply', ''), name)
            self.assertNotIn('READ_CALL_LOG', method(name), name)
        self.assertIn('case "calls":', shell)
        self.assertEqual(shell.count('R.string.calls_title'), 1)
        self.assertIn('calls(reply, id, m.optBoolean("show", false));', shell)
        self.assertEqual(shell.count('Manifest.permission.READ_CALL_LOG}, ASK_CALLS)'), 1)
        self.assertIn('callsAsk(reply, id);', method('calls'))
        # Android's answer goes back to the page: on (or a token to fetch), blocked once it won't ask again, else off
        answered = method('callsAnswered')
        self.assertIn('callsOn(reply, callsId)', answered)
        self.assertIn('again ? "off" : "blocked"', answered)
        self.assertIn('answer(reply, id, "token", null, PhoneUpload.device(c));', method('callsOn'))
        # the token kept for either yes; a calls-only phone says its notifications are off (card, tile, Needs you),
        # on every post, calls' too
        pairing = (app / 'Pairing.java').read_text()
        self.assertIn('machine.equals(text(link, "consent")) || machine.equals(text(link, "calls"))', pairing)
        self.assertIn('if (!linked(link, machine)) return Kept.REFUSED;', pairing)
        # "none" (never said yes: shown off, never asked) apart from "off" (went off after the yes: asked in Needs you)
        self.assertIn('return !consented(c) ? "none" : NotificationReader.allowed(c) ? "on" : "off";', upload)
        self.assertEqual(upload.count(', access(c)), CallLogReader.on(c)));'), 2)
        # and whether it sends its calls now, on every post (the Machine's Android calls tile, phone_calls.state)
        self.assertEqual(upload.count('post(c, p, url, PhoneCalls.said('), 2)
        self.assertEqual(upload.count('post(c, p, url, '), 2)
        # notifications said yes to with access already allowed (no new listener connect): the Machine hears it now
        self.assertEqual(method('notesAllow').count('notesOnNow();') + method('notesBack').count('notesOnNow();'), 2)
        self.assertIn('PhoneUpload.soon(c);', method('notesOnNow'))

    @unittest.skipUnless(shutil.which('javac') or os.environ.get('CI'), 'needs a JDK (CI has one: setup-java in ci.yml)')
    def test_the_apps_pure_java_unit_tests_pass(self):
        """The Android unit tests of the app's pure classes (where uploads go, the pairing, notification and call lines,
        which pages get the microphone, and when), with the JDK alone: no Android SDK, Gradle or emulator. JUnit's few
        calls they use come from a stand-in here, so nothing is downloaded; Gradle's testDebugUnitTest runs the same
        files with JUnit itself."""
        javac, java = shutil.which('javac'), shutil.which('java')
        self.assertTrue(javac and java, 'no JDK: CI sets one up for this file (setup-java in .github/workflows/ci.yml)')
        src = MOBILE / 'android/app/src'
        app, tests = src / 'main/java/computer/themachine/app', src / 'test/java/computer/themachine/app'
        pure = ['PushText', 'PhoneNotes', 'PhoneCalls', 'UploadHost', 'Pairing', 'AppLink', 'MicOrigin', 'MicGate', 'SignInAnswer']
        suites = ['PushTextTest', 'PhoneNotesTest', 'PhoneCallsTest', 'UploadHostTest', 'PairingTest', 'AppLinkTest',
                  'MicOriginTest', 'MicGateTest', 'SignInAnswerTest']
        for name in pure:  # pure: nothing of Android, so these run anywhere
            self.assertNotRegex((app / f'{name}.java').read_text(), r'(?m)^import (android|androidx|org\.json)\.', name)
        with tempfile.TemporaryDirectory() as tmp:
            shim = pathlib.Path(tmp) / 'shim'
            for rel, text in JUNIT_SHIM.items():
                (shim / rel).parent.mkdir(parents=True, exist_ok=True)
                (shim / rel).write_text(text)
            out = pathlib.Path(tmp) / 'out'
            files = [str(p) for p in shim.rglob('*.java')] + [str(app / f'{n}.java') for n in pure] + [str(tests / f'{n}.java') for n in suites]
            built = subprocess.run([javac, '-nowarn', '-d', str(out)] + files, capture_output=True, text=True, timeout=300)
            self.assertEqual(built.returncode, 0, built.stderr[-4000:])
            ran = subprocess.run([java, '-cp', str(out), 'ShimRunner'] + [f'computer.themachine.app.{s}' for s in suites],
                                 capture_output=True, text=True, timeout=300)
            self.assertEqual(ran.returncode, 0, (ran.stdout + ran.stderr)[-4000:])
            self.assertRegex(ran.stdout, r'ran (\d{2,}) tests, 0 failed')

    def test_uploads_go_only_where_the_pairing_says(self):
        """A hosted Machine's name can pass to another account, its slug never: a pairing is bound to the slug host the
        cloud named to the signed-in page around its register, and uploads only there (Pairing; PairingTest runs
        above). A pairing made before slugs keeps its name and asks to be paired again; its token never goes anywhere
        new: nothing probes or looks a slug up later. Every upload's address and token come from one snapshot of the
        pairing (p.target, p.token); each request goes only while the pairing, the sign-in and the address are still the
        snapshot's (p.fresh), else the run ends. Sign-in, sign-out, a rename and a new pairing reach it."""
        app = MOBILE / 'android/app/src/main/java/computer/themachine/app'
        upload = (app / 'PhoneUpload.java').read_text()
        self.assertNotIn('PushText.route(', upload)
        self.assertNotIn('MachinePushService.request(', upload)
        self.assertNotIn('PhoneLink.get(c, "token")', upload)
        for gone in ('probe', 'lookup', 'candidate', 'askUrl', 'upload-host'):
            self.assertNotIn(gone, upload.lower().replace('uploadhost', ''), gone)
        # one url per run, from the pairing's own snapshot; both kinds of upload use it, with that snapshot's token
        self.assertEqual(re.findall(r'String url = [^;]+;', upload), ['String url = p.target(UPLOAD);'])
        self.assertEqual(upload.count('post(c, p, url,'), 2)
        self.assertEqual(re.findall(r'(?<![\w.])call\(([^;]*)\);', upload), ['url, p.token, body'])
        post = re.search(r'private static String\[\] post\(.*?\n    \}', upload, re.S)[0]
        self.assertIn('if (!PhoneLink.edit(c, p::fresh) || !url.equals(p.target(UPLOAD))) return null;', post)
        self.assertLess(post.index('p::fresh'), post.index('call(url'))  # checked before it goes
        self.assertIn('return PhoneLink.edit(c, p::fresh) ? answer : null;', post)
        # only this pairing's queued lines; the calls read and moved on only while it is fresh
        self.assertIn('if (!p.owns(kept)) continue;', upload)
        self.assertIn('PhoneLink.edit(c, link -> p.fresh(link) ? CallLogReader.next(c, size) : null);', upload)
        self.assertIn('if (!p.fresh(link)) return false;', re.search(r'private static boolean taken\(.*?\n    \}', upload, re.S)[0])
        self.assertNotIn('CallLogReader.taken(', upload)
        self.assertIn('PhoneLink.edit(c, link -> p.current(link) ? link.put("batch", size) : null);', upload)
        self.assertNotIn('PhoneLink.put(c, "batch"', upload)
        self.assertNotIn('PhoneQueue.clear(', upload)
        self.assertEqual(upload.count('if (answer == null) return false;'), 2)
        send = re.search(r'private static boolean send\(Context c\) \{.*?\n    \}', upload, re.S)[0]
        self.assertIn('Pairing.repairDue(link, p)', send)
        self.assertIn('return upload(c, p);', send)
        self.assertIn('String url = p.target(UPLOAD);', re.search(r'private static boolean upload\(Context c, Pairing p\) \{.*?\n    \}', upload, re.S)[0])
        call = re.search(r'private static String\[\] call\(.*?\n    \}', upload, re.S)[0]
        self.assertIn('setInstanceFollowRedirects(false)', call)
        # only the snapshot's pairing ends itself on unknown_phone or turned_off
        self.assertEqual(upload.count('ended(c, p);'), 2)
        pairing = (app / 'Pairing.java').read_text()
        target = re.search(r'String target\(String path\) \{.*?\n    \}', pairing, re.S)[0]
        self.assertEqual(target.count('return '), 3)
        self.assertIn('if (auth || paused) return null;', target)
        self.assertIn('return "https://" + host + "/" + path;', target)
        # a notification is queued for the pairing it was accepted for, and only while that one still is (at write)
        reader = (app / 'NotificationReader.java').read_text()
        self.assertIn('String pairing = sbn == null ? null : PhoneUpload.notesPairing(this);', reader)
        self.assertIn('PhoneQueue.add(app, pairing, ', reader)
        queue = (app / 'PhoneQueue.java').read_text()
        self.assertIn('if (pairing == null || !pairing.equals(now.get())) return false;', queue)
        self.assertIn('append(c, Pairing.tag(pairing, line));', queue)
        # where the pairing changes: a new token with its slug, sign-out, a sign-in, a rename and opening the dashboard
        shell = (app / 'MachineShellPlugin.java').read_text()
        self.assertIn('case "signedOut":', shell)
        self.assertIn("ask('signedOut')", (MOBILE / 'www/inject.js').read_text())
        self.assertNotIn('PhoneUpload.signedIn(', shell)
        self.assertLess(shell.index('PhoneUpload.signingIn(getContext());'), shell.index('launchUrl(getActivity(), start)'))
        self.assertIn('PhoneUpload.moved(getContext(), before, url);', shell)  # a sign-in at a renamed Machine's name
        self.assertIn('PhoneUpload.moved(getContext(), before, saved);', shell)
        self.assertIn('PhoneUpload.opened(getContext());', shell)
        # opening the dashboard makes a paired phone check in now, not at its hourly call: one back in reach (network or
        # VPN on again) stops showing "not connected. Open The Machine on it" while the app is open
        self.assertIn('if (held || pairing(c) != null) now(c);', upload)
        self.assertIn('PhoneUpload.keep(getContext(), token, device, saved, host)', shell)
        self.assertIn('Pairing.keep(link, token, device, machine, host, id, time)', upload)
        # another Machine needs the yes said on the app's own screen just now: only the screens' buttons say it
        self.assertEqual(shell.count('PhoneUpload.said(c, "notes");'), 1)
        self.assertEqual(shell.count('PhoneUpload.said(c, "calls");'), 1)
        self.assertEqual(shell.count('&& PhoneUpload.bound(c)'), 2)
        for name in ('PairingTest', 'UploadHostTest'):
            self.assertTrue((MOBILE / f'android/app/src/test/java/computer/themachine/app/{name}.java').exists())

    def test_a_calls_only_phone_keeps_sending_after_a_restart(self):
        """The hourly run and the call log's watch don't outlive a restart of the phone. NotificationReader's reconnect
        sets them again for notifications; a calls-only phone has no listener, so CallLogReader.revive does, when the
        phone starts (PhoneBoot), when the app opens and in the calls page's quiet check."""
        main = MOBILE / 'android/app/src/main'
        app = main / 'java/computer/themachine/app'
        manifest = (main / 'AndroidManifest.xml').read_text()
        reader, shell = (app / 'CallLogReader.java').read_text(), (app / 'MachineShellPlugin.java').read_text()
        revive = re.search(r'static void revive\(Context c\) \{(.*?)\n    \}', reader, re.S)[1]
        self.assertTrue(revive.lstrip().startswith('if (!on(c)) return;'))
        for step in ('PhoneUpload.heartbeat(c);', 'watch(c);', 'PhoneUpload.soon(c);'):
            self.assertIn(step, revive)
        self.assertIn('<uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />', manifest)
        receiver = re.search(r'<receiver\s+android:name="\.PhoneBoot"(.*?)</receiver>', manifest, re.S)
        self.assertIsNotNone(receiver)
        self.assertIn('android.intent.action.BOOT_COMPLETED', receiver[1])
        boot = (app / 'PhoneBoot.java').read_text()
        self.assertIn('if (!Intent.ACTION_BOOT_COMPLETED.equals(intent.getAction())) return;', boot)
        self.assertIn('CallLogReader.revive(c);', boot)
        load = re.search(r'public void load\(\) \{(.*?)\n    \}', shell, re.S)[1]
        self.assertIn('CallLogReader.revive(getContext());', load)
        calls = re.search(r'private void calls\(JavaScriptReplyProxy reply, String id, boolean ask\) \{(.*?)\n    \}', shell, re.S)[1]
        quiet = re.search(r'if \(!ask\) \{(.*?)\n        \}', calls, re.S)[1]
        self.assertIn('CallLogReader.revive(c);', quiet)

    def test_ios_build_only_by_hand(self):
        flow = (ROOT / '.github/workflows/ios.yml').read_text()
        on = re.search(r'^on:\n((?:  .*\n|\n)*)', flow, re.M).group(1)
        triggers = [l.strip() for l in on.splitlines() if re.match(r'  \S', l) and not l.strip().startswith('#')]
        self.assertEqual(triggers, ['workflow_dispatch:'])
        # Signing secrets only on the upload steps and the App Review job, only in this repository, and the key file never
        # outlives the run
        upload = flow[flow.index('- name: Archive and upload to TestFlight'):]
        self.assertIn("github.repository == 'Salesflare/TheMachine'", upload)
        self.assertIn("trap 'rm -f \"$key\"' EXIT", upload)
        review = flow[flow.index('\n  review:'):flow.index('\n  ios:\n')]
        self.assertIn("if: ${{ inputs.review_version != '' && github.repository == 'Salesflare/TheMachine' }}", review)
        self.assertIn("trap 'rm -f \"$key\"' EXIT", review)
        self.assertEqual(flow.count('secrets.'), upload.count('secrets.') + review.count('secrets.'))
        # What someone types reaches the script as environment, never as shell; and it only reads unless submit is ticked
        self.assertNotIn('inputs.', review[review.index('        run: |'):])
        self.assertRegex(flow, r'submit:\n        description: .*\n        type: boolean\n        default: false')
        script = (ROOT / '.github/scripts/asc-submit-review.mjs').read_text()
        read_only = script[script.index('const app = '):script.index("if (SUBMIT !== 'true' && PREPARE !== 'true') process.exit(0);")]
        self.assertNotRegex(read_only, r"asc\('(?!GET)")
        # Making a version ready stops before anything is sent to App Review, and can't be ticked together with submit
        self.assertIn("if (SUBMIT === 'true' && PREPARE === 'true') stop(", read_only)
        ready = script[:script.index("nothing submitted');\n  process.exit(0);")]
        self.assertNotRegex(ready, r"asc\('(POST|PATCH)', [`']reviewSubmission")
        self.assertRegex(flow, r'prepare:\n        description: .*\n        type: boolean\n        default: false')
        # Nothing uploads unless the archive holds the app and both extensions, each with the app group
        check = upload[upload.index(' archive |'):upload.index('-exportArchive')]
        for bundle in ('App.app', 'ShareExtension.appex', 'NotificationService.appex', 'group.computer.themachine.app',
                       r'applinks:\*\.app\.themachine\.computer'):
            self.assertIn(bundle, check)
        actions = re.findall(r'uses: (\S+)', flow)
        self.assertEqual(len(actions), flow.count('uses:'))
        self.assertGreaterEqual(len(actions), 1)
        for uses in actions:
            self.assertRegex(uses, r'@[0-9a-f]{40}$')

    def test_hosted_machine_links_open_in_the_app(self):
        """A hosted Machine's dashboard link (task_sync's "Open in The Machine" and "Chat", #card= or #chat=) opens the
        app when it is there: Android App Links with autoVerify and iOS universal links, for *.app.themachine.computer,
        verified with the cloud's /.well-known files (cloud repo, cloud/app_links.py). The saved Machine's own opens at
        its to-do; anything else goes to the browser and never back into the app (AppLinkTest has the cases)."""
        import xml.etree.ElementTree as ET
        ns = '{http://schemas.android.com/apk/res/android}'
        manifest = ET.parse(MOBILE / 'android/app/src/main/AndroidManifest.xml').getroot()
        verified = [f for f in manifest.iter('intent-filter') if f.get(ns + 'autoVerify') == 'true']
        self.assertEqual(len(verified), 1)
        f = verified[0]
        self.assertEqual([a.get(ns + 'name') for a in f.findall('action')], ['android.intent.action.VIEW'])
        self.assertEqual(sorted(c.get(ns + 'name') for c in f.findall('category')),
                         ['android.intent.category.BROWSABLE', 'android.intent.category.DEFAULT'])
        self.assertEqual([{k.replace(ns, ''): v for k, v in d.attrib.items()} for d in f.findall('data')],
                         [{'scheme': 'https'}, {'host': '*.app.themachine.computer'}, {'path': '/'}])
        app = MOBILE / 'android/app/src/main/java/computer/themachine/app'
        shell = (app / 'MachineShellPlugin.java').read_text()
        linked = re.search(r'private void linked\(Uri link\) \{(.*?)\n    \}', shell, re.S)[1]
        self.assertIn('AppLink.place(link.toString(), machine())', linked)
        self.assertIn('openBrowser(link);', linked)
        # Where a link for the browser lands is AppLink.browser (AppLinkTest: the default browser, never the app); the
        # intent is a plain https view pinned to it, and the manifest lets the app see the browsers
        browser = re.search(r'private void openBrowser\(Uri link\) \{(.*?)\n    \}', shell, re.S)[1]
        self.assertIn('AppLink.browser(', browser)
        self.assertIn('new Intent(Intent.ACTION_VIEW, link).addCategory(Intent.CATEGORY_BROWSABLE).setPackage(browser)', browser)
        self.assertNotIn('setSelector', browser)
        seen = [f for q in manifest.iter('queries') for f in q.findall('intent')
                if [a.get(ns + 'name') for a in f.findall('action')] == ['android.intent.action.VIEW']]
        self.assertTrue(any({'scheme': 'https'} == {k.replace(ns, ''): v for d in f.findall('data') for k, v in d.attrib.items()}
                            for f in seen))
        # One place sets a checked #part on the open dashboard, on each platform
        self.assertEqual(shell.count('location.hash='), 1)
        self.assertIn('private void showPart(String part) {', shell)
        self.assertGreaterEqual(shell.count('showPart('), 4)
        # iOS: the app's entitlement (not the extensions'), handled by the plugin; Safari's view for anything else
        entitlements = (MOBILE / 'ios/App/App/App.entitlements').read_text()
        domains = re.search(r'<key>com.apple.developer.associated-domains</key>\s*<array>(.*?)</array>', entitlements, re.S)[1]
        self.assertEqual(re.findall(r'<string>(.*?)</string>', domains), ['applinks:*.app.themachine.computer'])
        for ext in ('ShareExtension/ShareExtension.entitlements', 'NotificationService/NotificationService.entitlements'):
            self.assertNotIn('associated-domains', (MOBILE / 'ios/App' / ext).read_text())
        swift = (MOBILE / 'ios/App/App/MachineShellPlugin.swift').read_text()
        self.assertIn('name: .capacitorOpenUniversalLink', swift)
        self.assertIn('MachineShellPlugin.linkPlace(url.absoluteString, self.machine)', swift)
        self.assertIn('SFSafariViewController(url: url)', swift)
        self.assertEqual(swift.count('location.hash='), 1)
        self.assertIn('private func showPart(_ part: String) {', swift)
        # another #part of the dashboard goes to the browser as it is, on both (no "" for it)
        self.assertIn('options: .regularExpression) != nil ? part : nil', swift)
        self.assertIn('PLACE.matcher(part).matches() ? part : null;', (app / 'AppLink.java').read_text())
        # one rule on both: the same pattern for a to-do's place
        self.assertIn('Pattern.compile("(?:card|chat)=[a-f0-9]{16}")', (app / 'AppLink.java').read_text())
        self.assertIn('"^(?:card|chat)=[a-f0-9]{16}\\\\z"', swift)

    def test_android_opens_gmail_links_in_the_gmail_app(self):
        # a mail's Open in Gmail on Android: the Gmail app by its package, else the phone's browser as any link
        java = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java').read_text()
        self.assertIn('GMAIL_HOST = "mail.google.com", GMAIL_APP = "com.google.android.gm"', java)
        outside = java[java.index('private void openOutside'):]
        outside = outside[:outside.index('\n    }\n')]
        self.assertLess(outside.index('.setPackage(GMAIL_APP)'), outside.index('Intent intent = new Intent(Intent.ACTION_VIEW, url);'))
        self.assertIn('GMAIL_HOST.equals(url.getHost())', outside)

    def test_native_sides_agree(self):
        java = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java').read_text()
        swift = (MOBILE / 'ios/App/App/MachineShellPlugin.swift').read_text() + (MOBILE / 'ios/App/Shared/MachineNotice.swift').read_text()  # MachineAddress: the app's and the extension's
        js = (MOBILE / 'www/app.js').read_text()
        methods = sorted(set(re.findall(r'shell\.(\w+)\(', js)))
        self.assertGreater(len(methods), 4, 'the calls app.js makes')
        for method in methods:
            self.assertIn(f'public void {method}(PluginCall', java, method)
            self.assertIn(f'name: "{method}"', swift, method)
        hosted = (MOBILE / 'android/app/src/main/java/computer/themachine/app/UploadHost.java').read_text()
        self.assertIn('static final String HOSTED = UploadHost.HOSTED;', java)  # the hosted domain, said once
        self.assertIn('static final String HOSTED = "app.themachine.computer";', hosted)
        for side in (java + hosted, swift):
            self.assertIn('app.themachine.computer', side)
            self.assertIn('computer.themachine.app', side)
        project = (MOBILE / 'ios/App/App.xcodeproj/project.pbxproj').read_text()
        for name in ('MachineShellPlugin.swift in Sources', 'ShareViewController.swift in Sources',
                     'ShareExtension.appex in Embed App Extensions', 'CODE_SIGN_ENTITLEMENTS = App/App.entitlements',
                     'NotificationService.swift in Sources', 'NotificationService.appex in Embed App Extensions',
                     'PRODUCT_BUNDLE_IDENTIFIER = computer.themachine.app.notifications;'):
            self.assertIn(name, project)
        self.assertEqual(project.count('MachineNotice.swift in Sources */ = {isa = PBXBuildFile'), 2)  # the app and the extension
        manifest = (MOBILE / 'android/app/src/main/AndroidManifest.xml').read_text()
        self.assertIn('android:networkSecurityConfig="@xml/network_security_config"', manifest)
        self.assertIn('cleartextTrafficPermitted="false"', (MOBILE / 'android/app/src/main/res/xml/network_security_config.xml').read_text())
        self.assertNotIn('armv7', (MOBILE / 'ios/App/App/Info.plist').read_text())
        # FCM's status bar icon: a monochrome one in every density, not the launcher icon (a plain circle)
        self.assertIn('android:resource="@drawable/ic_stat_notify"', manifest)
        for density in ('mdpi', 'hdpi', 'xhdpi', 'xxhdpi', 'xxxhdpi'):
            self.assertTrue((MOBILE / f'android/app/src/main/res/drawable-{density}/ic_stat_notify.png').exists(), density)

    def test_native_sides_take_only_443_and_8443(self):
        # The JavaScript side is tested in mobile/tests; the native checks must allow the same two ports, no others.
        java = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java').read_text()
        swift = (MOBILE / 'ios/App/App/MachineShellPlugin.swift').read_text() + (MOBILE / 'ios/App/Shared/MachineNotice.swift').read_text()  # MachineAddress: the app's and the extension's
        self.assertIn('static final int OWN_PORT = 8443;', java)
        self.assertIn('(port != 443 && port != OWN_PORT)) return null;', java)
        self.assertIn('static let ownPort = 8443', swift)
        self.assertIn('port == 443 || port == ownPort else { return nil }', swift)
        for side in (java, swift):
            self.assertNotIn('8080', side)

    def test_native_sides_take_a_dashboards_own_domain_and_check_it_first(self):
        # A self-hosted Machine on its own https domain, not only .ts.net: the same rule on both sides as in
        # www/machine-url.js (ownHost), its JVM test (android/app/src/test), and a manifest check before it is saved
        # that follows no redirects (www/app.js check, machine-url.js isMachine).
        java = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java').read_text()
        swift = (MOBILE / 'ios/App/App/MachineShellPlugin.swift').read_text() + (MOBILE / 'ios/App/Shared/MachineNotice.swift').read_text()  # MachineAddress: the app's and the extension's
        js = (MOBILE / 'www/machine-url.js').read_text()
        self.assertIn('if (!ownHost(host) || (port != 443 && port != OWN_PORT)) return null;', java)
        self.assertIn('guard ownHost(host), port == 443 || port == ownPort else { return nil }', swift)
        for side in (java, swift, js):
            self.assertIn('[a-z]{2,63}', side)  # a top level of letters: never an IP address
            self.assertIn('.ts.net', side)
        # The code scanned in Settings, Apps takes the same addresses as typing one (it did nothing for an own domain)
        self.assertIn('if (url != null && ownHost(Uri.parse(url).getHost())) {', java[java.index('"connect".equals(data.getHost())'):])
        connect = swift[swift.index('if url.host == "connect"'):swift.index('} else if url.host == "share"')]
        self.assertIn('MachineShellPlugin.ownHost(', connect)
        self.assertNotIn('tailnetHost', connect)
        self.assertIn('c.setInstanceFollowRedirects(false);', java)
        # Only the start page may ask (a Machine's page could otherwise read other sites through it)
        self.assertRegex(java, r'public void check\(PluginCall call\) \{\s+bridge\.executeOnMainThread\(\(\) -> \{[^\n]*\n\s+if \(!onStartPage\(\)\)')
        self.assertRegex(swift, r'@objc func check\(_ call: CAPPluginCall\) \{\s+DispatchQueue\.main\.async \{[^\n]*\n\s+guard self\.onStartPage')
        self.assertIn('"manifest.webmanifest"', java)
        self.assertIn('completionHandler(nil)', swift)
        self.assertIn('"manifest.webmanifest"', swift)
        self.assertIn('.ephemeral', swift)
        self.assertIn("'Use the owner-authenticated Tailscale dashboard'", js)
        test = (MOBILE / 'android/app/src/test/java/computer/themachine/app/MachineAddressTest.java').read_text()
        self.assertIn('https://my.themachine.computer/', test)
        # The dashboard's own words that check: the manifest's name and its refusal for someone not its owner
        self.assertEqual(json.loads((ROOT / 'manifest.webmanifest').read_text())['name'], 'The Machine')
        self.assertIn("'Use the owner-authenticated Tailscale dashboard'", (ROOT / 'machine/web/handler.py').read_text())


    def test_the_assistant_gesture_asks_nothing_of_the_screen_and_stays_in_androids_list(self):
        app = MOBILE / 'android/app/src/main'
        manifest = (app / 'AndroidManifest.xml').read_text()
        assist = (app / 'java/computer/themachine/app/AssistActivity.java').read_text()
        entry = re.search(r'<activity\s+android:name="\.AssistActivity".*?</activity>', manifest, re.S)[0]
        self.assertIn('android.intent.action.ASSIST', entry)
        self.assertIn('android.intent.category.DEFAULT', entry)
        self.assertIn('android:exported="true"', entry)
        # Android takes the role from an app whose activity is switched off, so no flag and no sign-out may do that
        self.assertNotIn('android:enabled', entry)
        self.assertNotIn('setComponentEnabledSetting', ''.join(p.read_text() for p in (app / 'java').rglob('*.*') if p.suffix in ('.java', '.kt')))
        # No voice service (it is what gets a screen's text and picture), and what Android sends along is not looked at
        self.assertNotIn('BIND_VOICE_INTERACTION', manifest)
        self.assertNotIn('getIntent()', assist)
        self.assertLess(assist.index('requestDismissKeyguard'), assist.index('onDismissSucceeded'))

    def test_web_features_only_for_the_machine(self):
        # What a browser gives the dashboard (the microphone, downloads, Back) the app gives it too, only on the Machine's
        # own address: Capacitor's own web listener list drops one a plugin adds while it loads, so MainActivity attaches
        java = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java').read_text()
        main = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MainActivity.java').read_text()
        swift = (MOBILE / 'ios/App/App/MachineShellPlugin.swift').read_text()
        manifest = (MOBILE / 'android/app/src/main/AndroidManifest.xml').read_text()
        self.assertLess(main.index('super.onCreate'), main.index('.attach();'))
        self.assertRegex(main, r'if \(webView\.canGoBack\(\)\) webView\.goBack\(\);\s+else moveTaskToBack\(true\);')
        for perm in ('RECORD_AUDIO', 'MODIFY_AUDIO_SETTINGS'):
            self.assertIn(f'android.permission.{perm}', manifest)
        self.assertIn('<uses-permission android:name="android.permission.CAMERA" />', manifest)
        for feature in ('camera', 'camera.autofocus'):
            self.assertIn(f'<uses-feature android:name="android.hardware.{feature}" android:required="false" />', manifest)
        self.assertIn('<uses-feature android:name="android.hardware.microphone" android:required="false" />', manifest)
        # The microphone only, only for the Machine; nothing else a page asks for
        # (MicGate: audio only, the saved origin exactly, right after the main frame's word through MachinePhone)
        self.assertIn('if (step == MicGate.Step.DENY) {\n                request.deny();', java)
        self.assertIn('case "micIntent":', java)
        # The phone's questions and its settings page: asked by the Machine's own page only
        self.assertIn('"MachinePhone", Collections.singleton(origin)', java)
        self.assertEqual(java.count('if (!mainFrame || !isMachine(source) || message.getData() == null) return;'), 2)
        self.assertIn('addScriptMessageHandler(PhoneHandler(plugin: self), contentWorld: .page, name: "machinePhone")', swift)
        self.assertIn('guard message.frameInfo.isMainFrame, let plugin = plugin, plugin.isMachine(message.frameInfo.securityOrigin)', swift)
        self.assertIn('Settings.ACTION_APPLICATION_DETAILS_SETTINGS', java)
        self.assertIn('UIApplication.openSettingsURLString', swift)
        self.assertIn('"MachineFiles", Collections.singleton(origin)', java)  # the files bridge exists only on that address
        self.assertIn('if (!mainFrame || !isMachine(source) ||', java)
        self.assertIn('type == .microphone && frame.isMainFrame && plugin?.isMachine(origin) == true ? .grant : .deny', swift)
        self.assertIn('guard message.frameInfo.isMainFrame, plugin?.isMachine(message.frameInfo.securityOrigin) == true', swift)
        self.assertIn('NSMicrophoneUsageDescription', (MOBILE / 'ios/App/App/Info.plist').read_text())
        # The camera: a live view for the Machine's own page on Android, video alone, through a gate of its own (MicGateTest); on iOS
        # only the system's photo taker, from a file field with capture. Android refuses that one while CAMERA is declared and not
        # allowed, so the phone is asked first, and a No opens the phone's pictures
        self.assertIn('final MicGate cameraGate = new MicGate(MicOrigin.VIDEO);', java)
        self.assertEqual(java.count('request.grant(new String[] { MicOrigin.VIDEO })'), 2)
        self.assertIn('viewPermission.launch(Manifest.permission.CAMERA);', java)
        self.assertIn('case "cameraIntent":', java)
        self.assertRegex(java, r'if \(granted\) launchCapture\(\);\s+else pickInstead\(\);')
        self.assertIn('<key>NSCameraUsageDescription</key>', (MOBILE / 'ios/App/App/Info.plist').read_text())

if __name__ == '__main__':
    unittest.main()


class IOSNotifications(unittest.TestCase):
    """The Notification Service extension and the notification buttons (Shared/MachineNotice.swift)."""
    IOS = MOBILE / 'ios/App'

    def test_the_extension_is_a_notification_service_in_the_app_group(self):
        info = (self.IOS / 'NotificationService/Info.plist').read_text()
        self.assertIn('<string>com.apple.usernotifications.service</string>', info)
        self.assertIn('$(PRODUCT_MODULE_NAME).NotificationService', info)
        for entitlements in ('App/App.entitlements', 'NotificationService/NotificationService.entitlements'):
            self.assertIn('<string>group.computer.themachine.app</string>', (self.IOS / entitlements).read_text())
        # no new entitlement: only the app group, in the extension as in the Share extension
        self.assertEqual((self.IOS / 'NotificationService/NotificationService.entitlements').read_text(),
                         (self.IOS / 'ShareExtension/ShareExtension.entitlements').read_text())
        self.assertIn('<string>remote-notification</string>', (self.IOS / 'App/Info.plist').read_text())  # the clear push

    def test_buttons_unlock_first_and_never_send(self):
        shared = (self.IOS / 'Shared/MachineNotice.swift').read_text()
        self.assertIn('["prepare": "accept", "snooze": "snooze", "snooze2h": "snooze", "done": "complete"]', shared)
        # every button that runs needs the unlock; only the ones that open the to-do in the app (nothing runs) open it
        self.assertIn('options: opens.contains(id) ? [.foreground] : [.authenticationRequired]', shared)
        self.assertIn('static let opens: Set<String> = ["open", "draft", "answer", "signin"]', shared)
        self.assertEqual(shared.count('.foreground'), 1)
        self.assertNotIn('"send"', shared)
        self.assertIn('kSecAttrAccessibleAfterFirstUnlockThisDeviceOnly', shared)
        self.assertIn('completionHandler(nil)', shared)  # never follows a redirect
        app = (self.IOS / 'App/AppDelegate.swift').read_text()
        self.assertIn('MachineActions.shared.install()', app)
        self.assertIn('"clear"', app)
        plugin = (self.IOS / 'App/MachineShellPlugin.swift').read_text()
        for call in ('MachineActions.shared.install()', 'MachineNotice.sweep()', 'MachineNotice.forget()', 'keepSignIn(saved)', '"fetch": true'):
            self.assertIn(call, plugin)

    def test_ios_a_press_is_kept_until_the_machine_has_it(self):
        # Kept before the first try, sent again with the same key (the Machine counts one id once), and gone only once the
        # Machine has it, won't do it, or it means nothing any more. PressBox itself: ios.yml's tests/PressBoxTest.swift.
        app = (self.IOS / 'App/AppDelegate.swift').read_text()
        came = app[app.index('didReceive response: UNNotificationResponse'):app.index('// MARK: a press reaches the Machine')]
        self.assertLess(came.index('PressBox.shared()?.keep(press)'), came.index('self.send(press'))
        self.assertEqual(app.count('UUID()'), 1)
        self.assertIn('MachineNotice.decide(press.tag, press.action, key: press.key', app)
        # Another Machine's press is never sent, and a redirect with the sign-in is never followed (no background URLSession)
        self.assertLess(app.index('on != press.machine { box?.drop(press)'), app.index('MachineNotice.decide(press.tag'))
        self.assertNotIn('URLSessionConfiguration.background', app + (self.IOS / 'Shared/MachineNotice.swift').read_text())
        plugin = (self.IOS / 'App/MachineShellPlugin.swift').read_text()
        self.assertEqual(plugin.count('MachineActions.shared.flush'), 2)  # in front again, and once the sign-in is kept
        self.assertIn('PressBox.shared()?.clear()', plugin)
        info = (self.IOS / 'App/Info.plist').read_text()
        task = re.search(r'static let refresh = "([^"]+)"', app).group(1)
        self.assertRegex(info, r'<key>BGTaskSchedulerPermittedIdentifiers</key>\s*<array>\s*<string>' + re.escape(task) + '</string>')
        self.assertIn('<string>fetch</string>', info)
        self.assertIn('tests/PressBoxTest.swift', (MOBILE.parent / '.github/workflows/ios.yml').read_text())

    def test_android_a_press_is_kept_until_the_machine_has_it(self):
        # As on the iPhone (above): kept before the first try, one key, and gone only once the Machine has it, won't do it, or
        # it means nothing any more. When that is: PushTextTest, run above. The real thing: PressTest on an emulator.
        java = MOBILE / 'android/app/src/main/java/computer/themachine/app'
        came, kept = (java / 'NotificationActions.java').read_text(), (java / 'NoticePress.java').read_text()
        self.assertLess(came.index('NoticePress.keep(c, press)'), came.index('NoticePress.send(c, press.tag'))
        self.assertLessEqual(int(re.search(r'AT_ONCE = ([\d_]+);', came)[1]), 8000)  # Android kills the app at 10 s
        self.assertIn('send.join(AT_ONCE)', came)
        self.assertEqual((came + kept).count('randomUUID()'), 1)
        self.assertIn('PushText.decide(tag, press.action, press.key', kept)
        self.assertIn('.commit()', kept[kept.index('static boolean keep('):kept.index('static Press waiting(')])  # on the disk, not soon
        self.assertLess(kept.index('!machine.equals(press.machine)'), kept.index('= decide(c, machine'))
        self.assertIn('NoticePress.flush(this)', (java / 'MainActivity.java').read_text())
        push = (java / 'MachinePushService.java').read_text()
        self.assertIn('NoticePress.flush(c)', push)
        self.assertIn('setInstanceFollowRedirects(false)', push)
        self.assertIn('NoticePress.forget(getContext())', (java / 'MachineShellPlugin.java').read_text())
        manifest = (MOBILE / 'android/app/src/main/AndroidManifest.xml').read_text()
        self.assertRegex(manifest, r'android:name="\.NoticePress"\s+android:permission="android.permission.BIND_JOB_SERVICE"\s+android:exported="false"')

    def test_a_refused_saved_address_gets_no_request(self):
        # An older build may have kept a tenant's address (under themachine.computer) and its cookies in the app group's
        # keychain. The extension, Siri and the buttons read it through saved(), which takes only an address the app's
        # own check (MachineAddress, shared) still takes as it is: otherwise no request is built and no cookie sent.
        shared = (self.IOS / 'Shared/MachineNotice.swift').read_text()
        saved = shared[shared.index('static func saved()'):shared.index('static func forget()')]
        self.assertIn('MachineAddress.normalMachine(machine) == machine else { return nil }', saved)
        self.assertNotIn('hasPrefix("https://")', saved)
        self.assertIn('guard MachineAddress.normalMachine(machine) == machine else { return forget() }', shared)
        call = shared[shared.index('private static func call('):shared.index('/// An action on the owner')]
        self.assertIn('guard let s = saved(), let url = URL(string: s.machine + path)', call)
        self.assertLess(call.index('saved()'), call.index('Cookie'))
        self.assertIn('if host != zone && !host.hasSuffix("." + zone) { return true }', shared)
        self.assertIn('return parts.count == 3 && !cloudNames.contains(String(parts[0]))', shared)
        plugin = (self.IOS / 'App/MachineShellPlugin.swift').read_text()
        self.assertIn('static func normalMachine(_ text: String?) -> String? { MachineAddress.normalMachine(text) }', plugin)
        self.assertNotIn('host.hasSuffix("." + zone)', plugin)  # one check, not two copies

    def test_one_list_of_the_clouds_own_names(self):
        # Right under themachine.computer a self-hosted Machine's name is taken, but not one the cloud serves itself. The
        # phone app (its page, Android, iOS) and the browser extension (sync.js, or address.js once it moves there)
        # refuse the same names.
        def names(source, pattern, where):
            match = re.search(pattern, source)
            self.assertIsNotNone(match, where)
            return re.findall(r'["\']([a-z0-9-]+)["\']', match.group(1))
        sources = [ROOT / 'extension' / name for name in ('sync.js', 'address.js')]
        extension = names(''.join(p.read_text() for p in sources if p.exists()),
                          r"const CLOUD_NAMES = \[([^\]]*)\];", 'extension')
        self.assertIn('mcp', extension)
        self.assertIn('app', extension)
        for path, pattern in (
                ('mobile/www/machine-url.js', r"const CLOUD_NAMES = \[([^\]]*)\];"),
                ('mobile/android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java',
                 r'List<String> CLOUD_NAMES = java\.util\.Arrays\.asList\(([^)]*)\);'),
                ('mobile/ios/App/Shared/MachineNotice.swift', r'static let cloudNames: \[String\] = \[([^\]]*)\]')):
            self.assertEqual(names((ROOT / path).read_text(), pattern, path), extension, path)
        java = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java').read_text()
        self.assertIn('return parts.length == 3 && !CLOUD_NAMES.contains(parts[0]);', java)
        siri = (self.IOS / 'App/MachineSiri.swift').read_text()
        self.assertIn('MachineNotice.saved() != nil', siri)

    def test_ios_never_stays_blank_after_sleep(self):
        # The page's process ended or hangs after the computer or phone slept: the WebView stays white until the app is
        # closed. The plugin hears the end before Capacitor (whose own reload is lost while the app is away), and checks
        # the page on every return, opening it again when it doesn't answer in time. Never in a loop.
        plugin = (self.IOS / 'App/MachineShellPlugin.swift').read_text()
        watch = plugin[plugin.index('private final class PageWatch'):]
        watch = watch[:watch.index('\n}\n')]
        self.assertIn('func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {\n        plugin?.pageEnded()\n'
                      '        inner?.webViewWebContentProcessDidTerminate?(webView)', watch)
        self.assertIn('inner?.responds(to: aSelector) == true ? inner : nil', watch)  # Capacitor's delegate does the rest
        self.assertIn('webView.navigationDelegate = self.pageWatch', plugin)
        # every way back: in front, unlocked, the network back, a wake (a late timer tick), the process gone
        for back in ('UIApplication.didBecomeActiveNotification', 'UIApplication.willEnterForegroundNotification',
                     'UIApplication.protectedDataDidBecomeAvailableNotification'):
            self.assertIn(back, plugin)
        check = plugin[plugin.index('    func checkPage() {'):plugin.index('    private func showOffline() {')]
        self.assertIn('if pageGone || webView.url == nil { return reopen() }', check)
        self.assertIn('evaluateJavaScript(MachineShellPlugin.pageProbe)', check)
        self.assertIn('asyncAfter(deadline: .now() + MachineShellPlugin.pageAnswer) { finish(nil) }', check)
        self.assertIn('applicationState != .background', check)
        for caller in ('@objc private func becameActive() {\n        activeAt = Date()\n        checkPage()', '@objc private func cameBack() { checkPage() }',
                       'if self.networkWasDown { self.networkWasDown = false; self.checkPage() }',
                       'if late || back || self.sleptLong { self.checkPage() }'):
            self.assertIn(caller, plugin)
        reopen = plugin[plugin.index('    private func reopen(force: Bool = false) {'):]
        reopen = reopen[:reopen.index('\n    }\n')]
        self.assertIn('force || Date().timeIntervalSince(lastReopen) > MachineShellPlugin.reopenGap', reopen)
        # dropped as too soon: checked again once the gap is over, never lost
        self.assertIn('asyncAfter(deadline: .now() + MachineShellPlugin.reopenGap) { [weak self] in\n'
                      '                    self?.againSoon = false\n                    self?.checkPage()', reopen)
        self.assertIn('webView.load(URLRequest(url: target))', reopen)

    def test_ios_never_blank_when_the_page_answers_but_shows_nothing(self):
        # A white page still answers a script: an empty answer on the way (an empty error page, the Machine's restarting
        # note), a load that never ended, a window a Mac's sleep left white. The app asks what the page shows, opens it
        # again once, then shows its own offline page with Try again; a stuck load gets that page too. A long sleep on
        # a Mac opens the page again unless the owner has something typed or open. Cmd+R is always a way back.
        plugin = (self.IOS / 'App/MachineShellPlugin.swift').read_text()
        probe = plugin[plugin.index('static let pageProbe'):plugin.index('\n\n', plugin.index('static let pageProbe'))]
        for part in ("document.contentType==='application/json'", "(b.innerText||'').trim()", "querySelector('img,svg,canvas,video,iframe')",
                     "typeof pageInUse==='function'&&pageInUse()", "return 'empty'", "return 'busy'", "return 'shown'"):
            self.assertIn(part, probe)
        # the dashboard keeps the name the app asks for
        self.assertIn('\nconst pageInUse=()=>', (ROOT / 'dashboard/shell-tabs.js').read_text())
        check = plugin[plugin.index('    func checkPage() {'):plugin.index('    private func showOffline() {')]
        self.assertIn('Date().timeIntervalSince(started) > MachineShellPlugin.loadLimit', check)
        self.assertIn('webView.stopLoading()\n            return showOffline()', check)
        self.assertIn('if self.badTries >= 2 { self.showOffline() } else { self.reopen(force: true) }', check)
        self.assertIn('guard MachineShellPlugin.onMac else { return self.reopen() }', check)
        self.assertIn('if !inUse && sleptLong { return reopen(force: true) }', plugin)
        offline = plugin[plugin.index('    private func showOffline() {'):]
        self.assertIn('appendingPathComponent("offline.html")', offline[:offline.index('\n    }\n')])
        # a page that loaded is asked too, and a load that started is asked once it should have ended
        self.assertIn('asyncAfter(deadline: .now() + MachineShellPlugin.afterLoad) { [weak self] in self?.checkPage() }', plugin)
        self.assertIn('if self?.loadStarted == started { self?.checkPage() }', plugin)
        # the sleep is counted by the clocks, so one made of short wakes, or one whose check came to nothing, isn't missed
        self.assertIn('static let onMac = ProcessInfo.processInfo.isiOSAppOnMac', plugin)
        self.assertIn('MachineShellPlugin.onMac && MachineShellPlugin.asleep() - asleepSeen > MachineShellPlugin.longSleep', plugin)
        self.assertIn('clock_gettime_nsec_np(CLOCK_MONOTONIC_RAW)) - TimeInterval(clock_gettime_nsec_np(CLOCK_UPTIME_RAW))', plugin)
        self.assertIn('let back = active && !self.wasActive', plugin)
        self.assertIn('UIKeyCommand(input: "r", modifierFlags: .command, action: #selector(reloadPage))', plugin)
        self.assertIn('@objc func reloadPage() { reopen(force: true) }', plugin)
        self.assertEqual((MOBILE / 'capacitor.config.json').read_text().count('"errorPath": "offline.html"'), 1)

    def test_mac_never_stays_unpainted(self):
        # A page alive and full of words that the window doesn't paint answers every script. On a Mac the app looks at
        # its own window; also a page in use doesn't stay unpainted, and one that does paint is never touched.
        plugin = (self.IOS / 'App/MachineShellPlugin.swift').read_text()

        def body(start):
            at = plugin.index(start)
            return plugin[at:plugin.index('\n    }\n', at)]
        check = body('    func checkPage() {')
        self.assertIn('case "shown"?, "busy"?: self.looked(webView, inUse: shows == "busy")', check)
        looked = body('    private func looked(')
        self.assertIn('if painted == false && store.bool(forKey: "paintSeen") {', looked)  # looks known to work on this Mac
        steps = [looked.index(x) for x in ('case 1: checkSoon(MachineShellPlugin.lookAgain)', 'case 2: redraw()',
                                           'default: if freshView() { store.set(false, forKey: "paintSeen") }')]
        self.assertLess(looked.index('timeIntervalSince(lastFlat) >'), steps[0])  # checks that come at once count as one look
        self.assertIn('case _ where inUse && Date().timeIntervalSince(activeAt) > MachineShellPlugin.justBack: break', looked)
        self.assertEqual(steps, sorted(steps))  # looked at twice, then what loses nothing, then a new WebView, once
        self.assertLess(looked.index('            return\n        }'), looked.index('reopen(force: true)'))
        paints = body('    private func paints(')
        for part in ('guard MachineShellPlugin.onMac, UIApplication.shared.applicationState == .active', 'vc.presentedViewController == nil',
                     'webView.bounds.insetBy(dx: MachineShellPlugin.edge', 'drawHierarchy(in: webView.bounds, afterScreenUpdates: false)',
                     'guard whole, let image = picture.cgImage else { return nil }', 'return !MachineShellPlugin.oneColor(pixels)'):
            self.assertIn(part, paints)
        self.assertNotRegex(body('    static func oneColor('), r'255|white|0xff')  # any one color, so the dark theme too
        redraw = body('    private func redraw(')
        self.assertIn('window.rootViewController = nil', redraw)
        self.assertNotIn('load(', redraw)
        fresh = body('    private func freshView(')
        self.assertIn('Date().timeIntervalSince(MachineShellPlugin.lastFresh) > MachineShellPlugin.freshGap', fresh)
        for gone in ('NotificationCenter.default.removeObserver(self)', 'wakeTimer?.invalidate()', 'network.cancel()', 'loading?.invalidate()'):
            self.assertLess(fresh.index(gone), fresh.index('window.rootViewController = MachineViewController()'))

    def test_android_buttons_are_the_same_decisions(self):
        java = (MOBILE / 'android/app/src/main/java/computer/themachine/app/PushText.java').read_text()
        for action, choice in (('prepare', 'accept'), ('done', 'complete')):
            self.assertIn(f'if ("{action}".equals(action)) return "{choice}";', java)
        self.assertIn('if ("snooze".equals(action) || "snooze2h".equals(action)) return "snooze";', java)
        service = (MOBILE / 'android/app/src/main/java/computer/themachine/app/MachinePushService.java').read_text()
        self.assertIn('.setAuthenticationRequired(true)', service)
        self.assertIn('"clear".equals(kind)', service)
        manifest = (MOBILE / 'android/app/src/main/AndroidManifest.xml').read_text()
        self.assertRegex(manifest, r'android:name="\.NotificationActions"\s+android:exported="false"')

    def test_android_notification_reading_is_bound_by_android_only_and_never_logs(self):
        # mobile/README.md, Notifications: only Android binds the listener; the upload is https only, to the saved
        # Machine's own route, with the dashboard's sign-in and the phone's token; nothing a notification says is
        # logged
        app = MOBILE / 'android/app/src/main/java/computer/themachine/app'
        manifest = (MOBILE / 'android/app/src/main/AndroidManifest.xml').read_text()
        self.assertRegex(manifest, r'android:name="\.NotificationReader"[^>]*android:permission="android\.permission\.BIND_NOTIFICATION_LISTENER_SERVICE"')
        self.assertRegex(manifest, r'android:name="\.PhoneUpload"\s+android:permission="android\.permission\.BIND_JOB_SERVICE"\s+android:exported="false"')
        self.assertIn('android:allowBackup="false"', manifest)
        for name in ('NotificationReader', 'PhoneNotes', 'PhoneQueue', 'PhoneUpload', 'PhoneLink', 'UploadHost', 'Pairing', 'SyncNotice'):
            java = (app / f'{name}.java').read_text()
            self.assertNotRegex(java, r'\bLog\.|printStackTrace|System\.(out|err)', name)
        upload = (app / 'PhoneUpload.java').read_text()
        # the saved Machine's https address, or its slug host (test_uploads_go_only_where_the_pairing_says)
        self.assertIn('if (host == null) return PushText.route(machine, path);', (app / 'Pairing.java').read_text())
        self.assertIn('setInstanceFollowRedirects(false)', upload)
        self.assertIn('"X-Phone-Token"', upload)
        # the token and the queue live where no backup or move to a new phone takes them; not in SharedPreferences
        for name in ('PhoneQueue', 'PhoneLink'):
            self.assertIn('getNoBackupFilesDir()', (app / f'{name}.java').read_text())
        self.assertNotIn('getSharedPreferences', upload)
        self.assertIn('requestRebind', (app / 'NotificationReader.java').read_text())
        # the listener never touches a file on Android's main thread: PhoneQueue.add hands it to its own thread
        self.assertIn('WRITER.execute(', (app / 'PhoneQueue.java').read_text())
        # the owner's yes is per Machine: another Machine or signing out takes it away, and nothing goes without it
        shell = (app / 'MachineShellPlugin.java').read_text()
        self.assertNotIn('PhoneUpload.forget(getContext(), false)', shell)
        self.assertEqual(shell.count('PhoneUpload.unlink(getContext())'), 3)  # another Machine, the start page's forget, Sign out
        # every way a Machine gets saved (typed, hosted sign-in, own Machine's sign-in) goes through saveMachine, which
        # unlinks first when it is another Machine; only the hosted Machine's move to its owner's name keeps the link
        self.assertIn('} else if (!url.equals(before)) PhoneUpload.unlink(getContext());', shell)
        self.assertEqual(shell.count('putString("machine"'), 2)  # saveMachine and onMachinePage's move
        self.assertEqual(shell.count('saveMachine('), 4)  # defined, setMachine, signedIn, signedInOwn
        moved = shell[shell.rindex('PhoneUpload.moved(') - 400:shell.rindex('PhoneUpload.moved(')]  # onMachinePage's
        self.assertIn('putString("machine", saved)', moved)
        # a line handed to the writer as the link ends never lands in the emptied queue: checked under the queue's lock
        queue = (app / 'PhoneQueue.java').read_text()
        self.assertIn('append(app, pairing, line, () -> PhoneUpload.notesPairing(app))', queue)
        self.assertIn('if (pairing == null || !pairing.equals(now.get())) return false;', queue)
        forget = upload[upload.index('static void forget('):]
        self.assertLess(forget.index('PhoneLink.edit('), forget.index('cleared(c);'))  # link first, then queue
        self.assertIn('PhoneQueue.sweep(c);', upload[upload.index('private static void cleared('):])
        # a notification during a running upload goes out in that run, not with the hourly heartbeat
        self.assertIn('if (SINGLE.poke()) return;', upload)
        # the consent screen names everything that is sent, the account line (subtext) too
        self.assertIn('app, account line, title and text', (MOBILE / 'android/app/src/main/res/values/strings.xml').read_text())
        self.assertIn('EXTRA_SUB_TEXT', (app / 'NotificationReader.java').read_text())
        # it only reads what a notification shows: never a chat's message list, and it never answers one or looks through those that show
        for source in sorted(app.glob('*')):
            if source.suffix in ('.java', '.kt'):
                self.assertNotRegex(source.read_text(), r'\bMessagingStyle\b|\bRemoteInput\b', source.name)
        self.assertNotRegex((app / 'NotificationReader.java').read_text(), r'getActiveNotifications|\.actions\b')
        # notifications go only with their own yes, also when the phone's token came from the calls page
        self.assertIn('return p != null && consented(c) ? p.id : null;', upload)
        reader = (app / 'NotificationReader.java').read_text()
        self.assertEqual(reader.count('PhoneUpload.notesOn(this)'), 1)  # connected
        self.assertEqual(reader.count('PhoneUpload.notesPairing(this)'), 1)  # each notification, with its pairing
        self.assertNotIn('PhoneUpload.token(', reader)
        # the app's own screen, in every language the app has
        res = MOBILE / 'android/app/src/main/res'
        keys = ('notes_title', 'notes_body', 'notes_continue', 'notes_later', 'notes_service')
        for folder in sorted(res.glob('values*/strings.xml')):
            text = folder.read_text()
            if 'push_open' not in text:
                continue
            for key in keys:
                self.assertIn(f'name="{key}"', text, f'{folder.parent.name}: {key}')
        self.assertNotIn('One-time codes stay out', (res / 'values/strings.xml').read_text())
        # staying alive the plain way: Android rebinds the listener (on disconnect, each start, each upload run); no
        # foreground service, no ongoing notification, no battery-exemption permission. Setup's battery step opens the
        # app's own settings page, skipped when the phone already counts the app as unrestricted. The only foreground
        # services are the watch's Talk while it runs (shortService: no Play declaration, renewed by the watch's
        # /machine/wear/talk/keep), a sign-in to ChatGPT or Google while the owner is in the browser (SignInAnswer, the same kind) and
        # Record meeting while it records (the microphone), never the uploads
        self.assertNotIn('REQUEST_IGNORE_BATTERY_OPTIMIZATIONS', manifest)
        self.assertEqual(re.findall(r'android:foregroundServiceType="([^"]+)"', manifest), ['shortService', 'shortService', 'microphone'])
        self.assertEqual(sorted(set(re.findall(r'android\.permission\.(FOREGROUND_SERVICE\w*)', manifest))),
                         ['FOREGROUND_SERVICE', 'FOREGROUND_SERVICE_MICROPHONE'])
        self.assertNotIn('CHANGE_NETWORK_STATE', manifest)  # only connectedDevice's prerequisite
        for name in ('NotificationReader', 'PhoneUpload', 'PhoneQueue', 'PhoneLink'):
            self.assertNotIn('startForeground', (app / f'{name}.java').read_text(), name)
        self.assertIn('NotificationReader.reattach(c);', upload)
        self.assertIn('reattach(this)', (app / 'NotificationReader.java').read_text())
        self.assertIn('isIgnoringBatteryOptimizations(getContext().getPackageName())', shell)
        self.assertIn('Settings.ACTION_APPLICATION_DETAILS_SETTINGS', shell)
        self.assertIn('Settings.ACTION_MANAGE_APPLICATIONS_SETTINGS', shell)


class AndroidStrings(unittest.TestCase):
    """The app's own Android strings are translated by hand (no translator reads res/values-*): every language has every
    string English has, so none falls back to English."""
    RES = MOBILE / 'android/app/src/main/res'

    def strings(self, folder):
        import xml.etree.ElementTree as ET
        return {e.get('name'): e.text for e in ET.parse(self.RES / folder / 'strings.xml').getroot().iter('string')
                if e.get('translatable') != 'false'}

    def test_every_language_has_the_notification_and_battery_strings(self):
        english = self.strings('values')
        folders = sorted(p.name for p in self.RES.glob('values-*') if (p / 'strings.xml').exists())
        self.assertEqual(len(folders), 10, folders)
        needed = ('push_channel', 'notes_title', 'notes_body', 'notes_continue', 'notes_later', 'notes_service', 'notes_battery',
                  'notes_battery_how', 'notes_battery_open', 'sync_channel', 'sync_repair')
        for name in needed:
            self.assertIn(name, english)
        for folder in folders:
            with self.subTest(folder=folder):
                own = self.strings(folder)
                for name in needed:
                    self.assertTrue((own.get(name) or '').strip(), name)
                    self.assertNotEqual(own[name], english[name], name)  # translated, not a copy


class WearOsCompanionTest(unittest.TestCase):
    """Wear OS companion module (mobile/android/wear) and phone Data Layer bridge: shared applicationId, zero
    credentials on the watch, no Send/Do it on the wrist, explicit recording consent, immediate audio deletion upon
    Machine confirmation, no watch-side polling, and full translations across all 10 phone languages."""
    WEAR = MOBILE / 'android/wear'
    APP_SRC = MOBILE / 'android/app/src/main/java/computer/themachine/app'
    WEAR_SRC = WEAR / 'src/main/java/computer/themachine/app/wear'

    def test_wear_module_packaging_privacy_and_security_invariants(self):
        gradle = (self.WEAR / 'build.gradle').read_text()
        self.assertIn('applicationId "computer.themachine.app"', gradle)
        self.assertIn('minSdk = 33', gradle)
        self.assertIn('include \':wear\'', (MOBILE / 'android/settings.gradle').read_text())

        manifest = (self.WEAR / 'src/main/AndroidManifest.xml').read_text()
        self.assertIn('android.hardware.type.watch', manifest)
        self.assertIn('com.google.android.wearable.standalone', manifest)
        self.assertIn('android:value="false"', manifest)
        self.assertIn('android:allowBackup="false"', manifest)
        self.assertIn('android:networkSecurityConfig="@xml/network_security_config"', manifest)
        self.assertIn('cleartextTrafficPermitted="false"', (self.WEAR / 'src/main/res/xml/network_security_config.xml').read_text())
        self.assertIn('android:foregroundServiceType="microphone"', manifest)
        self.assertIn('android:name=".WearTalkService"', manifest)
        self.assertIn('android.intent.action.ASSIST', manifest)
        self.assertIn('android.intent.action.VOICE_COMMAND', manifest)
        self.assertIn('UPDATE_PERIOD_SECONDS', manifest)

        # Watch never talks to the Machine directly or holds credentials; neither side logs user content or audio
        for path in sorted(self.WEAR_SRC.glob('*.kt')):
            text = path.read_text()
            self.assertNotRegex(text, r'CookieManager|HttpURLConnection|api/action|api/session|X-CSRF-Token', path.name)
            self.assertNotRegex(text, r'\bLog\.|printStackTrace|System\.(out|err)', path.name)
        for name in ('WearBridgeLogic.kt', 'WearBridgeService.kt', 'WearMachineClient.kt', 'WearAudioStore.kt',
                     'WearSync.kt', 'WearSyncJob.kt', 'WearTalkProtocol.kt', 'WearTalkSessionLogic.kt', 'WearTalkHost.kt',
                     'WearTalkForeground.kt'):
            text = (self.APP_SRC / name).read_text()
            self.assertNotRegex(text, r'\bLog\.|printStackTrace|System\.(out|err)', name)

        # The phone's Talk foreground service is a shortService (about 3 minutes on Android 14+): the watch's keep
        # message renews it from inside WearBridgeService's callback, where Android allows the start; at the timeout
        # it stops at once
        fgs = (self.APP_SRC / 'WearTalkForeground.kt').read_text()
        self.assertIn('FOREGROUND_SERVICE_TYPE_SHORT_SERVICE', fgs)
        self.assertNotIn('CONNECTED_DEVICE', fgs)
        self.assertEqual(fgs.count('stopSelf()'), 3)  # refused start, onTimeout(startId), onTimeout(startId, fgsType)
        keep = '"/machine/wear/talk/keep"'
        self.assertIn(f'PATH_TALK_KEEP = {keep}', (self.APP_SRC / 'WearTalkProtocol.kt').read_text())
        self.assertIn(f'PATH_TALK_KEEP = {keep}', (self.WEAR_SRC / 'WatchTalkProtocol.kt').read_text())
        bridge = (self.APP_SRC / 'WearBridgeService.kt').read_text()
        on_message = bridge[bridge.index('fun onMessageReceived'):bridge.index('executor.execute')]
        self.assertIn('WearTalkSessionManager.keepForeground(app)', on_message)
        self.assertIn('WatchTalkProtocol.PATH_TALK_KEEP', (self.WEAR_SRC / 'WearTalkService.kt').read_text())
        # Each Talk channel starts (or renews) it on the callback's thread, before the executor waits for streams
        manager = (self.APP_SRC / 'WearTalkHost.kt').read_text()
        handle = manager[manager.index('fun handleChannel'):]
        self.assertLess(handle.index('WearTalkForeground.start(app)'), handle.index('executor.execute'))

        # Phone WearTalkHost pins MachineWearTalk to the saved Machine origin, denies phone mic/camera, blocks off-origin navigation
        host = (self.APP_SRC / 'WearTalkHost.kt').read_text()
        self.assertIn('request.deny()', host)
        self.assertIn('"MachineWearTalk"', host)
        self.assertIn('originOf(sourceOrigin.toString()) != origin', host)
        self.assertIn('!isMainFrame', host)
        # The app answers one address only, on the saved origin: the page's AudioWorklet script, the same as the bridge's
        self.assertIn('url.path != WORKLET_PATH || originOf(url.toString()) != origin', host)
        assets = MOBILE / 'android/app/src/main/assets'
        self.assertIn("const WORKLET_PATH = '/__machine-wear-talk-audio.js';", (assets / 'wear-talk-bridge.js').read_text())
        self.assertIn('WORKLET_PATH = "/__machine-wear-talk-audio.js"', host)
        self.assertIn("registerProcessor('wear-talk-down'", (assets / 'wear-talk-audio.js').read_text())

        # Watch Talk mic opens strictly while Live and unmuted, and never stores Talk audio on disk
        self.assertIn('state is LiveTalkUiState.Live && !state.muted', (self.WEAR_SRC / 'LiveTalkState.kt').read_text())
        talk_svc = (self.WEAR_SRC / 'WearTalkService.kt').read_text()
        self.assertNotIn('FileOutputStream', talk_svc)
        self.assertNotIn('writeBytes', talk_svc)

        # Another app launching the exported activity never starts Talk without the owner's tap
        self.assertIn('!openExisting && trustedStart(intent)', (self.WEAR_SRC / 'MainActivity.kt').read_text())
        self.assertIn('MainActivity.EXTRA_LAUNCH_KEY', (self.WEAR_SRC / 'TalkTileService.kt').read_text())

        # Watch direct buttons only allow Mark done and Snooze (sending happens only through Talk's readback + yes + Undo)
        self.assertIn('setOf(ACTION_DONE, ACTION_SNOOZE)', (self.WEAR_SRC / 'WatchProtocol.kt').read_text())
        self.assertIn('setOf("done", "snooze")', (self.APP_SRC / 'WearBridgeLogic.kt').read_text())

        # Zero watch polling in Tiles; audio deleted immediately on Machine confirmation
        self.assertIn('.setFreshnessIntervalMillis(0L)', (self.WEAR_SRC / 'TalkTileService.kt').read_text())
        self.assertIn('.setFreshnessIntervalMillis(0L)', (self.WEAR_SRC / 'TodosTileService.kt').read_text())
        # Every chunk format the watch stores (WAV, and AAC for a phone that decodes it) is deleted on the Machine's ack
        store = (self.WEAR_SRC / 'WatchStore.kt').read_text()
        acked = store[store.index('fun onMeetingChunkAcked('):]
        acked = acked[:acked.index('\n    }\n')]
        self.assertIn('for (ext in WatchProtocol.CHUNK_EXTS) File(sessionDir(context, sessionId), "$seq.$ext").delete()', acked)
        self.assertIn('val CHUNK_EXTS = listOf(EXT_WAV, EXT_AAC)', (self.WEAR_SRC / 'WatchProtocol.kt').read_text())
        self.assertIn('require(ext in WatchProtocol.CHUNK_EXTS)', store)   # nothing is saved in a format the ack doesn't delete
        self.assertIn('val target = File(dir, "$seq.$ext")', store)
        self.assertIn('audio.deleteChunk(sessionId, seq)', (self.APP_SRC / 'WearBridgeLogic.kt').read_text())

        # Explicit consent line and offline line present in Wear English strings
        en_strings = (self.WEAR / 'src/main/res/values/strings.xml').read_text()
        self.assertIn("Tell the people in the meeting you\\'re recording.", en_strings)
        self.assertIn('>Phone not connected<', en_strings)

    def test_record_meeting_on_the_phone_goes_the_watchs_way(self):
        import xml.etree.ElementTree as ET
        manifest = (MOBILE / 'android/app/src/main/AndroidManifest.xml').read_text()
        self.assertIn('android:name=".PhoneRecorderService"\n            android:foregroundServiceType="microphone"', manifest)
        self.assertIn('android.permission.FOREGROUND_SERVICE_MICROPHONE', manifest)
        self.assertIn('android:name=".RecordActivity"', manifest)
        # Only Start recording on its screen starts it, after the consent line; nothing else in the app does
        starts = [p.name for p in self.APP_SRC.iterdir() if 'PhoneRecorderService.start(' in p.read_text()]
        self.assertEqual(starts, ['RecordActivity.kt'])
        screen = (self.APP_SRC / 'RecordActivity.kt').read_text()
        self.assertIn('setText(R.string.record_consent)', screen)
        # The watch's format and path: the same store, upload, deletion on confirmation and finish
        service = (self.APP_SRC / 'PhoneRecorderService.kt').read_text()
        self.assertIn('FOREGROUND_SERVICE_TYPE_MICROPHONE', service)
        self.assertIn('store.bind(sessionId, pairing)', service)
        self.assertIn('logic(app).flushSession(null, sessionId)', (self.APP_SRC / 'PhoneRecorder.kt').read_text())
        # Quick Settings and the home-screen widget only open that screen; only the system binds the tile
        tile = (self.APP_SRC / 'RecordTile.kt').read_text()
        self.assertNotIn('PhoneRecorderService', tile)
        self.assertIn('Intent(this, RecordActivity::class.java)', tile)
        self.assertIn('Intent(context, RecordActivity::class.java)', tile)
        self.assertIn('android:name=".RecordTile"', manifest)
        self.assertIn('android:permission="android.permission.BIND_QUICK_SETTINGS_TILE"', manifest)
        self.assertRegex(manifest, r'android:name="\.RecordWidget"\s+android:label="@string/record_meeting"\s+android:exported="false"')
        self.assertIn('android:updatePeriodMillis="0"', (MOBILE / 'android/app/src/main/res/xml/record_widget.xml').read_text())
        # "Record <meeting>?" only opens that screen with the meeting named, from a receiver no other app can call, and
        # asks the Machine only for its in-person meetings, pinned to the Machine the phone is on
        offer = (self.APP_SRC / 'RecordOffer.kt').read_text()
        self.assertNotIn('PhoneRecorderService', offer)
        self.assertIn('Intent(context, RecordActivity::class.java)', offer)
        self.assertRegex(manifest, r'android:name="\.RecordOfferAlarm"\s+android:exported="false"')
        self.assertIn('machine.act("wear_meetings", emptyMap(), timeoutMs = 15_000, pinnedTo = pairing)', offer)
        self.assertIn('fun enabled(context: Context): Boolean = prefs(context).getBoolean(ON, true)', offer)  # on by default
        self.assertIn('RecordOffer.clear(app)', (self.APP_SRC / 'WearSync.kt').read_text())  # nothing kept after sign-out
        for name in ('PhoneRecorderService.kt', 'PhoneRecorder.kt', 'PhoneRecording.kt', 'RecordActivity.kt', 'RecordTile.kt', 'RecordOffer.kt'):
            self.assertNotRegex((self.APP_SRC / name).read_text(), r'\bLog\.|printStackTrace|System\.(out|err)', name)
        # Every phone language has the recorder's strings, translated
        res = MOBILE / 'android/app/src/main/res'
        parse = lambda folder: {e.get('name'): (e.text or '') for e in ET.parse(res / folder / 'strings.xml').getroot().iter('string')}
        english = {k: v for k, v in parse('values').items() if k.startswith('record_')}
        self.assertIn("Tell the people in the meeting you\\'re recording.", english.values())
        for folder in sorted(p.name for p in res.glob('values-*') if (p / 'strings.xml').exists()):
            with self.subTest(folder=folder):
                own = parse(folder)
                for key, en in english.items():
                    self.assertTrue(own.get(key, '').strip(), f'{folder}:{key}')
                    self.assertNotIn('—', own[key])
                    if key not in ('record_pending_one',):
                        self.assertNotEqual(own[key].strip(), en.strip(), f'{folder}:{key} not translated')

    def test_the_watch_gets_its_to_dos_without_the_phone_app_opening(self):
        # The watch app installing or coming back gets its to-dos at once, every push from the Machine moves them, and
        # a WorkManager refresh (kept across reboots and updates) runs every 15 minutes: none waits for the app to open
        service = (self.APP_SRC / 'WearBridgeService.kt').read_text()
        self.assertIn('WearSync.ensurePeriodic(app)\n                WearSync.logic(app).refreshTodos(force = true)', service)
        sync = (self.APP_SRC / 'WearSync.kt').read_text()
        self.assertIn('enqueueUniquePeriodicWork(PERIODIC_WORK, ExistingPeriodicWorkPolicy.KEEP', sync)
        self.assertIn('refreshTodos(force = true)', (self.APP_SRC / 'WearRefreshWorker.kt').read_text())
        push = (self.APP_SRC / 'MachinePushService.java').read_text()
        received = push[push.index('public void onMessageReceived'):push.index('static void show(')]
        self.assertIn('WearSync.onPush(getApplicationContext());', received)
        # The watch asks when its app, tile or complication opens on stale to-dos, and says Updating… until the first come
        for name in ('MainActivity.kt', 'TodosTileService.kt', 'TodoCountComplicationService.kt'):
            self.assertIn('PhoneBridge.refreshIfStale(applicationContext)', (self.WEAR_SRC / name).read_text(), name)
        self.assertIn('>Updating…<', (self.WEAR / 'src/main/res/values/strings.xml').read_text())

    def test_add_a_to_do_by_voice_is_homes_first_button_and_its_own_tile(self):
        screens = (self.WEAR_SRC / 'WearScreens.kt').read_text()
        home = screens[screens.index('fun HomeScreen('):screens.index('private fun MainHeader(')]
        header = screens[screens.index('private fun MainHeader('):screens.index('private fun RunningRow(')]
        self.assertLess(header.index('R.string.add_todo'), header.index('R.string.talk_button'))
        self.assertLess(home.index('MainHeader(todosState, onAddClick, onTalkClick)'), home.index('TodoRowText('))
        self.assertLess(home.index('TodoRowText('), home.index('R.string.record_meeting'))
        manifest = (self.WEAR / 'src/main/AndroidManifest.xml').read_text()
        self.assertIn('android:name=".AddTodoTileService"', manifest)
        tile = (self.WEAR_SRC / 'AddTodoTileService.kt').read_text()
        self.assertIn('MainActivity.ROUTE_ADD', tile)
        self.assertIn('MainActivity.EXTRA_LAUNCH_KEY', tile)  # only our own tile opens the speech input at once
        # one press, speak, added: the words go through the phone (wear_add), queued on the watch while it's away
        # it listens in our own screen (SpeechRecognizer, no system confirm step that turns into Search) and adds when
        # speech ends; Keyboard and a watch without a recognizer or the mic get Wear's text input with a Send action
        main = (self.WEAR_SRC / 'MainActivity.kt').read_text()
        start = main[main.index('private fun startVoiceAdd()'):main.index('private fun startTextAdd()')]
        self.assertIn('SpeechRecognizer.isRecognitionAvailable(this)', start)
        self.assertIn('voiceAdd.start()', start)
        self.assertIn('startTextAdd()', start)
        session = (self.WEAR_SRC / 'VoiceAddSession.kt').read_text()
        self.assertIn('RecognitionListener', session)
        self.assertIn('RecognizerIntent.EXTRA_PARTIAL_RESULTS, true', session)
        self.assertIn('override fun onResults(', session)
        self.assertIn('!add(text)', session)
        voice_input = (self.WEAR_SRC / 'VoiceAddInput.kt').read_text()
        self.assertIn('RemoteInputIntentHelper.createActionRemoteInputIntent()', voice_input)
        self.assertIn('setInputActionType(EditorInfo.IME_ACTION_SEND)', voice_input)
        self.assertNotIn('IME_ACTION_SEARCH', voice_input)
        text_add = main[main.index('private fun startTextAdd()'):]
        self.assertLess(text_add.index('VoiceAddInput.remoteInput('), text_add.index('VoiceAddInput.speechRecognizer('))
        self.assertIn('android.speech.RecognitionService', manifest)  # isRecognitionAvailable needs to see it
        self.assertIn('WatchStore.enqueueAdd(app, addId, text)', (self.WEAR_SRC / 'PhoneBridge.kt').read_text())
        self.assertIn('machine.act("wear_add"', (self.APP_SRC / 'WearBridgeLogic.kt').read_text())
        # the complication's tap opens Home, where the owner picks what to do
        self.assertIn('MainActivity.ROUTE_HOME', (self.WEAR_SRC / 'TodoCountComplicationService.kt').read_text())

    def test_listen_all_day_idles_the_microphone_and_the_watch(self):
        # Listen all day's idle cost: while quiet the mic is stopped between samples (ListenDuty), off the wrist or at
        # bedtime it is released and the service waits for the watch's own signal; nothing polls or holds the watch awake
        service = (self.WEAR_SRC / 'ListenService.kt').read_text()
        self.assertIn('duty.next(', service)
        self.assertIn('record.stop()', service)
        self.assertIn('Sensor.TYPE_LOW_LATENCY_OFFBODY_DETECT', service)
        self.assertNotIn('Thread.sleep', service)  # a paused or away loop waits on a signal, not a timer
        # between samples the watch sleeps: an alarm wakes it, and its wake lock is only ever timed, around one sample
        self.assertNotRegex(service, r'\.acquire\(\)')
        self.assertEqual(service.count('sampleWake?.acquire(SAMPLE_WAKE_MS)'), 2)
        self.assertNotRegex(service, r'acquire\(rest')
        self.assertIn('setAndAllowWhileIdle(AlarmManager.ELAPSED_REALTIME_WAKEUP', service)
        self.assertNotIn('SCHEDULE_EXACT_ALARM', (self.WEAR / 'src/main/AndroidManifest.xml').read_text())
        self.assertNotRegex(service, r'scheduleAtFixedRate|scheduleWithFixedDelay|Timer\(')
        # the notification changes only with the state, the battery readout is read by Home, not polled by the service
        self.assertEqual(service.count('notify(NOTIFICATION_ID'), 1)
        self.assertNotIn('ListenBattery.reading', service)
        # Pause still turns the mic off at once, and Stop still ends listening
        self.assertIn('if (paused.get() || away != null)', service)
        self.assertIn('ListenResume.Choice.OFF', service)

    def test_every_phone_language_has_every_wear_string_translated(self):
        import xml.etree.ElementTree as ET
        app_res = MOBILE / 'android/app/src/main/res'
        wear_res = self.WEAR / 'src/main/res'
        phone_langs = sorted(p.name for p in app_res.glob('values-*') if (p / 'strings.xml').exists())
        wear_langs = sorted(p.name for p in wear_res.glob('values-*') if (p / 'strings.xml').exists())
        self.assertEqual(wear_langs, phone_langs)

        def parse(folder):
            return {e.get('name'): (e.text or '') for e in ET.parse(wear_res / folder / 'strings.xml').getroot().iter('string')}

        english = parse('values')
        self.assertGreaterEqual(len(english), 35)
        allow_same = {'app_name', 'talk_live_label', 'record_max_label', 'todo_chat'}  # Chat is their word too
        for folder in wear_langs:
            with self.subTest(folder=folder):
                own = parse(folder)
                self.assertEqual(set(own), set(english), f'{folder}: key mismatch')
                for key, en_val in english.items():
                    val = own[key].strip()
                    self.assertTrue(val, f'{folder}:{key} is empty')
                    self.assertNotIn('\u2014', val, f'{folder}:{key} has an em dash')
                    if key not in allow_same:
                        self.assertNotEqual(val, en_val.strip(), f'{folder}:{key} not translated')
