//! The Responses API: OpenAI's own, Azure's, Included AI and others that speak it, with a key; and the owner's ChatGPT plan,
//! with the token of their own sign-in to this app.
use super::stream::{Format, Over, Reader, FIRST, THINKS};
use super::{failed, number, Route};
use crate::model::{Event, Failed, Hear, Item, Own, Request, Role, Usage, What, Why};
use serde_json::{json, Value};
use std::time::Duration;

const SPACE: &str = "machine"; // the plan takes tools only in a named group

pub struct Responses {
    pub route: Route,
    pub plan: bool,
}

/// GPT's number in a model's name: gpt-6.2-sol is (6, 2).
pub fn version(model: &str) -> Option<(u32, u32)> {
    let number = model.rsplit('/').next()?.strip_prefix("gpt-")?.split('-').next()?;
    let (major, minor) = number.split_once('.').unwrap_or((number, "0"));
    Some((major.parse().ok()?, minor.parse().ok()?))
}

impl Format for Responses {
    fn url(&self) -> String {
        format!("{}/responses", self.route.base_url)
    }

    fn headers(&self, request: &Request) -> Vec<(&str, String)> {
        let mut headers = self.route.bearer();
        // The plan reuses the start of a prompt only within a session named here; `prompt_cache_key` alone did nothing
        // (our own calls on 2026-12-23: 0 of 5 without it, all with it; not in OpenAI's docs)
        if self.plan && !request.cache_key.is_empty() {
            headers.push(("session-id", request.cache_key.to_string()));
        }
        headers
    }

    fn patience(&self, request: &Request) -> (Duration, Duration) {
        (FIRST, if request.effort == Some("none") { FIRST } else { THINKS })
    }

    fn body(&self, request: &Request) -> Value {
        let mut body = json!({"model": self.route.model, "store": false, "stream": true});
        let mut input: Vec<Value> = vec![];
        // "models starting with GPT-6.2 append top-level `instructions` after `input` and bill those tokens at the uncached
        // input rate, even on a cache hit" (developers.openai.com, prompt caching): there they are the first message
        let after = version(&self.route.model) >= Some((6, 2));
        if after && !request.instructions.is_empty() {
            input.push(json!({"type": "message", "role": "developer", "content": [{"type": "input_text", "text": request.instructions}]}));
        } else if !request.instructions.is_empty() {
            body["instructions"] = json!(request.instructions);
        }
        let mut tools: Vec<Value> = request.tools.iter().map(|t| json!({"type": "function", "name": t.name, "strict": false, "description": t.description, "parameters": t.parameters})).collect();
        if self.plan && !tools.is_empty() {
            tools = vec![json!({"type": "namespace", "name": SPACE, "description": "The Machine's tools.", "tools": tools})];
        }
        if request.search {
            tools.push(json!({"type": "web_search"}));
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
        if !self.plan {
            body["max_output_tokens"] = json!(request.max_output); // the plan refuses it
        }
        if let Some(shape) = request.shape {
            body["text"] = json!({"format": {"type": "json_schema", "name": "answer", "strict": true, "schema": shape}});
        }
        if let Some(effort) = request.effort {
            let always = after || self.route.model.contains("astra") || self.route.model.contains("sol"); // these refuse "none"
            body["reasoning"] = json!({"effort": if effort == "none" && always { "low" } else { effort }});
        }
        if request.effort != Some("none") {
            body["include"] = json!(["reasoning.encrypted_content"]); // to give it back within the run; none is ever stored
        }
        input.extend(request.items.iter().filter_map(|item| self.sent(item)));
        body["input"] = json!(input);
        body
    }

    fn reader(&self, _: &Request) -> Box<dyn Reader + Send> {
        Box::new(Answer { of: self.route.of.clone(), some: false })
    }
}

impl Responses {
    fn sent(&self, item: &Item) -> Option<Value> {
        Some(match &item.what {
            What::Message { role: Role::Assistant, text, phase, .. } => {
                let mut message = json!({"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": text, "annotations": []}]});
                if let Some(phase) = phase {
                    message["phase"] = json!(phase);
                }
                message
            }
            What::Message { role, text, images, .. } => {
                let (text, images) = super::given(text, images, self.route.pictures);
                let mut content = vec![json!({"type": "input_text", "text": text})];
                content.extend(images.iter().map(|image| json!({"type": "input_image", "image_url": image})));
                json!({"type": "message", "role": if *role == Role::Host { "developer" } else { "user" }, "content": content})
            }
            What::Call { id, name, arguments } => {
                let mut call = json!({"type": "function_call", "call_id": super::id(id), "name": name, "arguments": arguments});
                if self.plan {
                    call["namespace"] = json!(SPACE);
                }
                call
            }
            What::Result { call, output, images } => {
                let (text, images) = super::given(output, images, self.route.sees);
                let output = if images.is_empty() {
                    json!(text)
                } else {
                    [json!({"type": "input_text", "text": text})].into_iter().chain(images.iter().map(|image| json!({"type": "input_image", "image_url": image}))).collect()
                };
                json!({"type": "function_call_output", "call_id": super::id(call), "output": output})
            }
            What::Thought => item.own(&self.route.of)?.clone(),
        })
    }
}

struct Answer {
    of: String,
    some: bool, // an item came on its own
}

