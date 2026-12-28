//! Recording a meeting on this computer, with no bot in the call: the microphone and what the computer plays, mixed into
//! one track, as the watch records one (the Machine's machine/app/wear.py). Only after the person says so: Record in the
//! robot's bubble or the notification that offers it (speak.rs), or Record a meeting in the box's menu.
//!
//! The Machine offers a meeting with each look (its desk.call): a Zoom, Meet or Teams meeting on the calendar going on now,
//! once per meeting. 30-second clips of 16 kHz mono 16-bit WAV go to the Machine one by one (wear_meeting_chunk), which
//! transcribes each and keeps only the text; a clip is deleted here as soon as the Machine has it. A clip that can't go yet
//! (no connection, the computer slept) waits in a folder next to app.json and goes later, also after a restart. At the
//! end wear_meeting_finish makes the notes and to-dos, with the meeting it was offered for. Then the folder goes too.
//!
//! It stops by hand, at 2 hours (the watch's limit, the Machine's too), or when the call is over: once another program
//! had the microphone and none has had it for a minute. The sound comes from PulseAudio or PipeWire on Linux and
//! WASAPI on Windows, and AVAudioEngine and Core Audio on a Mac. Opened only after Record.
#![cfg_attr(not(any(target_os = "linux", target_os = "macos", all(target_os = "windows", target_pointer_width = "64"))), allow(dead_code))]
use crate::machine::Machine;
use crate::saved::Saved;
use crate::{later, Shared};
use base64::{engine::general_purpose::STANDARD, Engine};
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use std::fs;
use std::path::{Path, PathBuf};
use std::sync::atomic::{AtomicBool, Ordering};
use std::sync::{Arc, Mutex};
use std::time::{Duration, Instant, SystemTime, UNIX_EPOCH};
use tauri::{AppHandle, Emitter, Manager};

mod audio;
#[cfg(all(target_os = "macos", feature = "sandbox"))]
pub fn probe_playback() -> i32 { audio::probe_playback() }
#[cfg(target_os = "macos")]
#[path = "record/mac_start.rs"]
mod mac_start;
#[cfg(any(test, target_os = "macos"))]
#[path = "record/mac_status.rs"]
mod mac_status;

pub const RATE: u32 = 16_000;
/// Seconds in a clip, as the watch's.
const CLIP: u32 = 30;
/// The longest recording, in clips: 2 hours (the Machine takes 245 at most).
const MOST: u32 = 240;
/// A recording whose clips can't go is tried again after this.
const AGAIN: Duration = Duration::from_secs(30);
/// When no other program has had the microphone for this long, the call is over.
const ENDED: Duration = Duration::from_secs(60);
const FOLDER: &str = "recordings";

/// A meeting the Machine says is going on now (its desk.call).
#[derive(Clone, Serialize, Deserialize, Debug, Default, PartialEq)]
pub struct Call {
    pub event: i64,
    pub at: String,
    pub end: String,
    /// '' with notification text off.
    pub title: String,
    /// zoom, meet or teams.
    pub video: String,
    /// The Machine that offered it: its meeting means nothing to another.
    #[serde(skip)]
    pub machine: String,
}

impl Call {
    pub fn of(call: &Value) -> Option<Call> {
        let words = |key: &str, most: usize| call[key].as_str().unwrap_or_default().split_whitespace().collect::<Vec<_>>().join(" ").chars().filter(|c| !c.is_control()).take(most).collect::<String>();
        let event = call["event"].as_i64().filter(|e| *e > 0)?;
        let video = words("video", 10);
        ["zoom", "meet", "teams"].contains(&video.as_str()).then(|| Call { event, at: words("at", 40), end: words("end", 40), title: words("title", 60), video, machine: String::new() })
    }

    /// What it is offered once by: one that is moved is offered again.
    pub fn told(&self) -> String {
        format!("record {} {}", self.event, self.at)
    }
}

/// One recording, as kept in its folder (session.json): what the Machine needs to finish it, and the text of the clips it
/// has already, in case it restarted meanwhile (its wear_meeting_finish takes them).
#[derive(Clone, Serialize, Deserialize, Debug, Default, PartialEq)]
struct Session {
    id: String,
    /// The Machine it was recorded for (its address): it goes there only, never to one signed in later.
    machine: String,
    started_at: String,
    /// Set when it stopped: then it can be finished once every clip went.
    ended_at: Option<String>,
    event: Option<i64>,
    segments: Vec<Segment>,
}

#[derive(Clone, Serialize, Deserialize, Debug, Default, PartialEq)]
struct Segment {
    seq: u32,
    text: String,
    seconds: f64,
}

/// What the robot and the box show (the event "recording").
#[derive(Clone, Serialize, Debug, Default, PartialEq)]
pub struct State {
    /// It can record here.
    pub can: bool,
    pub on: bool,
    pub paused: bool,
    /// Seconds recorded before `since`, and when it went on recording last (ms since 1970), for the page's own clock.
    pub before: f64,
    pub since: u64,
    /// Started from a notification: one with Stop stays while it records (no robot to show it).
    pub notify: bool,
    pub mic_only: bool,
    pub playback_only: bool,
    pub audio_warning: Option<&'static str>,
    pub audio_settings: Option<&'static str>,
    /// Recordings whose clips wait to go to the Machine.
    pub waiting: usize,
    /// Why the last one couldn't start or stopped early: a code the pages put in words.
    pub problem: Option<String>,
    /// Why those that wait didn't go yet: a code, or the Machine's own words.
    pub held: Option<String>,
}

/// The recording under way.
struct Live {
    session: String,
    notify: bool,
    mic_only: bool,
    #[cfg(target_os = "macos")]
    mac_audio: MacAudio,
    stop: Arc<AtomicBool>,
    paused: Arc<AtomicBool>,
    before: f64,
    since: u64,
    done: Arc<Mutex<bool>>,
}

