//! A Machine that runs on this same computer. The app is let in at its own address (http://127.0.0.1:<port>) the way a
//! browser there is (the Machine's machine/web/local_sign_in.py): `assistant open --link --json` gives a link that works
//! once, for two minutes, and its secret becomes a session (machine::enter). Nobody types an address and it needs no
//! Tailscale. Only the installer's own command is run (~/.local/bin/assistant, never one found on the PATH), as the
//! person, when its file is theirs and nobody else may write it (`theirs`), and only what it prints in that one form
//! is taken. Not on Windows, where the Machine is inside WSL, nor in the Mac App Store's build, which
//! may start no other program: there the account or the address signs in, as before.
use crate::machine::Machine;
use std::io::Read;
use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};
use std::time::{Duration, Instant};
use url::Url;

/// What it says when no Machine here lets it in (ui/strings.js).
pub const NOT_HERE: &str = "nothere";
/// How long the command gets. It asks the Machine's service one thing.
const WAIT: Duration = Duration::from_secs(30);

/// A saved address that is one of these. In a sandbox build http://127.0.0.1:<port> is smoke/'s made-up Machine, an
/// address like any other (its way out and its name in the menu are checked there), unless smoke/ names a stand-in
/// command (MACHINE_SANDBOX_HERE).
pub fn is(machine: &str) -> bool {
    if cfg!(feature = "sandbox") && std::env::var_os("MACHINE_SANDBOX_HERE").is_none() {
        return false;
    }
    Url::parse(machine).is_ok_and(|u| u.scheme() == "http" && u.host_str() == Some("127.0.0.1") && u.port().is_some() && u.path() == "/")
}

/// "This computer" as the address the person typed: localhost. The command knows the port.
pub fn typed(text: &str) -> bool {
    text.trim().eq_ignore_ascii_case("localhost")
}

/// The installer's command. A sandbox build never looks for the person's own: smoke/ names a stand-in.
fn program() -> Option<PathBuf> {
    if cfg!(any(windows, feature = "store")) {
        return None;
    }
    let home = PathBuf::from(std::env::var_os("HOME")?);
    #[cfg(feature = "sandbox")]
    let at = PathBuf::from(std::env::var_os("MACHINE_SANDBOX_HERE")?);
    #[cfg(not(feature = "sandbox"))]
    let at = home.join(".local/bin/assistant");
    theirs(&at, &home).then_some(at)
}

/// The file the command leads to (the installer links it to the Machine's cli.py) is a file of the home folder's owner,
/// or root's, that no group and nobody else may write.
#[cfg(unix)]
fn theirs(at: &Path, home: &Path) -> bool {
    use std::os::unix::fs::MetadataExt;
    let Ok(owner) = std::fs::metadata(home).map(|m| m.uid()) else { return false };
    std::fs::canonicalize(at).and_then(std::fs::metadata).is_ok_and(|m| m.is_file() && (m.uid() == owner || m.uid() == 0) && m.mode() & 0o022 == 0)
}

#[cfg(not(unix))]
fn theirs(_: &Path, _: &Path) -> bool {
    false
}

/// What the command printed, when it ended well and in time.
fn printed(program: &Path) -> Option<String> {
    let mut child = Command::new(program).args(["open", "--link", "--json"])
        .stdin(Stdio::null()).stdout(Stdio::piped()).stderr(Stdio::null()).spawn().ok()?;
    let until = Instant::now() + WAIT;
    loop {
        match child.try_wait() {
            Ok(Some(status)) => {
                let mut out = String::new();
                child.stdout.take()?.read_to_string(&mut out).ok()?;
                return status.success().then_some(out);
            }
            Ok(None) if Instant::now() < until => std::thread::sleep(Duration::from_millis(50)),
            _ => {
                let _ = child.kill();
                let _ = child.wait();
                return None;
            }
        }
    }
}

/// The port and the secret of the link in it: {"opened": false, "url": "http://127.0.0.1:<port>/open#<secret>"}.
fn link(printed: &str) -> Option<(u16, String)> {
    let said: serde_json::Value = serde_json::from_str(printed.trim()).ok()?;
    let url = Url::parse(said["url"].as_str()?).ok()?;
    let secret = url.fragment()?;
    let fine = url.scheme() == "http" && url.host_str() == Some("127.0.0.1") && url.path() == "/open" && url.query().is_none()
        && url.username().is_empty() && url.password().is_none()
        && (20..=200).contains(&secret.len()) && secret.bytes().all(|b| b.is_ascii_alphanumeric() || b"-_".contains(&b));
    fine.then_some((url.port()?, secret.to_string()))
}

