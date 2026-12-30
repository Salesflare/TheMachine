import SwiftUI
import WatchKit

/// One finished (or cut off) test, in plain numbers the tester can read to us.
struct Result: Codable, Identifiable {
    var id = UUID()
    let name: String
    let at: Date
    var lines: [String]
}

final class Results: ObservableObject {
    @Published private(set) var all: [Result] = []
    private static let key = "results"

    init() {
        if let data = UserDefaults.standard.data(forKey: Self.key) { all = (try? JSONDecoder().decode([Result].self, from: data)) ?? [] }
    }

    func keep(_ one: Result) {
        all = Array(([one] + all.filter { $0.id != one.id }).prefix(12))
        UserDefaults.standard.set(try? JSONEncoder().encode(all), forKey: Self.key)
    }

    static var watch: String {
        let d = WKInterfaceDevice.current()
        return "\(model), watchOS \(d.systemVersion), app \(Bundle.main.object(forInfoDictionaryKey: "CFBundleVersion") as? String ?? "?")"
    }

    private static var model: String {
        var info = utsname()
        uname(&info)
        return withUnsafeBytes(of: &info.machine) { String(decoding: $0.prefix { $0 != 0 }, as: UTF8.self) }
    }

    static func battery() -> Int? {
        let d = WKInterfaceDevice.current()
        d.isBatteryMonitoringEnabled = true
        return d.batteryLevel < 0 ? nil : Int((d.batteryLevel * 100).rounded())
    }

    static func battery(from: Int?) -> String {
        guard let from, let now = battery() else { return "Battery: unknown" }
        return "Battery: \(from)% to \(now)%"
    }
}

/// 12:05 or 1:02:05.
func clock(_ seconds: Double) -> String {
    let s = Int(seconds.rounded())
    return s >= 3600 ? String(format: "%d:%02d:%02d", s / 3600, s / 60 % 60, s % 60) : String(format: "%d:%02d", s / 60, s % 60)
}

/// 0.4 s, 12 s.
func gap(_ seconds: Double) -> String { seconds < 9.95 ? String(format: "%.1f s", seconds) : "\(Int(seconds.rounded())) s" }

struct Lines: View {
    let lines: [String]
    var body: some View {
        VStack(alignment: .leading, spacing: 4) {
            ForEach(Array(lines.enumerated()), id: \.offset) { _, line in Text(line).font(.footnote).monospacedDigit() }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

struct Note: View {
    let text: String
    init(_ text: String) { self.text = text }
    var body: some View { Text(text).font(.footnote).foregroundStyle(Look.dim).fixedSize(horizontal: false, vertical: true) }
}

/// A test's main button: what it starts, and how long that takes.
struct StartLabel: View {
    let title: String, under: String
    var body: some View {
        VStack(spacing: 0) {
            Text(title).font(.headline)
            Text(under).font(.footnote)
        }
        .foregroundStyle(Look.onAccent)
        .frame(maxWidth: .infinity)
    }
}

struct ResultsScreen: View {
    @EnvironmentObject private var results: Results
    var body: some View {
        List {
            Text("\(Results.watch)\niPhone: \(Todos.link)").font(.footnote).foregroundStyle(Look.dim).listRowBackground(Color.clear)
            if results.all.isEmpty { Text("No tests done yet").foregroundStyle(Look.dim).listRowBackground(Color.clear) }
            ForEach(results.all) { one in
                VStack(alignment: .leading, spacing: 4) {
                    Text(one.name).font(.headline)
                    Text(one.at.formatted(date: .abbreviated, time: .shortened)).font(.footnote).foregroundStyle(Look.dim)
                    Lines(lines: one.lines)
                }
                .padding(.vertical, 6)
            }
        }
        .navigationTitle("Results")
    }
}
