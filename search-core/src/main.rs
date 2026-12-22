//! Prototype: `the-machine-search embed MODEL.tmv` reads JSON lines on stdin and answers each on stdout:
//!   {"id":1,"texts":["..."],"dims":256,"most":512}  ->  {"id":1,"vectors":[[...]],"tokens":[n]}
//!   {"id":2,"tokens":"text"}                        ->  {"id":2,"tokens":[...]}
//! It ends when stdin closes. The app starts it when there is something to embed and closes it when it is quiet, so at
//! rest it takes nothing. No network, no port, no files but the model.
mod file;
mod four;
mod gemma;
mod math;
mod model;
mod scan;
mod token;

use serde_json::{json, Value};
use std::io::{BufRead, Write};

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let result = match args.iter().map(String::as_str).collect::<Vec<_>>()[..] {
        ["embed", path] => embed(path),
        ["scan", path, width] => scan_file(path, width),
        _ => Err("usage: the-machine-search embed MODEL.tmv".into()),
    };
    if let Err(error) = result {
        eprintln!("{error}");
        std::process::exit(2);
    }
}

/// For measuring only: `scan COLUMNS WIDTH`, then lines of JSON [KEEP, [the question]]; answers with the best slots.
fn scan_file(path: &str, width: &str) -> Result<(), String> {
    let columns = std::fs::read(path).map_err(|e| e.to_string())?;
    let width: usize = width.parse().map_err(|_| "width")?;
    let mut out = std::io::stdout().lock();
    for line in std::io::stdin().lock().lines() {
        let line = line.map_err(|e| e.to_string())?;
        let (keep, asked): (usize, Vec<f32>) = serde_json::from_str(&line).map_err(|e| e.to_string())?;
        let tables = scan::tables(&asked);
        let slots: Vec<u32> = scan::best(&columns, &tables, columns.len() / width, keep).iter().map(|n| n.1).collect();
        writeln!(out, "{}", json!(slots)).and_then(|_| out.flush()).map_err(|e| e.to_string())?;
    }
    Ok(())
}

fn embed(path: &str) -> Result<(), String> {
    let file = file::ModelFile::open(path)?;
    let tokenizer = token::Tokenizer::new(&file);
    let (small, gemma) = if file.header["shape"] == "gemma" { (None, Some(gemma::Gemma::new(&file))) } else { (Some(model::Model::new(&file)), None) };
    let mut room = model::Room::default();
    let mut out = std::io::stdout().lock();
    for line in std::io::stdin().lock().lines() {
        let line = line.map_err(|e| e.to_string())?;
        let answer = match serde_json::from_str::<Value>(&line) {
            Err(_) => json!({"error": "bad_request"}),
            Ok(ask) if ask["tokens"].is_string() => json!({"id": ask["id"], "tokens": tokenizer.encode(ask["tokens"].as_str().unwrap(), 8192)}),
            Ok(ask) => {
                let dims = ask["dims"].as_u64().unwrap_or(384) as usize;
                let most = (ask["most"].as_u64().unwrap_or(512) as usize).clamp(3, 8192);
                let mut counts = Vec::new();
                let vectors: Vec<Vec<f32>> = ask["texts"].as_array().map(|v| &v[..]).unwrap_or(&[]).iter().map(|text| {
                    let tokens = tokenizer.encode(text.as_str().unwrap_or(""), most);
                    counts.push(tokens.len());
                    match (&small, &gemma) {
                        (Some(model), _) => model.embed(&tokens, dims, &mut room),
                        (_, Some(model)) => model.embed(&tokens, dims, &mut room),
                        _ => Vec::new(),
                    }
                }).collect();
                json!({"id": ask["id"], "vectors": vectors, "tokens": counts})
            }
        };
        writeln!(out, "{answer}").and_then(|_| out.flush()).map_err(|e| e.to_string())?;
    }
    Ok(())
}