#[cfg(target_os = "macos")]
#[derive(Clone, Copy, Default, PartialEq, Eq)]
struct MacAudio {
    playback_only: bool,
    warning: Option<mac_status::Warning>,
}

static LIVE: Mutex<Option<Live>> = Mutex::new(None);
/// The recording that just ended, or clips that waited, go to the Machine at this moment.
static SENDING: AtomicBool = AtomicBool::new(false);
static PROBLEM: Mutex<Option<String>> = Mutex::new(None);
/// The meeting offered now, and what was offered or turned down this run.
static OFFERED: Mutex<(Option<Call>, Vec<String>)> = Mutex::new((None, Vec::new()));
static SENDER: Mutex<Option<std::thread::Thread>> = Mutex::new(None);

/// It can record on this computer.
pub fn can(saved: &Saved) -> bool {
    available(audio::supported(), pilot().is_some(), saved)
}

fn pilot() -> Option<&'static str> {
    if cfg!(windows) { Some("desktop_record_windows") }
    else if cfg!(target_os = "macos") { Some("desktop_record_mac") }
    else { None }
}

fn available(supported: bool, pilot: bool, saved: &Saved) -> bool {
    supported && (!pilot || saved.machine.is_some() && saved.record_allowed)
}

/// A late answer cannot enable recording for a different sign-in.
fn apply_permission(saved: &mut Saved, machine: &Machine, value: &Value) -> Option<bool> {
    if saved.machine.as_deref() != Some(machine.url.as_str()) || saved.cookie != machine.cookie {
        return None;
    }
    let enabled = value.as_bool() == Some(true);
    Some(std::mem::replace(&mut saved.record_allowed, enabled) != enabled)
}

/// The answer is outside the status delta, so even a missing flag means off (an older Machine).
pub fn permission(app: &AppHandle, machine: &Machine, status: &mut Value) -> bool {
    let value = recording_flag(status, pilot());
    let changed = apply_permission(&mut app.state::<Shared>().saved.lock().unwrap(), machine, &value);
    #[cfg(any(windows, target_os = "macos"))]
    if changed == Some(true) {
        permission_changed(app, false);
    }
    changed.is_some()
}

fn recording_flag(status: &mut Value, key: Option<&str>) -> Value {
    key.and_then(|key| status.as_object_mut()?.remove(key)).unwrap_or_default()
}

#[cfg(any(windows, target_os = "macos"))]
pub fn permission_changed(app: &AppHandle, new_signin: bool) {
    let can = can(&app.state::<Shared>().saved.lock().unwrap());
    let offer = if can {
        None
    } else {
        *PROBLEM.lock().unwrap() = None;
        let mut offered = OFFERED.lock().unwrap();
        if new_signin {
            offered.1.clear();
        }
        offered.0.take()
    };
    later(app, move |app| {
        if let Some(offer) = offer {
            crate::notify::gone(&format!("{OFFER}{}", offer.event));
        }
        if !can {
            crate::speak::forget_record_offers(app);
        }
        tell(app);
        crate::follow_tray(app);
    });
}

fn folder(app: &AppHandle) -> PathBuf {
    app.state::<Shared>().file.with_file_name(FOLDER)
}

fn ms_now() -> u64 {
    SystemTime::now().duration_since(UNIX_EPOCH).map_or(0, |d| d.as_millis() as u64)
}

/// "2026-12-08T13:42:07Z".
fn iso_now() -> String {
    let seconds = SystemTime::now().duration_since(UNIX_EPOCH).map_or(0, |d| d.as_secs());
    format!("{}Z", crate::why::at(seconds).replace(' ', "T"))
}

pub fn state(app: &AppHandle) -> State {
    let can = can(&app.state::<Shared>().saved.lock().unwrap());
    let (mut now, session) = {
        let live = LIVE.lock().unwrap();
        (controls(can, live.as_ref()), live.as_ref().map(|l| l.session.clone()))
    };
    if pilot().is_none() || can {
        now.problem = PROBLEM.lock().unwrap().clone();
    }
    now.held = HELD.lock().unwrap().clone();
    now.waiting = sessions(&folder(app)).iter().filter(|s| Some(&s.id) != session.as_ref()).count();
    now
}

fn controls(can: bool, live: Option<&Live>) -> State {
    match live {
        Some(l) => {
            let state = State { can, on: true, paused: l.paused.load(Ordering::Relaxed), before: l.before, since: l.since, notify: l.notify, mic_only: l.mic_only, ..State::default() };
            #[cfg(target_os = "macos")]
            let state = State {
                playback_only: l.mac_audio.playback_only,
                audio_warning: l.mac_audio.warning.map(mac_status::Warning::code),
                audio_settings: l.mac_audio.warning.map(|w| if w.system_audio() { "system" } else { "mic" }),
                ..state
            };
            state
        }
        None => State { can, ..State::default() },
    }
}

fn tell(app: &AppHandle) {
    let now = state(app);
    for page in ["robot", "box"] {
        let _ = app.emit_to(page, "recording", now.clone());
    }
}

/// With each look: the meeting going on now, to offer once. None while one records, where it can't, or once it was
/// offered or turned down.
pub fn came(call: &Value, machine: &str, can: bool) -> Option<Call> {
    let call = Call::of(call).filter(|_| can && LIVE.lock().unwrap().is_none()).map(|c| Call { machine: machine.to_string(), ..c });
    let (before, first) = {
        let mut offered = OFFERED.lock().unwrap();
        let before = std::mem::replace(&mut offered.0, call.clone());
        let first = call.as_ref().is_some_and(|c| !offered.1.contains(&c.told()));
        if let Some(c) = call.as_ref().filter(|_| first) {
            offered.1.push(c.told());
            if offered.1.len() > 50 {
                offered.1.remove(0);
            }
        }
        (before, first)
    };
    if cfg!(any(windows, target_os = "macos")) {
        if let Some(old) = before.filter(|old| call.as_ref().is_none_or(|c| c.event != old.event)) {
            crate::notify::gone(&format!("{OFFER}{}", old.event));
        }
    }
    call.filter(|_| first)
}

