import Foundation
import WatchConnectivity
import WatchKit

struct Todo: Identifiable, Equatable {
    let id: String
    var title: String
    var summary = ""
    var due: String?

    struct Due { let words: String; let late: Bool }

    /// Overdue, today, tomorrow, a weekday this week, else the date (as WatchProtocol.kt's dueWords).
    func dueWords(today: Date = Date()) -> Due? {
        guard let due else { return nil }
        let read = DateFormatter()
        read.locale = Locale(identifier: "en_US_POSIX")
        read.dateFormat = "yyyy-MM-dd"
        guard let day = read.date(from: due) else { return nil }
        let days = Calendar.current.dateComponents([.day], from: Calendar.current.startOfDay(for: today), to: day).day ?? 0
        if days < 0 { return Due(words: "Overdue", late: true) }
        if days == 0 { return Due(words: "Today", late: false) }
        if days == 1 { return Due(words: "Tomorrow", late: false) }
        return Due(words: days < 7 ? day.formatted(.dateTime.weekday(.wide)) : day.formatted(.dateTime.day().month()), late: false)
    }

    /// Made-up to-dos, when no iPhone answers.
    static var madeUp: [Todo] {
        let write = DateFormatter()
        write.locale = Locale(identifier: "en_US_POSIX")
        write.dateFormat = "yyyy-MM-dd"
        func day(_ n: Int) -> String { write.string(from: Date().addingTimeInterval(Double(n) * 86400)) }
        return [
            Todo(id: "m1", title: "Reply to Nora about the lease", summary: "She needs a yes or no on the new dates before Friday.", due: day(-1)),
            Todo(id: "m2", title: "Send the offer to Bright Bakery", summary: "The prices are in your notes from Tuesday's call.", due: day(0)),
            Todo(id: "m3", title: "Book the train to Ghent", summary: "The 8:32 still has seats.", due: day(1)),
            Todo(id: "m4", title: "Call the garage", summary: "The car is ready to be picked up."),
        ]
    }
}

struct Added: Equatable {
    let id: String
    let title: String
    var says = "Adding…"
    var done = false
    var failed = false
}

/// The list and what is added to it, all through the iPhone app. `sendMessage` wakes that app when it isn't open.
final class Todos: NSObject, ObservableObject, WCSessionDelegate {
    @Published var items: [Todo] = []
    @Published var count = 0
    @Published var note: String?
    @Published var added: Added?
    @Published var updating = true
    private var madeUp = false
    private var asked = 0
    var more: Int { max(0, count - items.count) }

    override init() {
        super.init()
        guard WCSession.isSupported() else {
            pretend()
            return
        }
        WCSession.default.delegate = self
        WCSession.default.activate()
        DispatchQueue.main.asyncAfter(deadline: .now() + 5) { if self.items.isEmpty && self.asked == 0 { self.pretend() } }
    }

    func session(_ session: WCSession, activationDidCompleteWith state: WCSessionActivationState, error: Error?) {
        DispatchQueue.main.async { state == .activated ? self.refresh() : self.pretend() }  // no iPhone paired: never activated
    }

    func sessionReachabilityDidChange(_ session: WCSession) {
        DispatchQueue.main.async { if session.isReachable && self.madeUp && !self.updating { self.refresh() } }
    }

    func sessionCompanionAppInstalledDidChange(_ session: WCSession) {
        DispatchQueue.main.async { if self.madeUp && !self.updating { self.refresh() } }
    }

