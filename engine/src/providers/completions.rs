//! Chat Completions, as Gemini, Mistral, OpenRouter and most others speak it. Each has its own word for the same few things,
//! mostly for the thoughts it wants back: all of those are here.
use super::stream::{Format, Over, Reader, FIRST, THINKS};
use super::{failed, fresh, has, number, Route};
use crate::model::{Event, Failed, Hear, Item, Own, Request, Role, Usage, What, Why};
use serde_json::{json, Value};
use std::time::Duration;

#[derive(Clone, Copy, Default, PartialEq)]
pub enum At {
    Gemini,
    Mistral,
    OpenRouter,
    #[default]
    Other,
}

pub struct Completions {
    pub route: Route,
    pub at: At,
}

impl Format for Completions {
    fn url(&self) -> String {
        format!("{}/chat/completions", self.route.base_url)
    }

    fn headers(&self, _: &Request) -> Vec<(&str, String)> {
        self.route.bearer()
    }

    fn patience(&self, _: &Request) -> (Duration, Duration) {
        (THINKS.max(FIRST), THINKS) // many say nothing until the first word is there
    }

    fn body(&self, request: &Request) -> Value {
        let mut messages = vec![];
        if !request.instructions.is_empty() {
            messages.push(json!({"role": "system", "content": request.instructions}));
        }
        self.messages(request.items, &mut messages);
        let mut body = json!({"model": self.route.model, "messages": messages, "stream": true});
        body[if self.at == At::Other && self.openais() { "max_completion_tokens" } else { "max_tokens" }] = json!(request.max_output);
        let mut tools: Vec<Value> = request.tools.iter().map(|t| json!({"type": "function", "function": {"name": t.name, "description": t.description, "parameters": t.parameters}})).collect();
        if request.search && self.at == At::OpenRouter {
            tools.push(json!({"type": "openrouter:web_search"}));
        }
        if !tools.is_empty() {
            body["tools"] = json!(tools);
            if !request.may_call {
                body["tool_choice"] = json!("none");
            }
        }
        if let Some(shape) = request.shape {
            body["response_format"] = json!({"type": "json_schema", "json_schema": {"name": "answer", "strict": true, "schema": shape}});
        }
        if self.at != At::Mistral {
            body["stream_options"] = json!({"include_usage": true}); // Mistral always says it, and doesn't know this
        }
        // GPT-6 refuses tools here with any thinking, its own default too: with those it belongs on the Responses API
        let bare = self.at == At::Other && !request.tools.is_empty() && super::responses::version(&self.route.model) >= Some((6, 0));
        match (self.at, request.effort) {
            _ if bare => body["reasoning_effort"] = json!("none"),
            (_, None) => {}
            (At::OpenRouter, Some("none")) => body["reasoning"] = json!({"enabled": false}),
            (At::OpenRouter, Some(effort)) => body["reasoning"] = json!({"effort": effort}),
            (At::Gemini, Some("none")) if self.route.model.contains("gemini-2.5-flash") => body["reasoning_effort"] = json!("none"),
            (At::Gemini, Some("none" | "minimal")) if self.route.model.contains("flash-lite") => body["reasoning_effort"] = json!("minimal"),
            (At::Gemini, Some("none" | "minimal")) => body["reasoning_effort"] = json!("low"), // the least that all newer ones take
            (_, Some("none")) => {}
            (At::Gemini | At::Mistral, Some("xhigh" | "max")) => body["reasoning_effort"] = json!("high"),
            (At::Mistral, Some("minimal")) => body["reasoning_effort"] = json!("low"),
            (_, Some(effort)) => body["reasoning_effort"] = json!(effort),
        }
        if !request.cache_key.is_empty() {
            match self.at {
                At::Mistral => body["prompt_cache_key"] = json!(request.cache_key),
                At::OpenRouter => body["session_id"] = json!(request.cache_key), // the same provider behind it every time: that one has the cache
                At::Gemini | At::Other => {}
            }
        }
        if self.at == At::OpenRouter && self.route.model.starts_with("anthropic/") {
            body["cache_control"] = json!({"type": "ephemeral"}); // Claude caches only what is marked
        }
        body
    }