pub fn current_offer(event: i64) -> Option<Call> {
    OFFERED.lock().unwrap().0.clone().filter(|c| c.event == event)
}

/// The offer of this meeting, if it can still be shown or acted on.
pub fn offered(saved: &Saved, event: i64) -> Option<Call> {
    if !can(saved) {
        return None;
    }
    current_offer(event).filter(|c| !cfg!(any(windows, target_os = "macos")) || saved.machine.as_deref() == Some(c.machine.as_str()))
}

/// What an offer's bubble and notification are known by: "rec" and its meeting.
pub const OFFER: &str = "rec";

/// Record or Dismiss, in the bubble or the notification. Dismiss: not offered again (came keeps it as offered).
pub fn answered(app: &AppHandle, event: i64, record: bool, notified: bool) -> Result<(), String> {
    let shared = app.state::<Shared>();
    let call = {
        let saved = shared.saved.lock().unwrap();
        if !can(&saved) {
            return Ok(()); // a notification can still be clicked after it was withdrawn
        }
        offered(&saved, event)
    };
    crate::notify::gone(&format!("{OFFER}{event}"));
    if !record {
        return Ok(());
    }
    // An offer of a meeting that is over starts nothing: one by hand still can
    start(app, Some(call.ok_or("failed")?), notified)
}

/// The person said Record: of the meeting offered, or (None) one by hand.
pub fn start(app: &AppHandle, call: Option<Call>, notify: bool) -> Result<(), String> {
    let shared = app.state::<Shared>();
    let machine = {
        let saved = shared.saved.lock().unwrap();
        if !can(&saved) {
            return Err("record_here".into());
        }
        saved.machine.clone().ok_or("notowner")?
    };
    if cfg!(any(windows, target_os = "macos")) && call.as_ref().is_some_and(|c| c.machine != machine) {
        return Err("failed".into());
    }
    let call = call.filter(|c| c.machine == machine); // offered by a Machine signed out since
    #[cfg(target_os = "macos")]
    return mac_start::start(app, call, notify);
    #[cfg(not(target_os = "macos"))]
    {
        if let Some(job) = prepare(app, call, notify, machine, false)? {
            let here = app.clone();
            std::thread::spawn(move || job.run(&here, capture::run));
        }
        Ok(())
    }
}

struct Job {
    place: PathBuf,
    stop: Arc<AtomicBool>,
    paused: Arc<AtomicBool>,
    done: Arc<Mutex<bool>>,
}

fn prepare(app: &AppHandle, call: Option<Call>, notify: bool, machine: String, mic_only: bool) -> Result<Option<Job>, String> {
    let mut live = LIVE.lock().unwrap();
    if live.is_some() {
        return Ok(None);
    }
    let mut raw = [0u8; 8];
    getrandom::fill(&mut raw).map_err(|e| e.to_string())?;
    let id = format!("desk_{}", raw.iter().map(|b| format!("{b:02x}")).collect::<String>());
    let session = Session { id: id.clone(), machine, started_at: iso_now(), event: call.map(|c| c.event), ..Session::default() };
    let place = folder(app).join(&id);
    private_folder(&place).map_err(|e| e.to_string())?;
    save(&place, &session).map_err(|e| e.to_string())?;
    let (stop, paused, done) = (Arc::new(AtomicBool::new(false)), Arc::new(AtomicBool::new(false)), Arc::new(Mutex::new(false)));
    *live = Some(Live { session: id, notify, mic_only,
        #[cfg(target_os = "macos")]
        mac_audio: MacAudio::default(),
        stop: stop.clone(), paused: paused.clone(), before: 0.0, since: ms_now(), done: done.clone() });
    drop(live);
    *PROBLEM.lock().unwrap() = None;
    tell(app);
    #[cfg(any(windows, target_os = "macos"))]
    later(app, recording_indicator);
    Ok(Some(Job { place, stop, paused, done }))
}

impl Job {
    fn run(self, app: &AppHandle, capture: impl FnOnce(&Path, &AtomicBool, &AtomicBool) -> Result<(), String>) {
        let ended = capture(&self.place, &self.stop, &self.paused);
        *self.done.lock().unwrap() = true;
        #[cfg(windows)]
        let open = ended.as_ref().is_err_and(|problem| matches!(problem.as_str(), "record_mic_privacy" | "record_mic_lost" | "record_mic" | "record_windows_sound"));
        #[cfg(target_os = "macos")]
        let open = ended.as_ref().is_err_and(|problem| matches!(problem.as_str(), "record_mac_mic_privacy" | "record_mic_lost"));
        *PROBLEM.lock().unwrap() = ended.err();
        SENDING.store(true, Ordering::Relaxed); // before it stops being live, until the round that wake() starts is over
        *LIVE.lock().unwrap() = None;
        crate::notify::gone(RECORDING);
        tell(app);
        #[cfg(any(windows, target_os = "macos"))]
        later(app, move |app| {
            recording_indicator(app);
            let can = can(&app.state::<Shared>().saved.lock().unwrap());
            if open && can {
                crate::open(app);
            }
        });
        wake();
    }
}

#[cfg(any(windows, target_os = "macos"))]
fn recording_indicator(app: &AppHandle) {
    #[cfg(target_os = "macos")]
    {
        crate::windows::show_or_not(app);
        crate::windows::place(app); // uncover a peeking robot; put it back after Stop
    }
    crate::follow_tray(app);
}

/// A start from a notification didn't work: the box says why.
pub fn failed(app: &AppHandle, problem: String) {
    *PROBLEM.lock().unwrap() = Some(problem);
    tell(app);
}

pub fn pause(app: &AppHandle, on: bool) {
    if let Some(l) = LIVE.lock().unwrap().as_mut() {
        if l.paused.swap(on, Ordering::Relaxed) != on {
            if on {
                l.before += ms_now().saturating_sub(l.since) as f64 / 1000.0;
            } else {
                l.since = ms_now();
            }
        }
    }
    tell(app);
    #[cfg(target_os = "macos")]
    later(app, crate::follow_tray);
}

