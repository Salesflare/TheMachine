//! WASAPI shared streams on the recording thread. The Windows audio engine converts both to 16 kHz mono PCM.
use super::timeline::{choose, frames, output_rank, Track};
use super::{RATE, STEP};
use std::time::{Duration, Instant};
use windows::core::{Error, Interface, Result};
use windows::Win32::Foundation::{E_ACCESSDENIED, E_FAIL};
use windows::Win32::Media::Audio::*;
use windows::Win32::System::Com::{
    CoCreateInstance, CoInitializeEx, CoTaskMemFree, CoUninitialize, CLSCTX_ALL, COINIT_MULTITHREADED,
};
use windows::Win32::System::Performance::{QueryPerformanceCounter, QueryPerformanceFrequency};

const LOOK: Duration = Duration::from_secs(1);
const MIC_GONE: Duration = Duration::from_secs(5);
// Give each endpoint time to deliver its packets before mixing the block.
const LATENCY: u64 = (RATE / 5) as u64;

pub(in crate::record) fn supported() -> bool {
    use windows_sys::Win32::System::SystemInformation::OSVERSIONINFOW;
    #[link(name = "ntdll")]
    extern "system" {
        fn RtlGetVersion(info: *mut OSVERSIONINFOW) -> i32;
    }
    let mut info = OSVERSIONINFOW { dwOSVersionInfoSize: std::mem::size_of::<OSVERSIONINFOW>() as u32, ..Default::default() };
    // Windows 10 version 1903 (build 18362) and newer, including Windows 11.
    unsafe { RtlGetVersion(&mut info) == 0 && (info.dwMajorVersion, info.dwBuildNumber) >= (10, 18362) }
}

struct Com;

impl Com {
    fn new() -> Result<Self> {
        // This thread is only for recording; COM objects are released here before uninitializing.
        unsafe { CoInitializeEx(None, COINIT_MULTITHREADED).ok()? };
        Ok(Self)
    }
}

impl Drop for Com {
    fn drop(&mut self) {
        unsafe { CoUninitialize() }
    }
}

struct Stream {
    packets: IAudioCaptureClient,
    client: IAudioClient,
}

impl Stream {
    fn open(device: &IMMDevice, loopback: bool) -> Result<Self> {
        let format = WAVEFORMATEX {
            wFormatTag: WAVE_FORMAT_PCM as u16,
            nChannels: 1,
            nSamplesPerSec: RATE,
            nAvgBytesPerSec: RATE * 2,
            nBlockAlign: 2,
            wBitsPerSample: 16,
            cbSize: 0,
        };
        let flags = AUDCLNT_STREAMFLAGS_AUTOCONVERTPCM | AUDCLNT_STREAMFLAGS_SRC_DEFAULT_QUALITY
            | if loopback { AUDCLNT_STREAMFLAGS_LOOPBACK } else { 0 };
        unsafe {
            let client: IAudioClient = device.Activate(CLSCTX_ALL, None)?;
            client.Initialize(AUDCLNT_SHAREMODE_SHARED, flags, 4_000_000, 0, &format, None)?;
            let packets = client.GetService()?;
            client.Start()?;
            Ok(Self { packets, client })
        }
    }

    fn drain(&self, track: &mut Track) -> Result<bool> {
        let mut got = false;
        // Enough to drain the 400 ms WASAPI buffer, with a bound even if packets keep arriving.
        for _ in 0..128 {
            unsafe {
                if self.packets.GetNextPacketSize()? == 0 {
                    break;
                }
                let (mut data, mut count, mut flags, mut stamp) = (std::ptr::null_mut(), 0, 0, 0);
                self.packets.GetBuffer(&mut data, &mut count, &mut flags, None, Some(&mut stamp))?;
                let silent = flags & AUDCLNT_BUFFERFLAGS_SILENT.0 as u32 != 0;
                // WASAPI owns the packet through ReleaseBuffer. Silent packets may have a null data pointer.
                if !silent && !data.is_null() && flags & AUDCLNT_BUFFERFLAGS_TIMESTAMP_ERROR.0 as u32 == 0 {
                    let samples = std::slice::from_raw_parts(data.cast::<i16>(), count as usize);
                    track.put(frames(stamp), samples);
                }
                self.packets.ReleaseBuffer(count)?;
                got |= count != 0;
            }
        }
        Ok(got)
    }
}

