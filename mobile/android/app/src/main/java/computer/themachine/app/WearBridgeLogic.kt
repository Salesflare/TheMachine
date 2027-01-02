package computer.themachine.app

/**
 * Pure Kotlin logic for the phone's Wear OS bridge (WearBridgeService, WearSync), kept free of Android so JVM unit
 * tests run it directly (WearBridgeLogicTest).
 *
 * Security and privacy invariants:
 * - The watch never holds Machine credentials or Machine URLs. The phone talks to the saved Machine with its existing
 *   sign-in (WearMachineClient / NotificationActions).
 * - Everything the watch queues (Mark done, Snooze, meeting recordings) carries the pairing it was made under: an
 *   opaque id of the Machine the phone was signed in to then. It only ever goes to that Machine; after a switch the
 *   phone refuses it as "dropped", deletes its own copy, and the watch drops its copy with a short note.
 * - What waits on the watch while the phone is away is only Mark done, Snooze, a new to-do and recordings. A to-do's page
 *   (handleTodo: its text, its chat, Do it, a message, a draft) works only live, one press at a time, through six
 *   named actions of the Machine (TODO_CALLS), which decides itself what that to-do offers.
 * - A draft goes only by wear_send: the Machine sends that exact text only when the watch showed it to its end before
 *   (wear_draft_seen), and holds it for Undo. The phone passes on the draft's own marks and never makes them up.
 * - A to-do's text, chat and drafts pass through; the phone keeps none of it for the watch.
 * - Audio chunks from the watch are deleted from phone storage as soon as the Machine confirms receipt, and the phone
 *   sends an ack so the watch deletes its copy too. A recording waiting to upload is never deleted by time: only once
 *   sent, when the owner discards it on the watch, on sign-out, or after a Machine switch.
 * - The phone's own meeting recordings (PhoneRecorderService) go the same way: the same store, upload, deletion and
 *   finish, with no watch to answer.
 * - Background refreshes from the phone are throttled to at most once every 15 minutes unless forced by a push wakeup
 *   or an explicit action.
 */
