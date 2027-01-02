//! The Machine on the desktop: a prototype (README.md). Parts that only meet here: the robot's windows (windows.rs,
//! place.rs), the dashboard's (dash.rs), the pages (ui/) and the person's Machine (machine.rs, signin.rs).
#![cfg_attr(all(not(debug_assertions), windows), windows_subsystem = "windows")]
#[cfg(all(feature = "store", any(feature = "updates", not(target_os = "macos"))))]
compile_error!("the Mac App Store's build is a Mac's, without updates: --no-default-features --features store");

/// A sandbox build says what it does and when (UTC, as CI's own lines), on its error output: smoke/ keeps that as its log.
/// Never in a build for people.
#[cfg(feature = "sandbox")]
macro_rules! trace {
    ($($t:tt)*) => { $crate::traced(format_args!($($t)*)) };
}
#[cfg(not(feature = "sandbox"))]
macro_rules! trace {
    ($($t:tt)*) => { if false { let _ = format!($($t)*); } };
}

#[cfg(feature = "sandbox")]
fn traced(what: std::fmt::Arguments) {
    let now = std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).unwrap_or_default();
    let (s, ms) = (now.as_secs() % 86_400, now.subsec_millis());
    eprintln!("{:02}:{:02}:{:02}.{ms:03} {what}", s / 3600, s / 60 % 60, s % 60);
}

mod address;
mod card;
mod chatgpt;
mod dash;
#[cfg(windows)]
mod elevated;
mod exit;
mod files;
mod front;
mod given;
mod hangs;
mod here;
mod imessage;
#[cfg(not(target_os = "macos"))]
mod keys;
mod link;
#[cfg(target_os = "linux")]
mod linux_app;
mod login;
mod machine;
#[cfg(target_os = "macos")]
mod mac;
#[cfg(target_os = "macos")]
mod mac_app;
mod notify;
#[cfg(feature = "store")]
mod one;
#[cfg(feature = "store")]
use tauri_plugin_single_instance as _; // the other builds' (one.rs)
mod place;
mod quit;
mod record;
mod saved;
mod seen;
mod settings;
mod shortcut;
mod signin;
mod snip;
mod speak;
mod there;
mod touched;
mod updates;
mod vault;
mod vault_write;
#[cfg(windows)]
mod warm;
mod webapp;
mod why;
mod windows;
#[cfg(windows)]
mod windows_app;

use machine::{Machine, Waiting};
use saved::Saved;
use given::Given;
use serde::Serialize;
use serde_json::Value;
use std::path::PathBuf;
use std::sync::atomic::{AtomicBool, AtomicU64, Ordering};
use std::sync::Mutex;
use std::time::Duration;
use tauri::{AppHandle, Emitter, Manager, RunEvent, State, WindowEvent};
use tauri_plugin_deep_link::DeepLinkExt;
use tauri_plugin_opener::OpenerExt;

/// How often it looks at the dashboard's list. Also when the box opens, and when the installed app is left.
const LOOK: Duration = Duration::from_secs(30);
/// How soon it looks again while the Machine doesn't answer: the box's line goes as soon as it does.
const AGAIN: Duration = Duration::from_secs(5);

/// What the robot's page holds of the Machine's status, and what it has yet to take.
#[derive(Default)]
struct Held {
    machine: String,
    token: Option<String>,
    fleet: Option<Value>, // the stamp of what it holds of the Fleet
    news: Vec<News>,
}

/// An answer of the Machine's, for the robot's page.
#[derive(Serialize)]
struct News {
    machine: String,
    status: Value,
    fleet: Option<Value>,
}

/// What the robot's page makes the list from; of what was just added it also says where that is.
#[derive(Serialize)]
struct Taken {
    news: Vec<News>,
    added: Vec<String>,
}

pub struct Shared {
    /// The sign-in to ChatGPT or Google its listener waits for (chatgpt.rs).
    chatgpt: Mutex<Option<chatgpt::Going>>,
    saved: Mutex<Saved>,
    file: PathBuf,
    waiting: Mutex<Waiting>,
    held: Mutex<Held>,
    looking: Mutex<()>,
    /// The thread that looks, to wake it.
    looker: Mutex<Option<std::thread::Thread>>,
    /// Why the Machine didn't answer the last time, a code of machine.rs.
    problem: Mutex<Option<String>>,
    /// How many looks in a row got no answer (machine::quiet).
    missed: AtomicU64,
    /// A Machine on this computer was asked for a new session since it last answered (here_again).
    renewed: AtomicBool,
    /// What is in For you, and whether some of it is new since the person last looked (seen.rs).
    now: Mutex<seen::Seen>,
    /// The Machine whose dashboard has a page for one to-do, once that is known, and the one that is open (card.rs).
    compact: Mutex<Option<String>>,
    card: Mutex<card::Card>,
    /// The dashboard's window, and what is under way to Downloads (files.rs).
    dash: Mutex<dash::Dash>,
    downloads: Mutex<Vec<(String, PathBuf)>>,
    /// The box opened over a window of the app's own, or closes to one: the program that was in front before isn't next.
    over_dash: AtomicBool,
    /// What the robot says, and will (speak.rs); how tall its bubble is.
    speaking: Mutex<speak::Speaking>,
    tall: Mutex<f64>,
    /// A browser that may be on this computer has notifications on, so nothing is said here until the person says which
    /// it is: the Machine's number of those, or 0 (speak.rs).
    browser: AtomicU64,
    /// There is another device to ask something to be shown here from (there.rs).
    several: AtomicBool,
    /// The to-do the box opens on.
    pub wanted: Mutex<Option<String>>,
    /// That to-do's hand was raised: the box opens on Chat about it (card.rs).
    pub hand: Mutex<Option<String>>,
    given: Mutex<Option<Given>>,
    /// What was added in the box since it opened.
    pub added: Mutex<Vec<String>>,
    dot: AtomicBool,
    /// A screenshot can be taken here (snip.rs), and one is being taken.
    snip: AtomicBool,
    pub picking: AtomicBool,
    pending: Mutex<Option<signin::Pending>>,
    /// The Machine, and whether no other one answers at its host (machine.rs), once that is known.
    alone: Mutex<Option<(String, bool)>>,
    /// The box's page height, and whether it is open; how many times it opened.
    height: Mutex<f64>,
    open: AtomicBool,
    opened: AtomicU64,
    /// The box opens on its menu.
    menu: AtomicBool,
    /// The Machine's app is in front (front.rs), or something is full screen (Windows): no robot.
    away: AtomicBool,
    full: AtomicBool,
    /// Something is written in the box: its page stays loaded.
    draft: AtomicBool,
    /// The robot only looks over the bottom edge of the screen; the box opens on saying so.
    hidden: AtomicBool,
    notice: AtomicBool,
    grab: Mutex<Option<windows::Grab>>,
    /// The monitors, as they last were (Windows).
    #[cfg(windows)]
    screens: Mutex<String>,
    layer: bool,
}

impl Shared {
    fn machine(&self) -> Option<Machine> {
        let saved = self.saved.lock().unwrap();
        Some(Machine { url: saved.machine.clone()?, cookie: saved.cookie.clone() })
    }

    /// Its address, and whether no other Machine answers at its host.
    fn signed_in(&self) -> Option<(String, bool)> {
        let url = self.saved.lock().unwrap().machine.clone()?;
        let alone = self.alone.lock().unwrap().as_ref().is_some_and(|(of, alone)| *of == url && *alone);
        Some((url, alone))
    }

    /// This robot as a device, for the Machine (there.rs): of its own id.
    fn device(&self) -> String {
        self.saved.lock().unwrap().desk.chars().take(24).collect()
    }

    fn save(&self) {
        static ONE: Mutex<()> = Mutex::new(()); // the last one written is the newest
        let _one = ONE.lock().unwrap();
        let saved = self.saved.lock().unwrap().clone();
        if let Err(error) = saved.write(&self.file) {
            eprintln!("could not save: {error}");
        }
    }

    #[cfg(any(windows, target_os = "macos"))]
    fn count(&self) -> usize {
        self.waiting.lock().unwrap().count
    }

    fn look_soon(&self) {
        let looker = self.looker.lock().unwrap().clone();
        if let Some(looker) = looker {
            looker.unpark();
        }
    }
}

