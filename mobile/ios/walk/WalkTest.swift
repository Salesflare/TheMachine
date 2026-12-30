import XCTest

/// A walk through the installed app, the way its owner goes: sign in, to-dos, a chat, ChatGPT's sign-in, Talk, a
/// notification, one of the app's own, something shared while the Machine starts. Run by walk.sh; the account, the Machine and the voice are stand-ins (front.mjs), whose log says what
/// the app really did.
final class WalkTest: XCTestCase {
    private let app = XCUIApplication(bundleIdentifier: "computer.themachine.app")
    private let safari = XCUIApplication(bundleIdentifier: "com.apple.mobilesafari")
    private let phone = XCUIApplication(bundleIdentifier: "com.apple.springboard")

    override func setUp() { continueAfterFailure = false }

    @discardableResult
    private func ask(_ path: String) -> Data {
        var out = Data()
        let done = DispatchSemaphore(value: 0)
        URLSession.shared.dataTask(with: URL(string: "http://127.0.0.1:8899" + path)!) { data, _, _ in out = data ?? Data(); done.signal() }.resume()
        if done.wait(timeout: .now() + 90) == .timedOut { print("WALK no answer from the stand-in: \(path)") }  // a slow Mac: a picture less
        return out
    }

    private func log() -> [[String: Any]] { (try? JSONSerialization.jsonObject(with: ask("/log")) as? [[String: Any]]) ?? [] }

    private func count(_ what: String) -> Int { log().filter { $0["what"] as? String == what }.count }

    /// The front's line for something the app did, waited for.
    @discardableResult
    private func said(_ what: String, _ wait: TimeInterval = 20, where ok: ([String: Any]) -> Bool = { _ in true }) -> [String: Any]? {
        let until = Date().addingTimeInterval(wait)
        repeat {
            if let line = log().last(where: { $0["what"] as? String == what && ok($0) }) { return line }
            Thread.sleep(forTimeInterval: 1)
        } while Date() < until
        return nil
    }

    private func shot(_ name: String) { ask("/shot?n=" + name) }

    /// Waited for; when it isn't there, a picture and what the screen has are kept (test.log).
    private func see(_ what: XCUIElement, _ name: String, _ wait: TimeInterval = 60, in root: XCUIApplication? = nil) {
        if what.waitForExistence(timeout: wait) { return print("WALK saw \(name)") }
        shot("missing")
        print("WALK missing \(name)\n\((root ?? app).debugDescription)")
        XCTFail("not there: \(name)")
    }

    /// The to-do list's heading, "For you" with its number.
    private var todos: XCUIElement { app.descendants(matching: .any).matching(NSPredicate(format: "label BEGINSWITH 'For you'")).firstMatch }

    private func tap(_ what: XCUIElement, _ name: String, _ wait: TimeInterval = 30) {
        see(what, name, wait)
        for _ in 0..<20 {  // the page may draw it again just then
            if what.exists, what.isHittable { break }
            Thread.sleep(forTimeInterval: 0.5)
        }
        what.tap()
        print("WALK tapped \(name)")
    }

    private func named(_ name: String, in root: XCUIElement? = nil) -> XCUIElement {
        (root ?? app).descendants(matching: .any).matching(NSPredicate(format: "label == %@ AND elementType IN %@", name,
            [XCUIElement.ElementType.button, .link, .switch].map { $0.rawValue } as NSArray) /* Talk is a switch to iOS */).firstMatch
    }

