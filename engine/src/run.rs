//! One run: ask the model, hand its tool calls to the app, tell it what came of them, until it asks for nothing more.
use crate::model::{End, Event, Failed, Item, Provider, Request, Role, Tool, Usage, What, Why};
use crate::{providers, Say};
use serde_json::{json, Value};
use std::sync::atomic::{AtomicU64, AtomicUsize, Ordering::Relaxed};
use std::time::{Duration, Instant};
use tokio::sync::{mpsc::UnboundedReceiver, oneshot};
use tokio::time::{sleep, timeout};

const PATIENCE: u64 = 300; // seconds: a provider that asks for a longer wait has said no
const RECENT: u64 = 20_000; // tokens of its last steps that stay word for word then, at most an eighth of the context
const FULL: f64 = 0.7; // of the model's context: past this the session is folded into notes
const TOOL_KEPT: usize = 750; // characters kept of each end of an older tool result, for making the notes
const ROUTES: u32 = 8; // other ways to a model tried in one run at most
const ELSEWHERE: [&str; 7] = ["rate_limited", "usage_limited", "auth_failed", "not_eligible", "no_model", "provider_error", "connection_error"]; // failures another model or a fresh token can get past
const SILENT: Duration = Duration::from_secs(120); // without any answer from the app: its calls count as refused, and the run ends

/// What the app says into a run that is going on.
pub enum Told {
    Result(String, String, Vec<String>, Ends), // of a tool call: its id, output and pictures
    Words(String),
    Route(Option<Value>), // another way to a model after the last one failed, or none
}

/// What a tool's result means for the run, in the app's judgment.
#[derive(Clone, Copy, PartialEq)]
pub enum Ends {
    Yes,  // the work is saved and nothing in the answer needs a word of the model's: no further call for a "done"
    No,   // the model goes on, whatever else was done beside it: it failed, or it has something to say
    Free, // neither: a lookup
}

/// A run to its end: what goes in the app's `done`. Stop and the time limit drop it where it stands: the model's connection
/// is given back, and no further call of it goes out.
pub async fn whole(told: Value, id: String, stopped: oneshot::Receiver<()>, heard: UnboundedReceiver<Told>, client: reqwest::Client, say: Say) -> Value {
    let limit = Duration::from_millis((told["seconds"].as_f64().unwrap_or(1200.0) * 1000.0) as u64);
    let mut run = match Run::new(&told, id, heard, client, say) {
        Ok(run) => run,
        Err(failed) => return json!({"status": "error", "error": failed.code}),
    };
    drop(told);
    let (status, text, error) = tokio::select! {
        biased;
        Ok(()) = stopped => ("aborted", String::new(), ""),
        () = sleep(limit) => ("timed_out", String::new(), ""),
        ended = run.go() => match ended {
            Ok(text) => ("ok", text, ""),
            Err(failed) => ("error", String::new(), failed.code),
        },
    };
    run.tokens[0] += run.sent.load(Relaxed); // dropped in the middle of an answer: the provider bills what it read, and won't say how much
    json!({"status": status, "text": text, "error": error, "rounds": run.rounds, "folds": run.folds, "cut": run.cut,
        "tokens_in": run.tokens[0], "tokens_cached": run.tokens[1], "tokens_out": run.tokens[2]})
}

struct Run {
    id: String,
    client: reqwest::Client,
    provider: Box<dyn Provider>,
    window: u64,
    model: String,
    over: bool,   // the provider said that it doesn't fit
    shrunk: Shrunk, // what was done about that since its last answer
    known: Option<u64>, // tokens of the session before this run (counted)
    thought: u64, // about how many of the tokens counted are this run's reasoning, which is not kept
    instructions: String,
    tools: Vec<Tool>,
    effort: Option<String>,
    shape: Option<Value>, // of its answer, for a run that must give one
    search: bool,
    max_output: u64,
    cache_key: String,
    last: String, // said with the last round it may take
    fold: String, // asks for the notes of a session that gets too long
    routes: u32,  // how often it may still go on with another model or token: 0 unless the app says it has them
    cut: bool,    // its last answer ran into the length limit
    stream: bool, // the app shows the words as they come
    writes: Vec<String>, // tools whose arguments are told as the model writes them
    start: Item,  // the message this run began with
    items: Vec<Item>,
    heard: UnboundedReceiver<Told>,
    words: Vec<Item>, // told while it worked, for its next model call
    asking: AtomicUsize, // how many of them are at the end of `items` and not told as read: no answer to that call has begun
    say: Say,
    tries: u64, // of one model call that got no answer
    most: u64,
    rounds: u64,
    folds: u64,
    tokens: [u64; 3], // input, cached, output
    sent: AtomicU64,  // about how many tokens the request holds that is out now, 0 for none
}

