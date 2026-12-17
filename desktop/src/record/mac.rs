//! AVAudioEngine input and a Core Audio process tap on macOS 14.4 or later.
use super::mac_clock::{fits, frames, gap, mono, Gap, PACKET};
use super::timeline::Track;
use super::{RATE, STEP};
use crate::record::mac_status::{reopen, retry_silent_tap, Playback, Sources};
use std::ffi::{c_int, c_void};
use std::sync::atomic::{AtomicBool, AtomicU64, Ordering::Relaxed};
use std::sync::{mpsc, Arc, Mutex};
use std::time::{Duration, Instant};

const LOOK: Duration = Duration::from_secs(1);
const GONE: Duration = Duration::from_secs(5);
const LATENCY: u64 = (RATE / 5) as u64;

type Samples = extern "C" fn(*mut c_void, *const f32, u32, u32, f64, u64);
type Reclaim = extern "C" fn(*mut c_void);

extern "C" {
    fn machine_mac_mic_permission(ctx: *mut c_void, done: extern "C" fn(*mut c_void, bool));
    fn machine_mac_mic_allowed() -> bool;
    fn machine_mac_can_tap() -> bool;
    fn machine_mac_mic(ctx: *mut c_void, release: Reclaim, samples: Samples) -> *mut c_void;
    fn machine_mac_playback(ctx: *mut c_void, release: Reclaim, samples: Samples, denied: *mut bool, aggregate: *mut u32, probe: bool) -> *mut c_void;
    fn machine_mac_playback_alive(aggregate: u32) -> bool;
    fn machine_mac_close(stream: *mut c_void);
    fn machine_mac_default(input: bool, rate: *mut f64) -> u32;
    fn machine_mac_other_inputs(recording: bool) -> c_int;
    fn machine_mac_clock(continuous: bool) -> u64;
}

pub(in crate::record) fn supported() -> bool {
    unsafe { machine_mac_can_tap() } // before 14.4 neither the other side nor the end of the call can be known
}

pub(in crate::record) fn authorize_mic() -> bool {
    extern "C" fn answer(ctx: *mut c_void, allowed: bool) {
        let tx = unsafe { Box::from_raw(ctx.cast::<mpsc::Sender<bool>>()) };
        let _ = tx.send(allowed);
    }
    let (tx, rx) = mpsc::channel::<bool>();
    unsafe { machine_mac_mic_permission(Box::into_raw(Box::new(tx)).cast(), answer) };
    rx.recv().unwrap_or(false)
}

fn nanos(continuous: bool) -> u64 {
    unsafe { machine_mac_clock(continuous) }
}

fn default_device(input: bool) -> (u32, f64) {
    let mut rate = 0.;
    let id = unsafe { machine_mac_default(input, &mut rate) };
    (id, rate)
}

struct Capture {
    // No samples are kept until the recording takes the stream.
    armed: AtomicBool,
    last_packet: AtomicU64,
    track: Mutex<Track>,
}

extern "C" fn samples(ctx: *mut c_void, data: *const f32, count: u32, stride: u32, rate: f64, ns: u64) {
    let (count, stride) = (count as usize, stride as usize);
    if !fits(count, stride, rate) {
        return;
    }
    // The native block owns an Arc for ctx and the SDK's sample buffer for the duration of this call.
    let capture = unsafe { &*ctx.cast::<Capture>() };
    let data = unsafe { std::slice::from_raw_parts(data, (count - 1) * stride + 1) };
    capture.last_packet.store(nanos(false), Relaxed);
    if !capture.armed.load(Relaxed) {
        return;
    }
    // The audio callback never waits for the consumer and does not allocate.
    if let Ok(mut track) = capture.track.try_lock() {
        let mut block = [0; PACKET + 1];
        let (at, count) = mono(ns, rate, data, stride, &mut block);
        track.put(at, &block[..count]);
    }
}

extern "C" fn release(ctx: *mut c_void) {
    drop(unsafe { Arc::from_raw(ctx.cast::<Capture>()) });
}