    func testWalk() {
        // Sign in: the app's start page, iOS's own question, the account's page in the sheet, and back in the app
        app.launch()
        see(named("Sign in"), "the start page")
        shot("01-start")
        tap(named("Sign in"), "Sign in")
        tap(phone.buttons["Continue"], "iOS: sign in with themachine.computer")
        see(named("Sign in as Robin"), "the account's page", 120)
        shot("02-account")
        tap(named("Sign in as Robin"), "the account's button")
        XCTAssertEqual(said("back in the app")?["verifier"] as? Bool, true, "the app's own verifier came with it")

        // To-dos
        see(todos, "the to-dos")
        // Notifications: our own question or its line above the list first, then iOS's
        for _ in 0..<40 {
            if named("Turn on").exists { break }
            if named("Notifications").exists, named("Notifications").isHittable { named("Notifications").tap(); print("WALK tapped the Notifications line"); break }
            Thread.sleep(forTimeInterval: 1)
        }
        if named("Turn on").waitForExistence(timeout: 10) {
            shot("03-notifications")
            tap(named("Turn on"), "Turn on")
            tap(phone.buttons["Allow"], "iOS: allow notifications")
            print("WALK token registered: \(said("action app_push_register", 15) != nil)")
        } else { print("WALK no notifications question") }
        Thread.sleep(forTimeInterval: 2)
        shot("04-todos")

        // A chat: a message that reaches the Machine
        tap(app.links.matching(NSPredicate(format: "label BEGINSWITH 'Chat'")).firstMatch, "Chat")
        let box = app.textViews["Message"].firstMatch
        tap(box, "the message box")
        box.typeText("Make it shorter, please")
        shot("05-chat-typing")
        tap(named("Send"), "Send")
        XCTAssertNotNil(said("action decide") { $0["choice"] as? String == "other" }, "the message reached the Machine")
        Thread.sleep(forTimeInterval: 2)
        shot("06-chat-sent")

        // ChatGPT's sign-in, five times: the sheet, and its answer back to the dashboard through this phone's own
        // 127.0.0.1. Timed by the front from the page's redirect on; a tap the simulator lost is given again, and said
        for n in 1...5 {
            ask("/chatgpt")
            tap(phone.buttons["Continue"], "iOS: sign in with openai.com")
            see(named("Continue as Robin"), "ChatGPT's page", 120)
            if n == 1 { shot("07-chatgpt") }
            var taps = 0
            while count("chatgpt done") < n, taps < 4 {
                Thread.sleep(forTimeInterval: 1)
                tap(named("Continue as Robin"), "ChatGPT's button")
                taps += 1
                let until = Date().addingTimeInterval(8)
                while count("chatgpt done") < n, Date() < until { Thread.sleep(forTimeInterval: 0.5) }
            }
            let until = Date().addingTimeInterval(60)
            while count("sign-in answer") < n, Date() < until { Thread.sleep(forTimeInterval: 0.5) }
            let took = log().last(where: { $0["what"] as? String == "sign-in answer" })?["ms"] as? Int ?? -1
            print("WALK the answer \(n) took \(took) ms after the redirect, \(taps) taps")
            if count("sign-in answer") < n { shot("07-no-answer") }
            XCTAssertEqual(count("sign-in answer"), n, "the answer reached the dashboard")
            XCTAssertLessThan(took, 5000, "at once")
            Thread.sleep(forTimeInterval: 2)
        }
        shot("07-back")

        // Talk: started from the menu, live, and ended
        app.terminate()
        app.launch()  // signed in still: no start page
        see(todos, "the to-dos")
        Thread.sleep(forTimeInterval: 4)
        tap(named("Open the menu"), "the menu")
        tap(named("Talk"), "Talk")
        if phone.buttons["Allow"].waitForExistence(timeout: 10) { shot("08-microphone"); phone.buttons["Allow"].tap() }
        see(app.staticTexts["Live"].firstMatch, "Live", 30)
        Thread.sleep(forTimeInterval: 4)
        shot("09-talk")
        tap(named("End"), "End")
        XCTAssertNotNil(said("action talk_end"), "the Machine heard the end")
        XCTAssertEqual(said("voice closed")?["track"] as? String, "ended", "the microphone is off")
        Thread.sleep(forTimeInterval: 2)
        shot("10-talk-ended")

        // A notification while the app is away: the to-do's own words, and a tap opens it
        let todo = said("action decide")?["todo"] as? String ?? ""
        XCUIDevice.shared.press(.home)
        Thread.sleep(forTimeInterval: 2)
        ask("/push?tag=" + todo)
        let notice = phone.descendants(matching: .any).matching(NSPredicate(format: "identifier == 'NotificationShortLookView'")).firstMatch
        if !notice.waitForExistence(timeout: 8) {  // it went to Notification Center meanwhile: pulled down from the top
            phone.coordinate(withNormalizedOffset: CGVector(dx: 0.2, dy: 0)).press(forDuration: 0.1, thenDragTo: phone.coordinate(withNormalizedOffset: CGVector(dx: 0.2, dy: 0.8)))
        }
        see(notice, "the notification", 10)
        print("WALK notification says: \(notice.label)")
        notice.tap()  // at once: a banner goes after a few seconds
        XCTAssertTrue(app.wait(for: .runningForeground, timeout: 20))
        Thread.sleep(forTimeInterval: 5)
        shot("12-opened")
        // simctl's push may not run the Notification Service extension; Apple's own push does
        print("WALK the extension asked the Machine: \(said("notice asked", 5) { $0["app"] as? Bool == true } != nil)")
        print("WALK the to-do's chat is open: \(app.textViews["Message"].firstMatch.exists)")
        XCTAssertTrue(app.textViews["Message"].firstMatch.exists || todos.exists)

        shareWhileStarting()
        ownNotice(todo)
    }