impl Drop for Stream {
    fn drop(&mut self) {
        let _ = unsafe { self.client.Stop() };
    }
}

struct Endpoint {
    id: String,
    device: IMMDevice,
}

impl Endpoint {
    fn new(device: IMMDevice) -> Result<Self> {
        let id = unsafe {
            let id = device.GetId()?;
            let text = id.to_string();
            CoTaskMemFree(Some(id.0.cast()));
            text
        }.map_err(|_| Error::from_hresult(E_FAIL))?;
        Ok(Self { id, device })
    }

    /// Only state and process ID, never an app's names, windows or titles.
    fn users(&self) -> Result<Vec<u32>> {
        unsafe {
            let manager: IAudioSessionManager2 = self.device.Activate(CLSCTX_ALL, None)?;
            let all = manager.GetSessionEnumerator()?;
            let mut users = Vec::new();
            for i in 0..all.GetCount()? {
                let session = all.GetSession(i)?;
                if session.GetState()? == AudioSessionStateActive {
                    let pid = session.cast::<IAudioSessionControl2>()?.GetProcessId()?;
                    if pid != std::process::id() {
                        users.push(pid);
                    }
                }
            }
            Ok(users)
        }
    }
}

impl PartialEq for Endpoint {
    fn eq(&self, other: &Self) -> bool {
        self.id == other.id
    }
}

pub(in crate::record) struct Sound {
    devices: IMMDeviceEnumerator,
    mic: Option<(Endpoint, Stream)>,
    output: Option<(Endpoint, Stream)>,
    mic_track: Track,
    output_track: Track,
    cursor: u64,
    frequency: u64,
    look_at: Instant,
    last_mic: Instant,
    mic_users: Option<Vec<u32>>,
    mic_error: &'static str,
    _com: Com,
}