    fn reader(&self, _: &Request) -> Box<dyn Reader + Send> {
        Box::new(Answer { of: self.route.of.clone(), at: self.at, begins: true, ..Answer::default() })
    }
}

impl Completions {
    /// One of OpenAI's own models, at OpenAI, Azure or a company's own gateway: they refuse `max_tokens`, which all others know.
    fn openais(&self) -> bool {
        let model = self.route.model.rsplit('/').next().unwrap_or_default();
        model.starts_with("gpt-") && !model.starts_with("gpt-oss") || ["o1", "o3", "o4"].iter().any(|name| model.starts_with(name)) || has(&self.route.base_url, &["api.openai.com", ".openai.azure.com"])
    }

    /// Mistral: "Tool call id must be a-z, A-Z, 0-9, with a length of 9" (mistral-common, validator.py) for models before 2025.
    fn id(&self, id: &str) -> String {
        if self.at == At::Mistral { super::nine(id) } else { super::id(id) }
    }

    fn messages(&self, items: &[Item], messages: &mut Vec<Value>) {
        for item in items {
            match &item.what {
                What::Result { call, output, images } => messages.push(json!({"role": "tool", "tool_call_id": self.id(call), "content": super::given(output, images, false).0})),
                What::Message { role: Role::User | Role::Host, text, images, .. } => {
                    let (text, images) = super::given(text, images, self.route.pictures);
                    let content = if images.is_empty() {
                        json!(text)
                    } else {
                        [json!({"type": "text", "text": text})].into_iter().chain(images.iter().map(|image| json!({"type": "image_url", "image_url": {"url": image}}))).collect()
                    };
                    messages.push(json!({"role": "user", "content": content}));
                }
                _ => {
                    // All it said, thought and called in one go is one message
                    if !messages.last().is_some_and(|last| last["role"] == "assistant") {
                        messages.push(json!({"role": "assistant", "content": ""}));
                    }
                    if let Some(message) = messages.last_mut() {
                        self.said(item, message);
                    }
                }
            }
        }
        messages.retain(|message| message["role"] != "assistant" || message["content"] != "" || message.get("tool_calls").is_some());
    }

    fn said(&self, item: &Item, message: &mut Value) {
        match &item.what {
            What::Message { text, .. } => match &mut message["content"] {
                Value::Array(parts) => parts.push(json!({"type": "text", "text": text})),
                Value::String(all) if !all.is_empty() => {
                    all.push('\n');
                    all.push_str(text);
                }
                empty => *empty = json!(text),
            },
            What::Call { id, name, arguments } => {
                let mut call = json!({"id": self.id(id), "type": "function", "function": {"name": name, "arguments": arguments}});
                let first = message.get("tool_calls").is_none();
                if let Some(own) = item.own(&self.route.of) {
                    call["extra_content"] = own.clone();
                } else if self.at == At::Gemini && first {
                    // Gemini refuses a call without its signature; for one another model made, this is its documented way out
                    call["extra_content"] = json!({"google": {"thought_signature": "skip_thought_signature_validator"}});
                }
                if first {
                    message["tool_calls"] = json!([]);
                }
                if let Some(calls) = message["tool_calls"].as_array_mut() {
                    calls.push(call);
                }
            }
            _ => match item.own(&self.route.of) {
                Some(chunks @ Value::Array(_)) => message["content"] = chunks.clone(), // Mistral's thoughts are part of what it says
                Some(Value::Object(own)) => own.iter().for_each(|(name, value)| message[name] = value.clone()),
                _ => {}
            },
        }
    }
}

#[derive(Default)]
struct Call {
    index: Option<u64>,
    id: String,
    name: String,
    arguments: String,
    own: Option<Value>,
}

#[derive(Default)]
struct Answer {
    of: String,
    at: At,
    text: String,
    begins: bool,   // nothing of its text was shown yet: it may open with <think>
    thinks: bool,   // between <think> and </think>
    held: String,   // text that may be part of such a mark
    after: bool,    // past </think>: the empty lines there are not its answer's
    thought: String,
    named: &'static str, // the field its thoughts came in
    details: Vec<Value>, // OpenRouter's thoughts, in pieces
    signature: Value,    // of Mistral's thoughts
    calls: Vec<Call>,
    why: Option<Why>,
    usage: Option<Usage>,
}