/// Runs this on the main thread, once whatever asks for it there has returned. On Windows a window that is made, shown or
/// focused inside a page's call, or inside a second start's message, can wait for itself.
#[track_caller]
fn later(app: &AppHandle, work: impl FnOnce(&AppHandle) + Send + 'static) {
    let (app, from) = (app.clone(), std::panic::Location::caller());
    std::thread::spawn(move || {
        let here = app.clone();
        app.run_on_main_thread(move || {
            hangs::starts(from);
            work(&here);
            hangs::ends();
        })
    });
}

/// Runs a request to the Machine off the main thread.
async fn away<T: Send + 'static>(work: impl FnOnce() -> Result<T, String> + Send + 'static) -> Result<T, String> {
    tauri::async_runtime::spawn_blocking(work).await.map_err(|_| "failed".to_string())?
}

async fn with_machine<T: Send + 'static>(app: &AppHandle, work: impl FnOnce(Machine) -> Result<T, String> + Send + 'static) -> Result<T, String> {
    let machine = app.state::<Shared>().machine().ok_or("notowner")?;
    let done = away(move || work(machine)).await;
    let shared = app.state::<Shared>();
    if done.is_ok() && shared.problem.lock().unwrap().is_some() {
        shared.look_soon(); // it answers again: the box's line goes once its status says so
    }
    done
}

fn look(app: &AppHandle) -> Result<(), String> {
    let shared = app.state::<Shared>();
    let Some(machine) = shared.machine() else { return Ok(()) };
    let since = std::time::Instant::now();
    trace!("look: asks the Machine");
    let found = ask_status(app, &shared, &machine);
    let (machine, found) = match found {
        Err(error) if error == "notowner" && here::is(&machine.url) => here_again(app, &shared, machine, error),
        found => (machine, found),
    };
    if found.is_ok() {
        shared.renewed.store(false, Ordering::Relaxed);
    }
    trace!("look: answered after {} ms, {}", since.elapsed().as_millis(), found.as_ref().err().map_or("ok", |e| e.as_str()));
    if shared.machine().is_none_or(|m| m.url != machine.url) {
        return Ok(()); // signed out meanwhile
    }
    let missed = if found.is_ok() { 0 } else { shared.missed.load(Ordering::Relaxed) + 1 };
    shared.missed.store(missed, Ordering::Relaxed);
    if machine::soon(found.as_ref().err().map(String::as_str), missed) {
        let app = app.clone(); // whoever looked: the looker may be waiting its usual time
        std::thread::spawn(move || {
            std::thread::sleep(AGAIN);
            app.state::<Shared>().look_soon();
        });
    }
    if found.as_ref().is_err_and(|e| machine::quiet(e, missed)) && shared.problem.lock().unwrap().is_none() {
        return Ok(()); // asked again soon (AGAIN); what the box shows stays
    }
    let problem = found.as_ref().err().cloned();
    let was = std::mem::replace(&mut *shared.problem.lock().unwrap(), problem.clone());
    match &found {
        Ok((notices, meeting)) => {
            let _ = app.emit_to("robot", "news", ());
            speak::came(app, &machine, notices, meeting);
        }
        Err(_) => { // not reachable or signed out: nothing is known to wait, so no dot
            set_dot(app, false);
            listed(app, Waiting::default());
        }
    }
    if found.is_ok() {
        dash::answered(app, was.is_some());
    }
    if was != problem {
        let _ = app.emit_to("box", "listed", ());
    }
    if found.is_ok() && !shared.alone.lock().unwrap().as_ref().is_some_and(|(url, _)| *url == machine.url) {
        if let Some(alone) = machine.alone() {
            *shared.alone.lock().unwrap() = Some((machine.url, alone));
        }
    }
    found.map(|_| ())
}

/// One at a time: each answer is what changed since the one before. The robot's page puts them together (ui/list.js).
/// Gives what waits for the robot to say, and the meeting that starts soon.
fn ask_status(app: &AppHandle, shared: &Shared, machine: &Machine) -> Result<(Value, Value), String> {
    let _one = shared.looking.lock().unwrap();
    let (since, fleet_held) = {
        let mut held = shared.held.lock().unwrap();
        if held.machine != machine.url {
            *held = Held { machine: machine.url.clone(), ..Held::default() };
        }
        (held.token.clone(), held.fleet.clone())
    };
    let (desk, none) = {
        let saved = shared.saved.lock().unwrap();
        (saved.desk.clone(), saved.none)
    };
    let (up, hand) = (speak::up(app), !shared.saved.lock().unwrap().no_robot);
    let there = hand && speak::there(shared);
    let mut status = match machine.status(since.as_deref(), &desk, up, &speak::got(shared), none, hand, there) {
        Ok(status) => status,
        Err(error) => {
            if error == "notowner" {
                record::permission(app, machine, &mut Value::Null);
            }
            return Err(error);
        }
    };
    if !record::permission(app, machine, &mut status) {
        return Ok((Value::Null, Value::Null)); // the sign-in changed while it asked
    }
    let said = (status["notices"].take(), status["meeting"].take()); // not part of the status
    shared.several.store(status["show_there"].as_u64().is_some_and(|n| n > 1), Ordering::Relaxed);
    let browser = status["browser"].take();
    let can_record = record::can(&shared.saved.lock().unwrap());
    if let Some(call) = record::came(&status["call"].take(), &machine.url, can_record) { // a meeting going on now, offered once (record.rs)
        speak::offer(app, call);
    }
    if up && !said.0.is_null() { // it is only told when it may speak, which it may not with the dashboard in front
        speak::unsure(app, browser.as_u64().unwrap_or(0));
    }
    // The Fleet's items, when its part says they changed (a change list without that part: they didn't)
    let part = &status["fleet"];
    let due = (part["on"] == true && fleet_held.as_ref() != Some(&part["stamp"])).then(|| part["stamp"].clone());
    let fleet = due.as_ref().and_then(|_| machine.fleet().ok());
    let mut held = shared.held.lock().unwrap();
    if held.machine != machine.url {
        return Ok((Value::Null, Value::Null)); // signed out meanwhile
    }
    // One that didn't answer is asked for again, with the whole status
    held.token = if due.is_some() && fleet.is_none() { None } else { status["_token"].as_str().map(String::from) };
    if fleet.is_some() {
        held.fleet = due;
    }
    if status["_since"].is_null() {
        held.news.clear();
    }
    held.news.push(News { machine: machine.url.clone(), status, fleet });
    Ok(said)
}

fn listed(app: &AppHandle, waiting: Waiting) {
    let shared = app.state::<Shared>();
    if std::mem::replace(&mut *shared.waiting.lock().unwrap(), waiting.clone()) == waiting {
        return;
    }
    trace!("listed: {} to-dos, known {}", waiting.todos.len(), waiting.known);
    let _ = app.emit_to("box", "listed", ());
    follow_tray(app);
    badge(app);
}

/// How many wait, on the Dock's icon or the taskbar's.
pub fn badge(app: &AppHandle) {
    #[cfg(any(windows, target_os = "macos"))]
    let count = app.state::<Shared>().count();
    #[cfg(target_os = "macos")]
    if let Some(robot) = app.get_webview_window("robot") {
        let count = count as i64;
        let _ = robot.set_badge_count((count > 0).then_some(count));
    }
    #[cfg(windows)]
    windows_app::badge(app, count);
    #[cfg(target_os = "linux")]
    let _ = app;
}

/// The dot: something is new. While the box or the Machine's app is open the person sees it, so it isn't.
fn news(app: &AppHandle, now: seen::Seen) {
    let shared = app.state::<Shared>();
    let looking = windows::box_open(app) || shared.away.load(Ordering::Relaxed);
    let dot = {
        let mut saved = shared.saved.lock().unwrap();
        match &mut saved.seen {
            Some(seen) if !looking => seen::news(seen, &now),
            _ => false,
        }
    };
    *shared.now.lock().unwrap() = now;
    if dot {
        set_dot(app, true);
    } else if looking || shared.saved.lock().unwrap().seen.is_none() {
        looked(app);
    } else {
        set_dot(app, false); // what was new is gone, or done on another device
    }
}

/// The person looks, in the box or the dashboard: nothing is new then.
pub fn looked(app: &AppHandle) {
    let shared = app.state::<Shared>();
    let now = shared.now.lock().unwrap().clone();
    let known = shared.waiting.lock().unwrap().known;
    let was = known.then(|| std::mem::replace(&mut shared.saved.lock().unwrap().seen, Some(now.clone())));
    if was.is_some_and(|was| was != Some(now)) {
        shared.save();
    }
    set_dot(app, false);
}

