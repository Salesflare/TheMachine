//! What the app keeps: the Machine's address, a hosted Machine's session, and where the robot stands. One file only its
//! owner can read (0600; on Windows it is in the person's own profile folder). Of the Machine itself only fingerprints of
//! what was in For you (seen.rs).
use crate::place::Corner;
use serde::{Deserialize, Serialize};
use serde_json::Value;
use std::{collections::BTreeMap, fs, io, path::{Path, PathBuf}};

#[derive(Clone, Debug, Default, PartialEq, Serialize, Deserialize)]
#[serde(default)]
pub struct Saved {
    pub machine: Option<String>,
    /// A hosted Machine's session cookie, from the account's app sign-in, or that of a Machine on this computer
    /// (here.rs). Empty for a self-hosted one at its own address.
    pub cookie: Option<String>,
    /// Recording pilot permission from this sign-in's last look. Never kept across app starts.
    #[serde(skip)]
    pub record_allowed: bool,
    /// The person signed out: a Machine on this computer is not signed in to by itself at the next start (here.rs).
    pub signed_out: bool,
    pub monitor: Option<String>,
    pub places: BTreeMap<String, Corner>,
    /// It was told once where a hidden robot is.
    pub hide_told: bool,
    /// What was in For you when the person last looked. None: nothing was ever there.
    pub seen: Option<crate::seen::Seen>,
    /// When it speaks up ("...").
    pub speak: crate::speak::Speak,
    /// The dashboard's window: its place and size (dash.rs), whether it is as large as its screen, and its zoom (0: as made).
    pub window: Option<[f64; 4]>,
    pub wide: bool,
    pub zoom: f64,
    /// Settings: no robot, closing the window quits, and without a robot the system's own notifications.
    pub no_robot: bool,
    pub quits: bool,
    /// The keys for a screenshot (shortcut.rs); None: as they are where nothing has to be asked.
    pub shot_keys: Option<bool>,
    pub notify: Option<bool>,
    /// The person said no browser with notifications on is on this computer, for those there then (the Machine's number
    /// of them); and for which it was asked in a notification.
    pub none: u64,
    pub asked: u64,
    /// Settings: the Machine's browser doesn't go out through this computer (exit.rs); and the Machine that took it,
    /// for Settings to show the switch only where there is one.
    pub no_exit: bool,
    pub exit_at: Option<String>,
    /// Settings, Obsidian (vault.rs): the vault's folder, the Machine it was connected to, its connection id there, and
    /// the folders left out (one per line, relative to the vault).
    pub vault: Option<String>,
    pub vault_at: Option<String>,
    pub vault_id: String,
    pub vault_skip: String,
    /// Settings, iMessage (imessage.rs): the Machine it was turned on for, and its connection id there.
    pub imessage_at: Option<String>,
    pub imessage_id: String,
    /// A random name for this robot, for its Machine to know which computer's it is (speak.rs).
    pub desk: String,
    /// The version that ran last, for "Updated to" after a newer one is put in place (updates.rs).
    pub ran: String,
    /// What the pages' own keys are kept under (mac_app.rs).
    #[cfg(target_os = "macos")]
    pub pages: String,
}

impl Saved {
    /// A new sign-in starts without any recording permission, even at the same address.
    pub fn set_machine(&mut self, machine: Option<crate::machine::Machine>) {
        self.signed_out = machine.is_none();
        (self.machine, self.cookie) = machine.map_or((None, None), |m| (Some(m.url), m.cookie));
        self.seen = None;
        self.record_allowed = false;
    }

    /// The same Machine at another address (Machine::moved_to): what the person turned on for it goes on there. Without
    /// this the vault and iMessage stopped being read after a change of name, and nothing said so.
    pub fn moved(&mut self, from: &str, to: &str) {
        for at in [&mut self.vault_at, &mut self.imessage_at, &mut self.exit_at] {
            if at.as_deref() == Some(from) {
                *at = Some(to.into());
            }
        }
    }