pub fn stop(app: &AppHandle) {
    if let Some(l) = LIVE.lock().unwrap().as_ref() {
        l.stop.store(true, Ordering::Relaxed);
    }
    tell(app);
}

/// The app quits: what was recorded is kept, and goes at the next start.
pub fn quitting() {
    let done = LIVE.lock().unwrap().as_ref().map(|l| {
        l.stop.store(true, Ordering::Relaxed);
        l.done.clone()
    });
    if let Some(done) = done {
        let until = Instant::now() + Duration::from_secs(2);
        while !*done.lock().unwrap() && Instant::now() < until {
            std::thread::sleep(Duration::from_millis(50));
        }
    }
}

/// Recordings that wait to go, and their clips, are thrown away.
pub fn discard(app: &AppHandle) {
    let live = LIVE.lock().unwrap().as_ref().map(|l| l.session.clone());
    for s in sessions(&folder(app)) {
        if Some(&s.id) != live.as_ref() {
            let _ = fs::remove_dir_all(folder(app).join(&s.id));
        }
    }
    tell(app);
}

// The pages

#[tauri::command]
pub fn record_state(app: AppHandle) -> State {
    state(&app)
}

/// Record or Dismiss in the robot's bubble.
#[tauri::command]
pub fn record_offered(app: AppHandle, event: i64, record: bool) -> Result<(), String> {
    answered(&app, event, record, false)
}

/// Record a meeting, in the box's menu: the meeting going on now when there is one, else one with no meeting on the calendar.
#[tauri::command]
pub fn record_start(app: AppHandle) -> Result<(), String> {
    manual(&app)
}

pub fn manual(app: &AppHandle) -> Result<(), String> {
    let call = OFFERED.lock().unwrap().0.clone();
    start(app, call, false)
}

#[tauri::command]
pub fn record_pause(app: AppHandle, on: bool) {
    pause(&app, on);
}

#[tauri::command]
pub fn record_stop(app: AppHandle) {
    stop(&app);
}

#[tauri::command]
pub fn record_discard(app: AppHandle) {
    discard(&app);
}

/// A fixed destination, available only from the recording box.
#[tauri::command]
pub fn record_audio_settings(app: AppHandle) -> Result<(), String> {
    #[cfg(windows)]
    {
        let can = can(&app.state::<Shared>().saved.lock().unwrap());
        if can && PROBLEM.lock().unwrap().as_deref() == Some("record_mic_privacy") {
            use tauri_plugin_opener::OpenerExt;
            return app.opener().open_url("ms-settings:privacy-microphone", None::<&str>).map_err(|_| "failed".into());
        }
    }
    #[cfg(target_os = "macos")]
    {
        let playback = LIVE.lock().unwrap().as_ref()
            .and_then(|live| live.mac_audio.warning)
            .map(mac_status::Warning::system_audio);
        if let Some(playback) = playback {
            return mac_start::open_settings(&app, playback);
        }
        if PROBLEM.lock().unwrap().as_deref() == Some("record_mac_mic_privacy") {
            return mac_start::open_settings(&app, false);
        }
    }
    let _ = app;
    Err("failed".into())
}

#[cfg(any(windows, target_os = "macos", test))]
fn tray_item(controls: &State) -> Option<&'static str> {
    if controls.on { Some("stop-recording") } else if controls.can { Some("record") } else { None }
}

#[cfg(any(windows, target_os = "macos"))]
pub fn tray_action(saved: &Saved) -> (Option<&'static str>, bool) {
    let state = controls(can(saved) && saved.machine.is_some(), LIVE.lock().unwrap().as_ref());
    (tray_item(&state), state.paused)
}

#[cfg(any(target_os = "macos", feature = "updates"))]
pub fn active() -> bool { LIVE.lock().unwrap().is_some() }

/// A meeting is being recorded, or finished: the app doesn't put an update in place now (updates.rs). A recording that
/// only waits for a connection, or for its Machine, doesn't count between its tries.
#[cfg(feature = "updates")]
pub fn busy() -> bool { active() || SENDING.load(Ordering::Relaxed) }

// What is kept

/// The recording and the sending both change it: one at a time.
static KEEPING: Mutex<()> = Mutex::new(());

/// The notification that shows while a recording started from one goes on, with Stop.
pub const RECORDING: &str = "recording";

/// Only this person can read what is kept: the folders are 0700, the files 0600.
fn private_folder(place: &Path) -> std::io::Result<()> {
    let mut make = fs::DirBuilder::new();
    make.recursive(true);
    #[cfg(unix)]
    std::os::unix::fs::DirBuilderExt::mode(&mut make, 0o700);
    make.create(place)?;
    #[cfg(unix)]
    for folder in [place, place.parent().unwrap_or(place)] {
        fs::set_permissions(folder, std::os::unix::fs::PermissionsExt::from_mode(0o700))?;
    }
    Ok(())
}

fn private_write(path: &Path, bytes: &[u8]) -> std::io::Result<()> {
    use std::io::Write;
    let mut open = fs::OpenOptions::new();
    open.write(true).create(true).truncate(true);
    #[cfg(unix)]
    std::os::unix::fs::OpenOptionsExt::mode(&mut open, 0o600);
    open.open(path)?.write_all(bytes)
}

fn save(place: &Path, session: &Session) -> std::io::Result<()> {
    let part = place.join("session.json.part");
    private_write(&part, &serde_json::to_vec(session)?)?;
    fs::rename(part, place.join("session.json"))
}

/// Changes what is kept of it, as it is now.
fn update(place: &Path, change: impl FnOnce(&mut Session)) -> std::io::Result<Session> {
    let _one = KEEPING.lock().unwrap_or_else(|e| e.into_inner());
    let mut session = read(place).ok_or_else(|| std::io::Error::other("gone"))?;
    change(&mut session);
    save(place, &session)?;
    Ok(session)
}