fn set_dot(app: &AppHandle, dot: bool) {
    if app.state::<Shared>().dot.swap(dot, Ordering::Relaxed) != dot {
        let _ = app.emit_to("robot", "dot", dot);
        follow_tray(app);
    }
}

/// What the Machine answered since the robot's page last took it.
#[tauri::command]
fn robot_take(shared: State<Shared>) -> Taken {
    let news = std::mem::take(&mut shared.held.lock().unwrap().news);
    trace!("robot takes {} answers", news.len());
    let added = shared.added.lock().unwrap().clone();
    Taken { news, added }
}

/// The dashboard's For you, as the robot's page made it. None: it needs the whole status.
#[tauri::command]
fn robot_list(app: AppHandle, machine: String, todos: Option<Vec<machine::Todo>>, marks: Vec<seen::Mark>, name: String, hour12: bool, added: Vec<machine::Added>) {
    let shared = app.state::<Shared>();
    trace!("robot list: {:?} to-dos, problem {:?}", todos.as_ref().map(Vec::len), shared.problem.lock().unwrap());
    if shared.machine().is_none_or(|m| m.url != machine) || shared.problem.lock().unwrap().is_some() {
        return;
    }
    let Some(todos) = todos else {
        *shared.held.lock().unwrap() = Held::default();
        return shared.look_soon();
    };
    later(&app, move |app| {
        let here = app.state::<Shared>().added.lock().unwrap().clone();
        let added = added.into_iter().filter(|a| here.contains(&a.id)).collect();
        listed(app, Waiting { hour12, ..Waiting::of(todos, marks.len(), &name, added) });
        speak::follow(app, &marks);
        news(app, seen::now(&machine, &marks));
    });
}

/// Without a robot: the system tells it (notify.rs), in its page's words.
#[tauri::command]
fn robot_notify(app: AppHandle, id: String, title: String, line: String, buttons: Option<Vec<String>>) {
    let offer = id.strip_prefix(record::OFFER).and_then(|e| e.parse::<i64>().ok())
        .and_then(|event| record::offered(&app.state::<Shared>().saved.lock().unwrap(), event));
    if let (Some(_), Some([yes, no])) = (offer, buttons.as_deref()) {
        notify::show_asking(&id, &title, &line, &[("record".into(), yes.clone()), ("dismiss".into(), no.clone())]);
    } else if let (record::RECORDING, Some([stop]), true) = (id.as_str(), buttons.as_deref(), record::state(&app).on) {
        notify::show_asking(&id, &title, &line, &[("stop".into(), stop.clone())]); // started from a notification: Stop stays at hand
    } else if id == notify::ASKS {
        notify::show(&id, &title, &line);
    } else if todo_id(&id).is_ok() {
        notify::show(&id, &title, &line);
        speak::notified(&app, &id);
    }
}

// The robot

#[derive(Serialize)]
struct RobotState {
    dot: bool,
    hidden: bool,
    hand: bool,
}

#[tauri::command]
fn robot_state(shared: State<Shared>) -> RobotState {
    RobotState { dot: shared.dot.load(Ordering::Relaxed), hidden: shared.hidden.load(Ordering::Relaxed), hand: speak::raised(&shared).is_some() }
}

#[tauri::command]
fn robot_grab(app: AppHandle, x: f64, y: f64) -> bool {
    windows::grab(&app, x, y);
    app.state::<Shared>().layer
}

#[tauri::command]
fn robot_drag(app: AppHandle) {
    windows::drag(&app);
}

#[tauri::command]
fn robot_drop(app: AppHandle) {
    windows::dropped(&app);
    app.state::<Shared>().save();
}

#[tauri::command]
fn robot_given(app: AppHandle, given: Given) -> Result<(), String> {
    take_given(&app, "robot", given.within().ok_or("size")?);
    #[cfg(target_os = "macos")]
    mac::dropped(&app);
    Ok(())
}

/// On the robot, the box opens with it; a hidden robot comes back.
pub fn take_given(app: &AppHandle, at: &str, given: Given) {
    let shared = app.state::<Shared>();
    *shared.given.lock().unwrap() = Some(given);
    if at == "box" {
        let _ = app.emit_to("box", "given", ());
        return;
    }
    later(app, |app| {
        if app.state::<Shared>().hidden.load(Ordering::Relaxed) {
            show(app);
        }
        open(app);
    });
}

#[tauri::command]
fn box_given(shared: State<Shared>) -> Option<Given> {
    shared.given.lock().unwrap().take()
}

#[tauri::command]
fn robot_click(app: AppHandle) {
    trace!("robot click");
    // Its hand is up: a press on it is its Show me
    if let Some(todo) = speak::raised(&app.state::<Shared>()) {
        tauri::async_runtime::spawn(async move {
            match bubble_open(app.clone(), todo).await {
                Ok(()) => later(&app, speak::done),
                Err(_) => later(&app, show_or_toggle),
            }
        });
        return;
    }
    later(&app, show_or_toggle);
}

/// A hidden robot comes back; otherwise the box opens or closes.
fn show_or_toggle(app: &AppHandle) {
    trace!("robot click on the main thread: hidden {}, box open {}", app.state::<Shared>().hidden.load(Ordering::Relaxed), windows::box_open(app));
    if app.state::<Shared>().hidden.load(Ordering::Relaxed) {
        windows::close_box(app);
        show(app);
    } else {
        toggle(app);
    }
}

fn show(app: &AppHandle) {
    app.state::<Shared>().away.store(false, Ordering::Relaxed);
    set_hidden(app, false);
    windows::show_robot(app);
}

/// It looks over the bottom edge of the screen. The first time the box says so.
fn hide(app: &AppHandle) {
    windows::close_box(app);
    set_hidden(app, true);
    let shared = app.state::<Shared>();
    if !std::mem::replace(&mut shared.saved.lock().unwrap().hide_told, true) {
        shared.save();
        shared.notice.store(true, Ordering::Relaxed);
        open(app);
    }
}

fn set_hidden(app: &AppHandle, hidden: bool) {
    app.state::<Shared>().hidden.store(hidden, Ordering::Relaxed);
    if hidden {
        speak::hush(app, true);
    }
    app.state::<Shared>().look_soon(); // whether it speaks
    windows::place(app);
    let _ = app.emit_to("robot", "hidden", hidden);
    follow_tray(app);
}

/// A right click: the box, with its menu open. (Tauri's own menu waits in a loop of its own on Linux, and forever when
/// the compositor closes it.)
#[tauri::command]
fn robot_menu(app: AppHandle) {
    later(&app, |app| {
        app.state::<Shared>().menu.store(true, Ordering::Relaxed);
        if windows::box_open(app) {
            let _ = app.emit_to("box", "opened", ());
        } else {
            toggle(app);
        }
    });
}

#[tauri::command]
fn menu_item(app: AppHandle, id: String) {
    later(&app, move |app| {
        if id != "settings" { // which closes it itself, to its own window
            windows::close_box(app);
        }
        chosen(app, &id);
    });
}

fn chosen(app: &AppHandle, id: &str) {
    match id {
        "dashboard" => {
            if let Err(error) = open_path(app, "") {
                open(app);
                let _ = app.emit_to("box", "failed", error);
            }
        }
        "hide" => hide(app),
        "show" => show(app),
        "settings" => settings::open(app),
        "screenshot" if !app.state::<Shared>().picking.load(Ordering::Relaxed) => {
            tauri::async_runtime::spawn(screenshot_todo(app.clone()));
        }
        "signout" => {
            let shared = app.state::<Shared>();
            shared.saved.lock().unwrap().set_machine(None);
            #[cfg(any(windows, target_os = "macos"))]
            record::permission_changed(app, true);
            shared.save();
            exit::again();
            *shared.held.lock().unwrap() = Held::default();
            *shared.problem.lock().unwrap() = None;
            shared.now.lock().unwrap().clear();
            *shared.compact.lock().unwrap() = None;
            card::forget(app);
            *shared.given.lock().unwrap() = None;
            speak::hush(app, true);
            set_dot(app, false);
            listed(app, Waiting::default());
            dash::forget(app);
            let _ = app.emit_to("settings", "settings", ());
            notify::follow(app);
            says_so(app);
        }
        "quit" => quit::quit(app),
        _ => {}
    }
}

fn toggle(app: &AppHandle) {
    if windows::box_open(app) {
        windows::close_box(app);
    } else if dash::here() && app.state::<Shared>().saved.lock().unwrap().no_robot {
        dash::show(app, "");
    } else {
        open(app);
    }
}

fn open(app: &AppHandle) {
    if let Err(error) = windows::open_box(app) {
        eprintln!("could not open the box: {error}");
    }
}

