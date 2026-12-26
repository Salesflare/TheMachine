import AppIntents
import SwiftUI

/// Siri and the Shortcuts app (App Shortcuts, iOS 16+): no setup, each phrase says the app's name. Every shortcut asks
/// the owner's own Machine with the sign-in the app keeps for its notification buttons (MachineNotice.act: api/session
/// for the CSRF token, then api/action), and the Machine's own actions do the work (machine/app/siri.py): a new to-do
/// as New to-do makes it, reads through the connected AIs' tools, Snooze and Mark done as the notification buttons'
/// decide. The phone must be unlocked for every one of them (.requiresAuthentication).
///
/// Send: the Machine pins the to-do's only draft (siri_draft) and hands out a one-time confirmation id. Siri shows and
/// says who it goes to (Cc, Bcc), the subject, the whole text and the attachments, then asks its own confirmation
/// (Send). Only then does siri_send take that id, once, and approve exactly that draft, held for Undo in the to-do's
/// chat. A draft that changed in between, or a confirmation too old, is never sent: Siri asks again with the new one.
@available(iOS 16.0, *)
enum MachineSiri {
    struct Failure: Error, CustomLocalizedStringResourceConvertible {
        let words: String
        var localizedStringResource: LocalizedStringResource { LocalizedStringResource(stringLiteral: words) }
    }

    /// The Machine's answer to an action, or a Failure with words for Siri.
    static func ask(_ action: String, _ args: [String: Any] = [:]) async throws -> [String: Any] {
        guard MachineNotice.saved() != nil else { throw Failure(words: "Open The Machine and sign in first.") }
        let (status, answer): (Int, [String: Any]?) = await withCheckedContinuation { done in
            MachineNotice.act(action, args) { done.resume(returning: ($0, $1)) }
        }
        let error = answer?["error"] as? String ?? ""
        if status == 200, let answer = answer { return answer }
        if status == 403 && error == "Operation is not available here" { throw Failure(words: "Your Machine needs an update for this.") }
        if status == 400 && !error.isEmpty { throw Failure(words: error) }  // the Machine's own words
        if status == 403 || (300..<400).contains(status) { throw Failure(words: "Open The Machine and sign in again.") }
        throw Failure(words: "Your Machine didn't answer. Try again in a moment.")
    }

    static func said(_ answer: [String: Any], before: String = "") -> IntentDialog {
        IntentDialog(stringLiteral: before + (answer["say"] as? String ?? ""))
    }

    /// Open to-dos to pick from (siri_todos): with drafts, only those with one draft ready to send.
    static func todos(drafts: Bool, query: String? = nil, ids: [String]? = nil) async throws -> [(id: String, title: String)] {
        var args: [String: Any] = ["drafts": drafts]
        if let query = query { args["query"] = query }
        if let ids = ids { args["ids"] = ids }
        let found = try await ask("siri_todos", args)["todos"] as? [[String: Any]] ?? []
        return found.compactMap { t in
            guard let id = t["id"] as? String, MachineNotice.validTag(id) else { return nil }
            return (id, t["title"] as? String ?? "")
        }
    }

    /// Snooze (until tomorrow) or Mark done: the notification buttons' own decision, with Siri's decision id.
    /// Returns what the Machine says about it: the day a snoozed to-do comes back.
    @discardableResult
    static func decide(_ id: String, _ button: String) async throws -> String {
        let (ok, say): (Bool, String) = await withCheckedContinuation { done in
            var say = ""
            MachineNotice.decide(id, button, by: "siri-", done: { done.resume(returning: ($0, say)) }, said: { say = $0 })
        }
        if !ok { throw Failure(words: "That didn't work. Try it in The Machine.") }
        return say
    }
}

// MARK: to-dos to pick from

@available(iOS 16.0, *)
struct MachineTodo: AppEntity {
    static var typeDisplayRepresentation: TypeDisplayRepresentation = "To-do"
    static var defaultQuery = MachineTodoQuery()
    let id: String
    let title: String
    var displayRepresentation: DisplayRepresentation { DisplayRepresentation(title: "\(title)") }
}