/// Signs in to the Machine on this computer: a session of its own, for the app and its windows.
pub fn enter() -> Result<Machine, String> {
    let (port, secret) = program().and_then(|p| printed(&p)).and_then(|p| link(&p)).ok_or(NOT_HERE)?;
    crate::machine::enter(port, &secret)
}

#[cfg(test)]
mod tests {
    use super::*;

    const SECRET: &str = "abcdefghijklmnopqrstuvwxyz-_0123456789ABCDE";

    #[test]
    fn knows_this_computer() {
        for typed_as in ["localhost", " LocalHost "] {
            assert!(typed(typed_as), "{typed_as}");
        }
        // An address stays an address: a sandbox build's http://127.0.0.1:<port> is its made-up Machine (address.rs)
        for other in ["", "localhost.example.com", "127.0.0.1", "http://127.0.0.1:8787/", "https://localhost", "localhost:8787", "my.example.com", "localhost/x"] {
            assert!(!typed(other), "{other}");
        }
        assert!(is("http://127.0.0.1:8787/"));
        for other in ["https://127.0.0.1:8787/", "http://127.0.0.1/", "http://localhost:8787/", "http://127.0.0.1:8787/x/", "https://my.example.com/", ""] {
            assert!(!is(other), "{other}");
        }
    }

    #[test]
    fn takes_only_its_own_link() {
        let says = |url: &str| link(&serde_json::json!({"opened": false, "url": url}).to_string());
        assert_eq!(says(&format!("http://127.0.0.1:8787/open#{SECRET}")), Some((8787, SECRET.to_string())));
        for other in [
            format!("https://127.0.0.1:8787/open#{SECRET}"), format!("http://localhost:8787/open#{SECRET}"), format!("http://127.0.0.1/open#{SECRET}"),
            format!("http://10.0.0.1:8787/open#{SECRET}"), format!("http://127.0.0.1:8787/elsewhere#{SECRET}"), format!("http://127.0.0.1:8787/open?x=1#{SECRET}"),
            format!("http://a@127.0.0.1:8787/open#{SECRET}"), "http://127.0.0.1:8787/open#short".into(), format!("http://127.0.0.1:8787/open#{SECRET}%20"),
            "http://127.0.0.1:8787/open".into(),
        ] {
            assert_eq!(says(&other), None, "{other}");
        }
        for odd in ["", "[]", "{\"opened\": true}", "not json"] {
            assert_eq!(link(odd), None, "{odd}");
        }
    }

    #[cfg(unix)]
    #[test]
    fn asks_the_command() {
        use std::os::unix::fs::PermissionsExt;
        let folder = std::env::temp_dir().join(format!("machine-desktop-here-{}", std::process::id()));
        std::fs::create_dir_all(&folder).unwrap();
        let script = |name: &str, body: &str| {
            let at = folder.join(name);
            std::fs::write(&at, format!("#!/bin/sh\n{body}\n")).unwrap();
            std::fs::set_permissions(&at, std::fs::Permissions::from_mode(0o700)).unwrap();
            at
        };
        let good = script("good", &format!("[ \"$*\" = 'open --link --json' ] && echo '{{\"opened\": false, \"url\": \"http://127.0.0.1:8787/open#{SECRET}\"}}'"));
        assert_eq!(printed(&good).and_then(|p| link(&p)), Some((8787, SECRET.to_string())));
        assert_eq!(printed(&script("fails", "echo '{}'; exit 1")), None);
        assert_eq!(printed(&folder.join("none")), None);
        // Only a file of the folder's owner that nobody else may write, also through a link, is run at all
        let link = folder.join("link");
        std::os::unix::fs::symlink(&good, &link).unwrap();
        assert!(theirs(&good, &folder) && theirs(&link, &folder));
        assert!(!theirs(&folder.join("none"), &folder) && !theirs(&folder, &folder));
        for open in [0o720, 0o702] {
            std::fs::set_permissions(&good, std::fs::Permissions::from_mode(open)).unwrap();
            assert!(!theirs(&good, &folder) && !theirs(&link, &folder), "{open:o}");
        }
        let _ = std::fs::remove_dir_all(&folder);
    }
}
