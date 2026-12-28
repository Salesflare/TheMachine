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
        let done = expectation(description: path)
        URLSession.shared.dataTask(with: URL(string: "http://127.0.0.1:8899" + path)!) { data, _, _ in out = data ?? Data(); done.fulfill() }.resume()
        wait(for: [done], timeout: 60)
        return out
    }

    private func log() -> [[String: Any]] { (try? JSONSerialization.jsonObject(with: ask("/log")) as? [[String: Any]]) ?? [] }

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

    private func tap(_ what: XCUIElement, _ name: String, _ wait: TimeInterval = 30) {
        guard what.waitForExistence(timeout: wait) else {
            shot("missing")
            print("WALK missing \(name)\n\(app.debugDescription)")
            return XCTFail("not there: \(name)")
        }
        what.tap()
        print("WALK tapped \(name)")
    }

    private func named(_ name: String, in root: XCUIElement? = nil) -> XCUIElement {
        (root ?? app).descendants(matching: .any).matching(NSPredicate(format: "label == %@ AND (elementType == %d OR elementType == %d)", name,
            XCUIElement.ElementType.button.rawValue, XCUIElement.ElementType.link.rawValue)).firstMatch
    }

    func testWalk() {
        // Sign in: the app's start page, iOS's own question, the account's page in the sheet, and back in the app
        app.launch()
        XCTAssertTrue(named("Sign in").waitForExistence(timeout: 60))
        shot("01-start")
        tap(named("Sign in"), "Sign in")
        tap(phone.buttons["Continue"], "iOS: sign in with themachine.computer")
        XCTAssertTrue(named("Sign in as Robin").waitForExistence(timeout: 40))
        shot("02-account")
        tap(named("Sign in as Robin"), "the account's button")
        XCTAssertEqual(said("back in the app")?["verifier"] as? Bool, true, "the app's own verifier came with it")

        // To-dos
        XCTAssertTrue(app.staticTexts["For you"].firstMatch.waitForExistence(timeout: 60))
        // Notifications: our own question first, then iOS's
        if named("Not now").waitForExistence(timeout: 15) {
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

        // ChatGPT's sign-in: the sheet, and its answer back to the dashboard through this phone's own 127.0.0.1
        ask("/chatgpt")
        tap(phone.buttons["Continue"], "iOS: sign in with openai.com")
        XCTAssertTrue(named("Continue as Robin").waitForExistence(timeout: 40))
        shot("07-chatgpt")
        tap(named("Continue as Robin"), "ChatGPT's button")
        XCTAssertTrue((said("sign-in answer")?["detail"] as? String ?? "").hasPrefix("code=walk&state="), "the answer reached the dashboard")
        Thread.sleep(forTimeInterval: 2)

        // Talk: started from the menu, live, and ended
        app.terminate()
        app.launch()  // signed in still: no start page
        XCTAssertTrue(app.staticTexts["For you"].firstMatch.waitForExistence(timeout: 60))
        tap(named("Open the menu"), "the menu")
        tap(named("Talk"), "Talk")
        if phone.buttons["Allow"].waitForExistence(timeout: 10) { shot("08-microphone"); phone.buttons["Allow"].tap() }
        XCTAssertTrue(app.staticTexts["Live"].firstMatch.waitForExistence(timeout: 30))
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
        let notice = phone.otherElements.matching(NSPredicate(format: "identifier == 'NotificationShortLookView'")).firstMatch
        XCTAssertTrue(notice.waitForExistence(timeout: 30), "it shows")
        shot("11-notification")
        print("WALK notification says: \(notice.label)")
        print("WALK the extension asked the Machine: \(said("notice asked", 5) { $0["app"] as? Bool == true } != nil)")
        notice.tap()
        XCTAssertTrue(app.wait(for: .runningForeground, timeout: 20))
        Thread.sleep(forTimeInterval: 5)
        shot("12-opened")
        XCTAssertTrue(app.textViews["Message"].firstMatch.exists || app.staticTexts["For you"].firstMatch.exists)
    }
}