fn read(place: &Path) -> Option<Session> {
    serde_json::from_slice(&fs::read(place.join("session.json")).ok()?).ok()
}

/// Those kept, oldest first.
fn sessions(root: &Path) -> Vec<Session> {
    let mut all: Vec<Session> = fs::read_dir(root).into_iter().flatten().flatten().filter_map(|e| read(&e.path())).collect();
    all.sort_by(|a, b| a.started_at.cmp(&b.started_at));
    all
}

/// A clip's file: "00007.wav".
fn clip_name(seq: u32) -> String {
    format!("{seq:05}.wav")
}

/// The clips of a recording still here, in order.
fn clips(place: &Path) -> Vec<u32> {
    let mut all: Vec<u32> = fs::read_dir(place).into_iter().flatten().flatten()
        .filter_map(|e| e.file_name().to_str()?.strip_suffix(".wav")?.parse().ok()).collect();
    all.sort_unstable();
    all
}

/// 16 kHz mono 16-bit PCM as a WAV file.
fn wav(samples: &[i16]) -> Vec<u8> {
    let data = (samples.len() * 2) as u32;
    let mut out = Vec::with_capacity(44 + data as usize);
    out.extend_from_slice(b"RIFF");
    out.extend_from_slice(&(36 + data).to_le_bytes());
    out.extend_from_slice(b"WAVEfmt ");
    out.extend_from_slice(&16u32.to_le_bytes());
    out.extend_from_slice(&1u16.to_le_bytes()); // PCM
    out.extend_from_slice(&1u16.to_le_bytes()); // mono
    out.extend_from_slice(&RATE.to_le_bytes());
    out.extend_from_slice(&(RATE * 2).to_le_bytes());
    out.extend_from_slice(&2u16.to_le_bytes());
    out.extend_from_slice(&16u16.to_le_bytes());
    out.extend_from_slice(b"data");
    out.extend_from_slice(&data.to_le_bytes());
    for s in samples {
        out.extend_from_slice(&s.to_le_bytes());
    }
    out
}

/// The microphone and what the computer plays, as one.
fn mix(into: &mut [i16], other: &[i16]) {
    for (a, b) in into.iter_mut().zip(other) {
        *a = a.saturating_add(*b);
    }
}

/// A clip is written whole, or not at all. The next one's number.
fn write_clip(place: &Path, seq: u32, samples: &[i16]) -> std::io::Result<u32> {
    let part = place.join("clip.part");
    private_write(&part, &wav(samples))?;
    fs::rename(&part, place.join(clip_name(seq)))?;
    wake();
    Ok(seq + 1)
}

// Sending

fn wake() {
    if let Some(sender) = SENDER.lock().unwrap().clone() {
        sender.unpark();
    }
}

/// At the start: sends what waits, now and whenever a clip is written, until the app quits. What couldn't go is tried
/// again after 30 seconds, then less and less often, up to every half hour.
pub fn send(app: &AppHandle) {
    let app = app.clone();
    std::thread::spawn(move || {
        *SENDER.lock().unwrap() = Some(std::thread::current());
        let mut tries = 0;
        loop {
            SENDING.store(true, Ordering::Relaxed);
            let held = round(&app);
            SENDING.store(false, Ordering::Relaxed);
            *HELD.lock().unwrap() = held.clone();
            tell(&app);
            match held {
                None => {
                    tries = 0;
                    std::thread::park();
                }
                Some(_) => {
                    std::thread::park_timeout(AGAIN * 2u32.pow(tries).min(60));
                    tries = (tries + 1).min(6);
                }
            }
        }
    });
}

/// Why what waits didn't go the last time: a code or the Machine's words. The box says it.
static HELD: Mutex<Option<String>> = Mutex::new(None);

/// Sends every clip that waits, and finishes recordings that are over. None when nothing is left to try again, else why.
/// Nothing is deleted before the Machine said it has it.
fn round(app: &AppHandle) -> Option<String> {
    let root = folder(app);
    let all = sessions(&root);
    if all.is_empty() {
        return None;
    }
    let Some(machine) = app.state::<Shared>().machine() else { return Some("notowner".into()) }; // after the next sign-in
    let live = LIVE.lock().unwrap().as_ref().map(|l| l.session.clone());
    let mut held = None;
    for mut session in all {
        if !goes_to(&session, &machine.url) {
            held = Some("record_other".to_string()); // never to another Machine: until that one is signed in again, or Discard
            continue;
        }
        let place = root.join(&session.id);
        // One that was recording when the app stopped is over: its clips are what there is
        let over = session.ended_at.is_some() || Some(&session.id) != live.as_ref();
        let went = sent(&machine, &place, &mut session).and_then(|()| if over { finish(&machine, &mut session) } else { Ok(()) });
        match went {
            Ok(()) if over => {
                let _ = fs::remove_dir_all(&place);
            }
            Ok(()) => {}
            Err(e) => held = Some(e),
        }
    }
    held
}

/// The same Machine at another address (Machine::moved_to): the recordings that wait for it go there.
pub fn moved(app: &AppHandle, from: &str, to: &str) {
    readdress(&folder(app), from, to);
}

fn readdress(root: &Path, from: &str, to: &str) {
    for session in sessions(root).into_iter().filter(|s| goes_to(s, from)) {
        let _ = update(&root.join(&session.id), |kept| kept.machine = to.into());
    }
}

/// Only to the Machine it was recorded for.
fn goes_to(session: &Session, machine: &str) -> bool {
    !session.machine.is_empty() && session.machine == machine
}

/// What the Machine answered, when it says it has it.
fn confirmed(got: Result<Value, String>) -> Result<Value, String> {
    let got = got?;
    if got["ok"] == true {
        return Ok(got);
    }
    Err(if got["pending"] == true { "record_pending".into() } else { got["error"].as_str().unwrap_or("failed").chars().take(300).collect() })
}