    private func with(_ words: String, in root: XCUIApplication, _ types: [XCUIElement.ElementType] = []) -> XCUIElement {
        let says = NSPredicate(format: "label CONTAINS %@ OR value CONTAINS %@", words, words)
        let kinds = types.isEmpty ? says : NSCompoundPredicate(andPredicateWithSubpredicates: [says, NSPredicate(format: "elementType IN %@", types.map { $0.rawValue } as NSArray)])
        return root.descendants(matching: .any).matching(kinds).firstMatch
    }

    /// Mark done from a notification while the Machine's answer gets lost: the press stays on the phone, the app says so
    /// with a notification of its own, and opening that one opens its to-do and sends the press again, with the same key.
    private func ownNotice(_ todo: String) {
        XCUIDevice.shared.press(.home)
        Thread.sleep(forTimeInterval: 2)
        ask("/push?own=1&tag=" + todo)
        let notice = phone.descendants(matching: .any).matching(NSPredicate(format: "identifier == 'NotificationShortLookView'")).firstMatch
        if !notice.waitForExistence(timeout: 8) { pullDown() }
        see(notice, "the second notification", 10, in: phone)
        notice.press(forDuration: 1.5)
        let done = phone.buttons["Mark done"].firstMatch
        see(done, "its buttons", 10, in: phone)
        shot("13-notification-buttons")
        done.tap()
        print("WALK tapped Mark done")
        // On an overloaded Mac the answer can take longer than the app waits (8 s), which is the same to the app
        XCTAssertNotNil(said("press", 40), "the button asked the Machine")
        Thread.sleep(forTimeInterval: 2)
        Thread.sleep(forTimeInterval: 30)  // it tries for about 20 s first
        XCTAssertFalse(with("reach your Machine", in: phone).exists, "it hasn't given up")
        let own = with("I’ll keep trying", in: phone)
        if !own.waitForExistence(timeout: 5) { pullDown() }
        see(own, "the app's own notification", 10, in: phone)
        shot("14-own-notification")
        let before = count("place")
        ask("/awake")
        // In Notification Center iOS 26 answers a tap with a hint to swipe, for any app's: swiped to the right it opens
        let line = phone.descendants(matching: .any).matching(NSPredicate(format: "identifier == 'NotificationShortLookView' AND label CONTAINS 'keep trying'")).firstMatch
        for n in 1...4 where app.state != .runningForeground {
            if line.exists { line.swipeRight(velocity: .fast); print("WALK opened the own notification, try \(n)") }
            if app.wait(for: .runningForeground, timeout: 4) { break }
            let open = phone.buttons["Open"].firstMatch
            if open.exists { open.tap(); print("WALK tapped Open") }
            _ = app.wait(for: .runningForeground, timeout: 6)
            if app.state != .runningForeground { shot("14-try-\(n)") }
        }
        XCTAssertTrue(app.wait(for: .runningForeground, timeout: 5), "the tap opened the app")
        let until = Date().addingTimeInterval(20)
        while count("place") == before, Date() < until { Thread.sleep(forTimeInterval: 0.5) }
        let part = count("place") > before ? log().last(where: { $0["what"] as? String == "place" })?["part"] as? String ?? "" : ""
        print("WALK the own notification's tap opened its to-do: \(part.contains(todo))")
        Thread.sleep(forTimeInterval: 3)
        shot("15-own-opened")
        XCTAssertTrue(!todo.isEmpty && part.contains(todo), "its to-do opened")
        XCTAssertNotNil(said("press", 40) { $0["answered"] as? Bool == true }, "the press was sent again")
        Thread.sleep(forTimeInterval: 3)
        let presses = log().filter { $0["what"] as? String == "press" }
        let keys = Set(presses.compactMap { $0["key"] as? String })
        print("WALK the press was sent \(presses.count) times with \(keys.count) key, answered \(presses.filter { $0["answered"] as? Bool == true }.count) times")
        XCTAssertEqual(keys.count, 1, "one press, one key")
        XCTAssertEqual(presses.last?["answered"] as? Bool, true, "none after the Machine's answer")
    }

