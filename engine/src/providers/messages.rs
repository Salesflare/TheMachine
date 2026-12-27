//! Anthropic's Messages API with an API key, and others that speak it. A Claude subscription never comes here: it only goes
//! through the owner's own `claude` program.
use super::stream::{Format, Over, Reader, FIRST, THINKS};
use super::{failed, number, picture, Route};
use crate::model::{Event, Failed, Hear, Item, Own, Request, Role, Usage, What, Why};
use serde_json::{json, Value};
use std::time::Duration;

const VERSION: &str = "2023-06-01"; // also what others that speak this API know

pub struct Messages {
    pub route: Route,
}

/// Claude's number in a model's name: claude-opus-4-8 and claude-haiku-4-5-20251001 are (4, 8) and (4, 5). None: another's.
fn version(model: &str) -> Option<(u32, u32)> {
    let mut parts = model.rsplit('/').next()?.strip_prefix("claude-")?.split('-');
    parts.next().filter(|family| family.parse::<u32>().is_err())?; // the oldest have their number first
    let major = parts.next()?.parse().ok()?;
    Some((major, parts.next().and_then(|minor| minor.parse().ok()).filter(|minor| *minor < 100).unwrap_or(0)))
}

/// The `thinking` that leaves it out, for a model that can (Anthropic's own model list, 2026-12-23). A later one, and
/// Opus 5.5, Sonnet 5.6 and Fable, refuse every such word: there low effort is the least.
fn without_thinking(model: &str) -> Option<&'static str> {
    let new = version(model)?;
    match () {
        _ if model.contains("sonnet-5-5") => Some("between_tools"),
        _ if new < (4, 0) || model.contains("fable") => None,
        _ if new <= (5, 0) || model.contains("haiku-5-5") => Some("disabled"),
        _ => None,
    }
}

impl Format for Messages {
    fn url(&self) -> String {
        format!("{}{}/messages", self.route.base_url, if self.route.base_url.ends_with("/v1") { "" } else { "/v1" })
    }

    fn headers(&self, _: &Request) -> Vec<(&str, String)> {
        let mut headers = self.route.heads("x-api-key", self.route.key.clone());
        headers.push(("anthropic-version", VERSION.to_string()));
        headers
    }

    fn patience(&self, _: &Request) -> (Duration, Duration) {
        (FIRST, THINKS)
    }

    /// Three cache marks: after the tools and instructions, and at the last two turns of the user's side. The older of those
    /// is where the call before this one wrote its cache.
    fn body(&self, request: &Request) -> Value {
        let mark = json!({"type": "ephemeral"});
        let mut body = json!({"model": self.route.model, "max_tokens": request.max_output, "stream": true});
        let mut tools: Vec<Value> = request.tools.iter().map(|t| json!({"name": t.name, "description": t.description, "input_schema": t.parameters})).collect();
        if !request.instructions.is_empty() {
            body["system"] = json!([{"type": "text", "text": request.instructions, "cache_control": mark}]);
        } else if let Some(last) = tools.last_mut() {
            last["cache_control"] = mark.clone();
        }
        if request.search {
            tools.push(json!({"type": "web_search_20250305", "name": "web_search", "max_uses": 3})); // the later ones also run code
        }
        if !tools.is_empty() {
            body["tools"] = json!(tools);
            if !request.may_call {
                body["tool_choice"] = json!({"type": "none"});
            }
        }
        let new = version(&self.route.model);
        match (request.effort, without_thinking(&self.route.model)) {
            (Some("none"), Some(off)) => body["thinking"] = json!({"type": off}),
            (effort, _) if new >= Some((4, 6)) => {
                if let Some(effort) = effort {
                    body["output_config"]["effort"] = json!(match effort {
                        "none" | "minimal" => "low",
                        "xhigh" if new < Some((4, 7)) => "high",
                        effort => effort,
                    });
                }
                body["thinking"] = json!({"type": "adaptive"});
            }
            (Some(effort), Some(_)) => {
                let budget = match effort {
                    "minimal" => 1_024,
                    "low" => 2_048,
                    "medium" => 8_192,
                    _ => 16_384,
                };
                let room = request.max_output.saturating_sub(1_024); // for the answer itself
                if room >= 1_024 {
                    body["thinking"] = json!({"type": "enabled", "budget_tokens": room.min(budget)});
                }
            }
            _ => {}
        }
        if let Some(shape) = request.shape {
            body["output_config"]["format"] = json!({"type": "json_schema", "schema": shape});
        }
        let mut messages = self.messages(request.items, new >= Some((4, 8)));
        for message in messages.iter_mut().rev().filter(|message| message["role"] == "user").take(2) {
            if let Some(last) = message["content"].as_array_mut().and_then(|content| content.last_mut()) {
                last["cache_control"] = mark.clone();
            }
        }
        body["messages"] = json!(messages);
        body
    }

    fn reader(&self, _: &Request) -> Box<dyn Reader + Send> {
        Box::new(Answer { of: self.route.of.clone(), block: Value::Null, text: String::new(), why: None, used: json!({}) })
    }
}

/// A picture as a block of its own.
fn shown(image: &str) -> Option<Value> {
    let (kind, data) = picture(image)?;
    Some(json!({"type": "image", "source": {"type": "base64", "media_type": kind, "data": data}}))
}

