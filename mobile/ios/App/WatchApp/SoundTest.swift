import AVFoundation
import SwiftUI

/// Live sound both ways over the network, for some minutes: a made-up tone goes to our test server and comes back, while
/// the microphone is really on but only counted. It answers what a real watch must: how long a connection lives, what
/// cuts it, how late the sound is. Three ways, as Apple allows a socket only during live sound and developers report
/// cuts after about 38 seconds.
enum Way: String, CaseIterable, Identifiable {
    case socket = "Way 1", renewed = "Way 2", requests = "Way 3"
    var id: String { rawValue }
    var words: String {
        switch self {
        case .socket: return "One open connection"
        case .renewed: return "The same, renewed every 20 seconds"
        case .requests: return "Two long requests"
        }
    }
}

@MainActor
final class SoundTest: ObservableObject {
    static let minutes = 5.0
    /// Set when the app is built (WATCH_ECHO_URL); without it there is nothing to test against.
    static let server: URL? = (Bundle.main.object(forInfoDictionaryKey: "EchoURL") as? String).flatMap { $0.isEmpty ? nil : URL(string: $0) }

    @Published var way: Way?
    @Published var lines: [String] = []
    @Published var connected = false
    @Published var problem: String?
    weak var results: Results?
    private var next: [Way] = []
    private var line: Tone?
    private var mic: Mic?
    private var began = Date(), battery: Int?, phone: [Double] = []
    private var timer: Timer?, ticks = 0

    func start(_ ways: [Way]) {
        guard way == nil, let server = Self.server, let first = ways.first else { return }
        problem = nil
        way = first
        next = Array(ways.dropFirst())
        Task {
            guard await Mic.allowed() else { return fail("Allow the microphone in Settings, Privacy, Microphone.") }
            guard way == first else { return }
            let mic = Mic(), line = Tone(server: server, way: first)
            mic.onLost = { [weak self] why in Task { @MainActor in self?.end("The sound stopped: \(why)") } }
            do { try mic.start(talking: true) { line.attach($0) } } catch {
                mic.stop()
                return fail("The sound didn't start: \(error.localizedDescription)")
            }
            self.mic = mic
            self.line = line
            began = Date()
            battery = Results.battery()
            phone = []
            ticks = 0
            line.start()
            timer = Timer.scheduledTimer(withTimeInterval: 1, repeats: true) { [weak self] _ in Task { @MainActor in self?.tick() } }
        }
    }

    private func fail(_ why: String) {
        problem = why
        way = nil
        next = []
    }

    private func tick() {
        guard way != nil, let line, let mic else { return }
        ticks += 1
        if way == .renewed, ticks % 20 == 0 { mic.renew() }
        if ticks % 10 == 5 { ping() }
        connected = line.now().connected
        count()
        if Date().timeIntervalSince(began) >= Self.minutes * 60 { end(nil) }
    }

    private func ping() {
        let sent = Date()
        Todos.ask(["ask": "ping"]) { o in
            if o != nil { Task { @MainActor in self.phone.append(Date().timeIntervalSince(sent)) } }
        }
    }

    private func count() {
        guard let line, let mic else { return }
        let s = line.now()
        lines = ["Time passed: \(clock(Date().timeIntervalSince(began)))", "Connected: \(clock(s.live))",
                 "Cuts: \(s.cuts.count)" + (s.cuts.isEmpty ? "" : " (after " + s.cuts.suffix(8).map { "\(Int($0.rounded()))" }.joined(separator: ", ") + " s)"),
                 "Longest silence: \(gap(s.gap))", "App stood still: \(gap(s.paused))",
                 s.trips.isEmpty ? "There and back: no answer yet" : "There and back: \(ms(middle(s.trips))), at worst \(ms(s.trips.max() ?? 0))",
                 "Sound back: \(s.sent == 0 ? 0 : min(100, s.back * 100 / s.sent))%",
                 "Microphone on: \(clock(mic.heard)), longest gap \(gap(mic.longest))", "Echo removed: \(mic.echoCancel ? "yes" : "no")",
                 "Interruptions: \(mic.interruptions)",
                 phone.isEmpty ? "Phone: no answer" : "Phone answers in \(ms(middle(phone))), at worst \(ms(phone.max() ?? 0))",
                 Results.battery(from: battery)]
        if let why = s.why { lines.append("Last cut: \(why)") }
    }

