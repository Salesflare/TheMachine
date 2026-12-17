//! The small capture seam: open the mic and optional playback, read one block from both, check other mic users.
//! A read can block on the system (PulseAudio) or drain buffers filled by the system or a callback.
#[cfg(any(test, target_os = "linux", all(target_os = "windows", target_pointer_width = "64")))]
use super::RATE;
#[cfg(any(test, target_os = "linux", all(target_os = "windows", target_pointer_width = "64")))]
pub(super) const STEP: usize = (RATE / 10) as usize;

#[cfg(target_os = "linux")]
#[path = "linux.rs"]
mod system;
#[cfg(all(target_os = "windows", target_pointer_width = "64"))]
#[path = "windows.rs"]
mod system;
#[cfg(any(target_os = "linux", all(target_os = "windows", target_pointer_width = "64")))]
pub(super) use system::{supported, Sound};
#[cfg(all(test, target_os = "linux"))]
pub(super) use system::{other_users, pulse};

#[cfg(any(test, all(target_os = "windows", target_pointer_width = "64")))]
#[path = "timeline.rs"]
mod timeline;

#[cfg(not(any(target_os = "linux", all(target_os = "windows", target_pointer_width = "64"))))]
pub(super) fn supported() -> bool {
    false
}