#[derive(Clone, Copy, PartialEq)]
enum Shrunk {
    Not,
    Folded,
    Cut,
}

struct Answer {
    items: Vec<Item>,
    end: End,
}

const PICTURE: u64 = 1_500; // tokens, about
const AROUND: u64 = 10; // of an item besides its words

/// Tokens of this, roughly and rather too many: only until the model has counted them itself.
fn estimate(value: &str) -> u64 {
    value.chars().count() as u64 / 3
}

fn size(items: &[Item]) -> u64 {
    items.iter().map(|item| match &item.what {
        What::Message { text, images, .. } => AROUND + estimate(text) + PICTURE * images.len() as u64,
        What::Call { name, arguments, .. } => AROUND + estimate(name) + estimate(arguments),
        What::Result { output, images, .. } => AROUND + estimate(output) + PICTURE * images.len() as u64,
        What::Thought => 0, // sealed: its length says nothing, and the model counts it itself
    }).sum()
}

/// What this model counted of the session when it last answered, with an estimate of only what came since. None: nobody counted,
/// or another model did.
fn counted(told: &Value, model: &str) -> Option<u64> {
    let items = told.as_array()?;
    let at = items.iter().rposition(|item| item["counted"].is_u64())?;
    let since: Vec<Item> = items[at + 1..].iter().filter_map(Item::read).collect();
    (items[at]["by"] == model).then(|| items[at]["counted"].as_u64().unwrap_or_default() + size(&since))
}

fn said(items: &[Item]) -> String {
    let texts: Vec<&str> = items.iter().filter_map(|item| if let What::Message { role: Role::Assistant, text, .. } = &item.what { Some(text.as_str()) } else { None }).collect();
    texts.join("\n").trim().to_string()
}

/// Without the pictures of its tools, said so in their place.
fn unseen(item: &Item) -> Item {
    let mut item = item.clone();
    if let What::Result { output, images, .. } = &mut item.what {
        if !images.is_empty() {
            images.clear();
            output.push_str(crate::model::GONE);
        }
    }
    item
}

/// A tool result by its two ends: how it went is often in the last lines.
fn shortened(item: &Item) -> Item {
    let mut item = item.clone();
    if let What::Result { output, .. } = &mut item.what {
        let whole: Vec<char> = output.chars().collect();
        if whole.len() > 2 * TOOL_KEPT {
            let text = |part: &[char]| part.iter().collect::<String>();
            *output = format!("{}\n[… shortened …]\n{}", text(&whole[..TOOL_KEPT]), text(&whole[whole.len() - TOOL_KEPT..]));
        }
    }
    item
}

/// These steps with their results cut to their two ends, so that together those take about `most` tokens at the most: one step can
/// be larger than the whole context, and it is never folded away. The model reads what is gone, and can ask for a part of it.
fn cut(items: &[Item], most: u64) -> Vec<Item> {
    let results = items.iter().filter(|item| matches!(item.what, What::Result { .. })).count().max(1);
    let each = (most as usize * 3 / results).max(2 * TOOL_KEPT); // characters, as estimate() has them
    items.iter().map(unseen).map(|mut item| {
        if let What::Result { output, .. } = &mut item.what {
            let whole: Vec<char> = output.chars().collect();
            if whole.len() > each {
                let text = |part: &[char]| part.iter().collect::<String>();
                *output = format!("{}\n[… {} characters left out here: this answer is too long to keep whole in this conversation. If you need what is missing, ask for a smaller part of it …]\n{}",
                    text(&whole[..each / 2]), whole.len() - each / 2 * 2, text(&whole[whole.len() - each / 2..]));
            }
        }
        item
    }).collect()
}

const NOTES: &str = "Your notes of the work so far:\n\n"; // machine/engine/gate.py knows them by it