impl Messages {
    /// Turns: what one side says in a row is one message, and the results of a turn's tool calls come first in the next.
    fn messages(&self, items: &[Item], hosts: bool) -> Vec<Value> {
        let mut turns: Vec<(&str, Vec<Value>)> = vec![];
        for item in items {
            let (role, blocks) = match &item.what {
                What::Message { role: Role::Assistant, text, .. } => ("assistant", vec![words(text)]),
                What::Message { role: Role::Host, text, .. } => (if hosts { "system" } else { "user" }, vec![words(text)]),
                What::Message { text, images, .. } => {
                    let (text, images) = super::given(text, images, self.route.pictures);
                    let pictures = images.iter().filter_map(|image| shown(image)).map(Some);
                    ("user", pictures.chain([words(&text)]).collect())
                }
                What::Call { id, name, arguments } => ("assistant", vec![Some(json!({"type": "tool_use", "id": super::id(id), "name": name, "input": super::object(arguments)}))]),
                What::Result { call, output, images } => {
                    let (text, images) = super::given(output, images, self.route.sees);
                    let content = if images.is_empty() { json!(text) } else { words(&text).into_iter().chain(images.iter().filter_map(|image| shown(image))).collect() };
                    ("user", vec![Some(json!({"type": "tool_result", "tool_use_id": super::id(call), "content": content}))])
                }
                What::Thought => ("assistant", vec![item.own(&self.route.of).cloned()]),
            };
            let blocks = blocks.into_iter().flatten();
            match turns.last_mut() {
                Some((last, content)) if *last == role => content.extend(blocks),
                _ => turns.push((role, blocks.collect())),
            }
        }
        turns.into_iter().filter(|(_, content)| !content.is_empty()).map(|(role, content)| json!({"role": role, "content": content})).collect()
    }
}

/// None for no words: an empty text is refused.
fn words(text: &str) -> Option<Value> {
    (!text.trim().is_empty()).then(|| json!({"type": "text", "text": text}))
}

struct Answer {
    of: String,
    block: Value, // the one that is coming in
    text: String, // its text, thinking or arguments so far
    why: Option<Why>,
    used: Value,
}

impl Answer {
    fn done(&mut self) -> Option<Item> {
        let (mut block, text) = (self.block.take(), std::mem::take(&mut self.text));
        match block["type"].as_str()? {
            "text" => (!text.is_empty()).then(|| Item::message(Role::Assistant, &text)),
            "tool_use" => {
                let start = |key: &str| block[key].as_str().unwrap_or_default().to_string();
                let arguments = if text.is_empty() { block["input"].to_string() } else { text };
                Some(What::Call { id: start("id"), name: start("name"), arguments }.into())
            }
            // Given back exactly as it came
            kind @ ("thinking" | "redacted_thinking") => {
                if kind == "thinking" {
                    block["thinking"] = json!(text);
                }
                Some(Item { what: What::Thought, own: Some(Own { of: self.of.clone(), data: block }) })
            }
            _ => None,
        }
    }
}

impl Reader for Answer {
    fn event(&mut self, mut event: Value, hear: Hear) -> Result<Option<Over>, Failed> {
        match event["type"].as_str().unwrap_or_default() {
            "message_start" => {
                self.used = event["message"]["usage"].take();
                hear(Event::Began);
            }
            "content_block_start" => {
                self.block = event["content_block"].take();
                self.text = self.block["text"].as_str().or(self.block["thinking"].as_str()).unwrap_or_default().to_string();
                if self.block["type"] == "tool_use" {
                    hear(Event::Call(self.block["name"].as_str().unwrap_or_default().to_string()));
                }
            }
            "content_block_delta" => {
                let delta = &event["delta"];
                match delta["type"].as_str().unwrap_or_default() {
                    "text_delta" => {
                        let text = delta["text"].as_str().unwrap_or_default();
                        self.text.push_str(text);
                        hear(Event::Text(text.to_string()));
                    }
                    "thinking_delta" => self.text.push_str(delta["thinking"].as_str().unwrap_or_default()),
                    "input_json_delta" => {
                        let more = delta["partial_json"].as_str().unwrap_or_default();
                        self.text.push_str(more);
                        if self.block["type"] == "tool_use" {
                            hear(Event::Arguments(more.to_string()));
                        }
                    }
                    "signature_delta" => self.block["signature"] = delta["signature"].clone(),
                    _ => {}
                }
            }
            "content_block_stop" => self.done().into_iter().for_each(|item| hear(Event::Item(item))),
            "message_delta" => {
                self.why = match event["delta"]["stop_reason"].as_str() {
                    Some("max_tokens" | "model_context_window_exceeded") => Some(Why::Cut),
                    Some("refusal") => Some(Why::Declined),
                    Some(_) => Some(Why::Done),
                    None => self.why,
                };
                // The counts so far, and only those that it has
                if let (Some(used), Some(more)) = (self.used.as_object_mut(), event["usage"].as_object()) {
                    used.extend(more.iter().filter(|(_, count)| !count.is_null()).map(|(name, count)| (name.clone(), count.clone())));
                }
            }
            "message_stop" => {
                let of = |key: &str| number(&self.used[key]);
                let (cached, written) = (of("cache_read_input_tokens"), of("cache_creation_input_tokens"));
                let usage = self.used["input_tokens"].is_u64().then(|| Usage { input: of("input_tokens") + cached + written, cached, written, output: of("output_tokens") });
                return Ok(Some((self.why.unwrap_or(Why::Done), usage)));
            }
            "error" | "" if !event["error"].is_null() => return Err(failed(&event["error"])),
            _ => {}
        }
        Ok(None)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn which_claude() {
        assert_eq!(version("claude-opus-4-8"), Some((4, 8)));
        assert_eq!(version("claude-haiku-4-5-20251001"), Some((4, 5)));
        assert_eq!(version("claude-opus-4-20250514"), Some((4, 0)));
        assert_eq!(version("claude-sonnet-5-6"), Some((5, 6)));
        assert_eq!(version("claude-3-5-haiku-latest"), None);
        assert_eq!(version("glm-5"), None);
    }
}