// The box

#[derive(Serialize)]
struct BoxState {
    machine: Option<String>,
    /// It runs on this same computer (here.rs), so its menu names it without an address.
    here: bool,
    problem: Option<String>,
    waiting: Waiting,
    menu: bool,
    settings: bool,
    /// A newer version waits, or is out for the package manager: its menu says "Update ready…" for Settings, as the tray does.
    update: bool,
    hidden: bool,
    notice: bool,
    snip: bool,
    open: bool,
    speaks: speak::Speak,
    wanted: Option<String>,
    /// It opens on Chat about that one: it stays when the to-do is done.
    hand: bool,
    /// The Machine's browser is going out through this computer (exit.rs).
    exit: bool,
}

#[tauri::command]
fn box_state(shared: State<Shared>) -> BoxState {
    let problem = shared.problem.lock().unwrap().clone();
    let waiting = shared.waiting.lock().unwrap().clone();
    let speaks = shared.saved.lock().unwrap().speak;
    let wanted = shared.wanted.lock().unwrap().clone();
    let hand = wanted.is_some() && *shared.hand.lock().unwrap() == wanted;
    trace!("box state: machine {}, problem {problem:?}, {} to-dos", shared.machine().is_some(), waiting.todos.len());
    let machine = shared.machine().map(|m| m.url);
    BoxState {
        here: machine.as_deref().is_some_and(here::is),
        machine,
        problem,
        waiting,
        menu: shared.menu.swap(false, Ordering::Relaxed),
        settings: dash::here(),
        update: updates::waits(),
        hidden: shared.hidden.load(Ordering::Relaxed),
        notice: shared.notice.load(Ordering::Relaxed),
        snip: shared.snip.load(Ordering::Relaxed),
        open: shared.open.load(Ordering::Relaxed),
        speaks,
        wanted,
        hand,
        exit: exit::carrying(),
    }
}

/// "Speak up", in its menu.
#[tauri::command]
fn set_speaks(app: AppHandle, when: speak::Speak) {
    let shared = app.state::<Shared>();
    shared.saved.lock().unwrap().speak = when;
    shared.save();
    shared.look_soon();
    if when == speak::Speak::Never {
        later(&app, |app| speak::hush(app, true));
    }
}

// The bubble

#[derive(Serialize)]
struct BubbleState {
    say: Option<speak::Say>,
    /// Where the robot is along it, and whether it is below the robot.
    tail: f64,
    below: bool,
    hour12: bool,
    /// Nobody touched the mouse or the keys since it showed: it stays.
    waits: bool,
}

#[tauri::command]
fn bubble_state(app: AppHandle) -> BubbleState {
    let (tail, below) = windows::bubble_tail(&app);
    let shared = app.state::<Shared>();
    let hour12 = shared.waiting.lock().unwrap().hour12;
    BubbleState { say: speak::now(&shared), tail, below, hour12, waits: !speak::touched(&shared) }
}

#[tauri::command]
fn bubble_fit(app: AppHandle, height: f64) {
    later(&app, move |app| windows::fit_bubble(app, height));
}

/// A button was tapped: it stays until the page is done with it.
#[tauri::command]
fn bubble_hold(shared: State<Shared>) {
    speak::hold(&shared);
    speak::seen(&shared);
}

/// It opens as a row of the box does.
#[tauri::command]
async fn bubble_open(app: AppHandle, todo: String) -> Result<(), String> {
    if let Some(key) = todo.strip_prefix(speak::THERE_ID).filter(|k| k.bytes().all(|b| b.is_ascii_alphanumeric())) {
        return open_path(&app, &format!("#there={key}"));
    }
    todo_id(&todo)?;
    let hand = speak::raised(&app.state::<Shared>()).as_ref() == Some(&todo);
    speak::seen(&app.state::<Shared>());
    if has_card(&app).await? {
        let shared = app.state::<Shared>();
        *shared.hand.lock().unwrap() = hand.then(|| todo.clone());
        *shared.wanted.lock().unwrap() = Some(todo);
        later(&app, open);
        return Ok(());
    }
    open_path(&app, &format!("#card={todo}{}", if hand { "&hand" } else { "" }))
}

/// The call of the meeting it says, in the browser.
#[tauri::command]
fn bubble_join(app: AppHandle, todo: String) -> Result<(), String> {
    let link = speak::link(&app.state::<Shared>(), &todo).ok_or("failed")?;
    app.opener().open_url(link, None::<&str>).map_err(|_| "browser".to_string())
}

#[tauri::command]
fn bubble_done(app: AppHandle) {
    speak::seen(&app.state::<Shared>());
    later(&app, speak::done);
}

/// Asks the Machine now: whether it still answers, and what waits.
#[tauri::command]
async fn box_look(app: AppHandle) -> Result<(), String> {
    away(move || look(&app)).await
}

#[tauri::command]
fn box_fit(app: AppHandle, height: f64) -> f64 {
    windows::fit_box(&app, height)
}

#[tauri::command]
fn box_draft(shared: State<Shared>, there: bool) {
    shared.draft.store(there, Ordering::Relaxed);
}

#[tauri::command]
fn box_close(app: AppHandle) {
    later(&app, windows::close_box);
}

fn signed_in(app: &AppHandle, machine: Machine) -> Result<(), String> {
    signed_in_when(app, machine, |_| true)
}

/// `when`: asked of what is saved at the moment it is written. A sign-in nobody pressed (here_at_start) never lands on
/// one the person made meanwhile.
fn signed_in_when(app: &AppHandle, machine: Machine, when: impl Fn(&Saved) -> bool) -> Result<(), String> {
    match machine.check() {
        Err(off) if off == machine::OFF && machine.cookie.is_some() => {} // the account signed it in: kept until it is on
        checked => checked?,
    }
    let shared = app.state::<Shared>();
    // Only a hosted Machine gets another name
    let before = shared.machine().filter(|old| machine.cookie.is_some() && old.cookie.is_some() && old.moved_to(&machine.url));
    {
        let mut saved = shared.saved.lock().unwrap();
        if !when(&saved) {
            return Err("signin".into());
        }
        if let Some(old) = &before {
            record::moved(app, &old.url, &machine.url);
            saved.moved(&old.url, &machine.url);
        }
        saved.set_machine(Some(machine));
    }
    #[cfg(any(windows, target_os = "macos"))]
    record::permission_changed(app, true);
    shared.save();
    exit::again();
    shared.now.lock().unwrap().clear();
    *shared.held.lock().unwrap() = Held::default();
    *shared.problem.lock().unwrap() = None;
    let _ = look(app);
    if dash::here() {
        later(app, dash::signed_in);
    }
    Ok(())
}

/// A self-hosted Machine's own address.
#[tauri::command]
async fn connect(app: AppHandle, address: String) -> Result<(), String> {
    if here::typed(&address) {
        return away(move || signed_in(&app, here::enter()?)).await;
    }
    let url = address::parse(&address).ok_or("address")?;
    away(move || signed_in(&app, Machine { url, cookie: None })).await
}

/// Nobody is signed in and nobody signed out: a Machine on this same computer is signed in to by itself (here.rs).
fn here_at_start(app: &AppHandle) {
    let shared = app.state::<Shared>();
    if shared.machine().is_some() || shared.saved.lock().unwrap().signed_out {
        return;
    }
    let app = app.clone();
    std::thread::spawn(move || {
        let Ok(machine) = here::enter() else { return };
        if signed_in_when(&app, machine, |saved| saved.machine.is_none() && !saved.signed_out).is_ok() {
            let _ = app.emit_to("box", "signin", None::<String>);
            let _ = app.emit_to(dash::LABEL, "signin", None::<String>);
            later(&app, says_so);
        }
    });
}

/// A Machine on this computer no longer takes the app's session (30 days without it, or `assistant open --sign-out`):
/// a new one, once until it answers again, and the look again. Being this person on this computer is what lets it in.
/// It is only kept for the sign-in it was asked for: the person may have signed out or in elsewhere meanwhile.
fn here_again(app: &AppHandle, shared: &Shared, machine: Machine, error: String) -> (Machine, Result<(Value, Value), String>) {
    if shared.renewed.swap(true, Ordering::Relaxed) {
        return (machine, Err(error));
    }
    match here::enter() {
        Ok(new) if new.url == machine.url => {
            {
                let mut saved = shared.saved.lock().unwrap();
                if saved.machine.as_deref() != Some(machine.url.as_str()) || saved.cookie != machine.cookie {
                    return (machine, Err(error));
                }
                saved.cookie = new.cookie.clone();
            }
            shared.save();
            later(app, dash::signed_in);
            let found = ask_status(app, shared, &new);
            (new, found)
        }
        _ => (machine, Err(error)),
    }
}