/// The end of the session that stays word for word when the rest is folded: as many whole steps (an answer with its calls
/// and all their results) as fit in `most` tokens, and always the last one.
fn recent(items: &[Item], most: u64) -> &[Item] {
    let begins = |at: usize| {
        !matches!(items[at].what, What::Result { .. }) && (at == 0 || matches!(items[at - 1].what, What::Result { .. } | What::Message { role: Role::User, .. }))
    };
    let (mut from, mut tokens) = (items.len(), 0);
    for at in (0..items.len()).rev() {
        tokens += size(&items[at..=at]);
        if tokens > most && from < items.len() {
            break;
        }
        if begins(at) {
            from = at;
        }
    }
    &items[from..]
}

/// As the app keeps them: without the reasoning.
fn kept(items: &[Item]) -> Vec<Value> {
    items.iter().filter(|item| item.what != What::Thought).map(Item::json).collect()
}

impl Run {
    fn new(told: &Value, id: String, heard: UnboundedReceiver<Told>, client: reqwest::Client, say: Say) -> Result<Run, Failed> {
        let text = |value: &Value| value.as_str().unwrap_or_default().to_string();
        let route = &told["route"];
        let images = told["images"].as_array().into_iter().flatten().map(text).collect();
        let start: Item = What::Message { role: Role::User, text: text(&told["message"]), phase: None, images }.into();
        let mut items: Vec<Item> = told["items"].as_array().into_iter().flatten().filter_map(Item::read).collect();
        items.push(start.clone());
        let tool = |tool: &Value| Tool { name: text(&tool["name"]), description: text(&tool["description"]), parameters: tool["parameters"].clone() };
        Ok(Run {
            id,
            provider: providers::provider(route, client.clone())?,
            client,
            window: route["window"].as_u64().unwrap_or(200_000),
            model: text(&route["model"]),
            known: counted(&told["items"], &text(&route["model"])),
            thought: 0,
            over: false,
            shrunk: Shrunk::Not,
            instructions: text(&told["instructions"]),
            tools: told["tools"].as_array().into_iter().flatten().map(tool).collect(),
            effort: route["effort"].as_str().map(str::to_string),
            shape: told.get("shape").filter(|shape| shape.is_object()).cloned(),
            search: told["search"] == true && told["tools"].as_array().is_none_or(Vec::is_empty), // never with tools that see the owner's data
            max_output: told["max_output"].as_u64().unwrap_or(16_000),
            cache_key: text(&told["cache_key"]),
            last: text(&told["last"]),
            fold: text(&told["fold"]),
            routes: if told["routes"] == true { ROUTES } else { 0 },
            cut: false,
            stream: told["stream"] == true,
            writes: told["writes"].as_array().into_iter().flatten().map(text).collect(),
            start,
            items,
            heard,
            words: vec![],
            say,
            tries: told["tries"].as_u64().unwrap_or(3),
            most: told["rounds"].as_u64().unwrap_or(24),
            rounds: 0,
            folds: 0,
            tokens: [0; 3],
            sent: AtomicU64::new(0),
            asking: AtomicUsize::new(0),
        })
    }

