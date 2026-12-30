import SwiftUI

/// The Apple Watch trial: the to-do list through the iPhone app, a to-do added by voice, and two tests that only a real
/// watch can answer. The watch holds no address, sign-in or key; the iPhone app asks the Machine (App/WatchBridge.swift).
@main
struct WatchTrialApp: App {
    @StateObject private var todos = Todos()
    @StateObject private var results = Results()
    @StateObject private var sound = SoundTest()
    @StateObject private var recording = RecordingTest()
    @Environment(\.scenePhase) private var phase

    var body: some Scene {
        WindowGroup {
            NavigationStack { HomeScreen() }
                .environmentObject(todos).environmentObject(results).environmentObject(sound).environmentObject(recording)
                .tint(Look.accent)
                .onChange(of: phase, initial: true) { _, now in if now == .active { todos.refresh() } }
                .onAppear { sound.results = results; recording.results = results; recording.sayIfEnded() }
        }
    }
}

/// The Wear app's colors (mobile/android/wear WearTheme.kt).
enum Look {
    static let accent = Color(red: 0xBC / 255, green: 0xCB / 255, blue: 0xA8 / 255)
    static let onAccent = Color(red: 0x13 / 255, green: 0x15 / 255, blue: 0x18 / 255)
    static let dim = Color(red: 0xA5 / 255, green: 0xAE / 255, blue: 0xA7 / 255)
    static let amber = Color(red: 0xE5 / 255, green: 0xB8 / 255, blue: 0x69 / 255)
    static let red = Color(red: 0xE0 / 255, green: 0x6C / 255, blue: 0x65 / 255)
}

struct HomeScreen: View {
    @EnvironmentObject private var todos: Todos
    @ObservedObject private var voice = AddByVoice.shared

    var body: some View {
        List {
            if let added = todos.added { AddedRow(added: added) }
            if let note = todos.note {
                Text(note).font(.footnote).foregroundStyle(Look.amber).listRowBackground(Color.clear)
            }
            ForEach(todos.items) { todo in
                NavigationLink { TodoScreen(todo: todo) } label: { TodoRow(todo: todo) }
            }
            if todos.items.isEmpty && todos.note == nil {
                Text(todos.updating ? "Updating…" : "All clear").font(.body).foregroundStyle(Look.dim)
                    .frame(maxWidth: .infinity).listRowBackground(Color.clear)
            }
            if todos.more > 0 {
                Text("\(todos.more) more on your phone").font(.footnote).foregroundStyle(Look.dim).listRowBackground(Color.clear)
            }
            Section("For this trial") {
                NavigationLink { SoundScreen() } label: { Label("Sound test", systemImage: "waveform") }
                NavigationLink { RecordingScreen() } label: { Label("Recording test", systemImage: "record.circle") }
                NavigationLink { ResultsScreen() } label: { Label("Results", systemImage: "list.number") }
            }
        }
        .navigationDestination(isPresented: $voice.asked) { AddScreen() }
        #if DEBUG
        .onAppear { if ProcessInfo.processInfo.arguments.contains("-add-by-voice"), !voice.walked { voice.walked = true; voice.asked = true } }  // the walk: as the shortcut does
        #endif
        .navigationTitle(todos.count > 0 ? "For you · \(todos.count)" : "For you")
        .toolbar {
            ToolbarItem(placement: .topBarLeading) { Image("Robot").resizable().scaledToFit().frame(width: 32, height: 32).accessibilityHidden(true) }
            // The same as the Action button's shortcut: straight to voice (AddByVoice.swift)
            ToolbarItem(placement: .topBarTrailing) {
                Button { voice.asked = true } label: { Image(systemName: "plus").foregroundStyle(Look.onAccent) }  // watchOS fills this one with the accent
                    .accessibilityLabel("Add a to-do")
            }
        }
    }
}

struct TodoRow: View {
    let todo: Todo
    var body: some View {
        VStack(alignment: .leading, spacing: 2) {
            Text(todo.title).font(.headline).lineLimit(2)
            if let due = todo.dueWords() {
                Text(due.words).font(.footnote).foregroundStyle(due.late ? Look.amber : Look.dim)
            }
        }
        .padding(.vertical, 4)
    }
}

struct TodoScreen: View {
    let todo: Todo
    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 8) {
                Text(todo.title).font(.headline)
                if let due = todo.dueWords() { Text(due.words).font(.footnote).foregroundStyle(due.late ? Look.amber : Look.dim) }
                if !todo.summary.isEmpty { Text(todo.summary).font(.body) }
                Text("In this trial you can only read it here.").font(.footnote).foregroundStyle(Look.dim)
            }
            .frame(maxWidth: .infinity, alignment: .leading)
            .scenePadding(.horizontal)
        }
    }
}

struct AddedRow: View {
    @EnvironmentObject private var todos: Todos
    let added: Added

    var body: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text(added.says).font(.footnote).foregroundStyle(added.failed ? Look.amber : Look.accent)
            Text(added.title).font(.headline).lineLimit(3)
            if added.failed {
                Button("Try again") { todos.send(added) }.buttonStyle(.bordered)
            } else if added.done {
                Button("Undo") { todos.undo(added) }.buttonStyle(.bordered)
            }
        }
        .padding(.vertical, 6)
    }
}
