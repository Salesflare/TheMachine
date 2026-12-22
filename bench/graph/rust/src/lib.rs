//! day_kernel.py in Rust: the same rows in, the same summary out (tests: kernels_same.py compares every list, in order).
//! Opening, reading, header lines, who is on a row, counting and writing are Rust. What a rule says about one address or one
//! name (is it a system's, a meeting room, what person's name does it hold) is asked from today's Python, once per
//! distinct value, and kept for this build only: those rules stay in one place and cannot differ.
mod rows;
mod seal;

use base64::Engine;
use base64::engine::general_purpose::STANDARD;
use pyo3::create_exception;
use pyo3::exceptions::PyException;
use pyo3::prelude::*;
use pyo3::types::PyList;
use rows::{Fill, Guest, LATER, Meta};
use rustc_hash::{FxHashMap, FxHashSet};
use serde::de::DeserializeSeed;
use std::fmt::Write;
use std::rc::Rc;
use std::time::Instant;

create_exception!(rust_day, Unusual, PyException);

const UNIT: f64 = 1_099_511_627_776.0; // units.UNIT, 2^40
const PAIR_UNIT: f64 = 2100.0;
const DAY_US: i64 = 86_400_000_000;
const ROLES: [&str; 5] = ["about", "met", "owner", "seen", "them"]; // sorted
const OWNER: u8 = 2;
const SEEN: u8 = 3;
const THEM: u8 = 4;

fn units(weight: f64, unit: f64) -> i64 {
    (weight * unit).round_ties_even() as i64
}

fn odd<E: std::fmt::Display>(e: E) -> PyErr {
    Unusual::new_err(e.to_string())
}

#[derive(Default)]
struct Strings {
    list: Vec<Rc<str>>,
    number: FxHashMap<Rc<str>, u32>,
}

impl Strings {
    fn of(&mut self, text: &str) -> u32 {
        if let Some(n) = self.number.get(text) {
            return *n;
        }
        let kept: Rc<str> = text.into();
        let n = self.list.len() as u32;
        self.list.push(kept.clone());
        self.number.insert(kept, n);
        n
    }
}

/// What the rules say about one identifier (helpers.ident)
#[derive(Clone, Copy)]
struct Ident {
    bulk: bool,
    relay: bool,
    mine: bool,
    wrote: bool,
    out: bool, // a warm-up domain, a room or forgotten
    people_kept: bool,
    kept: bool,
    domain: u32,
}

#[derive(Clone, Copy)]
struct Name {
    full: Option<u32>,
    clean: Option<u32>,
    named: bool,
}

type Header = Rc<[(u32, u32)]>; // (name, "email:address")

struct Touch {
    who: u32,
    name: u32, // 0: none
    weight: f64,
    role: u8,
}

enum Kind {
    Mail,
    Calendar,
    Slack,
    WhatsApp,
    Other(Py<PyAny>),
}

struct Row {
    id: i64,
    account: u32,
    kind: u32,
    what: Kind,
    at: i64,
    when: Rc<str>,
    m: Meta,
}

#[pyclass(unsendable)]
struct Kernel {
    keys: Option<seal::Keys>,
    help: Py<PyAny>,
    s: Strings,
    headers: FxHashMap<Box<str>, Header>,
    primary: FxHashMap<Box<str>, bool>,
    idents: FxHashMap<u32, Ident>,
    names: FxHashMap<u32, Name>,
    orgs: FxHashMap<(u32, u32), Option<u32>>,
    rooms: FxHashMap<(u32, u32), bool>,
    mass: FxHashMap<(u32, u32), (bool, bool)>,
    sides: FxHashMap<u32, Option<u32>>,
    offsets: FxHashMap<i64, Option<i64>>,
    current: i64,
    kept_events: FxHashSet<i64>,
    has_primaries: bool,
    spent: [u64; 4], // microseconds: opening, reading, rules, writing
    asked: u64,
}

fn atom(text: &str, extra: &[u8]) -> bool {
    !text.is_empty() && text.split('.').all(|part| !part.is_empty() && part.bytes().all(|b| b.is_ascii_alphanumeric() || extra.contains(&b)))
}

fn plain_address(text: &str) -> bool {
    text.split_once('@').is_some_and(|(local, domain)| atom(local, b"_+'=-") && atom(domain, b"-"))
}

/// An ordinary entry of a From, To or Cc line, as onepass.py ENTRY: None for anything Python's own parser must read.
fn entry(text: &str) -> Option<(&str, String)> {
    let Some((name, address)) = text.strip_suffix('>').and_then(|t| t.split_once(" <")) else {
        return plain_address(text).then(|| ("", text.to_ascii_lowercase()));
    };
    let word = |c: char| if c.is_ascii() { c.is_ascii_graphic() && !"()<>@,:;\\\"[]".contains(c) } else { c.is_alphabetic() };
    (plain_address(address) && name.split(' ').all(|w| !w.is_empty() && w.chars().all(word))).then(|| (name, address.to_ascii_lowercase()))
}

fn civil(days: i64) -> (i64, i64, i64) {
    let z = days + 719_468;
    let era = z.div_euclid(146_097);
    let doe = z.rem_euclid(146_097);
    let yoe = (doe - doe / 1460 + doe / 36_524 - doe / 146_096) / 365;
    let doy = doe - (365 * yoe + yoe / 4 - yoe / 100);
    let mp = (5 * doy + 2) / 153;
    let month = if mp < 10 { mp + 3 } else { mp - 9 };
    (yoe + era * 400 + i64::from(month <= 2), month, doy - (153 * mp + 2) / 5 + 1)
}

fn days_from(y: i64, m: i64, d: i64) -> i64 {
    let y = if m <= 2 { y - 1 } else { y };
    let era = y.div_euclid(400);
    let yoe = y.rem_euclid(400);
    let doy = (153 * (if m > 2 { m - 3 } else { m + 9 }) + 2) / 5 + d - 1;
    era * 146_097 + yoe * 365 + yoe / 4 - yoe / 100 + doy - 719_468
}

fn day_text(day: i64) -> String {
    let (y, m, d) = civil(day);
    format!("{y:04}-{m:02}-{d:02}")
}

