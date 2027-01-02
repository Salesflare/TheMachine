//! Talking to the person's own Machine, as the phone app's notification buttons do: api/session for the token, then
//! api/action with the Machine's own Origin. The Machine decides who its owner is. Only the actions named here are
//! ever called: a new to-do and its files, a question, the quick buttons of a to-do's notification (QUICK), which the
//! Machine only takes for that, an Obsidian vault's notes (OBSIDIAN, vault.rs) and iMessage on a Mac (IMESSAGE, imessage.rs).
//! None of them approves anything: iMessage only sends the replies the person approved on the Machine.
use crate::address;
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use std::path::{Path, PathBuf};
use std::time::Duration;
use url::Url;

/// Error codes the box has its own words for (ui/strings.js); anything else is the Machine's own sentence.
const UNREACHABLE: &str = "unreachable";
const NOT_OWNER: &str = "notowner";
pub const OFF: &str = "off";
/// What its front (deploy/Caddyfile) answers while the service restarts: a 503 that says so.
const RESTARTING: &str = "restarting";
/// How long its status may take. A busy Machine has taken over 40 s, and its dashboard waits for it as long.
const STATUS_SECONDS: u64 = 60;
/// How many looks in a row may not get an answer before the box says so: one that is busy or restarting answers again in
/// a moment. That it is restarting, or doesn't take this computer, is said at once.
const QUIET: u64 = 2;

/// Whether a look that got no answer (`problem`) is kept from the box for now, as the `missed`th in a row.
pub fn quiet(problem: &str, missed: u64) -> bool {
    missed <= QUIET && ![NOT_OWNER, RESTARTING].contains(&problem)
}

/// Whether it looks again in a moment (main.rs AGAIN) rather than at the usual time: while a miss is kept quiet, and for a
/// minute while it restarts. One that stays away is asked as often as one that answers.
pub fn soon(problem: Option<&str>, missed: u64) -> bool {
    missed > 0 && (missed <= QUIET || problem == Some(RESTARTING) && missed <= 12)
}
/// How many to-dos the box lists.
const LISTED: usize = 3;
/// How many of the questions before it a question goes with (search_ask.py's BEFORE).
const ASKED: usize = 3;

/// A Machine's address, and a hosted one's session.
#[derive(Clone)]
pub struct Machine {
    pub url: String,
    pub cookie: Option<String>,
}

/// The quick buttons of a to-do's notification that do something (PushText in the phone app): the Machine's name for each,
/// its choice and, for a snooze, until when, where the to-do names no choices of its own (an older Machine). Its others
/// (open, the draft, an answer, signing in) open the to-do, as its row does.
const QUICK: [(&str, &str, Option<&str>); 4] =
    [("prepare", "accept", None), ("snooze", "snooze", Some("tomorrow")), ("snooze2h", "snooze", Some("2h")), ("done", "complete", None)];

/// An Obsidian vault's (vault.rs; machine/sources/obsidian.py): connect it, what the Machine has, what changed.
const OBSIDIAN: [&str; 4] = ["obsidian_connect", "obsidian_known", "obsidian_notes", "obsidian_writes"];
/// iMessage on this Mac (imessage.rs; machine/sources/imessage.py): turn it on, check in with what is new.
const IMESSAGE: [&str; 2] = ["imessage_connect", "imessage_rows"];

/// Those that only open the to-do, where the rest is done.
const OPENS: [&str; 4] = ["open", "draft", "answer", "signin"];

/// A quick button, in the Machine's words: its name, and what happened after.
#[derive(Clone, Serialize, Debug, PartialEq)]
pub struct Quick {
    act: &'static str,
    name: String,
    said: String,
}

/// One of them: what the dashboard calls its state, whether the Machine is on it, and the choices of its Snooze (option,
/// words). No id: a Fleet item, or a board's follow-ups.
#[derive(Clone, Serialize, Deserialize, Debug, PartialEq)]
pub struct Todo {
    pub id: Option<String>,
    pub title: String,
    #[serde(default)]
    pub state: String,
    #[serde(default)]
    pub working: bool,
    #[serde(default)]
    pub snooze: Vec<(String, String)>,
}

/// One that was just added in the box, and whether it is in For you.
#[derive(Clone, Serialize, Deserialize, Debug, PartialEq)]
pub struct Added {
    pub id: String,
    pub title: String,
    pub state: String,
    pub working: bool,
    #[serde(default)]
    pub snooze: Vec<(String, String)>,
    pub listed: bool,
}

#[derive(Clone, Serialize, Debug, Default, PartialEq)]
pub struct Waiting {
    pub todos: Vec<Todo>,
    pub added: Vec<Added>,
    pub count: usize,
    /// The owner's first name, as the Machine gave it; '' when it gave none.
    pub name: String,
    /// Its times are 12-hour ones.
    pub hour12: bool,
    /// The Machine said what is there: none is none.
    pub known: bool,
}