    func stop() {
        next = []
        end("You stopped it")
    }

    private func end(_ why: String?) {
        guard let done = way, line != nil else { way = nil; return }
        count()
        timer?.invalidate()
        line?.stop()
        mic?.stop()
        line = nil
        mic = nil
        if let why { lines.append(why) }
        results?.keep(Result(name: "Sound, \(done.rawValue.lowercased())", at: began, lines: lines))
        way = nil
        connected = false
        if !next.isEmpty { start(next) }
    }

    private func ms(_ s: Double) -> String { "\(Int((s * 1000).rounded())) ms" }
    private func middle(_ all: [Double]) -> Double { all.sorted()[all.count / 2] }
}

/// The tone and its connection. Frames of 972 bytes, 50 a second: a number (4 bytes), when it left (8 bytes), and 20 ms
/// of 24 kHz mono 16-bit sound, the format the voice would have. A cut connection is made again after a second.
final class Tone: NSObject, URLSessionDataDelegate, URLSessionWebSocketDelegate, @unchecked Sendable {
    struct Now {
        var connected = false, live = 0.0, gap = 0.0
        var paused = 0.0  // the longest the app itself stood still: a silence then says nothing about the network
        var cuts: [Double] = [], trips: [Double] = []
        var sent = 0, back = 0
        var why: String?
    }

    private static let frame = 972, samples = 480
    private let server: URL, way: Way
    private let queue = DispatchQueue(label: "tone", qos: .userInteractive)
    private lazy var session: URLSession = {
        let config = URLSessionConfiguration.ephemeral
        config.timeoutIntervalForRequest = 30
        config.timeoutIntervalForResource = 900
        let inside = OperationQueue()
        inside.underlyingQueue = queue
        inside.maxConcurrentOperationCount = 1
        return URLSession(configuration: config, delegate: self, delegateQueue: inside)
    }()
    private let player = AVAudioPlayerNode()
    private let format = AVAudioFormat(commonFormat: .pcmFormatFloat32, sampleRate: 24_000, channels: 1, interleaved: false)!
    private var state = Now()
    private var timer: DispatchSourceTimer?
    private var socket: URLSessionWebSocketTask?
    private var requests: [URLSessionTask] = []
    private var body: (read: InputStream, write: OutputStream)?
    private var waiting = Data(), held = Data()
    private var number: UInt32 = 0
    private var openedAt: TimeInterval?, heardAt: TimeInterval?, sendFrom: TimeInterval = 0, sentHere = 0
    private var firedAt: TimeInterval?
    private var over = false

    init(server: URL, way: Way) {
        self.server = server
        self.way = way
    }

    func attach(_ engine: AVAudioEngine) {
        engine.attach(player)
        engine.connect(player, to: engine.mainMixerNode, format: format)
    }

    func now() -> Now {
        queue.sync {
            var s = state
            if let openedAt { s.live += uptime - openedAt }
            if let heardAt { s.gap = max(s.gap, uptime - heardAt) }
            return s
        }
    }

    private var uptime: TimeInterval { ProcessInfo.processInfo.systemUptime }

    func start() {
        player.play()
        queue.async {
            self.open()
            let t = DispatchSource.makeTimerSource(queue: self.queue)
            t.schedule(deadline: .now(), repeating: .milliseconds(20), leeway: .milliseconds(2))
            t.setEventHandler { [weak self] in self?.send() }
            t.resume()
            self.timer = t
        }
    }

    func stop() {
        queue.sync {
            over = true
            timer?.cancel()
            if let openedAt { state.live += uptime - openedAt }
            openedAt = nil
            drop()
            session.invalidateAndCancel()
        }
        player.stop()
    }

    // MARK: the connection (all on the queue)

    private func open() {
        guard !over else { return }
        waiting = Data()
        held = Data()
        if way == .requests { return openRequests() }
        var parts = URLComponents(url: server.appendingPathComponent("ws"), resolvingAgainstBaseURL: false)!
        parts.scheme = server.scheme == "http" ? "ws" : "wss"
        let task = session.webSocketTask(with: parts.url!)
        socket = task
        task.resume()
        receive(task)
    }

