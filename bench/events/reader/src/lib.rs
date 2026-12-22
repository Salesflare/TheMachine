//! fast_lines.py in Rust: an HTML mail's lines, or None for markup that isn't ordinary (Python reads those).
use pyo3::prelude::*;
use pyo3::types::{PyDict, PyTuple};
use std::collections::HashMap;

const VOID: [&str; 15] = ["br", "img", "hr", "meta", "link", "input", "area", "base", "col", "embed", "source", "track", "wbr", "param", ""];
const REST: [&str; 3] = ["divrplyfwdmsg", "appendonsend", "mail-editor-reference-message-container"];
const QUOTES: [&str; 6] = ["gmail_quote", "yahoo_quoted", "protonmail_quote", "tutanota_quote", "moz-cite", "mail-quote"];
const NESTED: usize = 40;
const CONTAINERS: usize = 2000;

struct Line { text: String, inside: Vec<usize>, at: Option<usize>, soft: bool, space: bool }
#[derive(Clone, Copy, PartialEq)]
enum Kind { Rest, Cite, Plain, Around }
struct Open { tag: String, found: Option<usize>, block: Option<(usize, bool)> }
type Attrs = Vec<(String, Option<String>)>;

fn blank(c: char) -> bool { c.is_whitespace() || ('\x1c'..='\x1f').contains(&c) }
fn gap(b: u8) -> bool { matches!(b, b' ' | b'\t' | b'\r' | b'\n') }
fn word(b: u8) -> bool { b.is_ascii_alphanumeric() || matches!(b, b':' | b'_' | b'.' | b'-') }
fn plain_name(s: &str) -> &str { let mut s = s; while let Some(r) = s.strip_prefix("x_") { s = r; } s }
fn chars(b: &[u8]) -> usize { b.iter().filter(|&&x| x & 0xC0 != 0x80).count() }

fn positive(v: &str) -> bool {
    if v == "auto" || v.starts_with('-') { return false; }
    let unit = |s: &str| s.bytes().all(|b| b.is_ascii_lowercase() || b == b'%');
    let whole = v.trim_start_matches('0');
    if whole.len() < v.len() && unit(whole) { return false; }
    if let Some(r) = whole.strip_prefix('.') {
        let rest = r.trim_start_matches('0');
        if rest.len() < r.len() && unit(rest) { return false; }
    }
    true
}

fn margins(attrs: &Attrs) -> Option<(bool, bool)> {
    let (mut top, mut bottom) = (true, true);
    let style = match attrs.iter().find(|a| a.0 == "style") { Some((_, Some(v))) => v, _ => return Some((true, true)) };
    if !style.is_ascii() { return None; }
    for rule in style.to_ascii_lowercase().split(';') {
        let (name, value) = rule.split_once(':').unwrap_or((rule, ""));
        let lengths: Vec<&str> = value.split('!').next().unwrap().split(blank).filter(|x| !x.is_empty()).collect();
        if lengths.is_empty() { continue; }
        match name.trim_matches(blank) {
            "margin" => { top = positive(lengths[0]); bottom = positive(lengths[if lengths.len() >= 3 { 2 } else { 0 }]); }
            "margin-top" => top = positive(lengths[0]),
            "margin-bottom" => bottom = positive(lengths[0]),
            _ => {}
        }
    }
    Some((top, bottom))
}

fn container(tag: &str, attrs: &Attrs) -> Option<Option<Kind>> {
    let last = |name: &str| attrs.iter().rev().find(|a| a.0 == name).map(|a| a.1.clone().unwrap_or_default());
    let (id, class, kind) = (last("id").unwrap_or_default(), last("class").unwrap_or_default(), last("type").unwrap_or_default());
    if !id.is_ascii() || !class.is_ascii() || !kind.is_ascii() { return None; }
    if REST.contains(&plain_name(&id.to_ascii_lowercase())) { return Some(Some(Kind::Rest)); }
    let class = class.to_ascii_lowercase();
    let classes: Vec<&str> = class.split(blank).map(plain_name).collect();
    Some(if tag == "blockquote" {
        let cite = kind.eq_ignore_ascii_case("cite") || last("cite").is_some() || classes.iter().any(|c| QUOTES.contains(c));
        Some(if cite { Kind::Cite } else { Kind::Plain })
    } else if classes.contains(&"yahoo_quoted") { Some(Kind::Cite) } else if classes.contains(&"gmail_quote") { Some(Kind::Around) } else { None })
}