/// The account names the computer by its system (Account, Security), and the Mac App Store's build as the store's app,
/// which it shows nothing to buy.
/// A Machine on this same computer (here.rs): its link's secret for a session at its own address.
pub fn enter(port: u16, secret: &str) -> Result<Machine, String> {
    let origin = format!("http://127.0.0.1:{port}");
    let answer = agent(&origin, 20).post(format!("{origin}/open")).header("Origin", origin.as_str())
        .send_json(json!({"secret": secret})).map_err(|_| UNREACHABLE)?;
    let cookie = answer.headers().get_all("set-cookie").iter()
        .filter_map(|c| c.to_str().ok()?.split(';').next().map(str::trim).map(String::from))
        .find(|c| c.strip_prefix("tm_local=").is_some_and(|v| !v.is_empty()));
    match (answer.status().as_u16(), cookie) {
        (200, Some(cookie)) => Ok(Machine { url: format!("{origin}/"), cookie: Some(cookie) }),
        _ => Err(crate::here::NOT_HERE.into()),
    }
}

pub fn user_agent() -> String {
    let store = if cfg!(feature = "store") { " store" } else { "" };
    format!("TheMachineDesktop/{} ({}){store}", crate::version(), std::env::consts::OS)
}

/// `to`: where it asks. A Machine on this computer (here.rs) is asked directly, whatever proxy the system names: its
/// session never leaves this computer.
fn agent(to: &str, seconds: u64) -> ureq::Agent {
    let config = ureq::Agent::config_builder();
    let config = if to.starts_with("http://127.0.0.1:") { config.proxy(None) } else { config };
    let config = config
        .timeout_global(Some(Duration::from_secs(seconds)))
        .max_redirects(0) // a Machine never sends the app elsewhere
        .http_status_as_error(false)
        .user_agent(user_agent());
    #[cfg(feature = "sandbox")]
    let config = match made_up() {
        Some(tls) => config.tls_config(tls),
        None => config,
    };
    config.build().into()
}

/// For smoke/: the one certificate a sandbox build checks a made-up Machine's against, instead of the known ones. No other
/// build has this.
#[cfg(feature = "sandbox")]
fn made_up() -> Option<ureq::tls::TlsConfig> {
    use ureq::tls::{Certificate, RootCerts, TlsConfig};
    let root = Certificate::from_pem(&std::fs::read(std::env::var_os("MACHINE_SANDBOX_ROOT")?).ok()?).ok()?;
    Some(TlsConfig::builder().root_certs(RootCerts::new_with_certs(&[root])).build())
}

/// What a proxy in front of a Machine answers when that isn't on: it was reached, the Machine wasn't.
fn off(status: u16) -> bool {
    (502..=504).contains(&status)
}

/// What an answer that isn't a 200 means. A hosted Machine's address sends someone who isn't signed in and a Machine that
/// is off or starting to the same place (`to`); the manifest, which needs no sign-in, is only there while the Machine is.
/// A sign-in is only taken for gone when the Machine, or the account for one that is on, says so.
fn refused(status: u16, to: &Value, account: &str, manifest: impl FnOnce() -> Result<(u16, Value), String>) -> String {
    let says = match status {
        401 | 403 => NOT_OWNER,
        300..=399 if elsewhere(to, account) => OFF,
        300..=399 => match manifest() {
            Err(_) => UNREACHABLE,
            Ok((404, _)) => OFF,
            Ok((status, _)) if off(status) => OFF,
            Ok(_) => NOT_OWNER,
        },
        status if off(status) => OFF,
        _ => UNREACHABLE,
    };
    says.into()
}

/// A page of the account that isn't its sign-in: the Machine ended, and its export is there.
fn elsewhere(to: &Value, account: &str) -> bool {
    let to = to["to"].as_str().and_then(|to| Url::parse(to).ok());
    to.is_some_and(|to| Url::parse(account).is_ok_and(|account| account.origin() == to.origin()) && to.path() != "/open")
}

/// Its JSON, or where it sends the app ("to").
fn read(mut answer: ureq::http::Response<ureq::Body>) -> (u16, Value) {
    let status = answer.status();
    if status.is_redirection() {
        let to = answer.headers().get("location").and_then(|to| to.to_str().ok());
        return (status.as_u16(), json!({ "to": to }));
    }
    let body = answer.body_mut().with_config().limit(32 << 20).read_json().unwrap_or(Value::Null);
    (status.as_u16(), body)
}

/// Redeems a hosted sign-in (its address has the verifier): the session cookies it answers with.
pub fn redeem(auth: &str) -> Result<String, String> {
    let answer = agent(auth, 20).get(auth).call().map_err(|_| UNREACHABLE)?;
    let cookies: Vec<String> = answer.headers().get_all("set-cookie").iter()
        .filter_map(|c| c.to_str().ok()?.split(';').next().map(str::trim).map(String::from))
        .filter(|c| c.split_once('=').is_some_and(|(_, v)| !v.is_empty()))
        .collect();
    if cookies.is_empty() { Err("signin".into()) } else { Ok(cookies.join("; ")) }
}

