//! The notes the owner approved writing in their Obsidian vault (obsidian_writes.py on the Machine), and the only code
//! here that writes to a vault (vault.rs only reads). Before each look the app asks the Machine for them
//! (obsidian_writes) and writes each one only onto the note as the owner approved it: a new note only in the vault's
//! FOLDER and only where no file is, an edit only while the file's hash is still the one approved, through a hidden
//! file renamed over it. Nothing is ever deleted, no link is followed, and a note that changed since is left as it
//! is. The look right after sends what was written back like any change, and the Machine reads from it how it went.
use crate::machine::Machine;
use crate::vault::{hash_of, plain};
use serde_json::{json, Value};
use std::fs;
use std::io::Write;
use std::path::{Path, PathBuf};

/// Where a new note goes, in the vault's top folder.
pub const FOLDER: &str = "The Machine";
/// The longest path the Machine takes (obsidian.py PATH_MAX).
const PATH_MAX: usize = 512;

/// The file of a note's path in the vault, when every part of it is a plain name and nothing on the way is a link.
fn file_of(root: &Path, path: &str) -> Option<PathBuf> {
    if !path.ends_with(".md") || path.len() > PATH_MAX {
        return None;
    }
    let mut file = root.to_path_buf();
    for part in path.split('/') {
        if !plain(part) {
            return None;
        }
        file.push(part);
        if fs::symlink_metadata(&file).is_ok_and(|m| m.file_type().is_symlink()) {
            return None;
        }
    }
    Some(file)
}

/// One approved write, only onto the note as it was approved. Returns whether it was written.
pub fn write(root: &Path, item: &Value) -> bool {
    let (Some(path), Some(text), Some(hash)) = (item["path"].as_str(), item["text"].as_str(), item["hash"].as_str()) else {
        return false;
    };
    if hash_of(text.as_bytes()) != hash || !root.is_dir() {
        return false;
    }
    let Some(file) = file_of(root, path) else { return false };
    let Some(dir) = file.parent() else { return false };
    match item["base"].as_str() {
        None => {
            // a new note: a file of its own in FOLDER, never over one that is there
            let name = path.strip_prefix(FOLDER).and_then(|rest| rest.strip_prefix('/'));
            if name.is_none_or(|n| n.contains('/')) || (fs::create_dir(dir).is_err() && !dir.is_dir()) {
                return false;
            }
            let Ok(mut out) = fs::OpenOptions::new().write(true).create_new(true).open(&file) else { return false };
            out.write_all(text.as_bytes()).and_then(|_| out.sync_all()).is_ok()
        }
        Some(base) => {
            // an edit: only while the note is the one approved, the new text whole in a hidden file renamed over it
            let Ok(bytes) = fs::read(&file) else { return false };
            if hash_of(&bytes) != base {
                return false;
            }
            let temp = dir.join(format!(".{}.machine", crate::machine::random()));
            let made = fs::OpenOptions::new().write(true).create_new(true).open(&temp).and_then(|mut out| {
                out.write_all(text.as_bytes())?;
                out.sync_all()
            });
            if made.is_err() || fs::rename(&temp, &file).is_err() {
                let _ = fs::remove_file(&temp);
                return false;
            }
            true
        }
    }
}

/// The Machine's approved writes for this vault, each written or left. Returns the paths written, so the look right
/// after sends them back at once. A Machine from before has none.
pub fn run(machine: &Machine, root: &Path, connection: &str) -> Vec<String> {
    let Ok(answer) = machine.obsidian("obsidian_writes", json!({"connection": connection})) else { return Vec::new() };
    answer["writes"]
        .as_array()
        .into_iter()
        .flatten()
        .filter(|item| write(root, item))
        .filter_map(|item| item["path"].as_str().map(String::from))
        .collect()
}

#[cfg(test)]
mod tests {
    use super::*;

    fn vault() -> PathBuf {
        let root = std::env::temp_dir().join(format!("vault-write-{}", crate::machine::random()));
        fs::create_dir_all(root.join("Projects")).unwrap();
        fs::write(root.join("Plan.md"), "- [ ] Call Avery").unwrap();
        root
    }

    fn item(path: &str, base: Option<&str>, text: &str) -> Value {
        json!({"path": path, "base": base, "text": text, "hash": hash_of(text.as_bytes())})
    }

    #[test]
    fn an_edit_lands_only_on_the_note_as_approved() {
        let root = vault();
        let base = hash_of(b"- [ ] Call Avery");
        assert!(write(&root, &item("Plan.md", Some(&base), "- [x] Call Avery")));
        assert_eq!(fs::read_to_string(root.join("Plan.md")).unwrap(), "- [x] Call Avery");
        // changed since: left as it is
        assert!(!write(&root, &item("Plan.md", Some(&base), "- [ ] Call Avery today")));
        assert_eq!(fs::read_to_string(root.join("Plan.md")).unwrap(), "- [x] Call Avery");
        // a text that isn't the one approved (its hash) is never written
        let mut wrong = item("Plan.md", Some(&hash_of(b"- [x] Call Avery")), "new");
        wrong["hash"] = json!("0000000000000000");
        assert!(!write(&root, &wrong));
        assert!(fs::read_dir(&root).unwrap().all(|e| !e.unwrap().file_name().to_string_lossy().ends_with(".machine")));
        fs::remove_dir_all(root).unwrap();
    }

    #[test]
    fn a_new_note_goes_in_its_folder_and_never_over_a_file() {
        let root = vault();
        assert!(write(&root, &item("The Machine/Agenda.md", None, "# Agenda\n")));
        assert_eq!(fs::read_to_string(root.join("The Machine/Agenda.md")).unwrap(), "# Agenda\n");
        assert!(!write(&root, &item("The Machine/Agenda.md", None, "other")));
        assert_eq!(fs::read_to_string(root.join("The Machine/Agenda.md")).unwrap(), "# Agenda\n");
        for path in ["Plan.md", "Projects/New.md", "The Machine/Deep/New.md", "The Machine/../Plan.md", "The Machine/.hidden.md"] {
            assert!(!write(&root, &item(path, None, "x")), "{path}");
        }
        assert_eq!(fs::read_to_string(root.join("Plan.md")).unwrap(), "- [ ] Call Avery");
        fs::remove_dir_all(root).unwrap();
    }

    #[cfg(unix)]
    #[test]
    fn a_link_is_never_followed() {
        let root = vault();
        let outside = vault();
        std::os::unix::fs::symlink(&outside, root.join("The Machine")).unwrap();
        assert!(!write(&root, &item("The Machine/Agenda.md", None, "x")));
        assert!(!outside.join("Agenda.md").exists());
        fs::remove_dir_all(root).unwrap();
        fs::remove_dir_all(outside).unwrap();
    }
}
