//! A stored row's metadata, only the keys the rules read. A value of an unexpected type is an error: the caller then takes
//! the whole day through day_kernel.py, whose rules for such values are Python's own (truth, str()).
use serde::de::{self, Deserializer, IgnoredAny, MapAccess, Visitor};
use serde_json::value::RawValue;
use std::fmt;

/// machine/graph/identities.py LATER, in its order
pub const LATER: [&str; 17] = [
    "thread_id", "channel_id", "thread_ts", "message_ts", "chat_id", "conversation_id", "repo", "number", "recurring_event_id",
    "issue_id", "task_id", "file_id", "comment_id", "headline", "created", "updated", "",
];

#[derive(Default)]
pub struct Meta {
    pub sealed: Option<String>,
    // mail
    pub from: Option<String>,
    pub to: Option<String>,
    pub cc: Option<String>,
    pub reply_to: Option<String>,
    pub labels: Vec<String>,
    pub message_id: Option<String>,
    pub list_unsubscribe: bool,
    pub list_id: Option<String>,
    pub precedence: Option<String>,
    pub auto_submitted: bool,
    pub in_reply_to: bool,
    pub verified: bool,
    pub crm: Option<(Option<String>, Option<String>)>,
    pub thread_id: Option<String>,
    // calendar
    pub status: Option<String>,
    pub attendees: Vec<Guest>,
    pub organizer: Option<Guest>,
    pub recurring: Option<String>,
    // chats
    pub bot: bool,
    pub subtype: Option<String>,
    pub user_id: Option<String>,
    pub conversation_type: Option<String>,
    pub channel_name: Option<String>,
    pub channel_id: Option<String>,
    pub thread_ts: Option<String>,
    pub message_ts: Option<String>,
    pub chat_id: Option<String>,
    pub sender_id: Option<String>,
    pub chat_name: Option<String>,
    pub from_me: bool,
    pub later: Vec<(usize, Box<RawValue>)>,
}

#[derive(Default)]
pub struct Guest {
    pub email: Option<String>,
    pub name: Option<String>,
    pub display: Option<String>,
    pub me: bool,
    pub resource: bool,
    pub response: Option<String>,
}

/// true for a non-empty text or true, false for null, "" or false; anything else is unusual
struct Truth(bool);
/// `is True`: only true is
struct Is(bool);

impl<'de> de::Deserialize<'de> for Truth {
    fn deserialize<D: Deserializer<'de>>(d: D) -> Result<Self, D::Error> {
        struct V;
        impl Visitor<'_> for V {
            type Value = Truth;
            fn expecting(&self, f: &mut fmt::Formatter) -> fmt::Result {
                f.write_str("text, true, false or null")
            }
            fn visit_str<E>(self, v: &str) -> Result<Truth, E> {
                Ok(Truth(!v.is_empty()))
            }
            fn visit_bool<E>(self, v: bool) -> Result<Truth, E> {
                Ok(Truth(v))
            }
            fn visit_unit<E>(self) -> Result<Truth, E> {
                Ok(Truth(false))
            }
        }
        d.deserialize_any(V)
    }
}

impl<'de> de::Deserialize<'de> for Is {
    fn deserialize<D: Deserializer<'de>>(d: D) -> Result<Self, D::Error> {
        Ok(Is(<Option<bool> as de::Deserialize>::deserialize(d)?.unwrap_or(false)))
    }
}

pub struct Fill<'a> {
    pub meta: &'a mut Meta,
    pub mail: bool,
}

impl<'de> de::DeserializeSeed<'de> for Fill<'_> {
    type Value = ();
    fn deserialize<D: Deserializer<'de>>(self, d: D) -> Result<(), D::Error> {
        d.deserialize_map(self)
    }
}

