import AVFoundation
import SwiftUI

/// Records for 30 minutes, also with the wrist down, in pieces of 30 seconds as a meeting's recording would be, and
/// counts what really came in. Each piece is deleted once counted; nothing leaves the watch.
@MainActor
final class RecordingTest: ObservableObject {
    static let minutes = 30.0
    @Published var running = false
    @Published var lines: [String] = []
    @Published var problem: String?
    weak var results: Results?
    private var mic: Mic?
    private var pieces: Pieces?
    private var began = Date(), battery: Int?
    private var timer: Timer?
    private static let key = "recording"  // the last numbers, in case watchOS ends the app

    func start() {
        guard !running else { return }
        problem = nil
        Task {
            guard await Mic.allowed() else { return problem = "Allow the microphone in Settings, Privacy, Microphone." }
            let mic = Mic(), pieces = Pieces()
            mic.onSound = { pieces.write($0) }
            mic.onLost = { [weak self] why in Task { @MainActor in self?.end("The sound stopped: \(why)") } }
            do { try mic.start(talking: false) } catch {
                mic.stop()
                return problem = "The microphone didn't start: \(error.localizedDescription)"
            }
            self.mic = mic
            self.pieces = pieces
            began = Date()
            battery = Results.battery()
            running = true
            count()
            timer = Timer.scheduledTimer(withTimeInterval: 1, repeats: true) { [weak self] _ in Task { @MainActor in self?.count() } }
        }
    }

    private func count() {
        guard running, let mic, let pieces else { return }
        let passed = Date().timeIntervalSince(began)
        lines = ["Time passed: \(clock(passed))", "Recorded: \(clock(pieces.seconds))", "Longest gap: \(gap(mic.longest))",
                 "Interruptions: \(mic.interruptions)", "Pieces saved: \(pieces.saved)", Results.battery(from: battery)]
        if Int(passed) % 10 == 0 { UserDefaults.standard.set(["at": began, "lines": lines] as [String: Any], forKey: Self.key) }
        if passed >= Self.minutes * 60 { end(nil) }
    }

    func stop() { end("You stopped it") }

    private func end(_ why: String?) {
        guard running else { return }
        count()
        running = false
        timer?.invalidate()
        mic?.stop()
        pieces?.close()
        mic = nil
        pieces = nil
        if let why { lines.append(why) }
        UserDefaults.standard.removeObject(forKey: Self.key)
        results?.keep(Result(name: "Recording", at: began, lines: lines))
    }

    /// The last test never got to its end: watchOS ended the app, and its last numbers say when.
    func sayIfEnded() {
        if !running { Pieces.clear() }
        guard !running, let left = UserDefaults.standard.dictionary(forKey: Self.key) else { return }
        UserDefaults.standard.removeObject(forKey: Self.key)
        lines = (left["lines"] as? [String] ?? []) + ["The watch ended the app about then"]
        results?.keep(Result(name: "Recording", at: left["at"] as? Date ?? Date(), lines: lines))
    }
}

/// 16 kHz mono files of 30 seconds in the app's temporary folder, one at a time.
final class Pieces: @unchecked Sendable {
    private let queue = DispatchQueue(label: "pieces")
    private let format = AVAudioFormat(commonFormat: .pcmFormatInt16, sampleRate: 16_000, channels: 1, interleaved: true)!
    private var converter: AVAudioConverter?
    private var file: AVAudioFile?
    private var frames = 0.0, done = 0
    var seconds: Double { queue.sync { frames / 16_000 } }
    var saved: Int { queue.sync { done } }
    private static let url = FileManager.default.temporaryDirectory.appendingPathComponent("piece.wav")
    private var url: URL { Self.url }
    /// What a test that was cut off left behind.
    static func clear() { try? FileManager.default.removeItem(at: url) }

    func write(_ sound: AVAudioPCMBuffer) {
        queue.sync {
            if converter?.inputFormat != sound.format { converter = AVAudioConverter(from: sound.format, to: format) }
            let room = AVAudioFrameCount(Double(sound.frameLength) * 16_000 / sound.format.sampleRate) + 64
            guard let converter, let out = AVAudioPCMBuffer(pcmFormat: format, frameCapacity: room) else { return }
            var given = false
            converter.convert(to: out, error: nil) { _, status in
                status.pointee = given ? .noDataNow : .haveData
                defer { given = true }
                return given ? nil : sound
            }
            if file == nil { file = try? AVAudioFile(forWriting: url, settings: format.settings, commonFormat: .pcmFormatInt16, interleaved: true) }
            guard let file, out.frameLength > 0, (try? file.write(from: out)) != nil else { return }
            frames += Double(out.frameLength)
            if file.length >= 480_000 { finish() }
        }
    }

    private func finish() {
        guard file != nil else { return }
        file = nil
        if FileManager.default.fileExists(atPath: url.path) { done += 1 }
        try? FileManager.default.removeItem(at: url)
    }

    func close() { queue.sync { finish() } }
}

struct RecordingScreen: View {
    @EnvironmentObject private var test: RecordingTest

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 10) {
                if test.running {
                    Label("Recording", systemImage: "record.circle").foregroundStyle(Look.red)
                    Lines(lines: test.lines)
                    Button("Stop") { test.stop() }.tint(Look.red)
                } else {
                    Button { test.start() } label: { StartLabel(title: "Start", under: "\(Int(RecordingTest.minutes)) minutes") }
                        .buttonStyle(.borderedProminent)
                    if let problem = test.problem { Text(problem).font(.footnote).foregroundStyle(Look.amber) }
                    Lines(lines: test.lines)
                    Note("Start it, put your wrist down and go on with your day.")
                    Note("The sound stays on your watch and is deleted when the test ends. Only times and gaps are shown.")
                }
            }
            .scenePadding(.horizontal)
        }
        .navigationTitle("Recording test")
    }
}
