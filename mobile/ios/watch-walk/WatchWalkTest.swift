import XCTest

/// A walk through the watch trial in the simulator, without a phone: the made-up list, a to-do, both tests, the results.
/// The sound test's other side is echo.py. Run by walk.sh, once per watch size.
final class WatchWalkTest: XCTestCase {
    private let app = XCUIApplication(bundleIdentifier: "computer.themachine.app.watchkitapp")

    override func setUp() { continueAfterFailure = true }

    private func shot(_ name: String) {
        let done = DispatchSemaphore(value: 0)
        URLSession.shared.dataTask(with: URL(string: "http://127.0.0.1:8899/shot?n=" + name)!) { _, _, _ in done.signal() }.resume()
        _ = done.wait(timeout: .now() + 60)
    }

    private func thing(_ start: String) -> XCUIElement {
        app.descendants(matching: .any).matching(NSPredicate(format: "label BEGINSWITH %@", start)).firstMatch
    }

    /// Scrolled to with the crown when it isn't on the screen yet.
    @discardableResult
    private func see(_ start: String, _ wait: TimeInterval = 15) -> XCUIElement {
        let what = thing(start)
        if !what.waitForExistence(timeout: 3) || !what.isHittable {
            for _ in 0..<8 where !(what.exists && what.isHittable) { app.swipeUp(velocity: .slow) }
            for _ in 0..<12 where !(what.exists && what.isHittable) { app.swipeDown(velocity: .slow) }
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
        app.swipeUp(velocity: .slow); sleep(1); shot("2-list-down")
        app.swipeUp(); app.swipeUp(); sleep(1); shot("3-list-end")
        see("Sound test").tap(); sleep(2); shot("4-sound")
        see("All three").tap()
        sleep(9); shot("5-sound-runs")
        sleep(14); shot("6-sound-after-cut")
        app.swipeUp(); sleep(1); shot("7-sound-down")
        see("Stop").tap(); sleep(2); app.swipeDown(); app.swipeDown(); sleep(1); shot("8-sound-done")
        see("Only way 3").tap(); sleep(10); app.swipeDown(); shot("9-sound-way3"); see("Stop").tap(); sleep(1)
        app.swipeDown(); app.swipeDown(); app.swipeDown(); back()
        see("Recording test").tap(); sleep(2); shot("10-recording")
        see("Start").tap(); sleep(35); shot("11-recording-runs")
        see("Stop").tap(); sleep(2); app.swipeDown(); app.swipeDown(); sleep(1); shot("12-recording-done")
        back()
        see("Results").tap(); sleep(2); shot("13-results"); app.swipeUp(); sleep(1); shot("14-results-down")
        app.swipeDown(); app.swipeDown(); back()
        for _ in 0..<4 { app.swipeDown() }
        see("Send the offer").tap(); sleep(1); shot("15-todo"); back()
        app.buttons["Add a to-do"].tap(); sleep(3); shot("16-add")
        print("WALK the input\n\(app.debugDescription)")
    }

    /// The watch's own question for the microphone, with our words (walk.sh takes the permission away first).
    func testQuestion() {
        app.launch()
        see("Recording test", 30).tap()
        see("Start").tap()
        sleep(3)
        shot("17-microphone")
        app.swipeUp(); sleep(1); shot("18-microphone-down")
    }

    /// The same screen against our real test server (LIVE in walk.sh), a minute for each way.
    func testLive() {
        app.launch()
        see("Reply to Nora", 30)
        see("Sound test").tap()
        for n in 1...3 {
            for _ in 0..<4 { app.swipeDown() }
            see("Only way \(n)").tap()
            sleep(60)
            for _ in 0..<3 { app.swipeDown() }
            shot("live-\(n)")
            for line in app.staticTexts.allElementsBoundByIndex.map(\.label) where line.contains(": ") { print("WALK way \(n) | \(line)") }
            see("Stop").tap()
            sleep(2)
        }
    }
}
