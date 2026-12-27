//! Ollama's own API, for a model on the owner's computer. Not its OpenAI one: only here can we say how much context it needs.
//! Its default is small, and what doesn't fit it drops without a word.
use super::stream::{Format, Over, Reader};
use super::{failed, fresh, number, object, picture, Route};
use crate::model::{Event, Failed, Hear, Item, Own, Request, Role, Usage, What, Why};
use serde_json::{json, Value};
use std::time::Duration;

const LOADS: Duration = Duration::from_secs(300); // without a byte: a large model is read from disk first, then reads the prompt

pub struct Ollama {
    pub route: Route,
}

impl Format for Ollama {
    fn url(&self) -> String {
        format!("{}/api/chat", self.route.base_url.trim_end_matches("/v1").trim_end_matches("/api"))
    }

    fn headers(&self, _: &Request) -> Vec<(&str, String)> {
        self.route.bearer()
    }

    fn patience(&self, _: &Request) -> (Duration, Duration) {
        (LOADS, LOADS)
    }

    fn body(&self, request: &Request) -> Value {
        let mut messages = vec![];
        if !request.instructions.is_empty() {
            messages.push(json!({"role": "system", "content": request.instructions}));
        }
        let mut called = std::collections::HashMap::new();
        for item in request.items {
            let mut answers = |key: &str, value: Value| {
                if !messages.last().is_some_and(|last| last["role"] == "assistant") {
                    messages.push(json!({"role": "assistant", "content": ""}));
                }
                let Some(last) = messages.last_mut() else { return };
                match &mut last[key] {
                    Value::Array(all) => all.push(value),
                    Value::String(all) if !all.is_empty() => {
                        all.push('\n');
                        all.push_str(value.as_str().unwrap_or_default());
                    }
                    empty => *empty = if key == "tool_calls" { json!([value]) } else { value },
                }
            };
            match &item.what {
                What::Message { role: Role::Assistant, text, .. } => answers("content", json!(text)),
                What::Thought => {
                    if let Some(own) = item.own(&self.route.of) {
                        answers("thinking", own.clone());
                    }
                }
                What::Call { id, name, arguments } => {
                    called.insert(id, name);
                    answers("tool_calls", json!({"id": id, "function": {"name": name, "arguments": object(arguments)}}));
                }
                What::Result { call, output, images } => messages.push(json!({"role": "tool", "tool_name": called.get(call), "tool_call_id": call, "content": super::given(output, images, false).0})),
                What::Message { role, text, images, .. } => {
                    let (text, images) = super::given(text, images, self.route.pictures);
                    let mut message = json!({"role": if *role == Role::Host { "system" } else { "user" }, "content": text});
                    if !images.is_empty() {
                        message["images"] = images.iter().filter_map(|image| Some(json!(picture(image)?.1))).collect();
                    }
                    messages.push(message);
                }
            }
        }
        // truncate and shift: too long is an error, for us to fold the session, not something to cut from it unseen
        let mut body = json!({"model": self.route.model, "messages": messages, "stream": true, "truncate": false, "shift": false,
            "options": {"num_ctx": self.route.window, "num_predict": request.max_output}});
        if request.may_call && !request.tools.is_empty() {
            body["tools"] = request.tools.iter().map(|t| json!({"type": "function", "function": {"name": t.name, "description": t.description, "parameters": t.parameters}})).collect();
        }
        if let Some(effort) = request.effort {
            body["think"] = match effort {
                "none" => json!(false),
                "minimal" => json!("low"),
                "xhigh" | "max" => json!("high"),
                effort => json!(effort),
            };
        }
        if let Some(shape) = request.shape {
            body["format"] = shape.clone();
        }
        body
    }

    fn reader(&self, _: &Request) -> Box<dyn Reader + Send> {
        Box::new(Answer { of: self.route.of.clone(), text: String::new(), thought: String::new(), calls: vec![] })
    }
}

struct Answer {
    of: String,
    text: String,
    thought: String,
    calls: Vec<Item>,
}

impl Reader for Answer {
    fn event(&mut self, mut event: Value, hear: Hear) -> Result<Option<Over>, Failed> {
        if !event["error"].is_null() {
            return Err(failed(&event["error"]));
        }
        let mut message = event["message"].take();
        hear(Event::Began);
        self.thought.push_str(message["thinking"].as_str().unwrap_or_default());
        if let Some(text) = message["content"].as_str().filter(|text| !text.is_empty()) {
            self.text.push_str(text);
            hear(Event::Text(text.to_string()));
        }
        for call in message["tool_calls"].as_array_mut().into_iter().flatten() {
            let id = call["id"].as_str().filter(|id| !id.is_empty()).map_or_else(|| fresh(self.calls.len()), str::to_string);
            let name = call["function"]["name"].as_str().unwrap_or_default().to_string();
            self.calls.push(What::Call { id, name, arguments: call["function"]["arguments"].take().to_string() }.into());
        }
        if event["done"] != true {
            return Ok(None);
        }
        if !self.thought.is_empty() {
            hear(Event::Item(Item { what: What::Thought, own: Some(Own { of: self.of.clone(), data: json!(std::mem::take(&mut self.thought)) }) }));
        }
        if !self.text.is_empty() {
            hear(Event::Item(Item::message(Role::Assistant, &self.text)));
        }
        self.calls.drain(..).for_each(|call| hear(Event::Item(call)));
        let why = if event["done_reason"] == "length" { Why::Cut } else { Why::Done };
        let usage = event["prompt_eval_count"].is_u64().then(|| Usage { input: number(&event["prompt_eval_count"]), cached: number(&event["prompt_eval_cached_count"]), written: 0, output: number(&event["eval_count"]) });
        Ok(Some((why, usage)))
    }
}