/// A UTC time as the app stores it: microseconds, and as isoformat() writes it. None: Python reads it.
fn utc(text: &str) -> Option<(i64, Rc<str>)> {
    let b = text.as_bytes();
    let rest = text.strip_suffix("+00:00").or_else(|| text.strip_suffix('Z'))?;
    if !text.is_ascii() || rest.len() < 19 || b[4] != b'-' || b[7] != b'-' || b[10] != b'T' || b[13] != b':' || b[16] != b':' {
        return None;
    }
    let number = |r: std::ops::Range<usize>| rest[r.clone()].bytes().all(|c| c.is_ascii_digit()).then(|| rest[r].parse::<i64>().ok()).flatten();
    let (y, mo, d, h, mi, s) = (number(0..4)?, number(5..7)?, number(8..10)?, number(11..13)?, number(14..16)?, number(17..19)?);
    if y < 1 || !(1..=12).contains(&mo) || civil(days_from(y, mo, d)) != (y, mo, d) || h > 23 || mi > 59 || s > 59 {
        return None;
    }
    let mut micro = 0;
    if rest.len() > 19 {
        let digits = rest[19..].strip_prefix('.')?;
        if !matches!(digits.len(), 3 | 6) {
            return None;
        }
        micro = digits.bytes().all(|c| c.is_ascii_digit()).then(|| digits.parse::<i64>().ok()).flatten()? * if digits.len() == 3 { 1000 } else { 1 };
    }
    let fraction = if micro == 0 { String::new() } else { format!(".{micro:06}") };
    let at = days_from(y, mo, d) * DAY_US + ((h * 60 + mi) * 60 + s) * 1_000_000 + micro;
    Some((at, format!("{}{fraction}+00:00", &rest[..19]).into()))
}

fn quoted(out: &mut String, text: &str) {
    out.push_str(&serde_json::to_string(text).unwrap_or_default());
}

fn listed<T>(out: &mut String, items: impl IntoIterator<Item = T>, mut one: impl FnMut(&mut String, T)) {
    out.push('[');
    for (n, item) in items.into_iter().enumerate() {
        if n > 0 {
            out.push(',');
        }
        one(out, item);
    }
    out.push(']');
}

fn add<K: PartialEq>(list: &mut Vec<(K, i64)>, key: K, n: i64) {
    match list.iter_mut().find(|(k, _)| *k == key) {
        Some((_, total)) => *total += n,
        None => list.push((key, n)),
    }
}

fn once<T: PartialEq>(list: &mut Vec<T>, item: T) {
    if !list.contains(&item) {
        list.push(item);
    }
}

fn filled(text: &Option<String>) -> Option<&str> {
    text.as_deref().filter(|t| !t.is_empty())
}

impl Meta {
    fn automated(&self) -> bool {
        self.auto_submitted || self.precedence.as_deref().is_some_and(|p| ["bulk", "junk", "list"].contains(&p.to_ascii_lowercase().as_str()))
    }
}

impl Kernel {
    fn header(&mut self, py: Python, text: &Option<String>) -> PyResult<Header> {
        let Some(text) = filled(text) else { return Ok(Rc::new([])) };
        if let Some(found) = self.headers.get(text) {
            return Ok(found.clone());
        }
        let quick: Option<Vec<_>> = text.split(", ").map(entry).collect();
        let found: Header = match quick {
            Some(list) => list.into_iter().map(|(name, a)| (self.name(name), self.s.of(&format!("email:{a}")))).collect(),
            None => {
                self.asked += 1;
                let list: Vec<(String, String)> = self.help.call_method1(py, "addresses", (text,))?.extract(py)?;
                list.into_iter().map(|(name, a)| (self.name(&name), self.s.of(&format!("email:{a}")))).collect()
            }
        };
        if self.headers.len() >= 65_536 {
            self.headers.clear();
        }
        self.headers.insert(text.into(), found.clone());
        Ok(found)
    }

    fn name(&mut self, text: &str) -> u32 {
        if text.is_empty() { 0 } else { self.s.of(text) }
    }

    fn owner_sent(&mut self, py: Python, m: &Meta) -> PyResult<bool> {
        if m.labels.iter().any(|l| l == "SENT") {
            return Ok(true);
        }
        let Some(from) = filled(&m.from).filter(|_| self.has_primaries) else { return Ok(false) };
        if let Some(known) = self.primary.get(from) {
            return Ok(*known);
        }
        self.asked += 1;
        let known: bool = self.help.call_method1(py, "from_primary", (from,))?.extract(py)?;
        self.primary.insert(from.into(), known);
        Ok(known)
    }

    fn ident(&mut self, py: Python, who: u32) -> PyResult<Ident> {
        if let Some(known) = self.idents.get(&who) {
            return Ok(*known);
        }
        self.asked += 1;
        let text = self.s.list[who as usize].clone();
        let (bulk, relay, mine, wrote, out, people_kept, kept) = self.help.call_method1(py, "ident", (&*text,))?.extract(py)?;
        let domain = self.s.of(text.rsplit_once('@').map_or("", |(_, d)| d));
        let known = Ident { bulk, relay, mine, wrote, out, people_kept, kept, domain };
        self.idents.insert(who, known);
        Ok(known)
    }

    fn named(&mut self, py: Python, name: u32) -> PyResult<Name> {
        if name == 0 {
            return Ok(Name { full: None, clean: None, named: false });
        }
        if let Some(known) = self.names.get(&name) {
            return Ok(*known);
        }
        self.asked += 1;
        let text = self.s.list[name as usize].clone();
        let (full, clean, named): (Option<String>, Option<String>, bool) = self.help.call_method1(py, "name", (&*text,))?.extract(py)?;
        let known = Name { full: full.map(|t| self.s.of(&t)), clean: clean.map(|t| self.s.of(&t)), named };
        self.names.insert(name, known);
        Ok(known)
    }

    fn org(&mut self, py: Python, name: u32, domain: u32) -> PyResult<Option<u32>> {
        if name == 0 {
            return Ok(None);
        }
        if let Some(known) = self.orgs.get(&(name, domain)) {
            return Ok(*known);
        }
        self.asked += 1;
        let (a, b) = (self.s.list[name as usize].clone(), self.s.list[domain as usize].clone());
        let found: Option<String> = self.help.call_method1(py, "org", (&*a, &*b))?.extract(py)?;
        let found = found.map(|t| self.s.of(&t));
        self.orgs.insert((name, domain), found);
        Ok(found)
    }

