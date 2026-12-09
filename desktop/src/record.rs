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
//! had the microphone and none has had it for a minute (Linux: PulseAudio's or PipeWire's list of who records). Linux
//! only for now: the sound comes from libpulse-simple, there on any desktop with PulseAudio or PipeWire, loaded when a
//! recording starts.
#![cfg_attr(not(target_os = "linux"), allow(dead_code))]
use crate::machine::Machine;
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
    stop: Arc<AtomicBool>,
    paused: Arc<AtomicBool>,
    before: f64,
    since: u64,
    done: Arc<Mutex<bool>>,
}

static LIVE: Mutex<Option<Live>> = Mutex::new(None);
static PROBLEM: Mutex<Option<String>> = Mutex::new(None);
/// The meeting offered now, and what was offered or turned down this run.
static OFFERED: Mutex<(Option<Call>, Vec<String>)> = Mutex::new((None, Vec::new()));
static SENDER: Mutex<Option<std::thread::Thread>> = Mutex::new(None);

/// It can record on this computer.
pub fn can() -> bool {
    cfg!(target_os = "linux")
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
    let now = LIVE.lock().unwrap().as_ref().map(|l| (l.session.clone(), l.paused.load(Ordering::Relaxed), l.before, l.since, l.notify));
    let problem = PROBLEM.lock().unwrap().clone();
    let held = HELD.lock().unwrap().clone();
    let waiting = sessions(&folder(app)).iter().filter(|s| now.as_ref().is_none_or(|l| l.0 != s.id)).count();
    match now {
        Some((_, paused, before, since, notify)) => State { can: can(), on: true, paused, before, since, notify, waiting, problem, held },
        None => State { can: can(), waiting, problem, held, ..State::default() },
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
pub fn came(call: &Value, machine: &str) -> Option<Call> {
    let call = Call::of(call).filter(|_| can() && LIVE.lock().unwrap().is_none()).map(|c| Call { machine: machine.to_string(), ..c });
    let mut offered = OFFERED.lock().unwrap();
    offered.0 = call.clone();
    let call = call.filter(|c| !offered.1.contains(&c.told()))?;
    offered.1.push(call.told());
    if offered.1.len() > 50 {
        offered.1.remove(0);
    }
    Some(call)
}

/// The offer of this meeting, if it is still the one going on (Record in the bubble or the notification).
pub fn offered(event: i64) -> Option<Call> {
    OFFERED.lock().unwrap().0.clone().filter(|c| c.event == event)
}

/// What an offer's bubble and notification are known by: "rec" and its meeting.
pub const OFFER: &str = "rec";

/// Record or Dismiss, in the bubble or the notification. Dismiss: not offered again (came keeps it as offered).
pub fn answered(app: &AppHandle, event: i64, record: bool, notified: bool) -> Result<(), String> {
    crate::notify::gone(&format!("{OFFER}{event}"));
    if !record {
        return Ok(());
    }
    // An offer of a meeting that is over starts nothing: one by hand still can
    let call = offered(event).ok_or("failed")?;
    start(app, Some(call), notified)
}

/// The person said Record: of the meeting offered, or (None) one by hand.
pub fn start(app: &AppHandle, call: Option<Call>, notify: bool) -> Result<(), String> {
    if !can() {
        return Err("record_here".into());
    }
    let machine = app.state::<Shared>().machine().ok_or("notowner")?.url;
    let call = call.filter(|c| c.machine == machine); // offered by a Machine signed out since
    let mut live = LIVE.lock().unwrap();
    if live.is_some() {
        return Ok(());
    }
    let mut raw = [0u8; 8];
    getrandom::fill(&mut raw).map_err(|e| e.to_string())?;
    let id = format!("desk_{}", raw.iter().map(|b| format!("{b:02x}")).collect::<String>());
    let session = Session { id: id.clone(), machine, started_at: iso_now(), event: call.map(|c| c.event), ..Session::default() };
    let place = folder(app).join(&id);
    private_folder(&place).map_err(|e| e.to_string())?;
    save(&place, &session).map_err(|e| e.to_string())?;
    let (stop, paused, done) = (Arc::new(AtomicBool::new(false)), Arc::new(AtomicBool::new(false)), Arc::new(Mutex::new(false)));
    *live = Some(Live { session: id, notify, stop: stop.clone(), paused: paused.clone(), before: 0.0, since: ms_now(), done: done.clone() });
    drop(live);
    *PROBLEM.lock().unwrap() = None;
    let here = app.clone();
    std::thread::spawn(move || {
        let ended = capture::run(&place, &stop, &paused);
        *done.lock().unwrap() = true;
        *LIVE.lock().unwrap() = None;
        *PROBLEM.lock().unwrap() = ended.err();
        crate::notify::gone(RECORDING);
        tell(&here);
        wake();
    });
    tell(app);
    Ok(())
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
    let call = OFFERED.lock().unwrap().0.clone();
    start(&app, call, false)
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
            let held = round(&app);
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

    pub fn run(place: &Path, stop: &AtomicBool, paused: &AtomicBool) -> Result<(), String> {
        #[cfg(target_os = "linux")]
        let (ended, clips) = {
            let mut next = 0;
            (record(place, &mut next, stop, paused), next)
        };
        #[cfg(not(target_os = "linux"))]
        let (ended, clips) = {
            let _ = (stop, paused);
            (Err("record_here".to_string()), 0)
        };
        if clips == 0 {
            let _ = fs::remove_dir_all(place); // nothing was recorded
        } else {
            let _ = update(place, |s| s.ended_at = Some(iso_now()));
        }
        ended
    }

    /// A tenth of a second, as read at a time.
    #[cfg(target_os = "linux")]
    const STEP: usize = (RATE / 10) as usize;

    #[cfg(target_os = "linux")]
    fn record(place: &Path, next: &mut u32, stop: &AtomicBool, paused: &AtomicBool) -> Result<(), String> {
        let pulse = pulse::Pulse::load().ok_or("record_sound")?;
        let mic = pulse.open(None, "Microphone").ok_or("record_mic")?;
        let played = pulse.open(Some(c"@DEFAULT_MONITOR@"), "Meeting sound"); // without it, the microphone alone
        let (mut clip, mut heard, mut other) = (Vec::with_capacity((RATE * CLIP) as usize), vec![0i16; STEP], vec![0i16; STEP]);
        let (mut users, mut looked, mut someone, mut last_seen) = (users::Users::new(), Instant::now(), false, Instant::now());
        while !stop.load(Ordering::Relaxed) {
            pulse.read(&mic, &mut heard).ok_or("record_mic")?;
            if let Some(played) = &played {
                if pulse.read(played, &mut other).is_some() {
                    mix(&mut heard, &other);
                }
            }
            if !paused.load(Ordering::Relaxed) {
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
                match users.others() {
                    Some(true) => (someone, last_seen) = (true, Instant::now()),
                    Some(false) if someone && last_seen.elapsed() >= ENDED => break,
                    _ => {}
                }
            }
        }
        if clip.len() >= (RATE / 3) as usize {
            *next = write_clip(place, *next, &clip).map_err(|_| "record_disk")?;
        }
        Ok(())
    }

    /// libpulse-simple, loaded when a recording starts: PulseAudio's, or PipeWire's stand-in for it.
    #[cfg(target_os = "linux")]
    pub mod pulse {
        use std::ffi::{c_char, c_int, c_void, CStr};

        #[repr(C)]
        struct Spec {
            format: c_int,
            rate: u32,
            channels: u8,
        }

        #[repr(C)]
        struct Buffer {
            maxlength: u32,
            tlength: u32,
            prebuf: u32,
            minreq: u32,
            fragsize: u32,
        }

        const RECORD: c_int = 2; // PA_STREAM_RECORD
        const S16LE: c_int = 3; // PA_SAMPLE_S16LE

        type New = unsafe extern "C" fn(*const c_char, *const c_char, c_int, *const c_char, *const c_char, *const Spec, *const c_void, *const Buffer, *mut c_int) -> *mut c_void;
        type Read = unsafe extern "C" fn(*mut c_void, *mut c_void, usize, *mut c_int) -> c_int;
        type Free = unsafe extern "C" fn(*mut c_void);

        pub struct Pulse {
            new: New,
            read: Read,
            free: Free,
            _lib: libloading::Library,
        }

        pub struct Stream(*mut c_void, Free);

        impl Drop for Stream {
            fn drop(&mut self) {
                unsafe { (self.1)(self.0) }
            }
        }

        impl Pulse {
            pub fn load() -> Option<Pulse> {
                // SAFETY: a system library with a stable C interface; the symbols are taken with their documented types
                unsafe {
                    let lib = libloading::Library::new("libpulse-simple.so.0").ok()?;
                    let new = *lib.get::<New>(b"pa_simple_new\0").ok()?;
                    let read = *lib.get::<Read>(b"pa_simple_read\0").ok()?;
                    let free = *lib.get::<Free>(b"pa_simple_free\0").ok()?;
                    Some(Pulse { new, read, free, _lib: lib })
                }
            }

            /// A recording stream of 16 kHz mono 16-bit: from the default microphone (None) or a source it names.
            pub fn open(&self, source: Option<&CStr>, what: &str) -> Option<Stream> {
                let spec = Spec { format: S16LE, rate: super::RATE, channels: 1 };
                let buffer = Buffer { maxlength: u32::MAX, tlength: u32::MAX, prebuf: u32::MAX, minreq: u32::MAX, fragsize: super::STEP as u32 * 2 };
                let what = std::ffi::CString::new(what).ok()?;
                let mut error = 0;
                // SAFETY: every pointer is valid for the call; the stream is freed once (Stream's drop)
                let made = unsafe { (self.new)(std::ptr::null(), c"The Machine".as_ptr(), RECORD, source.map_or(std::ptr::null(), CStr::as_ptr), what.as_ptr(), &spec, std::ptr::null(), &buffer, &mut error) };
                (!made.is_null()).then(|| Stream(made, self.free)) // never one of null: freeing that aborts
            }

            /// Fills it, waiting for the sound as it comes.
            pub fn read(&self, stream: &Stream, into: &mut [i16]) -> Option<()> {
                let mut error = 0;
                // SAFETY: into is valid for its length in bytes
                let done = unsafe { (self.read)(stream.0, into.as_mut_ptr().cast(), std::mem::size_of_val(into), &mut error) };
                (done == 0).then_some(())
            }
        }
    }

    /// Who else records from a microphone now: pactl's list of recording streams (PulseAudio, and PipeWire's pipewire-pulse).
    #[cfg(target_os = "linux")]
    mod users {
        use std::process::{Command, Stdio};

        pub struct Users {
            works: bool,
        }

        impl Users {
            pub fn new() -> Users {
                Users { works: true }
            }

            /// Whether a program other than this one records, or None when that can't be known here.
            pub fn others(&mut self) -> Option<bool> {
                if !self.works {
                    return None;
                }
                let out = Command::new("pactl").args(["-f", "json", "list", "source-outputs"]).stdin(Stdio::null()).stderr(Stdio::null()).output().ok();
                let all: Option<serde_json::Value> = out.filter(|o| o.status.success()).and_then(|o| serde_json::from_slice(&o.stdout).ok());
                let Some(serde_json::Value::Array(all)) = all else {
                    self.works = false;
                    return None;
                };
                Some(super::super::other_users(&all, std::process::id()))
            }
        }
    }
}

/// Of pactl's recording streams: whether one is another program's, not one of this one's (by its process).
fn other_users(streams: &[Value], own: u32) -> bool {
    streams.iter().any(|s| {
        let p = &s["properties"];
        let pid = p["application.process.id"].as_str().and_then(|p| p.parse::<u32>().ok()).or_else(|| p["application.process.id"].as_u64().map(|p| p as u32));
        let monitor = p["stream.capture.sink"] == "true"; // a level meter of what plays, not a microphone
        pid != Some(own) && !monitor
    })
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
        let pulse = capture::pulse::Pulse::load().expect("libpulse-simple.so.0");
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
    fn nothing_counts_as_sent_unless_the_machine_says_ok() {
        assert!(confirmed(Ok(json!({"ok": true, "text": "hi"}))).is_ok());
        assert_eq!(confirmed(Ok(json!({"ok": false, "pending": true}))), Err("record_pending".into()));
        assert_eq!(confirmed(Ok(json!({}))), Err("failed".into()));
        assert_eq!(confirmed(Ok(json!({"ok": false, "error": "The database is busy."}))), Err("The database is busy.".into()));
        assert_eq!(confirmed(Err("unreachable".into())), Err("unreachable".into()));
    }

    #[test]
    fn an_offer_of_another_machine_records_without_its_meeting() {
        let call = came(&json!({"event": 9, "at": "x", "video": "zoom"}), "https://a.example/");
        assert_eq!(call.map(|c| c.machine), if can() { Some("https://a.example/".to_string()) } else { None });
    }

    #[test]
    fn the_call_is_over_when_only_this_app_records() {
        let own = 4242;
        let ours = json!({"source": 57, "properties": {"application.process.id": "4242"}});
        let zoom = json!({"source": 57, "properties": {"application.process.id": "77", "application.name": "ZOOM VoiceEngine"}});
        let meter = json!({"source": 61, "properties": {"application.process.id": "88", "stream.capture.sink": "true"}});
        assert!(other_users(&[ours.clone(), zoom], own));
        assert!(!other_users(&[ours, meter], own));
        assert!(!other_users(&[], own));
    }
}
