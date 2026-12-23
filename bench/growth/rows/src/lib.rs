//! Opens a sealed JSON value as message_seal.Sealer._open_json does, with the same text as the answer. A measurement only.
use base64::Engine;
use blake2::digest::{consts::U16, KeyInit, Mac};
use pyo3::{exceptions::PyValueError, prelude::*};
use serde_json::{Map, Value};
use sha3::digest::{ExtendableOutput, Update, XofReader};

type Tag = blake2::Blake2bMac<U16>;

fn bad(what: &str) -> PyErr {
    PyValueError::new_err(what.to_string())
}

fn open(enc: &[u8], mac: &[u8], raw: &[u8], magic: usize, nonce: usize, tag: usize) -> PyResult<Vec<u8>> {
    if raw.len() < magic + nonce + tag {
        return Err(bad("short"));
    }
    let (body, given) = raw.split_at(raw.len() - tag);
    let mut check = <Tag as KeyInit>::new_from_slice(mac).map_err(|_| bad("key"))?;
    Mac::update(&mut check, body);
    check.verify_slice(given).map_err(|_| bad("did not open"))?;
    let mut stream = sha3::Shake256::default();
    stream.update(enc);
    stream.update(&body[magic..magic + nonce]);
    let mut data = body[magic + nonce..].to_vec();
    let mut keys = vec![0u8; data.len()];
    stream.finalize_xof().read(&mut keys);
    data.iter_mut().zip(&keys).for_each(|(d, k)| *d ^= k);
    Ok(data)
}

fn joined(text: &str, member: &str, enc: &[u8], mac: &[u8], sizes: (usize, usize, usize)) -> PyResult<Map<String, Value>> {
    let mut value: Map<String, Value> = serde_json::from_str(text).map_err(|_| bad("json"))?;
    let sealed = value.remove(member).ok_or_else(|| bad("no member"))?;
    let raw = base64::engine::general_purpose::STANDARD.decode(sealed.as_str().unwrap_or("")).map_err(|_| bad("base64"))?;
    let hidden: Map<String, Value> = serde_json::from_slice(&open(enc, mac, &raw, sizes.0, sizes.1, sizes.2)?).map_err(|_| bad("hidden"))?;
    value.extend(hidden);
    Ok(value)
}

/// The opened JSON as text: keys in order, no spaces.
#[pyfunction]
fn open_json(text: &str, member: &str, enc: &[u8], mac: &[u8], sizes: (usize, usize, usize)) -> PyResult<String> {
    serde_json::to_string(&joined(text, member, enc, mac, sizes)?).map_err(|_| bad("write"))
}

/// Only the members asked for, as JSON text: what most readers use of a message's details.
#[pyfunction]
fn open_members(text: &str, member: &str, enc: &[u8], mac: &[u8], sizes: (usize, usize, usize), wanted: Vec<String>) -> PyResult<Vec<Option<String>>> {
    let value = joined(text, member, enc, mac, sizes)?;
    Ok(wanted.iter().map(|k| value.get(k).map(|v| v.to_string())).collect())
}

fn text(value: rusqlite::types::ValueRef, enc: &[u8], mac: &[u8], sizes: (usize, usize, usize), magic: &[u8]) -> Result<String, String> {
    use rusqlite::types::ValueRef::*;
    match value {
        Blob(raw) if raw.starts_with(magic) => {
            let data = open(enc, mac, raw, sizes.0, sizes.1, sizes.2).map_err(|_| "did not open".to_string())?;
            String::from_utf8(data).map_err(|e| e.to_string())
        }
        Text(t) => Ok(String::from_utf8_lossy(t).into_owned()),
        _ => Ok(String::new()),
    }
}

/// One call for a whole search step: reads these messages, opens them, keeps those with every word, and gives back JSON
/// text. Python's lock is let go from start to end.
#[pyfunction]
#[pyo3(signature = (path, ids, words, member, enc, mac, sizes, magic))]
#[allow(clippy::too_many_arguments)]
fn matching(py: Python<'_>, path: String, ids: Vec<i64>, words: Vec<String>, member: String, enc: Vec<u8>, mac: Vec<u8>, sizes: (usize, usize, usize), magic: Vec<u8>) -> PyResult<String> {
    let found: Result<String, String> = py.allow_threads(|| {
        let say = |e: rusqlite::Error| e.to_string();
        let db = rusqlite::Connection::open_with_flags(&path, rusqlite::OpenFlags::SQLITE_OPEN_READ_ONLY).map_err(say)?;
        let mut read = db.prepare("SELECT title,body,metadata FROM events WHERE id=?").map_err(say)?;
        let mut out: Vec<Value> = Vec::new();
        for id in ids {
            let mut rows = read.query([id]).map_err(say)?;
            let Some(row) = rows.next().map_err(say)? else { continue };
            let title = text(row.get_ref(0).map_err(say)?, &enc, &mac, sizes, &magic)?;
            let body = text(row.get_ref(1).map_err(say)?, &enc, &mac, sizes, &magic)?;
            let all = format!("{title}\n{body}").to_lowercase();
            if !words.iter().all(|w| all.contains(w.as_str())) {
                continue;
            }
            let meta = text(row.get_ref(2).map_err(say)?, &enc, &mac, sizes, &magic)?;
            let meta = if meta.contains(&member) { joined(&meta, &member, &enc, &mac, sizes).map_err(|_| "details did not open".to_string())? } else { serde_json::from_str(&meta).unwrap_or_default() };
            let start: String = body.chars().take(300).collect();
            out.push(serde_json::json!([id, title, start, meta.get("from")]));
        }
        serde_json::to_string(&out).map_err(|e| e.to_string())
    });
    found.map_err(PyValueError::new_err)
}

#[pymodule]
fn rows_rs(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(open_json, m)?)?;
    m.add_function(wrap_pyfunction!(matching, m)?)?;
    m.add_function(wrap_pyfunction!(open_members, m)?)
}