impl Machine {
    fn get(&self, path: &str) -> Result<(u16, Value), String> {
        self.get_within(path, 20)
    }

    fn get_within(&self, path: &str, seconds: u64) -> Result<(u16, Value), String> {
        let mut request = agent(&self.url, seconds).get(format!("{}{path}", self.url));
        if let Some(cookie) = &self.cookie {
            request = request.header("Cookie", cookie);
        }
        request.call().map(read).map_err(|_| UNREACHABLE.to_string())
    }

    /// One of its files, kept in this folder. Its name there; the name it would have had, when that didn't work.
    pub fn save(&self, url: &Url, folder: &Path) -> Result<PathBuf, String> {
        let last = url.path_segments().and_then(|mut s| s.next_back()).unwrap_or_default().to_string();
        let own = url.as_str().strip_prefix(&self.url).is_some_and(|path| path.starts_with("api/"));
        let mut request = agent(url.as_str(), 300).get(url.as_str());
        if let Some(cookie) = &self.cookie {
            request = request.header("Cookie", cookie);
        }
        let mut answer = own.then(|| request.call().ok()).flatten().filter(|a| a.status() == 200).ok_or_else(|| last.clone())?;
        let named = answer.headers().get("content-disposition").and_then(|h| h.to_str().ok()).and_then(file_name);
        let file = crate::files::free(folder, &named.unwrap_or_else(|| last.clone()));
        let name = file.file_name().map(|n| n.to_string_lossy().into_owned()).unwrap_or_default();
        let kept = std::fs::File::create_new(&file).and_then(|mut to| std::io::copy(&mut answer.body_mut().as_reader(), &mut to));
        match kept {
            Ok(_) => Ok(file),
            Err(_) => {
                let _ = std::fs::remove_file(&file);
                Err(name)
            }
        }
    }

    fn csrf(&self) -> Result<String, String> {
        let (status, session) = self.get("api/session")?;
        match (status, session["csrf"].as_str()) {
            (200, Some(token)) => Ok(token.into()),
            (200, None) => Err(NOT_OWNER.into()),
            _ => Err(self.refused(status, &session)),
        }
    }

    fn refused(&self, status: u16, body: &Value) -> String {
        refused(status, body, &crate::signin::account(), || self.get("manifest.webmanifest"))
    }

    /// Whether a Machine answers here, and takes this computer as its owner's.
    pub fn check(&self) -> Result<(), String> {
        let (status, body) = self.get("manifest.webmanifest")?;
        if !address::is_machine(status, &body) {
            let off = off(status) || status == 404 && self.cookie.is_some(); // a hosted one's address, without it
            return Err(if off { OFF } else { "notmachine" }.into());
        }
        self.takes()
    }

    /// Whether it takes this computer as its owner's.
    pub fn takes(&self) -> Result<(), String> {
        self.csrf().map(|_| ())
    }

    /// Whether this is the Machine at `new` now, under another name: the account sends each of its own names on to the one
    /// it has today. A name that is someone else's by now sends no one there.
    pub fn moved_to(&self, new: &str) -> bool {
        let origin = |url: &str| Url::parse(url).ok().map(|u| u.origin());
        self.url != new && self.get("").is_ok_and(|(status, to)| (300..400).contains(&status) && to["to"].as_str().is_some_and(|to| origin(to).is_some() && origin(to) == origin(new)))
    }

    /// Whether no other Machine answers at this one's host, beside its path. None: it can't be told now.
    pub fn alone(&self) -> Option<bool> {
        let host = Machine { url: format!("{}/", address::origin(&self.url)), cookie: None };
        if host.url == self.url {
            return Some(true);
        }
        let (status, body) = host.get("manifest.webmanifest").ok()?;
        Some(!address::is_machine(status, &body))
    }

    fn action(&self, name: &str, args: Value, upload: bool, seconds: u64) -> Result<Value, String> {
        match self.posted(name, args, upload.then_some("chat-file"), seconds)? {
            (200, body) => Ok(body),
            (_, body) => Err(body["error"].as_str().unwrap_or("failed").chars().take(300).collect()),
        }
    }

    /// upload: the kind of the bigger request the Machine takes for this action (its handler's X-Upload).
    fn posted(&self, name: &str, args: Value, upload: Option<&str>, seconds: u64) -> Result<(u16, Value), String> {
        let mut request = agent(&self.url, seconds)
            .post(format!("{}api/action", self.url))
            .header("Origin", address::origin(&self.url))
            .header("X-CSRF-Token", self.csrf()?);
        if let Some(cookie) = &self.cookie {
            request = request.header("Cookie", cookie);
        }
        if let Some(kind) = upload {
            request = request.header("X-Upload", kind);
        }
        request.send_json(json!({"action": name, "args": args})).map(read).map_err(|_| UNREACHABLE.into())
    }

