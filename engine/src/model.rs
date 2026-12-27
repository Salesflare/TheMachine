//! What the loop and a provider say to each other, in our own shapes: a provider's format stays inside its file in
//! providers/. A kept conversation is made of these items, so it can go on with another provider or model.
use serde_json::{json, Value};
use std::future::Future;
use std::pin::Pin;
use std::time::Duration;

#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Role {
    User,
    Assistant,
    Host, // The Machine's own word in between, above the owner's
}

#[derive(Clone, Debug, PartialEq)]
pub enum What {
    /// phase: a provider's word for what a message is (commentary, final_answer). images: `data:image/png;base64,...`
    Message { role: Role, text: String, phase: Option<String>, images: Vec<String> },
    Call { id: String, name: String, arguments: String }, // the arguments as the model wrote them: JSON, or meant to be
    Result { call: String, output: String, images: Vec<String> }, // images as in Message, where the provider takes them here
    Thought, // reasoning, whole in `own`: given back within the run, never kept
}

/// One thing in a conversation. `own` is what its provider wants back with it and nobody else reads (encrypted reasoning, a
/// signature), with in `of` whose it is: another provider or model leaves it out.
#[derive(Clone, Debug, PartialEq)]
pub struct Item {
    pub what: What,
    pub own: Option<Own>,
}

#[derive(Clone, Debug, PartialEq)]
pub struct Own {
    pub of: String,
    pub data: Value,
}

impl From<What> for Item {
    fn from(what: What) -> Item {
        Item { what, own: None }
    }
}

impl Item {
    pub fn message(role: Role, text: &str) -> Item {
        What::Message { role, text: text.to_string(), phase: None, images: vec![] }.into()
    }

    /// What this provider and model gave with it, if it was theirs.
    pub fn own(&self, of: &str) -> Option<&Value> {
        self.own.as_ref().filter(|own| own.of == of).map(|own| &own.data)
    }

    /// As the app keeps it (machine/store/runtime_items.py). Without `own`: the record's scrubber may change a character
    /// of it, and its provider then refuses the whole session. Of pictures only how many there were.
    pub fn json(&self) -> Value {
        match &self.what {
            What::Message { role, text, phase, images } => {
                let mut value = json!({"type": "message", "role": match role { Role::User => "user", Role::Assistant => "assistant", Role::Host => "host" }, "text": text});
                if let Some(phase) = phase {
                    value["phase"] = json!(phase);
                }
                if !images.is_empty() {
                    value["images"] = json!(images.len());
                }
                value
            }
            What::Call { id, name, arguments } => json!({"type": "call", "id": id, "name": name, "arguments": arguments}),
            What::Result { call, output, images } => {
                let mut value = json!({"type": "result", "call": call, "output": output});
                if !images.is_empty() {
                    value["images"] = json!(images.len());
                }
                value
            }
            What::Thought => json!({"type": "thought"}),
        }
    }

    /// Back from the app. None: not an item this version knows.
    pub fn read(value: &Value) -> Option<Item> {
        let text = |key: &str| value[key].as_str().map(str::to_string);
        let gone = if value["images"].is_u64() { GONE } else { "" };
        let what = match value["type"].as_str()? {
            "message" => {
                let role = match value["role"].as_str()? {
                    "user" => Role::User,
                    "assistant" => Role::Assistant,
                    "host" => Role::Host,
                    _ => return None,
                };
                What::Message { role, text: text("text")? + gone, phase: text("phase"), images: vec![] }
            }
            "call" => What::Call { id: text("id")?, name: text("name")?, arguments: text("arguments")? },
            "result" => {
                What::Result { call: text("call")?, output: text("output")? + gone, images: vec![] }
            }
            _ => return None,
        };
        Some(what.into())
    }
}

/// What is said in the place of a picture that isn't kept.
pub const GONE: &str = "\n[The picture is no longer here. Ask for it again if you need it.]";

#[derive(Clone)]
pub struct Tool {
    pub name: String,
    pub description: String,
    pub parameters: Value, // JSON Schema
}

/// One model call. The instructions and tools are the same in every call of a run and of a day, the items only grow: a
/// provider sends them in that order and marks them so that its prompt cache holds.
pub struct Request<'a> {
    pub instructions: &'a str,
    pub items: &'a [Item],
    pub tools: &'a [Tool],
    pub may_call: bool, // false: words only, the tools stay in for the cache and for providers that want them with old calls
    pub effort: Option<&'a str>, // "none", "low", "medium", "high" ...; None: the provider's own default
    pub shape: Option<&'a Value>, // JSON Schema of the answer, closed (additionalProperties false, all required), where the provider can hold it to that
    pub search: bool, // the provider may look on the web itself while it answers; only where machine/engine/route.py says it can (searches)
    pub max_output: u64,
    pub cache_key: &'a str,
}

impl Failed {
    pub fn begun(code: &'static str) -> Failed {
        Failed { began: true, ..code.into() }
    }
}

/// What comes in while the model answers. Nothing is done with an answer before its `End`.
pub enum Event {
    Began,        // it answers: from here on the model has read what it was asked. Each other one says so too
    Text(String), // the next piece of what it writes, to show; the whole comes as an Item too
    Call(String), // it begins a call of this tool, and Arguments are the next piece of what it writes there; the whole comes as an Item too
    Arguments(String),
    Item(Item),   // complete: a message, a tool call or a thought, in order
}

#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Why {
    Done,
    Cut,      // it ran into its length limit
    Declined, // the model or its provider won't answer this
}

/// A whole answer came.
pub struct End {
    pub why: Why,
    pub usage: Option<Usage>, // None: the provider didn't say
    pub first: Duration, // from sending to the first byte back
    pub whole: Duration,
}

/// Tokens. `input` is all of it, the cached part too.
#[derive(Clone, Copy, Default, Debug, PartialEq)]
pub struct Usage {
    pub input: u64,
    pub cached: u64,
    pub written: u64, // to the cache, where a provider bills that
    pub output: u64,
}

/// Why something ended without its result: a code, never the provider's words, and how long it asked to wait.
/// Tried again by the loop: rate_limited, provider_error, connection_error. Folded for: context_overflow. The end: anything
/// else (auth_failed, usage_limited, not_eligible, no_model, refused ...).
#[derive(Debug)]
pub struct Failed {
    pub code: &'static str,
    pub wait: Option<u64>,
    pub began: bool, // the answer had begun: it may have been paid for
}

impl From<&'static str> for Failed {
    fn from(code: &'static str) -> Failed {
        Failed { code, wait: None, began: false }
    }
}

pub type Hear<'a> = &'a mut (dyn FnMut(Event) + Send);
pub type Asked<'a> = Pin<Box<dyn Future<Output = Result<End, Failed>> + Send + 'a>>;

/// A way to a model: one call, streamed. It never tries again by itself, keeps nothing between calls and logs nothing.
/// Dropped in the middle of a call, it closes the connection.
pub trait Provider: Send + Sync {
    fn ask<'a>(&'a self, request: Request<'a>, hear: Hear<'a>) -> Asked<'a>;
}
