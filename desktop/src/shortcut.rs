//! The keys for Screenshot to The Machine, anywhere on this computer: Ctrl+Shift+9 (Command on a Mac). On Windows, a Mac and X11 it is
//! simply there, unless another program has these keys. On Wayland no program may hear keys by itself: the desktop's portal
//! asks the person, so it is only asked when they turn it on in Settings. Where the desktop has no such thing, they bind
//! `--screenshot` to a key of their own, as `--toggle`.
use crate::Shared;
use tauri::{AppHandle, Manager};

/// Whether the desktop asks the person first.
#[cfg(target_os = "linux")]
fn asks() -> bool {
    std::env::var_os("WAYLAND_DISPLAY").is_some()
}
#[cfg(not(target_os = "linux"))]
fn asks() -> bool {
    false
}

pub fn on(app: &AppHandle) -> bool {
    app.state::<Shared>().saved.lock().unwrap().shot_keys.unwrap_or(!asks())
}

/// Before its first use, on the main thread.
pub fn ready(app: &AppHandle) {
    if !asks() {
        if let Err(error) = app.plugin(tauri_plugin_global_shortcut::Builder::new().build()) {
            eprintln!("no keys here: {error}");
        }
    }
}

/// As it was left. Keys another program has are its own: then the menu has it. Not on the main thread.
pub fn start(app: &AppHandle) {
    if on(app) {
        if let Err(error) = set(app, true) {
            eprintln!("no keys for a screenshot: {error}");
        }
    }
}

fn pressed(app: &AppHandle) {
    crate::later(app, |app| {
        if app.state::<Shared>().machine().is_some() {
            crate::chosen(app, "screenshot");
        }
    });
}

/// Not on the main thread: on Wayland it waits for the person's answer.
pub fn set(app: &AppHandle, on: bool) -> Result<(), String> {
    #[cfg(target_os = "linux")]
    if asks() {
        portal::off();
        return if on { portal::on(app).map_err(|error| { eprintln!("the desktop gave no keys: {error}"); "shortcut".into() }) } else { Ok(()) };
    }
    use tauri_plugin_global_shortcut::{GlobalShortcut, ShortcutState};
    const KEYS: &str = "CommandOrControl+Shift+9";
    let Some(keys) = app.try_state::<GlobalShortcut<tauri::Wry>>() else { return Err("shortcut".into()) };
    let there = keys.is_registered(KEYS);
    match on {
        true if !there => keys.on_shortcut(KEYS, |app, _, event| {
            if event.state() == ShortcutState::Pressed {
                pressed(app);
            }
        }),
        false if there => keys.unregister(KEYS),
        _ => Ok(()),
    }
    .map_err(|_| "shortcut".into())
}

/// The desktop's own: it shows the person the keys and asks, and keeps their answer.
#[cfg(target_os = "linux")]
mod portal {
    use std::{collections::HashMap, sync::{mpsc, Mutex}, time::Duration};
    use tauri::AppHandle;
    use zbus::blocking::{Connection, Proxy};
    use zbus::zvariant::{OwnedObjectPath, OwnedValue, Value};

    const BUS: &str = "org.freedesktop.portal.Desktop";
    const PATH: &str = "/org/freedesktop/portal/desktop";
    const KEYS: &str = "org.freedesktop.portal.GlobalShortcuts";
    /// How long a person may take.
    const WAIT: Duration = Duration::from_secs(180);
    type Answer = HashMap<String, OwnedValue>;

    /// Its connection: the keys are the app's as long as it is there.
    static HELD: Mutex<Option<Connection>> = Mutex::new(None);

    pub fn off() {
        if let Some(bus) = HELD.lock().unwrap().take() {
            let _ = bus.close();
        }
    }

    fn token() -> String {
        format!("machine{}", crate::machine::random())
    }

    /// One request of the portal's: what it is called with its token, and its answer once the person gave it.
    fn answered(bus: &Connection, token: &str, ask: impl FnOnce() -> zbus::Result<OwnedObjectPath>) -> Result<Answer, Box<dyn std::error::Error>> {
        let me = bus.unique_name().ok_or("no name")?.trim_start_matches(':').replace('.', "_");
        let request = Proxy::new(bus, BUS, format!("{PATH}/request/{me}/{token}"), "org.freedesktop.portal.Request")?;
        let mut answers = request.receive_signal("Response")?; // before it is asked
        ask()?;
        let (to, answer) = mpsc::channel();
        std::thread::spawn(move || {
            let _ = answers.next().map(|m| to.send(m));
        });
        let Ok(answer) = answer.recv_timeout(WAIT) else {
            request.call_method("Close", &())?;
            return Err("no answer".into());
        };
        let (code, found): (u32, Answer) = answer.body().deserialize()?;
        if code == 0 { Ok(found) } else { Err("not allowed".into()) }
    }

    pub fn on(app: &AppHandle) -> Result<(), Box<dyn std::error::Error>> {
        let bus = Connection::session()?;
        // Newer portals ask a program outside a sandbox for its name; older ones have no such thing
        if let Ok(registry) = Proxy::new(&bus, BUS, PATH, "org.freedesktop.host.portal.Registry") {
            let _ = registry.call::<_, _, ()>("Register", &("computer.themachine.desktop", HashMap::<&str, Value>::new()));
        }
        let keys = Proxy::new(&bus, BUS, PATH, KEYS)?;
        let (first, second) = (token(), token());
        let made = answered(&bus, &first, || keys.call("CreateSession", &(HashMap::from([("handle_token", Value::from(first.as_str())), ("session_handle_token", Value::from(first.as_str()))]),)))?;
        let session = OwnedObjectPath::try_from(made.get("session_handle").ok_or("no session")?.downcast_ref::<&str>()?)?;
        let mut pressed = keys.receive_signal("Activated")?;
        let shot = HashMap::from([("description", Value::from("Screenshot to The Machine")), ("preferred_trigger", Value::from("CTRL+SHIFT+9"))]);
        let bound = answered(&bus, &second, || keys.call("BindShortcuts", &(&session, vec![("screenshot", shot)], "", HashMap::from([("handle_token", Value::from(second.as_str()))]))))?;
        if bound.get("shortcuts").and_then(|s| s.downcast_ref::<zbus::zvariant::Array>().ok()).is_some_and(|s| s.is_empty()) {
            return Err("none".into()); // the person took it out
        }
        *HELD.lock().unwrap() = Some(bus);
        let app = app.clone();
        std::thread::spawn(move || {
            while let Some(message) = pressed.next() {
                let Ok((of, id, ..)) = message.body().deserialize::<(OwnedObjectPath, String, u64, Answer)>() else { continue };
                if of == session && id == "screenshot" {
                    super::pressed(&app);
                }
            }
        });
        Ok(())
    }
}
