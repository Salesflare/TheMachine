package computer.themachine.app.wear

import android.content.Context
import java.util.UUID
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import org.json.JSONArray
import org.json.JSONObject

/** What a to-do's first button does; the Machine decides which (machine/app/wear_todo.py). */
enum class TodoLead { DO, RETRY, DRAFT, ANSWER, DONE, PHONE, WORKING, CLOSED }

/** A draft whole, with the marks the Machine knows it by: only this exact text can be sent. [long]: too long to read here. */
data class TodoDraft(
    val revision: String, val digest: String, val label: String, val via: String = "",
    val to: List<String> = emptyList(), val cc: List<String> = emptyList(), val bcc: List<String> = emptyList(),
    val subject: String = "", val text: String = "", val files: List<String> = emptyList(), val also: List<String> = emptyList(),
    val long: Boolean = false,
)

data class TodoDetail(
    val title: String, val about: String = "", val due: String = "", val lead: TodoLead = TodoLead.PHONE, val leadLabel: String = "",
    val drafts: List<TodoDraft> = emptyList(), val snooze: List<Pair<String, String>> = emptyList(),
    val done: Boolean = false, val reject: String = "", val look: String = "", val step: String = "", val question: String = "",
    /** The Machine's own word on the last send: waiting, sending, sent, failed, blocked or unsure; "" for none. */
    val sending: String = "", val sendingWhy: String = "",
    /** Its first button writes something. */
    val writes: Boolean = false,
    /** The words of the button for adding something while he works; "" when what is said waits for the next run. */
    val add: String = "",
    /** What the phone is for (signin, connect, page, file, skill): the words of that button, and what opens there. */
    val phoneFor: String = "",
    /** It stopped, or asks something: needs or sorry, for how the robot looks; "" otherwise. */
    val mood: String = "",
)

data class TodoLine(val kind: String, val text: String, val from: String = "", val mine: Boolean = false)

data class TodoChat(
    val lines: List<TodoLine> = emptyList(), val active: Boolean = false, val live: String = "", val step: String = "",
    val cursor: String = "", val unavailable: Boolean = false, val more: Boolean = false,
)

/** A send the owner pressed: its own id, and when Undo ends ([undoUntilMs], 0 before the Machine has it). */
data class TodoSend(val draft: TodoDraft, val approval: String, val undoUntilMs: Long = 0L, val undone: Boolean = false)

/** The to-do that is open, as far as the watch knows it. */
data class TodoOpen(
    val id: String = "",
    val detail: TodoDetail? = null,
    val chat: TodoChat? = null,
    /** The page as it was before this: until a Machine that has this answers for the first time, and with one that doesn't. */
    val old: Boolean = false,
    /** The Machine or the phone app said (or never answered) that it doesn't have this: no more asking. */
    val sureOld: Boolean = false,
    /** Why the last ask got nowhere: a word of [TodoLink] or what the Machine said. */
    val why: String = "",
    /** The press that is on its way (do, retry, say, done, snooze, reject), "" when none. */
    val pressed: String = "",
    /** A message on its way: shown at once, until the chat has it. */
    val said: String = "",
    /** The drafts read to their end here, as the Machine confirmed. */
    val read: Set<String> = emptySet(),
    val send: TodoSend? = null,
    /** The press that took it off the list: its page closes. */
    val gone: Boolean = false,
)

/**
 * A to-do's page: asks the phone (WatchProtocol.PATH_TODO), which asks the Machine, and keeps the answers in memory only,
 * for the one to-do that is open. Nothing is written on the watch, and it is gone when the page closes.
 */
object TodoLink {
    const val WHY_REACH = "reach"
    const val WHY_SIGN_IN = "signin"
    const val WHY_AWAY = "away"
    const val WHY_CHANGED = "changed"
    const val SENT_UNSURE = "unsure"

    /** An answer that takes longer is lost: the next ask may go. */
    const val WAIT_MS = 25_000L

    private val _open = MutableStateFlow(TodoOpen())
    val open: StateFlow<TodoOpen> = _open.asStateFlow()