/// The account's sign-in, in the person's browser. The scheme it may come back on is registered only while it runs.
#[tauri::command]
async fn sign_in(app: AppHandle) -> Result<(), String> {
    away(move || {
        let here = app.clone();
        let address = {
            let shared = app.state::<Shared>();
            let mut pending = shared.pending.lock().unwrap();
            if !pending.as_ref().is_some_and(signin::Pending::lasts) {
                *pending = Some(signin::start(move |link| came_back(&here, link))?);
            }
            pending.as_ref().map(signin::Pending::address).unwrap_or_default()
        };
        #[cfg(target_os = "macos")]
        mac::take_links();
        #[cfg(not(target_os = "macos"))]
        app.deep_link().register(signin::SCHEME).map_err(|_| "scheme")?;
        app.opener().open_url(address, None::<&str>).map_err(|_| "browser".to_string())
    }).await
}

/// Takes the sign-in's links back. On Linux the plugin leaves its file, emptied of them.
pub fn no_links(app: &AppHandle) {
    #[cfg(target_os = "macos")]
    {
        let _ = app;
        std::thread::spawn(mac::give_links);
    }
    #[cfg(not(target_os = "macos"))]
    let _ = app.deep_link().unregister(signin::SCHEME);
    #[cfg(target_os = "linux")]
    if let (Ok(data), Ok(program)) = (app.path().data_dir(), std::env::current_exe()) {
        if let Some(name) = program.file_name() {
            let _ = std::fs::remove_file(data.join("applications").join(format!("{}-handler.desktop", name.to_string_lossy())));
        }
        let _ = app.deep_link().register(link::SCHEME); // that file held the app's own link too (link.rs)
    }
}

/// Whether it was the sign-in that goes on.
fn came_back(app: &AppHandle, link: &str) -> bool {
    let shared = app.state::<Shared>();
    let found = {
        let mut pending = shared.pending.lock().unwrap();
        let Some(found) = pending.as_ref().and_then(|p| signin::back(link, p)) else { return false };
        *pending = None; // once
        found
    };
    no_links(app);
    let app = app.clone();
    std::thread::spawn(move || {
        let done = match found {
            signin::Back::Own(url) => signed_in(&app, Machine { url, cookie: None }),
            signin::Back::Hosted { auth, machine } => machine::redeem(&auth)
                .and_then(|cookie| signed_in(&app, Machine { url: machine, cookie: Some(cookie) })),
        };
        let error = done.err();
        let _ = app.emit_to("box", "signin", error.clone());
        let _ = app.emit_to(dash::LABEL, "signin", error);
        later(&app, says_so);
    });
    true
}

/// Signed in or out: the dashboard's window says so when it is there, else the box.
fn says_so(app: &AppHandle) {
    let window = dash::visible(app) || dash::here() && app.state::<Shared>().saved.lock().unwrap().no_robot;
    if window {
        dash::show(app, "");
    } else {
        open(app);
    }
}

// The dashboard's window, when it has the app's own page

#[derive(Serialize)]
struct AppState {
    view: dash::View,
    machine: Option<String>,
    hosted: bool,
}

#[tauri::command]
fn app_state(app: AppHandle) -> AppState {
    let machine = app.state::<Shared>().machine();
    AppState { view: dash::now(&app), hosted: machine.as_ref().is_some_and(|m| m.cookie.is_some()), machine: machine.map(|m| m.url) }
}

#[tauri::command]
fn app_retry(app: AppHandle) {
    later(&app, dash::retry);
}

/// Why a hosted Machine is off.
#[tauri::command]
fn app_account(app: AppHandle) -> Result<(), String> {
    app.opener().open_url(format!("{}/open", signin::account()), None::<&str>).map_err(|_| "browser".to_string())
}

#[tauri::command]
async fn add_todo(app: AppHandle, text: String, draft: String, files: Vec<String>) -> Result<Value, String> {
    let made = with_machine(&app, move |m| m.add_todo(&text, &draft, &files)).await?;
    if let Some(id) = made["id"].as_str().filter(|id| todo_id(id).is_ok()) {
        let shared = app.state::<Shared>();
        let mut added = shared.added.lock().unwrap();
        if added.len() < 20 {
            added.push(id.into());
        }
    }
    Ok(made)
}

#[tauri::command]
async fn add_file(app: AppHandle, draft: String, name: String, data: String) -> Result<Value, String> {
    with_machine(&app, move |m| m.add_file(&draft, &name, &data)).await
}

#[tauri::command]
async fn remove_file(app: AppHandle, draft: String, id: String) -> Result<Value, String> {
    with_machine(&app, move |m| m.remove_file(&draft, &id)).await
}

/// The person picks an area or a window, with the system's own tool. None: they didn't. The robot and its box are away
/// meanwhile, and the box is back with it, still to be added.
#[tauri::command]
async fn take_screenshot(app: AppHandle) -> Result<Option<String>, String> {
    use base64::{engine::general_purpose::STANDARD, Engine};
    Ok(shoot(&app, open).await?.map(|png| STANDARD.encode(png)))
}

/// Screenshot to The Machine, in the menus: what the person picks stands in New to-do in the dashboard, still to be added.
/// Nothing picked: all is as it was.
async fn screenshot_todo(app: AppHandle) {
    match shoot(&app, windows::show_or_not).await {
        Ok(None) => {}
        Ok(Some(image)) if dash::here() => later(&app, move |app| dash::new_todo(app, &image)),
        Ok(Some(image)) => {
            use base64::{engine::general_purpose::STANDARD, Engine};
            let (kind, name) = snip::named(&image);
            let file = given::GivenFile { name: name.into(), kind: kind.into(), data: STANDARD.encode(&image) };
            take_given(&app, "robot", Given { files: vec![file], ..Given::default() });
        }
        Err(error) => later(&app, move |app| {
            open(app);
            let _ = app.emit_to("box", "failed", error);
        }),
    }
}

/// `after`: what comes back once it is picked.
async fn shoot(app: &AppHandle, after: fn(&AppHandle)) -> Result<Option<Vec<u8>>, String> {
    if app.state::<Shared>().picking.swap(true, Ordering::Relaxed) {
        return Err("shot".into());
    }
    #[cfg(target_os = "macos")]
    if !away(|| Ok(snip::allowed())).await? {
        app.state::<Shared>().picking.store(false, Ordering::Relaxed);
        return Err("screen".into());
    }
    later(app, |app| {
        windows::close_box(app);
        windows::show_or_not(app);
    });
    let taken = away(|| {
        std::thread::sleep(Duration::from_millis(400)); // off the screen
        snip::take()
    }).await;
    later(app, move |app| {
        app.state::<Shared>().picking.store(false, Ordering::Relaxed);
        after(app);
    });
    taken
}

fn todo_id(id: &str) -> Result<(), String> {
    let plain = !id.is_empty() && id.len() <= 64 && id.bytes().all(|b| b.is_ascii_alphanumeric());
    if plain { Ok(()) } else { Err("failed".into()) }
}

/// The quick buttons of its notification, what they do, and their Undo.
#[tauri::command]
async fn todo_quick(app: AppHandle, todo: String) -> Result<Vec<machine::Quick>, String> {
    todo_id(&todo)?;
    with_machine(&app, move |m| m.quick(&todo)).await
}

#[tauri::command]
async fn todo_decide(app: AppHandle, todo: String, act: String, until: Option<String>) -> Result<Value, String> {
    todo_id(&todo)?;
    let done = with_machine(&app, move |m| m.decide(&todo, &act, until.as_deref())).await;
    app.state::<Shared>().look_soon();
    done
}

#[tauri::command]
async fn todo_undo(app: AppHandle, todo: String, act: String) -> Result<Value, String> {
    todo_id(&todo)?;
    let done = with_machine(&app, move |m| m.undo(&todo, &act)).await;
    app.state::<Shared>().look_soon();
    done
}

#[tauri::command]
async fn ask(app: AppHandle, text: String, before: Vec<String>) -> Result<Value, String> {
    with_machine(&app, move |m| m.ask(&text, &before)).await
}