    fn room(&mut self, py: Python, who: u32, name: u32) -> PyResult<bool> {
        if let Some(known) = self.rooms.get(&(who, name)) {
            return Ok(*known);
        }
        self.asked += 1;
        let (a, b) = (self.s.list[who as usize].clone(), if name == 0 { "".into() } else { self.s.list[name as usize].clone() });
        let found: bool = self.help.call_method1(py, "room", (&a[6..], &*b))?.extract(py)?;
        self.rooms.insert((who, name), found);
        Ok(found)
    }

    /// (written like a person's name, the address's own company's name)
    fn shape(&mut self, py: Python, name: u32, domain: u32) -> PyResult<(bool, bool)> {
        if name == 0 {
            return Ok((false, false));
        }
        if let Some(known) = self.mass.get(&(name, domain)) {
            return Ok(*known);
        }
        self.asked += 1;
        let (a, b) = (self.s.list[name as usize].clone(), self.s.list[domain as usize].clone());
        let found: (bool, bool) = self.help.call_method1(py, "shape", (&*a, &*b))?.extract(py)?;
        self.mass.insert((name, domain), found);
        Ok(found)
    }

    fn side(&mut self, py: Python, account: u32) -> PyResult<Option<u32>> {
        if let Some(known) = self.sides.get(&account) {
            return Ok(*known);
        }
        let text = self.s.list[account as usize].clone();
        let found: Option<String> = self.help.call_method1(py, "side", (&*text,))?.extract(py)?;
        let found = found.map(|t| self.s.of(&t));
        self.sides.insert(account, found);
        Ok(found)
    }

    /// The owner's day a moment falls on.
    fn local_day(&mut self, py: Python, at: i64) -> PyResult<i64> {
        let day = at.div_euclid(DAY_US);
        let offset = match self.offsets.get(&day) {
            Some(known) => *known,
            None => {
                let (a, b): (i64, i64) = self.help.call_method1(py, "offsets", (day,))?.extract(py)?;
                *self.offsets.entry(day).or_insert((a == b).then_some(a * 1_000_000))
            }
        };
        match offset {
            Some(o) => Ok((at + o).div_euclid(DAY_US)),
            None => self.help.call_method1(py, "local_day", (at,))?.extract(py), // the clocks change this day
        }
    }

    fn mail(&mut self, py: Python, m: &Meta, anyone: bool) -> PyResult<Vec<Touch>> {
        let has = |labels: &[&str]| m.labels.iter().any(|l| labels.contains(&l.as_str()));
        if has(&["SPAM", "TRASH"]) {
            return Ok(vec![]);
        }
        let (to, cc) = (self.header(py, &m.to)?, self.header(py, &m.cc)?);
        let mut out = vec![];
        if self.owner_sent(py, m)? {
            if m.automated() {
                return Ok(vec![]);
            }
            let mut ends = [0, 0];
            for (n, list) in [&to, &cc].into_iter().enumerate() {
                for (name, who) in list.iter() {
                    let i = self.ident(py, *who)?;
                    if !i.mine && !i.relay {
                        out.push(Touch { who: *who, name: *name, weight: 0.0, role: OWNER });
                    }
                }
                ends[n] = out.len();
            }
            if out.is_empty() || out.len() > 20 {
                return Ok(vec![]);
            }
            let share = 1.0 / (out.len() as f64).sqrt();
            for (n, t) in out.iter_mut().enumerate() {
                t.weight = if n < ends[0] { 0.6 } else { 0.3 } * share;
            }
            return Ok(out);
        }
        let from = self.header(py, &m.from)?;
        let Some((name, who)) = from.first().copied() else { return Ok(vec![]) };
        let sender = self.ident(py, who)?;
        let wrote = anyone || sender.wrote;
        let bulk = has(&["CATEGORY_PROMOTIONS", "CATEGORY_SOCIAL", "CATEGORY_FORUMS", "CATEGORY_UPDATES"]) || sender.bulk;
        if sender.mine || bulk && !wrote {
            return Ok(vec![]);
        }
        let mut direct = false;
        for (_, a) in to.iter() {
            direct |= self.ident(py, *a)?.mine;
        }
        if !sender.relay {
            out.push(Touch { who, name, weight: if !direct { 0.1 } else if wrote { 0.3 } else { 0.15 }, role: if direct { THEM } else { SEEN } });
        }
        let mut others = vec![];
        for (name, a) in to.iter().chain(cc.iter()) {
            let i = self.ident(py, *a)?;
            if !i.mine && *a != who && !i.bulk {
                others.push((Touch { who: *a, name: *name, weight: 0.05, role: SEEN }, i.relay));
            }
        }
        if others.len() <= 8 {
            out.extend(others.into_iter().filter(|(_, relay)| !relay).map(|(t, _)| t));
        }
        Ok(out)
    }

    fn calendar(&mut self, py: Python, m: &Meta) -> PyResult<Vec<Touch>> {
        if m.status.as_deref() == Some("cancelled") || m.attendees.len() > 25 {
            return Ok(vec![]);
        }
        let mut people: Vec<(u32, u32, bool)> = vec![];
        let mut mine = false;
        let guests: Vec<&Guest> = m.attendees.iter().chain(m.organizer.iter()).collect();
        for g in guests {
            mine |= g.me;
            let address = g.email.as_deref().unwrap_or("");
            if !address.is_ascii() {
                return Err(odd("an address with other letters"));
            }
            if !address.contains('@') {
                continue;
            }
            let who = self.s.of(&format!("email:{}", address.to_ascii_lowercase()));
            let i = self.ident(py, who)?;
            mine |= self.help.call_method1(py, "owner_email", (address.to_ascii_lowercase(),))?.extract::<bool>(py)?;
            if !g.me && !g.resource && !i.mine && g.response.as_deref() != Some("declined") && !i.bulk && !people.iter().any(|p| p.0 == who) {
                let name = filled(&g.display).or(filled(&g.name)).unwrap_or("").to_owned();
                people.push((who, self.name(&name), i.relay));
            }
        }
        if people.is_empty() {
            return Ok(vec![]);
        }
        let share = if mine { 0.5 } else { 0.1 } / (people.len() as f64).sqrt();
        Ok(people.into_iter().filter(|p| !p.2).map(|(who, name, _)| Touch { who, name, weight: share, role: if mine { 1 } else { SEEN } }).collect())
    }