    async fn go(&mut self) -> Result<String, Failed> {
        self.keep("items", std::slice::from_ref(&self.start));
        let whole = |run: &Run| size(&run.items) + estimate(&run.instructions);
        let mut full = self.known.map_or_else(|| whole(self), |known| known + size(std::slice::from_ref(&self.start)));
        loop {
            full += size(&self.words);
            if full as f64 > FULL * self.window as f64 {
                self.fold(if self.over { whole(self) } else { full }).await?;
                self.over = false;
            }
            self.take_words();
            let last = self.rounds >= self.most;
            let note = last.then(|| Item::message(Role::Host, &self.last));
            let answer = match self.answered(note, true).await {
                Err(Failed { code: "context_overflow", .. }) if self.shrunk == Shrunk::Not => {
                    self.give_back();
                    (full, self.over) = (u64::MAX / 2, true); // the model counts differently than we did: folded for that
                    continue;
                }
                Err(Failed { code: "context_overflow", .. }) if self.shrunk == Shrunk::Folded => {
                    self.give_back();
                    let before = whole(self);
                    self.items = cut(&self.items, self.window / 16); // what a fold keeps whole was still too long
                    self.shrunk = Shrunk::Cut;
                    self.folded(before, Instant::now());
                    full = 0;
                    continue;
                }
                other => other?,
            };
            self.shrunk = Shrunk::Not;
            self.rounds += 1;
            self.cut = answer.end.why == Why::Cut;
            full = self.count(&answer);
            let mut items = answer.items;
            if answer.end.why != Why::Done {
                items.retain(|item| !matches!(item.what, What::Call { .. })); // cut off in the middle: nothing of it is done
            }
            if answer.end.why == Why::Declined {
                return Err("refused".into());
            }
            let calls: Vec<Item> = items.iter().filter(|item| matches!(item.what, What::Call { .. })).cloned().collect();
            let (text, mut ends) = (said(&items), false);
            self.answer(items, full);
            if !calls.is_empty() {
                let (results, over) = self.called(&calls).await?;
                full += size(&results);
                self.add(results);
                ends = over;
            }
            while let Ok(told) = self.heard.try_recv() {
                self.hear(told);
            }
            if last || ((calls.is_empty() || ends) && self.words.is_empty()) {
                return Ok(text);
            }
        }
    }

    fn hear(&mut self, told: Told) {
        if let Told::Words(words) = told {
            self.words.push(Item::message(Role::User, &words));
        }
    }

    /// What it was told meanwhile goes in its next call. The app hears that it is read once an answer to that begins (`read`):
    /// a call that fails for good leaves it unread, and it is the next run's.
    fn take_words(&mut self) {
        self.asking.store(self.words.len(), Relaxed);
        self.items.append(&mut self.words);
    }

    fn give_back(&mut self) {
        let mut words = self.items.split_off(self.items.len() - self.asking.swap(0, Relaxed));
        words.append(&mut self.words);
        self.words = words;
    }

    /// Once, however often it was asked.
    fn read(&self) {
        let words = self.asking.swap(0, Relaxed);
        if words > 0 {
            self.keep("items", &self.items[self.items.len() - words..]);
        }
    }

    /// These tool calls: the app's to decide on and do, which of them at the same time too. Without its answers nothing has
    /// been allowed, and the run is over.
    async fn called(&mut self, calls: &[Item]) -> Result<(Vec<Item>, bool), Failed> {
        let (mut waits, mut ends) = (vec![], vec![]);
        for call in calls {
            if let What::Call { id, name, arguments } = &call.what {
                self.tell("call", json!({"call": id, "name": name, "arguments": arguments}));
                waits.push((id.clone(), None));
            }
        }
        while waits.iter().any(|(_, output)| output.is_none()) {
            match timeout(SILENT, self.heard.recv()).await {
                Ok(Some(Told::Result(id, output, images, end))) => {
                    if let Some(wait) = waits.iter_mut().find(|(call, output)| *call == id && output.is_none()) {
                        wait.1 = Some((output, images));
                        ends.push(end);
                    }
                }
                Ok(Some(told)) => self.hear(told),
                _ => return Err("app_silent".into()),
            }
        }
        let results = waits
            .into_iter()
            .map(|(call, answer)| {
                let (output, images) = answer.unwrap_or_default();
                What::Result { call, output, images }.into()
            })
            .collect();
        Ok((results, ends.contains(&Ends::Yes) && !ends.contains(&Ends::No)))
    }

    /// An answer, from another model or with a fresh token when the app has one for this failure.
    async fn answered(&mut self, note: Option<Item>, may_call: bool) -> Result<Answer, Failed> {
        loop {
            let failed = match self.asked(note.clone(), may_call).await {
                Err(failed) if self.routes > 0 && ELSEWHERE.contains(&failed.code) => failed,
                other => return other,
            };
            self.routes -= 1;
            self.tell("route", json!({"error": failed.code, "wait": failed.wait, "began": failed.began}));
            let route = loop {
                match timeout(SILENT, self.heard.recv()).await {
                    Ok(Some(Told::Route(route))) => break route,
                    Ok(Some(told)) => self.hear(told),
                    _ => return Err(failed),
                }
            };
            let Some(route) = route else { return Err(failed) };
            self.provider = providers::provider(&route, self.client.clone())?;
            self.window = route["window"].as_u64().unwrap_or(200_000);
            self.model = route["model"].as_str().unwrap_or_default().to_string();
            self.effort = route["effort"].as_str().map(str::to_string);
        }
    }

