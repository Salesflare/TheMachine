//! The Machine's agent loop, one program for all runs, started and kept by the app (machine/engine). It talks to the app
//! over its own stdin and stdout, one JSON object a line, and to the model's provider; to nothing else.
//!
//! In:  hello (protocol), start (run, route, instructions, items, message, tools, ...), result (run, call, output, end: true when
//!      the run is finished with it, false when the model must go on), tell (run,
//!      text: words into a run that is going on), route (run, route or null: the answer to ours), stop (run).
//! Out: ready (protocol), items and fold (what to keep of a run, in order), call (a tool call, for the app to decide on, do
//!      and answer), text (a piece of what the model writes, for a run started with `stream`), writing (new: a call
//!      of a tool named in the start's `writes` begins; text: a piece of its arguments, as the model writes them), asked (one model call: its
//!      times and tokens), route (the model can't be reached: another one or a fresh token, for a start with `routes`), done (how a run ended).
//! Both begin with the protocol they speak: the app doesn't work with an engine of another one. New lines and new fields
//! don't change it: either side passes over what it doesn't know.
//!
//! Started as `smaller <bytes>` it does one other thing and ends: it makes a picture smaller (picture.rs). As `pcm <seconds>`: a voice
//! note as plain sound (sound.rs).
//!
//! It has no tools, reads and writes no files and keeps nothing: the provider's key comes with each start and goes with
//! the run. Its stdin closed means the app is gone: it stops at once, whatever it was doing.
//!
//! Two threads only read and write lines, so neither a slow app nor a run ever holds up another run. All runs are tasks on
//! one more: they wait for the network, they don't compute.
mod hear;
mod model;
mod picture;
mod providers;
mod run;
mod sound;

use serde_json::{json, Value};
use std::collections::HashMap;
use std::io::{BufRead, Write};
use std::sync::mpsc;
use tokio::sync::{mpsc::UnboundedSender, oneshot};

const PROTOCOL: u32 = 1;

/// Lines for the app, in the order they were said.
pub type Say = mpsc::Sender<Value>;

/// A run as the reader of stdin sees it: its stop switch, and where the app's answers and words go.
struct Going {
    stop: Option<oneshot::Sender<()>>,
    hears: UnboundedSender<run::Told>,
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
    let words: Vec<String> = std::env::args().skip(1).collect();
    if let [name, most] = words.as_slice() {
        let done = match name.as_str() {
            "smaller" => most.parse().is_ok_and(picture::command),
            "pcm" => most.parse().is_ok_and(sound::command),
            "hear" => most == "--can" && writeln!(std::io::stdout(), "yes").is_ok(), // the app asks before it relies on it
            _ => false,
        };
        std::process::exit(if done { 0 } else { 1 });
    }
    if let [name, folder, threads] = words.as_slice() {
        let done = name == "hear" && threads.parse().is_ok_and(|threads| hear::command(folder, threads));
        std::process::exit(if done { 0 } else { 1 });
    }
    let (say, lines) = mpsc::channel();
    let (tell, mut told) = tokio::sync::mpsc::unbounded_channel();
    std::thread::spawn(move || write(lines));
    std::thread::spawn(move || read(tell));
    let client = providers::client();
    let (ended, mut over) = tokio::sync::mpsc::unbounded_channel::<String>();
    let mut going: HashMap<String, Going> = HashMap::new();
    let _ = say.send(json!({"type": "ready", "protocol": PROTOCOL, "version": env!("CARGO_PKG_VERSION")}));
    loop {
        let told = tokio::select! {
            biased; // what ended first: a run can be started again as soon as the app reads its `done`
            Some(id) = over.recv() => { going.remove(&id); continue }
            Some(told) = told.recv() => told,
        };
        let id = told["run"].as_str().unwrap_or_default().to_string();
        match told["type"].as_str() {
            Some("start") if !going.contains_key(&id) => {
                let (stop, stopped) = oneshot::channel();
                let (hears, heard) = tokio::sync::mpsc::unbounded_channel();
                going.insert(id.clone(), Going { stop: Some(stop), hears });
                let work = tokio::spawn(run::whole(told, id.clone(), stopped, heard, client.clone(), say.clone()));
                let (say, ended) = (say.clone(), ended.clone());
                tokio::spawn(async move {
                    // A run that broke ends alone
                    let mut done = work.await.unwrap_or_else(|_| json!({"status": "error", "error": "runtime_error"}));
                    done["type"] = json!("done");
                    done["run"] = json!(id);
                    let _ = ended.send(id);
                    let _ = say.send(done);
                });
            }
            Some(kind @ ("result" | "tell" | "route")) => {
                if let Some(run) = going.get(&id) {
                    let text = |key: &str| told[key].as_str().unwrap_or_default().to_string();
                    let _ = run.hears.send(match kind {
                        "tell" => run::Told::Words(text("text")),
                        "route" => run::Told::Route(told["route"].is_object().then(|| told["route"].clone())),
                        _ => run::Told::Result(text("call"), text("output"), told["images"].as_array().into_iter().flatten().filter_map(|i| i.as_str().map(str::to_string)).collect(), match told["end"].as_bool() { Some(true) => run::Ends::Yes, Some(false) => run::Ends::No, None => run::Ends::Free }),
                    });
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
