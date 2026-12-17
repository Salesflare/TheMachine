//! The small capture seam: open the mic and optional playback, read one block from both, check other mic users.
//! A read can block on the system (PulseAudio) or drain buffers filled by the system or a callback.
#[cfg(any(test, target_os = "linux", target_os = "macos", all(target_os = "windows", target_pointer_width = "64")))]
use super::RATE;
#[cfg(any(test, target_os = "linux", target_os = "macos", all(target_os = "windows", target_pointer_width = "64")))]
pub(super) const STEP: usize = (RATE / 10) as usize;

#[cfg(target_os = "linux")]
#[path = "linux.rs"]
mod system;
#[cfg(all(target_os = "windows", target_pointer_width = "64"))]
#[path = "windows.rs"]
mod system;
#[cfg(target_os = "macos")]
#[path = "mac.rs"]
mod system;
#[cfg(any(target_os = "linux", target_os = "macos", all(target_os = "windows", target_pointer_width = "64")))]
pub(super) use system::{supported, Sound};
#[cfg(target_os = "macos")]
pub(super) use system::authorize_mic;
#[cfg(all(target_os = "macos", feature = "sandbox"))]
pub(super) use system::probe_playback;
#[cfg(all(test, target_os = "linux"))]
pub(super) use system::{other_users, pulse};

#[cfg(any(test, target_os = "macos", all(target_os = "windows", target_pointer_width = "64")))]
#[path = "timeline.rs"]
mod timeline;
#[cfg(any(test, target_os = "macos"))]
#[path = "mac_clock.rs"]
mod mac_clock;

#[cfg(not(any(target_os = "linux", target_os = "macos", all(target_os = "windows", target_pointer_width = "64"))))]
pub(super) fn supported() -> bool {
    false
}

#[cfg(test)]
#[test]
fn a_running_mac_tap_that_sends_zeroes_never_counts_as_heard() {
    use super::mac_status::{Coverage, Playback, Sources, Warning};
    let sources = Sources { mic: true, playback: Playback::Open };
    let mut coverage = Coverage::new(sources.playback);
    let mut track = timeline::Track::new(0);
    let mut packet = [1; STEP];
    let mut playback = [1; STEP];
    for block in 0..1202 {
        let (at, n) = mac_clock::mono(block * 100_000_000, 48_000.0, &[0.0; STEP * 3], 1, &mut packet);
        assert_eq!(n, STEP);
        track.put(at, &packet[..n]);
        track.take(&mut playback);
        assert!(playback.iter().all(|&sample| sample == 0));
        let warning = (block >= 1199).then_some(Warning::PlaybackUnheard);
        assert_eq!(coverage.observe(sources, true, &playback), (warning, block == 1199));
    }
}