    fn slack(&mut self, py: Python, m: &Meta) -> PyResult<Vec<Touch>> {
        if m.bot || matches!(m.subtype.as_deref(), Some("bot_message" | "channel_join" | "channel_leave")) {
            return Ok(vec![]);
        }
        let mut is_owner = |user: &str| -> PyResult<bool> { self.help.call_method1(py, "owner_slack", (user,))?.extract(py) };
        let user = m.user_id.as_deref();
        if m.conversation_type.as_deref() == Some("dm") {
            let name = m.channel_name.as_deref().unwrap_or("");
            let Some(partner) = name.strip_prefix("DM ").filter(|p| {
                p.len() > 1 && p.starts_with(['U', 'W']) && p.bytes().all(|b| b.is_ascii_uppercase() || b.is_ascii_digit())
            }) else {
                return Ok(vec![]);
            };
            if is_owner(partner)? {
                return Ok(vec![]);
            }
            let mine = user.map_or(Ok(false), &mut is_owner)?;
            let who = self.s.of(&format!("slack:{partner}"));
            return Ok(vec![Touch { who, name: 0, weight: if mine { 0.6 } else { 0.3 }, role: if mine { OWNER } else { THEM } }]);
        }
        let Some(user) = filled(&m.user_id) else { return Ok(vec![]) };
        if is_owner(user)? {
            return Ok(vec![]);
        }
        let who = self.s.of(&format!("slack:{user}"));
        Ok(vec![Touch { who, name: 0, weight: if m.conversation_type.as_deref() == Some("group") { 0.15 } else { 0.05 }, role: SEEN }])
    }

    fn whatsapp(&mut self, m: &Meta) -> Vec<Touch> {
        let chat = m.chat_id.as_deref().unwrap_or("");
        let first = |id: &str| format!("wa:{}", id.split('@').next().unwrap_or(""));
        if chat.ends_with("@g.us") {
            let sender = m.sender_id.as_deref().unwrap_or("");
            if m.from_me || !sender.contains('@') {
                return vec![];
            }
            let name = self.name(m.from.as_deref().unwrap_or(""));
            return vec![Touch { who: self.s.of(&first(sender)), name, weight: 0.1, role: SEEN }];
        }
        if !chat.contains('@') || chat.ends_with("@broadcast") || chat.starts_with("status@") {
            return vec![];
        }
        let name = self.name(m.chat_name.as_deref().unwrap_or(""));
        vec![Touch { who: self.s.of(&first(chat)), name, weight: if m.from_me { 0.6 } else { 0.3 }, role: if m.from_me { OWNER } else { THEM } }]
    }

    fn read(&mut self, text: &str, mail: bool) -> PyResult<Meta> {
        let mut m = Meta::default();
        let start = Instant::now();
        let mut fill = |m: &mut Meta, text: &str| {
            let mut reader = serde_json::Deserializer::from_str(text);
            Fill { meta: m, mail }.deserialize(&mut reader).and_then(|()| reader.end()).map_err(odd)
        };
        fill(&mut m, text)?;
        let read = Instant::now();
        if let Some(sealed) = m.sealed.take() {
            let raw = STANDARD.decode(sealed.as_bytes()).map_err(odd)?;
            let hidden = self.keys.as_ref().and_then(|k| k.open(&raw)).ok_or_else(|| odd("a sealed part that did not open"))?;
            self.spent[0] += read.elapsed().as_micros() as u64;
            let again = Instant::now();
            fill(&mut m, &hidden)?;
            self.spent[1] += again.elapsed().as_micros() as u64;
        }
        self.spent[1] += (read - start).as_micros() as u64;
        Ok(m)
    }
}

#[derive(Default)]
struct Place {
    sides: Vec<u32>,
    listed: bool,
    carried: Vec<u32>,
    wrote: Option<(i64, Option<i64>)>,
    called: bool,
    elsewhere: bool,
    names: Vec<(u32, i64)>,
    days: Vec<(i64, i64)>,
    roles: [Vec<i64>; 5],
    last: Option<i64>,
    accounts: Vec<u32>,
    coming: Option<(i64, Rc<str>)>,
    count: i64,
    first: Option<Rc<str>>,
}

struct Mailing {
    who: u32,
    n: i64,
    days: Vec<(i64, i64)>,
    latest: (Rc<str>, &'static str),
    named: Option<(Rc<str>, u32)>,
}

/// What Python's reader says of a row of a kind this kernel has no rules for (helpers.other)
type Said = (Option<(String, String)>, Vec<(String, String)>, Vec<(String, String)>, Vec<(String, Option<String>, f64, String)>, Option<String>,
             Option<String>, Option<String>, bool, String);

#[pyclass(unsendable)]
struct Day {
    rows: Vec<Row>,
}

#[pymethods]
impl Kernel {
    #[new]
    fn new(keys: Option<(Vec<u8>, Vec<u8>)>, help: Py<PyAny>, has_primaries: bool) -> Self {
        let mut s = Strings::default();
        s.of(""); // 0: no name
        Self {
            keys: keys.map(|(enc, mac)| seal::Keys { enc, mac }), help, s, headers: Default::default(), primary: Default::default(),
            idents: Default::default(), names: Default::default(), orgs: Default::default(), rooms: Default::default(), mass: Default::default(),
            sides: Default::default(), offsets: Default::default(), current: 0, kept_events: Default::default(), has_primaries, spent: [0; 4], asked: 0,
        }
    }

    /// Once the helpers know the build's context: what one identifier's rules depend on (day_kernel.Context).
    fn context(&mut self, current: i64, kept_events: Vec<i64>) {
        self.current = current;
        self.kept_events = kept_events.into_iter().collect();
        self.idents.clear();
    }

    /// The rows of a day, opened once.
    fn day(&mut self, py: Python, found: &Bound<PyList>) -> PyResult<Day> {
        let mut rows = Vec::with_capacity(found.len());
        for row in found.iter() {
            let (id, account, kind, at, stored): (i64, String, String, String, Bound<PyAny>) = row.extract().map_err(odd)?;
            let (at, when) = match utc(&at) {
                Some(known) => known,
                None => {
                    let (at, when): (i64, String) = self.help.call_method1(py, "time", (at,))?.extract(py)?;
                    (at, when.into())
                }
            };
            let what = match kind.as_str() {
                "gmail.message" => Kind::Mail,
                "calendar.event" => Kind::Calendar,
                "slack.message" => Kind::Slack,
                "whatsapp.message" => Kind::WhatsApp,
                _ => Kind::Other(stored.clone().unbind()),
            };
            let m = if let Kind::Other(_) = what {
                Meta::default()
            } else {
                self.read(stored.cast::<pyo3::types::PyString>().map_err(odd)?.to_str()?, matches!(what, Kind::Mail))?
            };
            rows.push(Row { id, account: self.s.of(&account), kind: self.s.of(&kind), what, at, when, m });
        }
        Ok(Day { rows })
    }

