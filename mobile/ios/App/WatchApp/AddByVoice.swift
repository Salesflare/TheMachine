import AppIntents
import SwiftUI
import WatchKit

/// "Add a to-do" for Siri, the Shortcuts app and the Ultra's Action button (Settings, Action Button, Shortcut): opens the
/// app with the watch's voice input already there. Nothing is added before the words are said and accepted.
struct AddTodoIntent: AppIntent {
    static var title: LocalizedStringResource = "Add a to-do"
    static var description = IntentDescription("Opens The Machine and listens for your new to-do.")
    static var openAppWhenRun = true

    @MainActor
    func perform() async throws -> some IntentResult {
        AddByVoice.shared.asked = true
        return .result()
    }
}

struct MachineShortcuts: AppShortcutsProvider {
    static var appShortcuts: [AppShortcut] {
        AppShortcut(intent: AddTodoIntent(), phrases: ["Add a to-do in \(.applicationName)", "New to-do in \(.applicationName)"],
                    shortTitle: "Add a to-do", systemImageName: "plus")
    }
}

final class AddByVoice: ObservableObject {
    static let shared = AddByVoice()
    @Published var asked = false
    #if DEBUG
    var walked = false
    #endif

    /// The watch's own input, straight to voice. False when there is no screen to show it on yet.
    @MainActor
    static func listen(_ done: @escaping (String?) -> Void) -> Bool {
        guard let screen = WKApplication.shared().visibleInterfaceController ?? WKApplication.shared().rootInterfaceController else { return false }
        screen.presentTextInputController(withSuggestions: nil, allowedInputMode: .plain) { found in done(found?.first as? String) }
        return true
    }
}

/// What the shortcut opens. Its button stays, for when the input was closed or didn't come.
struct AddScreen: View {
    @EnvironmentObject private var todos: Todos
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        VStack(spacing: 12) {
            Text("What needs doing?").font(.headline)
            TextFieldLink(prompt: Text("What needs doing?")) {
                Image(systemName: "mic.fill").font(.title2).foregroundStyle(Look.onAccent).frame(maxWidth: .infinity)
            } onSubmit: { add($0) }
                .buttonStyle(.borderedProminent)
                .accessibilityLabel("Say it")
        }
        .scenePadding(.horizontal)
        .task {
            for _ in 0..<10 {  // the app may still be coming up
                try? await Task.sleep(for: .milliseconds(300))
                if AddByVoice.listen({ if let said = $0 { add(said) } }) { return }
            }
        }
    }

    private func add(_ text: String) {
        todos.add(text)
        dismiss()
    }
}
