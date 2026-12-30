import UIKit
import Capacitor
import UserNotifications
import BackgroundTasks

@UIApplicationMain
class AppDelegate: UIResponder, UIApplicationDelegate {

    var window: UIWindow?

    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        MachineActions.shared.install()  // a notification's button can start the app in the background
        MachineActions.shared.registerRefresh()
        MachineNotice.register()
        return true
    }

    // A clear push (content-available, no text): the to-do no longer waits, its notification goes. iOS may hold these
    // back, so opening the app also takes stale ones away (MachineNotice.sweep).
    func application(_ application: UIApplication, didReceiveRemoteNotification userInfo: [AnyHashable: Any],
                     fetchCompletionHandler completionHandler: @escaping (UIBackgroundFetchResult) -> Void) {
        guard userInfo["kind"] as? String == "clear", let tag = userInfo["tag"] as? String, MachineNotice.validTag(tag) else {
            return completionHandler(.noData)
        }
        // Awake, so what still waits goes too (a press that found no Machine)
        MachineNotice.clear(tag) { MachineActions.shared.flush { completionHandler(.newData) } }
    }

    // Push: the token goes to @capacitor/push-notifications (www/app.js hands it on to MachineShellPlugin)
    func application(_ application: UIApplication, didRegisterForRemoteNotificationsWithDeviceToken deviceToken: Data) {
        NotificationCenter.default.post(name: .capacitorDidRegisterForRemoteNotifications, object: deviceToken)
    }

    func application(_ application: UIApplication, didFailToRegisterForRemoteNotificationsWithError error: Error) {
        NotificationCenter.default.post(name: .capacitorDidFailToRegisterForRemoteNotifications, object: error)
    }

    func application(_ application: UIApplication,
                     configurationForConnecting connectingSceneSession: UISceneSession,
                     options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        let config = UISceneConfiguration(name: "Default Configuration",
                                          sessionRole: connectingSceneSession.role)
        config.delegateClass = SceneDelegate.self
        return config
    }
}

/// A notification's Do it, Snooze and Mark done (MachineNotice.register): the dashboard's own decision, sent after
/// the phone unlocks, without opening the app. The press is kept until the Machine has it. Every other tap goes on to Capacitor's own delegate, as before.
final class MachineActions: NSObject, UNUserNotificationCenterDelegate {
    static let shared = MachineActions()
    private weak var inner: UNUserNotificationCenterDelegate?

    /// In front of whatever delegate is there (Capacitor sets its own when its page starts: installed again then).
    func install() {
        let center = UNUserNotificationCenter.current()
        guard center.delegate !== self else { return }
        inner = center.delegate
        center.delegate = self
    }

    func userNotificationCenter(_ center: UNUserNotificationCenter, willPresent notification: UNNotification,
                                withCompletionHandler completionHandler: @escaping (UNNotificationPresentationOptions) -> Void) {
        if inner?.userNotificationCenter?(center, willPresent: notification, withCompletionHandler: completionHandler) == nil {
            completionHandler([.banner, .list, .sound])
        }
    }

    func userNotificationCenter(_ center: UNUserNotificationCenter, didReceive response: UNNotificationResponse,
                                withCompletionHandler completionHandler: @escaping () -> Void) {
        let action = response.actionIdentifier, content = response.notification.request.content
        guard MachineNotice.buttons[action] != nil, let tag = content.userInfo["tag"] as? String, MachineNotice.validTag(tag) else {
            // One the app showed itself (show, below): Capacitor tells the page only about a push's tap
            if action == UNNotificationDefaultActionIdentifier, !(response.notification.request.trigger is UNPushNotificationTrigger),
               let tag = content.userInfo["tag"] as? String { MachineShellPlugin.tapped(tag) }
            if inner?.userNotificationCenter?(center, didReceive: response, withCompletionHandler: completionHandler) == nil { completionHandler() }
            return
        }
        let events = content.userInfo["events"] as? [String: String] ?? [:]
        let press = Press(tag: tag, action: action, key: "notify-" + UUID().uuidString.lowercased(), at: Date(),
                          machine: MachineNotice.saved()?.machine ?? "", title: content.title, events: events)
        PressBox.shared()?.keep(press)  // before the first try: a press is never lost
        inBackground(completionHandler) { finish in self.send(press, until: Date().addingTimeInterval(MachineActions.atOnce), finish) }
    }

    // MARK: a press reaches the Machine (Shared/PressBox.swift)

    static let atOnce: TimeInterval = 18  // iOS gives about 30 s after a press, and one try can take 8
    static let refresh = "computer.themachine.app.presses"
    private var sending = Set<String>()  // keys under way, on the main thread

    /// The presses that wait, once each: the app opens, a push wakes it, iOS lets it refresh, or the sign-in is back.
    func flush(_ done: @escaping () -> Void = {}) {
        DispatchQueue.main.async {
            guard let presses = PressBox.shared()?.all(), !presses.isEmpty else { return done() }
            let group = DispatchGroup()
            for press in presses {
                group.enter()
                self.send(press, until: Date()) { group.leave() }
            }
            group.notify(queue: .main, execute: done)
        }
    }

