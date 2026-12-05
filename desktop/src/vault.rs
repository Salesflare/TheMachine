//! Obsidian (machine/sources/obsidian.py on the Machine): an Obsidian vault is a folder of Markdown files on this computer,
//! so the app reads it here and sends its notes to the Machine it is signed in to. Nothing here writes, moves or deletes
//! a file in a vault: the notes the owner approved writing go through vault_write.rs alone, right before a look. The person picks the vault in Settings and saves; the Machine makes its account then
//! (obsidian_connect) with a connection id that every request after it carries, so only this app sends this vault's
//! notes (another vault gets a new one). Every EVERY the app reads the vault, compares each note's hash with what the
//! Machine has (obsidian_known) and sends what differs (obsidian_notes): a new or changed note whole, and a note the
//! Machine has that is no longer here as gone (deleted, renamed or left out since). A read that couldn't open a folder or
//! an entry sends no gone notes. Over the link the app already has (machine.rs action): TLS to a hosted Machine, the
//! person's own Network to their own.
//!
//! What stays here: hidden folders and files (.obsidian, .trash, .git), anything but .md, a note over FILE_MAX, a link
//! (never followed, so nothing outside the vault is read), and the folders the person leaves out. A note changed in the
//! last STILL waits for the next look, so one being typed is sent once it rests.
//!
//! Not in the Mac App Store's build: its sandbox reads a folder the person picked only while it stays open, and keeping
//! it needs a security-scoped bookmark (later).
use crate::machine::Machine;
use serde::Serialize;
use serde_json::{json, Value};
use sha2::{Digest, Sha256};
use std::collections::{HashMap, HashSet};
use std::fs;
use std::path::{Path, PathBuf};
use std::time::{Duration, Instant, SystemTime, UNIX_EPOCH};

/// At most this many operations a request, and their JSON under BATCH_BYTES (the Machine's action takes 64 KB).
pub const MAX_OPS: usize = 200;
const BATCH_BYTES: usize = 60_000;
/// A note's text as the Machine keeps it, in characters (obsidian.py TEXT_MAX).
const TEXT_MAX: usize = 40_000;
/// A note larger than this stays here (help: "Notes over 1 MB").
const FILE_MAX: u64 = 1_000_000;
/// The longest path the Machine takes (obsidian.py PATH_MAX), and how deep folders are read.
const PATH_MAX: usize = 512;
const DEPTH_MAX: usize = 32;
/// A note changed this recently is sent at the next look.
const STILL: Duration = Duration::from_secs(120);
/// How often the vault is read, and how often what the Machine has is asked again in full.
pub const EVERY: Duration = Duration::from_secs(300);
const KNOWN_AGAIN: Duration = Duration::from_secs(86_400);

/// A note found in the vault: its path there ('/' between folders), its file, when it changed and its size.
#[derive(Debug, Clone, PartialEq)]
pub struct Found {
    pub path: String,
    pub file: PathBuf,
    pub mtime_ms: u64,
    pub size: u64,
    /// Changed in the last STILL: it stays the Machine's as it is until the next look.
    pub fresh: bool,
}

/// A vault Obsidian itself knows (its obsidian.json): the folder's name and its path.
#[derive(Debug, Clone, Serialize, PartialEq)]
pub struct Known {
    pub name: String,
    pub path: String,
}

fn hex(bytes: &[u8]) -> String {
    bytes.iter().map(|b| format!("{b:02x}")).collect()
}

/// A note's key, as the Machine makes it (obsidian.key_of): a hash of its path, so the path is never an id there.
pub fn key_of(path: &str) -> String {
    let mut text = b"obsidian\n".to_vec();
    text.extend_from_slice(path.as_bytes());
    hex(&Sha256::digest(&text))[..32].to_string()
}

/// A file's hash as the Machine compares it: the first 16 hex of its SHA-256.
pub fn hash_of(bytes: &[u8]) -> String {
    hex(&Sha256::digest(bytes))[..16].to_string()
}

/// The folders left out, as the person typed them, one per line: relative to the vault, '/' between folders.
pub fn left_out(typed: &str) -> Vec<String> {
    let mut out: Vec<String> = typed
        .lines()
        .map(|l| l.trim().replace('\\', "/").trim_matches('/').to_string())
        .filter(|l| !l.is_empty() && !l.split('/').any(|p| p.is_empty() || p == "." || p == ".."))
        .collect();
    out.dedup();
    out.truncate(100);
    out
}

