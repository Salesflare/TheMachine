//! `the-machine-search` makes the vectors of search by meaning, in a little memory: the model file is mapped.
//!   the-machine-search                       says whether it can work on this computer, then waits until stdin closes
//!   the-machine-search embed MODEL           JSON lines on stdin, one answer each on stdout:
//!       {"id":1,"texts":["..."],"dims":256,"most":512}  ->  {"id":1,"vectors":[[...]],"tokens":[n]}
//!   the-machine-search convert FILE.gguf OUT   the model file from the published one, once (convert.rs)
//! It ends when stdin closes. The app starts it when there is something to embed and ends it when it is quiet
//! (machine/search/embeddings.py). No network, no port, no files but the model.
mod convert;
mod file;
mod four;
mod gemma;
mod math;
mod token;

use serde_json::{json, Value};
use std::io::{BufRead, Write};

const PROTOCOL: u32 = 1; // the app's machine/engine/release.py asks for the same

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    if math::kind() == math::Kind::Plain {
        // it would work, but take seconds a message
        let reason = if cfg!(target_arch = "aarch64") { "dotprod" } else { "avx2" };
        println!("{}", json!({"type": "unfit", "reason": reason}));
        std::process::exit(3);
    }
    let result = match args.iter().map(String::as_str).collect::<Vec<_>>()[..] {
        [] => ready(),
        ["embed", model] => embed(model),
        ["convert", from, to] => convert::convert(from, to),
        _ => Err("usage: the-machine-search [embed MODEL | convert FILE.gguf OUT]".into()),
    };
    if let Err(error) = result {
        eprintln!("{error}");
        std::process::exit(2);
    }
}

fn ready() -> Result<(), String> {
    let mut out = std::io::stdout().lock();
    writeln!(out, "{}", json!({"type": "ready", "protocol": PROTOCOL, "version": env!("CARGO_PKG_VERSION")})).and_then(|_| out.flush()).map_err(|e| e.to_string())?;
    std::io::copy(&mut std::io::stdin().lock(), &mut std::io::sink()).map_err(|e| e.to_string())?;
    Ok(())
}

fn embed(path: &str) -> Result<(), String> {
    let file = file::ModelFile::open(path)?;
    let (tokenizer, model) = (token::Tokenizer::new(&file), gemma::Gemma::new(&file));
    let mut room = gemma::Room::default();
    let mut out = std::io::stdout().lock();
    for line in std::io::stdin().lock().lines() {
        let line = line.map_err(|e| e.to_string())?;
        let answer = match serde_json::from_str::<Value>(&line) {
            Err(_) => json!({"error": "bad_request"}),
            Ok(ask) => {
                let dims = ask["dims"].as_u64().unwrap_or(256) as usize;
                let most = (ask["most"].as_u64().unwrap_or(512) as usize).clamp(3, 2048);
                let mut counts = Vec::new();
                let vectors: Vec<Vec<f32>> = ask["texts"].as_array().map(|v| &v[..]).unwrap_or(&[]).iter().map(|text| {
                    let tokens = tokenizer.encode(text.as_str().unwrap_or(""), most);
                    counts.push(tokens.len());
                    model.embed(&tokens, dims, &mut room)
                }).collect();
                json!({"id": ask["id"], "vectors": vectors, "tokens": counts})
            }
        };
        writeln!(out, "{answer}").and_then(|_| out.flush()).map_err(|e| e.to_string())?;
    }
    Ok(())
}