    /// One question to the iPhone app; nil: no answer. The answer comes on the main queue.
    /// The connection takes a moment after the app opens: up to `wait` seconds for it.
    static func ask(_ message: [String: Any], wait: Double = 0, _ done: @escaping ([String: Any]?) -> Void) {
        let session = WCSession.default
        guard WCSession.isSupported(), session.activationState == .activated, session.isReachable else {
            link = !WCSession.isSupported() || session.activationState != .activated ? "no iPhone paired"
                : session.isCompanionAppInstalled ? "app there, out of reach" : "no app on the iPhone"
            guard wait > 0 else { return done(nil) }
            return DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) { ask(message, wait: wait - 0.5, done) }
        }
        let sent = Date()
        session.sendMessage(message, replyHandler: { o in
            DispatchQueue.main.async {
                link = "answered in \(Int(Date().timeIntervalSince(sent) * 1000)) ms"
                done(o)
            }
        }, errorHandler: { error in
            DispatchQueue.main.async {
                link = "no answer: \(error.localizedDescription)"
                done(nil)
            }
        })
    }

    /// How the last question to the iPhone went, for the Results page.
    static private(set) var link = "not asked yet"

    func refresh() {
        guard WCSession.isSupported(), WCSession.default.activationState == .activated else { return }
        asked += 1
        let this = asked
        updating = true
        Self.ask(["ask": "todos"], wait: 4) { o in
            guard this == self.asked else { return }
            self.updating = false
            guard let o else { return self.pretend() }
            if o["signed_in"] as? Bool != true { return self.pretend("Not signed in on your phone. These to-dos are made up.") }
            self.madeUp = false
            guard let list = o["todos"] as? [[String: Any]] else { return self.show([], 0, "Your Machine didn't answer") }
            self.show(list.compactMap { t in
                guard let id = t["id"] as? String, let title = t["title"] as? String else { return nil }
                return Todo(id: id, title: title, summary: t["summary"] as? String ?? "", due: t["due"] as? String)
            }, o["count"] as? Int ?? list.count, nil)
        }
    }

    private func show(_ list: [Todo], _ count: Int, _ note: String?) {
        items = list
        self.count = count
        self.note = note
    }

    /// Without a Machine behind it: a list to look at. What was added to it stays until the app starts again.
    private func pretend(_ why: String = "No iPhone. These to-dos are made up.") {
        updating = false
        note = why
        guard !madeUp else { return }
        madeUp = true
        show(Todo.madeUp, Todo.madeUp.count, why)
    }

    func add(_ text: String) {
        let words = text.split(whereSeparator: \.isWhitespace).joined(separator: " ")
        guard !words.isEmpty else { return }
        send(Added(id: "wear-" + UUID().uuidString.lowercased(), title: String(words.prefix(2000))))
    }

    /// The same id when it is sent again: the Machine makes one to-do of it.
    func send(_ one: Added) {
        added = Added(id: one.id, title: one.title)
        if madeUp {
            items.insert(Todo(id: one.id, title: one.title), at: 0)
            count += 1
            return ended(one, "Added", ok: true)
        }
        Self.ask(["ask": "add", "id": one.id, "text": one.title], wait: 4) { o in
            let ok = o?["ok"] as? Bool == true
            self.ended(one, ok ? "Added" : o?["error"] as? String ?? "Not added. Is your phone near?", ok: ok)
            if ok { self.refresh() }
        }
    }

    private func ended(_ one: Added, _ says: String, ok: Bool) {
        guard added?.id == one.id else { return }
        added?.says = says
        added?.done = ok
        added?.failed = !ok
        WKInterfaceDevice.current().play(ok ? .success : .failure)
        if ok { hide(one.id, after: 8) }
    }

    func undo(_ one: Added) {
        if madeUp {
            items.removeAll { $0.id == one.id }
            count = items.count
            added = Added(id: one.id, title: one.title, says: "Undone")
            return hide(one.id, after: 2)
        }
        added = Added(id: one.id, title: one.title, says: "Undoing…")
        Self.ask(["ask": "undo", "id": one.id], wait: 4) { o in
            let ok = o?["ok"] as? Bool == true
            self.added = Added(id: one.id, title: one.title, says: ok ? "Undone" : o?["error"] as? String ?? "Not undone. Remove it on your phone.")
            self.hide(one.id, after: ok ? 2 : 6)
            self.refresh()
        }
    }

    private func hide(_ id: String, after: Double) {
        DispatchQueue.main.asyncAfter(deadline: .now() + after) { if self.added?.id == id { self.added = nil } }
    }
}