impl Sound {
    pub fn new() -> std::result::Result<Self, &'static str> {
        let result = || -> Result<Self> {
            let com = Com::new()?;
            let devices = unsafe { CoCreateInstance(&MMDeviceEnumerator, None, CLSCTX_ALL)? };
            let mut frequency = 0;
            unsafe { QueryPerformanceFrequency(&mut frequency)? };
            let cursor = now(frequency as u64)?;
            let start = Instant::now();
            Ok(Self {
                devices, mic: None, output: None, mic_track: Track::new(cursor), output_track: Track::new(cursor),
                cursor, frequency: frequency as u64, look_at: start + LOOK, last_mic: start,
                mic_users: None, mic_error: "record_mic_lost", _com: com,
            })
        };
        result().map_err(|_| "record_windows_sound")
    }

    fn default(&self, flow: EDataFlow, role: ERole) -> Result<Endpoint> {
        Endpoint::new(unsafe { self.devices.GetDefaultAudioEndpoint(flow, role)? })
    }

    fn endpoints(&self, flow: EDataFlow) -> Result<Vec<Endpoint>> {
        let collection = unsafe { self.devices.EnumAudioEndpoints(flow, DEVICE_STATE_ACTIVE)? };
        (0..unsafe { collection.GetCount()? })
            .map(|i| Endpoint::new(unsafe { collection.Item(i)? }))
            .collect()
    }

    pub fn open_microphone(&mut self) -> std::result::Result<(), &'static str> {
        let preferred = self.default(eCapture, eCommunications);
        let fallback = self.default(eCapture, eConsole);
        let mut denied = [&preferred, &fallback].iter().any(|r| r.as_ref().is_err_and(|e| e.code() == E_ACCESSDENIED));
        let mut fallback = fallback.ok();
        if preferred.as_ref().ok() == fallback.as_ref() {
            fallback = None;
        }
        let opened = choose(&mut self.mic, preferred.ok().into_iter().chain(fallback), |endpoint| {
            Stream::open(&endpoint.device, false).inspect_err(|e| denied |= e.code() == E_ACCESSDENIED)
        });
        match opened {
            Ok(changed) => {
                if changed {
                    self.mic_track.reset(self.cursor);
                    // Main read still needs a packet before treating this endpoint as healthy.
                    self.mic_error = "record_mic_lost";
                }
                Ok(())
            }
            Err(_) if denied => Err("record_mic_privacy"),
            Err(_) => Err("record_mic"),
        }
    }

    fn capture_users(&self) -> Option<Vec<u32>> {
        let devices = self.endpoints(eCapture).ok()?;
        if devices.is_empty() {
            return None;
        }
        let mut users = Vec::new();
        let mut unknown = false;
        for device in devices {
            match device.users() {
                Ok(found) => users.extend(found),
                Err(_) => unknown = true,
            }
        }
        (!users.is_empty() || !unknown).then_some(users)
    }

    pub fn open_playback(&mut self) {
        self.mic_users = self.capture_users();
        let mut endpoints = Vec::new();
        // Two different default roles are common with a headset. Prefer a render session of the app
        // that has the mic (including an explicitly selected headset), then an active default.
        for role in [eCommunications, eConsole, eMultimedia] {
            if let Ok(endpoint) = self.default(eRender, role) {
                if !endpoints.contains(&endpoint) {
                    endpoints.push(endpoint);
                }
            }
        }
        let mut ranked = Vec::new();
        let mut rank = |endpoint: Endpoint, default: bool| {
            let users = endpoint.users().unwrap_or_default();
            if let Some(priority) = output_rank(self.mic_users.as_deref().unwrap_or_default(), &users, default) {
                ranked.push((priority, endpoint));
            }
        };
        let mut others = if self.mic_users.as_ref().is_some_and(|users| !users.is_empty()) {
            self.endpoints(eRender).unwrap_or_default()
        } else {
            Vec::new()
        };
        others.retain(|endpoint| !endpoints.contains(endpoint));
        for endpoint in endpoints {
            rank(endpoint, true);
        }
        for endpoint in others {
            rank(endpoint, false);
        }
        ranked.sort_by_key(|(rank, _)| *rank);
        if !matches!(choose(&mut self.output, ranked.into_iter().map(|(_, e)| e), |e| Stream::open(&e.device, true)), Ok(false)) {
            self.output_track.reset(self.cursor);
        }
    }

    pub fn read(&mut self, mic: &mut [i16], played: &mut [i16]) -> std::result::Result<bool, &'static str> {
        let frequency = self.frequency;
        let clock = || now(frequency).map_err(|_| "record_windows_sound");
        let at = clock()?;
        if at.saturating_sub(self.cursor) > u64::from(RATE) / 2 {
            // Waking after sleep or an unusually long stall: don't run through a backlog of silence.
            self.cursor = at.saturating_sub(LATENCY);
            self.mic_track.reset(self.cursor);
            self.output_track.reset(self.cursor);
            self.last_mic = Instant::now();
            self.look_at = self.last_mic;
        }
        let ready = self.cursor + STEP as u64 + LATENCY;
        let tick = Instant::now();
        if tick >= self.look_at {
            if self.last_mic.elapsed() >= LOOK {
                self.mic = None; // also recover if a driver stopped sending without reporting an error
            }
            if let Err(problem) = self.open_microphone() {
                self.mic_error = if problem == "record_mic_privacy" { problem } else { "record_mic_lost" };
            }
            self.open_playback();
            self.look_at = tick + LOOK;
        }
        let wait = ready.saturating_sub(clock()?);
        if wait != 0 {
            std::thread::sleep(Duration::from_micros((wait * 1_000_000).div_ceil(u64::from(RATE))));
        }
        if let Some((_, stream)) = &self.mic {
            match stream.drain(&mut self.mic_track) {
                Ok(true) => self.last_mic = Instant::now(),
                Ok(false) => {}
                Err(e) => {
                    self.mic = None;
                    if e.code() == E_ACCESSDENIED {
                        self.mic_error = "record_mic_privacy";
                    }
                }
            }
        }
        if let Some((_, stream)) = &self.output {
            if stream.drain(&mut self.output_track).is_err() {
                self.output = None;
            }
        }
        if self.last_mic.elapsed() >= MIC_GONE {
            return Err(self.mic_error);
        }
        self.mic_track.take(mic);
        self.output_track.take(played);
        self.cursor += STEP as u64;
        Ok(true)
    }

    pub fn others(&mut self) -> Option<bool> {
        // A missing mic may be in the middle of a device change. Don't infer the call is over.
        self.mic.as_ref()?;
        self.mic_users.as_ref().map(|users| !users.is_empty())
    }
}