/// A device being opened: that can take a second (Bluetooth), and the other side is recorded meanwhile. When nobody waits
/// for it any more, its thread closes what it opened.
type Opening = mpsc::Receiver<Result<Stream, bool>>;

struct Stream {
    native: *mut c_void,
    capture: Arc<Capture>,
    aggregate: u32,
}

// SAFETY: Core Audio and AVAudioEngine may be closed on another thread than the one that opened them; one owner does it.
unsafe impl Send for Stream {}

impl Stream {
    /// Closes `old` first, if given, as a headset may not open twice.
    fn opening(mic: bool, old: Option<Stream>) -> Opening {
        let (tx, rx) = mpsc::channel();
        std::thread::spawn(move || {
            drop(old);
            let _ = tx.send(Self::open(mic));
        });
        rx
    }

    fn open(mic: bool) -> Result<Self, bool> {
        let capture = Arc::new(Capture {
            armed: AtomicBool::new(false),
            last_packet: AtomicU64::new(0), track: Mutex::new(Track::new(0)),
        });
        let ctx = Arc::into_raw(capture.clone()).cast_mut().cast();
        let mut denied = false;
        let mut aggregate = 0;
        let native = unsafe {
            if mic { machine_mac_mic(ctx, release, samples) }
            else { machine_mac_playback(ctx, release, samples, &mut denied, &mut aggregate, false) }
        };
        if native.is_null() { Err(denied) } else { Ok(Self { native, capture, aggregate }) }
    }

    fn recent(&self) -> bool {
        let last = self.capture.last_packet.load(Relaxed);
        last != 0 && nanos(false).saturating_sub(last) < LOOK.as_nanos() as u64
    }

    fn arm(&self, cursor: u64) {
        self.capture.track.lock().unwrap().reset(cursor);
        self.capture.armed.store(true, Relaxed);
    }

    fn take(&self, into: &mut [i16]) {
        self.capture.track.lock().unwrap().take(into);
    }
}

impl Drop for Stream {
    fn drop(&mut self) {
        unsafe { machine_mac_close(self.native) };
    }
}

pub(in crate::record) struct Sound {
    mic: Option<Stream>,
    played: Option<Stream>,
    opening_mic: Option<Opening>,
    opening_playback: Option<Opening>,
    mic_opened: Instant,
    playback_opened: Instant,
    playback: Playback,
    mic_device: (u32, f64),
    output_device: (u32, f64),
    cursor: u64,
    slept: u64,
    look_at: Instant,
    last_mic: Option<Instant>,
    unknown_until: Instant,
    started: Instant,
    /// The computer's sound came through at least once.
    heard: bool,
}

impl Sound {
    pub fn new() -> Self {
        let now = Instant::now();
        Self {
            mic: None, played: None, opening_mic: None, opening_playback: None, mic_opened: now, playback_opened: now,
            playback: Playback::Missing, mic_device: (0, 0.), output_device: (0, 0.), cursor: frames(nanos(false)),
            slept: nanos(true).saturating_sub(nanos(false)), look_at: now + LOOK,
            last_mic: None, unknown_until: now, started: now, heard: false,
        }
    }

    pub fn open_playback(&mut self) -> Playback {
        self.output_device = default_device(false);
        if self.output_device.0 != 0 {
            self.playback_came(Stream::open(false));
        }
        self.playback
    }

    fn playback_came(&mut self, came: Result<Stream, bool>) {
        self.playback_opened = Instant::now();
        match came {
            Ok(tap) => {
                tap.arm(self.cursor);
                self.played = Some(tap);
                self.playback = Playback::Open;
            }
            Err(false) if self.played.is_some() => {} // another try at a silent tap: that one is still there
            Err(denied) => {
                self.played = None;
                self.playback = if denied { Playback::Denied } else { Playback::Missing };
            }
        }
    }

    fn mic_came(&mut self, came: Result<Stream, bool>) {
        self.mic_opened = Instant::now();
        if let Ok(mic) = came {
            mic.arm(self.cursor);
            self.mic = Some(mic);
            self.unknown_until = self.mic_opened + GONE + LOOK;
        }
    }

