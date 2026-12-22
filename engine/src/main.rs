//! The Machine's agent loop, one program for all runs, started and kept by the app (machine/engine). It talks to the app
//! over its own stdin and stdout, one JSON object a line, and to the model's provider; to nothing else.
//!
//! In:  start (run, route, instructions, items, message, tool, ...), result (run, call, output), stop (run).
//! Out: ready, items and fold (what to keep of a run, in order), call (a tool call, for the app to decide on, do and
//!      answer), asked (one model call: its times and tokens), done (how a run ended).
//!
//! It has no tools, reads and writes no files and keeps nothing: the provider's key comes with each start and goes with
//! the run. Its stdin closed means the app is gone: it stops at once, whatever it was doing.
//!
//! Two threads only read and write lines, so neither a slow app nor a run ever holds up another run. All runs are tasks on
//! one more: they wait for the network, they don't compute.
mod model;
mod run;

use serde_json::{json, Value};
use std::collections::HashMap;
use std::io::{BufRead, Write};
use std::sync::mpsc;
use tokio::sync::{mpsc::UnboundedSender, oneshot};

/// Lines for the app, in the order they were said.
pub type Say = mpsc::Sender<Value>;

/// A run as the reader of stdin sees it: its stop switch, and where the app's answers go.
struct Going {
    stop: Option<oneshot::Sender<()>>,
    answers: UnboundedSender<(String, String)>,
}

fn write(lines: mpsc::Receiver<Value>) {
    let mut out = std::io::stdout().lock();
    for line in lines {
        if writeln!(out, "{line}").and_then(|_| out.flush()).is_err() {
            std::process::exit(0); // nobody reads any more: the app is gone
        }
    }
}

fn read(told: UnboundedSender<Value>) {
    for line in std::io::stdin().lock().lines() {
        let Ok(line) = line else { break };
        if let Ok(value) = serde_json::from_str(&line) {
            let _ = told.send(value);
        }
    }
    std::process::exit(0);
}

#[tokio::main(flavor = "current_thread")]
async fn main() {
    let (say, lines) = mpsc::channel();
    let (tell, mut told) = tokio::sync::mpsc::unbounded_channel();
    std::thread::spawn(move || write(lines));
    std::thread::spawn(move || read(tell));
    let client = model::client();
    let (ended, mut over) = tokio::sync::mpsc::unbounded_channel::<String>();
    let mut going: HashMap<String, Going> = HashMap::new();
    let _ = say.send(json!({"type": "ready", "version": env!("CARGO_PKG_VERSION")}));
    loop {
        let told = tokio::select! {
            Some(id) = over.recv() => { going.remove(&id); continue }
            Some(told) = told.recv() => told,
        };
        let id = told["run"].as_str().unwrap_or_default().to_string();
        match told["type"].as_str() {
            Some("start") if !going.contains_key(&id) => {
                let (stop, stopped) = oneshot::channel();
                let (answers, answered) = tokio::sync::mpsc::unbounded_channel();
                going.insert(id.clone(), Going { stop: Some(stop), answers });
                let work = tokio::spawn(run::whole(told, id.clone(), stopped, answered, client.clone(), say.clone()));
                let (say, ended) = (say.clone(), ended.clone());
                tokio::spawn(async move {
                    // A run that broke ends alone
                    let mut done = work.await.unwrap_or_else(|_| json!({"status": "error", "error": "runtime_error"}));
                    done["type"] = json!("done");
                    done["run"] = json!(id);
                    let _ = say.send(done);
                    let _ = ended.send(id);
                });
            }
            Some("result") => {
                if let Some(run) = going.get(&id) {
                    let text = |key: &str| told[key].as_str().unwrap_or_default().to_string();
                    let _ = run.answers.send((text("call"), text("output")));
                }
            }
            Some("stop") => {
                if let Some(stop) = going.get_mut(&id).and_then(|run| run.stop.take()) {
                    let _ = stop.send(());
                }
            }
            _ => {}
        }
    }
}