fn skipped(path: &str, skip: &[String]) -> bool {
    skip.iter().any(|s| path == s || path.strip_prefix(s.as_str()).is_some_and(|rest| rest.starts_with('/')))
}

/// A name the Machine takes as part of a path (obsidian.clean_path): not hidden, no backslash or control character.
pub(crate) fn plain(name: &str) -> bool {
    !name.is_empty() && !name.starts_with('.') && !name.contains('\\') && !name.chars().any(|c| c.is_control() || matches!(c, '\u{200b}'..='\u{200f}' | '\u{202a}'..='\u{202e}' | '\u{2066}'..='\u{2069}' | '\u{feff}'))
}

fn millis(at: SystemTime) -> u64 {
    at.duration_since(UNIX_EPOCH).map(|d| d.as_millis() as u64).unwrap_or(0)
}

/// The notes in a vault, less what stays here, and whether every folder and entry could be read (when not, a note
/// missing from it may still be there: nothing is sent as gone). Never follows a link, so it reads only inside the vault.
pub fn scan(root: &Path, skip: &[String], now: SystemTime) -> (Vec<Found>, bool) {
    let mut found = Vec::new();
    let mut whole = true;
    let mut folders = vec![(root.to_path_buf(), String::new(), 0usize)];
    while let Some((folder, at, depth)) = folders.pop() {
        let Ok(entries) = fs::read_dir(&folder) else {
            whole = false;
            continue;
        };
        for entry in entries {
            let Ok(entry) = entry else {
                whole = false;
                continue;
            };
            let Some(name) = entry.file_name().to_str().map(str::to_string) else { continue };
            let Ok(kind) = entry.file_type() else {
                whole = false;
                continue;
            };
            if !plain(&name) || kind.is_symlink() {
                continue;
            }
            let path = if at.is_empty() { name.clone() } else { format!("{at}/{name}") };
            if path.len() > PATH_MAX || skipped(&path, skip) {
                continue;
            }
            if kind.is_dir() {
                if depth < DEPTH_MAX {
                    folders.push((entry.path(), path, depth + 1));
                }
                continue;
            }
            if !kind.is_file() || name.len() <= 3 || !name.to_lowercase().ends_with(".md") {
                continue;
            }
            let Ok(meta) = entry.metadata() else {
                whole = false;
                continue;
            };
            if meta.len() > FILE_MAX {
                continue;
            }
            let changed = meta.modified().unwrap_or(now);
            let fresh = now.duration_since(changed).map(|d| d < STILL).unwrap_or(true);
            found.push(Found { path, file: entry.path(), mtime_ms: millis(changed).max(1), size: meta.len(), fresh });
        }
    }
    found.sort_by(|a, b| a.path.cmp(&b.path));
    (found, whole)
}

/// A note's text as the Machine keeps it: UTF-8 (what isn't becomes �), at most TEXT_MAX characters.
fn text_of(bytes: &[u8]) -> String {
    String::from_utf8_lossy(bytes).chars().take(TEXT_MAX).collect()
}

/// The operations in requests the Machine takes: at most MAX_OPS each, their JSON under BATCH_BYTES. A note too large
/// for a request alone is cut until it fits (its hash stays the file's, so it isn't sent again).
pub fn batches(ops: Vec<Value>) -> Vec<Vec<Value>> {
    let mut out: Vec<Vec<Value>> = Vec::new();
    let (mut batch, mut bytes) = (Vec::new(), 0usize);
    for mut op in ops {
        let mut size = op.to_string().len() + 1;
        while size > BATCH_BYTES {
            let text = op["text"].as_str().unwrap_or_default();
            let chars = text.chars().count();
            let keep = chars.saturating_sub((chars / 8).max(size - BATCH_BYTES + 16).min(chars));
            op["text"] = json!(text.chars().take(keep).collect::<String>());
            size = op.to_string().len() + 1;
            if keep == 0 {
                break;
            }
        }
        if !batch.is_empty() && (batch.len() == MAX_OPS || bytes + size > BATCH_BYTES) {
            out.push(std::mem::take(&mut batch));
            bytes = 0;
        }
        bytes += size;
        batch.push(op);
    }
    if !batch.is_empty() {
        out.push(batch);
    }
    out
}