impl<'de> Visitor<'de> for Fill<'_> {
    type Value = ();
    fn expecting(&self, f: &mut fmt::Formatter) -> fmt::Result {
        f.write_str("an object")
    }

    fn visit_map<A: MapAccess<'de>>(self, mut map: A) -> Result<(), A::Error> {
        let m = self.meta;
        while let Some(key) = map.next_key::<std::borrow::Cow<str>>()? {
            let key = key.as_ref();
            if key == "mc1_sealed" {
                m.sealed = Some(map.next_value()?);
                continue;
            }
            if key == "crm_account" {
                m.crm = map.next_value::<Option<Crm>>()?.map(|c| (c.domain, c.name));
                continue;
            }
            if self.mail {
                match key {
                    "from" => m.from = map.next_value()?,
                    "to" => m.to = map.next_value()?,
                    "cc" => m.cc = map.next_value()?,
                    "reply-to" => m.reply_to = map.next_value()?,
                    "labels" => m.labels = map.next_value::<Option<Vec<String>>>()?.unwrap_or_default(),
                    "message-id" => m.message_id = map.next_value()?,
                    "list_unsubscribe" => m.list_unsubscribe = map.next_value::<Truth>()?.0,
                    "list_id" => m.list_id = map.next_value()?,
                    "precedence" => m.precedence = map.next_value()?,
                    "auto_submitted" => m.auto_submitted = map.next_value::<Truth>()?.0,
                    "in-reply-to" => m.in_reply_to = map.next_value::<Truth>()?.0,
                    "verified_sender" => m.verified = map.next_value::<Is>()?.0,
                    "thread_id" => m.thread_id = map.next_value()?,
                    _ => {
                        map.next_value::<IgnoredAny>()?;
                    }
                }
                continue;
            }
            if let Some(n) = LATER.iter().position(|k| *k == key) {
                let raw: Box<RawValue> = map.next_value()?;
                let text = || serde_json::from_str::<Option<String>>(raw.get()).map_err(de::Error::custom);
                match key {
                    "thread_ts" => m.thread_ts = text()?,
                    "message_ts" => m.message_ts = text()?,
                    "channel_id" => m.channel_id = text()?,
                    "chat_id" => m.chat_id = text()?,
                    "recurring_event_id" => m.recurring = text()?,
                    _ => (),
                }
                m.later.retain(|(k, _)| *k != n);
                m.later.push((n, raw));
                continue;
            }
            match key {
                "from" => m.from = map.next_value()?,
                "list_id" => m.list_id = map.next_value()?,
                "status" => m.status = map.next_value()?,
                "attendees" => m.attendees = map.next_value::<Option<Vec<Guest>>>()?.unwrap_or_default(),
                "organizer" => m.organizer = map.next_value()?,
                "bot_id" => m.bot = map.next_value::<Truth>()?.0,
                "subtype" => m.subtype = map.next_value()?,
                "user_id" => m.user_id = map.next_value()?,
                "conversation_type" => m.conversation_type = map.next_value()?,
                "channel_name" => m.channel_name = map.next_value()?,
                "sender_id" => m.sender_id = map.next_value()?,
                "chat_name" => m.chat_name = map.next_value()?,
                "from_me" => m.from_me = map.next_value::<Is>()?.0,
                _ => {
                    map.next_value::<IgnoredAny>()?;
                }
            }
        }
        Ok(())
    }
}

struct Crm {
    domain: Option<String>,
    name: Option<String>,
}

macro_rules! object {
    ($t:ty, $($key:literal => $field:ident: $how:ty, $take:expr;)*) => {
        impl<'de> de::Deserialize<'de> for $t {
            fn deserialize<D: Deserializer<'de>>(d: D) -> Result<Self, D::Error> {
                struct V;
                impl<'de> Visitor<'de> for V {
                    type Value = $t;
                    fn expecting(&self, f: &mut fmt::Formatter) -> fmt::Result {
                        f.write_str("an object")
                    }
                    fn visit_map<A: MapAccess<'de>>(self, mut map: A) -> Result<$t, A::Error> {
                        $(let mut $field = Default::default();)*
                        while let Some(key) = map.next_key::<std::borrow::Cow<str>>()? {
                            match key.as_ref() {
                                $($key => $field = $take(map.next_value::<$how>()?),)*
                                _ => { map.next_value::<IgnoredAny>()?; }
                            }
                        }
                        Ok(<$t>::from_parts($($field),*))
                    }
                }
                d.deserialize_map(V)
            }
        }
    };
}

object!(Crm, "domain" => domain: Option<String>, |v| v; "name" => name: Option<String>, |v| v;);
object!(Guest, "email" => email: Option<String>, |v| v; "name" => name: Option<String>, |v| v; "displayName" => display: Option<String>, |v| v;
        "self" => me: Truth, |v: Truth| v.0; "resource" => resource: Truth, |v: Truth| v.0; "responseStatus" => response: Option<String>, |v| v;);

impl Crm {
    fn from_parts(domain: Option<String>, name: Option<String>) -> Self {
        Self { domain, name }
    }
}

impl Guest {
    fn from_parts(email: Option<String>, name: Option<String>, display: Option<String>, me: bool, resource: bool, response: Option<String>) -> Self {
        Self { email, name, display, me, resource, response }
    }
}
