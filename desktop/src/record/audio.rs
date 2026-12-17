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
pub(super) use system::{authorize_mic, may_tap, Playback};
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