impl Answer {
    /// An item of the answer in our shape. None: a kind we never ask for.
    fn item(&self, mut value: Value) -> Option<Item> {
        let text = |value: &Value, key: &str| value[key].as_str().unwrap_or_default().to_string();
        match value["type"].as_str()? {
            "message" => {
                let texts: Vec<&str> = value["content"].as_array()?.iter().filter_map(|part| part["text"].as_str().or(part["refusal"].as_str())).collect();
                Some(What::Message { role: Role::Assistant, text: texts.join("\n"), phase: value["phase"].as_str().map(str::to_string), images: vec![] }.into())
            }
            "function_call" => Some(What::Call { id: text(&value, "call_id"), name: text(&value, "name"), arguments: text(&value, "arguments") }.into()),
            "reasoning" => {
                let own = value.as_object_mut()?;
                own.shift_remove("id"); // of an answer that was not stored
                own.shift_remove("status");
                Some(Item { what: What::Thought, own: Some(Own { of: self.of.clone(), data: value }) })
            }
            _ => None,
        }
    }
}

impl Reader for Answer {
    fn event(&mut self, mut event: Value, hear: Hear) -> Result<Option<Over>, Failed> {
        match event["type"].as_str().unwrap_or_default() {
            "response.output_text.delta" => hear(Event::Text(event["delta"].as_str().unwrap_or_default().to_string())),
            "response.output_item.added" if event["item"]["type"] == "function_call" => hear(Event::Call(event["item"]["name"].as_str().unwrap_or_default().to_string())),
            "response.output_item.added" => hear(Event::Began), // a thought or a message; the response itself is made before the model has looked
            "response.function_call_arguments.delta" => hear(Event::Arguments(event["delta"].as_str().unwrap_or_default().to_string())),
            "response.output_item.done" => {
                self.some = true;
                self.item(event["item"].take()).into_iter().for_each(|item| hear(Event::Item(item)));
            }
            "response.failed" => return Err(failed(&event["response"]["error"])),
            "error" => return Err(failed(&event)),
            kind @ ("response.completed" | "response.incomplete") => {
                let whole = kind == "response.completed";
                let mut answer = event["response"].take();
                if let (false, Some(all)) = (self.some, answer["output"].as_array_mut()) {
                    all.drain(..).filter_map(|item| self.item(item)).for_each(|item| hear(Event::Item(item)));
                }
                let why = match answer["incomplete_details"]["reason"].as_str() {
                    _ if whole => Why::Done,
                    Some("content_filter") => Why::Declined,
                    _ => Why::Cut,
                };
                let used = &answer["usage"];
                let from = &used["input_tokens_details"];
                let usage = used["input_tokens"].is_u64().then(|| Usage { input: number(&used["input_tokens"]), cached: number(&from["cached_tokens"]), written: number(&from["cache_write_tokens"]), output: number(&used["output_tokens"]) });
                return Ok(Some((why, usage)));
            }
            "" if !event["error"].is_null() => return Err(failed(&event["error"])),
            _ => {}
        }
        Ok(None)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn an_item_comes_back_as_it_was_and_another_model_gets_no_thoughts() {
        let one = |model: &str| (Responses { route: Route::of("responses", model), plan: false }, Answer { of: Route::of("responses", model).of, some: false });
        let ((this, heard), (other, _)) = (one("a"), one("b"));
        let thought = heard.item(json!({"type": "reasoning", "id": "rs_1", "summary": [], "encrypted_content": "x"})).unwrap();
        assert_eq!(this.sent(&thought), Some(json!({"type": "reasoning", "summary": [], "encrypted_content": "x"})));
        assert_eq!(other.sent(&thought), None);
        let elsewhere = Route::read(&json!({"model": "a", "base_url": "https://example.org/v1"}), "responses");
        assert_eq!(Responses { route: elsewhere, plan: false }.sent(&thought), None); // the same model at another provider: it can't open them
        let call = heard.item(json!({"type": "function_call", "id": "fc_1", "call_id": "c1", "name": "n", "arguments": "{}"})).unwrap();
        assert_eq!(Item::read(&call.json()), Some(call.clone()));
        assert_eq!(other.sent(&call), this.sent(&call));
        let said = heard.item(json!({"type": "message", "phase": "commentary", "content": [{"type": "output_text", "text": "Hi"}]})).unwrap();
        assert_eq!(this.sent(&Item::read(&said.json()).unwrap()).unwrap()["phase"], "commentary");
    }

    #[test]
    fn only_the_plan_hears_the_session() {
        let heads = |plan, cache_key| {
            let request = Request { instructions: "", items: &[], tools: &[], may_call: true, effort: None, shape: None, search: false, max_output: 1, cache_key };
            let ask = Responses { route: Route::of("responses", "a"), plan };
            ask.headers(&request).into_iter().map(|(name, value)| (name.to_string(), value)).collect::<Vec<_>>()
        };
        assert_eq!(heads(true, "machine-1"), vec![("session-id".to_string(), "machine-1".to_string())]); // the run's cache key and nothing else
        assert!(heads(true, "").is_empty());
        assert!(heads(false, "machine-1").is_empty());
    }

    #[test]
    fn which_gpt() {
        assert_eq!(version("gpt-6.2-sol"), Some((6, 2)));
        assert_eq!(version("gpt-6-luna"), Some((6, 0)));
        assert_eq!(version("openai/gpt-6.3-astra"), Some((6, 3)));
        assert_eq!(version("o4"), None);
        assert!(version("my-deployment") < Some((6, 2)));
    }
}