/// What the app has of a vault while it runs: the Machine's notes (key -> hash), and each file's hash by its time and
/// size, so a note that didn't change is never read again.
#[derive(Default)]
pub struct Memory {
    /// The Machine, the vault's folder and its connection id.
    of: (String, String, String),
    known: Option<HashMap<String, String>>,
    asked: Option<Instant>,
    hashes: HashMap<String, (u64, u64, String)>,
    /// A full read of this vault ended at the Machine (`done`) since the app started.
    done: bool,
    pub notes: Option<usize>,
    pub problem: Option<String>,
    pub read_at: Option<u64>,
}

/// What the Machine has of the vault, every page.
fn known(machine: &Machine, connection: &str) -> Result<HashMap<String, String>, String> {
    let (mut out, mut after) = (HashMap::new(), String::new());
    loop {
        let page = machine.obsidian("obsidian_known", json!({"after": after, "connection": connection}))?;
        let rows = page["known"].as_array().cloned().unwrap_or_default();
        for row in &rows {
            if let (Some(key), Some(hash)) = (row[0].as_str(), row[1].as_str()) {
                out.insert(key.to_string(), hash.to_string());
            }
        }
        match rows.last().and_then(|r| r[0].as_str()) {
            Some(last) if page["more"] == json!(true) => after = last.to_string(),
            _ => return Ok(out),
        }
    }
}

/// One look at the vault: what differs goes to the Machine, and a note just written (vault_write.rs) at once. Returns
/// how many operations were sent.
pub fn round(machine: &Machine, root: &Path, skip: &[String], connection: &str, memory: &mut Memory, wrote: &[String]) -> Result<usize, String> {
    let of = (machine.url.clone(), root.to_string_lossy().into_owned(), connection.to_string());
    if memory.of != of {
        *memory = Memory { of, ..Memory::default() };
    }
    if !root.is_dir() {
        return Err("vault".into());
    }
    if memory.known.is_none() || memory.asked.is_none_or(|at| at.elapsed() > KNOWN_AGAIN) {
        memory.known = Some(known(machine, connection)?);
        memory.asked = Some(Instant::now());
    }
    let vault = root.file_name().map(|n| n.to_string_lossy().into_owned()).unwrap_or_default();
    let (found, whole) = scan(root, skip, SystemTime::now());
    let have = memory.known.as_ref().cloned().unwrap_or_default();
    let mut ops = Vec::new();
    let mut sent: Vec<(String, Option<String>)> = Vec::new();
    for note in found.iter().filter(|n| !n.fresh || wrote.contains(&n.path)) {
        let key = key_of(&note.path);
        let cached = memory.hashes.get(&note.path).filter(|(m, s, _)| *m == note.mtime_ms && *s == note.size).map(|c| c.2.clone());
        if cached.is_some() && cached.as_ref() == have.get(&key) {
            continue;
        }
        let Ok(bytes) = fs::read(&note.file) else { continue };
        let hash = hash_of(&bytes);
        memory.hashes.insert(note.path.clone(), (note.mtime_ms, note.size, hash.clone()));
        if have.get(&key) == Some(&hash) {
            continue;
        }
        ops.push(json!({"op": "note", "path": note.path, "mtime_ms": note.mtime_ms, "hash": hash, "text": text_of(&bytes)}));
        sent.push((key, Some(hash)));
    }
    let here: HashSet<String> = found.iter().map(|n| key_of(&n.path)).collect();
    let mut gone: Vec<&String> = have.keys().filter(|k| whole && !here.contains(*k)).collect();
    gone.sort();
    for key in gone {
        ops.push(json!({"op": "gone", "key": key}));
        sent.push((key.clone(), None));
    }
    memory.hashes.retain(|path, _| found.iter().any(|n| &n.path == path));
    let count = ops.len();
    let mut groups = batches(ops);
    if groups.is_empty() && !memory.done {
        groups.push(Vec::new()); // nothing differs: still tell the Machine its copy is whole
    }
    let last = groups.len().saturating_sub(1);
    let mut at = 0;
    for (n, group) in groups.into_iter().enumerate() {
        let size = group.len();
        machine.obsidian("obsidian_notes", json!({"ops": group, "vault": vault, "done": n == last, "connection": connection}))?;
        let known = memory.known.get_or_insert_with(HashMap::new);
        for (key, hash) in &sent[at..at + size] {
            match hash {
                Some(hash) => known.insert(key.clone(), hash.clone()),
                None => known.remove(key),
            };
        }
        at += size;
    }
    memory.done = true;
    memory.notes = memory.known.as_ref().map(HashMap::len);
    memory.read_at = Some(millis(SystemTime::now()));
    Ok(count)
}