    /// A recording's (record.rs): it keeps what it sent until the answer says ok.
    fn kept(&self, name: &str, args: Value, upload: &str, seconds: u64) -> Result<Value, String> {
        match self.posted(name, args, Some(upload), seconds)? {
            (200, body) => Ok(body),
            (_, body) => Err(body["error"].as_str().unwrap_or("failed").chars().take(300).collect()),
        }
    }

    /// One clip of a meeting recorded here (record.rs), as the watch sends it: the Machine transcribes it and keeps the text.
    pub fn meeting_chunk(&self, args: Value) -> Result<Value, String> {
        self.kept("wear_meeting_chunk", args, "voice", 180)
    }

    /// The recording is over: its notes and to-dos are made as for the watch's.
    pub fn meeting_finish(&self, args: Value) -> Result<Value, String> {
        self.kept("wear_meeting_finish", args, "meeting-notes", 120)
    }

    pub fn add_todo(&self, text: &str, draft: &str, files: &[String]) -> Result<Value, String> {
        let mut args = json!({"text": text});
        if !files.is_empty() {
            args["draft"] = json!(draft);
            args["files"] = json!(files);
        }
        self.action("card_new", args, false, 30)
    }

    pub fn add_file(&self, draft: &str, name: &str, data: &str) -> Result<Value, String> {
        self.action("chat_upload", json!({"draft": draft, "name": name, "data": data}), true, 90)
    }

    pub fn remove_file(&self, draft: &str, id: &str) -> Result<Value, String> {
        self.action("chat_file_remove", json!({"draft": draft, "id": id}), false, 30)
    }

    /// The quick buttons of this to-do's notification, as it is now. An older Machine names none.
    pub fn quick(&self, todo: &str) -> Result<Vec<Quick>, String> {
        let (status, notice) = self.get(&format!("api/notice?v=2&tag={todo}"))?;
        Ok(if status == 200 { quick(&notice) } else { Vec::new() })
    }

    /// `until`: one of the to-do's own Snooze choices. The Machine takes only those.
    pub fn decide(&self, todo: &str, act: &str, until: Option<&str>) -> Result<Value, String> {
        let (_, choice, usual) = QUICK.iter().find(|(name, ..)| *name == act).ok_or("failed")?;
        let plain = |o: &&str| *choice == "snooze" && (1..=20).contains(&o.len()) && o.bytes().all(|b| b.is_ascii_alphanumeric());
        let until = match until {
            Some(option) => Some(Some(option).filter(plain).ok_or("failed")?),
            None => *usual,
        };
        let mut args = json!({"suggestion_id": todo, "choice": choice, "feedback": "", "decision_id": format!("notify-{}", uuid())});
        if let Some(until) = until {
            args["snooze_option"] = json!(until);
        }
        self.action("decide", args, false, 30)
    }

    /// Takes back Mark done, or Snooze, as the dashboard's Undo does.
    pub fn undo(&self, todo: &str, act: &str) -> Result<Value, String> {
        let choice = match act {
            "done" => "undo",
            "snooze" | "snooze2h" => "accept", // on a snoozed to-do: back where it was
            _ => return Err("failed".into()),
        };
        self.action("decide", json!({"suggestion_id": todo, "choice": choice, "feedback": "", "decision_id": uuid()}), false, 30)
    }

    /// Whether its dashboard has the compact page of one to-do (card.rs).
    pub fn compact(&self) -> bool {
        self.get("api/session").is_ok_and(|(status, session)| status == 200 && session["compact"] == 1)
    }

    /// `before`: what was asked just before it in the box, oldest first. An older Machine ignores it.
    pub fn ask(&self, text: &str, before: &[String]) -> Result<Value, String> {
        self.action("search_ask", question(text, before), false, 120)
    }

    /// What this to-do's notification says now, and its buttons, as the phone app asks it. None: it no longer waits.
    pub fn notice(&self, todo: &str, kind: &str) -> Result<Option<crate::speak::Say>, String> {
        let plain = |s: &str| !s.is_empty() && s.len() <= 64 && s.bytes().all(|b| b.is_ascii_alphanumeric());
        if !plain(todo) {
            return Ok(None);
        }
        let kind = if plain(kind) { format!("&kind={kind}") } else { String::new() };
        let (status, notice) = self.get(&format!("api/notice?v=2&tag={todo}{kind}"))?;
        told(status, todo, &notice).map_err(|_| self.refused(status, &notice))
    }

