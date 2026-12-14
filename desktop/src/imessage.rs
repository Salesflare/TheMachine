//! iMessage (machine/sources/imessage.py on the Machine): Messages keeps every conversation on this Mac in its own
//! database (~/Library/Messages/chat.db), so the app reads it here, read only, with macOS's own sqlite3, and sends what
//! is new to the Machine it is signed in to. The person turns it on in Settings; the Machine makes its account then
//! (imessage_connect) with a connection id every request after it carries. macOS keeps chat.db behind Full Disk Access:
//! until the person gives it, each check-in says so and Settings shows where to give it.
//!
//! Every EVERY the app checks in (imessage_rows) with the rows after its cursor (ROWS, the same text as the Machine's
//! ROWS_SQL), the names Contacts has for their numbers and addresses, and what came of the sends it took. A check-in
//! with nothing new still counts: a Mac not heard from is asleep or off, and its card on the Machine says so calmly.
//! The answer holds the replies the person approved: each goes out through Messages with AppleScript (osascript, the
//! text and the chat as its arguments, never in the script) into a conversation Messages already has, and its own row
//! in chat.db says it went. Never a new conversation, a file or a tapback.
//!
//! What stays here: attachments (their names and types go, never a file), Messages' own system rows, and everything
//! older than BOOTSTRAP days when it is first turned on. Only on a Mac, and not in the Mac App Store's build, whose
//! sandbox can't open another app's data.
use crate::machine::Machine;
use serde::Serialize;
use serde_json::{json, Map, Value};
use std::collections::HashSet;
use std::path::{Path, PathBuf};
use std::process::Command;
use std::time::{Duration, SystemTime, UNIX_EPOCH};

/// The rows a check-in takes, as the Machine reads them on a Mac of its own (machine/sources/imessage.py ROWS_SQL:
/// tests/test_imessage.py holds the two to the same text).
const ROWS: &str = "SELECT m.ROWID AS rowid,m.guid AS guid,m.text AS text,hex(m.attributedBody) AS body_hex,m.is_from_me AS from_me,m.date AS date,m.date_delivered AS delivered,m.date_read AS read,m.date_edited AS edited,m.date_retracted AS retracted,m.error AS error,m.service AS service,m.item_type AS item_type,m.associated_message_guid AS assoc_guid,m.associated_message_type AS assoc_type,{emoji} AS assoc_emoji,h.id AS handle,c.guid AS chat_guid,c.display_name AS chat_name,c.style AS chat_style,(SELECT group_concat(h2.id,char(10)) FROM chat_handle_join ch JOIN handle h2 ON h2.ROWID=ch.handle_id WHERE ch.chat_id=c.ROWID) AS members,(SELECT json_group_array(json_object('name',a.transfer_name,'mime',a.mime_type,'bytes',a.total_bytes)) FROM message_attachment_join j JOIN attachment a ON a.ROWID=j.attachment_id WHERE j.message_id=m.ROWID) AS files FROM message m JOIN chat_message_join cm ON cm.message_id=m.ROWID JOIN chat c ON c.ROWID=cm.chat_id LEFT JOIN handle h ON h.ROWID=m.handle_id WHERE m.ROWID>{after} OR (m.date>{recent} AND max(coalesce(m.date_delivered,0),coalesce(m.date_read,0),coalesce(m.date_edited,0),coalesce(m.date_retracted,0))>{since}) ORDER BY m.ROWID LIMIT {limit}";
/// Where a new connection starts (imessage.py START_SQL).
const START: &str = "SELECT coalesce((SELECT max(ROWID) FROM message WHERE date<{before}),0) AS start,coalesce((SELECT max(ROWID) FROM message),0) AS newest";
/// The person's own message just sent into a chat (imessage.py SENT_SQL).
const SENT: &str = "SELECT m.guid AS guid FROM message m JOIN chat_message_join cm ON cm.message_id=m.ROWID JOIN chat c ON c.ROWID=cm.chat_id WHERE c.guid='{chat}' AND m.is_from_me=1 AND m.ROWID>{after} ORDER BY m.ROWID DESC LIMIT 1";
/// Contacts' names for numbers and addresses (imessage.py CONTACTS_SQL).
const CONTACTS: &str = "SELECT trim(coalesce(r.ZFIRSTNAME,'')||' '||coalesce(r.ZLASTNAME,'')) AS name,r.ZORGANIZATION AS org,p.ZFULLNUMBER AS value FROM ZABCDPHONENUMBER p JOIN ZABCDRECORD r ON r.Z_PK=p.ZOWNER UNION ALL SELECT trim(coalesce(r.ZFIRSTNAME,'')||' '||coalesce(r.ZLASTNAME,'')) AS name,r.ZORGANIZATION AS org,e.ZADDRESS AS value FROM ZABCDEMAILADDRESS e JOIN ZABCDRECORD r ON r.Z_PK=e.ZOWNER";
/// Messages' AppleScript (imessage_send.py SCRIPT): the chat by its id, the text as the second argument.
const SCRIPT: &str = "on run argv\n tell application \"Messages\" to send (item 2 of argv) to chat id (item 1 of argv)\nend run";
const SQLITE: &str = "/usr/bin/sqlite3";
const OSASCRIPT: &str = "/usr/bin/osascript";
const NO_ACCESS: &str = "imessage_no_access";
/// 2001-01-01 in Unix seconds: Messages counts from there, in nanoseconds.
const APPLE_EPOCH: u64 = 978_307_200;
/// At most this many rows a read (imessage.py ROWS_MAX), and their JSON under BATCH_BYTES a request (the Machine's action
/// takes 64 KB).
const ROWS_MAX: usize = 500;
const BATCH_BYTES: usize = 60_000;
/// A message's text as it is sent, in characters: a whole one fits a request.
const TEXT_SEND: usize = 12_000;
/// How far back a new connection starts, in days (imessage.py BOOTSTRAP_DAYS).
const BOOTSTRAP: u64 = 7;
/// How often the app checks in; sooner while sends or more rows wait.
pub const EVERY: Duration = Duration::from_secs(30);
const SOON: Duration = Duration::from_secs(2);