    private func pullDown() {
        phone.coordinate(withNormalizedOffset: CGVector(dx: 0.2, dy: 0)).press(forDuration: 0.1, thenDragTo: phone.coordinate(withNormalizedOffset: CGVector(dx: 0.2, dy: 0.8)))
        Thread.sleep(forTimeInterval: 1)
    }

    /// A page shared from Safari with the app's own share extension, while the Machine is starting: kept through the
    /// starting page, and in New to-do once the dashboard is there.
    private func shareWhileStarting() {
        app.terminate()
        ask("/starting?on=1")
        safari.launch()
        safari.open(URL(string: "https://app.themachine.computer/article")!)
        see(with("made-up article", in: safari), "the page to share", 40, in: safari)
        let any: (String) -> XCUIElement = { self.safari.buttons.matching(NSPredicate(format: "identifier == %@ OR label == %@", $0, $0)).firstMatch }
        for n in 1...3 where !any("ShareButton").exists && !any("Share").exists {  // iOS 26 keeps it behind the three dots
            Thread.sleep(forTimeInterval: 2)
            for name in ["MoreMenuButton", "More"] where any(name).exists { any(name).tap(); print("WALK tapped Safari's menu, tap \(n)"); break }
            _ = any("Share").waitForExistence(timeout: 5)
        }
        let share = any("ShareButton").waitForExistence(timeout: 5) ? any("ShareButton") : any("Share")
        see(share, "Safari's Share", 10, in: safari)
        share.tap()
        let ours = with("The Machine", in: safari, [.cell, .button])
        see(ours, "The Machine in the share sheet", 20, in: safari)
        shot("16-share-sheet")
        ours.tap()
        print("WALK saw the extension's answer: \(with("Open The Machine to check it", in: safari).waitForExistence(timeout: 10))")
        shot("17-shared")
        app.launch()
        see(with("Your Machine is starting", in: app), "the starting page", 30)
        Thread.sleep(forTimeInterval: 10)  // a few loads of that page: the share stays on the phone
        shot("18-starting")
        XCTAssertGreaterThan(count("starting page"), 1, "it loaded more than once")
        ask("/starting?on=0")
        see(with("app.themachine.computer/article", in: app, [.textView, .textField]), "the share in New to-do", 60)
        shot("19-share-arrived")
    }
}