    /// What the dashboard's list is made of: its status (with a token of an earlier one, what changed since) and, when
    /// that asks for it, the Fleet's items. `look`: this is no one opening the dashboard.
    /// `desk`: this robot's name, and whether it may speak, and what it got the time before (speak.rs).
    /// `none`: the browsers there up to then aren't on this computer (saved.rs). `hand`: there is a robot to raise its hand, and
    /// `there`: somebody touched this computer a moment ago.
    pub fn status(&self, since: Option<&str>, desk: &str, up: bool, got: &[String], none: u64, hand: bool, there: bool) -> Result<Value, String> {
        let since = since.filter(|t| t.bytes().all(|b| b.is_ascii_alphanumeric() || b"-_".contains(&b)));
        let on = if cfg!(target_os = "macos") { "mac" } else { std::env::consts::OS };
        self.page(&format!("api/status?look=1&desk={desk}&on={on}&none={none}&up={}&hand={}&there={}&got={}{}", u8::from(up), u8::from(hand), u8::from(there), got.join(","), since.map(|t| format!("&since={t}")).unwrap_or_default()))
    }

    pub fn fleet(&self) -> Result<Value, String> {
        self.page("api/fleet")
    }

    /// Something they asked to see on this computer (there.rs).
    pub fn there(&self, args: Value, seconds: u64) -> Result<Value, String> {
        self.action("show_there", args, false, seconds)
    }

    /// One of OBSIDIAN's actions. A batch of notes is at most 64 KB (vault.rs batches), so it gets a minute.
    pub fn obsidian(&self, name: &str, args: Value) -> Result<Value, String> {
        if !OBSIDIAN.contains(&name) {
            return Err("failed".into());
        }
        self.action(name, args, false, 60)
    }

    /// One of IMESSAGE's actions. A batch is at most 60 KB (imessage.rs batches), so it gets a minute.
    pub fn imessage(&self, name: &str, args: Value) -> Result<Value, String> {
        if !IMESSAGE.contains(&name) {
            return Err("failed".into());
        }
        self.action(name, args, false, 60)
    }

    fn page(&self, path: &str) -> Result<Value, String> {
        match self.get_within(path, STATUS_SECONDS)? {
            (200, body) if body.is_object() => Ok(body),
            (200, _) => Err(UNREACHABLE.into()),
            (503, body) if body["restarting"] == true => Err(RESTARTING.into()),
            (status, body) => Err(self.refused(status, &body)),
        }
    }
}

fn question(text: &str, before: &[String]) -> Value {
    let last = &before[before.len().saturating_sub(ASKED)..];
    if last.is_empty() { json!({"query": text}) } else { json!({"query": text, "before": last}) }
}

/// The name in a Content-Disposition, as a Machine writes it: filename*=UTF-8''<percent-encoded>, or filename="...".
pub fn file_name(header: &str) -> Option<String> {
    let part = |name: &str| header.split(';').find_map(|p| p.trim().strip_prefix(name)).map(str::trim);
    let encoded = part("filename*=UTF-8''").map(|n| format!("n={}", n.replace('+', "%2B").replace('&', "%26")));
    let decoded = encoded.and_then(|n| url::form_urlencoded::parse(n.as_bytes()).next().map(|(_, v)| v.into_owned()));
    decoded.or_else(|| part("filename=").map(|n| n.trim_matches('"').to_string())).filter(|n| !n.is_empty())
}

fn quick(notice: &Value) -> Vec<Quick> {
    let words = |part: &str, act: &str| notice[part][act].as_str().map(|w| w.chars().take(60).collect::<String>());
    notice["actions"].as_array().into_iter().flatten()
        .filter_map(|a| QUICK.iter().find(|(name, ..)| a == name))
        .filter_map(|(act, ..)| Some(Quick { act, name: words("labels", act)?, said: words("events", act)? }))
        .take(3)
        .collect()
}

/// Gone is what the Machine says is gone. Anything else it doesn't say is asked again.
fn told(status: u16, todo: &str, notice: &Value) -> Result<Option<crate::speak::Say>, ()> {
    match status {
        200 if notice["gone"] == true => Ok(None),
        200 => said(todo, notice).map(Some).ok_or(()),
        _ => Err(()),
    }
}

/// The notification, as a bubble. Its first button that only opens names the one that does.
fn said(todo: &str, notice: &Value) -> Option<crate::speak::Say> {
    let words = |v: &Value, most: usize| v.as_str().map(|w| w.split_whitespace().collect::<Vec<_>>().join(" ").chars().take(most).collect::<String>()).filter(|w| !w.is_empty());
    let opens = notice["actions"].as_array().into_iter().flatten().filter_map(Value::as_str).find(|a| OPENS.contains(a)).unwrap_or("open");
    Some(crate::speak::Say {
        id: todo.into(),
        title: words(&notice["title"], 160)?,
        line: words(&notice["body"], 200).unwrap_or_default(),
        opens: words(&notice["labels"][opens], 30).unwrap_or_else(|| "Open".into()),
        quick: quick(notice),
        hand: notice["hand"] == true,
        ..Default::default()
    })
}