    private func openRequests() {
        let name = (0..<8).map { _ in String(format: "%02x", UInt8.random(in: 0...255)) }.joined()
        let down = session.dataTask(with: server.appendingPathComponent("down/" + name))
        var request = URLRequest(url: server.appendingPathComponent("up/" + name))
        request.httpMethod = "POST"
        request.setValue("application/octet-stream", forHTTPHeaderField: "Content-Type")
        var read: InputStream?, write: OutputStream?
        Stream.getBoundStreams(withBufferSize: 32_768, inputStream: &read, outputStream: &write)
        guard let read, let write else { return }
        write.open()
        body = (read, write)
        let up = session.uploadTask(withStreamedRequest: request)
        requests = [down, up]
        requests.forEach { $0.resume() }
        opened()  // sends from the start: the answer begins once both are there
    }

    private func opened() {
        sendFrom = uptime
        sentHere = 0
    }

    private func lost(_ why: String) {
        guard !over, socket != nil || !requests.isEmpty else { return }
        if let openedAt {
            let lived = uptime - openedAt
            state.live += lived
            state.cuts.append(lived)
        }
        state.connected = false
        state.why = why
        openedAt = nil
        drop()
        queue.asyncAfter(deadline: .now() + 1) { self.open() }
    }

    private func drop() {
        let old = socket, all = requests
        socket = nil
        requests = []
        old?.cancel(with: .normalClosure, reason: nil)
        all.forEach { $0.cancel() }
        body?.write.close()
        body = nil
        sendFrom = 0
    }

    private func live() {
        guard openedAt == nil else { return }
        openedAt = uptime
        state.connected = true
    }

    // MARK: there

    /// What is due by the clock: after a pause of the app it catches up with at most a second, the rest was silence.
    private func send() {
        let now = uptime
        if let firedAt { state.paused = max(state.paused, now - firedAt) }
        firedAt = now
        guard sendFrom > 0 else { return }
        let due = Int((uptime - sendFrom) * 50)
        if due - sentHere > 50 { sentHere = due - 50 }
        while sentHere < due {
            sentHere += 1
            let one = next()
            state.sent += 1
            if let socket {
                socket.send(.data(one)) { _ in }  // a failure also ends the receiving side, which says why
            } else if waiting.count < 100_000 { waiting.append(one) }
        }
        guard let write = body?.write else { return }
        while !waiting.isEmpty, write.hasSpaceAvailable {
            let n = waiting.withUnsafeBytes { write.write($0.bindMemory(to: UInt8.self).baseAddress!, maxLength: waiting.count) }
            if n <= 0 { return }
            waiting = Data(waiting.dropFirst(n))
        }
    }

    /// A soft beep of 0.15 seconds every two seconds, and silence.
    private func next() -> Data {
        var out = Data(capacity: Self.frame)
        withUnsafeBytes(of: number.littleEndian) { out.append(contentsOf: $0) }
        withUnsafeBytes(of: uptime.bitPattern.littleEndian) { out.append(contentsOf: $0) }
        let at = Int(number % 100) * Self.samples
        for i in 0..<Self.samples {
            let t = Double(at + i) / 24_000
            let loud: Double = t < 0.15 ? sin(Double.pi * t / 0.15) * 2_600 : 0
            let value = Int16(sin(2 * Double.pi * 440 * t) * loud)
            withUnsafeBytes(of: value.littleEndian) { out.append(contentsOf: $0) }
        }
        number &+= 1
        return out
    }

    // MARK: and back

    private func receive(_ task: URLSessionWebSocketTask) {
        task.receive { [weak self] answer in
            guard let self else { return }
            self.queue.async {
                guard task === self.socket else { return }
                switch answer {
                case .success(.data(let data)):
                    self.heard(data)
                    self.receive(task)
                case .success: self.receive(task)
                case .failure(let error): self.lost(task.closeCode == .invalid ? Self.words(error) : "closed by the server, \(task.closeCode.rawValue)")
                }
            }
        }
    }

