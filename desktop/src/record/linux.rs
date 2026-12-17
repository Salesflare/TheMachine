//! libpulse-simple and pactl, for PulseAudio or PipeWire.
use super::{RATE, STEP};
use serde_json::Value;

pub(in crate::record) fn supported() -> bool {
    true
}

pub(in crate::record) struct Sound {
    mic: Option<pulse::Stream>,
    played: Option<pulse::Stream>,
    users: users::Users,
    pulse: pulse::Pulse,
}

impl Sound {
    pub fn new() -> Result<Self, &'static str> {
        let pulse = pulse::Pulse::load().ok_or("record_sound")?;
        Ok(Self { mic: None, played: None, users: users::Users::new(), pulse })
    }

    pub fn open_microphone(&mut self) -> Result<(), &'static str> {
        self.mic = Some(self.pulse.open(None, "Microphone").ok_or("record_mic")?);
        Ok(())
    }

    pub fn open_playback(&mut self) {
        self.played = self.pulse.open(Some(c"@DEFAULT_MONITOR@"), "Meeting sound");
    }

    pub fn read(&mut self, mic: &mut [i16], played: &mut [i16]) -> Result<bool, &'static str> {
        self.pulse.read(self.mic.as_ref().unwrap(), mic).ok_or("record_mic")?;
        Ok(self.played.as_ref().is_some_and(|p| self.pulse.read(p, played).is_some()))
    }

    pub fn others(&mut self) -> Option<bool> {
        self.users.others()
    }
}

/// libpulse-simple, loaded when a recording starts: PulseAudio's, or PipeWire's stand-in for it.
pub(in crate::record) mod pulse {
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
            Some(super::other_users(&all, std::process::id()))
        }
    }
}

/// Of pactl's recording streams: whether one is another program's, not one of this one's (by its process).
pub(in crate::record) fn other_users(streams: &[Value], own: u32) -> bool {
    streams.iter().any(|s| {
        let p = &s["properties"];
        let pid = p["application.process.id"].as_str().and_then(|p| p.parse::<u32>().ok()).or_else(|| p["application.process.id"].as_u64().map(|p| p as u32));
        let monitor = p["stream.capture.sink"] == "true"; // a level meter of what plays, not a microphone
        pid != Some(own) && !monitor
    })
}

