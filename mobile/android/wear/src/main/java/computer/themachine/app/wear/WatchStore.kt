package computer.themachine.app.wear

import android.content.Context
import java.io.File
import java.nio.charset.StandardCharsets
import java.time.Instant
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import org.json.JSONArray
import org.json.JSONObject

/**
 * Private watch-side store under noBackupFilesDir:
 * - Caches the latest "For you" to-dos pushed from the phone app via DataClient.
 * - Persists offline actions (Mark done, Snooze, Add a to-do) until the phone acks them, each with the pairing it was made for.
 * - Stages meeting recording chunks (WAV, or AAC for a phone that decodes it) until the Machine confirms receipt via phone ack, then deletes each chunk file
 *   immediately. A recording waiting to send is never deleted by age: it shows on the Record screen with Send now and
 *   Discard, and goes once sent, discarded, or refused as made for another Machine (with a short note).
 * - Never stores Machine credentials, cookies, or URLs.
 */
object WatchStore {
    private const val TODOS_FILE = "watch-todos.json"
    private const val QUEUE_FILE = "watch-queue.json"
    private const val AUDIO_DIR = "watch-audio"
    private const val PAIRING_FILE = "pairing"
    private const val FINISH_FILE = "finish.json"
    private const val PROGRESS_FILE = "progress.json"

    @Volatile
    private var appContext: Context? = null

    /** Set once the stored to-dos are in: until then another thread waits in [init] rather than read an empty state. */
    @Volatile
    private var loaded = false

    @Volatile
    private var rawTodos: WatchTodosState = WatchTodosState()

    private val queueLock = Any()

    private var queueLogic: WatchQueueLogic? = null

    val recordingTracker = RecordingSessionTracker()

    private val _todos = MutableStateFlow(WatchTodosState())
    val todos: StateFlow<WatchTodosState> = _todos.asStateFlow()

    private val _phoneConnected = MutableStateFlow(true)
    val phoneConnected: StateFlow<Boolean> = _phoneConnected.asStateFlow()

    /** A short note for the owner (something that wasn't sent and why); cleared with a tap. */
    private val _notice = MutableStateFlow<String?>(null)
    val notice: StateFlow<String?> = _notice.asStateFlow()

    private val _pendingRecordings = MutableStateFlow<List<PendingRecording>>(emptyList())
    val pendingRecordings: StateFlow<List<PendingRecording>> = _pendingRecordings.asStateFlow()

    private val _liveTalkState = MutableStateFlow<LiveTalkUiState>(LiveTalkUiState.Idle)
    val liveTalkState: StateFlow<LiveTalkUiState> = _liveTalkState.asStateFlow()

    private val _talkWords = MutableStateFlow(TalkWords())
    val talkWords: StateFlow<TalkWords> = _talkWords.asStateFlow()

    /** The voice sounds on the watch now (WearTalkService's playback). */
    private val _talking = MutableStateFlow(false)
    val talking: StateFlow<Boolean> = _talking.asStateFlow()

    /** What the owner typed didn't reach the voice: why, until the screen has shown it. */
    private val _typedNote = MutableStateFlow<TypedNote?>(null)
    val typedNote: StateFlow<TypedNote?> = _typedNote.asStateFlow()

    enum class TypedNote { SAY_YES_ALOUD, NOT_PASSED_ON }

    @Volatile
    private var talkOpen = false

    private val _listenState = MutableStateFlow(ListenState.OFF)
    val listenState: StateFlow<ListenState> = _listenState.asStateFlow()

    private val _recordingState = MutableStateFlow<RecordingUiState>(RecordingUiState.Idle)
    val recordingState: StateFlow<RecordingUiState> = _recordingState.asStateFlow()

    private val _queuedCount = MutableStateFlow(0)
    val queuedCount: StateFlow<Int> = _queuedCount.asStateFlow()

    /** Add a to-do by voice: what the Added screen shows. */
    private val _addState = MutableStateFlow<AddUiState>(AddUiState.Idle)
    val addState: StateFlow<AddUiState> = _addState.asStateFlow()

    /** Adds the owner undid while they were still on their way: taken back as soon as the phone says they're made. */
    private val undoAfterAck = java.util.Collections.synchronizedSet(mutableSetOf<String>())