@available(iOS 16.0, *)
struct MachineTodoQuery: EntityStringQuery {
    func entities(for identifiers: [String]) async throws -> [MachineTodo] {
        try await MachineSiri.todos(drafts: false, ids: identifiers).map { MachineTodo(id: $0.id, title: $0.title) }
    }
    func entities(matching string: String) async throws -> [MachineTodo] {
        try await MachineSiri.todos(drafts: false, query: string).map { MachineTodo(id: $0.id, title: $0.title) }
    }
    func suggestedEntities() async throws -> [MachineTodo] {
        try await MachineSiri.todos(drafts: false).map { MachineTodo(id: $0.id, title: $0.title) }
    }
}

/// A to-do with one draft ready to send.
@available(iOS 16.0, *)
struct MachineDraftTodo: AppEntity {
    static var typeDisplayRepresentation: TypeDisplayRepresentation = "To-do with a draft"
    static var defaultQuery = MachineDraftQuery()
    let id: String
    let title: String
    var displayRepresentation: DisplayRepresentation { DisplayRepresentation(title: "\(title)") }
}

@available(iOS 16.0, *)
struct MachineDraftQuery: EntityStringQuery {
    func entities(for identifiers: [String]) async throws -> [MachineDraftTodo] {
        try await MachineSiri.todos(drafts: true, ids: identifiers).map { MachineDraftTodo(id: $0.id, title: $0.title) }
    }
    func entities(matching string: String) async throws -> [MachineDraftTodo] {
        try await MachineSiri.todos(drafts: true, query: string).map { MachineDraftTodo(id: $0.id, title: $0.title) }
    }
    func suggestedEntities() async throws -> [MachineDraftTodo] {
        try await MachineSiri.todos(drafts: true).map { MachineDraftTodo(id: $0.id, title: $0.title) }
    }
}

// MARK: the shortcuts

@available(iOS 16.0, *)
struct MachineAddTodo: AppIntent {
    static var title: LocalizedStringResource = "Add a to-do"
    static var description = IntentDescription("Adds a to-do in your own words.")
    static var authenticationPolicy: IntentAuthenticationPolicy = .requiresAuthentication
    static var openAppWhenRun = false
    @Parameter(title: "To-do", requestValueDialog: "What needs doing?") var text: String

    func perform() async throws -> some IntentResult & ProvidesDialog {
        let answer = try await MachineSiri.ask("siri_add", ["text": text])
        return .result(dialog: MachineSiri.said(answer))
    }
}

@available(iOS 16.0, *)
struct MachineOpenWith: AppIntent {
    static var title: LocalizedStringResource = "What's open with someone"
    static var description = IntentDescription("Your open to-dos and promises with a person or company.")
    static var authenticationPolicy: IntentAuthenticationPolicy = .requiresAuthentication
    static var openAppWhenRun = false
    @Parameter(title: "Person or company", requestValueDialog: "Who is it about?") var name: String

    func perform() async throws -> some IntentResult & ProvidesDialog {
        let answer = try await MachineSiri.ask("siri_person", ["name": name])
        return .result(dialog: MachineSiri.said(answer))
    }
}

@available(iOS 16.0, *)
struct MachinePromises: AppIntent {
    static var title: LocalizedStringResource = "What did I promise"
    static var description = IntentDescription("The promises you haven't kept yet, soonest due first.")
    static var authenticationPolicy: IntentAuthenticationPolicy = .requiresAuthentication
    static var openAppWhenRun = false

    func perform() async throws -> some IntentResult & ProvidesDialog {
        let answer = try await MachineSiri.ask("siri_promises")
        return .result(dialog: MachineSiri.said(answer))
    }
}

@available(iOS 16.0, *)
struct MachineSnooze: AppIntent {
    static var title: LocalizedStringResource = "Snooze a to-do"
    static var description = IntentDescription("Snoozes a to-do until tomorrow.")
    static var authenticationPolicy: IntentAuthenticationPolicy = .requiresAuthentication
    static var openAppWhenRun = false
    @Parameter(title: "To-do", requestValueDialog: "Which to-do?") var todo: MachineTodo

    func perform() async throws -> some IntentResult & ProvidesDialog {
        let say = try await MachineSiri.decide(todo.id, "snooze")
        return .result(dialog: IntentDialog(stringLiteral: say.isEmpty ? "Snoozed." : say))
    }
}

@available(iOS 16.0, *)
struct MachineMarkDone: AppIntent {
    static var title: LocalizedStringResource = "Mark a to-do done"
    static var description = IntentDescription("Marks a to-do done.")
    static var authenticationPolicy: IntentAuthenticationPolicy = .requiresAuthentication
    static var openAppWhenRun = false
    @Parameter(title: "To-do", requestValueDialog: "Which to-do?") var todo: MachineTodo