    private data class Ask(val rid: String, val kind: String, val todoId: String, val atMs: Long, val detail: String = "")

    private val waiting = LinkedHashMap<String, Ask>()

    /** The way out, replaced in tests. */
    internal var carry: (Context, JSONObject, () -> Unit) -> Unit = PhoneBridge::askTodo
    internal var clock: () -> Long = { android.os.SystemClock.elapsedRealtime() }

    /** The page of [id] is open: what is known of another one goes. */
    fun open(context: Context, id: String) {
        app = context.applicationContext
        val old = !prefs().getBoolean(PREF_HAS, false)
        _open.update { if (it.id == id) it else TodoOpen(id, old = old) }
    }

    private var app: Context? = null

    private fun prefs() = app!!.getSharedPreferences("todo_link", Context.MODE_PRIVATE)

    /** Remembered, so the next to-do opens at once as the Machine shows it: no page that changes under a finger. */
    private fun remember(has: Boolean) {
        if (app != null && prefs().getBoolean(PREF_HAS, false) != has) prefs().edit().putBoolean(PREF_HAS, has).apply()
    }

    private const val PREF_HAS = "machine_has_pages"

    /** The page is closed. An ask on its way may still answer; nobody hears it. */
    fun close() {
        synchronized(waiting) { waiting.clear() }
        _open.value = TodoOpen()
    }

    private fun ask(context: Context, kind: String, detail: String = "", args: Map<String, String> = emptyMap()): Boolean {
        val id = _open.value.id.ifEmpty { return false }
        val now = clock()
        val rid = "wear-" + UUID.randomUUID().toString().replace("-", "").take(16)
        synchronized(waiting) {
            waiting.values.removeAll { now - it.atMs > WAIT_MS }
            if (waiting.values.any { it.kind == kind }) return false // one at a time: the next look gets the newest
            waiting[rid] = Ask(rid, kind, id, now, detail)
        }
        val body = JSONObject().put("rid", rid).put("kind", kind).put("id", id).put("pairing", WatchStore.currentPairing())
        for ((k, v) in args) body.put(k, v)
        carry(context, body) { lost(rid, WHY_AWAY) }
        return true
    }

    fun look(context: Context) = ask(context, "open")

    fun lookChat(context: Context) = ask(context, "chat", args = mapOf("cursor" to _open.value.chat?.cursor.orEmpty()))

    /** One press: do, retry, done, snooze ([option]) or reject. */
    fun press(context: Context, what: String, option: String = "") {
        if (_open.value.pressed.isNotEmpty()) return
        val args = mapOf("do" to what, "decision_id" to pressId("$what $option")) + tells(context) + if (option.isEmpty()) emptyMap() else mapOf("option" to option)
        val before = _open.value
        _open.update { it.copy(pressed = what, why = "") } // first: the answer may be faster than this line
        if (!ask(context, "act", what, args)) _open.value = before
    }

    /** A message in its chat; false while the last one is still on its way. */
    fun say(context: Context, text: String): Boolean {
        val said = text.trim().take(WatchProtocol.ADD_TEXT_MAX)
        if (said.isEmpty() || _open.value.pressed.isNotEmpty()) return false
        val before = _open.value
        _open.update { it.copy(pressed = "say", said = said, why = "") }
        return ask(context, "act", "say", mapOf("do" to "say", "text" to said, "decision_id" to pressId("say $said")) + tells(context)).also { if (!it) _open.value = before }
    }

    /** The phone then leaves saying how it ended to this watch ([RunEnd]). */
    private fun tells(context: Context) = if (RunEnd.canTell(context)) mapOf("tells" to "1") else emptyMap()

    /** The whole draft was on the screen, to its last line, long enough to read ([ReadGate]). */
    fun seen(context: Context, draft: TodoDraft) = ask(context, "seen", draft.key, mapOf("revision" to draft.revision, "digest" to draft.digest))