    fun init(context: Context) {
        val app = context.applicationContext
        if (loaded) return
        synchronized(this) {
            if (appContext != null) return // loaded, or this very thread is loading (what it calls below asks again)
            appContext = app
            queueLogic = WatchQueueLogic(FileQueueStorage(File(app.noBackupFilesDir, QUEUE_FILE)))
            rawTodos = loadTodosFile(app)
            publishTodos()
            _queuedCount.value = queue().pending().size
            refreshPendingRecordings(app)
            loaded = true
        }
    }

    private fun ctx(): Context = requireNotNull(appContext) { "WatchStore.init() must be called first" }

    fun queue(): WatchQueueLogic {
        synchronized(queueLock) {
            return requireNotNull(queueLogic) { "WatchStore.init() must be called first" }
        }
    }

    fun setPhoneConnected(connected: Boolean) {
        _phoneConnected.value = connected
    }

    fun updateTodos(context: Context, state: WatchTodosState) {
        init(context)
        rawTodos = state
        saveTodosFile(ctx(), state)
        queue().bindUnpaired(state.pairing)
        publishTodos()
        // The experiment turned off on the Machine (or signed out): the microphone goes off at once
        if (!state.listen && _listenState.value != ListenState.OFF) ListenService.send(ctx(), ListenService.ACTION_STOP)
    }

    fun setListenState(state: ListenState) {
        _listenState.value = state
    }

    /** The Machine the phone was last signed in to, as the phone named it ("" until it first did). */
    fun currentPairing(): String = rawTodos.pairing.takeIf { WatchProtocol.PAIRING.matches(it) }.orEmpty()

    fun showNotice(text: String) {
        _notice.value = text
    }

    fun clearNotice() {
        _notice.value = null
    }

    fun currentTodos(context: Context): WatchTodosState {
        init(context)
        return _todos.value
    }

    fun enqueueDecide(context: Context, decisionId: String, todoId: String, action: String): Boolean {
        init(context)
        val ok = queue().enqueueDecide(decisionId, todoId, action, currentPairing())
        if (ok) {
            _queuedCount.value = queue().pending().size
            publishTodos()
        }
        return ok
    }

    /**
     * The phone's answer to a queued Mark done / Snooze: done, refused (dropped with its reason), or made for another
     * Machine (dropped with a note). Anything else keeps it queued under the same id for the next try.
     */
    fun onActionAck(context: Context, id: String, ok: Boolean, permanent: Boolean, dropped: Boolean, error: String) {
        init(context)
        if (!ok && !permanent && !dropped) return
        queue().remove(id) ?: return
        _queuedCount.value = queue().pending().size
        publishTodos()
        when {
            dropped -> showNotice(context.getString(R.string.notice_other_machine))
            !ok -> showNotice(error.ifBlank { context.getString(R.string.notice_not_done) })
        }
    }

    /** Queue the owner's spoken words as a new to-do under a fresh wear-add- id; the Added screen shows it at once. */
    fun enqueueAdd(context: Context, addId: String, text: String): Boolean {
        init(context)
        val ok = queue().enqueueAdd(addId, text, currentPairing())
        if (ok) {
            _queuedCount.value = queue().pending().size
            _addState.value = AddUiState.Adding(addId, text.trim(), queued = !_phoneConnected.value || currentPairing().isEmpty())
        }
        return ok
    }

    fun setAddState(state: AddUiState) {
        _addState.value = state
    }

    /** The phone couldn't be reached for this add: it waits on the watch (the Added screen says so). */
    fun onAddWaiting(id: String) {
        val now = _addState.value
        if (now is AddUiState.Adding && now.id == id) _addState.value = now.copy(queued = true)
    }

    /**
     * The phone's answer to an add or its Undo. An add made (ok) leaves the queue and the Added screen shows the
     * Machine's title; refused or for another Machine, it leaves with why; anything else stays queued under the same
     * id. Returns the id to take back at once when the owner undid it while it was on its way, else null.
     */
    fun onAddAck(context: Context, id: String, undo: Boolean, ok: Boolean, permanent: Boolean, dropped: Boolean, error: String, title: String): String? {
        init(context)
        val now = _addState.value
        if (undo) {
            if (now is AddUiState.Undoing && now.id == id) {
                _addState.value = if (ok) AddUiState.Undone else AddUiState.Failed(error.ifBlank { context.getString(R.string.notice_not_done) })
            }
            return null
        }
        if (!ok && !permanent && !dropped) {
            onAddWaiting(id)
            return null
        }
        queue().remove(id)
        _queuedCount.value = queue().pending().size
        if (undoAfterAck.remove(id)) return if (ok) id else null
        val mine = now is AddUiState.Adding && now.id == id
        val why = if (dropped) context.getString(R.string.notice_other_machine) else error.ifBlank { context.getString(R.string.add_failed) }
        when {
            mine && ok -> _addState.value = AddUiState.Added(id, title.ifBlank { (now as AddUiState.Adding).text })
            mine -> _addState.value = AddUiState.Failed(why)
            !ok -> showNotice(why)
        }
        return null
    }