impl Answer {
    fn show(&mut self, text: &str, hear: Hear) {
        if !text.is_empty() {
            self.text.push_str(text);
            hear(Event::Text(text.to_string()));
        }
    }

    /// Text as it comes. A model on someone's own server may write its thoughts into it, first, between <think> and </think>.
    fn hear(&mut self, text: &str, hear: Hear) {
        const OPEN: &str = "<think>";
        const SHUT: &str = "</think>";
        if !self.begins && !self.thinks {
            let text = if self.after { text.trim_start() } else { text };
            self.after &= text.is_empty();
            return self.show(text, hear);
        }
        self.held.push_str(text);
        if self.begins {
            let start = self.held.trim_start();
            if OPEN.starts_with(start) {
                return; // not enough yet to tell
            }
            self.begins = false;
            match start.strip_prefix(OPEN) {
                Some(rest) => (self.thinks, self.held) = (true, rest.to_string()),
                None => {
                    let held = std::mem::take(&mut self.held);
                    return self.show(&held, hear);
                }
            }
        }
        if let Some(at) = self.held.find(SHUT) {
            let held = std::mem::take(&mut self.held);
            (self.thinks, self.after) = (false, true);
            self.hear(&held[at + SHUT.len()..], hear);
        } else {
            let mut keep = self.held.len().saturating_sub(SHUT.len());
            while !self.held.is_char_boundary(keep) {
                keep -= 1;
            }
            self.held.drain(..keep); // this kind of thought is never wanted back
        }
    }

    fn call(&mut self, delta: &mut Value, hear: Hear) {
        let index = delta["index"].as_u64();
        let id = delta["id"].as_str().unwrap_or_default();
        let last = self.calls.iter().rposition(|call| if index.is_some() { call.index == index } else { id.is_empty() || call.id == id });
        // Some number every call 0: another id is another call
        let at = last.filter(|&at| id.is_empty() || self.calls[at].id.is_empty() || self.calls[at].id == id).unwrap_or_else(|| {
            self.calls.push(Call { index, ..Call::default() });
            self.calls.len() - 1
        });
        let call = &mut self.calls[at];
        if call.id.is_empty() {
            call.id = id.to_string();
        }
        let own = delta["extra_content"].take();
        if !own.is_null() {
            call.own = Some(own);
        }
        let function = &delta["function"];
        if call.name.is_empty() {
            call.name = function["name"].as_str().unwrap_or_default().to_string();
            if !call.name.is_empty() {
                hear(Event::Call(call.name.clone()));
            }
        }
        match &function["arguments"] {
            Value::String(more) => {
                call.arguments.push_str(more);
                hear(Event::Arguments(more.clone()));
            }
            whole @ Value::Object(_) => call.arguments = whole.to_string(),
            _ => {}
        }
    }

    /// OpenRouter's pieces of thought: those of the same one put together, in order, and nothing else about them changed.
    fn detail(&mut self, piece: Value) {
        if let Some(last) = self.details.last_mut() {
            let field = match piece["type"].as_str() {
                Some("reasoning.text") => "text",
                Some("reasoning.summary") => "summary",
                _ => "",
            };
            if !field.is_empty() && last["type"] == piece["type"] && last["index"] == piece["index"] {
                if let (Some(last), Value::Object(piece)) = (last.as_object_mut(), piece) {
                    for (name, value) in piece {
                        match (last.get_mut(&name), value) {
                            (Some(Value::String(all)), Value::String(more)) if name == field => all.push_str(&more),
                            (_, Value::Null) => {}
                            (_, value) => {
                                last.insert(name, value);
                            }
                        }
                    }
                }
                return;
            }
        }
        self.details.push(piece);
    }