    /** Send, for a draft that was read here. Pressed again after a lost answer it is the same send, by its id. */
    fun send(context: Context, draft: TodoDraft) {
        val now = _open.value
        if (draft.key !in now.read || now.send?.undoUntilMs ?: 0L > 0L && now.send?.draft?.key == draft.key && now.send?.undone == false) return
        val approval = now.send?.takeIf { it.draft.key == draft.key && !it.undone }?.approval ?: newId()
        _open.update { it.copy(send = TodoSend(draft, approval), pressed = "send", why = "") }
        if (!ask(context, "send", approval, mapOf("revision" to draft.revision, "digest" to draft.digest, "approval" to approval))) _open.value = now
    }

    fun undo(context: Context) {
        val send = _open.value.send ?: return
        ask(context, "undo", send.approval, mapOf("approval" to send.approval))
    }

    /** The same press again after a lost answer keeps its id, so the Machine counts it once. */
    private var last: Pair<String, String>? = null

    private fun pressId(press: String): String {
        val key = _open.value.id + " " + press
        return (last?.takeIf { it.first == key } ?: (key to newId())).also { last = it }.second
    }

    private fun newId() = "wear-" + UUID.randomUUID().toString().replace("-", "").take(20)

    private fun lost(rid: String, why: String) {
        val ask = synchronized(waiting) { waiting.remove(rid) } ?: return
        fail(ask, why)
    }

    /** Presses whose answer never came: say so instead of waiting on. */
    fun expire() {
        val now = clock()
        val late = synchronized(waiting) { waiting.values.filter { now - it.atMs > WAIT_MS }.also { l -> l.forEach { waiting.remove(it.rid) } } }
        for (ask in late) if (ask.kind == "open" && _open.value.detail == null && _open.value.old) _open.update { it.copy(sureOld = true) } else fail(ask, WHY_REACH) // a phone app from before this never answers
    }

    private fun fail(ask: Ask, why: String) = _open.update { now ->
        when {
            now.id != ask.todoId -> now
            why == "old" -> now.copy(old = true, sureOld = true, pressed = "", said = "").also { remember(false) }
            ask.kind == "send" -> now.copy(pressed = "", why = why.takeIf { it != WHY_REACH } ?: SENT_UNSURE)
            ask.kind == "act" -> now.copy(pressed = "", why = why) // what was said stays, to say again
            ask.kind == "undo" -> now.copy(why = why)
            else -> if (now.detail == null && !now.old) now.copy(why = why) else now // the next look tries again by itself
        }
    }

    /** The phone's answer; true when the to-do it is about is off the list now (its page closes). */
    fun onAnswer(json: JSONObject) {
        val ask = synchronized(waiting) { waiting.remove(json.optString("rid", "")) } ?: return
        if (!json.optBoolean("ok", false)) return fail(ask, json.optString("why", WHY_REACH))
        val body = json.optJSONObject("body") ?: JSONObject()
        if (ask.kind == "act") last = null
        if (ask.kind == "act" && ask.detail !in GOING) RunEnd.started(ask.todoId)
        if (ask.kind == "open") remember(true)
        // A look asked before the press shows how it was: it must not take back what the press did
        if (ask.kind in setOf("act", "send", "undo")) synchronized(waiting) { waiting.values.removeAll { it.kind == "open" || it.kind == "chat" } }
        _open.update { now ->
            if (now.id != ask.todoId) now else when (ask.kind) {
                "open" -> now.copy(old = false, detail = detail(body), why = if (now.detail == null) "" else now.why)
                "chat" -> chat(body, now.chat).let { c -> now.copy(chat = c, said = if (now.pressed.isEmpty() && now.why.isEmpty() && !body.optBoolean("unchanged")) "" else now.said) }
                "act" -> now.copy(pressed = "", why = "", gone = ask.detail in GOING, detail = now.detail?.let { if (ask.detail in GOING) it else it.copy(lead = TodoLead.WORKING, drafts = emptyList(), question = "") })
                "seen" -> if (body.optBoolean("ok")) now.copy(read = now.read + ask.detail) else now.copy(why = WHY_CHANGED)
                "send" -> when (body.optString("status")) {
                    "queued", "duplicate" -> now.copy(pressed = "", send = now.send?.copy(undoUntilMs = clock() + body.optInt("seconds", 0) * 1000L))
                    else -> now.copy(pressed = "", send = null, why = WHY_CHANGED, read = emptySet())
                }
                "undo" -> now.copy(send = now.send?.copy(undone = true, undoUntilMs = 0L), why = "")
                else -> now
            }
        }
        val now = _open.value
        if (ask.kind == "open" && now.id == ask.todoId && now.pressed.isEmpty()) app?.let { RunEnd.looked(it, now.id, working = now.detail?.lead == TodoLead.WORKING) }
    }