    /**
     * Undo on the Added screen. Still waiting on the watch: it just leaves the queue (and, should the phone have made it
     * meanwhile, is taken back when its answer comes). Added: the phone takes it back; returns true when that is needed.
     */
    fun undoAdd(context: Context): Boolean {
        init(context)
        return when (val now = _addState.value) {
            is AddUiState.Adding -> {
                undoAfterAck.add(now.id)
                queue().remove(now.id)
                _queuedCount.value = queue().pending().size
                _addState.value = AddUiState.Undone
                false
            }
            is AddUiState.Added -> {
                _addState.value = AddUiState.Undoing(now.id, now.title)
                true
            }
            else -> false
        }
    }

    fun setLiveTalkState(state: LiveTalkUiState) {
        if (state is LiveTalkUiState.Connecting && _liveTalkState.value !is LiveTalkUiState.Connecting) forgetTalk()
        _liveTalkState.value = state
        if (!LiveTalkLogic.isActive(state)) _talkDraft.value = ""
        if (!talkOpen && !LiveTalkLogic.isActive(state)) forgetTalk()
    }

    /** How the words of the Talk going on stood on the screen, and how long. */
    val wordsTimes = WordsTimes { android.os.SystemClock.elapsedRealtime() }

    fun addTalkWords(lines: List<TalkLine>, doing: String) = _talkWords.update { it.with(lines, doing) }

    fun setTalking(on: Boolean) {
        _talking.value = on
    }

    private val _talkDraft = MutableStateFlow("")

    /** The to-do whose draft Talk wants on the screen now, for the owner to read and send; "" for none. */
    val talkDraft: StateFlow<String> = _talkDraft.asStateFlow()

    fun setTalkDraft(todoId: String) {
        _talkDraft.value = todoId
    }

    fun setTypedNote(note: TypedNote?) {
        _typedNote.value = note
    }

    /** Whether the Talk screen is open: once it is closed and no Talk goes on, its words are gone. */
    fun setTalkOpen(open: Boolean) {
        talkOpen = open
        if (!open && !LiveTalkLogic.isActive(_liveTalkState.value)) forgetTalk()
    }

    private fun forgetTalk() {
        _talkWords.value = TalkWords()
        _talking.value = false
        _typedNote.value = null
    }

    fun publishRecordingState() {
        _recordingState.value = recordingTracker.state
    }

    // ---- Private meeting audio chunk storage (deleted per chunk upon Machine ack) ----

    private fun audioRoot(context: Context): File = File(context.applicationContext.noBackupFilesDir, AUDIO_DIR)

    private fun sessionDir(context: Context, sessionId: String): File {
        require(WatchProtocol.SESSION_ID.matches(sessionId))
        return File(audioRoot(context), sessionId)
    }

    /** Tie a new recording to the Machine the phone is signed in to now (or the first one it names, if unknown). */
    @Synchronized
    fun bindRecording(context: Context, sessionId: String) {
        init(context)
        val dir = sessionDir(context, sessionId)
        dir.mkdirs()
        File(dir, PAIRING_FILE).writeText(currentPairing(), StandardCharsets.UTF_8)
    }

    /** The pairing a recording was made for; "" while neither it nor the watch knows one yet (then it waits). */
    @Synchronized
    fun recordingPairing(context: Context, sessionId: String): String {
        init(context)
        val f = File(sessionDir(context, sessionId), PAIRING_FILE)
        val saved = if (f.isFile) runCatching { f.readText(StandardCharsets.UTF_8).trim() }.getOrDefault("") else ""
        if (WatchProtocol.PAIRING.matches(saved)) return saved
        val now = currentPairing()
        if (now.isNotEmpty()) f.writeText(now, StandardCharsets.UTF_8)
        return now
    }

