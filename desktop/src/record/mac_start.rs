//! Recording consent from any entry point, including when the robot is off.
use super::{audio, capture, failed, prepare, LIVE};
use super::{AppHandle, Call, Shared};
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
        let ready = can_start(&app);
        let job = ready.and_then(|sound| {
            if let Some(mut sound) = sound {
                let signed_in = app.state::<Shared>().machine().is_some_and(|now| now.url == machine.url && now.cookie == machine.cookie);
                if signed_in {
                    sound.open_microphone()?;
                    return prepare(&app, call, notify, machine.url, sound.microphone_only())
                        .map(|job| job.map(|job| (job, sound)));
                }
            }
            Ok(None)
        });
        match job {
            Ok(Some((job, sound))) => {
                ASKING.store(false, Relaxed);
                job.run(&app, |place, stop, paused| capture::ready(&app, place, stop, paused, sound));
            }
            Ok(None) => ASKING.store(false, Relaxed),
            Err(problem) => {
                if problem == "record_mac_mic_privacy" {
                    if ask(&app, "Microphone access is off",
                        "Allow The Machine to use the microphone in System Settings, then choose Record again.",
                        &["Open Microphone Settings", "Cancel"]) == Some(0)
                    {
                        let _ = open_settings(&app, false);
                    }
                } else if problem == "record_mac_mic" {
                    ask(&app, "Microphone unavailable",
                        "Check your Mac’s sound input, then choose Record again.", &["OK"]);
                }
                failed(&app, problem);
                ASKING.store(false, Relaxed);
            }
        }
    });
    Ok(())
}

fn can_start(app: &AppHandle) -> Result<Option<audio::Sound>, String> {
    use audio::Playback;
    if !audio::authorize_mic() {
        return Err("record_mac_mic_privacy".into());
    }
    let mut sound = audio::Sound::new();
    if audio::may_tap() {
        loop {
            let detail = match sound.probe() {
                Playback::Heard => break,
                Playback::Denied => "macOS blocked computer sound. Allow The Machine to record system audio in System Settings, or record just your microphone.",
                Playback::Unconfirmed => "Play a sound on your Mac and check again. If access is off, open System Audio Settings. You can also record just your microphone.",
            };
            match ask(app, "Computer sound isn’t available", detail,
                &["Record Microphone Only", "Check Again", "Open System Audio Settings", "Cancel"])
            {
                Some(0) => break,
                Some(1) => continue,
                Some(2) => { let _ = open_settings(app, true); return Ok(None); }
                _ => return Ok(None),
            }
        }
    } else {
        let detail = if cfg!(feature = "store") {
            "The Mac App Store version records your microphone only. It won’t record what your Mac plays."
        } else {
            "Recording what your Mac plays needs macOS 14.4 or later. This recording will use your microphone only."
        };
        if ask(app, "Record your microphone only?", detail, &["Record Microphone Only", "Cancel"]) != Some(0) {
            return Ok(None);
        }
    }
    Ok(Some(sound))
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