    fn seal<'py>(&self, py: Python<'py>, text: &str) -> PyResult<Bound<'py, pyo3::types::PyBytes>> {
        let sealed = self.keys.as_ref().and_then(|k| k.seal(text)).ok_or_else(|| odd("no key"))?;
        Ok(pyo3::types::PyBytes::new(py, &sealed))
    }

    /// For headers_same.py
    fn addresses(&mut self, py: Python, text: String) -> PyResult<Vec<(String, String)>> {
        let found = self.header(py, &Some(text))?;
        Ok(found.iter().map(|(n, a)| (self.s.list[*n as usize].to_string(), self.s.list[*a as usize][6..].to_string())).collect())
    }

    /// Milliseconds spent opening, reading, on the rules and writing, and how often Python was asked.
    fn spent(&self) -> ([f64; 4], u64) {
        (self.spent.map(|us| us as f64 / 1000.0), self.asked)
    }
}

type Scan = (Vec<(i64, String)>, Vec<(i64, Vec<String>)>, Vec<i64>);

#[pymethods]
impl Day {
    /// (msg, wrote, unsub), as day_kernel.Day.scan
    fn scan(&self, py: Python, kernel: &mut Kernel) -> PyResult<Scan> {
        let k = kernel;
        let (mut msg, mut wrote, mut unsub) = (vec![], vec![], vec![]);
        for row in self.rows.iter().filter(|r| matches!(r.what, Kind::Mail)) {
            let m = &row.m;
            if let Some(id) = filled(&m.message_id) {
                msg.push((row.id, id.to_owned()));
            }
            if !k.owner_sent(py, m)? {
                continue;
            }
            let to = k.header(py, &m.to)?;
            if !m.in_reply_to && filled(&m.cc).is_none() && to.len() == 1 {
                unsub.push(row.id);
            }
            if !m.automated() {
                let cc = k.header(py, &m.cc)?;
                let all: Vec<String> = to.iter().chain(cc.iter()).map(|(_, a)| k.s.list[*a as usize][6..].to_owned()).collect();
                if !all.is_empty() {
                    wrote.push((row.id, all));
                }
            }
        }
        Ok((msg, wrote, unsub))
    }