    /** A stored chunk: [WatchProtocol.EXT_WAV] or, for a phone that decodes it, [WatchProtocol.EXT_AAC]. */
    @Synchronized
    fun saveAudioChunk(context: Context, sessionId: String, seq: Int, bytes: ByteArray, ext: String = WatchProtocol.EXT_WAV): File {
        init(context)
        require(ext in WatchProtocol.CHUNK_EXTS)
        val dir = sessionDir(context, sessionId)
        dir.mkdirs()
        val tmp = File(dir, "$seq.$ext.tmp")
        val target = File(dir, "$seq.$ext")
        tmp.writeBytes(bytes)
        tmp.renameTo(target)
        recordingTracker.onChunkSaved(sessionId, seq)
        publishRecordingState()
        return target
    }

    @Synchronized
    fun readAudioChunk(context: Context, sessionId: String, seq: Int): ByteArray? {
        init(context)
        val dir = sessionDir(context, sessionId)
        val f = WatchProtocol.CHUNK_EXTS.map { File(dir, "$seq.$it") }.firstOrNull { it.isFile } ?: return null
        return runCatching { f.readBytes() }.getOrNull()
    }

    @Synchronized
    fun onMeetingChunkAcked(context: Context, sessionId: String, seq: Int) {
        init(context)
        if (!WatchProtocol.SESSION_ID.matches(sessionId)) return
        // Privacy: delete audio chunk from watch immediately once the Machine confirms receipt.
        for (ext in WatchProtocol.CHUNK_EXTS) File(sessionDir(context, sessionId), "$seq.$ext").delete()
        recordingTracker.onChunkAcked(sessionId, seq)
        publishRecordingState()
    }

    @Synchronized
    fun savePendingMeetingFinish(context: Context, sessionId: String, startedAt: String, endedAt: String, totalChunks: Int) =
        saveMeetingEnd(context, sessionId, FINISH_FILE, startedAt, endedAt, totalChunks)

    /** How far the recording going on got, with each chunk: what finishLeftRecordings ends it with should it be cut off. */
    @Synchronized
    fun saveMeetingProgress(context: Context, sessionId: String, startedAt: String, endedAt: String, chunks: Int) =
        saveMeetingEnd(context, sessionId, PROGRESS_FILE, startedAt, endedAt, chunks)

    private fun saveMeetingEnd(context: Context, sessionId: String, name: String, startedAt: String, endedAt: String, chunks: Int) {
        init(context)
        val dir = sessionDir(context, sessionId)
        dir.mkdirs()
        val obj = JSONObject()
            .put("started_at", startedAt)
            .put("ended_at", endedAt)
            .put("chunks", chunks)
        val tmp = File(dir, "$name.tmp")
        tmp.writeText(obj.toString(), StandardCharsets.UTF_8)
        tmp.renameTo(File(dir, name))
    }

    /**
     * End the meeting recordings that were cut off (an empty battery, a restart, an update, the system closing the app):
     * the chunks they kept are the whole recording, and it goes on like one that was stopped. Not [active], those
     * recorded or saved now, and not Listen all day's pieces, which end their own way.
     */
    @Synchronized
    fun finishLeftRecordings(context: Context, active: Set<String>) {
        init(context)
        for (sid in pendingAudioSessions(context)) {
            if (sid in active || sid.startsWith(WatchProtocol.LISTEN_PREFIX) || File(sessionDir(context, sid), FINISH_FILE).isFile) continue
            val end = readMeetingEnd(context, sid, PROGRESS_FILE) ?: endOfFiles(context, sid)
            savePendingMeetingFinish(context, sid, end.startedAt, end.endedAt, end.totalChunks)
        }
        refreshPendingRecordings(context)
    }

    /** One made before its progress was kept: from when its first file (the pairing) was written to its last chunk here. */
    private fun endOfFiles(context: Context, sessionId: String): PendingMeetingFinish {
        val dir = sessionDir(context, sessionId)
        val chunks = pendingAudioChunks(context, sessionId)
        val ended = dir.listFiles().orEmpty().maxOfOrNull { it.lastModified() } ?: dir.lastModified()
        val started = File(dir, PAIRING_FILE).lastModified().takeIf { it > 0L } ?: ended
        return PendingMeetingFinish(sessionId, Instant.ofEpochMilli(started).toString(), Instant.ofEpochMilli(ended).toString(), (chunks.lastOrNull() ?: -1) + 1)
    }

    data class PendingMeetingFinish(val sessionId: String, val startedAt: String, val endedAt: String, val totalChunks: Int)

