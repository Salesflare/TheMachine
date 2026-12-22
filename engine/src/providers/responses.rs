//! The Responses API, with a key: OpenAI's own, Included AI and others that speak it.
use super::code;
use crate::model::{Asked, End, Event, Failed, Hear, Item, Own, Provider, Request, Role, Usage, What, Why};
use serde_json::{json, Value};
use std::time::{Duration, Instant};
use tokio::time::timeout;

const MAX_ANSWER: usize = 20_000_000; // bytes of one streamed answer
const FIRST: Duration = Duration::from_secs(45); // for the first byte: a provider says at once that it has begun, also before long thinking
const THINKS: Duration = Duration::from_secs(120); // without a byte after that, for a model that may be thinking; else FIRST again

/// No Debug: the key is never printed.
pub struct Responses {
    client: reqwest::Client,
    url: String,
    key: String,
    model: String,
    of: String, // whose an item's own part is: only the same model takes it back
}

impl Responses {
    pub fn new(client: reqwest::Client, route: &Value) -> Responses {
        let text = |key: &str| route[key].as_str().unwrap_or_default();
        Responses {
            client,
            url: format!("{}/responses", text("base_url").trim_end_matches('/')),
            key: text("key").to_string(),
            model: text("model").to_string(),
            of: format!("responses {}", text("model")),
        }
    }

    /// The same bytes for the same start every time, for the provider's prompt cache.
    fn body(&self, request: &Request) -> Value {
        let tools: Vec<Value> = request.tools.iter().map(|t| json!({"type": "function", "name": t.name, "strict": false, "description": t.description, "parameters": t.parameters})).collect();
        let mut body = json!({"model": self.model, "store": false, "stream": true, "max_output_tokens": request.max_output});
        if !request.instructions.is_empty() {
            body["instructions"] = json!(request.instructions);
        }
        if !tools.is_empty() {
            body["tools"] = json!(tools);
            body["parallel_tool_calls"] = json!(true);
            if !request.may_call {
                body["tool_choice"] = json!("none");
            }
        }
        if !request.cache_key.is_empty() {
            body["prompt_cache_key"] = json!(request.cache_key);
        }
        if let Some(effort) = request.effort {
            body["reasoning"] = json!({"effort": effort});
        }
        if request.effort != Some("none") {
            body["include"] = json!(["reasoning.encrypted_content"]); // to give it back within the run; none is ever stored
        }
        body["input"] = request.items.iter().filter_map(|item| self.sent(item)).collect();
        body
    }