    /// What was kept, or else its second copy. One that is there and can't be read is never written over: it is put aside.
    pub fn read(file: &Path) -> Saved {
        let found = parsed(file).or_else(|| {
            let second = parsed(&second(file));
            if file.exists() {
                let _ = fs::rename(file, aside(file));
            }
            second
        });
        let mut saved = found.unwrap_or_default();
        if saved.desk.len() != 32 || !saved.desk.bytes().all(|b| b.is_ascii_hexdigit()) {
            saved.desk = crate::machine::random();
        }
        #[cfg(target_os = "macos")]
        if crate::mac_app::key(&saved.pages).is_none() {
            saved.pages = crate::machine::random();
        }
        saved
    }

    pub fn write(&self, file: &Path) -> io::Result<()> {
        if let Some(folder) = file.parent() {
            fs::create_dir_all(folder)?;
        }
        let what = serde_json::to_vec_pretty(self)?;
        whole(file, &what)?;
        whole(&second(file), &what)?;
        if self.cookie.is_none() {
            let _ = fs::remove_file(aside(file)); // signed out: no session is left anywhere
        }
        Ok(())
    }
}

fn second(file: &Path) -> PathBuf {
    file.with_extension("copy")
}

fn aside(file: &Path) -> PathBuf {
    file.with_extension("unread")
}

/// All of it is there, or what was there before: another program's own (a second one of this) never mixes with it.
fn whole(file: &Path, what: &[u8]) -> io::Result<()> {
    let fresh = file.with_extension(format!("{}.new", std::process::id()));
    let mut options = fs::OpenOptions::new();
    options.write(true).create(true).truncate(true);
    #[cfg(unix)]
    {
        use std::os::unix::fs::OpenOptionsExt;
        let _ = fs::remove_file(&fresh); // the mode only counts for a new file
        options.mode(0o600);
    }
    let done = options.open(&fresh).and_then(|mut to| {
        io::Write::write_all(&mut to, what)?;
        to.sync_all()
    }).and_then(|()| patient(|| fs::rename(&fresh, file)));
    if done.is_err() {
        let _ = fs::remove_file(&fresh);
    }
    done
}

/// On Windows another program may have the file for a moment (a virus scanner, a backup).
fn patient<T>(what: impl Fn() -> io::Result<T>) -> io::Result<T> {
    for _ in 0..if cfg!(windows) { 20 } else { 0 } {
        match what() {
            Err(error) if error.kind() != io::ErrorKind::NotFound => std::thread::sleep(std::time::Duration::from_millis(50)),
            done => return done,
        }
    }
    what()
}