/// Whether this build reads iMessage: on a Mac, outside the Mac App Store.
pub fn there() -> bool {
    cfg!(target_os = "macos") && cfg!(not(feature = "store"))
}

fn home() -> PathBuf {
    std::env::var_os("HOME").map(PathBuf::from).unwrap_or_default()
}

fn chat_db(home: &Path) -> PathBuf {
    home.join("Library/Messages/chat.db")
}

/// Now as Messages counts time: nanoseconds since 2001.
fn apple_now(days_back: u64) -> i64 {
    let secs = SystemTime::now().duration_since(UNIX_EPOCH).map(|d| d.as_secs()).unwrap_or(0);
    (secs.saturating_sub(APPLE_EPOCH + days_back * 86_400) as i64) * 1_000_000_000
}

pub fn rows_sql(after: i64, since: i64, recent: i64, emoji: bool) -> String {
    ROWS.replace("{emoji}", if emoji { "m.associated_message_emoji" } else { "NULL" })
        .replace("{after}", &after.to_string())
        .replace("{since}", &since.to_string())
        .replace("{recent}", &recent.to_string())
        .replace("{limit}", &ROWS_MAX.to_string())
}

/// A query of a database here, read only, with macOS's own sqlite3: its rows as JSON objects. NO_ACCESS when it can't be
/// opened (Full Disk Access not given, or Messages never used here); "column" for a column this macOS doesn't have.
fn query(db: &Path, sql: &str) -> Result<Vec<Value>, String> {
    let out = Command::new(SQLITE).arg("-readonly").arg("-json").arg(db).arg(sql).output().map_err(|_| NO_ACCESS.to_string())?;
    if !out.status.success() {
        let said = String::from_utf8_lossy(&out.stderr);
        return Err(if said.contains("no such column") { "column".into() } else { NO_ACCESS.into() });
    }
    let text = String::from_utf8_lossy(&out.stdout);
    if text.trim().is_empty() {
        return Ok(Vec::new());
    }
    match serde_json::from_str::<Value>(&text) {
        Ok(Value::Array(rows)) => Ok(rows),
        _ => Err(NO_ACCESS.into()),
    }
}