/// The vaults Obsidian lists in its own settings on this computer (obsidian.json), those whose folder is there.
pub fn vaults() -> Vec<Known> {
    let mut out: Vec<Known> = Vec::new();
    for file in settings_files() {
        let Ok(text) = fs::read_to_string(&file) else { continue };
        let Ok(json) = serde_json::from_str::<Value>(&text) else { continue };
        let Some(listed) = json["vaults"].as_object() else { continue };
        for vault in listed.values() {
            let Some(path) = vault["path"].as_str() else { continue };
            let folder = Path::new(path);
            if !folder.is_dir() || out.iter().any(|k| k.path == path) {
                continue;
            }
            let name = folder.file_name().map(|n| n.to_string_lossy().into_owned()).unwrap_or_else(|| path.to_string());
            out.push(Known { name, path: path.to_string() });
        }
    }
    out.sort_by(|a, b| a.name.to_lowercase().cmp(&b.name.to_lowercase()));
    out
}

fn settings_files() -> Vec<PathBuf> {
    let home = std::env::var_os(if cfg!(windows) { "USERPROFILE" } else { "HOME" }).map(PathBuf::from);
    let mut out = Vec::new();
    if cfg!(windows) {
        out.extend(std::env::var_os("APPDATA").map(|a| PathBuf::from(a).join("obsidian")));
    } else if cfg!(target_os = "macos") {
        out.extend(home.as_ref().map(|h| h.join("Library/Application Support/obsidian")));
    } else {
        let config = std::env::var_os("XDG_CONFIG_HOME").map(PathBuf::from).or_else(|| home.as_ref().map(|h| h.join(".config")));
        out.extend(config.map(|c| c.join("obsidian")));
        if let Some(h) = &home {
            out.push(h.join(".var/app/md.obsidian.Obsidian/config/obsidian")); // Flatpak
            out.push(h.join("snap/obsidian/current/.config/obsidian")); // Snap
        }
    }
    out.into_iter().map(|f| f.join("obsidian.json")).collect()
}

/// What the app has read of the vault picked, for Settings; and the reader, woken when the person picks another.
static MEMORY: std::sync::Mutex<Option<Memory>> = std::sync::Mutex::new(None);
static READER: std::sync::OnceLock<std::thread::Thread> = std::sync::OnceLock::new();

/// The reader: a look at the vault picked every EVERY, while signed in to the Machine it was picked for. What went wrong
/// is kept for Settings (the Machine's own sentence, or a code ui/strings.js has words for) and tried again next time.
#[cfg(not(feature = "store"))]
pub fn start(app: &tauri::AppHandle) {
    use tauri::Manager;
    let app = app.clone();
    let reader = std::thread::spawn(move || loop {
        std::thread::park_timeout(Duration::from_secs(20)); // after the start's own work; a vault just picked within it
        let shared = app.state::<crate::Shared>();
        let picked = {
            let saved = shared.saved.lock().unwrap();
            saved.vault.clone().filter(|_| saved.vault_at.is_some() && saved.vault_at == saved.machine).map(|v| (v, left_out(&saved.vault_skip), saved.vault_id.clone()))
        };
        if let (Some((vault, skip, connection)), Some(machine)) = (picked, shared.machine()) {
            let mut memory = MEMORY.lock().unwrap().take().unwrap_or_default();
            let wrote = crate::vault_write::run(&machine, Path::new(&vault), &connection);
            match round(&machine, Path::new(&vault), &skip, &connection, &mut memory, &wrote) {
                Ok(_) => memory.problem = None,
                Err(why) => memory.problem = Some(why),
            }
            *MEMORY.lock().unwrap() = Some(memory);
        }
        std::thread::park_timeout(EVERY - Duration::from_secs(20));
    });
    let _ = READER.set(reader.thread().clone());
}