/// What follows a start tag's name: its attributes as (name, value) and whether it closes itself, with the position after it.
fn attributes<'a>(b: &'a [u8], s: &'a str, mut i: usize) -> Option<(Vec<(&'a str, Option<&'a str>)>, bool, usize)> {
    let mut out = vec![];
    loop {
        let from = i;
        while i < b.len() && gap(b[i]) { i += 1; }
        match b.get(i)? {
            b'>' => return Some((out, false, i + 1)),
            b'/' if b.get(i + 1) == Some(&b'>') => return Some((out, true, i + 2)),
            c if i > from && (c.is_ascii_alphabetic() || matches!(c, b'_' | b':')) => {}
            _ => return None,
        }
        let name = i;
        while i < b.len() && word(b[i]) { i += 1; }
        let end = i;
        let mut j = i;
        while j < b.len() && gap(b[j]) { j += 1; }
        if b.get(j) != Some(&b'=') { out.push((&s[name..end], None)); continue; }
        j += 1;
        while j < b.len() && gap(b[j]) { j += 1; }
        let quote = *b.get(j)?;
        let value;
        if quote == b'"' || quote == b'\'' {
            let close = j + 1 + s[j + 1..].find(quote as char)?;
            value = &s[j + 1..close];
            i = close + 1;
        } else {
            let start = j;
            for c in s[j..].chars() {
                if blank(c) || c == '>' { break; }
                if matches!(c, '"' | '\'' | '<' | '=' | '`' | '/' | '&') { return None; }
                j += c.len_utf8();
            }
            if j == start || !(gap(*b.get(j)?) || b[j] == b'>') { return None; }
            value = &s[start..j];
            i = j;
        }
        out.push((&s[name..end], Some(value)));
    }
}

fn ending(b: &[u8], from: usize, name: &[u8]) -> Option<usize> {
    let mut i = from;
    while let Some(k) = b[i..].iter().position(|&x| x == b'<') {
        i += k + 1;
        if b.get(i) == Some(&b'/') && b.len() > i + name.len() && b[i + 1..i + 1 + name.len()].eq_ignore_ascii_case(name) {
            let mut j = i + 1 + name.len();
            while j < b.len() && gap(b[j]) { j += 1; }
            if b.get(j) == Some(&b'>') { return Some(j + 1); }
        }
    }
    None
}

fn parts(data: &str) -> Vec<&str> {
    let (mut out, mut from, mut skip) = (vec![], 0, false);
    for (i, c) in data.char_indices() {
        if skip { skip = false; from = i + 1; continue; }
        if matches!(c, '\n' | '\r' | '\x0b' | '\x0c' | '\x1c'..='\x1e' | '\u{85}' | '\u{2028}' | '\u{2029}') {
            out.push(&data[from..i]);
            from = i + c.len_utf8();
            skip = c == '\r' && data[from..].starts_with('\n');
        }
    }
    out.push(&data[from..]);
    out
}

type Found = (Vec<Line>, Vec<(Kind, usize)>);