fn hex_bytes(hex: &str) -> Vec<u8> {
    (0..hex.len() / 2).filter_map(|i| u8::from_str_radix(hex.get(2 * i..2 * i + 2)?, 16).ok()).collect()
}

/// The text of an attributedBody (imessage.py body_text): the NSString in the archived NSAttributedString. After the
/// class name a '+', then its length in one byte, or 0x81 and two, 0x82 and four (little endian), then UTF-8.
pub fn body_text(blob: &[u8]) -> String {
    let Some(at) = blob.windows(8).position(|w| w == b"NSString") else { return String::new() };
    let end = (at + 16).min(blob.len());
    let Some(plus) = blob.get(at + 8..end).and_then(|s| s.iter().position(|b| *b == 0x2b)).map(|p| at + 8 + p) else { return String::new() };
    let mut i = plus + 1;
    let Some(&first) = blob.get(i) else { return String::new() };
    let size = match first {
        0x81 => {
            let s = blob.get(i + 1..i + 3).map(|b| u16::from_le_bytes([b[0], b[1]]) as usize).unwrap_or(0);
            i += 3;
            s
        }
        0x82 => {
            let s = blob.get(i + 1..i + 5).map(|b| u32::from_le_bytes([b[0], b[1], b[2], b[3]]) as usize).unwrap_or(0);
            i += 5;
            s
        }
        n => {
            i += 1;
            n as usize
        }
    };
    let end = (i + size).min(blob.len());
    blob.get(i..end).map(|b| String::from_utf8_lossy(b).into_owned()).unwrap_or_default()
}

/// A row as it goes to the Machine: its text taken out of attributedBody here (half the bytes of its hex), at most
/// TEXT_SEND characters.
pub fn prepared(mut row: Value) -> Value {
    if let Some(fields) = row.as_object_mut() {
        let hex = fields.remove("body_hex").and_then(|h| h.as_str().map(str::to_string)).unwrap_or_default();
        let text = fields.get("text").and_then(Value::as_str).map(str::to_string).filter(|t| !t.trim().is_empty())
            .unwrap_or_else(|| body_text(&hex_bytes(&hex)));
        fields.insert("text".into(), Value::String(text.chars().take(TEXT_SEND).collect()));
    }
    row
}

/// How a number or address is compared with Contacts (imessage.py key_of): an address lowercased, a number by its last
/// nine digits.
pub fn key_of(handle: &str) -> String {
    let handle = handle.trim();
    if handle.contains('@') {
        return handle.to_lowercase();
    }
    let digits: String = handle.chars().filter(char::is_ascii_digit).collect();
    if digits.len() >= 7 { digits[digits.len() - 9usize.min(digits.len())..].to_string() } else { digits }
}

fn contact_name(name: &str, org: &str) -> String {
    let name = name.split_whitespace().collect::<Vec<_>>().join(" ");
    let shown = if name.is_empty() { org.split_whitespace().collect::<Vec<_>>().join(" ") } else { name };
    shown.chars().take(80).collect()
}

/// Every AddressBook database here: Contacts keeps one, and one for each account it syncs.
fn books(home: &Path) -> Vec<PathBuf> {
    let root = home.join("Library/Application Support/AddressBook");
    let mut out = vec![root.join("AddressBook-v22.abcddb")];
    if let Ok(sources) = std::fs::read_dir(root.join("Sources")) {
        let mut found: Vec<PathBuf> = sources.flatten().map(|e| e.path().join("AddressBook-v22.abcddb")).collect();
        found.sort();
        out.extend(found);
    }
    out.into_iter().filter(|p| p.is_file()).collect()
}