    fn whole(&mut self, hear: Hear) -> Over {
        if self.begins && !self.held.is_empty() {
            let held = std::mem::take(&mut self.held);
            self.show(&held, &mut *hear);
        }
        let own = if !self.details.is_empty() {
            Some(json!({"reasoning_details": std::mem::take(&mut self.details)}))
        } else if self.thought.is_empty() {
            None
        } else if self.at == At::Mistral {
            let mut chunk = json!({"type": "thinking", "thinking": [{"type": "text", "text": self.thought}]});
            if !self.signature.is_null() {
                chunk["signature"] = self.signature.take();
            }
            Some(json!([chunk]))
        } else {
            let mut own = json!({});
            own[self.named] = json!(self.thought);
            Some(own)
        };
        if let Some(data) = own {
            hear(Event::Item(Item { what: What::Thought, own: Some(Own { of: self.of.clone(), data }) }));
        }
        if !self.text.trim().is_empty() {
            hear(Event::Item(Item::message(Role::Assistant, &self.text)));
        }
        for (at, call) in self.calls.drain(..).enumerate().filter(|(_, call)| !call.name.is_empty()) {
            let id = if call.id.is_empty() { fresh(at) } else { call.id };
            let arguments = if call.arguments.trim().is_empty() { "{}".to_string() } else { call.arguments };
            hear(Event::Item(Item { what: What::Call { id, name: call.name, arguments }, own: call.own.map(|data| Own { of: self.of.clone(), data }) }));
        }
        (self.why.unwrap_or(Why::Done), self.usage)
    }
}

impl Reader for Answer {
    fn event(&mut self, mut event: Value, hear: Hear) -> Result<Option<Over>, Failed> {
        if !event["error"].is_null() {
            return Err(failed(&event["error"]));
        }
        let used = &event["usage"];
        if used["prompt_tokens"].is_u64() {
            let from = &used["prompt_tokens_details"];
            let (input, mut output) = (number(&used["prompt_tokens"]), number(&used["completion_tokens"]));
            if self.at == At::Gemini {
                output = output.max(number(&used["total_tokens"]).saturating_sub(input)); // its thoughts are only in the total (seen 2026-12-22)
            }
            self.usage = Some(Usage { input, cached: number(&from["cached_tokens"]), written: number(&from["cache_write_tokens"]), output });
        }
        let mut choice = event["choices"].get_mut(0).map(Value::take).unwrap_or_default(); // the counts come without one
        let mut delta = choice["delta"].take();
        if delta.is_object() && choice["finish_reason"] != "error" {
            hear(Event::Began);
        }
        for piece in delta["reasoning_details"].as_array_mut().into_iter().flatten() {
            self.detail(piece.take());
        }
        for name in ["reasoning_content", "reasoning"] {
            if let Some(more) = delta[name].as_str().filter(|more| !more.is_empty()) {
                self.named = name;
                self.thought.push_str(more);
                break;
            }
        }
        match &mut delta["content"] {
            Value::String(text) => self.hear(text, &mut *hear),
            Value::Array(chunks) => {
                for chunk in chunks {
                    for part in chunk["thinking"].as_array().into_iter().flatten() {
                        self.thought.push_str(part["text"].as_str().unwrap_or_default());
                    }
                    if chunk["type"] == "thinking" && !chunk["signature"].is_null() {
                        self.signature = chunk["signature"].take();
                    }
                    if let Some(text) = chunk["text"].as_str() {
                        self.hear(text, &mut *hear);
                    }
                }
            }
            _ => {}
        }
        for call in delta["tool_calls"].as_array_mut().into_iter().flatten() {
            self.call(call, &mut *hear);
        }
        match choice["finish_reason"].as_str() {
            None => {}
            Some("error") => return Err(Failed::begun("provider_error")),
            Some("length" | "model_length") => self.why = Some(Why::Cut),
            Some("content_filter") => self.why = Some(Why::Declined),
            Some(_) => self.why = Some(Why::Done),
        }
        // The counts come with the last words or right after them
        Ok(if self.why.is_some() && self.usage.is_some() { Some(self.whole(hear)) } else { None })
    }

    fn closed(&mut self, said: bool, hear: Hear) -> Option<Over> {
        let some = !self.text.is_empty() || !self.calls.is_empty();
        (self.why.is_some() || (said && some)).then(|| self.whole(hear))
    }
}