fn now(frequency: u64) -> Result<u64> {
    let mut tick = 0;
    unsafe { QueryPerformanceCounter(&mut tick)? };
    // Match IAudioCaptureClient::GetBuffer's QPC timestamps, in 100 ns units.
    Ok(frames((tick as u128 * 10_000_000 / u128::from(frequency)) as u64))
}

#[cfg(test)]
mod tests {
    use super::*;

    /// Plays a short 1 kHz tone to the default output and checks the actual WASAPI loopback packets.
    /// On a Windows PC with its output enabled: cargo test -- --ignored sound_comes_from_wasapi
    #[test]
    #[ignore]
    fn sound_comes_from_wasapi() {
        use windows::core::PCWSTR;
        let sound = Sound::new().unwrap();
        let endpoint = sound.default(eRender, eConsole).expect("a default output");
        let loopback = Stream::open(&endpoint.device, true).expect("shared WASAPI loopback");
        let tone: Vec<i16> = (0..RATE / 2).map(|i| {
            ((f64::from(i) * std::f64::consts::TAU / 16.0).sin() * 5_000.0) as i16
        }).collect();
        let wav = crate::record::wav(&tone);
        let playing = std::thread::spawn(move || unsafe {
            // SND_MEMORY expects a WAV image, held until synchronous PlaySoundW returns.
            PlaySoundW(PCWSTR(wav.as_ptr().cast()), None, SND_MEMORY | SND_NODEFAULT | SND_SYNC).as_bool()
        });
        let mut cursor = now(sound.frequency).unwrap();
        let mut track = Track::new(cursor);
        let mut samples = [0; STEP];
        let mut peak = 0.0f64;
        for _ in 0..20 {
            let ready = cursor + STEP as u64 + LATENCY;
            let wait = ready.saturating_sub(now(sound.frequency).unwrap());
            std::thread::sleep(Duration::from_micros((wait * 1_000_000).div_ceil(u64::from(RATE))));
            loopback.drain(&mut track).unwrap();
            track.take(&mut samples);
            cursor += STEP as u64;
            // Check the energy at the tone's frequency, independent of its phase.
            let (sin, cos) = samples.iter().enumerate().fold((0.0, 0.0), |(sin, cos), (i, &s)| {
                let phase = i as f64 * std::f64::consts::TAU / 16.0;
                (sin + f64::from(s) * phase.sin(), cos + f64::from(s) * phase.cos())
            });
            peak = peak.max(sin.hypot(cos) * 2.0 / STEP as f64);
        }
        assert!(playing.join().unwrap(), "Windows played the tone");
        assert!(peak > 100.0, "loopback contained the 1 kHz tone (amplitude {peak:.1})");
    }
}