/// {key_of(handle): name} for the handles in these rows that Contacts has a name for.
fn names(home: &Path, rows: &[Value]) -> Map<String, Value> {
    let wanted: HashSet<String> = rows
        .iter()
        .flat_map(|r| {
            let mut h: Vec<String> = r["members"].as_str().unwrap_or("").split('\n').filter(|s| !s.is_empty()).map(key_of).collect();
            h.extend(r["handle"].as_str().map(key_of));
            h
        })
        .collect();
    let mut out = Map::new();
    if wanted.is_empty() {
        return out;
    }
    for book in books(home) {
        for row in query(&book, CONTACTS).unwrap_or_default() {
            let key = key_of(row["value"].as_str().unwrap_or(""));
            let name = contact_name(row["name"].as_str().unwrap_or(""), row["org"].as_str().unwrap_or(""));
            if wanted.contains(&key) && !name.is_empty() && !out.contains_key(&key) {
                out.insert(key, Value::String(name));
            }
        }
    }
    out
}

/// The cursors after these rows: the last row, and the newest delivery, read, edit or unsend among them.
pub fn cursors(rows: &[Value], after: i64, since: i64) -> (i64, i64) {
    let after = rows.iter().filter_map(|r| r["rowid"].as_i64()).fold(after, i64::max);
    let since = rows
        .iter()
        .flat_map(|r| ["delivered", "read", "edited", "retracted"].map(|k| r[k].as_i64()))
        .flatten()
        .fold(since, i64::max);
    (after, since)
}

/// Rows in requests of at most ROWS_MAX rows and BATCH_BYTES of JSON; always one, empty when there are none.
pub fn batches(rows: Vec<Value>) -> Vec<Vec<Value>> {
    let mut out: Vec<Vec<Value>> = vec![Vec::new()];
    let mut bytes = 0;
    for row in rows {
        let size = row.to_string().len() + 1;
        let last = out.last_mut().unwrap();
        if !last.is_empty() && (bytes + size > BATCH_BYTES || last.len() >= ROWS_MAX) {
            out.push(Vec::new());
            bytes = 0;
        }
        bytes += size;
        out.last_mut().unwrap().push(row);
    }
    out
}

/// A chat id as Messages keeps it (imessage.py CHAT_GUID): only these go in a query or a send.
pub fn plain_chat(chat: &str) -> bool {
    let mut parts = chat.splitn(3, ';');
    let (Some(service), Some(mark), Some(rest)) = (parts.next(), parts.next(), parts.next()) else { return false };
    (2..=12).contains(&service.len())
        && service.chars().all(|c| c.is_ascii_alphabetic())
        && (mark == "+" || mark == "-")
        && (1..=200).contains(&rest.len())
        && rest.chars().all(|c| c.is_ascii_alphanumeric() || "+_.@:-".contains(c))
}

/// The osascript call that sends `body` into `chat` (imessage_send.py command).
pub fn command(chat: &str, body: &str) -> Option<Vec<String>> {
    (plain_chat(chat) && !body.is_empty() && !body.contains('\0')).then(|| vec!["-e".into(), SCRIPT.into(), chat.into(), body.into()])
}

/// osascript's error as the Machine has words for it (imessage_send.py REFUSALS).
pub fn refusal(stderr: &str) -> &'static str {
    [("(-1743)", "automation"), ("(-1728)", "no_chat"), ("(-600)", "messages_off")]
        .iter()
        .find(|(n, _)| stderr.contains(n))
        .map(|(_, c)| *c)
        .unwrap_or("failed")
}