fn ordinary(s: &str, mail: bool, unescape: &dyn Fn(&str) -> PyResult<String>) -> PyResult<Option<Found>> {
    macro_rules! ordinary_or { ($x:expr) => { match $x { Some(v) => v, None => return Ok(None) } } }
    let b = s.as_bytes();
    let new = |inside: &Vec<usize>, soft| Line { text: String::new(), inside: inside.clone(), at: None, soft, space: false };
    let (mut opened, mut inside, mut tags, mut kinds): (Vec<Open>, Vec<usize>, HashMap<String, usize>, Vec<(Kind, usize)>) = Default::default();
    let (mut at, mut written, mut space, mut after) = (None::<usize>, 0usize, 0u8, false);
    let mut lines = vec![new(&inside, false)];
    let (mut pos, mut count) = (0, 0); // count: characters before pos, as Python counts
    while pos < b.len() {
        let lt = b[pos..].iter().position(|&x| x == b'<').map_or(b.len(), |k| pos + k);
        if lt > pos {
            let raw = &s[pos..lt];
            let held;
            let data = if raw.contains('&') {
                if lt == b.len() { return Ok(None); }
                held = unescape(raw)?;
                held.as_str()
            } else { raw };
            let mut place = count;
            for (n, part) in parts(data).into_iter().enumerate() {
                if n > 0 { lines.push(new(&inside, false)); }
                if part.chars().any(|c| !blank(c)) {
                    if after && lines.last().unwrap().at.is_some() { lines.push(new(&inside, false)); }
                    let line = lines.last_mut().unwrap();
                    if line.at.is_none() { line.at = Some(at.unwrap_or(place)); line.space = space == 2; }
                    written += 1;
                    space = 0; after = false; at = None;
                }
                lines.last_mut().unwrap().text.push_str(part);
                place += chars(part.as_bytes()) + 1;
            }
            count += chars(raw.as_bytes());
            pos = lt;
            if lt == b.len() { break; }
        }
        let here = count;
        let tag;
        let mut leaves = None;
        match *ordinary_or!(b.get(lt + 1)) {
            b'/' => {
                let mut i = lt + 2;
                if !b.get(i).is_some_and(|c| c.is_ascii_alphabetic()) { return Ok(None); }
                while i < b.len() && word(b[i]) { i += 1; }
                tag = s[lt + 2..i].to_ascii_lowercase();
                while i < b.len() && gap(b[i]) { i += 1; }
                if b.get(i) != Some(&b'>') { return Ok(None); }
                pos = i + 1;
                if tag != "script" && tag != "style" { leaves = Some(tag); }
            }
            b'!' => {
                if s[lt + 2..].starts_with("--") {
                    let body = &s[lt + 4..];
                    if body.starts_with('>') || body.starts_with("->") { return Ok(None); }
                    let k = ordinary_or!(body.find("--"));
                    if !body[k..].starts_with("-->") { return Ok(None); }
                    pos = lt + 4 + k + 3;
                } else {
                    if b.len() < lt + 10 || !b[lt + 2..lt + 9].eq_ignore_ascii_case(b"doctype") || !gap(b[lt + 9]) { return Ok(None); }
                    let k = ordinary_or!(b[lt + 10..].iter().position(|x| matches!(x, b'<' | b'>' | b'[')));
                    if b[lt + 10 + k] != b'>' { return Ok(None); }
                    pos = lt + 10 + k + 1;
                }
            }
            c if c.is_ascii_alphabetic() => {
                let mut i = lt + 1;
                while i < b.len() && word(b[i]) { i += 1; }
                tag = s[lt + 1..i].to_ascii_lowercase();
                let (raw, closed, end) = ordinary_or!(attributes(b, s, i));
                pos = end;
                if at.is_none() && tag != "img" { at = Some(here); }
                if tag == "script" || tag == "style" {
                    if closed { return Ok(None); }
                    pos = ordinary_or!(ending(b, pos, tag.as_bytes()));
                    count += chars(&b[lt..pos]);
                    continue;
                }
                let quote = mail && tag == "blockquote";
                let holds = mail && (quote || raw.iter().any(|a| a.0.eq_ignore_ascii_case("id") || a.0.eq_ignore_ascii_case("class")));
                let mut attrs: Attrs = vec![];
                if holds || tag == "p" {
                    for (k, v) in raw {
                        let v = match v { Some(v) if v.contains('&') => Some(unescape(v)?), v => v.map(str::to_string) };
                        attrs.push((k.to_ascii_lowercase(), v));
                    }
                }
                let mut found = None;
                if holds {
                    if let Some(kind) = ordinary_or!(container(&tag, &attrs)) {
                        if inside.len() < NESTED && kinds.len() < CONTAINERS { kinds.push((kind, here)); found = Some(kinds.len()); }
                    }
                }
                let before = inside.is_empty() && (found.is_some() || quote);
                let block = quote || matches!(tag.as_str(), "p" | "div" | "li") || !mail && tag == "tr";
                let (top, bottom) = if tag == "p" { ordinary_or!(margins(&attrs)) } else { (false, false) };
                if !VOID.contains(&tag.as_str()) {
                    opened.push(Open { tag: tag.clone(), found, block: block.then_some((written, bottom)) });
                    *tags.entry(tag.clone()).or_default() += 1;
                    if let Some(q) = found { inside.push(q); }
                }
                if tag == "img" { at = None; }
                if top || before { space = 2; }
                if tag == "br" { space = 2.min(space.max(after as u8) + 1); }
                if matches!(tag.as_str(), "img" | "hr" | "table") { written += 1; }
                if block || tag == "br" || found.is_some() { lines.push(new(&inside, !block && tag != "br")); }
                if closed { leaves = Some(tag); }
            }
            _ => return Ok(None),
        }
        count += chars(&b[lt..pos]);
        let Some(name) = leaves else { continue };
        if tags.get(&name).is_some_and(|&n| n > 0) {
            let i = opened.iter().rposition(|o| o.tag == name).unwrap();
            let (mut closing, mut rest) = (false, vec![]);
            for o in opened.split_off(i) {
                *tags.get_mut(&o.tag).unwrap() -= 1;
                if let Some((was, bottom)) = o.block {
                    after = true;
                    if was == written || bottom { space = 2; }
                }
                if let Some(q) = o.found { closing = true; if kinds[q - 1].0 == Kind::Rest { rest.push(q); } }
            }
            for q in rest {
                opened.push(Open { tag: "#rest".into(), found: Some(q), block: None });
                *tags.entry("#rest".into()).or_default() += 1;
            }
            if closing {
                inside = opened.iter().filter_map(|o| o.found).collect();
                lines.push(new(&inside, true));
            }
        }
        at = None;
    }
    Ok(Some((lines, kinds)))
}

#[pyfunction]
fn read<'py>(py: Python<'py>, value: &str, mail: bool) -> PyResult<Option<(Vec<(String, Bound<'py, PyTuple>, Option<usize>, bool, bool)>, Bound<'py, PyDict>, Bound<'py, PyDict>)>> {
    let python = py.import("html")?.getattr("unescape")?;
    let Some((lines, kinds)) = ordinary(value, mail, &|x| python.call1((x,))?.extract())? else { return Ok(None) };
    let (names, starts) = (PyDict::new(py), PyDict::new(py));
    for (n, (kind, at)) in kinds.iter().enumerate() {
        names.set_item(n + 1, match kind { Kind::Rest => "rest", Kind::Cite => "cite", Kind::Plain => "plain", Kind::Around => "around" })?;
        starts.set_item(n + 1, at)?;
    }
    let mut out = Vec::with_capacity(lines.len());
    for l in lines { out.push((l.text, PyTuple::new(py, l.inside)?, l.at, l.soft, l.space)); }
    Ok(Some((out, names, starts)))
}

#[pymodule]
fn mail_reader_rs(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(read, m)?)
}
