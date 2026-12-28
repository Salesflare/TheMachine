import XCTest

/// A walk through the installed app, the way its owner goes: sign in, to-dos, a chat, ChatGPT's sign-in, Talk, a
/// notification. Run by walk.sh; the account, the Machine and the voice are stand-ins (front.mjs), whose log says what
/// the app really did.
final class WalkTest: XCTestCase {
    private let app = XCUIApplication(bundleIdentifier: "computer.themachine.app")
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
    private func see(_ what: XCUIElement, _ name: String, _ wait: TimeInterval = 60) {
        if what.waitForExistence(timeout: wait) { return print("WALK saw \(name)") }
        shot("missing")
        print("WALK missing \(name)\n\(app.debugDescription)")
        XCTFail("not there: \(name)")
    }

    /// The to-do list's heading, "For you" with its number.
    private var todos: XCUIElement { app.descendants(matching: .any).matching(NSPredicate(format: "label BEGINSWITH 'For you'")).firstMatch }

    private func tap(_ what: XCUIElement, _ name: String, _ wait: TimeInterval = 30) {
        see(what, name, wait)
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
        see(named("Sign in as Robin"), "the account's page", 40)
        shot("02-account")
        tap(named("Sign in as Robin"), "the account's button")
        XCTAssertEqual(said("back in the app")?["verifier"] as? Bool, true, "the app's own verifier came with it")

        // To-dos
        see(todos, "the to-dos")
        // Notifications: our own question or its line above the list first, then iOS's
        if !named("Not now").waitForExistence(timeout: 15) && named("Notifications").exists { named("Notifications").tap() }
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
            see(named("Continue as Robin"), "ChatGPT's page", 40)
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
    }
}