/// Whether its Machine's dashboard has a page for one to-do: asked once.
async fn has_card(app: &AppHandle) -> Result<bool, String> {
    let known = app.state::<Shared>().compact.lock().unwrap().clone();
    let url = with_machine(app, move |m| Ok((known.as_ref() == Some(&m.url) || m.compact()).then_some(m.url))).await?;
    if url.is_some() {
        *app.state::<Shared>().compact.lock().unwrap() = url.clone();
    }
    Ok(url.is_some())
}

/// Opens it in the box. The box's height with it; none: this Machine has no page for that, so it opens in the dashboard.
#[tauri::command]
async fn card_open(app: AppHandle, todo: String) -> Result<Option<f64>, String> {
    todo_id(&todo)?;
    *app.state::<Shared>().wanted.lock().unwrap() = None;
    if !has_card(&app).await? {
        return Ok(None);
    }
    let (tell, told) = std::sync::mpsc::channel();
    later(&app, move |app| {
        let _ = tell.send(windows::tall(app));
        if card::open(app, &todo).is_err() {
            let _ = app.emit_to("box", "card", "failed");
        }
    });
    away(move || told.recv().map(Some).map_err(|_| "failed".into())).await
}

#[tauri::command]
fn card_place(app: AppHandle, top: f64, height: f64) {
    later(&app, move |app| card::put(app, top, height));
}

#[tauri::command]
fn card_close(app: AppHandle) {
    later(&app, card::back);
}

/// The dashboard, or one of its to-dos: where a draft is read and approved.
#[tauri::command]
fn open_dashboard(app: AppHandle, todo: Option<String>) -> Result<(), String> {
    match todo {
        Some(id) => todo_id(&id).and_then(|()| open_path(&app, &format!("#card={id}"))),
        None => open_path(&app, ""),
    }?;
    later(&app, windows::close_box);
    Ok(())
}

/// In the app's own window; where it has none, in the Machine's installed app, or else in the browser.
fn open_path(app: &AppHandle, path: &str) -> Result<(), String> {
    let (machine, alone) = app.state::<Shared>().signed_in().ok_or("notowner")?;
    looked(app);
    if dash::here() {
        let path = path.to_string();
        app.state::<Shared>().over_dash.store(true, Ordering::Relaxed); // the box closes to it
        later(app, move |app| dash::show(app, &path));
        return Ok(());
    }
    open_outside(app, &machine, alone, path)
}

/// Says which robot opens it: the page tells the Machine what browser is on this computer (speak.rs).
fn open_outside(app: &AppHandle, machine: &str, alone: bool, path: &str) -> Result<(), String> {
    let address = format!("{machine}?desk={}{path}", app.state::<Shared>().saved.lock().unwrap().desk);
    if webapp::open(machine, &address, alone) {
        return Ok(());
    }
    app.opener().open_url(address, None::<&str>).map_err(|_| "browser".to_string())
}

/// On Windows an icon by the clock too, where people look for what runs, and it needs no page to work. On macOS in the menu
/// bar, where a click opens its menu, as of the others there.
#[cfg(any(windows, target_os = "macos"))]
fn tray(app: &AppHandle) -> tauri::Result<()> {
    use tauri::menu::{Menu, MenuItem};
    use tauri::tray::{MouseButton, MouseButtonState, TrayIconBuilder, TrayIconEvent};
    let item = |id, text| MenuItem::with_id(app, id, text, true, None::<&str>);
    let (hide, dashboard) = (item("hide", "Hide")?, item("dashboard", "Open dashboard")?);
    let screenshot = item("screenshot", "Screenshot to The Machine")?;
    let (settings, quit) = (item("settings", "Settings…")?, item("quit", "Quit")?);
    #[cfg(windows)]
    let menu = Menu::with_items(app, &[&hide, &dashboard, &screenshot])?;
    let record = item("record", "Record a meeting")?;
    let stop_recording = item("stop-recording", "Stop recording")?;
    #[cfg(target_os = "macos")]
    let menu = Menu::with_items(app, &[&item("open", "Open")?, &dashboard, &screenshot, &hide])?;
    if dash::here() {
        menu.append(&settings)?;
    }
    menu.append(&quit)?;
    let mut icon = TrayIconBuilder::with_id("tray")
        .tooltip("The Machine")
        .menu(&menu)
        .show_menu_on_left_click(cfg!(target_os = "macos"))
        .on_menu_event(|app, event| {
            let id = event.id.as_ref().to_string();
            later(app, move |app| match id.as_str() {
                "hide" if app.state::<Shared>().hidden.load(Ordering::Relaxed) => chosen(app, "show"),
                "open" => open(app),
                "stop-recording" => record::stop(app),
                "record" if record::can(&app.state::<Shared>().saved.lock().unwrap()) => {
                    if let Err(error) = record::manual(app) {
                        record::failed(app, error);
                    }
                }
                id => chosen(app, id),
            });
        })
        .on_tray_icon_event(|icon, event| {
            if cfg!(target_os = "macos") {
                return;
            }
            if let TrayIconEvent::Click { button: MouseButton::Left, button_state: MouseButtonState::Up, .. } = event {
                later(icon.app_handle(), show_or_toggle);
            }
        });
    if let Some(image) = app.default_window_icon() {
        icon = icon.icon(image.clone());
    }
    icon.build(app)?;
    app.manage(TrayItems {
        hide,
        dashboard,
        screenshot,
        settings,
        record,
        stop_recording,
        menu,
    });
    follow_tray(app);
    Ok(())
}

#[cfg(any(windows, target_os = "macos"))]
struct TrayItems {
    hide: tauri::menu::MenuItem<tauri::Wry>,
    dashboard: tauri::menu::MenuItem<tauri::Wry>,
    screenshot: tauri::menu::MenuItem<tauri::Wry>,
    settings: tauri::menu::MenuItem<tauri::Wry>,
    record: tauri::menu::MenuItem<tauri::Wry>,
    stop_recording: tauri::menu::MenuItem<tauri::Wry>,
    menu: tauri::menu::Menu<tauri::Wry>,
}

/// The icon by the clock has the robot's dot too, and its menu what can be done now.
fn follow_tray(app: &AppHandle) {
    #[cfg(any(windows, target_os = "macos"))]
    if let (Some(items), Some(icon), Some(image)) = (app.try_state::<TrayItems>(), app.tray_by_id("tray"), app.default_window_icon()) {
        let shared = app.state::<Shared>();
        let _ = items.hide.set_text(if shared.hidden.load(Ordering::Relaxed) { "Show robot" } else { "Hide" });
        let _ = items.settings.set_text(updates::settings_item());
        let _ = items.dashboard.set_enabled(shared.machine().is_some());
        let _ = items.screenshot.set_enabled(shared.machine().is_some() && shared.snip.load(Ordering::Relaxed));
        let (want, _paused) = record::tray_action(&shared.saved.lock().unwrap());
        for (id, item) in [("record", &items.record), ("stop-recording", &items.stop_recording)] {
            match (want == Some(id), items.menu.get(id).is_some()) {
                (true, false) => { let _ = items.menu.insert(item, usize::from(items.menu.get("hide").is_some()) + 2); }
                (false, true) => { let _ = items.menu.remove(item); }
                _ => {}
            }
        }
        let robot = !shared.saved.lock().unwrap().no_robot;
        let color = shared.dot.load(Ordering::Relaxed).then_some([0xe2, 0x70, 0x3a, 0xff]);
        #[cfg(target_os = "macos")]
        let color = {
            let recording = want == Some("stop-recording");
            let _ = icon.set_visible(robot || recording); // keep Stop even if the robot is off
            let _ = icon.set_title(recording.then_some(if _paused { "Recording paused" } else { "Recording" }));
            if recording && !_paused { Some([0xe5, 0x37, 0x2f, 0xff]) } else { color }
        };
        #[cfg(windows)]
        if items.menu.get("hide").is_some() != robot {
            let _ = if robot { items.menu.insert(&items.hide, 0) } else { items.menu.remove(&items.hide) };
        }
        let count = shared.count();
        let _ = icon.set_icon(Some(color.map_or_else(|| image.clone(), |color| dotted(image, color))));
        let mut tip = if count > 0 { format!("The Machine. {count} for you.") } else { "The Machine".into() };
        if let Some(version) = updates::updated() {
            tip = format!("{}. Updated to {version}.", tip.trim_end_matches('.'));
        }
        if exit::carrying() {
            tip = format!("{}. Your Machine is browsing through this computer.", tip.trim_end_matches('.'));
        }
        let _ = icon.set_tooltip(Some(tip));
    }
    #[cfg(not(any(windows, target_os = "macos")))]
    let _ = app;
}