/// Settings' Obsidian row: the vaults Obsidian knows here, the one picked, the folders left out, and how it goes.
#[derive(Serialize)]
pub struct State {
    /// Not in the Mac App Store's build.
    there: bool,
    vaults: Vec<Known>,
    picked: Option<String>,
    skip: String,
    notes: Option<usize>,
    problem: Option<String>,
}

#[tauri::command]
pub async fn vault_state(app: tauri::AppHandle) -> Result<State, String> {
    use tauri::Manager;
    crate::away(move || {
        let shared = app.state::<crate::Shared>();
        let (picked, skip) = {
            let saved = shared.saved.lock().unwrap();
            let here = saved.vault_at.is_some() && saved.vault_at == saved.machine; // picked for another Machine: pick again
            (saved.vault.clone().filter(|_| here), saved.vault_skip.clone())
        };
        let memory = MEMORY.lock().unwrap();
        let mine = memory.as_ref().filter(|m| picked.as_deref().is_some_and(|p| m.of.1 == p));
        Ok(State {
            there: cfg!(not(feature = "store")),
            vaults: if cfg!(feature = "store") { Vec::new() } else { vaults() },
            picked,
            skip,
            notes: mine.and_then(|m| m.notes),
            problem: mine.and_then(|m| m.problem.clone()),
        })
    })
    .await
}

