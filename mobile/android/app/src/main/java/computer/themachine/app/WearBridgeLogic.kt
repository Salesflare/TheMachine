package computer.themachine.app

import java.util.Base64

/**
 * Pure Kotlin logic for the phone's Wear OS bridge (WearBridgeService, WearSync), kept free of Android so JVM unit
 * tests run it directly (WearBridgeLogicTest).
 *
 * Security and privacy invariants:
 * - The watch never holds Machine credentials or Machine URLs. The phone talks to the saved Machine with its existing
 *   sign-in (WearMachineClient / NotificationActions).
 * - Watch to-do actions only allow "done" and "snooze" (never "prepare", "accept", "send" or "confirm").
 * - Audio chunks from the watch are deleted from phone storage as soon as the Machine confirms receipt, and the phone
 *   sends an ack so the watch deletes its copy too.
 * - Background refreshes from the phone are throttled to at most once every 15 minutes unless forced by a push wakeup
 *   or an explicit action.
 */
class WearBridgeLogic(
    private val machine: MachineClient,
    private val audio: AudioStore,
    private val watch: WatchReply,
    private val clock: () -> Long = { System.currentTimeMillis() },
) {
    interface MachineClient {
        fun signedIn(): Boolean
        fun act(action: String, args: Map<String, Any?>, uploadHeader: String? = null, timeoutMs: Int = 20_000): Answer
        fun decide(body: String): Boolean
    }

    interface AudioStore {
        fun saveChunk(sessionId: String, seq: Int, bytes: ByteArray)
        fun readChunk(sessionId: String, seq: Int): ByteArray?
        fun deleteChunk(sessionId: String, seq: Int)
        fun saveSegment(sessionId: String, seq: Int, text: String, seconds: Double)
        fun readSegments(sessionId: String): List<Segment>
        fun pendingChunks(sessionId: String): List<Int>
        fun savePendingFinish(sessionId: String, startedAt: String, endedAt: String, totalChunks: Int)
        fun readPendingFinish(sessionId: String): PendingFinish?
        fun allSessions(): List<String>
        fun clearSession(sessionId: String)
        fun pruneStale(nowMs: Long)
    }

    interface WatchReply {
        fun send(nodeId: String, path: String, payload: Map<String, Any?>)
        fun pushTodos(snapshot: TodoSnapshot)
    }

    data class Answer(val status: Int, val body: Map<String, Any?>?)

    data class Segment(val seq: Int, val text: String, val seconds: Double)

    data class PendingFinish(val sessionId: String, val startedAt: String, val endedAt: String, val totalChunks: Int)

    data class TodoItem(val id: String, val title: String, val summary: String, val due: String? = null)

    data class TodoSnapshot(
        val signedIn: Boolean,
        val count: Int,
        val todos: List<TodoItem>,
        val updatedAt: String,
    )

    @Volatile
    private var lastRefreshMs: Long = 0L

    /** Refresh "For you" to-dos from the Machine and push them to the watch via DataClient. */
    fun refreshTodos(force: Boolean): Boolean {
        val now = clock()
        if (!force && lastRefreshMs > 0L && now - lastRefreshMs < MIN_REFRESH_MS) return false
        if (!machine.signedIn()) {
            lastRefreshMs = now
            watch.pushTodos(TodoSnapshot(signedIn = false, count = 0, todos = emptyList(), updatedAt = ""))
            return true
        }
        val answer = machine.act("wear_todos", emptyMap(), timeoutMs = 15_000)
        if (answer.status != 200 || answer.body == null) return false
        val count = (answer.body["count"] as? Number)?.toInt()?.coerceAtLeast(0) ?: 0
        val updatedAt = answer.body["updated_at"] as? String ?: ""
        val raw = answer.body["todos"] as? List<*> ?: emptyList<Any?>()
        val items = raw.mapNotNull { entry ->
            val m = entry as? Map<*, *> ?: return@mapNotNull null
            val id = m["id"] as? String ?: return@mapNotNull null
            if (!TODO_ID.matches(id)) return@mapNotNull null
            val title = PushText.clip(m["title"] as? String ?: "", 80)
            if (title.isEmpty()) return@mapNotNull null
            val summary = PushText.clip(m["summary"] as? String ?: "", 120)
            val due = (m["due"] as? String)?.take(10)?.takeIf { it.isNotEmpty() }
            TodoItem(id = id, title = title, summary = summary, due = due)
        }.take(TODOS_MAX)
        lastRefreshMs = now
        watch.pushTodos(TodoSnapshot(signedIn = true, count = count, todos = items, updatedAt = updatedAt))
        return true
    }

    /** Handle one press to talk from the watch: send spoken text to the Machine's wear_talk action. */
    fun handleTalk(nodeId: String, payload: Map<String, Any?>) {
        val reqId = (payload["id"] as? String)?.take(64).orEmpty()
        val text = (payload["text"] as? String)?.trim().orEmpty().take(TALK_MAX_CHARS)
        val before = (payload["before"] as? List<*>)?.mapNotNull { (it as? String)?.trim()?.take(300) }?.filter { it.isNotEmpty() }?.take(3).orEmpty()
        if (text.isEmpty()) {
            watch.send(nodeId, PATH_TALK_REPLY, mapOf("id" to reqId, "ok" to false, "error" to "Say something first."))
            return
        }
        if (!machine.signedIn()) {
            watch.send(nodeId, PATH_TALK_REPLY, mapOf("id" to reqId, "ok" to false, "error" to "Sign in on your phone first."))
            return
        }
        val args = mutableMapOf<String, Any?>("text" to text)
        if (before.isNotEmpty()) args["before"] = before
        val answer = machine.act("wear_talk", args, timeoutMs = 60_000)
        if (answer.status == 200 && answer.body != null) {
            val kind = answer.body["kind"] as? String ?: "chat"
            val reply = PushText.clip(answer.body["reply"] as? String ?: "", 400)
            val title = PushText.clip(answer.body["title"] as? String ?: "", 80)
            val todoId = answer.body["id"] as? String ?: ""
            watch.send(
                nodeId,
                PATH_TALK_REPLY,
                mapOf(
                    "id" to reqId,
                    "ok" to true,
                    "kind" to kind,
                    "reply" to reply,
                    "title" to title,
                    "todo_id" to todoId,
                ),
            )
            if (kind == "todo") refreshTodos(force = true)
            return
        }
        watch.send(nodeId, PATH_TALK_REPLY, mapOf("id" to reqId, "ok" to false, "error" to errorMessage(answer)))
    }

    /**
     * Handle Mark done or Snooze from the watch using PushText.decide + NotificationActions' exact decision endpoint.
     * Refuses Send, Do it (prepare/accept) or any other action: those stay on phone/desktop.
     */
    fun handleDecide(nodeId: String, payload: Map<String, Any?>) {
        val decisionId = (payload["id"] as? String)?.trim().orEmpty()
        val todoId = (payload["todo_id"] as? String)?.trim().orEmpty()
        val action = (payload["action"] as? String)?.trim().orEmpty()
        if (action !in ALLOWED_ACTIONS || !TODO_ID.matches(todoId) || !DECISION_ID.matches(decisionId)) {
            watch.send(nodeId, PATH_ACTION_ACK, mapOf("id" to decisionId, "ok" to false, "error" to "Action not allowed on watch."))
            return
        }
        if (!machine.signedIn()) {
            watch.send(nodeId, PATH_ACTION_ACK, mapOf("id" to decisionId, "ok" to false, "error" to "Sign in on your phone first."))
            return
        }
        val body = PushText.decide(todoId, action, decisionId)
        if (body == null) {
            watch.send(nodeId, PATH_ACTION_ACK, mapOf("id" to decisionId, "ok" to false, "error" to "Invalid action."))
            return
        }
        val ok = machine.decide(body)
        watch.send(
            nodeId,
            PATH_ACTION_ACK,
            mapOf("id" to decisionId, "ok" to ok, "error" to if (ok) "" else "Couldn't reach your Machine."),
        )
        if (ok) refreshTodos(force = true)
    }

    /** Handle one streamed WAV audio chunk received over ChannelClient. Returns true if confirmed by the Machine. */
    fun handleMeetingChunk(nodeId: String?, sessionId: String, seq: Int, wavBytes: ByteArray): Boolean {
        if (!SESSION_ID.matches(sessionId) || seq !in 0 until MAX_CHUNKS || wavBytes.isEmpty() || wavBytes.size > MAX_CHUNK_BYTES) {
            if (nodeId != null) {
                watch.send(nodeId, PATH_MEETING_ACK, mapOf("session_id" to sessionId, "seq" to seq, "ok" to false, "error" to "Invalid audio chunk."))
            }
            return false
        }
        audio.saveChunk(sessionId, seq, wavBytes)
        val uploaded = uploadChunk(nodeId, sessionId, seq)
        if (uploaded && audio.readPendingFinish(sessionId) != null) {
            flushSession(nodeId, sessionId)
        }
        return uploaded
    }

    /** Upload a stored chunk to the Machine; deletes the audio file immediately once confirmed. */
    fun uploadChunk(nodeId: String?, sessionId: String, seq: Int): Boolean {
        val bytes = audio.readChunk(sessionId, seq) ?: return true
        if (!machine.signedIn()) return false
        val encoded = Base64.getEncoder().encodeToString(bytes)
        val answer = machine.act(
            "wear_meeting_chunk",
            mapOf("session_id" to sessionId, "seq" to seq, "data" to encoded),
            uploadHeader = "voice",
            timeoutMs = 120_000,
        )
        if (answer.status == 200 && answer.body?.get("ok") == true) {
            val text = answer.body["text"] as? String ?: ""
            val seconds = (answer.body["seconds"] as? Number)?.toDouble() ?: 0.0
            audio.saveSegment(sessionId, seq, text, seconds)
            audio.deleteChunk(sessionId, seq) // privacy: audio deleted as soon as Machine confirms receipt
            if (nodeId != null) {
                watch.send(nodeId, PATH_MEETING_ACK, mapOf("session_id" to sessionId, "seq" to seq, "ok" to true, "error" to ""))
            }
            return true
        }
        return false
    }

    /** Handle meeting recording completion from the watch. */
    fun handleMeetingFinish(nodeId: String?, payload: Map<String, Any?>): Boolean {
        val sessionId = (payload["session_id"] as? String)?.trim().orEmpty()
        val startedAt = (payload["started_at"] as? String)?.trim().orEmpty()
        val endedAt = (payload["ended_at"] as? String)?.trim().orEmpty()
        val totalChunks = (payload["chunks"] as? Number)?.toInt()?.coerceIn(0, MAX_CHUNKS) ?: 0
        if (!SESSION_ID.matches(sessionId)) {
            if (nodeId != null) {
                watch.send(nodeId, PATH_MEETING_DONE, mapOf("session_id" to sessionId, "ok" to false, "error" to "Invalid session."))
            }
            return false
        }
        audio.savePendingFinish(sessionId, startedAt, endedAt, totalChunks)
        return flushSession(nodeId, sessionId)
    }

    /** Flush any pending audio chunks and finish request for a recording session. */
    fun flushSession(nodeId: String?, sessionId: String): Boolean {
        if (!machine.signedIn()) return false
        for (seq in audio.pendingChunks(sessionId)) {
            if (!uploadChunk(nodeId, sessionId, seq)) return false
        }
        val pending = audio.readPendingFinish(sessionId) ?: return true
        val segList = audio.readSegments(sessionId)
        if (pending.totalChunks > 0 && segList.size < pending.totalChunks) return false
        val segments = segList.map {
            mapOf("seq" to it.seq, "text" to it.text, "seconds" to it.seconds)
        }
        val answer = machine.act(
            "wear_meeting_finish",
            mapOf(
                "session_id" to sessionId,
                "started_at" to pending.startedAt,
                "ended_at" to pending.endedAt,
                "segments" to segments,
            ),
            uploadHeader = "meeting-notes",
            timeoutMs = 60_000,
        )
        if (answer.status == 200 && answer.body?.get("ok") == true) {
            audio.clearSession(sessionId) // all audio and temp text removed once Machine confirms
            val matched = answer.body["matched"] == true
            val title = PushText.clip(answer.body["title"] as? String ?: "", 80)
            val writing = answer.body["writing_notes"] == true
            val empty = answer.body["empty"] == true
            if (nodeId != null) {
                watch.send(
                    nodeId,
                    PATH_MEETING_DONE,
                    mapOf(
                        "session_id" to sessionId,
                        "ok" to true,
                        "matched" to matched,
                        "title" to title,
                        "writing_notes" to writing,
                        "empty" to empty,
                        "error" to "",
                    ),
                )
            }
            return true
        }
        if (answer.status == 400 || answer.status == 403) {
            val msg = errorMessage(answer)
            if (nodeId != null) {
                watch.send(nodeId, PATH_MEETING_DONE, mapOf("session_id" to sessionId, "ok" to false, "error" to msg))
            }
        }
        return false
    }

    /** Flush all pending recording sessions (called by WearSyncJob when network returns). */
    fun flushAllPending(watchNodeIds: List<String>): Boolean {
        audio.pruneStale(clock())
        var allDone = true
        val replyNode = watchNodeIds.firstOrNull()
        for (sid in audio.allSessions()) {
            if (!flushSession(replyNode, sid)) allDone = false
        }
        return allDone
    }

    /** Sign-out on the phone: clear all pending watch audio and push signed-out state to watch. */
    fun onSignedOut() {
        for (sid in audio.allSessions()) audio.clearSession(sid)
        lastRefreshMs = 0L
        watch.pushTodos(TodoSnapshot(signedIn = false, count = 0, todos = emptyList(), updatedAt = ""))
    }

    companion object {
        const val CAPABILITY_PHONE = "machine_phone"
        const val CAPABILITY_WATCH = "machine_watch"

        const val DATA_TODOS = "/machine/todos"
        const val PATH_TALK = "/machine/wear/talk"
        const val PATH_TALK_REPLY = "/machine/wear/talk/reply"
        const val PATH_DECIDE = "/machine/wear/decide"
        const val PATH_ACTION_ACK = "/machine/wear/action/ack"
        const val PATH_REFRESH = "/machine/wear/refresh"
        const val PATH_MEETING_CHUNK_PREFIX = "/machine/wear/meeting/chunk/"
        const val PATH_MEETING_ACK = "/machine/wear/meeting/ack"
        const val PATH_MEETING_FINISH = "/machine/wear/meeting/finish"
        const val PATH_MEETING_DONE = "/machine/wear/meeting/done"

        const val MIN_REFRESH_MS = 15 * 60_000L
        const val TODOS_MAX = 10
        const val TALK_MAX_CHARS = 2000
        const val MAX_CHUNKS = 245
        const val MAX_CHUNK_BYTES = 4 * 1024 * 1024
        const val STALE_SESSION_MS = 24 * 3_600_000L

        /** Watch only ever Marks done or Snoozes; never Send or Do it. */
        val ALLOWED_ACTIONS = setOf("done", "snooze")
        val TODO_ID = Regex("[a-f0-9]{16}")
        val DECISION_ID = Regex("wear-[A-Za-z0-9-]{4,59}")
        val SESSION_ID = Regex("[A-Za-z0-9_-]{8,64}")

        /** Parse "/machine/wear/meeting/chunk/<sessionId>/<seq>", or null if malformed. */
        fun parseChunkPath(path: String): Pair<String, Int>? {
            if (!path.startsWith(PATH_MEETING_CHUNK_PREFIX)) return null
            val parts = path.removePrefix(PATH_MEETING_CHUNK_PREFIX).split("/")
            if (parts.size != 2) return null
            val sessionId = parts[0]
            val seq = parts[1].toIntOrNull() ?: return null
            if (!SESSION_ID.matches(sessionId) || seq !in 0 until MAX_CHUNKS) return null
            return sessionId to seq
        }

        private fun errorMessage(answer: Answer): String {
            val err = answer.body?.get("error") as? String ?: ""
            return when {
                answer.status == 403 && err == "Operation is not available here" -> "Update your Machine for this."
                answer.status == 400 && err.isNotEmpty() -> PushText.clip(err, 120)
                answer.status == 401 || answer.status == 403 || answer.status in 300..399 -> "Sign in on your phone first."
                else -> "Couldn't reach your Machine."
            }
        }
    }
}