/// 32 hex digits.
pub fn random() -> String {
    uuid().replace('-', "")
}

fn uuid() -> String {
    let mut b = [0u8; 16];
    getrandom::fill(&mut b).expect("the system has random numbers");
    (b[6], b[8]) = (b[6] & 0x0f | 0x40, b[8] & 0x3f | 0x80);
    let hex: Vec<String> = b.iter().map(|b| format!("{b:02x}")).collect();
    [&hex[..4], &hex[4..6], &hex[6..8], &hex[8..10], &hex[10..]].map(|p| p.concat()).join("-")
}

/// What the robot's page made of it (ui/list.js): the first of the dashboard's For you, and how many there are.
impl Waiting {
    pub fn of(todos: Vec<Todo>, count: usize, name: &str, added: Vec<Added>) -> Waiting {
        let cut = |t: Todo| Todo { title: t.title.chars().take(200).collect(), ..t };
        let count = count.max(todos.len());
        Waiting {
            todos: todos.into_iter().take(LISTED).map(cut).collect(),
            added: added.into_iter().map(|a| Added { title: a.title.chars().take(200).collect(), ..a }).collect(),
            count,
            name: name.trim().chars().filter(|c| !c.is_control()).take(40).collect(),
            known: true,
            hour12: false,
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn it_says_its_version_and_its_system() {
        let version = concat!("TheMachineDesktop/", env!("CARGO_PKG_VERSION"));
        let store = if cfg!(feature = "store") { " store" } else { "" };
        assert!(["windows", "macos", "linux"].map(|os| format!("{version} ({os}){store}")).contains(&user_agent()));
        assert!(user_agent().ends_with(if cfg!(feature = "store") { "(macos) store" } else if cfg!(windows) { "(windows)" } else if cfg!(target_os = "macos") { "(macos)" } else { "(linux)" }));
    }

    #[test]
    fn a_files_own_name() {
        assert_eq!(file_name("inline; filename*=UTF-8''Plan%20B%20%26%20c%2B%2B.pdf").as_deref(), Some("Plan B & c++.pdf"));
        assert_eq!(file_name("attachment; filename=\"plan.pdf\"; filename*=UTF-8''pl%C3%A1n.pdf").as_deref(), Some("plán.pdf"));
        assert_eq!([file_name("attachment; filename=\"plan.pdf\"").as_deref(), file_name("inline").as_deref(), file_name("attachment; filename=").as_deref()], [Some("plan.pdf"), None, None]);
    }

    #[test]
    fn the_first_three_and_how_many() {
        let todos: Vec<Todo> = (0..5).map(|i| Todo { id: Some(i.to_string()), title: "é".repeat(300), state: "Needs you".into(), working: false, snooze: vec![] }).collect();
        let w = Waiting::of(todos, 9, " Sam\n", vec![]);
        assert_eq!((w.todos.len(), w.count, w.todos[0].title.chars().count()), (3, 9, 200));
        assert_eq!((w.name.as_str(), w.known), ("Sam", true));
        assert_eq!((Waiting::of(vec![], 0, "", vec![]).count, Waiting::of(vec![], 0, &"x".repeat(60), vec![]).name.len()), (0, 40));
        assert!(!Waiting::default().known);
    }

    #[test]
    fn the_notifications_buttons_without_the_ones_that_open() {
        let notice = json!({
            "actions": ["draft", "snooze2h", "send", "done", "approve"],
            "labels": {"draft": "See draft", "snooze2h": "Snooze", "done": "Mark done", "send": "Send"},
            "events": {"snooze2h": "Snoozed it", "done": "Marked it done", "send": "Sent"},
        });
        let acts: Vec<_> = quick(&notice).into_iter().map(|q| (q.act, q.name)).collect();
        assert_eq!(acts, [("snooze2h", "Snooze".into()), ("done", "Mark done".into())]);
        assert!(quick(&json!({"gone": true})).is_empty() && quick(&Value::Null).is_empty());
        let m = Machine { url: "http://127.0.0.1:9/".into(), cookie: None };
        assert_eq!((m.decide("a", "send", None), m.undo("a", "prepare")), (Err("failed".into()), Err("failed".into())));
        for (act, until) in [("done", "tomorrow"), ("prepare", "2h"), ("snooze", ""), ("snooze", "2h&x"), ("snooze", "2026-11-24T09:00")] {
            assert_eq!(m.decide("a", act, Some(until)), Err("failed".into()), "{act} {until}");
        }
        let id = uuid();
        assert!(id.len() == 36 && &id[14..15] == "4" && id != uuid(), "{id}");
    }

    #[test]
    fn a_notification_as_a_bubble() {
        let notice = json!({"title": "Ready: Reply to\n Dana", "body": "Hi.", "actions": ["draft", "snooze2h", "done"],
            "labels": {"open": "Open", "draft": "Open draft", "snooze2h": "Snooze", "done": "Mark done"}, "events": {"snooze2h": "Snoozed it", "done": "Marked it done"}});
        let say = said("a1", &notice).unwrap();
        assert_eq!((say.title.as_str(), say.opens.as_str(), say.quick.len()), ("Ready: Reply to Dana", "Open draft", 2));
        assert!(said("a1", &json!({"gone": true})).is_none());
        assert_eq!(told(200, "a1", &notice), Ok(Some(say)));
        assert_eq!(told(200, "a1", &json!({"gone": true})), Ok(None));
        for (status, answer) in [(500, Value::Null), (502, json!({"gone": true})), (403, json!({"error": "x"})), (200, Value::Null), (200, json!({"body": "x"}))] {
            assert!(told(status, "a1", &answer).is_err(), "{status} {answer}: not gone, asked again");
        }
        assert_eq!(said("a1", &json!({"title": "T", "actions": ["prepare"]})).unwrap().opens, "Open");
        assert_eq!(random().len(), 32);
    }

    #[test]
    fn nothing_in_an_odd_answer() {
        let never = || panic!("nothing else is asked");
        assert_eq!([401, 403].map(|s| refused(s, &Value::Null, "", never)), [NOT_OWNER; 2]);
        assert_eq!([502, 503, 504].map(|s| refused(s, &Value::Null, "", never)), [OFF; 3]);
        assert_eq!([404, 429, 500].map(|s| refused(s, &Value::Null, "", never)), [UNREACHABLE; 3], "neither says who it is for");
    }

    #[test]
    fn a_question_and_those_before_it() {
        let asked = |n: usize| (1..=n).map(|i| format!("q{i}")).collect::<Vec<_>>();
        assert_eq!(question("Nora?", &[]), json!({"query": "Nora?"}), "the first: as an older app asks it");
        assert_eq!(question("Nora?", &asked(1)), json!({"query": "Nora?", "before": ["q1"]}));
        assert_eq!(question("Nora?", &asked(5)), json!({"query": "Nora?", "before": ["q3", "q4", "q5"]}), "the last three, oldest first");
    }

    #[test]
    fn off_is_not_signed_out() {
        let account = "https://app.example.com";
        let sent = |to: &str, manifest: Result<(u16, Value), String>| refused(302, &json!({"to": to}), account, || manifest);
        let open = "https://app.example.com/open";
        assert_eq!(sent(open, Ok((404, Value::Null))), OFF, "paused, pausing, provisioning");
        assert_eq!(sent(open, Ok((502, Value::Null))), OFF, "its server is up, the Machine isn't yet");
        assert_eq!(sent(open, Err(UNREACHABLE.into())), UNREACHABLE, "the network went in between");
        assert_eq!(sent(open, Ok((200, json!({"name": "The Machine"})))), NOT_OWNER, "revoked: it is on, and doesn't take this computer");
        assert_eq!(sent(open, Ok((302, json!({"to": open})))), NOT_OWNER, "no Machine has this address any more");
        assert_eq!(sent("https://app.example.com/account#export", Ok((200, Value::Null))), OFF, "ended");
        assert_eq!(sent("https://other.example.com/account", Ok((200, Value::Null))), NOT_OWNER);
    }

    /// A made-up Machine's address: its answers, by path. It ends with the last one that is asked for.
    fn answers(all: &'static [(&'static str, &'static str, &'static str)]) -> Machine {
        use std::io::{Read, Write};
        let door = std::net::TcpListener::bind("127.0.0.1:0").unwrap();
        let url = format!("http://{}/", door.local_addr().unwrap());
        std::thread::spawn(move || {
            for mut one in door.incoming().flatten() {
                let mut asked = [0; 4096];
                let mut n = 0;
                // All of what was sent, a body too: closing on unread bytes resets the connection on Windows.
                while let Ok(more) = one.read(&mut asked[n..]) {
                    n += more;
                    let so_far = String::from_utf8_lossy(&asked[..n]).to_ascii_lowercase();
                    let whole = so_far.split_once("\r\n\r\n").is_some_and(|(head, body)| {
                        let length = head.lines().find_map(|l| l.strip_prefix("content-length:")).and_then(|v| v.trim().parse().ok());
                        body.len() >= length.unwrap_or(0)
                    });
                    if more == 0 || whole || n == asked.len() {
                        break;
                    }
                }
                let path = String::from_utf8_lossy(&asked[..n]).split(' ').nth(1).unwrap_or_default().to_string();
                let (_, head, body) = all.iter().find(|(p, ..)| path.starts_with(p)).unwrap_or(&("", "500 No", ""));
                let _ = write!(one, "HTTP/1.1 {head}\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{body}", body.len());
            }
        });
        Machine { url, cookie: Some("__Host-tm=made-up".into()) }
    }

