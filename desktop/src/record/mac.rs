//! AVAudioEngine input and a Core Audio process tap on macOS 14.4 or later.
use super::mac_clock::{frames, mono, realign};
use super::timeline::Track;
use super::{RATE, STEP};
use crate::record::mac_status::{Playback, Sources};
use std::ffi::{c_int, c_void};
use std::sync::atomic::{AtomicBool, AtomicU64, Ordering::Relaxed};
use std::sync::{mpsc, Arc, Mutex};
use std::time::{Duration, Instant};

const LOOK: Duration = Duration::from_secs(1);
const GONE: Duration = Duration::from_secs(5);
const LATENCY: u64 = (RATE / 5) as u64;
const MAX_PACKET: usize = 8_192;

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
    fn machine_mac_other_inputs() -> c_int;
    fn machine_mac_clock(continuous: bool) -> u64;
}

pub(in crate::record) fn supported() -> bool {
    true // the lowest supported macOS still has AVAudioEngine
}

pub(in crate::record) fn may_tap() -> bool {
    unsafe { machine_mac_can_tap() }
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
    // No playback samples are kept while the microphone permission prompt is open.
    armed: AtomicBool,
    last_packet: AtomicU64,
    track: Mutex<Track>,
}

extern "C" fn samples(ctx: *mut c_void, data: *const f32, count: u32, stride: u32, rate: f64, ns: u64) {
    let (count, stride) = (count as usize, stride as usize);
    if count == 0 || count > MAX_PACKET || !(1..=32).contains(&stride) || !(8_000.0..=384_000.0).contains(&rate) {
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
        let mut block = [0; MAX_PACKET * 2 + 1]; // at most 2 output samples per input frame
        let (at, count) = mono(ns, rate, data, stride, &mut block);
        track.put(at, &block[..count]);
    }
}

extern "C" fn release(ctx: *mut c_void) {
    drop(unsafe { Arc::from_raw(ctx.cast::<Capture>()) });
}

struct Stream {
    native: *mut c_void,
    capture: Arc<Capture>,
    aggregate: u32,
}

impl Stream {
    fn open(mic: bool, cursor: u64) -> Result<Self, bool> {
        let capture = Arc::new(Capture {
            armed: AtomicBool::new(mic),
            last_packet: AtomicU64::new(0), track: Mutex::new(Track::new(cursor)),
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
    playback: Playback,
    mic_device: (u32, f64),
    output_device: (u32, f64),
    cursor: u64,
    slept: u64,
    look_at: Instant,
    last_mic: Option<Instant>,
    unknown_until: Instant,
}

impl Sound {
    pub fn new() -> Self {
        let now = Instant::now();
        Self {
            mic: None, played: None, playback: Playback::Unsupported,
            mic_device: (0, 0.), output_device: (0, 0.), cursor: frames(nanos(false)),
            slept: nanos(true).saturating_sub(nanos(false)), look_at: now + LOOK,
            last_mic: None, unknown_until: now,
        }
    }

    pub fn open_playback(&mut self) -> Playback {
        if !may_tap() {
            return Playback::Unsupported;
        }
        self.reopen_playback(default_device(false));
        self.playback
    }

    fn reopen_playback(&mut self, device: (u32, f64)) {
        self.output_device = device;
        self.played = None;
        if device.0 == 0 {
            self.playback = Playback::Missing;
            return;
        }
        self.playback = match Stream::open(false, self.cursor) {
            Ok(tap) => {
                self.played = Some(tap);
                Playback::Open
            }
            Err(true) => Playback::Denied,
            Err(false) => Playback::Missing,
        };
    }

    pub fn open_microphone(&mut self) -> Result<(), &'static str> {
        self.cursor = frames(nanos(false));
        self.mic_device = default_device(true);
        self.mic = open_mic(self.mic_device, self.cursor);
        let now = Instant::now();
        self.last_mic = self.mic.as_ref().map(|_| now);
        self.look_at = now + LOOK;
        if !self.sources().can_record() {
            return Err(self.mic_problem("record_mac_mic"));
        }
        if let Some(play) = &self.played {
            play.arm(self.cursor);
        }
        Ok(())
    }

    pub fn sources(&self) -> Sources {
        Sources { mic: self.last_mic.is_some_and(|at| at.elapsed() < GONE), playback: self.playback }
    }

    fn mic_problem(&self, unavailable: &'static str) -> &'static str {
        if unsafe { machine_mac_mic_allowed() } { unavailable } else { "record_mac_mic_privacy" }
    }

    pub fn read(&mut self, mic: &mut [i16], played: &mut [i16]) -> Result<Sources, &'static str> {
        let at = frames(nanos(false));
        let slept = nanos(true).saturating_sub(nanos(false));
        if realign(self.cursor, at, self.slept, slept) {
            self.cursor = at;
            self.slept = slept;
            self.mic = None;
            self.played = None;
            self.look_at = Instant::now();
            self.last_mic = self.last_mic.map(|_| self.look_at);
        }
        if Instant::now() >= self.look_at {
            self.look_at = Instant::now() + LOOK;
            let device = default_device(true);
            if self.mic.as_ref().is_none_or(|s| !s.recent()) || device != self.mic_device {
                self.mic = None;
                self.mic = open_mic(device, self.cursor);
                self.mic_device = device;
                self.unknown_until = Instant::now() + GONE + LOOK;
            }
            let device = default_device(false);
            // A healthy tap can have nothing to deliver while the Mac is quiet. Reopen on a route
            // change, after sleep, or when Core Audio reports its device is gone.
            if matches!(self.playback, Playback::Open | Playback::Missing) &&
                (device != self.output_device || self.played.as_ref().is_none_or(|tap| !unsafe { machine_mac_playback_alive(tap.aggregate) }))
            {
                self.reopen_playback(device);
                if let Some(tap) = &self.played {
                    tap.arm(self.cursor);
                }
            }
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
        }
        self.cursor += STEP as u64;
        Ok(sources)
    }

    pub fn others(&mut self) -> Option<bool> {
        if self.mic.as_ref().is_none_or(|stream| !stream.recent()) || Instant::now() < self.unknown_until {
            return None;
        }
        match unsafe { machine_mac_other_inputs() } {
            0 => Some(false),
            1 => Some(true),
            _ => None,
        }
    }
}

fn open_mic(device: (u32, f64), cursor: u64) -> Option<Stream> {
    (device.0 != 0 && unsafe { machine_mac_mic_allowed() }).then(|| Stream::open(true, cursor).ok()).flatten()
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
        assert!(may_tap(), "macOS 14.4 or later");
        let tap = Stream::open(false, frames(nanos(false))).ok().expect("open the system audio tap");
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