    func perform() async throws -> some IntentResult & ProvidesDialog {
        try await MachineSiri.decide(todo.id, "done")
        return .result(dialog: "Marked it done.")
    }
}

@available(iOS 16.0, *)
struct MachineSendDraft: AppIntent {
    static var title: LocalizedStringResource = "Send a draft"
    static var description = IntentDescription("Reads a to-do's draft in full and sends it once you confirm. Undo stays in its chat for a few seconds.")
    static var authenticationPolicy: IntentAuthenticationPolicy = .requiresAuthentication
    static var openAppWhenRun = false
    @Parameter(title: "To-do", requestValueDialog: "Which to-do's draft?") var todo: MachineDraftTodo

    func perform() async throws -> some IntentResult & ProvidesDialog {
        var before = ""
        for _ in 0..<3 {  // a draft that changed is asked again, never sent unseen
            let draft = try await MachineSiri.ask("siri_draft", ["id": todo.id])
            guard draft["status"] as? String == "ready", let confirm = draft["confirm"] as? String
            else { return .result(dialog: MachineSiri.said(draft)) }
            let list = { (key: String) in (draft[key] as? [String] ?? []).joined(separator: ", ") }
            let to = list("to"), how = draft["how"] as? String ?? ""
            let card = MachineDraftCard(to: how.isEmpty ? to : to + " " + how, cc: list("cc"), bcc: list("bcc"),
                                        subject: draft["subject"] as? String ?? "", text: draft["text"] as? String ?? "",
                                        files: list("attachments"))
            try await requestConfirmation(result: .result(dialog: MachineSiri.said(draft, before: before)) { card },
                                          confirmationActionName: .send)
            let sent = try await MachineSiri.ask("siri_send", ["id": todo.id, "confirm": confirm])
            if sent["status"] as? String == "changed" {
                before = (sent["say"] as? String ?? "") + " "
                continue
            }
            return .result(dialog: MachineSiri.said(sent))
        }
        throw MachineSiri.Failure(words: "The draft keeps changing. Send it from The Machine.")
    }
}

/// The draft as Siri shows it before its confirmation: who (Cc, Bcc), the subject, the whole text and the attachments.
@available(iOS 16.0, *)
struct MachineDraftCard: View {
    let to: String
    let cc: String
    let bcc: String
    let subject: String
    let text: String
    let files: String

    var body: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text(to).font(.headline)
            if !cc.isEmpty { Text("Cc: " + cc).font(.subheadline).foregroundColor(.secondary) }
            if !bcc.isEmpty { Text("Bcc: " + bcc).font(.subheadline).foregroundColor(.secondary) }
            if !subject.isEmpty { Text(subject).font(.subheadline).foregroundColor(.secondary) }
            Text(text).font(.body)
            if !files.isEmpty { Label(files, systemImage: "paperclip").font(.subheadline).foregroundColor(.secondary) }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding()
    }
}

@available(iOS 16.0, *)
struct MachineShortcuts: AppShortcutsProvider {
    static var appShortcuts: [AppShortcut] {
        AppShortcut(intent: MachineAddTodo(), phrases: ["Add a to-do in \(.applicationName)", "New to-do in \(.applicationName)"],
                    shortTitle: "Add a to-do", systemImageName: "plus.circle")
        AppShortcut(intent: MachineOpenWith(), phrases: ["What's open with someone in \(.applicationName)", "Ask \(.applicationName) what's open with someone"],
                    shortTitle: "What's open with", systemImageName: "person.crop.circle")
        AppShortcut(intent: MachinePromises(), phrases: ["What did I promise in \(.applicationName)", "Ask \(.applicationName) what I promised"],
                    shortTitle: "What did I promise", systemImageName: "hand.raised")
        AppShortcut(intent: MachineSnooze(), phrases: ["Snooze a to-do in \(.applicationName)"],
                    shortTitle: "Snooze a to-do", systemImageName: "moon.zzz")
        AppShortcut(intent: MachineMarkDone(), phrases: ["Mark a to-do done in \(.applicationName)"],
                    shortTitle: "Mark done", systemImageName: "checkmark.circle")
        AppShortcut(intent: MachineSendDraft(), phrases: ["Send a draft in \(.applicationName)", "Send a draft with \(.applicationName)"],
                    shortTitle: "Send a draft", systemImageName: "paperplane")
    }
}