/// One approved reply sent through Messages: what the Machine is told of it, its message's guid or why not.
fn send(home: &Path, item: &Value) -> Value {
    let id = item["id"].clone();
    let (chat, body) = (item["chat"].as_str().unwrap_or(""), item["body"].as_str().unwrap_or(""));
    let Some(args) = command(chat, body) else { return json!({"id": id, "error": "no_chat"}) };
    let db = chat_db(home);
    let Some(before) = query(&db, "SELECT coalesce(max(ROWID),0) AS n FROM message").ok().and_then(|r| r.first().and_then(|r| r["n"].as_i64())) else {
        return json!({"id": id, "error": NO_ACCESS});
    };
    let out = match Command::new(OSASCRIPT).args(&args).output() {
        Ok(out) => out,
        Err(_) => return json!({"id": id, "error": "failed"}),
    };
    if !out.status.success() {
        return json!({"id": id, "error": refusal(&String::from_utf8_lossy(&out.stderr))});
    }
    let sql = SENT.replace("{chat}", chat).replace("{after}", &before.to_string());
    for _ in 0..20 {
        // Messages writes its row as it sends
        if let Some(guid) = query(&db, &sql).ok().and_then(|r| r.first().and_then(|r| r["guid"].as_str().map(str::to_string))) {
            return json!({"id": id, "guid": guid});
        }
        std::thread::sleep(Duration::from_millis(250));
    }
    json!({"id": id})
}

/// What the reader keeps between check-ins: the cursors, what came of the sends taken, and what went wrong last.
#[derive(Default)]
pub struct Memory {
    after: Option<i64>,
    since: Option<i64>,
    sent: Vec<Value>,
    problem: Option<String>,
}

/// One check-in: rows since the cursor (from where the Machine says its reads stand, the first time), then the sends it
/// hands back. Returns whether to come back SOON.
fn round(machine: &Machine, connection: &str, memory: &mut Memory) -> Result<bool, String> {
    let home = home();
    let db = chat_db(&home);
    if memory.after.is_none() || memory.since.is_none() {
        let made = machine.imessage("imessage_connect", json!({"connection": connection}))?;
        let (after, since) = (made["after"].as_i64(), made["since"].as_i64());
        if let (Some(after), Some(since)) = (after, since) {
            (memory.after, memory.since) = (Some(after), Some(since));
        } else if let Ok(rows) = query(&db, &START.replace("{before}", &apple_now(BOOTSTRAP).to_string())) {
            let row = rows.first().cloned().unwrap_or(Value::Null);
            let key = if made["replaces"] == true { "newest" } else { "start" };
            (memory.after, memory.since) = (Some(row[key].as_i64().unwrap_or(0)), Some(apple_now(0)));
        }
    }
    let (Some(after), Some(since)) = (memory.after, memory.since) else {
        // chat.db doesn't open yet (Full Disk Access): a check-in that says so, the cursors where the Machine has them
        machine.imessage("imessage_rows", json!({"connection": connection, "rows": [], "names": {}, "after": null, "since": null,
                                                "problem": NO_ACCESS, "sent": std::mem::take(&mut memory.sent)}))?;
        memory.problem = Some(NO_ACCESS.into());
        return Ok(false);
    };
    let recent = apple_now(BOOTSTRAP);
    let read = query(&db, &rows_sql(after, since, recent, true)).or_else(|e| if e == "column" { query(&db, &rows_sql(after, since, recent, false)) } else { Err(e) });
    let (rows, problem) = match read {
        Ok(rows) => (rows, None),
        Err(_) => (Vec::new(), Some(NO_ACCESS.to_string())),
    };
    let more = rows.len() >= ROWS_MAX;
    let (new_after, new_since) = cursors(&rows, after, since);
    let names = names(&home, &rows);
    let groups = batches(rows.into_iter().map(prepared).collect());
    let last = groups.len() - 1;
    let mut soon = more;
    let mut at = after;
    for (n, group) in groups.into_iter().enumerate() {
        let (cut, stamp) = if n == last { (new_after, new_since) } else { (cursors(&group, at, since).0, since) };
        let answer = machine.imessage(
            "imessage_rows",
            json!({"connection": connection, "rows": group, "names": names, "after": cut.max(0), "since": stamp.max(0),
                   "problem": problem, "sent": std::mem::take(&mut memory.sent)}),
        )?;
        at = cut;
        memory.after = Some(cut);
        if n == last {
            memory.since = Some(stamp);
        }
        for item in answer["sends"].as_array().cloned().unwrap_or_default() {
            memory.sent.push(send(&home, &item));
            soon = true;
        }
    }
    memory.problem = problem;
    Ok(soon)
}

