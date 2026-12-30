// Shared/PressBox.swift on its own, with made-up presses in a temporary folder:
//   swiftc -o /tmp/press-box-test mobile/ios/App/Shared/PressBox.swift mobile/ios/App/tests/PressBoxTest.swift && /tmp/press-box-test
import Foundation

@main
struct PressBoxTest {
    static func need(_ ok: Bool, _ what: String) {
        guard ok else { print("FAILED: \(what)"); exit(1) }
        print("ok: \(what)")
    }

    static func main() {
        let root = FileManager.default.temporaryDirectory.appendingPathComponent("press-box-test-" + UUID().uuidString)
        defer { try? FileManager.default.removeItem(at: root) }
        var utc = Calendar(identifier: .gregorian)
        utc.timeZone = TimeZone(identifier: "UTC")!
        let box = PressBox(root: root), at = utc.date(from: DateComponents(year: 2027, month: 1, day: 5, hour: 21))!
        let press = { (tag: String, action: String, key: String, after: Double) in
            Press(tag: tag, action: action, key: key, at: at.addingTimeInterval(after), machine: "https://a.example/", title: "Call Sam", events: ["done": "Marked it done"]) }
        let hour = 3600.0

        need(box.all().isEmpty, "nothing waits at first")
        let done = press("aaaa", "done", "notify-1", 5), snooze = press("bbbb", "snooze2h", "notify-2", 0)
        need(box.keep(done) && box.keep(snooze), "two presses are kept")
        need(PressBox(root: root).all() == [snooze, done], "both are there for the next start, oldest first, as they were")

        let newer = press("bbbb", "done", "notify-3", 9)
        need(box.keep(newer) && box.waiting("bbbb") == newer && box.all().count == 2, "a newer press on a to-do takes the older one's place")
        box.drop(snooze)
        need(box.waiting("bbbb") == newer, "the older one's late answer doesn't take the newer one away")
        box.drop(newer)
        need(box.all() == [done], "once the Machine has it, it is gone")
        need(!box.keep(press("../aaaa", "done", "notify-4", 0)), "a tag that is no tag is never a file")

        need(!done.over(at.addingTimeInterval(11 * hour), utc) && done.over(at.addingTimeInterval(13 * hour), utc), "Mark done waits 12 hours")
        need(!snooze.over(at.addingTimeInterval(1.9 * hour), utc) && snooze.over(at.addingTimeInterval(2 * hour), utc), "a 2 hour snooze waits 2 hours")
        let tomorrow = press("cccc", "snooze", "notify-5", 0)
        need(!tomorrow.over(at.addingTimeInterval(2.9 * hour), utc) && tomorrow.over(at.addingTimeInterval(3.1 * hour), utc), "until tomorrow waits until midnight")
        need(done.over(at.addingTimeInterval(-hour), utc), "a clock set back doesn't keep one for good")

        need(snooze.until(at.addingTimeInterval(5)) == nil, "sent at once, the Machine counts the 2 hours")
        need(snooze.until(at.addingTimeInterval(hour)) == at.addingTimeInterval(2 * hour), "sent an hour late, it ends 2 hours after the press")
        need(done.until(at.addingTimeInterval(hour)) == nil, "only a snooze has an end")

        box.clear()
        need(box.all().isEmpty, "leaving the Machine takes them away")
    }
}
