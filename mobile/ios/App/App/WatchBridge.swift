import Foundation
import WatchConnectivity

/// The Apple Watch trial's way to the Machine: the watch asks, this app asks the Machine with the sign-in it keeps
/// (MachineNotice.act), and the watch gets words only, never an address, cookie or key. iOS starts the app in the
/// background for it. Only the calls below; nothing here sends or decides anything.
final class WatchBridge: NSObject, WCSessionDelegate {
    static let shared = WatchBridge()
    private static let most = 30  // to-dos in one answer: a message may hold 64 KB

    func start() {
        guard WCSession.isSupported() else { return }
        WCSession.default.delegate = self
        WCSession.default.activate()
    }

    func session(_ session: WCSession, activationDidCompleteWith state: WCSessionActivationState, error: Error?) {}
    func sessionDidBecomeInactive(_ session: WCSession) {}
    func sessionDidDeactivate(_ session: WCSession) { session.activate() }  // another watch was paired

    func session(_ session: WCSession, didReceiveMessage message: [String: Any], replyHandler reply: @escaping ([String: Any]) -> Void) {
        answer(message, reply)
    }

    #if DEBUG
    /// The simulator's walk: the watch's questions asked here, as its iPhone and watch simulators don't reach each other.
    func walk() {
        let id = "wear-" + UUID().uuidString.lowercased()
        let list: (@escaping ([String: Any]) -> Void) -> Void = { self.answer(["ask": "todos"], $0) }
        list { before in
            NSLog("WALK bridge todos: signed in \(before["signed_in"] ?? "-"), count \(before["count"] ?? "-"), first \((before["todos"] as? [[String: Any]])?.first ?? [:]), sendable \(PropertyListSerialization.propertyList(before, isValidFor: .binary))")
            self.answer(["ask": "add", "id": id, "text": "Buy oat milk"]) { added in
                self.answer(["ask": "add", "id": id, "text": "Buy oat milk"]) { again in
                    list { with in
                        self.answer(["ask": "undo", "id": id]) { undone in
                            list { after in
                                NSLog("WALK bridge add \(added), again \(again), count \(with["count"] ?? "-"), undo \(undone), count \(after["count"] ?? "-")")
                                self.answer(["ask": "send", "id": id]) { NSLog("WALK bridge anything else \($0)") }
                            }
                        }
                    }
                }
            }
        }
    }
    #endif

    private func answer(_ message: [String: Any], _ reply: @escaping ([String: Any]) -> Void) {
        let id = message["id"] as? String ?? ""
        let known = id.range(of: "^wear-[A-Za-z0-9-]{4,59}$", options: .regularExpression) != nil
        switch message["ask"] as? String {
        case "ping": reply(["ok": true])  // the sound test measures the way to the phone and back
        case "todos": todos(reply)
        case "add":
            let text = message["text"] as? String ?? ""
            guard known, !text.isEmpty, text.count <= 2000 else { return reply(["ok": false, "error": "Say it again, a bit shorter."]) }
            act("wear_add", ["id": id, "text": text], reply)
        case "undo" where known: act("wear_undo_add", ["id": id], reply)
        default: reply(["ok": false])
        }
    }

    private func todos(_ reply: @escaping ([String: Any]) -> Void) {
        guard MachineNotice.saved() != nil else { return reply(["signed_in": false]) }
        MachineNotice.act("wear_todos", [:]) { status, o in
            guard status == 200, let o = o, let list = o["todos"] as? [[String: Any]] else {
                return reply(["signed_in": status != 401 && status != 302])
            }
            reply(["signed_in": true, "count": o["count"] as? Int ?? list.count, "todos": list.prefix(Self.most).map { t in
                ["id": t["id"] as? String ?? "", "title": MachineNotice.clip(t["title"] as? String, 120),
                 "summary": MachineNotice.clip(t["summary"] as? String, 300), "due": t["due"] as? String ?? ""]
            }])
        }
    }

    private func act(_ action: String, _ args: [String: Any], _ reply: @escaping ([String: Any]) -> Void) {
        guard MachineNotice.saved() != nil else { return reply(["ok": false, "error": "Sign in on your phone first."]) }
        MachineNotice.act(action, args) { status, o in
            if status == 200 { return reply(["ok": true]) }
            let said = status == 400 ? MachineNotice.clip(o?["error"] as? String, 120) : ""
            reply(["ok": false, "error": said.isEmpty ? "Your Machine didn't answer. Try again." : said])
        }
    }
}