static MEMORY: std::sync::Mutex<Option<Memory>> = std::sync::Mutex::new(None);
static READER: std::sync::OnceLock<std::thread::Thread> = std::sync::OnceLock::new();

/// The reader: a check-in every EVERY while iMessage is on for the Machine it was turned on for.
pub fn start(app: &tauri::AppHandle) {
    use tauri::Manager;
    if !there() {
        return;
    }
    let app = app.clone();
    let reader = std::thread::spawn(move || loop {
        std::thread::park_timeout(Duration::from_secs(20)); // after the start's own work
        let mut wait = EVERY;
        loop {
            let shared = app.state::<crate::Shared>();
            let on = {
                let saved = shared.saved.lock().unwrap();
                (saved.imessage_at.is_some() && saved.imessage_at == saved.machine && !saved.imessage_id.is_empty()).then(|| saved.imessage_id.clone())
            };
            let (Some(connection), Some(machine)) = (on, shared.machine()) else { break };
            let mut memory = MEMORY.lock().unwrap().take().unwrap_or_default();
            let soon = match round(&machine, &connection, &mut memory) {
                Ok(soon) => soon,
                Err(why) => {
                    memory.problem = Some(why);
                    false
                }
            };
            *MEMORY.lock().unwrap() = Some(memory);
            if !soon {
                break;
            }
            wait = SOON;
            std::thread::sleep(wait);
        }
        std::thread::park_timeout(if wait == SOON { EVERY } else { EVERY - Duration::from_secs(20).min(EVERY) });
    });
    let _ = READER.set(reader.thread().clone());
}

/// Settings' iMessage row: there only on a Mac, whether it is on, and what went wrong last (a code ui/strings.js has
/// words for, or the Machine's own sentence).
#[derive(Serialize)]
pub struct State {
    there: bool,
    on: bool,
    problem: Option<String>,
}

#[tauri::command]
pub async fn imessage_state(app: tauri::AppHandle) -> Result<State, String> {
    use tauri::Manager;
    let shared = app.state::<crate::Shared>();
    let on = {
        let saved = shared.saved.lock().unwrap();
        saved.imessage_at.is_some() && saved.imessage_at == saved.machine && !saved.imessage_id.is_empty()
    };
    let problem = if on { MEMORY.lock().unwrap().as_ref().and_then(|m| m.problem.clone()) } else { None };
    Ok(State { there: there(), on, problem })
}

/// iMessage on or off. On: the Machine makes its account (or takes this Mac's back) first; only then is it kept here.
/// Off: the app stops reading; what the Machine has stays until it is disconnected on its card.
#[tauri::command]
pub async fn imessage_set(app: tauri::AppHandle, on: bool) -> Result<(), String> {
    use tauri::Manager;
    if !there() {
        return Err("failed".into());
    }
    let machine = app.state::<crate::Shared>().machine().ok_or("notowner")?;
    let before = {
        let shared = app.state::<crate::Shared>();
        let saved = shared.saved.lock().unwrap();
        if saved.imessage_at.as_deref() == Some(machine.url.as_str()) { saved.imessage_id.clone() } else { String::new() }
    };
    let connected = if on {
        let url = machine.url.clone();
        let name = Command::new("/usr/sbin/scutil").args(["--get", "ComputerName"]).output().ok().map(|o| String::from_utf8_lossy(&o.stdout).trim().to_string()).unwrap_or_default();
        Some(
            crate::away(move || {
                let made = machine.imessage("imessage_connect", json!({"connection": before, "name": name}))?;
                Ok((url, made["connection"].as_str().unwrap_or_default().to_string()))
            })
            .await?,
        )
    } else {
        None
    };
    let shared = app.state::<crate::Shared>();
    {
        let mut saved = shared.saved.lock().unwrap();
        saved.imessage_id = connected.as_ref().map(|c| c.1.clone()).unwrap_or_default();
        saved.imessage_at = connected.map(|c| c.0);
    }
    *MEMORY.lock().unwrap() = None; // the cursors come from the Machine again
    shared.save();
    if let Some(reader) = READER.get() {
        reader.unpark();
    }
    Ok(())
}