/// Its clips that wait, in order. Each is deleted once the Machine has its text: a clip it already had answers the same.
fn sent(machine: &Machine, place: &Path, session: &mut Session) -> Result<(), String> {
    for seq in clips(place) {
        let file = place.join(clip_name(seq));
        let data = fs::read(&file).map_err(|e| e.to_string())?;
        let got = confirmed(machine.meeting_chunk(json!({"session_id": session.id, "seq": seq, "data": STANDARD.encode(&data), "started_at": session.started_at})))?;
        let segment = Segment { seq, text: got["text"].as_str().unwrap_or_default().to_string(), seconds: got["seconds"].as_f64().unwrap_or(CLIP as f64) };
        *session = update(place, |s| {
            s.segments.retain(|s| s.seq != seq);
            s.segments.push(segment);
        }).map_err(|e| e.to_string())?;
        let _ = fs::remove_file(file);
    }
    Ok(())
}

fn finish(machine: &Machine, session: &mut Session) -> Result<(), String> {
    let ended = session.ended_at.clone().unwrap_or_else(iso_now);
    let mut args = json!({"session_id": session.id, "started_at": session.started_at, "ended_at": ended, "segments": session.segments, "via": "desktop"});
    if let Some(event) = session.event {
        args["event_id"] = json!(event);
    }
    confirmed(machine.meeting_finish(args)).map(|_| ())
}

// The sound

/// What is recorded, until it is stopped. Ok when it ended as it should, else why not (a code for the pages).
mod capture {
    use super::*;

    #[cfg(not(target_os = "macos"))]
    pub fn run(place: &Path, stop: &AtomicBool, paused: &AtomicBool) -> Result<(), String> {
        run_with(place, |next| {
            #[cfg(any(target_os = "linux", all(target_os = "windows", target_pointer_width = "64")))]
            {
                let mut sound = audio::Sound::new()?;
                sound.open_microphone()?;
                sound.open_playback();
                record(place, next, stop, paused, sound)
            }
            #[cfg(not(any(target_os = "linux", all(target_os = "windows", target_pointer_width = "64"))))]
            {
                let _ = (next, stop, paused);
                Err("record_here".into())
            }
        })
    }

    #[cfg(target_os = "macos")]
    pub fn ready(app: &AppHandle, place: &Path, stop: &AtomicBool, paused: &AtomicBool, sound: audio::Sound) -> Result<(), String> {
        run_with(place, |next| record(place, next, stop, paused, sound, app))
    }

    #[cfg(target_os = "macos")]
    fn coverage_changed(app: &AppHandle, sources: mac_status::Sources, (warning, show): (Option<mac_status::Warning>, bool)) {
        let changed = {
            let mut live = LIVE.lock().unwrap();
            let Some(live) = live.as_mut() else { return };
            let mic_only = sources.playback != mac_status::Playback::Open;
            let new = MacAudio { playback_only: !sources.mic, warning };
            let old = std::mem::replace(&mut live.mac_audio, new);
            let was_mic_only = std::mem::replace(&mut live.mic_only, mic_only);
            old != new || was_mic_only != mic_only
        };
        if changed {
            tell(app);
        }
        if show {
            later(app, |app| {
                if !crate::windows::box_open(app) {
                    crate::open(app);
                }
            });
        }
    }

    fn run_with(place: &Path, record: impl FnOnce(&mut u32) -> Result<(), String>) -> Result<(), String> {
        let mut clips = 0;
        let ended = record(&mut clips);
        if clips == 0 {
            let _ = fs::remove_dir_all(place); // nothing was recorded
        } else {
            let _ = update(place, |s| s.ended_at = Some(iso_now()));
        }
        ended
    }

    /// Mac and Windows need a full minute of known inactivity. Linux keeps its previous last-seen rule.
    #[derive(Default)]
    pub(super) struct CallEnd {
        last_seen: Option<Instant>,
        quiet_since: Option<Instant>,
    }

    impl CallEnd {
        pub(super) fn observed(&mut self, at: Instant, others: Option<bool>, continuous: bool) -> bool {
            match others {
                Some(true) => {
                    self.last_seen = Some(at);
                    self.quiet_since = None;
                    false
                }
                Some(false) if self.last_seen.is_some() && continuous =>
                    at.duration_since(*self.quiet_since.get_or_insert(at)) >= ENDED,
                Some(false) => self.last_seen.is_some_and(|seen| at.duration_since(seen) >= ENDED),
                None => {
                    self.quiet_since = None;
                    false
                }
            }
        }
    }

    #[cfg(any(target_os = "linux", target_os = "macos", all(target_os = "windows", target_pointer_width = "64")))]
    fn record(place: &Path, next: &mut u32, stop: &AtomicBool, paused: &AtomicBool, mut sound: audio::Sound,
              #[cfg(target_os = "macos")] app: &AppHandle) -> Result<(), String> {
        use audio::STEP;
        let (mut clip, mut heard, mut other) = (Vec::with_capacity((RATE * CLIP) as usize), vec![0i16; STEP], vec![0i16; STEP]);
        let mut looked = Instant::now();
        let mut call_end = CallEnd::default();
        let mut problem = None;
        #[cfg(target_os = "macos")]
        let mut coverage = mac_status::Coverage::new(sound.sources().playback);
        while !stop.load(Ordering::Relaxed) {
            let input = sound.read(&mut heard, &mut other);
            let recording = !paused.load(Ordering::Relaxed);
            match input {
                Ok(played) => {
                    #[cfg(target_os = "macos")]
                    let played = {
                        coverage_changed(app, played, coverage.observe(played, recording, &other));
                        played.playback == mac_status::Playback::Open
                    };
                    if played {
                        mix(&mut heard, &other);
                    }
                }
                Err(error) => {
                    if cfg!(target_os = "linux") {
                        return Err(error.into());
                    }
                    problem = Some(error);
                    break; // keep the part before a lost microphone on Windows or Mac
                }
            }
            if recording {
                clip.extend_from_slice(&heard);
            }
            if clip.len() >= (RATE * CLIP) as usize {
                *next = write_clip(place, *next, &clip).map_err(|_| "record_disk")?;
                clip.clear();
                if *next >= MOST {
                    return Err("record_long".into());
                }
            }
            // Whether the call is over: another program had the microphone, and none has for a while
            if looked.elapsed() >= Duration::from_secs(5) {
                looked = Instant::now();
                if call_end.observed(looked, sound.others(), cfg!(any(windows, target_os = "macos"))) {
                    break;
                }
            }
        }
        if clip.len() >= (RATE / 3) as usize {
            *next = write_clip(place, *next, &clip).map_err(|_| "record_disk")?;
        }
        problem.map_or(Ok(()), |error| Err(error.into()))
    }

}

