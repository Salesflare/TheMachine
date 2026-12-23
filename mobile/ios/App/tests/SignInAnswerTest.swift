// Shared/SignInAnswer.swift on its own, with a made-up sign-in on 127.0.0.1 (a Mac or Linux):
//   swiftc -o /tmp/sign-in-answer-test mobile/ios/App/Shared/SignInAnswer.swift mobile/ios/App/tests/SignInAnswerTest.swift && /tmp/sign-in-answer-test
import Foundation

@main
struct SignInAnswerTest {
    static let state = "abcdefghijklmnopqrstuvwxyz0123456789_-"

    static func need(_ ok: Bool, _ what: String) {
        guard ok else { print("FAILED: \(what)"); exit(1) }
        print("ok: \(what)")
    }

    static func page(_ host: String, _ back: String, _ state: String = SignInAnswerTest.state) -> URL {
        let to = back.addingPercentEncoding(withAllowedCharacters: .alphanumerics)!
        return URL(string: "https://\(host)/api/accounts/authorize?client_id=x&redirect_uri=\(to)&state=\(state)")!
    }

    static func get(_ port: UInt16, _ target: String, _ host: String) -> String {
        #if canImport(Darwin)
        let fd = socket(AF_INET, SOCK_STREAM, 0)
        #else
        let fd = socket(AF_INET, Int32(SOCK_STREAM.rawValue), 0)
        #endif
        defer { close(fd) }
        var at = sockaddr_in()
        at.sin_family = sa_family_t(AF_INET)
        at.sin_port = port.bigEndian
        at.sin_addr = in_addr(s_addr: UInt32(0x7F00_0001).bigEndian)
        let there = withUnsafePointer(to: &at) {
            $0.withMemoryRebound(to: sockaddr.self, capacity: 1) { connect(fd, $0, socklen_t(MemoryLayout<sockaddr_in>.size)) }
        }
        guard there == 0 else { return "nobody" }
        let ask = Array("GET \(target) HTTP/1.1\r\nHost: \(host)\r\n\r\n".utf8)
        _ = send(fd, ask, ask.count, 0)
        var all = Data(), some = [UInt8](repeating: 0, count: 1024)
        while true {
            let n = recv(fd, &some, some.count, 0)
            if n <= 0 { break }
            all.append(contentsOf: some[0..<n])
        }
        return String(decoding: all, as: UTF8.self)
    }

    static func main() {
        let good = "http://127.0.0.1:23456/auth/callback"
        need(SignInAnswer(page("auth.openai.com", good))?.port == 23456, "OpenAI's page that comes back here")
        for (host, back, own) in [("auth.openai.com.evil.example", good, state), ("auth.openai.com:444", good, state), ("a@auth.openai.com", good, state),
                                  ("auth.openai.com", "http://127.0.0.1:0080/auth/callback", state), ("auth.openai.com", "http://127.0.0.1:99999/auth/callback", state),
                                  ("auth.openai.com", "http://127.0.0.1:23456/other", state), ("auth.openai.com", "http://localhost:23456/auth/callback", state),
                                  ("auth.openai.com", "https://example.com/auth/callback", state), ("auth.openai.com", good, "short")] {
            need(SignInAnswer(page(host, back, own)) == nil, "not \(host) \(back)")
        }

        let port: UInt16 = 24681, sign = SignInAnswer(page("auth.openai.com", "http://127.0.0.1:\(port)/auth/callback"))!
        let told = DispatchSemaphore(value: 0), lock = NSLock()
        var came: [String] = []
        need(sign.listen(to: "computer.themachine.app://back") { q in lock.lock(); came.append(q); lock.unlock(); told.signal() }, "it listens")
        need(!SignInAnswer(page("auth.openai.com", "http://127.0.0.1:\(port)/auth/callback"))!.listen(to: "") { _ in }, "one at a time on a port")
        let here = "127.0.0.1:\(port)", answer = "/auth/callback?code=c%2F1&state=\(state)"
        for (target, host) in [("/favicon.ico", here), ("/auth/callback", here), ("/auth/callback?code=x", here), ("/auth/callback?code=x&state=y", here),
                               ("/auth/done?state=\(state)", here), (answer + "&state=y", here), (answer, "evil.example:\(port)"), (answer, here + "\r\nHost: evil.example")] {
            need(get(port, target, host).hasPrefix("HTTP/1.1 404 "), "not \(target) at \(host.prefix(20))")
        }
        let said = get(port, answer, here)
        need(said.hasPrefix("HTTP/1.1 303 ") && said.contains("Location: computer.themachine.app://back\r\n") && !said.contains(state), "the browser goes back to the app")
        need(told.wait(timeout: .now() + 5) == .success && came == ["code=c%2F1&state=\(state)"], "its answer came, as it was")
        Thread.sleep(forTimeInterval: 1.2)
        need(get(port, answer, here) == "nobody" && came.count == 1, "once: nobody listens then")
    }
}