#[cfg(any(windows, target_os = "macos"))]
fn dotted(image: &tauri::image::Image<'_>, color: [u8; 4]) -> tauri::image::Image<'static> {
    let (w, h) = (image.width(), image.height());
    let (mut px, r) = (image.rgba().to_vec(), w as f64 * 0.22);
    for (i, p) in px.chunks_exact_mut(4).enumerate() {
        let (x, y) = ((i as u32 % w) as f64 + 0.5, (i as u32 / w) as f64 + 0.5);
        if (x - (w as f64 - r)).hypot(y - r) <= r {
            p.copy_from_slice(&color);
        }
    }
    tauri::image::Image::new_owned(px, w, h)
}

/// A release's version: tauri.conf.json's, which tools/version.py writes and the updater compares. Cargo.toml's stays 0.0.1.
static VERSION: std::sync::OnceLock<String> = std::sync::OnceLock::new();

pub fn version() -> &'static str {
    VERSION.get().map_or(env!("CARGO_PKG_VERSION"), String::as_str)
}

fn context() -> tauri::Context {
    #[allow(unused_mut)]
    let mut made = tauri::generate_context!();
    let _ = VERSION.set(made.package_info().version.to_string());
    #[cfg(feature = "sandbox")] // a stand-in's updates come over http
    made.config_mut().plugins.0.insert("updater".into(), serde_json::json!({"pubkey": "", "dangerousInsecureTransportProtocol": true}));
    made
}

/// A sandbox build's pages, for smoke/: a page's label on the first line, what to ask it after. WebKit has nothing like this
/// of its own.
#[cfg(all(feature = "sandbox", not(windows)))]
fn debug(app: &AppHandle) {
    use std::io::{Read, Write};
    let Some(port) = std::env::var("MACHINE_SANDBOX_DEBUG").ok().and_then(|p| p.parse::<u16>().ok()) else { return };
    let Ok(listener) = std::net::TcpListener::bind(("127.0.0.1", port)) else { return };
    let app = app.clone();
    std::thread::spawn(move || {
        for mut stream in listener.incoming().flatten() {
            let mut asked = String::new();
            if stream.read_to_string(&mut asked).is_err() {
                continue;
            }
            let (label, script) = asked.split_once('\n').unwrap_or_default();
            let (tell, told) = std::sync::mpsc::channel();
            let found = app.get_webview_window(label).map(|w| w.eval_with_callback(script, move |answer| { let _ = tell.send(answer); }));
            let answer = match found {
                Some(Ok(())) => told.recv_timeout(Duration::from_secs(5)).unwrap_or_default(),
                _ => String::new(),
            };
            let _ = stream.write_all(answer.as_bytes());
        }
    });
}

/// The Machine's browser out through this computer (exit.rs), while signed in and on in Settings. When that starts or
/// ends, the box and the icon by the clock say so; a Machine that has it is kept, for Settings to show its switch.
fn way_out(app: &AppHandle) {
    let (asks, told) = (app.clone(), app.clone());
    let on = !app.state::<Shared>().saved.lock().unwrap().no_exit;
    // Not for a Machine on this same computer (here.rs): its browser is here already
    exit::start(on, move || asks.state::<Shared>().machine().filter(|m| !here::is(&m.url)), move || {
        let shared = told.state::<Shared>();
        let url = shared.machine().map(|m| m.url).filter(|_| exit::offered());
        let kept = url.is_some_and(|url| {
            let mut saved = shared.saved.lock().unwrap();
            let new = saved.exit_at.as_ref() != Some(&url);
            saved.exit_at = Some(url);
            new
        });
        if kept {
            shared.save();
            let _ = told.emit_to("settings", "settings", ());
        }
        later(&told, follow_tray);
        let _ = told.emit_to("box", "listed", ());
    });
}

fn watch(app: AppHandle) {
    let looking = app.clone();
    let looker = std::thread::spawn(move || loop {
        let _ = look(&looking);
        std::thread::park_timeout(LOOK);
    });
    *app.state::<Shared>().looker.lock().unwrap() = Some(looker.thread().clone());
    #[cfg(windows)]
    std::thread::spawn(move || loop {
        std::thread::sleep(Duration::from_secs(3));
        let full = windows::full_screen();
        let here = app.clone();
        let _ = app.run_on_main_thread(move || {
            windows::follow_screens(&here);
            if here.state::<Shared>().full.swap(full, Ordering::Relaxed) != full {
                trace!("full screen: {full}");
                here.state::<Shared>().look_soon(); // whether it speaks
            }
            windows::show_or_not(&here);
        });
    });
    #[cfg(target_os = "macos")]
    std::thread::spawn(move || loop {
        std::thread::sleep(Duration::from_secs(3));
        let (here, there) = (app.clone(), mac::there());
        let _ = app.run_on_main_thread(move || {
            if mac::full_screen(&there) {
                here.state::<Shared>().look_soon(); // whether it speaks
            }
        });
    });
    #[cfg(target_os = "linux")]
    let _ = app;
}

/// Started again: --toggle or --screenshot (for a key the person binds), --quit, or just show the robot. Or a sign-in comes back. Its own
/// link (link.rs) is as a start again, or opens a to-do's place in the dashboard; one of its scheme with anything more
/// does nothing.
fn started_again(app: &AppHandle, args: Vec<String>) {
    if args.get(1).is_some_and(|a| a == "--quit") {
        return quit::leave(app);
    }
    if let Some(place) = args.get(1).and_then(|a| link::place(a)) {
        return later(app, move |app| dash::show(app, &place));
    }
    if args.get(1).is_some_and(|a| link::ours(a) && !link::open(a)) {
        return;
    }
    later(app, move |app| match args.get(1).map(String::as_str) {
        Some("--toggle") => toggle(app),
        Some("--screenshot") => chosen(app, "screenshot"),
        #[cfg(feature = "sandbox")]
        Some("--hang") => std::thread::sleep(Duration::from_secs(args.get(2).and_then(|s| s.parse().ok()).unwrap_or(60))), // for smoke/: --quit still has to work
        Some(link) if link.starts_with(signin::SCHEME) => {
            came_back(app, link);
        }
        _ => front(app),
    });
}

/// To the front, as started again: the dashboard's window when it is there, else the robot (and the sign-in if needed).
fn front(app: &AppHandle) {
    if dash::here() {
        return dash::show(app, "");
    }
    show(app);
    if app.state::<Shared>().machine().is_none() {
        open(app);
    }
}

fn install_tls_provider() {
    // Install this before any client runs, so the updater never installs its ring fallback.
    rustls::crypto::aws_lc_rs::default_provider().install_default().expect("install the desktop TLS provider");
}

#[test]
fn tls_prefers_hybrid_key_exchange() {
    install_tls_provider();
    let provider = rustls::crypto::CryptoProvider::get_default().expect("desktop TLS provider");
    assert_eq!(provider.kx_groups[0].name(), rustls::NamedGroup::X25519MLKEM768);
}