    const SENT: &str = "302 Found\r\nLocation: https://app.themachine.computer/open";
    const MANIFEST: &str = r#"{"name":"The Machine","start_url":"/","icons":[]}"#;

    #[test]
    fn a_session_on_this_computer() {
        let port = |m: &Machine| Url::parse(&m.url).unwrap().port().unwrap();
        let there = answers(&[("/open", "200 OK\r\nSet-Cookie: tm_local=made-up; Path=/; Max-Age=9; HttpOnly; SameSite=Strict", "{}")]);
        let got = enter(port(&there), "s").unwrap();
        assert_eq!((got.url.as_str(), got.cookie.as_deref()), (there.url.as_str(), Some("tm_local=made-up")));
        let refuses = answers(&[("/open", "403 Forbidden", r#"{"error":"Unauthorized"}"#)]);
        assert_eq!(enter(port(&refuses), "s").err().as_deref(), Some("nothere"));
        let another = answers(&[("/open", "200 OK\r\nSet-Cookie: other=1; Path=/", "{}")]);
        assert_eq!(enter(port(&another), "s").err().as_deref(), Some("nothere"));
    }

    #[test]
    fn asked_of_an_address() {
        let says = |m: &Machine| (m.status(None, "d", false, &[], 0, true, false).unwrap_err(), m.check().unwrap_err());
        let paused = answers(&[("/api/", SENT, ""), ("/manifest.webmanifest", "404 Not Found", "")]);
        assert_eq!(says(&paused), (OFF.into(), OFF.into()));
        let starting = answers(&[("/api/", SENT, ""), ("/manifest.webmanifest", "502 Bad Gateway", "")]);
        assert_eq!(says(&starting), (OFF.into(), OFF.into()));
        let booting = answers(&[("/", "502 Bad Gateway", "")]);
        assert_eq!(says(&booting), (OFF.into(), OFF.into()));
        let revoked = answers(&[("/api/", SENT, ""), ("/manifest.webmanifest", "200 OK", MANIFEST)]);
        assert_eq!(says(&revoked), (NOT_OWNER.into(), NOT_OWNER.into()));
        let door = std::net::TcpListener::bind("127.0.0.1:0").unwrap();
        let nobody = Machine { url: format!("http://{}/", door.local_addr().unwrap()), cookie: None };
        drop(door);
        assert_eq!(says(&nobody), (UNREACHABLE.into(), UNREACHABLE.into()));
        let own = Machine { cookie: None, ..answers(&[("/", "404 Not Found", "")]) };
        assert_eq!(own.check().unwrap_err(), "notmachine", "something else answers there");
    }

    #[test]
    fn a_new_name_is_the_same_machine_only_when_its_old_one_leads_there() {
        let new = "https://new.app.themachine.computer/";
        assert!(answers(&[("/", "301 Moved\r\nLocation: https://new.app.themachine.computer/", "")]).moved_to(new));
        assert!(!answers(&[("/", "302 Found\r\nLocation: https://app.themachine.computer/open", "")]).moved_to(new), "someone else's now, or not signed in");
        assert!(!answers(&[("/", "200 OK", "<!doctype html>")]).moved_to(new));
        assert!(!Machine { url: new.into(), cookie: None }.moved_to(new), "the same address: nothing is asked");
    }

    #[test]
    fn its_front_says_it_restarts() {
        // deploy/Caddyfile's answer once the service stayed closed for 15 s
        const CADDY: &str = r#"{"error":"The Machine is restarting. Trying again in a moment.","restarting":true}"#;
        let restarting = answers(&[("/api/", "503 Service Unavailable\r\nContent-Type: application/json", CADDY)]);
        assert_eq!(restarting.status(None, "d", false, &[], 0, true, false).unwrap_err(), RESTARTING);
        let other = answers(&[("/api/", "503 Service Unavailable", r#"{"error":"x"}"#)]);
        assert_eq!(other.status(None, "d", false, &[], 0, true, false).unwrap_err(), OFF, "any other 503 is a Machine that is off");
    }

    #[test]
    fn a_look_that_got_no_answer_is_asked_again_first() {
        for problem in [UNREACHABLE, OFF] {
            assert!(quiet(problem, 1) && quiet(problem, 2), "{problem}: kept from the box, asked again in a moment");
            assert!(!quiet(problem, 3), "{problem}: the third in a row is said");
            assert!(soon(None, 1) && soon(Some(problem), 2) && !soon(Some(problem), 3), "{problem}: then asked as usual");
        }
        assert!(!quiet(RESTARTING, 1) && !quiet(NOT_OWNER, 1), "said at once");
        assert!(soon(Some(RESTARTING), 12) && !soon(Some(RESTARTING), 13), "asked again soon for a minute while it restarts");
        assert!(!soon(None, 0) && !soon(Some(NOT_OWNER), 5), "one that answers, or doesn't take it, is asked as usual");
    }
}