    pub fn open_microphone(&mut self) -> Result<(), &'static str> {
        self.mic_device = default_device(true);
        if can_open_mic(self.mic_device) {
            self.mic_came(Stream::open(true));
        }
        self.cursor = frames(nanos(false)); // opening took a moment: start from here
        self.restart_tracks();
        let now = Instant::now();
        self.last_mic = self.mic.as_ref().map(|_| now);
        self.look_at = now + LOOK;
        self.started = now;
        if !self.sources().can_record() {
            return Err(self.mic_problem("record_mac_mic"));
        }
        Ok(())
    }

    fn restart_tracks(&self) {
        for stream in self.mic.iter().chain(&self.played) {
            stream.arm(self.cursor);
        }
    }

    pub fn sources(&self) -> Sources {
        Sources { mic: self.last_mic.is_some_and(|at| at.elapsed() < GONE), playback: self.playback }
    }

    fn mic_problem(&self, unavailable: &'static str) -> &'static str {
        if unsafe { machine_mac_mic_allowed() } { unavailable } else { "record_mac_mic_privacy" }
    }

    /// Opens again what changed, stopped or is missing, off this thread.
    fn look(&mut self) {
        let device = default_device(true);
        let changed = device != self.mic_device;
        if (changed || self.opening_mic.is_none()) &&
            reopen(self.mic.is_some(), changed, self.mic.as_ref().is_some_and(Stream::recent), self.mic_opened.elapsed())
        {
            self.mic_device = device;
            let old = self.mic.take();
            if changed || old.is_some() {
                self.unknown_until = Instant::now() + GONE + LOOK;
            }
            self.opening_mic = can_open_mic(device).then(|| Stream::opening(true, old));
        }
        let device = default_device(false);
        let changed = device != self.output_device;
        if self.playback == Playback::Denied || !changed && self.opening_playback.is_some() {
            return;
        }
        // A healthy tap can have nothing to deliver while the Mac is quiet. Reopen on a route change, after sleep, or
        // when Core Audio reports its device is gone.
        let alive = self.played.as_ref().is_some_and(|tap| unsafe { machine_mac_playback_alive(tap.aggregate) });
        if changed || !alive {
            self.output_device = device;
            let old = self.played.take();
            self.opening_playback = (device.0 != 0).then(|| Stream::opening(false, old));
            if device.0 == 0 {
                self.playback = Playback::Missing;
            }
        } else if retry_silent_tap(self.heard, self.started.elapsed(), self.playback_opened.elapsed()) {
            self.opening_playback = Some(Stream::opening(false, None)); // the silent one stays until this one is there
        }
    }

    pub fn read(&mut self, mic: &mut [i16], played: &mut [i16]) -> Result<Sources, &'static str> {
        let at = frames(nanos(false));
        let slept = nanos(true).saturating_sub(nanos(false));
        match gap(self.cursor, at, self.slept, slept) {
            Gap::None => {}
            Gap::Stall => {
                self.cursor = at.saturating_sub(LATENCY);
                self.restart_tracks();
            }
            Gap::Sleep => {
                self.cursor = at;
                self.slept = slept;
                (self.mic, self.played, self.opening_mic, self.opening_playback) = (None, None, None, None);
                self.look_at = Instant::now();
                self.last_mic = self.last_mic.map(|_| self.look_at);
                self.unknown_until = self.look_at + GONE + LOOK;
            }
        }
        if let Some(came) = came(&mut self.opening_mic) {
            self.mic_came(came);
        }
        if let Some(came) = came(&mut self.opening_playback) {
            self.playback_came(came);
        }
        if Instant::now() >= self.look_at {
            self.look_at = Instant::now() + LOOK;
            self.look();
        }
        let ready = self.cursor + STEP as u64 + LATENCY;
        let wait = ready.saturating_sub(frames(nanos(false)));
        if wait > 0 {
            std::thread::sleep(Duration::from_micros((wait * 1_000_000).div_ceil(u64::from(RATE))));
        }
        mic.fill(0);
        played.fill(0);
        if let Some(stream) = &self.mic {
            if stream.recent() {
                self.last_mic = Some(Instant::now());
            }
            stream.take(mic);
        }
        let sources = self.sources();
        if !sources.can_record() {
            return Err(self.mic_problem("record_mic_lost"));
        }
        if let Some(tap) = &self.played {
            tap.take(played);
            self.heard |= played.iter().any(|&sample| sample != 0);
        }
        self.cursor += STEP as u64;
        Ok(sources)
    }

    pub fn others(&mut self) -> Option<bool> {
        if self.mic.as_ref().is_some_and(|stream| !stream.recent()) || Instant::now() < self.unknown_until {
            return None;
        }
        match unsafe { machine_mac_other_inputs(self.mic.is_some()) } {
            0 => Some(false),
            1 => Some(true),
            _ => None,
        }
    }
}