    /// One answer of the model's, asked again when that can help: nothing it said has been acted on before it is whole.
    async fn asked(&self, note: Option<Item>, may_call: bool) -> Result<Answer, Failed> {
        let items = if note.is_some() || !may_call { [if may_call { self.items.clone() } else { self.items.iter().filter(|item| item.what != What::Thought).map(shortened).collect() }, note.into_iter().collect()].concat() } else { vec![] };
        let mut tried = 0;
        loop {
            tried += 1;
            let (began, mut answered) = (Instant::now(), vec![]);
            let request = Request {
                instructions: &self.instructions,
                items: if items.is_empty() { &self.items } else { &items },
                tools: &self.tools,
                may_call,
                effort: self.effort.as_deref(),
                shape: self.shape.as_ref().filter(|_| may_call),
                search: self.search && may_call,
                max_output: self.max_output,
                cache_key: &self.cache_key,
            };
            let (mut writes, mut wrote) = (false, false);
            let mut hear = |event| {
                self.read();
                match event {
                    Event::Item(item) => answered.push(item),
                    Event::Text(text) if self.stream && may_call => self.tell("text", json!({"text": text})),
                    Event::Call(name) => {
                        writes = may_call && self.writes.contains(&name);
                        if writes {
                            self.tell("writing", json!({"new": true})); // the next pieces are a call of its own
                            wrote = true;
                        }
                    }
                    Event::Arguments(text) if writes => self.tell("writing", json!({"text": text})),
                    Event::Began | Event::Text(_) | Event::Arguments(_) => {}
                }
            };
            self.sent.store(size(request.items) + estimate(&self.instructions), Relaxed);
            let asked = self.provider.ask(request, &mut hear).await;
            self.sent.store(0, Relaxed);
            let failed = match asked {
                Ok(end) => {
                    self.read(); // an answer without a word in it
                    self.tell("asked", json!({"tried": tried, "first_ms": end.first.as_millis() as u64, "whole_ms": end.whole.as_millis() as u64,
                        "usage": end.usage.map(|u| json!({"input": u.input, "cached": u.cached, "written": u.written, "output": u.output}))}));
                    return Ok(Answer { items: answered, end });
                }
                Err(failed) => failed,
            };
            self.tell("asked", json!({"tried": tried, "whole_ms": began.elapsed().as_millis() as u64, "error": failed.code, "began": failed.began}));
            let wait = failed.wait.unwrap_or(1 << tried);
            if !matches!(failed.code, "rate_limited" | "provider_error" | "connection_error") || tried >= self.tries || wait > PATIENCE {
                return Err(failed);
            }
            if wrote {
                self.tell("writing", json!({"new": true})); // nothing came of what it wrote
            }
            if self.stream && may_call {
                self.tell("text", json!({"again": true})); // what was shown of this answer goes: it comes anew
            }
            sleep(Duration::from_secs(wait)).await;
        }
    }

    /// The session goes on with this run's start as it was, the model's own notes of everything else, what it was told while it worked
    /// word for word, and its last steps whole but for the thoughts in them. Nowhere else does a call change what an earlier one sent.
    async fn fold(&mut self, before: u64) -> Result<(), Failed> {
        let began = Instant::now();
        if self.fold.is_empty() {
            return Err("context_overflow".into()); // a run of one answer: nothing to go on with
        }
        let answer = self.answered(Some(Item::message(Role::User, &self.fold)), false).await?;
        self.count(&answer);
        let notes = said(&answer.items);
        if notes.is_empty() || answer.end.why != Why::Done {
            return Err("context_overflow".into()); // no notes, or half of them: going on would lose the rest unseen
        }
        self.folds += 1;
        let after = self.items.iter().rposition(|item| *item == self.start).map_or(0, |at| at + 1); // the start stands first anyway
        let mut steps: Vec<Item> = recent(&self.items[after..], RECENT.min(self.window / 8)).iter().map(unseen).collect();
        let told: Vec<Item> = self.items[after..self.items.len() - steps.len()].iter().filter(|item| {
            matches!(&item.what, What::Message { role: Role::User, text, .. } if !text.starts_with(NOTES))
        }).cloned().collect();
        if size(&steps) > self.window / 2 {
            steps = cut(&steps, self.window / 4); // one step larger than what there is room for
        }
        self.items = vec![self.start.clone(), Item::message(Role::User, &format!("{NOTES}{notes}"))];
        self.items.extend(told);
        self.items.extend(steps.into_iter().filter(|item| item.what != What::Thought)); // Claude refuses one whose session before it changed
        self.shrunk = Shrunk::Folded;
        self.folded(before, began);
        Ok(())
    }

