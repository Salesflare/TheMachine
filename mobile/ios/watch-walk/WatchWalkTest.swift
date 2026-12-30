import XCTest

/// A walk through the watch trial in the simulator, without a phone: the made-up list, a to-do, both tests, the results.
/// The sound test's other side is echo.py. Run by walk.sh, once per watch size.
final class WatchWalkTest: XCTestCase {
    private let app = XCUIApplication(bundleIdentifier: "computer.themachine.app.watchkitapp")

    private let port = ProcessInfo.processInfo.environment["WALK_PORT"] ?? "8899"

    override func setUp() { continueAfterFailure = true }

    private func down() { XCUIDevice.shared.rotateDigitalCrown(delta: 0.5); usleep(600_000) }
    private func up() { XCUIDevice.shared.rotateDigitalCrown(delta: -0.5); usleep(600_000) }
    private func top() { XCUIDevice.shared.rotateDigitalCrown(delta: -6); sleep(1) }

    private func shot(_ name: String) {
        let done = DispatchSemaphore(value: 0)
        URLSession.shared.dataTask(with: URL(string: "http://127.0.0.1:\(port)/shot?n=" + name)!) { _, _, _ in done.signal() }.resume()
        _ = done.wait(timeout: .now() + 60)
    }

    private func thing(_ start: String) -> XCUIElement {
        app.descendants(matching: .any).matching(NSPredicate(format: "label BEGINSWITH %@", start)).firstMatch
    }

    /// Scrolled to with the crown when it isn't on the screen yet.
    @discardableResult
    private func see(_ start: String, _ wait: TimeInterval = 15) -> XCUIElement {
        let what = thing(start)
        // Under the title bar a thing counts as hittable, but the tap goes to the bar
        func there() -> Bool { what.exists && what.isHittable && what.frame.midY > 75 }
        if !what.waitForExistence(timeout: min(wait, 10)) || !there() {
            top()
            for _ in 0..<14 where !there() { down() }
        }
        if what.waitForExistence(timeout: wait) { print("WALK saw \(start)") } else {
            print("WALK missing \(start)\n\(app.debugDescription)")
            shot("missing-" + String(start.prefix(6)).replacingOccurrences(of: " ", with: ""))
            XCTFail("not there: \(start)")
        }
        return what
    }

    private func back() { app.navigationBars.buttons.element(boundBy: 0).tap(); sleep(1) }

    func testWalk() {
        app.launch()
        see("Reply to Nora", 30)
        sleep(2)
        shot("1-list")
        down(); shot("2-list-down")
        XCUIDevice.shared.rotateDigitalCrown(delta: 6); sleep(1); shot("3-list-end")
        see("Sound test").tap(); sleep(2); shot("4-sound")
        see("All three").tap()
        sleep(9); shot("5-sound-runs")
        sleep(14); shot("6-sound-after-cut")
        down(); down(); shot("7-sound-down")
        see("Stop").tap(); sleep(2); top(); shot("8-sound-done")
        see("Only way 3").tap(); sleep(10); top(); shot("9-sound-way3"); see("Stop").tap(); sleep(1)
        top(); back()
        see("Recording test").tap(); sleep(2); shot("10-recording")
        see("Start").tap(); sleep(35); shot("11-recording-runs")
        see("Stop").tap(); sleep(2); top(); shot("12-recording-done")
        back()
        see("Results").tap(); sleep(2); shot("13-results"); down(); down(); shot("14-results-down")
        top(); back()
        top()
        see("Send the offer").tap(); sleep(1); shot("15-todo"); back()
        add("16")
        see("Undo").tap()
        sleep(1); shot("16-undone")
    }

    /// What the Action button's shortcut opens: the app with the watch's input there by itself.
    func testShortcut() {
        app.launchArguments = ["-add-by-voice"]
        app.launch()
        type("19")
        see("Added")
        shot("19-added")
    }

    /// The watch's own question for the microphone, with our words (walk.sh takes the permission away first).
    func testQuestion() {
        app.launch()
        see("Recording test", 30).tap()
        see("Start").tap()
        sleep(3)
        shot("17-microphone")
        down(); down(); shot("18-microphone-down")
    }

    /// The same screen against our real test server (LIVE in walk.sh), a minute for each way.
    func testLive() {
        app.launch()
        see("Reply to Nora", 30)
        see("Sound test").tap()
        for n in 1...3 {
            top()
            see("Only way \(n)").tap()
            sleep(60)
            top()
            shot("live-\(n)")
            for line in app.staticTexts.allElementsBoundByIndex.map(\.label) where line.contains(": ") { print("WALK way \(n) | \(line)") }
            see("Stop").tap()
            sleep(2)
        }
    }

    /// + and the watch's own input, typed here; then what the list says about it.
    private func add(_ n: String) {
        top()
        app.buttons.matching(NSPredicate(format: "label == 'Add a to-do'")).firstMatch.tap()
        type(n)
        see("Added")
        shot(n + "-added")
    }

    /// The watch's own keyboard (a simulator has no dictation), key by key.
    private func type(_ n: String) {
        func key(_ name: String) -> XCUIElement { app.descendants(matching: .any).matching(NSPredicate(format: "label ==[c] %@", name)).firstMatch }
        if !key("Done").waitForExistence(timeout: 40) { print("WALK no input\n\(app.debugDescription)") }
        shot(n + "-add")
        for letter in ["M", "I", "L", "K"] {
            if key(letter).waitForExistence(timeout: 5) { key(letter).tap() } else { print("WALK no key \(letter)\n\(app.debugDescription)"); break }
        }
        sleep(1)
        shot(n + "-typed")
        key("Done").tap()
    }

    /// With an iPhone beside it that is signed in to a made-up Machine: its to-dos, one added and taken back.
    func testPhone() {
        app.launch()
        for n in 1...12 {  // the two simulators need a while to find each other
            sleep(10)
            if !thing("No iPhone").exists && app.cells.count > 0 { print("WALK phone there after \(n * 10) s"); break }
            if n % 4 == 0 { app.terminate(); app.launch() }
        }
        shot("p1-list")
        see("Results").tap(); sleep(1)
        print("WALK phone | \(thing("arm64").label.replacingOccurrences(of: "\n", with: ", "))")
        back(); top()
        for text in app.staticTexts.allElementsBoundByIndex.map(\.label) { print("WALK phone | \(text)") }
        XCTAssertFalse(thing("No iPhone").exists || thing("Not signed in").exists, "the made-up list")
        add("p2")
        sleep(3)
        see("Undo").tap()
        see("Undone")
        shot("p3-undone")
        sleep(8)
        for text in app.staticTexts.allElementsBoundByIndex.map(\.label) { print("WALK after | \(text)") }
    }
}