/// After a start: what waits goes (send), and the pages know the state.
pub fn started(app: &AppHandle) {
    send(app);
    later(app, tell);
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn unknown_input_users_never_count_toward_the_end_of_a_call() {
        let mut call = capture::CallEnd::default();
        let begin = Instant::now();
        let at = |s| begin + Duration::from_secs(s);
        assert!(!call.observed(at(0), Some(false), true));
        assert!(!call.observed(at(60), Some(false), true)); // no other user was ever seen
        assert!(!call.observed(at(65), Some(true), true));
        assert!(!call.observed(at(70), Some(false), true));
        assert!(!call.observed(at(125), None, true)); // an unavailable device or incomplete process list
        assert!(!call.observed(at(130), Some(false), true));
        assert!(!call.observed(at(185), Some(false), true));
        assert!(call.observed(at(190), Some(false), true));
    }

    #[test]
    fn a_clip_is_a_wav_of_16_khz_mono() {
        let out = wav(&[0, 1, -1, i16::MAX]);
        assert_eq!(out.len(), 44 + 8);
        assert_eq!(&out[..4], b"RIFF");
        assert_eq!(u32::from_le_bytes(out[4..8].try_into().unwrap()), 36 + 8);
        assert_eq!(u32::from_le_bytes(out[24..28].try_into().unwrap()), 16_000);
        assert_eq!(u16::from_le_bytes(out[22..24].try_into().unwrap()), 1);
        assert_eq!(&out[36..40], b"data");
        assert_eq!(i16::from_le_bytes(out[50..52].try_into().unwrap()), i16::MAX);
    }

    #[test]
    fn two_sounds_mix_without_wrapping() {
        let mut a = vec![100, i16::MAX - 5, i16::MIN + 5, -3];
        mix(&mut a, &[1, 100, -100, 3]);
        assert_eq!(a, vec![101, i16::MAX, i16::MIN, 0]);
    }

    #[test]
    fn only_a_known_call_is_offered_and_its_words_are_plain() {
        let call = Call::of(&json!({"event": 7, "at": "2026-12-08T10:00:00+00:00", "end": "2026-12-08T11:00:00+00:00", "title": "  Pilot\nreview\u{7}  ", "video": "meet"})).unwrap();
        assert_eq!((call.event, call.title.as_str(), call.video.as_str()), (7, "Pilot review", "meet"));
        assert_eq!(call.told(), "record 7 2026-12-08T10:00:00+00:00");
        for bad in [json!({"event": 7, "video": "skype"}), json!({"event": 0, "video": "zoom"}), json!({"event": "7", "video": "zoom"}), Value::Null] {
            assert_eq!(Call::of(&bad), None);
        }
    }

    #[test]
    fn kept_recordings_and_their_clips_come_back_in_order() {
        let root = std::env::temp_dir().join(format!("record-{}", std::process::id()));
        let _ = fs::remove_dir_all(&root);
        for (id, at) in [("desk_b", "2026-12-08T10:00:00Z"), ("desk_a", "2026-12-08T09:00:00Z")] {
            let place = root.join(id);
            fs::create_dir_all(&place).unwrap();
            private_folder(&place).unwrap();
            save(&place, &Session { id: id.into(), started_at: at.into(), ..Session::default() }).unwrap();
            let next = write_clip(&place, 0, &[1, 2]).unwrap();
            assert_eq!(write_clip(&place, next, &[3]).unwrap(), 2);
            #[cfg(unix)]
            {
                use std::os::unix::fs::PermissionsExt;
                let mode = |p: &Path| fs::metadata(p).unwrap().permissions().mode() & 0o777;
                assert_eq!((mode(&place), mode(&root), mode(&place.join("00000.wav")), mode(&place.join("session.json"))), (0o700, 0o700, 0o600, 0o600));
            }
        }
        fs::create_dir_all(root.join("junk")).unwrap();
        let all = sessions(&root);
        assert_eq!(all.iter().map(|s| s.id.as_str()).collect::<Vec<_>>(), ["desk_a", "desk_b"]);
        assert_eq!(clips(&root.join("desk_a")), [0, 1]);
        assert!(!root.join("desk_a").join("clip.part").exists());
        let _ = fs::remove_dir_all(&root);
    }

    /// By hand, on a Linux desktop with sound: `cargo test -- --ignored sound_comes`. Reads a moment of what the computer
    /// plays (not the microphone) and keeps nothing.
    #[cfg(target_os = "linux")]
    #[test]
    #[ignore]
    fn sound_comes_from_libpulse_simple() {
        let pulse = audio::pulse::Pulse::load().expect("libpulse-simple.so.0");
        assert!(pulse.open(Some(c"no-such-source"), "Test").is_none()); // a source that isn't there: no stream, and no abort
        let played = pulse.open(Some(c"@DEFAULT_MONITOR@"), "Test").expect("a monitor source");
        let mut heard = vec![0i16; 1600];
        assert!(pulse.read(&played, &mut heard).is_some());
    }

    #[test]
    fn a_recording_goes_only_to_the_machine_it_was_made_for() {
        let s = Session { id: "desk_a".into(), machine: "https://a.example/".into(), ..Session::default() };
        assert!(goes_to(&s, "https://a.example/"));
        assert!(!goes_to(&s, "https://b.example/"));
        assert!(!goes_to(&Session::default(), ""));
    }

    #[test]
    fn what_waits_goes_with_a_machine_that_moved() {
        let root = std::env::temp_dir().join(format!("machine-desktop-moved-{}", std::process::id()));
        for (id, machine) in [("desk_a", "https://old.example/"), ("desk_b", "https://other.example/")] {
            fs::create_dir_all(root.join(id)).unwrap();
            save(&root.join(id), &Session { id: id.into(), machine: machine.into(), started_at: id.into(), ..Default::default() }).unwrap();
        }
        readdress(&root, "https://old.example/", "https://new.example/");
        assert_eq!(sessions(&root).iter().map(|s| s.machine.as_str()).collect::<Vec<_>>(), ["https://new.example/", "https://other.example/"]);
        fs::remove_dir_all(root).unwrap();
    }

    #[test]
    fn nothing_counts_as_sent_unless_the_machine_says_ok() {
        assert!(confirmed(Ok(json!({"ok": true, "text": "hi"}))).is_ok());
        assert_eq!(confirmed(Ok(json!({"ok": false, "pending": true}))), Err("record_pending".into()));
        assert_eq!(confirmed(Ok(json!({}))), Err("failed".into()));
        assert_eq!(confirmed(Ok(json!({"ok": false, "error": "The database is busy."}))), Err("The database is busy.".into()));
        assert_eq!(confirmed(Err("unreachable".into())), Err("unreachable".into()));
    }

    #[test]
    fn an_offer_of_another_machine_records_without_its_meeting() {
        let value = json!({"event": 9, "at": "x", "video": "zoom"});
        assert!(came(&value, "https://a.example/", false).is_none());
        assert!(current_offer(9).is_none());
        let call = came(&value, "https://a.example/", true).unwrap();
        assert_eq!(call.machine, "https://a.example/");
    }

    #[test]
    fn the_recording_pilot_waits_for_the_current_machines_explicit_permission() {
        let a = Machine { url: "https://a.example/".into(), cookie: None };
        let b = Machine { url: "https://b.example/".into(), cookie: None };
        let mut saved = Saved::default();
        let allowed = |s: &Saved| available(true, true, s);
        assert!(!allowed(&saved));
        saved.set_machine(Some(a.clone()));
        assert!(!allowed(&saved));
        for key in ["desktop_record_windows", "desktop_record_mac"] {
            for (flag, enabled) in [(json!("true"), false), (json!(true), true), (json!(false), false),
                                    (json!(true), true), (Value::Null, false), (json!(true), true)] {
                let mut status = json!({"call": {"event": 1}});
                if !flag.is_null() {
                    status[key] = flag; // Old Machine: call data may be present without a permission.
                }
                let flag = recording_flag(&mut status, Some(key));
                assert!(apply_permission(&mut saved, &a, &flag).is_some());
                assert_eq!(status, json!({"call": {"event": 1}}));
                assert_eq!(allowed(&saved), enabled);
                assert!(available(true, false, &saved)); // Linux
                assert!(!available(false, true, &saved)); // no supported audio
            }
        }
        let restarted: Saved = serde_json::from_value(serde_json::to_value(&saved).unwrap()).unwrap();
        assert!(!available(true, true, &restarted));
        saved.set_machine(Some(b.clone()));
        assert_eq!(apply_permission(&mut saved, &a, &json!(true)), None);
        assert!(!allowed(&saved));
        apply_permission(&mut saved, &b, &json!(true)).unwrap();
        assert!(allowed(&saved));
        saved.set_machine(None);
        assert_eq!(apply_permission(&mut saved, &b, &json!(true)), None);
        assert!(!allowed(&saved));
        assert!(available(true, false, &saved));
    }

    #[test]
    fn turning_off_a_recording_pilot_leaves_stop_for_a_live_clip() {
        let machine = Machine { url: "https://a.example/".into(), cookie: None };
        let mut saved = Saved::default();
        saved.set_machine(Some(machine.clone()));
        let live = Live { session: "desk_a".into(), notify: true, mic_only: false, stop: Arc::default(), paused: Arc::default(),
                          #[cfg(target_os = "macos")]
                          mac_audio: MacAudio::default(),
                          before: 0., since: 1, done: Arc::default() };
        let can = |saved: &Saved| available(true, true, saved);
        assert_eq!(tray_item(&controls(can(&saved), None)), None);
        apply_permission(&mut saved, &machine, &json!(true)).unwrap();
        assert_eq!(tray_item(&controls(can(&saved), None)), Some("record"));
        assert_eq!(tray_item(&controls(can(&saved), Some(&live))), Some("stop-recording"));
        apply_permission(&mut saved, &machine, &json!(false)).unwrap();
        let rec = controls(can(&saved), Some(&live));
        assert_eq!((rec.can, rec.on, rec.notify), (false, true, true));
        assert!(!live.stop.load(Ordering::Relaxed));
        assert_eq!(tray_item(&rec), Some("stop-recording"));
        assert_eq!(tray_item(&controls(can(&saved), None)), None);
    }

    #[cfg(target_os = "linux")]
    #[test]
    fn the_call_is_over_when_only_this_app_records() {
        use audio::other_users;
        let own = 4242;
        let ours = json!({"source": 57, "properties": {"application.process.id": "4242"}});
        let zoom = json!({"source": 57, "properties": {"application.process.id": "77", "application.name": "ZOOM VoiceEngine"}});
        let meter = json!({"source": 61, "properties": {"application.process.id": "88", "stream.capture.sink": "true"}});
        assert!(other_users(&[ours.clone(), zoom], own));
        assert!(!other_users(&[ours, meter], own));
        assert!(!other_users(&[], own));
    }
}