/// A part that this version doesn't know the shape of (another version wrote it) goes; the rest stays.
fn parsed(file: &Path) -> Option<Saved> {
    let Value::Object(all) = serde_json::from_slice(&patient(|| fs::read(file)).ok()?).ok()? else { return None };
    let fits = |part: (String, Value)| serde_json::from_value::<Saved>(Value::Object([part.clone()].into_iter().collect())).is_ok().then_some(part);
    serde_json::from_value(Value::Object(all.into_iter().filter_map(fits).collect())).ok()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn keeps_and_reads_back_for_the_owner_only() {
        let folder = std::env::temp_dir().join(format!("machine-desktop-{}", std::process::id()));
        let file = folder.join("app.json");
        let mut s = Saved { machine: Some("https://my.example.com/".into()), cookie: Some("a=b".into()), ..Default::default() };
        s.places.insert("DP-1".into(), Corner { right: 1.0, bottom: 2.0 });
        s.write(&file).unwrap();
        s.write(&file).unwrap();
        let read = Saved::read(&file);
        #[cfg(target_os = "macos")]
        let read = Saved { pages: String::new(), ..read };
        assert_eq!(Saved { desk: String::new(), ..read }, s);
        #[cfg(unix)]
        {
            use std::os::unix::fs::PermissionsExt;
            assert_eq!(fs::metadata(&file).unwrap().permissions().mode() & 0o777, 0o600);
        }
        fs::write(&file, b"not json").unwrap();
        fs::remove_file(second(&file)).unwrap();
        let fresh = Saved::read(&file);
        assert!(fresh.desk.len() == 32 && fresh.desk != Saved::read(&file).desk);
        #[cfg(target_os = "macos")]
        let fresh = Saved { pages: String::new(), ..fresh };
        assert_eq!(Saved { desk: String::new(), ..fresh }, Saved::default());
        fs::remove_dir_all(folder).unwrap();
    }

    fn folder(name: &str) -> PathBuf {
        let folder = std::env::temp_dir().join(format!("machine-desktop-{name}-{}", std::process::id()));
        let _ = fs::remove_dir_all(&folder);
        fs::create_dir_all(&folder).unwrap();
        folder
    }

    fn one() -> Saved {
        Saved { machine: Some("https://my.example.com/".into()), cookie: Some("a=b".into()), quits: true, ..Default::default() }
    }

    #[test]
    fn a_file_that_cant_be_read_is_put_aside_and_its_copy_read() {
        let folder = folder("copy");
        let file = folder.join("app.json");
        one().write(&file).unwrap();
        for broken in [&b""[..], b"{\"machine\": \"https://my.ex", b"\0\0\0\0", b"[]"] {
            fs::write(&file, broken).unwrap();
            let read = Saved::read(&file);
            assert_eq!((read.machine, read.cookie, read.quits), (one().machine, one().cookie, true), "{broken:?}");
            assert_eq!(fs::read(aside(&file)).unwrap(), broken);
            assert!(!file.exists());
        }
        // Both: nothing is lost either
        fs::write(&file, b"half").unwrap();
        fs::write(second(&file), b"half too").unwrap();
        let read = Saved::read(&file);
        assert_eq!(read.machine, None);
        assert_eq!(fs::read(aside(&file)).unwrap(), b"half");
        read.write(&file).unwrap(); // signed out: what was put aside has no session in it any more
        assert!(!aside(&file).exists());
        fs::remove_dir_all(folder).unwrap();
    }

    #[test]
    fn what_another_version_wrote_costs_only_itself() {
        let folder = folder("version");
        let file = folder.join("app.json");
        one().write(&file).unwrap();
        let mut all: Value = serde_json::from_slice(&fs::read(&file).unwrap()).unwrap();
        (all["speak"], all["window"], all["later"]) = ("sometimes".into(), "left".into(), 1.into());
        fs::write(&file, all.to_string()).unwrap();
        let read = Saved::read(&file);
        assert_eq!((read.machine, read.cookie, read.quits, read.speak, read.window), (one().machine, one().cookie, true, Default::default(), None));
        fs::remove_dir_all(folder).unwrap();
    }

    #[test]
    fn two_that_write_at_once_never_leave_half_a_file() {
        let folder = folder("two");
        let file = folder.join("app.json");
        one().write(&file).unwrap();
        let (writes, reads) = (file.clone(), file.clone());
        let writer = std::thread::spawn(move || (0..40).all(|n| Saved { zoom: f64::from(n), ..one() }.write(&writes).is_ok()));
        for _ in 0..200 {
            assert_eq!(parsed(&reads).and_then(|s| s.cookie), one().cookie);
        }
        assert!(writer.join().unwrap());
        assert_eq!(fs::read_dir(&folder).unwrap().count(), 2); // and nothing else
        fs::remove_dir_all(folder).unwrap();
    }

    #[test]
    fn a_machine_that_moved_keeps_its_vault_and_imessage() {
        let (old, new) = ("https://old.app.themachine.computer/", "https://new.app.themachine.computer/");
        let at = |s: &str| Some(s.to_string());
        let mut saved = Saved { vault_at: at(old), vault_id: "v1".into(), imessage_at: at("https://other.example.com/"), exit_at: at(old), ..one() };
        saved.moved(old, new);
        assert_eq!((saved.vault_at, saved.exit_at, saved.vault_id.as_str()), (at(new), at(new), "v1"));
        assert_eq!(saved.imessage_at, at("https://other.example.com/"), "another Machine's stays its own");
    }

    #[test]
    fn signing_out_leaves_no_session_behind() {
        let folder = folder("out");
        let file = folder.join("app.json");
        one().write(&file).unwrap();
        Saved { machine: None, cookie: None, ..one() }.write(&file).unwrap();
        for left in fs::read_dir(&folder).unwrap() {
            assert!(!fs::read_to_string(left.unwrap().path()).unwrap().contains("a=b"));
        }
        fs::remove_dir_all(folder).unwrap();
    }
}