/// What an opening ended with, once.
fn came(opening: &mut Option<Opening>) -> Option<Result<Stream, bool>> {
    let came = match opening.as_ref()?.try_recv() {
        Err(mpsc::TryRecvError::Empty) => return None,
        came => came.unwrap_or(Err(false)),
    };
    *opening = None;
    Some(came)
}

fn can_open_mic(device: (u32, f64)) -> bool {
    device.0 != 0 && unsafe { machine_mac_mic_allowed() }
}

/// CI calls the same tap setup inside the signed app. No microphone, samples, files or uploads.
#[cfg(feature = "sandbox")]
pub(in crate::record) fn probe_playback() -> i32 {
    extern "C" fn ignore(_: *mut c_void, _: *const f32, _: u32, _: u32, _: f64, _: u64) {}
    extern "C" fn reclaim(_: *mut c_void) {}
    let mut denied = false;
    let mut aggregate = 0;
    let stream = unsafe { machine_mac_playback(std::ptr::null_mut(), reclaim, ignore, &mut denied, &mut aggregate, true) };
    if stream.is_null() { return 1; } // the smoke accepts only an explicit privacy refusal in the call log
    unsafe { machine_mac_close(stream) };
    0
}

#[cfg(test)]
mod tests {
    use super::*;

    /// Run on a Mac with permission and an audio output. Keeps no clips and never opens the microphone.
    #[test]
    #[ignore]
    fn sound_comes_from_core_audio_tap() {
        assert!(supported(), "macOS 14.4 or later");
        let tap = Stream::open(false).ok().expect("open the system audio tap");
        let cursor = frames(nanos(false));
        tap.arm(cursor);
        let mut track_at = cursor;
        let path = std::env::temp_dir().join(format!("machine-tap-tone-{}.wav", std::process::id()));
        let tone: Vec<i16> = (0..RATE).map(|i| {
            ((f64::from(i) * std::f64::consts::TAU / 16.0).sin() * 5_000.0) as i16
        }).collect();
        std::fs::write(&path, crate::record::wav(&tone)).unwrap();
        let mut player = std::process::Command::new("/usr/bin/afplay").arg(&path).spawn().unwrap();
        let (mut in_phase, mut quadrature) = (0., 0.);
        for _ in 0..20 {
            let wait = (track_at + STEP as u64 + LATENCY).saturating_sub(frames(nanos(false)));
            std::thread::sleep(Duration::from_micros(wait * 1_000_000 / u64::from(RATE)));
            let mut block = [0; STEP];
            tap.take(&mut block);
            for (i, sample) in block.iter().enumerate() {
                let angle = std::f64::consts::TAU * (i % 16) as f64 / 16.0;
                in_phase += f64::from(*sample) * angle.sin();
                quadrature += f64::from(*sample) * angle.cos();
            }
            track_at += STEP as u64;
        }
        let status = player.wait().unwrap();
        std::fs::remove_file(&path).unwrap();
        assert!(status.success());
        assert!(in_phase.hypot(quadrature) > 1_000_000., "no 1 kHz tone in the tap");
    }
}