    fn sent(&self, item: &Item) -> Option<Value> {
        Some(match &item.what {
            What::Message { role: Role::Assistant, text, phase } => {
                let mut message = json!({"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": text, "annotations": []}]});
                if let Some(phase) = phase {
                    message["phase"] = json!(phase);
                }
                message
            }
            What::Message { role, text, .. } => json!({"type": "message", "role": if *role == Role::Host { "developer" } else { "user" }, "content": [{"type": "input_text", "text": text}]}),
            What::Call { id, name, arguments } => json!({"type": "function_call", "call_id": id, "name": name, "arguments": arguments}),
            What::Result { call, output } => json!({"type": "function_call_output", "call_id": call, "output": output}),
            What::Thought => item.own(&self.of)?.clone(),
        })
    }

    /// An item of the answer in our shape. None: a kind we never ask for.
    fn item(&self, mut value: Value) -> Option<Item> {
        let text = |value: &Value, key: &str| value[key].as_str().unwrap_or_default().to_string();
        match value["type"].as_str()? {
            "message" => {
                let texts: Vec<&str> = value["content"].as_array()?.iter().filter(|part| part["type"] == "output_text").filter_map(|part| part["text"].as_str()).collect();
                Some(What::Message { role: Role::Assistant, text: texts.join("\n"), phase: value["phase"].as_str().map(str::to_string) }.into())
            }
            "function_call" => Some(What::Call { id: text(&value, "call_id"), name: text(&value, "name"), arguments: text(&value, "arguments") }.into()),
            "reasoning" => {
                if let Some(value) = value.as_object_mut() {
                    value.shift_remove("id"); // of an answer that was not stored
                    value.shift_remove("status");
                }
                Some(Item { what: What::Thought, own: Some(Own { of: self.of.clone(), data: value }) })
            }
            _ => None,
        }
    }

    async fn answer(&self, request: Request<'_>, hear: Hear<'_>) -> Result<End, Failed> {
        let begun = Instant::now();
        let quiet = if request.effort == Some("none") { FIRST } else { THINKS };
        let sent = self
            .client
            .post(&self.url)
            .bearer_auth(&self.key)
            .header("Content-Type", "application/json")
            .header("Accept", "text/event-stream")
            .body(self.body(&request).to_string())
            .send();
        let broken = |_| Failed::from("connection_error");
        let mut response = timeout(FIRST, sent).await.map_err(|_| Failed::from("connection_error"))?.map_err(broken)?;
        let status = response.status().as_u16();
        if status != 200 {
            let wait = response.headers().get("retry-after").and_then(|v| v.to_str().ok()).and_then(|v| v.parse().ok());
            let text = timeout(Duration::from_secs(5), response.text()).await.ok().and_then(Result::ok).unwrap_or_default();
            return Err(Failed { code: code(Some(status), &text), wait, began: false });
        }
        let (mut some, mut rest, mut first, mut total) = (false, Vec::new(), None, 0);
        loop {
            let Some(piece) = timeout(if first.is_some() { quiet } else { FIRST }, response.chunk()).await.map_err(|_| Failed::begun("connection_error"))?.map_err(|_| Failed::begun("connection_error"))? else {
                return Err(Failed::begun("connection_error")); // an answer says itself that it is complete
            };
            first.get_or_insert_with(|| begun.elapsed());
            total += piece.len();
            if total > MAX_ANSWER {
                return Err(Failed::begun("provider_error"));
            }
            rest.extend_from_slice(&piece);
            let Some(end) = rest.iter().rposition(|&b| b == b'\n') else { continue };
            for line in rest.drain(..=end).collect::<Vec<_>>().split(|&b| b == b'\n') {
                let Some(mut event) = line.strip_prefix(b"data:").and_then(|data| serde_json::from_slice::<Value>(data).ok()) else { continue };
                match event["type"].as_str().unwrap_or_default() {
                    "response.output_text.delta" => hear(Event::Text(event["delta"].as_str().unwrap_or_default().to_string())),
                    "response.output_item.done" => {
                        some = true;
                        self.item(event["item"].take()).into_iter().for_each(|item| hear(Event::Item(item)));
                    }
                    "response.failed" | "error" => return Err(Failed::begun(code(None, &event.to_string()))),
                    kind @ ("response.completed" | "response.incomplete") => {
                        let why = if kind == "response.completed" { Why::Done } else { Why::Cut };
                        let mut answer = event["response"].take();
                        if let (false, Some(whole)) = (some, answer["output"].as_array_mut()) {
                            whole.drain(..).filter_map(|item| self.item(item)).for_each(|item| hear(Event::Item(item)));
                        }
                        let of = |value: &Value| value.as_u64().unwrap_or(0);
                        let used = &answer["usage"];
                        let usage = used["input_tokens"].is_u64().then(|| Usage { input: of(&used["input_tokens"]), cached: of(&used["input_tokens_details"]["cached_tokens"]), written: 0, output: of(&used["output_tokens"]) });
                        return Ok(End { why, usage, first: first.unwrap_or_default(), whole: begun.elapsed() });
                    }
                    _ => {}
                }
            }
        }
    }
}

impl Provider for Responses {
    fn ask<'a>(&'a self, request: Request<'a>, hear: Hear<'a>) -> Asked<'a> {
        Box::pin(self.answer(request, hear))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn an_item_comes_back_as_it_was_and_another_model_gets_no_thoughts() {
        let one = |model: &str| Responses::new(super::super::client(), &json!({"model": model}));
        let (this, other) = (one("a"), one("b"));
        let thought = this.item(json!({"type": "reasoning", "id": "rs_1", "summary": [], "encrypted_content": "x"})).unwrap();
        assert_eq!(this.sent(&thought), Some(json!({"type": "reasoning", "summary": [], "encrypted_content": "x"})));
        assert_eq!(other.sent(&thought), None);
        let call = this.item(json!({"type": "function_call", "id": "fc_1", "call_id": "c1", "name": "n", "arguments": "{}"})).unwrap();
        assert_eq!(Item::read(&call.json()), Some(call.clone()));
        assert_eq!(other.sent(&call), this.sent(&call));
        let said = this.item(json!({"type": "message", "phase": "commentary", "content": [{"type": "output_text", "text": "Hi"}]})).unwrap();
        assert_eq!(this.sent(&Item::read(&said.json()).unwrap()).unwrap()["phase"], "commentary");
    }
}