    private val GOING = setOf("done", "snooze", "reject")

    val TodoDraft.key: String get() = "$revision/$digest"

    internal fun detail(o: JSONObject): TodoDetail {
        val lead = o.optJSONObject("lead") ?: JSONObject()
        val working = o.optJSONObject("working") ?: JSONObject()
        val sending = o.optJSONObject("sending") ?: JSONObject()
        return TodoDetail(
            title = o.optString("title"), about = o.optString("about"), due = o.optString("due"),
            lead = TodoLead.entries.firstOrNull { it.name.equals(lead.optString("kind"), ignoreCase = true) } ?: TodoLead.PHONE,
            leadLabel = lead.optString("label"), drafts = objects(o, "drafts").map(::draft),
            snooze = objects(o, "snooze").map { it.optString("option") to it.optString("label") },
            done = o.optBoolean("done"), reject = o.optString("reject"), look = working.optString("sees").ifEmpty { working.optString("look") }, step = working.optString("step"),
            question = o.optString("question"), sending = sending.optString("state"), sendingWhy = sending.optString("why"),
            writes = lead.optBoolean("writes"), add = working.optString("add"), phoneFor = lead.optString("what"), mood = o.optString("mood"),
        )
    }

    private fun draft(o: JSONObject) = TodoDraft(
        revision = o.optString("revision"), digest = o.optString("digest"), label = o.optString("label"), via = o.optString("via"),
        to = strings(o, "to"), cc = strings(o, "cc"), bcc = strings(o, "bcc"), subject = o.optString("subject"), text = o.optString("text"),
        files = strings(o, "files"), also = strings(o, "also"), long = o.optBoolean("long") || !o.has("text"),
    )

    internal fun chat(o: JSONObject, before: TodoChat?): TodoChat {
        val now = TodoChat(
            lines = objects(o, "items").map { TodoLine(it.optString("kind"), it.optString("text"), it.optString("from"), it.optBoolean("mine")) },
            active = o.optBoolean("active"), live = o.optString("live"), step = o.optString("step"), cursor = o.optString("cursor"),
            unavailable = o.optBoolean("unavailable"), more = o.optBoolean("more"),
        )
        return if (o.optBoolean("unchanged") && before != null) now.copy(lines = before.lines, more = before.more) else now
    }

    private fun objects(o: JSONObject, name: String) = (o.optJSONArray(name) ?: JSONArray()).let { a -> (0 until a.length()).mapNotNull(a::optJSONObject) }
    private fun strings(o: JSONObject, name: String) = (o.optJSONArray(name) ?: JSONArray()).let { a -> (0 until a.length()).map { a.optString(it) } }
}

/**
 * Whether a draft was read: its first and its last line were both on the screen, and the screen showed it for a moment,
 * by the same rule as on the dashboard (todos-chat-talk.js). Counted only while the owner can see it.
 */
class ReadGate(private val needMs: Long = 1_500L) {
    private var top = false
    private var end = false
    private var shownMs = 0L

    fun look(topVisible: Boolean, endVisible: Boolean, forMs: Long): Boolean {
        top = top || topVisible
        end = end || endVisible
        shownMs += forMs.coerceAtLeast(0L)
        return read
    }

    val read: Boolean get() = top && end && shownMs >= needMs
}
