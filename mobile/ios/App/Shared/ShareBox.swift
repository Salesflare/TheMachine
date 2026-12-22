import Foundation

/// What the share sheet handed over, waiting in the app group for the app to open: each share in a folder of its own
/// (its files and pending.json), named by when it came. A share only ever adds its own folder, whole or not at all, and
/// the app takes them oldest first. Used by the Share extension and the app; tests/ShareBoxTest.swift runs it alone.
struct ShareBox {
    static let group = "group.computer.themachine.app"
    static let maxFiles = 5
    static let maxBytes = 10 * 1024 * 1024
    static let maxText = 2000  // what New to-do takes (dashboard/new-todo.js)

    let root: URL

    private var box: URL { root.appendingPathComponent("shares", isDirectory: true) }

    static func shared() -> ShareBox? {
        FileManager.default.containerURL(forSecurityApplicationGroupIdentifier: group).map { ShareBox(root: $0) }
    }

    /// A folder to put a share's files in while it is read; no share yet (keep).
    func begin() -> URL? {
        let dir = FileManager.default.temporaryDirectory.appendingPathComponent("share-" + UUID().uuidString, isDirectory: true)
        return (try? FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)) == nil ? nil : dir
    }

    /// The share in `dir` is whole: it waits after the ones that came before it. False: it couldn't be kept, and is gone.
    func keep(_ dir: URL, text: String, files: [[String: String]], at: Date = Date()) -> Bool {
        let name = String(format: "%015.0f-", at.timeIntervalSince1970 * 1000) + UUID().uuidString
        do {
            guard !text.isEmpty || !files.isEmpty else { throw CocoaError(.fileWriteUnknown) }
            try JSONSerialization.data(withJSONObject: ["text": text, "files": files]).write(to: dir.appendingPathComponent("pending.json"))
            try FileManager.default.createDirectory(at: box, withIntermediateDirectories: true)
            try FileManager.default.moveItem(at: dir, to: box.appendingPathComponent(name, isDirectory: true))
            return true
        } catch {
            try? FileManager.default.removeItem(at: dir)
            return false
        }
    }

    /// Every share that waits, oldest first; in front the one an earlier version of the app kept ("share", only one).
    private var waiting: [URL] {
        let old = root.appendingPathComponent("share", isDirectory: true)
        let all = (try? FileManager.default.contentsOfDirectory(at: box, includingPropertiesForKeys: nil)) ?? []
        return ([old] + all.sorted { $0.lastPathComponent < $1.lastPathComponent })
            .filter { FileManager.default.fileExists(atPath: $0.appendingPathComponent("pending.json").path) }
    }

    var isEmpty: Bool { waiting.isEmpty }

    /// Those that fit in one New to-do together, in order: {text, files: [{name, type, data (base64)}]}. They are gone from
    /// here then; what doesn't fit waits for the next time. Nil when none waits.
    func next() -> [String: Any]? {
        var text = "", files: [[String: String]] = [], bytes = 0, taken: [URL] = []
        for dir in waiting {
            guard let data = try? Data(contentsOf: dir.appendingPathComponent("pending.json")),
                  let found = try? JSONSerialization.jsonObject(with: data) as? [String: Any] else { continue }
            var here: [[String: String]] = [], size = 0
            for f in (found["files"] as? [[String: String]] ?? []).prefix(Self.maxFiles) {
                guard let name = f["file"], !name.contains("/"), let raw = try? Data(contentsOf: dir.appendingPathComponent(name)) else { continue }
                size += raw.count
                here.append(["name": f["name"] ?? "file", "type": f["type"] ?? "application/octet-stream", "data": raw.base64EncodedString()])
            }
            let joined = [text, found["text"] as? String ?? ""].filter { !$0.isEmpty }.joined(separator: "\n")
            if !taken.isEmpty, joined.utf16.count > Self.maxText || files.count + here.count > Self.maxFiles || bytes + size > Self.maxBytes { break }
            text = joined
            files += here
            bytes += size
            taken.append(dir)
        }
        for dir in taken { try? FileManager.default.removeItem(at: dir) }
        return taken.isEmpty ? nil : ["text": text, "files": files]
    }
}
