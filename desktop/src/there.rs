//! Something they asked to see on this computer, on their phone or by voice ("show that on my computer"): the robot says so in its bubble, and Show opens
//! it. Where a dashboard is in front here it opens there by itself, and the robot says nothing (the Machine's machine/app/show_there.py).
//!
//! The Machine holds the question until there is something, so it is here at once. Asked only while there is another device (the look says so), somebody is at
//! this computer and the robot may speak. What comes is a key and the words to say, never what it is.
use crate::machine::Machine;
use crate::{speak, Shared};
use serde_json::{json, Value};
use std::sync::atomic::Ordering;
use std::sync::mpsc::{channel, RecvTimeoutError};
use std::time::{Duration, Instant, SystemTime};
use tauri::{AppHandle, Manager};

const HOLD: u64 = 25;
/// Held shorter than this isn't worth a request.
const LEAST: u64 = 5;
const AGAIN: Duration = Duration::from_secs(15);
/// How often it looks whether somebody is there, and whether the computer slept.
const STEP: Duration = Duration::from_secs(2);
/// Nothing was touched for this long: nobody is there.
const USED: Duration = Duration::from_secs(120);
/// A dashboard that is in front has shown it by then.
const FIRST: Duration = Duration::from_secs(3);

/// How long the Machine is asked to hold one: a proxy between them that cuts it off twice gets shorter ones, and in the end none.
#[derive(Debug, PartialEq)]
struct Hold {
    seconds: u64,
    cut: u8,
}

impl Hold {
    fn new() -> Hold {
        Hold { seconds: HOLD, cut: 0 }
    }

    /// One that got no answer after this long. How long to wait now.
    fn lost(&mut self, after: Duration) -> Duration {
        if self.seconds == 0 || after < Duration::from_secs(4) {
            return AGAIN; // not reached at all
        }
        self.cut += 1;
        if self.cut > 1 {
            self.cut = 0;
            self.seconds = if self.seconds > LEAST { (after.as_secs() / 2).max(LEAST) } else { 0 };
        }
        Duration::from_secs(1)
    }
}

/// The time by the clock went on much further than this program did: the computer slept, and what it had asked is gone.
fn slept(clock: Duration, ran: Duration) -> bool {
    clock > ran + Duration::from_secs(5)
}

/// Asks on a thread of its own. None: the computer slept meanwhile, so it is asked again right away.
fn ask(machine: &Machine, args: Value, seconds: u64) -> Option<Result<Value, String>> {
    let (tell, told) = channel();
    let machine = machine.clone();
    std::thread::spawn(move || tell.send(machine.there(args, seconds + 10)));
    loop {
        let (clock, ran) = (SystemTime::now(), Instant::now());
        match told.recv_timeout(STEP) {
            Ok(answer) => return Some(answer),
            Err(RecvTimeoutError::Disconnected) => return Some(Err("failed".into())),
            Err(RecvTimeoutError::Timeout) if slept(clock.elapsed().unwrap_or_default(), STEP.min(ran.elapsed())) => return None,
            Err(RecvTimeoutError::Timeout) => {}
        }
    }
}

/// One question, and how long to wait until the next.
fn round(app: &AppHandle, machine: &Machine, hold: &mut Hold, key: &mut String) -> Duration {
    let asks = |key: &str, hold: u64| json!({"do": "look", "device": app.state::<Shared>().device(), "kind": "computer", "robot": true, "idle": 0, "hold": hold, "key": key});
    let began = Instant::now();
    let answer = match ask(machine, asks(key, hold.seconds), hold.seconds) {
        None => return Duration::ZERO,
        Some(Err(_)) => return hold.lost(began.elapsed()),
        Some(Ok(answer)) => answer,
    };
    hold.cut = 0;
    let found = words(&answer);
    if found.as_ref().map(|f| f.0.as_str()) != (!key.is_empty()).then_some(key.as_str()) {
        key.clear();
        speak::no_longer(app);
        if let Some((new, _, _)) = found {
            std::thread::sleep(FIRST);
            match ask(machine, asks("", 0), 0) {
                Some(Ok(answer)) => if let Some((now, says, opens)) = words(&answer).filter(|w| w.0 == new) {
                    speak::ready(app, &now, says, opens);
                    *key = now;
                },
                _ => return Duration::ZERO,
            }
        }
    }
    Duration::from_secs(answer["again"].as_u64().unwrap_or(AGAIN.as_secs()).min(AGAIN.as_secs()))
}

/// The key of what waits, what the robot says of it, and its button, in the Machine's words.
fn words(answer: &Value) -> Option<(String, String, String)> {
    let word = |name: &str| answer[name].as_str().map(|w| w.chars().filter(|c| !c.is_control()).take(60).collect::<String>()).filter(|w| !w.is_empty());
    let key = word("key").filter(|k| k.len() <= 32 && k.bytes().all(|b| b.is_ascii_alphanumeric()))?;
    Some((key, word("says")?, word("opens")?))
}

pub fn watch(app: &AppHandle) {
    let app = app.clone();
    std::thread::spawn(move || {
        let (mut hold, mut key, mut watch, mut used) = (Hold::new(), String::new(), None::<crate::touched::Watch>, None::<Instant>);
        loop {
            std::thread::sleep(STEP);
            let shared = app.state::<Shared>();
            let Some(machine) = shared.machine().filter(|_| shared.several.load(Ordering::Relaxed)) else {
                watch = None;
                continue;
            };
            if watch.is_some_and(|mut watch| watch.there()) {
                used = Some(Instant::now());
            }
            watch = Some(crate::touched::Watch::new()); // also what is touched while one is held
            if used.is_some_and(|at| at.elapsed() < USED) && !shared.saved.lock().unwrap().no_robot && speak::up(&app) {
                std::thread::sleep(round(&app, &machine, &mut hold, &mut key));
            }
        }
    });
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_proxy_that_cuts_it_off_gets_shorter_ones() {
        let (mut hold, ten) = (Hold::new(), Duration::from_secs(10));
        assert_eq!((hold.lost(Duration::from_secs(1)), hold.seconds), (AGAIN, 25)); // not reached
        hold.lost(ten);
        assert_eq!(hold.seconds, 25); // once is a restart of the Machine
        hold.lost(ten);
        assert_eq!(hold.seconds, 5);
        hold.lost(Duration::from_secs(5));
        hold.lost(Duration::from_secs(5));
        assert_eq!((hold.seconds, hold.lost(ten)), (0, AGAIN));
    }

    #[test]
    fn it_notices_that_the_computer_slept() {
        assert!(slept(Duration::from_secs(600), STEP));
        assert!(!slept(Duration::from_millis(2100), STEP));
    }

    #[test]
    fn only_a_key_with_words_is_said() {
        assert_eq!(words(&json!({"key": "a1", "says": "Ready to show here", "opens": "Show"})), Some(("a1".into(), "Ready to show here".into(), "Show".into())));
        for no in [json!({}), json!({"key": "a1"}), json!({"key": "a1&x=1", "says": "a", "opens": "b"})] {
            assert_eq!(words(&no), None);
        }
    }
}