    @Synchronized
    fun readPendingMeetingFinish(context: Context, sessionId: String): PendingMeetingFinish? = readMeetingEnd(context, sessionId, FINISH_FILE)

    private fun readMeetingEnd(context: Context, sessionId: String, name: String): PendingMeetingFinish? {
        init(context)
        if (!WatchProtocol.SESSION_ID.matches(sessionId)) return null
        val f = File(sessionDir(context, sessionId), name)
        if (!f.isFile) return null
        return runCatching {
            val o = JSONObject(f.readText(StandardCharsets.UTF_8))
            PendingMeetingFinish(
                sessionId = sessionId,
                startedAt = o.optString("started_at", ""),
                endedAt = o.optString("ended_at", ""),
                totalChunks = o.optInt("chunks", 0),
            )
        }.getOrNull()
    }

    @Synchronized
    fun pendingAudioSessions(context: Context): List<String> {
        val root = audioRoot(context)
        if (!root.isDirectory) return emptyList()
        return root.listFiles().orEmpty()
            .filter { it.isDirectory && WatchProtocol.SESSION_ID.matches(it.name) }
            .map { it.name }
            .sorted()
    }

    /** Recordings still waiting to reach the Machine (not the one being recorded right now), for the Record screen. */
    @Synchronized
    fun refreshPendingRecordings(context: Context) {
        val active = (recordingTracker.state as? RecordingUiState.Recording)?.sessionId
        _pendingRecordings.value = pendingAudioSessions(context)
            .filter { it != active && !it.startsWith(WatchProtocol.LISTEN_PREFIX) }
            .map { sid -> PendingRecording(sid, readPendingMeetingFinish(context, sid)?.startedAt.orEmpty()) }
    }

    /** The owner discarded a waiting recording: its audio goes from the watch now. */
    @Synchronized
    fun discardRecording(context: Context, sessionId: String) {
        init(context)
        if (!WatchProtocol.SESSION_ID.matches(sessionId)) return
        sessionDir(context, sessionId).deleteRecursively()
        refreshPendingRecordings(context)
    }

    @Synchronized
    fun pendingAudioChunks(context: Context, sessionId: String): List<Int> {
        init(context)
        if (!WatchProtocol.SESSION_ID.matches(sessionId)) return emptyList()
        val dir = sessionDir(context, sessionId)
        if (!dir.isDirectory) return emptyList()
        return dir.listFiles()
            ?.mapNotNull { f ->
                val ext = f.name.substringAfterLast('.', "")
                if (!f.isFile || ext !in WatchProtocol.CHUNK_EXTS) null else f.name.substringBeforeLast('.').toIntOrNull()
            }
            ?.distinct()
            ?.sorted()
            ?: emptyList()
    }

    @Synchronized
    fun onMeetingDone(context: Context, sessionId: String, ok: Boolean, matched: Boolean, title: String, writingNotes: Boolean, empty: Boolean, error: String, dropped: Boolean = false) {
        init(context)
        // A Listen all day piece goes from the watch once the phone has an answer for it: notes, or a refusal
        val listen = sessionId.startsWith(WatchProtocol.LISTEN_PREFIX)
        if (WatchProtocol.SESSION_ID.matches(sessionId) && (ok || dropped || listen)) {
            sessionDir(context, sessionId).deleteRecursively()
        }
        refreshPendingRecordings(context)
        if (listen) return // no Record screen for it
        if (dropped) {
            if ((recordingTracker.state as? RecordingUiState.Finalizing)?.sessionId == sessionId) recordingTracker.reset()
            showNotice(context.getString(R.string.notice_recording_other_machine))
        } else if (ok) {
            recordingTracker.onCompleted(sessionId, matched, title, writingNotes, empty)
        } else {
            recordingTracker.onError(error.ifBlank { context.getString(R.string.phone_not_connected) })
        }
        publishRecordingState()
    }

    private fun publishTodos() {
        _todos.value = queue().applyOptimistic(rawTodos)
    }

