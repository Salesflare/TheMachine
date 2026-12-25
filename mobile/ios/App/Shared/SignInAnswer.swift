import Foundation

/// The owner's sign-in to ChatGPT, or to Google with their own Google app, started in the Machine's dashboard in this app.
/// That page comes back only to 127.0.0.1, which is this phone: so the app listens there, at the port the Machine put in the address, while the sign-in
/// sheet is open, 10 minutes at most (as long as the Machine waits for it), for the one answer with its state. The dashboard
/// hands it to the Machine (settings-chatgpt.js, connections-google.js). Only a one-time code passes here: the verifier it is worth something with, and the
/// tokens, stay on the Machine. Nothing is kept or logged. Same as android/.../SignInAnswer.java and
/// desktop/src/chatgpt.rs. Plain sockets, so tests/SignInAnswerTest.swift runs on its own.
final class SignInAnswer {
    static let lasts: TimeInterval = 10 * 60
    /// What the dashboard goes to on Cancel: nobody waits for the answer any more.
    static let stoppedPage = "computer.themachine.app://sign-in-stopped"
    static let biggest = 16 * 1024
    static let most = 16  // connections at once
    private static let back = "http://127.0.0.1:"
    /// The page's host, where on this phone it comes back to, and the dashboard's event for it
    private static let pages = ["auth.openai.com": ("/auth/callback", "machinesignin"), "accounts.google.com": ("/oauth2/callback", "machinegoogle")]

    let port: UInt16, event: String
    var lasts = SignInAnswer.lasts
    private let path: String, state: String
    private let lock = NSLock()
    private var over = false, busy = 0

    /// For OpenAI's or Google's sign-in page that comes back to this phone; nil for any other address.
    init?(_ url: URL) {
        guard let u = URLComponents(url: url, resolvingAgainstBaseURL: false), u.scheme == "https", let (path, event) = SignInAnswer.pages[u.host ?? ""],
              u.port == nil, u.user == nil, u.password == nil,
              let to = SignInAnswer.part(u.percentEncodedQuery, "redirect_uri"), let state = SignInAnswer.part(u.percentEncodedQuery, "state"),
              state.utf8.count >= 32, to.hasPrefix(SignInAnswer.back), to.hasSuffix(path) else { return nil }
        let digits = to.dropFirst(SignInAnswer.back.count).dropLast(path.count)
        guard (4...5).contains(digits.count), digits.utf8.allSatisfy({ (48...57).contains($0) }), let port = UInt16(digits), port >= 1024 else { return nil }
        self.port = port
        self.path = path
        self.event = event
        self.state = state
    }

    /// The one value of that name in a query; nil without it, or with two.
    static func part(_ query: String?, _ name: String) -> String? {
        let found = (query ?? "").components(separatedBy: "&").filter { $0.hasPrefix(name + "=") }
        guard found.count == 1 else { return nil }
        return String(found[0].dropFirst(name.count + 1)).replacingOccurrences(of: "+", with: " ").removingPercentEncoding
    }

    /// The query of this sign-in's own answer, from the head of a request; nil for anything else.
    func asked(_ head: String) -> String? {
        let lines = head.components(separatedBy: "\r\n"), first = lines[0].components(separatedBy: " ")
        guard first.count == 3, first[0] == "GET", first[2].hasPrefix("HTTP/1."), first[1].hasPrefix(path + "?") else { return nil }
        let hosts = lines.dropFirst().prefix { !$0.isEmpty }.filter { $0.lowercased().hasPrefix("host:") }
        guard hosts.count == 1, hosts[0].dropFirst(5).trimmingCharacters(in: .whitespaces) == "127.0.0.1:\(port)" else { return nil }
        let query = String(first[1].dropFirst(path.count + 1))
        return SignInAnswer.part(query, "state") == state ? query : nil
    }

    var stopped: Bool {
        lock.lock()
        defer { lock.unlock() }
        return over
    }

    func stop() { _ = last() }

    private func count(_ more: Int) -> Int {
        lock.lock()
        defer { lock.unlock() }
        busy += more
        return busy
    }

    /// True for the first who asks: one answer.
    private func last() -> Bool {
        lock.lock()
        defer { lock.unlock() }
        defer { over = true }
        return !over
    }