    private func heard(_ one: Data) {
        guard one.count == Self.frame else { return }
        live()
        let now = uptime
        if let heardAt { state.gap = max(state.gap, now - heardAt) }
        heardAt = now
        state.back += 1
        let bytes = [UInt8](one)
        var bits: UInt64 = 0
        for i in (4..<12).reversed() { bits = bits << 8 | UInt64(bytes[i]) }
        if state.back % 10 == 0 { state.trips.append(now - Double(bitPattern: bits)) }
        guard let sound = AVAudioPCMBuffer(pcmFormat: format, frameCapacity: AVAudioFrameCount(Self.samples)), let to = sound.floatChannelData?[0] else { return }
        sound.frameLength = AVAudioFrameCount(Self.samples)
        for i in 0..<Self.samples {
            let low = UInt16(bytes[12 + 2 * i]), high = UInt16(bytes[13 + 2 * i])
            to[i] = Float(Int16(bitPattern: high << 8 | low)) / 32_768
        }
        player.scheduleBuffer(sound)
    }

    func urlSession(_ session: URLSession, webSocketTask task: URLSessionWebSocketTask, didOpenWithProtocol name: String?) {
        guard task === socket else { return }
        live()
        opened()
    }

    func urlSession(_ session: URLSession, dataTask: URLSessionDataTask, didReceive response: URLResponse, completionHandler: @escaping (URLSession.ResponseDisposition) -> Void) {
        let status = (response as? HTTPURLResponse)?.statusCode ?? 0
        if requests.contains(dataTask), status != 200 { lost("the server says \(status)") }
        completionHandler(.allow)
    }

    func urlSession(_ session: URLSession, dataTask: URLSessionDataTask, didReceive data: Data) {
        guard dataTask === requests.first else { return }
        held.append(data)
        while held.count >= Self.frame {
            heard(Data(held.prefix(Self.frame)))
            held = Data(held.dropFirst(Self.frame))
        }
    }

    func urlSession(_ session: URLSession, task: URLSessionTask, needNewBodyStream completionHandler: @escaping (InputStream?) -> Void) {
        completionHandler(requests.contains(task) ? body?.read : nil)
    }

    func urlSession(_ session: URLSession, task: URLSessionTask, didCompleteWithError error: Error?) {
        if requests.contains(task) { lost(error.map(Self.words) ?? "ended by the server") }
    }

    private static func words(_ error: Error) -> String {
        let e = error as NSError
        return "\(e.localizedDescription) (\(e.domain == NSURLErrorDomain ? "" : e.domain + " ")\(e.code))"
    }
}

struct SoundScreen: View {
    @EnvironmentObject private var test: SoundTest

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 10) {
                if let way = test.way {
                    Label(way.rawValue, systemImage: test.connected ? "waveform" : "wifi.exclamationmark")
                        .foregroundStyle(test.connected ? Look.accent : Look.amber)
                    Lines(lines: test.lines)
                    Button("Stop") { test.stop() }.tint(Look.red)
                } else if SoundTest.server == nil {
                    Text("The test server isn't there yet.").foregroundStyle(Look.dim)
                } else {
                    Button { test.start(Way.allCases) } label: { StartLabel(title: "All three", under: "\(Int(SoundTest.minutes) * 3) minutes") }
                        .buttonStyle(.borderedProminent)
                    if let problem = test.problem { Text(problem).font(.footnote).foregroundStyle(Look.amber) }
                    Lines(lines: test.lines)
                    Note("Sends a made-up tone, never your voice, and waits for it to come back. You hear a soft beep.")
                    Note("The microphone is on, but its sound is only measured on your watch. It is not kept or sent.")
                    ForEach(Way.allCases) { way in
                        Button { test.start([way]) } label: {
                            VStack(alignment: .leading) {
                                Text("Only \(way.rawValue.lowercased())")
                                Text(way.words).font(.footnote).foregroundStyle(Look.dim)
                            }
                            .frame(maxWidth: .infinity, alignment: .leading)
                        }
                    }
                }
            }
            .scenePadding(.horizontal)
        }
        .navigationTitle("Sound test")
    }
}