/// System Settings at Full Disk Access, where the person adds The Machine.
#[tauri::command]
pub fn imessage_access() -> Result<(), String> {
    if !there() {
        return Err("failed".into());
    }
    Command::new("/usr/bin/open").arg("x-apple.systempreferences:com.apple.preference.security?Privacy_AllFiles").spawn().map(|_| ()).map_err(|_| "failed".into())
}

#[cfg(test)]
mod tests {
    use super::*;

    /// The attributedBody of "Hi there" as Messages writes it (tests/test_imessage.py archived).
    fn archived(text: &str) -> Vec<u8> {
        let mut blob = b"\x04\x0bstreamtyped\x81\xe8\x03\x84\x01@\x84\x84\x84\x12NSAttributedString\x00\x84\x84\x08NSObject\x00\x85\x92\x84\x84\x84\x08NSString\x01\x94\x84\x01+".to_vec();
        let bytes = text.as_bytes();
        if bytes.len() < 0x80 {
            blob.push(bytes.len() as u8);
        } else {
            blob.push(0x81);
            blob.extend_from_slice(&(bytes.len() as u16).to_le_bytes());
        }
        blob.extend_from_slice(bytes);
        blob.extend_from_slice(b"\x86\x84\x02iI\x01");
        blob
    }

    #[test]
    fn attributed_bodies_read_as_the_machine_reads_them() {
        assert_eq!(body_text(&archived("Hi there")), "Hi there");
        let long = "é".repeat(150);
        assert_eq!(body_text(&archived(&long)), long);
        assert_eq!(body_text(b"nothing here"), "");
        let hex: String = archived("Lunch?").iter().map(|b| format!("{b:02X}")).collect();
        let row = prepared(json!({"rowid": 1, "text": null, "body_hex": hex}));
        assert_eq!(row["text"], "Lunch?");
        assert!(row.get("body_hex").is_none());
    }

    #[test]
    fn handles_compare_as_the_machine_compares_them() {
        assert_eq!(key_of("+32 470 12 34 56"), key_of("0470123456"));
        assert_eq!(key_of("Ava@Example.com "), "ava@example.com");
        assert_eq!(key_of("12345"), "12345");
    }

    #[test]
    fn sends_name_an_existing_chat_and_carry_the_text_as_an_argument() {
        let args = command("iMessage;-;+15555550100", "On my way \"now\"").unwrap();
        assert_eq!(args, ["-e", SCRIPT, "iMessage;-;+15555550100", "On my way \"now\""]);
        assert!(command("iMessage;-;x' OR 1=1", "x").is_none());
        assert!(command("any;+;chat123456", "").is_none());
        assert_eq!(refusal("execution error: Not authorized to send Apple events to Messages. (-1743)"), "automation");
        assert_eq!(refusal("boom"), "failed");
    }

    #[test]
    fn requests_stay_under_the_machines_limits() {
        let rows: Vec<Value> = (0..700).map(|i| json!({"rowid": i, "text": "x".repeat(300)})).collect();
        let groups = batches(rows);
        assert!(groups.iter().all(|g| g.len() <= ROWS_MAX && Value::Array(g.clone()).to_string().len() <= BATCH_BYTES + 2));
        assert_eq!(groups.iter().map(Vec::len).sum::<usize>(), 700);
        assert_eq!(batches(Vec::new()).len(), 1); // a check-in with nothing new still goes
        assert_eq!(cursors(&[json!({"rowid": 9, "read": 50}), json!({"rowid": 4, "delivered": 70})], 3, 10), (9, 70));
    }
}