    /// (the summary, the day's events) as JSON text: day_kernel.Day.sums, `made` with it
    fn sums(&self, py: Python, kernel: &mut Kernel, copy: Vec<i64>, unsub: Vec<i64>, made: &str) -> PyResult<(String, String)> {
        let k = kernel;
        let start = Instant::now();
        let (copy, unsub): (FxHashSet<i64>, FxHashSet<i64>) = (copy.into_iter().collect(), unsub.into_iter().collect());
        let mut place: FxHashMap<u32, u32> = Default::default();
        let mut ids: Vec<u32> = vec![];
        let mut at_place: Vec<Place> = vec![];
        let mut extra: FxHashSet<u32> = Default::default();
        let mut seen: FxHashSet<&str> = Default::default();
        let (mut crm, mut paying, mut x_names): (Vec<(String, String)>, Vec<(String, String)>, Vec<(u32, String)>) = Default::default();
        let mut appears: Vec<(String, String)> = vec![];
        let mut orgs: Vec<(u32, Vec<(u32, i64)>)> = vec![];
        let mut org_at: FxHashMap<u32, usize> = Default::default();
        let (mut listing, mut headlines, mut mailers): (FxHashSet<u32>, FxHashSet<u32>, FxHashSet<u32>) = Default::default();
        let mut mailer_events: Vec<i64> = vec![];
        let mut groups: Vec<(i64, Vec<(u32, Vec<u32>)>)> = vec![];
        let mut threads: Vec<(u32, u32, Vec<(u32, u32)>)> = vec![];
        let mut thread_at: FxHashMap<(u32, u32), usize> = Default::default();
        let mut named_threads: Vec<usize> = vec![];
        let mut mailings: Vec<Mailing> = vec![];
        let mut pairs: FxHashMap<(u32, u32), i64> = Default::default();
        let mut big: Vec<Vec<u32>> = vec![];
        let mut future = false;
        let mut events = String::from("[");
        for row in &self.rows {
            let (m, mail) = (&row.m, matches!(row.what, Kind::Mail));
            if let (true, Some(id)) = (mail, filled(&m.message_id)) {
                if seen.contains(id) || copy.contains(&row.id) {
                    continue;
                }
                seen.insert(id);
            }
            if let Some((Some(domain), Some(name))) = &m.crm
                && !domain.is_empty()
                && !name.is_empty()
                && !name.contains('@')
            {
                if !domain.is_ascii() {
                    return Err(odd("a domain with other letters"));
                }
                set(&mut crm, domain.to_ascii_lowercase(), name.clone());
            }
            let mut said: Option<Said> = None;
            if let Kind::Other(stored) = &row.what {
                let kind = k.s.list[row.kind as usize].clone();
                let mut s: Said = k.help.call_method1(py, "other", (&*kind, stored))?.extract(py).map_err(odd)?;
                if let Some((domain, name)) = s.0.take() {
                    set(&mut crm, domain, name);
                }
                appears.append(&mut s.1);
                for (domain, name) in s.2.drain(..) {
                    if !paying.iter().any(|p| p.0 == domain) {
                        paying.push((domain, name));
                    }
                }
                said = Some(s);
            }
            if unsub.contains(&row.id) {
                continue;
            }
            let sender = if mail { k.header(py, &m.from)?.first().copied() } else { None };
            if let Some((_, who)) = sender
                && (m.list_unsubscribe || filled(&m.list_id).is_some() || m.automated())
            {
                listing.insert(who);
            }
            let touched = match &row.what {
                Kind::Mail => k.mail(py, m, false)?,
                Kind::Calendar => k.calendar(py, m)?,
                Kind::Slack => k.slack(py, m)?,
                Kind::WhatsApp => k.whatsapp(m),
                Kind::Other(_) => {
                    let mut out = vec![];
                    for (who, name, weight, role) in said.as_ref().map_or(&[][..], |s| &s.3) {
                        let role = ROLES.iter().position(|r| r == role).ok_or_else(|| odd("a role"))? as u8;
                        out.push(Touch { who: k.s.of(who), name: k.name(name.as_deref().unwrap_or("")), weight: *weight, role });
                    }
                    out
                }
            };
            if mail && touched.is_empty() {
                extra.extend(k.mail(py, m, true)?.iter().map(|t| t.who));
            }
            let mut found = Vec::with_capacity(touched.len());
            for t in touched {
                let i = k.ident(py, t.who)?;
                let email = k.s.list[t.who as usize].starts_with("email:");
                let room = !i.out && email && k.room(py, t.who, t.name)?;
                if i.out || room && !i.people_kept {
                    extra.insert(t.who);
                    continue;
                }
                if room {
                    extra.insert(t.who);
                }
                found.push(t);
            }
            let mut why = "";
            if let (true, Some(t)) = (mail, found.first())
                && (t.role == THEM || t.role == SEEN)
            {
                let i = k.ident(py, t.who)?;
                if !i.wrote && !m.in_reply_to && sender.is_some_and(|s| s.1 == t.who) {
                    if m.list_unsubscribe || filled(&m.list_id).is_some() {
                        why = "list";
                    } else {
                        let replies = k.header(py, &m.reply_to)?;
                        let (shaped, company) = k.shape(py, t.name, i.domain)?;
                        if !replies.is_empty() && !replies.iter().any(|r| r.1 == t.who) && !(shaped && !i.bulk && !m.automated()) {
                            why = "reply_to";
                        } else if company {
                            why = "company";
                        }
                    }
                }
                if !why.is_empty() {
                    mailers.insert(t.who);
                    mailer_events.push(row.id);
                    if !i.kept && !k.kept_events.contains(&row.id) {
                        extra.insert(t.who);
                        let day = k.local_day(py, row.at)?;
                        let n = match mailings.iter().position(|x| x.who == t.who) {
                            Some(n) => n,
                            None => {
                                mailings.push(Mailing { who: t.who, n: 0, days: vec![], latest: ("".into(), ""), named: None });
                                mailings.len() - 1
                            }
                        };
                        let x = &mut mailings[n];
                        x.n += 1;
                        add(&mut x.days, day, units(t.weight, UNIT));
                        let now = (row.when.clone(), why);
                        if now > x.latest {
                            x.latest = now;
                        }
                        if t.name != 0 {
                            let list = &k.s.list;
                            if x.named.as_ref().is_none_or(|(w, n)| (&*row.when, &list[t.name as usize]) > (&**w, &list[*n as usize])) {
                                x.named = Some((row.when.clone(), t.name));
                            }
                        }
                        found.remove(0);
                    }
                }
            }
            if found.is_empty() {
                continue;
            }
            if let Some(h) = said.as_ref().and_then(|s| s.4.as_ref()) {
                headlines.insert(k.s.of(h));
            }
            let places: Vec<u32> = found.iter().map(|t| *place.entry(t.who).or_insert_with(|| {
                ids.push(t.who);
                at_place.push(Place::default());
                ids.len() as u32 - 1
            })).collect();
            let (key, exact) = match &row.what {
                Kind::Mail => (filled(&m.thread_id).map(|t| format!("gm:{t}")), true),
                Kind::Calendar => (filled(&m.recurring).map(|t| format!("cal:{t}")), true),
                Kind::Slack => (filled(&m.channel_id).and_then(|c| filled(&m.thread_ts).or(filled(&m.message_ts)).map(|t| format!("sl:{c}:{t}"))), true),
                Kind::WhatsApp => (filled(&m.chat_id).map(|t| format!("wa:{t}")), false),
                Kind::Other(_) => said.as_ref().map_or((None, false), |s| (s.6.clone(), s.7)),
            };
            let thread = key.filter(|key| !key.is_empty()).map(|key| {
                let key = (row.account, k.s.of(&key));
                *thread_at.entry(key).or_insert_with(|| {
                    threads.push((key.0, key.1, vec![]));
                    threads.len() - 1
                })
            });
            let list_id = list_name(filled(&m.list_id).unwrap_or(""))?;
            let kind = k.s.list[row.kind as usize].clone();
            let side = if kind.starts_with("salesflare.") || kind.starts_with("salesforce.") { Some(k.s.of("work")) } else { k.side(py, row.account)? };
            let mut here: Vec<(u32, Vec<u32>)> = vec![];
            for (i, t) in places.iter().zip(&found) {
                let name = k.named(py, t.name)?;
                let who = k.s.list[t.who as usize].clone();
                let p = &mut at_place[*i as usize];
                if let Some(side) = side {
                    once(&mut p.sides, side);
                }
                if !list_id.is_empty() && who.strip_prefix("email:").is_some_and(|a| a.replace('@', ".") == list_id) {
                    p.listed = true;
                }
                if let Some(full) = name.full {
                    once(&mut p.carried, full);
                    match here.iter_mut().find(|h| h.0 == full) {
                        Some((_, list)) => once(list, *i),
                        None => here.push((full, vec![*i])),
                    }
                    if let (Some(n), true) = (thread, exact) {
                        let on = &mut threads[n].2;
                        if !on.contains(&(full, *i)) {
                            if on.is_empty() {
                                named_threads.push(n);
                            }
                            on.push((full, *i));
                        }
                    }
                }
            }
            if here.iter().any(|h| h.1.len() > 1) {
                groups.push((row.id, here));
            }
            let first = &found[0];
            if mail && (first.role == THEM || first.role == SEEN) && row.at <= k.current && sender.is_some_and(|s| s.1 == first.who) {
                let w = at_place[places[0] as usize].wrote.get_or_insert((row.at, None));
                w.0 = w.0.max(row.at);
                if m.verified {
                    w.1 = Some(w.1.unwrap_or(row.at).max(row.at));
                }
            }
            for (i, t) in places.iter().zip(&found) {
                let name = k.named(py, t.name)?;
                let who = k.s.list[t.who as usize].clone();
                let p = &mut at_place[*i as usize];
                if &*kind == "android.call" {
                    p.called = true;
                } else {
                    p.elsewhere = true;
                }
                if name.named {
                    if let Some(clean) = name.clean {
                        add(&mut p.names, clean, 1);
                    }
                    if who.starts_with("email:") {
                        let domain = k.ident(py, t.who)?.domain;
                        if let Some(org) = k.org(py, t.name, domain)? {
                            let n = *org_at.entry(domain).or_insert_with(|| {
                                orgs.push((domain, vec![]));
                                orgs.len() - 1
                            });
                            add(&mut orgs[n].1, org, 1);
                        }
                    }
                }
                if let Some(screen) = said.as_ref().and_then(|s| s.5.as_ref())
                    && who.starts_with("x:")
                {
                    match x_names.iter_mut().find(|x| x.0 == t.who) {
                        Some(x) => x.1 = screen.clone(),
                        None => x_names.push((t.who, screen.clone())),
                    }
                }
            }
            let mut people: Vec<u32> = vec![];
            places.iter().for_each(|i| once(&mut people, *i));
            if row.at > k.current {
                future = true;
                for (i, t) in places.iter().zip(&found) {
                    let coming = &mut at_place[*i as usize].coming;
                    if t.role == 1 && coming.as_ref().is_none_or(|c| row.at < c.0) {
                        *coming = Some((row.at, row.when.clone()));
                    }
                }
            } else {
                let day = k.local_day(py, row.at)?;
                for (i, t) in places.iter().zip(&found) {
                    let p = &mut at_place[*i as usize];
                    add(&mut p.days, day, units(t.weight, UNIT));
                    once(&mut p.roles[t.role as usize], day);
                    if &*kind != "owner.card" {
                        p.last = Some(p.last.unwrap_or(day).max(day));
                    }
                    once(&mut p.accounts, row.account);
                }
                if people.len() > 8 {
                    big.push(people.clone());
                } else if people.len() > 1 {
                    let step = units(0.2 / (people.len() - 1) as f64, PAIR_UNIT);
                    for (x, a) in people.iter().enumerate() {
                        for b in &people[x + 1..] {
                            *pairs.entry(if a < b { (*a, *b) } else { (*b, *a) }).or_insert(0) += step;
                        }
                    }
                }
            }
            for i in &people {
                let p = &mut at_place[*i as usize];
                p.count += 1;
                p.first.get_or_insert_with(|| row.when.clone());
            }
            // the event, as the later passes ask for it
            if events.len() > 1 {
                events.push(',');
            }
            let _ = write!(events, "[{},", row.id);
            quoted(&mut events, &row.when);
            events.push(',');
            quoted(&mut events, &kind);
            events.push(',');
            quoted(&mut events, &k.s.list[row.account as usize]);
            events.push(',');
            match (&said, filled(&m.thread_id)) {
                (Some(s), _) => events.push_str(&s.8),
                (None, Some(thread)) if mail => {
                    events.push_str("{\"thread_id\":");
                    quoted(&mut events, thread);
                    events.push('}');
                }
                _ => {
                    events.push('{');
                    let mut later: Vec<_> = m.later.iter().collect();
                    later.sort_by_key(|l| l.0);
                    for (n, (key, raw)) in later.into_iter().enumerate() {
                        let _ = write!(events, "{}\"{}\":{}", if n > 0 { "," } else { "" }, LATER[*key], raw.get());
                    }
                    events.push('}');
                }
            }
            events.push(',');
            listed(&mut events, places.iter().zip(&found), |o, (i, t)| {
                let _ = write!(o, "[{i},\"{}\"]", ROLES[t.role as usize]);
            });
            events.push(']');
        }
        events.push(']');
        k.spent[2] += start.elapsed().as_micros() as u64;
        let start = Instant::now();
        let list = &k.s.list;
        let text = |n: u32| &*list[n as usize];
        let mut o = String::from("{\"ids\":");
        let words = |o: &mut String, set: Vec<&str>| listed(o, set, |o, t| quoted(o, t));
        let sorted = |set: &FxHashSet<u32>| {
            let mut all: Vec<&str> = set.iter().map(|n| text(*n)).collect();
            all.sort_unstable();
            all
        };
        let days = |o: &mut String, d: &mut Vec<(i64, i64)>| {
            d.sort_unstable();
            listed(o, d.iter(), |o, (day, n)| {
                let _ = write!(o, "[\"{}\",{n}]", day_text(*day));
            });
        };
        words(&mut o, ids.iter().map(|n| text(*n)).collect());
        ids.iter().for_each(|i| {
            extra.remove(i);
        });
        o.push_str(",\"extra\":");
        words(&mut o, sorted(&extra));
        o.push_str(",\"mailers\":");
        words(&mut o, sorted(&mailers));
        let _ = write!(o, ",\"mailer_events\":{mailer_events:?},\"names\":");
        let counts = |o: &mut String, c: &[(u32, i64)]| {
            listed(o, c, |o, (name, n)| {
                o.push('[');
                quoted(o, text(*name));
                let _ = write!(o, ",{n}]");
            })
        };
        let having = |o: &mut String, key: &str, has: &dyn Fn(&Place) -> bool, write: &mut dyn FnMut(&mut String, usize, &mut Place), at: &mut Vec<Place>| {
            if !key.is_empty() {
                let _ = write!(o, ",\"{key}\":");
            }
            listed(o, at.iter_mut().enumerate().filter(|(_, p)| has(p)), |o, (i, p)| write(o, i, p));
        };
        having(&mut o, "", &|p| !p.names.is_empty(), &mut |o, i, p| {
            let _ = write!(o, "[{i},");
            counts(o, &p.names);
            o.push(']');
        }, &mut at_place);
        o.push_str(",\"orgs\":");
        listed(&mut o, &orgs, |o, (domain, found)| {
            o.push('[');
            quoted(o, text(*domain));
            o.push(',');
            counts(o, found);
            o.push(']');
        });
        let twos = |o: &mut String, key: &str, pairs: &mut dyn Iterator<Item = (&str, &str)>| {
            let _ = write!(o, ",\"{key}\":");
            listed(o, pairs, |o, (a, b)| {
                o.push('[');
                quoted(o, a);
                o.push(',');
                quoted(o, b);
                o.push(']');
            });
        };
        twos(&mut o, "x_names", &mut x_names.iter().map(|(a, b)| (text(*a), b.as_str())));
        twos(&mut o, "crm", &mut crm.iter().map(|(a, b)| (a.as_str(), b.as_str())));
        twos(&mut o, "paying", &mut paying.iter().map(|(a, b)| (a.as_str(), b.as_str())));
        twos(&mut o, "appears", &mut appears.iter().map(|(a, b)| (a.as_str(), b.as_str())));
        o.push_str(",\"listed\":");
        words(&mut o, sorted(&listing));
        o.push_str(",\"headlines\":");
        words(&mut o, sorted(&headlines));
        let number = &mut |o: &mut String, i: usize, _: &mut Place| {
            let _ = write!(o, "{i}");
        };
        having(&mut o, "called", &|p| p.called, number, &mut at_place);
        having(&mut o, "elsewhere", &|p| p.elsewhere, number, &mut at_place);
        having(&mut o, "sides", &|p| !p.sides.is_empty(), &mut |o, i, p| {
            let _ = write!(o, "[{i},");
            words(o, p.sides.iter().map(|n| text(*n)).collect());
            o.push(']');
        }, &mut at_place);
        having(&mut o, "lists", &|p| p.listed, number, &mut at_place);
        having(&mut o, "carried", &|p| !p.carried.is_empty(), &mut |o, i, p| {
            let _ = write!(o, "[{i},");
            words(o, p.carried.iter().map(|n| text(*n)).collect());
            o.push(']');
        }, &mut at_place);
        o.push_str(",\"groups\":");
        listed(&mut o, &groups, |o, (id, here)| {
            let _ = write!(o, "[{id},");
            listed(o, here, |o, (full, on)| {
                o.push('[');
                quoted(o, text(*full));
                let _ = write!(o, ",{on:?}]");
            });
            o.push(']');
        });
        o.push_str(",\"threads\":");
        let bare = (0..threads.len()).filter(|n| threads[*n].2.is_empty());
        listed(&mut o, named_threads.iter().copied().chain(bare), |o, n| {
            let (account, key, on) = &threads[n];
            o.push('[');
            quoted(o, text(*account));
            o.push(',');
            quoted(o, text(*key));
            o.push(',');
            listed(o, on, |o, (full, i)| {
                o.push('[');
                quoted(o, text(*full));
                let _ = write!(o, ",{i}]");
            });
            o.push(']');
        });
        having(&mut o, "wrote", &|p| p.wrote.is_some(), &mut |o, i, p| {
            if let Some((at, checked)) = p.wrote {
                let _ = write!(o, "[{i},{at},{}]", checked.map_or("null".into(), |c| c.to_string()));
            }
        }, &mut at_place);
        o.push_str(",\"mailings\":");
        listed(&mut o, &mut mailings, |o, x| {
            o.push('[');
            quoted(o, text(x.who));
            let _ = write!(o, ",{},", x.n);
            days(o, &mut x.days);
            let _ = write!(o, ",[\"{}\",\"{}\"],", x.latest.0, x.latest.1);
            match &x.named {
                Some((when, name)) => {
                    let _ = write!(o, "[\"{when}\",");
                    quoted(o, text(*name));
                    o.push(']');
                }
                None => o.push_str("null"),
            }
            o.push(']');
        });
        having(&mut o, "days", &|p| !p.days.is_empty(), &mut |o, i, p| {
            let _ = write!(o, "[{i},");
            days(o, &mut p.days);
            o.push(']');
        }, &mut at_place);
        having(&mut o, "roles", &|p| p.roles.iter().any(|r| !r.is_empty()), &mut |o, i, p| {
            let _ = write!(o, "[{i},");
            listed(o, p.roles.iter_mut().enumerate().filter(|(_, d)| !d.is_empty()), |o, (role, d)| {
                d.sort_unstable();
                let _ = write!(o, "[\"{}\",", ROLES[role]);
                listed(o, d.iter(), |o, day| {
                    let _ = write!(o, "\"{}\"", day_text(*day));
                });
                o.push(']');
            });
            o.push(']');
        }, &mut at_place);
        having(&mut o, "last", &|p| p.last.is_some(), &mut |o, i, p| {
            let _ = write!(o, "[{i},\"{}\"]", day_text(p.last.unwrap_or(0)));
        }, &mut at_place);
        having(&mut o, "accounts", &|p| !p.accounts.is_empty(), &mut |o, i, p| {
            let _ = write!(o, "[{i},");
            words(o, p.accounts.iter().map(|n| text(*n)).collect());
            o.push(']');
        }, &mut at_place);
        having(&mut o, "coming", &|p| p.coming.is_some(), &mut |o, i, p| {
            let _ = write!(o, "[{i},\"{}\"]", p.coming.as_ref().map_or("", |c| &c.1));
        }, &mut at_place);
        let mut all: Vec<_> = pairs.into_iter().collect();
        all.sort_unstable();
        o.push_str(",\"pairs\":");
        listed(&mut o, all, |o, ((a, b), n)| {
            let _ = write!(o, "[{a},{b},{n}]");
        });
        let _ = write!(o, ",\"big\":{big:?}");
        having(&mut o, "counts", &|_| true, &mut |o, i, p| {
            let _ = write!(o, "[{i},{}]", p.count);
        }, &mut at_place);
        having(&mut o, "first", &|_| true, &mut |o, i, p| {
            let _ = write!(o, "[{i},\"{}\"]", p.first.as_deref().unwrap_or(""));
        }, &mut at_place);
        let _ = write!(o, ",\"future\":{future},\"made\":");
        quoted(&mut o, made);
        o.push('}');
        k.spent[3] += start.elapsed().as_micros() as u64;
        Ok((o, events))
    }
}

fn set(list: &mut Vec<(String, String)>, key: String, value: String) {
    match list.iter_mut().find(|(k, _)| *k == key) {
        Some((_, old)) => *old = value,
        None => list.push((key, value)),
    }
}

/// graph_joins.Keys.see: a List-Id's own name, "Ops <ops.list.example>" is ops.list.example
fn list_name(text: &str) -> PyResult<String> {
    if text.is_empty() {
        return Ok(String::new());
    }
    if !text.is_ascii() {
        return Err(odd("a list with other letters"));
    }
    let text = text.trim().to_ascii_lowercase();
    let inside = text.strip_suffix('>').and_then(|t| t.rfind('<').map(|n| &t[n + 1..])).filter(|t| !t.is_empty() && !t.contains(|c: char| c.is_whitespace() || c == '>'));
    Ok(inside.unwrap_or(&text).trim_matches('.').to_owned())
}

#[pymodule]
fn rust_day(m: &Bound<PyModule>) -> PyResult<()> {
    m.add_class::<Kernel>()?;
    m.add_class::<Day>()?;
    m.add("Unusual", m.py().get_type::<Unusual>())
}
