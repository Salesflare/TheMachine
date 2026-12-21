// Shared/ShareBox.swift on its own, with made-up shares in a temporary folder:
//   swiftc -o /tmp/share-box-test mobile/ios/App/Shared/ShareBox.swift mobile/ios/App/tests/ShareBoxTest.swift && /tmp/share-box-test
import Foundation

@main
struct ShareBoxTest {
    static func need(_ ok: Bool, _ what: String) {
        guard ok else { print("FAILED: \(what)"); exit(1) }
        print("ok: \(what)")
    }

    static func share(_ box: ShareBox, _ text: String, _ files: [(String, Int)] = [], at: Double) -> Bool {
        let dir = box.begin()!
        for (name, size) in files { try! Data(count: size).write(to: dir.appendingPathComponent(name)) }
        return box.keep(dir, text: text, files: files.map { ["file": $0.0, "name": $0.0 + ".pdf", "type": "application/pdf"] }, at: Date(timeIntervalSince1970: at))
    }

    static func main() {
        let root = FileManager.default.temporaryDirectory.appendingPathComponent("share-box-test-" + UUID().uuidString)
        try! FileManager.default.createDirectory(at: root, withIntermediateDirectories: true)
        defer { try? FileManager.default.removeItem(at: root) }
        let box = ShareBox(root: root)
        let text = { (s: [String: Any]?) in s?["text"] as? String }
        let names = { (s: [String: Any]?) in (s?["files"] as? [[String: String]] ?? []).map { $0["name"]! } }

        need(box.isEmpty && box.next() == nil, "nothing waits at first")

        need(share(box, "https://example.com/a", at: 1000) && share(box, "https://example.com/b", at: 2000), "two links are kept")
        need(text(box.next()) == "https://example.com/a\nhttps://example.com/b", "both come, in order")
        need(box.isEmpty, "and are taken once")

        need(share(box, "", [("f0", 10)], at: 1000), "a file is kept")
        need(!share(box, "", at: 2000), "one with nothing in it fails")
        let left = box.begin()!  // one that never got whole
        need(share(box, "a note", at: 3000), "another is kept after it")
        let both = box.next()
        need(text(both) == "a note" && names(both) == ["f0.pdf"], "a failed one takes nothing with it")
        try? FileManager.default.removeItem(at: left)

        need(share(box, "one", [("f0", 1), ("f1", 1), ("f2", 1)], at: 1000) && share(box, "two", [("f0", 1), ("f1", 1), ("f2", 1)], at: 2000)
             && share(box, "three", at: 3000), "more files than one to-do takes")
        need(text(box.next()) == "one" && !box.isEmpty, "the first, as the second doesn't fit with it")
        need(text(box.next()) == "two\nthree" && box.isEmpty, "then the rest, in order")

        need(share(box, String(repeating: "x", count: 1990), at: 1000) && share(box, "https://example.com/long", at: 2000), "a long text and a link")
        need(text(box.next())?.count == 1990 && text(box.next()) == "https://example.com/long", "the link isn't cut off behind it")

        let old = root.appendingPathComponent("share")
        try! FileManager.default.createDirectory(at: old, withIntermediateDirectories: true)
        try! Data(#"{"text": "from before the update", "files": []}"#.utf8).write(to: old.appendingPathComponent("pending.json"))
        need(share(box, "new", at: 1000), "one more")
        need(text(box.next()) == "from before the update\nnew" && box.isEmpty, "what an earlier version kept comes first")
    }
}