    private fun loadTodosFile(context: Context): WatchTodosState {
        val f = File(context.noBackupFilesDir, TODOS_FILE)
        if (!f.isFile) return WatchTodosState()
        return runCatching {
            val obj = JSONObject(f.readText(StandardCharsets.UTF_8))
            val arr = obj.optJSONArray("todos") ?: JSONArray()
            val items = (0 until arr.length()).mapNotNull { i ->
                val o = arr.optJSONObject(i) ?: return@mapNotNull null
                val id = o.optString("id", "")
                val title = o.optString("title", "")
                if (id.isEmpty() || title.isEmpty()) return@mapNotNull null
                WatchTodo(
                    id = id,
                    title = title,
                    summary = o.optString("summary", ""),
                    lead = o.optString("lead", ""),
                    writes = o.optBoolean("writes", false),
                    due = o.optString("due", "").takeIf { it.isNotEmpty() },
                )
            }
            WatchTodosState(
                signedIn = obj.optBoolean("signed_in", true),
                count = obj.optInt("count", items.size),
                todos = items,
                updatedAt = obj.optString("updated_at", ""),
                pairing = obj.optString("pairing", ""),
                preparing = obj.optInt("preparing", 0),
                listen = obj.optBoolean("listen", false),
                meetings = obj.optJSONArray("meetings")?.let { parseMeetings(it.toString()) },
            )
        }.getOrDefault(WatchTodosState())
    }

    /** The next meetings the phone pushed (meetings_json), skipping any without a start. */
    fun parseMeetings(json: String): List<WatchMeeting> = runCatching {
        val arr = JSONArray(json)
        (0 until arr.length()).mapNotNull { i ->
            val o = arr.optJSONObject(i) ?: return@mapNotNull null
            val at = o.optString("at", "")
            if (at.isEmpty()) null else WatchMeeting(title = o.optString("title", ""), at = at, end = o.optString("end", ""))
        }
    }.getOrDefault(emptyList())

    private fun saveTodosFile(context: Context, state: WatchTodosState) {
        runCatching {
            val arr = JSONArray()
            for (item in state.todos) {
                val o = JSONObject()
                    .put("id", item.id)
                    .put("title", item.title)
                    .put("summary", item.summary)
                    .put("lead", item.lead)
                    .put("writes", item.writes)
                if (!item.due.isNullOrEmpty()) o.put("due", item.due)
                arr.put(o)
            }
            val obj = JSONObject()
                .put("signed_in", state.signedIn)
                .put("count", state.count)
                .put("todos", arr)
                .put("updated_at", state.updatedAt)
                .put("pairing", state.pairing)
                .put("preparing", state.preparing)
                .put("listen", state.listen)
            state.meetings?.let { meetings ->
                obj.put("meetings", JSONArray().also { list ->
                    for (m in meetings) list.put(JSONObject().put("title", m.title).put("at", m.at).put("end", m.end))
                })
            }
            val tmp = File(context.noBackupFilesDir, "$TODOS_FILE.tmp")
            tmp.writeText(obj.toString(), StandardCharsets.UTF_8)
            tmp.renameTo(File(context.noBackupFilesDir, TODOS_FILE))
        }
    }

    private class FileQueueStorage(private val file: File) : WatchQueueLogic.QueueStorage {
        override fun load(): List<QueuedWatchAction> {
            if (!file.isFile) return emptyList()
            return runCatching {
                val arr = JSONArray(file.readText(StandardCharsets.UTF_8))
                (0 until arr.length()).mapNotNull { i ->
                    val o = arr.optJSONObject(i) ?: return@mapNotNull null
                    val id = o.optString("id", "")
                    val kind = o.optString("kind", "")
                    if (id.isEmpty() || kind !in WatchQueueLogic.KINDS) return@mapNotNull null
                    QueuedWatchAction(
                        id = id,
                        kind = kind,
                        todoId = o.optString("todo_id", ""),
                        action = o.optString("action", ""),
                        text = o.optString("text", ""),
                        createdAtMs = o.optLong("created_at", 0L),
                        pairing = o.optString("pairing", ""),
                    )
                }
            }.getOrDefault(emptyList())
        }

        override fun save(items: List<QueuedWatchAction>) {
            runCatching {
                val arr = JSONArray()
                for (item in items) {
                    arr.put(
                        JSONObject()
                            .put("id", item.id)
                            .put("kind", item.kind)
                            .put("todo_id", item.todoId)
                            .put("action", item.action)
                            .put("text", item.text)
                            .put("created_at", item.createdAtMs)
                            .put("pairing", item.pairing),
                    )
                }
                val tmp = File(file.parentFile, "${file.name}.tmp")
                tmp.writeText(arr.toString(), StandardCharsets.UTF_8)
                tmp.renameTo(file)
            }
        }
    }
}