    /// Listens until the answer, the end of its time or stop(). `to`: where the browser goes then. `came`: the answer's
    /// query, once, on a thread of its own. `late`: its time ran out. False when the port is taken.
    func listen(to: String, late: @escaping () -> Void = {}, came: @escaping (String) -> Void) -> Bool {
        var opened = open()
        for _ in 0..<10 where opened == nil {  // opened again: one that was just stopped lets go of the same port
            usleep(50_000)
            opened = open()
        }
        guard let first = opened else { return false }
        let until = Date().addingTimeInterval(lasts)
        Thread.detachNewThread { [self] in
            var server = first
            defer {
                close(server)
                if last() { late() }
            }
            while !stopped, Date() < until {
                var ready = pollfd(fd: server, events: Int16(POLLIN), revents: 0)
                guard poll(&ready, 1, 200) != 0 else { continue }
                let one = accept(server, nil, nil)
                if one >= 0 {
                    guard self.count(1) <= SignInAnswer.most else { close(one); _ = self.count(-1); continue }
                    Thread.detachNewThread {  // a browser opens connections it says nothing on
                        self.answer(one, to, came)
                        _ = self.count(-1)
                    }
                } else if ![EAGAIN, EINTR].contains(errno) {
                    // iOS takes the socket of an app that was away for a while (a code from another app): a new one
                    close(server)
                    server = -1
                    while server < 0, !stopped, Date() < until {
                        if let again = open() { server = again } else { usleep(500_000) }
                    }
                }
            }
        }
        return true
    }

    private static func address(_ port: UInt16) -> sockaddr_in {
        var a = sockaddr_in()
        a.sin_family = sa_family_t(AF_INET)
        a.sin_port = port.bigEndian
        a.sin_addr = in_addr(s_addr: UInt32(0x7F00_0001).bigEndian)  // 127.0.0.1 only
        return a
    }

    private func open() -> Int32? {
        #if canImport(Darwin)
        let fd = socket(AF_INET, SOCK_STREAM, 0)
        #else
        let fd = socket(AF_INET, Int32(SOCK_STREAM.rawValue), 0)
        #endif
        guard fd >= 0 else { return nil }
        var yes: Int32 = 1, at = SignInAnswer.address(port)
        setsockopt(fd, SOL_SOCKET, SO_REUSEADDR, &yes, socklen_t(MemoryLayout<Int32>.size))
        let bound = withUnsafePointer(to: &at) {
            $0.withMemoryRebound(to: sockaddr.self, capacity: 1) { bind(fd, $0, socklen_t(MemoryLayout<sockaddr_in>.size)) }
        }
        guard bound == 0, Foundation.listen(fd, 16) == 0, fcntl(fd, F_SETFL, O_NONBLOCK) == 0 else {
            close(fd)
            return nil
        }
        return fd
    }

    private func answer(_ fd: Int32, _ to: String, _ came: (String) -> Void) {
        defer { close(fd) }
        _ = fcntl(fd, F_SETFL, 0)
        var wait = timeval(tv_sec: 5, tv_usec: 0)
        setsockopt(fd, SOL_SOCKET, SO_RCVTIMEO, &wait, socklen_t(MemoryLayout<timeval>.size))
        setsockopt(fd, SOL_SOCKET, SO_SNDTIMEO, &wait, socklen_t(MemoryLayout<timeval>.size))
        #if canImport(Darwin)
        var yes: Int32 = 1
        setsockopt(fd, SOL_SOCKET, SO_NOSIGPIPE, &yes, socklen_t(MemoryLayout<Int32>.size))
        let flags: Int32 = 0
        #else
        let flags = Int32(MSG_NOSIGNAL)
        #endif
        var head = Data(), some = [UInt8](repeating: 0, count: 2048)
        while head.range(of: Data("\r\n\r\n".utf8)) == nil {
            let n = recv(fd, &some, some.count, 0)
            guard n > 0, head.count + n <= SignInAnswer.biggest else { return }
            head.append(contentsOf: some[0..<n])
        }
        var query = asked(String(decoding: head, as: UTF8.self))
        if query != nil, !last() { query = nil }
        let said = Array(((query == nil ? "HTTP/1.1 404 Not Found\r\n" : "HTTP/1.1 303 See Other\r\nLocation: \(to)\r\n")
            + "Content-Length: 0\r\nCache-Control: no-store\r\nReferrer-Policy: no-referrer\r\nConnection: close\r\n\r\n").utf8)
        _ = send(fd, said, said.count, flags)
        if let query = query { came(query) }
    }
}