    /// Tries until then, with the same key each time. Without an answer it stays on the phone for the next wake, and only
    /// a press that means nothing any more (Press.over) is given up: then the owner hears it didn't reach the Machine.
    private func send(_ press: Press, until: Date, _ finish: @escaping () -> Void) {
        DispatchQueue.main.async {
            guard !self.sending.contains(press.key) else { return finish() }
            if let box = PressBox.shared(), let now = box.waiting(press.tag), now.key != press.key { return finish() }  // a newer press took its place
            let box = PressBox.shared(), signedIn = MachineNotice.saved()?.machine
            if let on = signedIn, !press.machine.isEmpty, on != press.machine { box?.drop(press); return finish() }  // another Machine now
            if press.over() {
                box?.drop(press)
                return self.show(press.tag, press.title, press.events["failed"], stays: true, finish)
            }
            guard signedIn != nil else { return self.waits(press, finish) }
            self.sending.insert(press.key)
            MachineNotice.decide(press.tag, press.action, key: press.key, until: press.until()) { answer, _ in
                DispatchQueue.main.async {
                    self.sending.remove(press.key)
                    switch answer {
                    case .took:
                        box?.drop(press)
                        self.took(press, finish)
                    case .no(let why):
                        box?.drop(press)
                        self.show(press.tag, press.title, why.isEmpty ? press.events["failed"] : why, stays: true, finish)
                    case .none:
                        guard Date().addingTimeInterval(2) < until else { return self.waits(press, finish) }
                        DispatchQueue.main.asyncAfter(deadline: .now() + 2) { self.send(press, until: until, finish) }
                    }
                }
            }
        }
    }

    private func took(_ press: Press, _ finish: @escaping () -> Void) {
        if press.told, UIApplication.shared.applicationState == .active { return MachineNotice.clear(press.tag, done: finish) }  // the dashboard shows it
        if press.action != "prepare" { return show(press.tag, press.title, press.events[press.action], stays: false, finish) }
        // Prepare: "Preparing: <title>" stays until the Ready notification for the same to-do replaces it
        MachineNotice.fetch(press.tag) { n in self.show(press.tag, n?.title ?? press.title, press.events[press.action], stays: true, finish) }
    }

    /// Not through yet: it stays on the phone, the owner hears that once, and iOS is asked for a moment to try again.
    private func waits(_ press: Press, _ finish: @escaping () -> Void) {
        guard let box = PressBox.shared(), box.waiting(press.tag)?.key == press.key else {  // it couldn't be kept: then it is lost, and said
            return show(press.tag, press.title, press.events["failed"], stays: true, finish)
        }
        askRefresh()
        guard !press.told else { return finish() }
        var told = press
        told.told = true
        box.keep(told)
        show(press.tag, press.title, press.events["waiting"], stays: true, finish)  // a Machine from before this has no such line
    }

    private func askRefresh() {
        let ask = BGAppRefreshTaskRequest(identifier: MachineActions.refresh)
        ask.earliestBeginDate = Date().addingTimeInterval(5 * 60)
        try? BGTaskScheduler.shared.submit(ask)  // refused where background refresh is off: then the next time the app wakes
    }

    /// Before the app has finished launching, as iOS wants it.
    func registerRefresh() {
        BGTaskScheduler.shared.register(forTaskWithIdentifier: MachineActions.refresh, using: .main) { task in
            var over = false
            let end = { (ok: Bool) in
                guard !over else { return }
                over = true
                task.setTaskCompleted(success: ok)
            }
            task.expirationHandler = { DispatchQueue.main.async { end(false) } }
            self.flush { end(true) }  // one still waiting asked for the next moment itself (waits)
        }
    }

    private func inBackground(_ completionHandler: @escaping () -> Void, _ work: (@escaping () -> Void) -> Void) {
        let app = UIApplication.shared
        var task = UIBackgroundTaskIdentifier.invalid, finished = false
        let finish = {
            DispatchQueue.main.async {
                guard !finished else { return }
                finished = true
                completionHandler()
                if task != .invalid { app.endBackgroundTask(task) }
            }
        }
        task = app.beginBackgroundTask { finish() }
        work(finish)
    }

    /// What happened ("Snoozed it"), quietly in the list under the to-do's title; done or snoozed, it then goes.
    private func show(_ tag: String, _ title: String, _ line: String?, stays: Bool, _ finish: @escaping () -> Void) {
        guard let line = line, !line.isEmpty else { return stays ? finish() : MachineNotice.clear(tag, done: finish) }
        let content = UNMutableNotificationContent()
        content.title = title
        content.body = line
        content.userInfo = ["tag": tag]
        content.interruptionLevel = .passive
        let center = UNUserNotificationCenter.current()
        center.add(UNNotificationRequest(identifier: tag, content: content, trigger: nil)) { _ in
            guard !stays else { return finish() }
            DispatchQueue.main.asyncAfter(deadline: .now() + 4) { MachineNotice.clear(tag, done: finish) }
        }
    }
}
