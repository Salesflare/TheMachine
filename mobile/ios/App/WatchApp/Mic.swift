import AVFoundation
import WatchKit

/// What both tests need of the watch's sound: the session, the microphone counted (never kept or sent by itself), and
/// what iOS says when it takes the sound away.
final class Mic {
    let engine = AVAudioEngine()
    private(set) var heard = 0.0       // seconds of microphone sound
    private(set) var longest = 0.0     // the longest time without any
    private(set) var interruptions = 0
    private(set) var echoCancel = false
    private var last: TimeInterval?
    private var watching: [NSObjectProtocol] = []
    private let lock = NSLock()
    /// Every buffer, on the sound's own thread.
    var onSound: ((AVAudioPCMBuffer) -> Void)?
    /// The sound stopped and could not be started again.
    var onLost: ((String) -> Void)?

    static func allowed() async -> Bool { await AVAudioApplication.requestRecordPermission() }

    func start(talking: Bool, attach: ((AVAudioEngine) -> Void)? = nil) throws {
        let session = AVAudioSession.sharedInstance()
        if talking {
            try session.setCategory(.playAndRecord, mode: .voiceChat, options: [])
        } else {
            try session.setCategory(.record, mode: .default, options: [])
        }
        try session.setActive(true)
        if talking {  // Apple lists it for watchOS; developers say it does nothing there: the result says which
            do { try engine.inputNode.setVoiceProcessingEnabled(true); echoCancel = engine.inputNode.isVoiceProcessingEnabled } catch { echoCancel = false }
        }
        attach?(engine)
        try listen()
        let center = NotificationCenter.default
        watching = [
            center.addObserver(forName: AVAudioSession.interruptionNotification, object: nil, queue: .main) { [weak self] n in
                guard let self, let raw = n.userInfo?[AVAudioSessionInterruptionTypeKey] as? UInt else { return }
                if raw == AVAudioSession.InterruptionType.began.rawValue { self.interruptions += 1 } else { self.again() }
            },
            center.addObserver(forName: .AVAudioEngineConfigurationChange, object: engine, queue: .main) { [weak self] _ in self?.again() },
        ]
    }

    private func listen() throws {
        let input = engine.inputNode
        let format = input.outputFormat(forBus: 0)
        guard format.sampleRate > 0, format.channelCount > 0 else { throw NSError(domain: "No microphone", code: 0) }
        input.removeTap(onBus: 0)
        input.installTap(onBus: 0, bufferSize: 4096, format: format) { [weak self] buffer, _ in self?.count(buffer) }
        engine.prepare()
        try engine.start()
    }

    private func again() {
        guard !watching.isEmpty, !engine.isRunning else { return }
        do {
            try AVAudioSession.sharedInstance().setActive(true)
            try listen()
        } catch { onLost?(error.localizedDescription) }
    }

    private func count(_ buffer: AVAudioPCMBuffer) {
        let now = ProcessInfo.processInfo.systemUptime, seconds = Double(buffer.frameLength) / buffer.format.sampleRate
        lock.lock()
        heard += seconds
        if let last { longest = max(longest, now - last - seconds) }
        last = now
        lock.unlock()
        onSound?(buffer)
    }

    /// The way round Apple's cut after about 38 seconds, as reported: say again that the session is active.
    func renew() { try? AVAudioSession.sharedInstance().setActive(true) }

    func stop() {
        watching.forEach(NotificationCenter.default.removeObserver)
        watching = []
        engine.inputNode.removeTap(onBus: 0)
        engine.stop()
        try? AVAudioSession.sharedInstance().setActive(false, options: .notifyOthersOnDeactivation)
    }
}