class WearBridgeLogic(
    private val machine: MachineClient,
    private val audio: AudioStore,
    private val watch: WatchReply,
    private val clock: () -> Long = { System.currentTimeMillis() },
    /** A watch's AAC chunk (ADTS frames) as WAV for the Machine, or null when it doesn't decode (WearAac.toWav). */
    private val decodeAac: (ByteArray) -> ByteArray? = { null },
    /** The watch started a run of this to-do and will say itself how it ended (WearSync.tell). */
    private val onStarted: (String) -> Unit = {},
    /** A Talk goes on over the link: the list waits until it ends (it is sent then, WearTalkSessionManager). */
    private val talking: () -> Boolean = { false },
) {
    interface MachineClient {
        fun signedIn(): Boolean
        /** Opaque id of the Machine the phone is signed in to now ("" when none). */
        fun pairing(): String
        /** [pinnedTo]: a recording's pairing; the request goes only to that Machine, else Answer(0, null) and it waits. */
        fun act(action: String, args: Map<String, Any?>, uploadHeader: String? = null, timeoutMs: Int = 20_000, pinnedTo: String? = null): Answer
        fun decide(body: String): Answer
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
        /** Record which pairing a session was made under (first one wins). */
        fun bind(sessionId: String, pairing: String)
        fun pairingOf(sessionId: String): String
        /** The calendar meeting the phone offered this recording for (RecordOffer), or null. */
        fun eventOf(sessionId: String): Long? = null
    }

    interface WatchReply {
        fun send(nodeId: String, path: String, payload: Map<String, Any?>)
        fun pushTodos(snapshot: TodoSnapshot)
    }

    data class Answer(val status: Int, val body: Map<String, Any?>?)

    data class Segment(val seq: Int, val text: String, val seconds: Double)

    data class PendingFinish(val sessionId: String, val startedAt: String, val endedAt: String, val totalChunks: Int)

    data class TodoItem(
        val id: String, val title: String, val summary: String, val due: String? = null,
        /** The Machine works on it now: what its robot does (read, type or think) and the step in words. */
        val look: String? = null, val step: String = "",
        /** The words of its Do it, when its row alone says so: the watch draws that button before the to-do's page has loaded. */
        val lead: String = "",
        val writes: Boolean = false,
    )

    /** A coming calendar meeting, for the watch's own "What's my next meeting?" (ISO times, as the Machine gave them). */
    data class MeetingItem(val title: String, val at: String, val end: String)

    data class TodoSnapshot(
        val signedIn: Boolean,
        val count: Int,
        val todos: List<TodoItem>,
        val updatedAt: String,
        val pairing: String = "",
        /** How many of them The Machine is preparing right now: the robot on the watch looks busy. */
        val preparing: Int = 0,
        /** Their birthday: he has his party hat on. Only this yes is sent, never the date. */
        val hat: Boolean = false,
        /** Listen all day, the owner's own experiment (wear_listen_all_day on the Machine): the watch offers it only then. */
        val listen: Boolean = false,
        /** null when the Machine didn't say (an older one): the watch then leaves that ask to Talk. */
        val meetings: List<MeetingItem>? = null,
    )

    @Volatile
    private var lastRefreshMs: Long = 0L

    /** What the Machine answered to the last refresh, 0 for nothing (RobotWidget). */
    @Volatile
    var lastStatus = 0
        private set

    /** Refresh "For you" to-dos from the Machine and push them to the watch via DataClient. */
    fun refreshTodos(force: Boolean): Boolean {
        val now = clock()
        if (!force && lastRefreshMs > 0L && now - lastRefreshMs < MIN_REFRESH_MS) return false
        if (!machine.signedIn()) {
            lastRefreshMs = 0L // so the refresh right after signing in goes at once, not up to 15 minutes later
            watch.pushTodos(TodoSnapshot(signedIn = false, count = 0, todos = emptyList(), updatedAt = ""))
            return true
        }
        if (talking()) return false
        val answer = machine.act("wear_todos", emptyMap(), timeoutMs = 15_000)
        lastStatus = answer.status
        if (answer.status != 200 || answer.body == null) return false
        val count = (answer.body["count"] as? Number)?.toInt()?.coerceAtLeast(0) ?: 0
        val updatedAt = answer.body["updated_at"] as? String ?: ""
        val preparing = (answer.body["preparing"] as? Number)?.toInt()?.coerceIn(0, count) ?: 0
        val raw = answer.body["todos"] as? List<*> ?: emptyList<Any?>()
        val items = raw.mapNotNull { entry ->
            val m = entry as? Map<*, *> ?: return@mapNotNull null
            val id = m["id"] as? String ?: return@mapNotNull null
            if (!TODO_ID.matches(id)) return@mapNotNull null
            val title = PushText.clip(m["title"] as? String ?: "", 80)
            if (title.isEmpty()) return@mapNotNull null
            val summary = PushText.clip(m["summary"] as? String ?: "", 120)
            val due = (m["due"] as? String)?.take(10)?.takeIf { it.isNotEmpty() }
            val look = (m["look"] as? String)?.take(10)?.takeIf { it.isNotEmpty() }
            TodoItem(id = id, title = title, summary = summary, due = due, look = look, step = PushText.clip(m["step"] as? String ?: "", 60),
                lead = PushText.clip(m["lead"] as? String ?: "", 40), writes = m["writes"] == true)
        }.take(TODOS_MAX).let(::fitTodos)
        val meetings = (answer.body["meetings"] as? List<*>)?.mapNotNull { entry ->
            val m = entry as? Map<*, *> ?: return@mapNotNull null
            val at = (m["at"] as? String)?.take(40).orEmpty()
            if (at.isEmpty()) return@mapNotNull null
            MeetingItem(title = PushText.clip(m["title"] as? String ?: "", 80), at = at, end = (m["end"] as? String)?.take(40).orEmpty())
        }?.take(MEETINGS_MAX)
        lastRefreshMs = now
        watch.pushTodos(TodoSnapshot(signedIn = true, count = count, todos = items, updatedAt = updatedAt, pairing = machine.pairing(),
            preparing = preparing, hat = answer.body["hat"] == true, listen = answer.body["listen"] == true, meetings = meetings))
        return true
    }

    /** Whether something the watch made under [pairing] may go to the Machine the phone is signed in to now. */
    private fun samePairing(pairing: String?): Boolean {
        val current = machine.pairing()
        return current.isNotEmpty() && pairing == current
    }

    /**
     * Handle Mark done or Snooze from the watch using PushText.decide + NotificationActions' exact decision endpoint.
     * These two may wait on the watch for the phone, so any other action is refused here: the rest is live ([handleTodo]).
     * The ack says what the watch does with its queued copy: ok (done), permanent (refused: drop it and say why),
     * dropped (made for another Machine), or neither (couldn't get through: keep it and try again later, same id).
     */
    fun handleDecide(nodeId: String, payload: Map<String, Any?>) {
        val decisionId = (payload["id"] as? String)?.trim().orEmpty()
        val todoId = (payload["todo_id"] as? String)?.trim().orEmpty()
        val action = (payload["action"] as? String)?.trim().orEmpty()
        fun ack(ok: Boolean, error: String = "", permanent: Boolean = false, dropped: Boolean = false) =
            watch.send(nodeId, PATH_ACTION_ACK, mapOf("id" to decisionId, "ok" to ok, "permanent" to permanent, "dropped" to dropped, "error" to error))
        val body = if (action in ALLOWED_ACTIONS && TODO_ID.matches(todoId) && DECISION_ID.matches(decisionId)) PushText.decide(todoId, action, decisionId) else null
        if (body == null) return ack(false, "Action not allowed on watch.", permanent = true)
        if (!machine.signedIn()) return ack(false, "Sign in on your phone first.")
        if (!samePairing(payload["pairing"] as? String)) return ack(false, dropped = true)
        val answer = machine.decide(body)
        when {
            answer.status == 200 -> {
                ack(true)
                refreshTodos(force = true)
            }
            answer.status == 400 -> ack(false, errorMessage(answer), permanent = true)
            else -> ack(false, errorMessage(answer))
        }
    }

    /**
     * A to-do's page on the watch: one question or one press ([TODO_CALLS]), and one answer with the same rid. Only for the
     * Machine the watch means (pinned, also while the phone switches), only the named arguments, each a short text.
     * why, when it isn't ok: signin, dropped (another Machine), old (a Machine from before this), reach, or what it said.
     */
    fun handleTodo(nodeId: String, payload: Map<String, Any?>) {
        val rid = (payload["rid"] as? String).orEmpty()
        val kind = (payload["kind"] as? String).orEmpty()
        val todoId = (payload["id"] as? String).orEmpty()
        val pairing = payload["pairing"] as? String
        fun answer(ok: Boolean, why: String = "", body: Map<String, Any?>? = null) =
            watch.send(nodeId, PATH_TODO_ANSWER, mapOf("rid" to rid, "kind" to kind, "id" to todoId, "ok" to ok, "why" to why, "body" to body.orEmpty()))
        val call = TODO_CALLS[kind]
        if (!DECISION_ID.matches(rid) || !TODO_ID.matches(todoId) || call == null) return
        if (!machine.signedIn()) return answer(false, "signin")
        if (!samePairing(pairing)) return answer(false, "dropped")
        val args = call.args.mapNotNull { name -> (payload[name] as? String)?.takeIf { it.length <= ADD_TEXT_MAX }?.let { name to it } }.toMap()
        val got = machine.act(call.action, args + ("id" to todoId), timeoutMs = 20_000, pinnedTo = pairing)
        when {
            got.status == 200 && got.body != null -> answer(true, body = got.body)
            got.status == 403 && got.body?.get("error") == NOT_HERE -> answer(false, "old")
            got.status == 401 || got.status == 403 || got.status in 300..399 -> answer(false, "signin")
            got.status == 400 -> answer(false, errorMessage(got))
            else -> answer(false, "reach")
        }
        if (got.status == 200 && args["do"] in STARTS && payload["tells"] == "1") onStarted(todoId)
        if (got.status == 200 && call.changes) refreshTodos(force = true)
    }

    /**
     * Add a to-do by voice on the watch (wear_add): the owner's spoken words, under the watch's own id for this add, so
     * asking again after a lost answer gives the same to-do. Made for another Machine: dropped, as a decide is. The ack
     * (PATH_ADD_ACK) carries the to-do's id and title for the watch's Added, or why not; neither ok nor permanent keeps
     * it queued on the watch for the next try.
     */
    fun handleAdd(nodeId: String, payload: Map<String, Any?>) {
        val addId = (payload["id"] as? String)?.trim().orEmpty()
        val text = (payload["text"] as? String)?.trim().orEmpty()
        fun ack(ok: Boolean, error: String = "", permanent: Boolean = false, dropped: Boolean = false, todo: Map<String, Any?>? = null) =
            watch.send(nodeId, PATH_ADD_ACK, mapOf("id" to addId, "ok" to ok, "permanent" to permanent, "dropped" to dropped, "error" to error,
                "todo_id" to (todo?.get("id") as? String ?: ""), "title" to PushText.clip(todo?.get("title") as? String ?: "", 80)))
        if (!DECISION_ID.matches(addId) || text.isEmpty() || text.length > ADD_TEXT_MAX) return ack(false, "Say it again, a bit shorter.", permanent = true)
        if (!machine.signedIn()) return ack(false, "Sign in on your phone first.")
        if (!samePairing(payload["pairing"] as? String)) return ack(false, dropped = true)
        val answer = machine.act("wear_add", mapOf("id" to addId, "text" to text))
        when {
            answer.status == 200 && TODO_ID.matches(answer.body?.get("id") as? String ?: "") -> {
                ack(true, todo = answer.body)
                refreshTodos(force = true)
            }
            answer.status == 400 -> ack(false, errorMessage(answer), permanent = true)
            else -> ack(false, errorMessage(answer))
        }
    }

    /** Undo on the watch's Added (wear_undo_add): once, while the owner waits; its ack says whether it went. */
    fun handleUndoAdd(nodeId: String, payload: Map<String, Any?>) {
        val addId = (payload["id"] as? String)?.trim().orEmpty()
        fun ack(ok: Boolean, error: String = "") =
            watch.send(nodeId, PATH_ADD_ACK, mapOf("id" to addId, "undo" to true, "ok" to ok, "permanent" to true, "error" to error))
        if (!DECISION_ID.matches(addId)) return ack(false, "Couldn't undo it.")
        if (!machine.signedIn()) return ack(false, "Sign in on your phone first.")
        if (!samePairing(payload["pairing"] as? String)) return ack(false, "Couldn't undo it.")
        val answer = machine.act("wear_undo_add", mapOf("id" to addId))
        if (answer.status == 200) {
            ack(true)
            refreshTodos(force = true)
        } else {
            ack(false, errorMessage(answer))
        }
    }

    /**
     * Handle one streamed audio chunk received over ChannelClient: WAV, or AAC in ADTS frames from a newer watch (a tenth
     * of the bytes over the watch's radio), which the phone decodes to WAV here so the Machine gets what it always did.
     * Returns false only when it should be retried.
     */
    fun handleMeetingChunk(nodeId: String?, pairing: String, sessionId: String, seq: Int, received: ByteArray): Boolean {
        val wavBytes = if (isAdts(received)) decodeAac(received) ?: ByteArray(0) else received
        if (!SESSION_ID.matches(sessionId) || seq !in 0 until MAX_CHUNKS || wavBytes.isEmpty() || wavBytes.size > MAX_CHUNK_BYTES) {
            if (nodeId != null) {
                watch.send(nodeId, PATH_MEETING_ACK, mapOf("session_id" to sessionId, "seq" to seq, "ok" to false, "error" to "Invalid audio chunk."))
            }
            return false
        }
        if (!machine.signedIn()) return false
        if (!samePairing(pairing)) {
            dropSession(nodeId, sessionId)
            return true
        }
        audio.bind(sessionId, pairing)
        val uploaded = synchronized(pieceLock(sessionId, seq)) {
            // The watch sends a piece again until it hears back; one that has its text already only needs that answer
            if (audio.readSegments(sessionId).none { it.seq == seq }) audio.saveChunk(sessionId, seq, wavBytes)
            uploadChunk(nodeId, sessionId, seq)
        }
        if (uploaded && audio.readPendingFinish(sessionId) != null) {
            flushSession(nodeId, sessionId)
        }
        return uploaded
    }

    /** One lock per piece, near enough: as it comes from the watch and in a flush, it may be uploaded by two threads at once. */
    private val pieceLocks = Array(16) { Any() }
    private fun pieceLock(sessionId: String, seq: Int) = pieceLocks[Math.floorMod(31 * sessionId.hashCode() + seq, pieceLocks.size)]

    /**
     * Upload a stored chunk to the Machine; deletes the audio file immediately once confirmed. One upload of a piece at a
     * time: a second one waits, finds the audio gone and only answers the watch.
     */
    fun uploadChunk(nodeId: String?, sessionId: String, seq: Int): Boolean = synchronized(pieceLock(sessionId, seq)) {
        upload(nodeId, sessionId, seq)
    }

    private fun upload(nodeId: String?, sessionId: String, seq: Int): Boolean {
        val bytes = audio.readChunk(sessionId, seq)
        if (bytes == null) {
            if (nodeId != null && audio.readSegments(sessionId).any { it.seq == seq }) ackChunk(nodeId, sessionId, seq)
            return true
        }
        if (!machine.signedIn()) return false
        val encoded = base64(bytes)
        val answer = machine.act(
            "wear_meeting_chunk",
            mapOf("session_id" to sessionId, "seq" to seq, "data" to encoded),
            uploadHeader = "voice",
            timeoutMs = 120_000,
            pinnedTo = audio.pairingOf(sessionId), // a Machine switch mid-upload never sends it to the new one
        )
        if (answer.status == 200 && answer.body?.get("ok") == true) {
            val text = answer.body["text"] as? String ?: ""
            val seconds = (answer.body["seconds"] as? Number)?.toDouble() ?: 0.0
            audio.saveSegment(sessionId, seq, text, seconds)
            audio.deleteChunk(sessionId, seq) // privacy: audio deleted as soon as Machine confirms receipt
            if (nodeId != null) ackChunk(nodeId, sessionId, seq)
            return true
        }
        return false
    }

    private fun ackChunk(nodeId: String, sessionId: String, seq: Int) =
        watch.send(nodeId, PATH_MEETING_ACK, mapOf("session_id" to sessionId, "seq" to seq, "ok" to true, "error" to ""))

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
        if (!machine.signedIn()) return false
        val pairing = payload["pairing"] as? String
        if (!samePairing(pairing)) {
            dropSession(nodeId, sessionId)
            return true
        }
        audio.bind(sessionId, pairing.orEmpty())
        audio.savePendingFinish(sessionId, startedAt, endedAt, totalChunks)
        return flushSession(nodeId, sessionId)
    }

    /** The owner discarded a waiting recording on the watch: the phone's copy goes too. */
    fun handleMeetingDiscard(payload: Map<String, Any?>) {
        val sessionId = (payload["session_id"] as? String)?.trim().orEmpty()
        if (SESSION_ID.matches(sessionId)) audio.clearSession(sessionId)
    }

    /** A recording's notes were saved: its session id and the Machine's answer (PhoneRecorder shows it on the phone). */
    @Volatile
    var meetingDone: ((String, Map<String, Any?>) -> Unit)? = null

    /**
     * Flush any pending audio chunks and finish request for a recording session. One at a time: the phone's recorder,
     * the watch bridge and the retry job may flush the same session together, and a second finish would add the
     * transcript to the meeting twice.
     */
    @Synchronized
    fun flushSession(nodeId: String?, sessionId: String): Boolean {
        if (!machine.signedIn()) return false
        if (!samePairing(audio.pairingOf(sessionId))) {
            dropSession(nodeId, sessionId)
            return true
        }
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
            ) + (if (PhoneRecording.isPhone(sessionId)) mapOf("via" to "phone") else emptyMap()) + // kept as the phone's
                (audio.eventOf(sessionId)?.let { mapOf("event_id" to it) } ?: emptyMap()), // the meeting it was offered for
            uploadHeader = "meeting-notes",
            timeoutMs = 60_000,
            pinnedTo = audio.pairingOf(sessionId),
        )
        if (answer.status == 200 && answer.body?.get("ok") == true) {
            audio.clearSession(sessionId) // all audio and temp text removed once Machine confirms
            val matched = answer.body["matched"] == true
            val title = PushText.clip(answer.body["title"] as? String ?: "", 80)
            val writing = answer.body["writing_notes"] == true
            val empty = answer.body["empty"] == true
            meetingDone?.invoke(sessionId, answer.body)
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
            if (sessionId.startsWith(LISTEN_PREFIX)) audio.clearSession(sessionId) // refused (the experiment is off): gone
            if (nodeId != null) {
                watch.send(nodeId, PATH_MEETING_DONE, mapOf("session_id" to sessionId, "ok" to false, "error" to msg))
            }
        }
        return false
    }

    /** A recording made for another Machine: never sent here; the phone's copy goes and the watch drops its own. */
    private fun dropSession(nodeId: String?, sessionId: String) {
        audio.clearSession(sessionId)
        if (nodeId != null) {
            watch.send(nodeId, PATH_MEETING_DONE, mapOf("session_id" to sessionId, "ok" to false, "dropped" to true, "error" to ""))
        }
    }

    /** Flush all pending recording sessions (called by WearSyncJob when network returns). The phone's own (PhoneRecording) answer no watch. */
    fun flushAllPending(watchNodeIds: List<String>): Boolean {
        var allDone = true
        val replyNode = watchNodeIds.firstOrNull()
        for (sid in audio.allSessions()) {
            if (!flushSession(if (PhoneRecording.isPhone(sid)) null else replyNode, sid)) allDone = false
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
        const val PATH_DECIDE = "/machine/wear/decide"
        const val PATH_ACTION_ACK = "/machine/wear/action/ack"
        const val PATH_ADD = "/machine/wear/add"
        const val PATH_UNDO_ADD = "/machine/wear/add/undo"
        const val PATH_ADD_ACK = "/machine/wear/add/ack"
        const val PATH_TODO = "/machine/wear/todo"
        const val PATH_TODO_ANSWER = "/machine/wear/todo/answer"
        const val PATH_ENDED = "/machine/wear/todo/ended"
        const val PATH_REFRESH = "/machine/wear/refresh"
        const val PATH_MEETING_CHUNK_PREFIX = "/machine/wear/meeting/chunk/"
        const val PATH_MEETING_ACK = "/machine/wear/meeting/ack"
        const val PATH_MEETING_FINISH = "/machine/wear/meeting/finish"
        const val PATH_MEETING_DONE = "/machine/wear/meeting/done"
        const val PATH_MEETING_DISCARD = "/machine/wear/meeting/discard"

        /** A Listen all day piece from the watch (its ListenService); the Machine refuses it while the experiment is off. */
        const val LISTEN_PREFIX = "listen_"

        /** What a to-do's page on the watch may ask: the Machine's action, the arguments passed on, and whether the list changes. */
        class TodoCall(val action: String, val args: List<String> = emptyList(), val changes: Boolean = false)

        val TODO_CALLS = mapOf(
            "open" to TodoCall("wear_todo"),
            "chat" to TodoCall("wear_chat", listOf("cursor")),
            "act" to TodoCall("wear_act", listOf("do", "text", "option", "decision_id"), changes = true),
            "seen" to TodoCall("wear_draft_seen", listOf("revision", "digest")),
            "send" to TodoCall("wear_send", listOf("revision", "digest", "approval"), changes = true),
            "undo" to TodoCall("wear_send_undo", listOf("approval"), changes = true),
        )
        /** The presses on the watch that start a run. */
        private val STARTS = setOf("do", "retry", "say")
        private const val NOT_HERE = "Operation is not available here"

        const val MIN_REFRESH_MS = 15 * 60_000L
        /** The whole For you list in practice (the Machine's wear.TODOS_LIMIT); the watch says how many more there are. */
        const val TODOS_MAX = 100

        /** The Machine's wear.MEETINGS_LIMIT: the next meeting and the ones after it. */
        const val MEETINGS_MAX = 3

        /** What the to-dos may take of their one Data Layer item (at most 100 KB), with room for its other fields. */
        const val TODOS_BYTES = 80_000

        /** The to-dos, in order, that fit [budget] bytes as the watch's JSON: long titles end the list early, never past the limit. */
        fun fitTodos(items: List<TodoItem>, budget: Int = TODOS_BYTES): List<TodoItem> {
            var used = 0
            return items.takeWhile { item ->
                used += 64 + listOf(item.id, item.title, item.summary, item.due.orEmpty(), item.look.orEmpty(), item.step, item.lead).sumOf { text ->
                    text.toByteArray(Charsets.UTF_8).size + text.count { it == '"' || it == '\\' || it == '/' || it < ' ' } * 5 // escaped, at most 6 bytes
                }
                used <= budget
            }
        }
        const val ADD_TEXT_MAX = 2000 // New to-do's own limit
        const val MAX_CHUNKS = 245
        const val MAX_CHUNK_BYTES = 4 * 1024 * 1024

        /** What may wait on the watch and go later: never Send or Do it, which act on what is seen at that moment. */
        val ALLOWED_ACTIONS = setOf("done", "snooze")
        val TODO_ID = Regex("[a-f0-9]{16}")
        val DECISION_ID = Regex("wear-[A-Za-z0-9-]{4,59}")
        val SESSION_ID = Regex("[A-Za-z0-9_-]{8,64}")
        val PAIRING = Regex("[a-f0-9]{16}")

        /** The pairing id of a saved Machine address: opaque to the watch, the same for the same address. */
        fun pairingOf(machineUrl: String?): String {
            if (machineUrl.isNullOrEmpty()) return ""
            val digest = java.security.MessageDigest.getInstance("SHA-256").digest(machineUrl.toByteArray(Charsets.UTF_8))
            return digest.take(8).joinToString("") { "%02x".format(it) }
        }

        /** Parse "/machine/wear/meeting/chunk/<pairing>/<sessionId>/<seq>", or null if malformed. */
        fun parseChunkPath(path: String): Triple<String, String, Int>? {
            if (!path.startsWith(PATH_MEETING_CHUNK_PREFIX)) return null
            val parts = path.removePrefix(PATH_MEETING_CHUNK_PREFIX).split("/")
            if (parts.size != 3) return null
            val (pairing, sessionId) = parts
            val seq = parts[2].toIntOrNull() ?: return null
            if (!PAIRING.matches(pairing) || !SESSION_ID.matches(sessionId) || seq !in 0 until MAX_CHUNKS) return null
            return Triple(pairing, sessionId, seq)
        }

        /** An ADTS AAC stream (a sync word at the start), as a newer watch sends its chunks; WAV starts with RIFF. */
        fun isAdts(bytes: ByteArray): Boolean =
            bytes.size >= 7 && bytes[0] == 0xFF.toByte() && (bytes[1].toInt() and 0xF6) == 0xF0

        /** Each ADTS frame's place (its 7-byte header included: no CRC, as the watch writes them) in [bytes], or null otherwise. */
        fun adtsFrames(bytes: ByteArray): List<IntRange>? {
            val frames = mutableListOf<IntRange>()
            var at = 0
            while (at < bytes.size) {
                if (bytes.size - at < 7 || bytes[at] != 0xFF.toByte() || (bytes[at + 1].toInt() and 0xF7) != 0xF1) return null
                val length = ((bytes[at + 3].toInt() and 0x03) shl 11) or ((bytes[at + 4].toInt() and 0xFF) shl 3) or ((bytes[at + 5].toInt() and 0xE0) shr 5)
                if (length < 7 || at + length > bytes.size) return null
                frames += at until at + length
                at += length
            }
            return frames.ifEmpty { null }
        }

        private const val B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

        /** Standard Base64 with padding: java.util.Base64 needs Android 8 and this app runs from 7 (minSdk 24). */
        internal fun base64(bytes: ByteArray): String {
            val out = StringBuilder((bytes.size + 2) / 3 * 4)
            var i = 0
            while (i < bytes.size) {
                val n = bytes.size - i
                val b = ((bytes[i].toInt() and 0xFF) shl 16) or
                    ((if (n > 1) bytes[i + 1].toInt() and 0xFF else 0) shl 8) or
                    (if (n > 2) bytes[i + 2].toInt() and 0xFF else 0)
                out.append(B64[b shr 18 and 63]).append(B64[b shr 12 and 63])
                out.append(if (n > 1) B64[b shr 6 and 63] else '=').append(if (n > 2) B64[b and 63] else '=')
                i += 3
            }
            return out.toString()
        }

        private fun errorMessage(answer: Answer): String {
            val err = answer.body?.get("error") as? String ?: ""
            return when {
                answer.status == 403 && err == NOT_HERE -> "Update your Machine for this."
                answer.status == 400 && err.isNotEmpty() -> PushText.clip(err, 120)
                answer.status == 401 || answer.status == 403 || answer.status in 300..399 -> "Sign in on your phone first."
                else -> "Couldn't reach your Machine."
            }
        }
    }
}
