import Foundation

/// A press on a notification's Do it, Snooze or Mark done, kept on the phone from the moment of the press until the Machine
/// has it. Its key is the decision's id: the Machine counts one id once, so it can be sent again when no answer came.
struct Press: Codable, Equatable {
    var tag: String
    var action: String
    var key: String
    var at: Date
    var machine: String  // the Machine it is for: never sent to another
    var title: String
    var events: [String: String]
    var told = false  // the owner was told it isn't through yet

    static let hours: Double = 12  // as Android's NoticeRetry

    /// It means nothing any more: 12 hours old, a 2 hour snooze whose 2 hours are over, or "until tomorrow" once it is tomorrow.
    func over(_ now: Date = Date(), _ calendar: Calendar = .current) -> Bool {
        if now.timeIntervalSince(at) > Press.hours * 3600 || now < at.addingTimeInterval(-60) { return true }
        if action == "snooze2h" { return now >= at.addingTimeInterval(2 * 3600) }
        if action == "snooze" { return !calendar.isDate(now, inSameDayAs: at) }
        return false
    }

    /// Sent late, a 2 hour snooze still ends 2 hours after the press.
    func until(_ now: Date = Date()) -> Date? {
        action == "snooze2h" && now.timeIntervalSince(at) > 60 ? at.addingTimeInterval(2 * 3600) : nil
    }
}

/// The presses that wait, one file per to-do in the app group: a newer press on the same to-do takes the older one's place.
/// Used by the app; tests/PressBoxTest.swift runs it alone.
struct PressBox {
    let root: URL

    private var box: URL { root.appendingPathComponent("presses", isDirectory: true) }

    static func shared() -> PressBox? {
        FileManager.default.containerURL(forSecurityApplicationGroupIdentifier: "group.computer.themachine.app").map { PressBox(root: $0) }
    }

    private func file(_ tag: String) -> URL? {
        tag.range(of: "^[A-Za-z0-9_-]{1,64}$", options: .regularExpression) == nil ? nil : box.appendingPathComponent(tag + ".json")
    }

    @discardableResult
    func keep(_ press: Press) -> Bool {
        guard let file = file(press.tag), let data = try? JSONEncoder().encode(press) else { return false }
        try? FileManager.default.createDirectory(at: box, withIntermediateDirectories: true)
        // Readable after the first unlock, as the sign-in it is sent with: iOS may wake the app while the phone is locked
        return (try? data.write(to: file, options: [.atomic, .completeFileProtectionUntilFirstUserAuthentication])) != nil
    }

    func waiting(_ tag: String) -> Press? {
        file(tag).flatMap { try? Data(contentsOf: $0) }.flatMap { try? JSONDecoder().decode(Press.self, from: $0) }
    }

    /// Oldest first.
    func all() -> [Press] {
        let names = (try? FileManager.default.contentsOfDirectory(atPath: box.path)) ?? []
        return names.filter { $0.hasSuffix(".json") }.compactMap { waiting(String($0.dropLast(5))) }.sorted { $0.at < $1.at }
    }

    /// Only this press goes, never a newer one on the same to-do.
    func drop(_ press: Press) {
        guard waiting(press.tag)?.key == press.key, let file = file(press.tag) else { return }
        try? FileManager.default.removeItem(at: file)
    }

    func clear() { try? FileManager.default.removeItem(at: box) }
}