    /// The app keeps the session as it is now.
    fn folded(&mut self, before: u64, began: Instant) {
        self.thought = 0;
        self.tell("fold", json!({"items": kept(&self.items), "ms": began.elapsed().as_millis() as u64, "before": before, "after": size(&self.items) + estimate(&self.instructions)}));
    }

    /// Adds what an answer used; returns how full the context was with it. Our own estimate when the provider didn't say.
    fn count(&mut self, answer: &Answer) -> u64 {
        let used = answer.end.usage.unwrap_or_else(|| Usage { input: size(&self.items) + estimate(&self.instructions), output: size(&answer.items), ..Usage::default() });
        self.tokens[0] += used.input;
        self.tokens[1] += used.cached;
        self.tokens[2] += used.output;
        self.thought += used.output.saturating_sub(size(&answer.items));
        used.input + used.output
    }

    /// An answer, kept with what the model counted of the session up to there: the next run in it goes by that.
    fn answer(&mut self, items: Vec<Item>, full: u64) {
        let mut said = kept(&items);
        if let Some(last) = said.last_mut() {
            last["counted"] = json!(full.saturating_sub(self.thought));
            last["by"] = json!(self.model);
        }
        self.tell("items", json!({"items": said}));
        self.items.extend(items);
    }

    fn add(&mut self, items: Vec<Item>) {
        self.keep("items", &items);
        self.items.extend(items);
    }

    /// Told to the app before anything is done with it, so its record is never behind. Reasoning stays here.
    fn keep(&self, kind: &str, items: &[Item]) {
        self.tell(kind, json!({"items": kept(items)}));
    }

    fn tell(&self, kind: &str, mut line: Value) {
        line["type"] = json!(kind);
        line["run"] = json!(self.id);
        let _ = self.say.send(line);
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::model::Own;

    #[test]
    fn sealed_reasoning_and_escapes_weigh_nothing() {
        let blob = Item { what: What::Thought, own: Some(Own { of: "x".into(), data: json!({"encrypted_content": "x".repeat(900_000)}) }) };
        assert_eq!(size(&[blob]), 0);
        let quotes: Item = What::Result { call: "c1".into(), output: "\"\n".repeat(300), images: vec![] }.into();
        assert_eq!(size(&[quotes]), AROUND + 200);
    }

    #[test]
    fn a_step_larger_than_the_context_is_cut_and_says_so() {
        let result = |call: &str, output: String| -> Item { What::Result { call: call.into(), output, images: vec![] }.into() };
        let items = [result("c1", format!("begin{}end", "é".repeat(300_000))), result("c2", "short".into())];
        let kept = cut(&items, 10_000);
        assert!(size(&kept) < 10_000);
        assert_eq!(kept[1], items[1]);
        let What::Result { output, .. } = &kept[0].what else { panic!() };
        assert!(output.starts_with("begin") && output.ends_with("end") && output.contains("characters left out here"));
    }

    #[test]
    fn what_this_model_counted_goes_before_an_estimate() {
        let old = json!({"type": "message", "role": "user", "text": "x".repeat(900_000)});
        let mut answer = json!({"type": "message", "role": "assistant", "text": "Yes."});
        assert_eq!(counted(&json!([old, answer]), "sol"), None);
        (answer["counted"], answer["by"]) = (json!(105_000), json!("sol"));
        let since = json!({"type": "result", "call": "c1", "output": "x".repeat(300)});
        assert_eq!(counted(&json!([old, answer, since]), "sol"), Some(105_000 + AROUND + 100));
        assert_eq!(counted(&json!([old, answer, since]), "terra"), None);
        assert_eq!(counted(&json!([]), "sol"), None);
    }
}