fn main() {
    #[cfg(all(target_os = "macos", feature = "sandbox"))]
    if std::env::args().nth(1).as_deref() == Some("--smoke-core-audio") {
        std::process::exit(record::probe_playback());
    }
    install_tls_provider();
    // GNOME's Wayland has no layer-shell, and a plain Wayland window can't stay on top or keep its place: XWayland can.
    // So too where the gtk-layer-shell doesn't know this GTK: there a popup of any window could crash the app (windows.rs).
    #[cfg(target_os = "linux")]
    if std::env::var_os("GDK_BACKEND").is_none()
        && std::env::var_os("DISPLAY").is_some()
        && (std::env::var("XDG_CURRENT_DESKTOP").is_ok_and(|d| d.to_uppercase().contains("GNOME"))
            || (std::env::var_os("WAYLAND_DISPLAY").is_some() && !windows::linux::layer_shell_fits()))
    {
        std::env::set_var("GDK_BACKEND", "x11");
    }
    #[cfg(windows)]
    if std::env::args().nth(1).as_deref() == Some("--quit") && quit::event::ask() {
        return;
    }
    #[cfg(windows)]
    if std::env::args().nth(1).as_deref() == Some("--warm") {
        return warm::run(); // the installer's, before the first start (warm.rs)
    }
    #[cfg(windows)]
    if elevated::hands_over() || elevated::leaves() {
        return;
    }
    let builder = tauri::Builder::default();
    #[cfg(target_os = "macos")]
    let builder = builder.activate_ignoring_other_apps(false).on_web_content_process_terminate(|page| {
        let label = page.label().to_string();
        later(page.app_handle(), move |app| dash::died(app, &label));
    });
    #[cfg(not(feature = "store"))]
    let builder = builder.plugin(tauri_plugin_single_instance::init(|app, args, _| started_again(app, args)));
    #[cfg(feature = "store")]
    let builder = builder.plugin(one::init(started_again));
    builder
        .plugin(tauri_plugin_deep_link::init())
        .plugin(tauri_plugin_opener::Builder::new().open_js_links_on_click(false).build()) // the pages have no links of their own (card.rs)
        .invoke_handler(tauri::generate_handler![
            robot_state, robot_grab, robot_drag, robot_drop, robot_click, robot_menu, robot_take, robot_list, robot_given, box_given, box_state, box_look, box_fit, box_draft, box_close,
            connect, sign_in, add_todo, add_file, remove_file, take_screenshot, todo_quick, todo_decide, todo_undo, ask, open_dashboard, menu_item,
            card_open, card_place, card_close, set_speaks, bubble_state, bubble_fit, bubble_hold, bubble_open, bubble_join, bubble_done,
            record::record_state, record::record_offered, record::record_start, record::record_pause, record::record_stop, record::record_discard, record::record_audio_settings,
            robot_notify, app_state, app_retry, app_account, settings::settings_state, settings::settings_set, settings::settings_fit, updates::update_apply,
            vault::vault_state, vault::vault_set, imessage::imessage_state, imessage::imessage_set, imessage::imessage_access
        ])
        .on_window_event(|window, event| {
            let app = window.app_handle();
            match event {
                // Alt+F4 closes the box. On the robot it quits, on Windows: on Linux a monitor that goes away closes it too.
                WindowEvent::CloseRequested { api, .. } => {
                    api.prevent_close();
                    match window.label() {
                        "bubble" => speak::done(app),
                        "robot" if cfg!(windows) => quit::quit(app),
                        "robot" => {}
                        "settings" => { let _ = window.hide(); }
                        dash::LABEL => dash::close(app),
                        file if dash::label(file) => dash::close_file(app, file),
                        _ => windows::close_box(app),
                    }
                }
                WindowEvent::ScaleFactorChanged { .. } => later(app, |app| { // once the window system is done with its own move
                    windows::place(app);
                    #[cfg(windows)]
                    settings::again(app);
                }),
                WindowEvent::Focused(on) if dash::label(window.label()) => dash::focused(app, window.label(), *on),
                WindowEvent::Moved(_) | WindowEvent::Resized(_) if window.label() == dash::LABEL => dash::moved(app),
                _ => {}
            }
        })

        .setup(|app| {
            if std::env::args().nth(1).as_deref() == Some("--quit") {
                std::process::exit(0); // nothing was running
            }
            #[cfg(target_os = "linux")]
            if let Ok(own) = std::env::current_exe() {
                windows::linux::keep(&own.with_file_name("lib/libgtk-layer-shell.so.0"));
            }
            #[cfg(target_os = "linux")]
            let layer = windows::linux::has_layer_shell();
            #[cfg(not(target_os = "linux"))]
            let layer = false;
            let file = app.path().app_config_dir()?.join("app.json");
            app.manage(Shared {
                chatgpt: Mutex::default(),
                saved: Mutex::new(Saved::read(&file)),
                file,
                waiting: Mutex::default(),
                held: Mutex::default(),
                looking: Mutex::default(),
                looker: Mutex::default(),
                problem: Mutex::default(),
                missed: AtomicU64::new(0),
                renewed: AtomicBool::new(false),
                now: Mutex::default(),
                compact: Mutex::default(),
                card: Mutex::default(),
                dash: Mutex::default(),
                downloads: Mutex::default(),
                over_dash: AtomicBool::new(false),
                added: Mutex::default(),
                speaking: Mutex::default(),
                wanted: Mutex::default(),
                hand: Mutex::default(),
                given: Mutex::default(),
                tall: Mutex::new(90.0),
                browser: AtomicU64::new(0),
                several: AtomicBool::new(false),
                dot: AtomicBool::new(false),
                snip: AtomicBool::new(false),
                picking: AtomicBool::new(false),
                pending: Mutex::default(),
                alone: Mutex::default(),
                height: Mutex::new(200.0),
                open: AtomicBool::new(false),
                opened: AtomicU64::new(0),
                hidden: AtomicBool::new(false),
                away: AtomicBool::new(false),
                full: AtomicBool::new(false),
                draft: AtomicBool::new(false),
                notice: AtomicBool::new(false),
                menu: AtomicBool::new(false),
                grab: Mutex::default(),
                #[cfg(windows)]
                screens: Mutex::default(),
                layer,
            });
            if app.state::<Shared>().machine().is_some() {
                app.state::<Shared>().save(); // its name, made once
            }
            updates::started(app.handle());
            // Left by a sign-in that was cut off
            if app.deep_link().is_registered(signin::SCHEME).unwrap_or(false) {
                no_links(app.handle());
            }
            // Its own link, at every start (on a Mac its Info.plist names it)
            #[cfg(not(target_os = "macos"))]
            {
                let here = app.handle().clone();
                std::thread::spawn(move || {
                    let _ = here.deep_link().register(link::SCHEME);
                });
            }
            #[cfg(windows)]
            elevated::hears();
            #[cfg(windows)]
            quit::event::wait(app.handle());
            #[cfg(target_os = "macos")]
            {
                mac::menu(app.handle())?;
                mac::follow_screens(app.handle());
                mac::follow_front(app.handle());
            }
            #[cfg(all(feature = "sandbox", not(windows)))]
            debug(app.handle());
            #[cfg(feature = "updates")]
            app.handle().plugin(tauri_plugin_updater::Builder::new().build())?;
            shortcut::ready(app.handle());
            hangs::watch(app.handle());
            #[cfg(target_os = "macos")]
            {
                mac::fresh_shaders(app.handle());
                mac_app::own_key(&app.state::<Shared>().saved.lock().unwrap().pages.clone());
            }
            let opens = dash::here() && !login::started();
            app.state::<Shared>().away.store(opens, Ordering::Relaxed); // the robot, while its window is in front
            windows::start(app.handle())?;
            #[cfg(any(windows, target_os = "macos"))]
            tray(app.handle())?;
            notify::start(app.handle());
            record::started(app.handle());
            if let Some(place) = std::env::args().nth(1).and_then(|a| link::place(&a)) {
                dash::show(app.handle(), &place); // started by a to-do's link (link.rs)
            } else if opens {
                dash::show_at_start(app.handle()); // also to sign in
            } else if app.state::<Shared>().machine().is_none() {
                open(app.handle()); // it says what it is, and signs in
            }
            here_at_start(app.handle());
            watch(app.handle().clone());
            there::watch(app.handle());
            way_out(app.handle());
            #[cfg(not(feature = "store"))]
            vault::start(app.handle());
            imessage::start(app.handle());
            let here = app.handle().clone();
            std::thread::spawn(move || {
                let there = snip::there();
                here.state::<Shared>().snip.store(there, Ordering::Relaxed);
                later(&here, follow_tray);
                if there {
                    shortcut::start(&here);
                }
            });
            front::watch(app.handle());
            updates::watch(app.handle());
            Ok(())
        })
        .build(context())
        .expect("The Machine could not start")
        .run(|app, event| {
            #[cfg(target_os = "macos")]
            match &event {
                // The Dock icon, or started again from Finder
                RunEvent::Reopen { .. } => later(app, |app| dash::show(app, "")),
                // Its own link (link.rs) brings it to the front, or to a to-do; else a sign-in comes back
                RunEvent::Opened { urls } if app.try_state::<Shared>().is_some() => {
                    if let Some(place) = urls.iter().find_map(|url| link::place(url.as_str())) {
                        later(app, move |app| dash::show(app, &place));
                    } else if urls.iter().any(|url| link::open(url.as_str())) {
                        later(app, front);
                    } else {
                        for url in urls.iter().filter(|url| !link::ours(url.as_str())) {
                            came_back(app, url.as_str());
                        }
                        mac::give_back_soon(app);
                    }
                }
                _ => {}
            }
            if let RunEvent::Exit = event {
                record::quitting(); // the last clip is kept, and goes at the next start
                notify::quits();
                if app.state::<Shared>().saved.lock().unwrap().window.is_some() {
                    app.state::<Shared>().save(); // its place
                }
                if app.state::<Shared>().pending.lock().unwrap().is_some() {
                    no_links(app);
                }
            }
        });
}