/// A vault picked (its folder), or none: reading stops, what the Machine has stays until it is disconnected on its card.
/// The Machine makes the account for it first; only then is it kept here. The same folder again keeps its connection
/// (its folders left out changed); another folder gets a new one, and the Machine lets the old vault's notes go.
#[tauri::command]
pub async fn vault_set(app: tauri::AppHandle, path: Option<String>, skip: String) -> Result<(), String> {
    use tauri::Manager;
    if cfg!(feature = "store") {
        return Err("failed".into());
    }
    let machine = app.state::<crate::Shared>().machine().ok_or("notowner")?;
    let path = path.map(|p| p.trim().to_string()).filter(|p| !p.is_empty());
    let before = {
        let shared = app.state::<crate::Shared>();
        let saved = shared.saved.lock().unwrap();
        let same = saved.vault.is_some() && saved.vault == path && saved.vault_at.as_deref() == Some(machine.url.as_str());
        if same { saved.vault_id.clone() } else { String::new() }
    };
    let connected = match &path {
        Some(folder) => Some({
            let (folder, url) = (PathBuf::from(folder), machine.url.clone());
            let name = folder.file_name().map(|n| n.to_string_lossy().into_owned()).unwrap_or_default();
            crate::away(move || {
                if !folder.is_dir() || name.is_empty() {
                    return Err("vault".to_string());
                }
                let made = machine.obsidian("obsidian_connect", json!({"vault": name, "connection": before}))?;
                Ok((url, made["connection"].as_str().unwrap_or_default().to_string()))
            })
            .await?
        }),
        None => None,
    };
    let shared = app.state::<crate::Shared>();
    {
        let mut saved = shared.saved.lock().unwrap();
        saved.vault = path;
        saved.vault_id = connected.as_ref().map(|c| c.1.clone()).unwrap_or_default();
        saved.vault_at = connected.map(|c| c.0);
        saved.vault_skip = left_out(&skip).join("\n");
    }
    shared.save();
    if let Some(reader) = READER.get() {
        reader.unpark();
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    fn vault() -> PathBuf {
        let root = std::env::temp_dir().join(format!("vault-{}", crate::machine::random()));
        for folder in ["Projects", "Private/Diary", ".obsidian", ".trash", "Attachments"] {
            fs::create_dir_all(root.join(folder)).unwrap();
        }
        for (file, text) in [
            ("Plan.md", "- [ ] Call Avery"),
            ("Projects/Spring fair.md", "# Fair"),
            ("Private/Diary/Today.md", "secret"),
            (".obsidian/workspace.md", "x"),
            (".trash/Old.md", "old"),
            ("Attachments/photo.png", "png"),
            ("Projects/.hidden.md", "x"),
            ("Projects/data.json", "{}"),
        ] {
            fs::write(root.join(file), text).unwrap();
        }
        fs::write(root.join("Big.md"), vec![b'a'; FILE_MAX as usize + 1]).unwrap();
        root
    }

    #[test]
    fn keys_and_hashes_are_the_machines() {
        // obsidian.key_of('Projects/Plan.md') in machine/sources/obsidian.py
        assert_eq!(key_of("Projects/Plan.md"), hex(&Sha256::digest(b"obsidian\nProjects/Plan.md"))[..32]);
        assert_eq!(key_of("Plan.md").len(), 32);
        assert_eq!(hash_of(b"abc"), "ba7816bf8f01cfea");
    }

    #[test]
    fn hidden_folders_attachments_big_notes_and_left_out_folders_stay_here() {
        let root = vault();
        let later = SystemTime::now() + Duration::from_secs(600);
        let paths: Vec<String> = scan(&root, &left_out(" Private/ \n../x\n"), later).0.into_iter().map(|f| f.path).collect();
        assert_eq!(paths, ["Plan.md", "Projects/Spring fair.md"]);
        let (all, whole) = scan(&root, &[], later);
        assert!(whole);
        let all: Vec<String> = all.into_iter().map(|f| f.path).collect();
        assert!(all.contains(&"Private/Diary/Today.md".to_string()));
        assert!(!skipped("Privateer/a.md", &left_out("Private")));
        let now: Vec<bool> = scan(&root, &[], SystemTime::now()).0.into_iter().map(|f| f.fresh).collect();
        assert!(now.iter().all(|f| *f)); // just written: sent at the next look
        let _ = fs::remove_dir_all(&root);
    }

    #[cfg(unix)]
    #[test]
    fn a_link_out_of_the_vault_is_never_followed() {
        let root = vault();
        let outside = std::env::temp_dir().join(format!("outside-{}", crate::machine::random()));
        fs::create_dir_all(&outside).unwrap();
        fs::write(outside.join("Keys.md"), "secret").unwrap();
        std::os::unix::fs::symlink(&outside, root.join("Linked")).unwrap();
        std::os::unix::fs::symlink(outside.join("Keys.md"), root.join("Keys.md")).unwrap();
        let later = SystemTime::now() + Duration::from_secs(600);
        assert!(scan(&root, &[], later).0.iter().all(|f| !f.path.contains("Keys") && !f.path.starts_with("Linked")));
        let _ = fs::remove_dir_all(&root);
        let _ = fs::remove_dir_all(&outside);
    }

    #[cfg(unix)]
    #[test]
    fn a_folder_it_cant_open_makes_the_read_partial() {
        use std::os::unix::fs::PermissionsExt;
        let root = vault();
        fs::set_permissions(root.join("Projects"), fs::Permissions::from_mode(0o000)).unwrap();
        let readable = fs::read_dir(root.join("Projects")).is_ok(); // root reads it anyway
        let (_, whole) = scan(&root, &[], SystemTime::now() + Duration::from_secs(600));
        fs::set_permissions(root.join("Projects"), fs::Permissions::from_mode(0o755)).unwrap();
        assert_eq!(whole, readable); // partial: round sends no gone notes then
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn requests_stay_under_the_machines_limits() {
        let ops: Vec<Value> = (0..450).map(|i| json!({"op": "note", "path": format!("N{i}.md"), "text": "x".repeat(300)})).collect();
        let groups = batches(ops);
        assert!(groups.iter().all(|g| g.len() <= MAX_OPS && Value::Array(g.clone()).to_string().len() <= BATCH_BYTES + 2));
        assert_eq!(groups.iter().map(Vec::len).sum::<usize>(), 450);
        let big = batches(vec![json!({"op": "note", "path": "Big.md", "text": "é\"".repeat(TEXT_MAX / 2)})]);
        assert_eq!(big.len(), 1);
        assert!(big[0][0].to_string().len() < BATCH_BYTES);
        assert!(!big[0][0]["text"].as_str().unwrap().is_empty());
    }

    #[test]
    fn plain_names_only() {
        for bad in [".obsidian", "a\\b.md", "a\nb.md", "a\u{202e}b.md", ""] {
            assert!(!plain(bad), "{bad:?}");
        }
        assert!(plain("Spring fair (1).md"));
        assert_eq!(left_out("a/b/\n\\c\\d\n\n./x\na/../b"), ["a/b", "c/d"]);
    }
}
