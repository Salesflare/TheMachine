//! Recording consent from any entry point, including when the robot is off.
use super::mac_status::Playback;
use super::{audio, can, capture, failed, prepare, LIVE};
use super::{AppHandle, Call, Machine, Shared};
use objc2::MainThreadMarker;
use objc2_app_kit::{NSAlert, NSAlertFirstButtonReturn, NSApplication};
use objc2_foundation::NSString;
use std::sync::atomic::{AtomicBool, Ordering::Relaxed};
use std::sync::mpsc;
use tauri::Manager;
use tauri_plugin_opener::OpenerExt;

static ASKING: AtomicBool = AtomicBool::new(false);

pub(super) fn start(app: &AppHandle, call: Option<Call>, notify: bool) -> Result<(), String> {
    let machine = app.state::<Shared>().machine().ok_or("notowner")?;
    if call.as_ref().is_some_and(|c| c.machine != machine.url) {
        return Err("failed".into());
    }
    if LIVE.lock().unwrap().is_some() || ASKING.swap(true, Relaxed) {
        return Ok(());
    }
    let app = app.clone();
    std::thread::spawn(move || {
        let job = if let Some(sound) = sound(&app, &machine) {
            prepare(&app, call, notify, machine.url, sound.sources().playback != Playback::Open)
                .map(|job| job.map(|job| (job, sound)))
        } else {
            Ok(None)
        };
        match job {
            Ok(Some((job, sound))) => {
                ASKING.store(false, Relaxed);
                job.run(&app, |place, stop, paused| capture::ready(&app, place, stop, paused, sound));
            }
            Ok(None) => ASKING.store(false, Relaxed),
            Err(problem) => {
                failed(&app, problem);
                ASKING.store(false, Relaxed);
            }
        }
    });
    Ok(())
}

fn allowed(app: &AppHandle, machine: &Machine) -> bool {
    let shared = app.state::<Shared>();
    let saved = shared.saved.lock().unwrap();
    can(&saved) && saved.machine.as_deref() == Some(machine.url.as_str()) && saved.cookie == machine.cookie
}

fn sound(app: &AppHandle, machine: &Machine) -> Option<audio::Sound> {
    if !allowed(app, machine) {
        return None;
    }
    if !audio::authorize_mic() {
        failed(app, "record_mac_mic_privacy".into());
        super::later(app, crate::open);
        return None;
    }
    if !allowed(app, machine) {
        return None;
    }
    let mut sound = audio::Sound::new();
    let playback = sound.open_playback();
    if !allowed(app, machine) {
        return None;
    }
    if playback.needs_confirmation() {
        match ask(app, "Computer sound access is off",
            "macOS blocked computer sound. Allow The Machine to record system audio in System Settings, or record just your microphone.",
            &["Record Microphone Only", "Open System Audio Settings", "Cancel"])
        {
            Some(0) => {},
            Some(1) => { let _ = open_settings(app, true); return None; }
            _ => return None,
        }
    }
    if !allowed(app, machine) {
        return None;
    }
    if let Err(problem) = sound.open_microphone() {
        failed(app, problem.into());
        super::later(app, crate::open);
        return None;
    }
    Some(sound)
}

pub(super) fn open_settings(app: &AppHandle, playback: bool) -> Result<(), String> {
    let url = if playback {
        "x-apple.systempreferences:com.apple.settings.PrivacySecurity.extension?Privacy_ScreenCapture"
    } else {
        "x-apple.systempreferences:com.apple.settings.PrivacySecurity.extension?Privacy_Microphone"
    };
    app.opener().open_url(url, None::<&str>).map_err(|_| "failed".into())
}

fn ask(app: &AppHandle, title: &'static str, detail: &'static str, buttons: &'static [&'static str]) -> Option<usize> {
    let (send, recv) = mpsc::channel();
    app.run_on_main_thread(move || {
        let Some(main) = MainThreadMarker::new() else { return };
        let alert = NSAlert::new(main);
        alert.setMessageText(&NSString::from_str(title));
        alert.setInformativeText(&NSString::from_str(detail));
        for &label in buttons {
            alert.addButtonWithTitle(&NSString::from_str(label));
        }
        #[allow(deprecated)] // Works back to macOS 13 and from a notification, with no window open.
        NSApplication::sharedApplication(main).activateIgnoringOtherApps(true);
        let _ = send.send(usize::try_from(alert.runModal() - NSAlertFirstButtonReturn).ok());
    }).ok()?;
    recv.recv().ok().flatten()
}
