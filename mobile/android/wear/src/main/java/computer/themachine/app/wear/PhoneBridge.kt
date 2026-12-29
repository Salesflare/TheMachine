package computer.themachine.app.wear

import android.app.AlarmManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.SystemClock
import androidx.wear.tiles.TileService
import androidx.wear.watchface.complications.datasource.ComplicationDataSourceUpdateRequester
import com.google.android.gms.tasks.Tasks
import com.google.android.gms.wearable.CapabilityClient
import com.google.android.gms.wearable.DataMapItem
import com.google.android.gms.wearable.Wearable
import java.nio.charset.StandardCharsets
import java.util.UUID
import java.util.concurrent.Executors
import java.util.concurrent.TimeUnit
import org.json.JSONArray
import org.json.JSONObject

/**
 * Talks ONLY to the companion phone app over the Wearable Data Layer (CapabilityClient, MessageClient, DataClient,
 * ChannelClient). Zero polling loops; refreshes are pushed from the phone or triggered on explicit user actions and
 * phone reconnect events.
 */
object PhoneBridge {
    private const val TIMEOUT_SEC = 10L
    private const val STREAM_TIMEOUT_SEC = 30L
    private val WORKER = Executors.newSingleThreadExecutor()
    private val PAGE = Executors.newSingleThreadExecutor() // a to-do that is open never waits behind a recording

    /**
     * Find the paired phone node advertising [WatchProtocol.CAPABILITY_PHONE], or null if not connected. Notes on the
     * way whether that phone decodes AAC chunks ([WatchProtocol.CAPABILITY_PHONE_AAC]), kept for while it is away.
     */
    fun phoneNodeId(context: Context): String? {
        val app = context.applicationContext
        val byCapability = runCatching {
            val all = Tasks.await(
                Wearable.getCapabilityClient(app).getAllCapabilities(CapabilityClient.FILTER_REACHABLE),
                TIMEOUT_SEC,
                TimeUnit.SECONDS,
            )
            val nodes = all[WatchProtocol.CAPABILITY_PHONE]?.nodes.orEmpty()
            val node = nodes.firstOrNull { it.isNearby }?.id ?: nodes.firstOrNull()?.id
            if (node != null) {
                val aac = all[WatchProtocol.CAPABILITY_PHONE_AAC]?.nodes.orEmpty().any { it.id == node }
                if (aac != phoneDecodesAac(app)) prefs(app).edit().putBoolean(PREF_AAC, aac).apply()
            }
            node
        }.getOrNull()
        val connected = byCapability != null
        WatchStore.setPhoneConnected(connected)
        return byCapability
    }

    private const val PREF_AAC = "phone_aac"

    private fun prefs(app: Context) = app.getSharedPreferences("phone_bridge", Context.MODE_PRIVATE)

    /** Whether the phone last seen decodes AAC chunks; until it says, chunks go as WAV, as every phone reads. */
    fun phoneDecodesAac(context: Context): Boolean = prefs(context.applicationContext).getBoolean(PREF_AAC, false)

    /** One-shot refresh check when the user opens the watch app (never polled in a loop). */
    fun checkConnectionAndSync(context: Context) {
        val app = context.applicationContext
        lastAskMs = System.currentTimeMillis() // it asks itself: refreshIfStale need not ask again right after
        WORKER.execute {
            WatchStore.init(app)
            readCachedDataItem(app)
            val node = phoneNodeId(app) ?: run {
                requestSurfaceUpdates(app)
                return@execute
            }
            flushQueued(app, node)
            flushPendingRecordings(app, node)
            sendJson(app, node, WatchProtocol.PATH_REFRESH, JSONObject())
            requestSurfaceUpdates(app)
        }
    }

    @Volatile
    private var lastAskMs = 0L

    /**
     * The app, the To-dos tile or the complication opened: ask the phone for fresh to-dos when the ones here are stale
     * or never came (WatchProtocol.shouldAsk). One message, no loop; the phone answers through DataClient.
     */
    fun refreshIfStale(context: Context) {
        val app = context.applicationContext
        WatchStore.init(app)
        val now = System.currentTimeMillis()
        if (!WatchProtocol.shouldAsk(WatchStore.currentTodos(app), now, lastAskMs)) return
        lastAskMs = now
        WORKER.execute {
            val node = phoneNodeId(app) ?: return@execute
            sendJson(app, node, WatchProtocol.PATH_REFRESH, JSONObject())
        }
    }

    /** A to-do The Machine works on is open on the watch: ask for its step now (WatchProtocol.STEP_ASK_MS). */
    fun askNow(context: Context) {
        val app = context.applicationContext
        WORKER.execute {
            val node = phoneNodeId(app) ?: return@execute
            sendJson(app, node, WatchProtocol.PATH_REFRESH, JSONObject())
        }
    }

    /** One question or press of the to-do that is open (TodoLink); [away] when the phone can't be reached. Never queued. */
    internal fun askTodo(context: Context, body: JSONObject, away: () -> Unit) {
        val app = context.applicationContext
        PAGE.execute {
            val node = phoneNodeId(app)
            if (node == null || !sendJson(app, node, WatchProtocol.PATH_TODO, body)) away()
        }
    }

    private val ASLEEP_RETRY_MIN = longArrayOf(1, 2, 5, 15)
    private const val PREF_ASLEEP_TRIES = "asleep_tries"

    /**
     * The face just drew the robot [asleep], and nothing makes it ask again by itself: a phone that didn't answer then
     * would leave it asleep until the app is opened. So it tries again after a minute, 2, 5, then every 15, until it's
     * awake. Several faces' asks share one retry. Not a wakeup alarm: it waits for the watch to be awake anyway, such as
     * for a look at the face.
     */
    fun retryWhileAsleep(context: Context, asleep: Boolean) {
        val app = context.applicationContext
        val alarms = app.getSystemService(AlarmManager::class.java) ?: return
        // One-shot: gone once it fired, so one that exists is still to come
        fun retry(flag: Int): PendingIntent? = PendingIntent.getBroadcast(
            app, 205, Intent(app, AsleepRetryReceiver::class.java), flag or PendingIntent.FLAG_ONE_SHOT or PendingIntent.FLAG_IMMUTABLE,
        )
        val waiting = retry(PendingIntent.FLAG_NO_CREATE)
        val tries = prefs(app).getInt(PREF_ASLEEP_TRIES, 0)
        if (!asleep) {
            waiting?.let { alarms.cancel(it); it.cancel() }
            if (tries > 0) prefs(app).edit().remove(PREF_ASLEEP_TRIES).apply()
            return
        }
        if (waiting != null) return
        val again = retry(0) ?: return
        val wait = TimeUnit.MINUTES.toMillis(ASLEEP_RETRY_MIN[tries.coerceAtMost(ASLEEP_RETRY_MIN.size - 1)])
        alarms.set(AlarmManager.ELAPSED_REALTIME, SystemClock.elapsedRealtime() + wait, again)
        prefs(app).edit().putInt(PREF_ASLEEP_TRIES, tries + 1).apply()
    }

    private const val PREF_PHONE = "phone_node"

    /**
     * Whether a push from [node] counts: signed in always does, and names the owner's phone. Signed out counts only from
     * that phone: another one with the app (an old phone, never signed in) doesn't put the watch to sleep.
     */
    internal fun fromOwnersPhone(context: Context, node: String, signedIn: Boolean): Boolean {
        val known = prefs(context.applicationContext).getString(PREF_PHONE, "").orEmpty()
        if (signedIn && node != known) prefs(context.applicationContext).edit().putString(PREF_PHONE, node).apply()
        return signedIn || known.isEmpty() || node == known
    }

    /**
     * Send Mark done or Snooze for a to-do (never Send or Do it: those are live, [askTodo]). Applies optimistically and queues offline if the
     * phone is currently away.
     */
    fun sendDecide(context: Context, todoId: String, action: String): Boolean {
        if (action !in WatchProtocol.ALLOWED_ACTIONS || !WatchProtocol.TODO_ID.matches(todoId)) return false
        val app = context.applicationContext
        val decisionId = "wear-${UUID.randomUUID().toString().replace("-", "").take(16)}"
        WatchStore.init(app)
        WatchStore.enqueueDecide(app, decisionId, todoId, action)
        requestSurfaceUpdates(app)
        WORKER.execute {
            val node = phoneNodeId(app) ?: return@execute
            flushQueued(app, node)
        }
        return true
    }

    /** Stream one completed 30-second chunk to the phone over ChannelClient. */
    fun streamAudioChunk(context: Context, sessionId: String, seq: Int): Boolean {
        val app = context.applicationContext
        val node = phoneNodeId(app) ?: return false
        return streamAudioChunk(app, node, sessionId, seq)
    }

    private fun streamAudioChunk(app: Context, node: String, sessionId: String, seq: Int): Boolean {
        val pairing = WatchStore.recordingPairing(app, sessionId).ifEmpty { return false } // waits until the phone names its Machine
        val bytes = WatchStore.readAudioChunk(app, sessionId, seq) ?: return true
        val client = Wearable.getChannelClient(app)
        val path = WatchProtocol.chunkChannelPath(pairing, sessionId, seq)
        return runCatching {
            val channel = Tasks.await(client.openChannel(node, path), STREAM_TIMEOUT_SEC, TimeUnit.SECONDS)
            try {
                val out = Tasks.await(client.getOutputStream(channel), STREAM_TIMEOUT_SEC, TimeUnit.SECONDS)
                out.use { stream ->
                    stream.write(bytes)
                    stream.flush()
                }
            } finally {
                runCatching { Tasks.await(client.close(channel), 5, TimeUnit.SECONDS) }
            }
            true
        }.getOrDefault(false)
    }

    /** Send meeting finish metadata to the phone once recording stops. */
    fun sendMeetingFinish(context: Context, sessionId: String, startedAt: String, endedAt: String, totalChunks: Int): Boolean {
        val app = context.applicationContext
        WatchStore.savePendingMeetingFinish(app, sessionId, startedAt, endedAt, totalChunks)
        WatchStore.refreshPendingRecordings(app)
        val node = phoneNodeId(app) ?: return false
        return sendFinish(app, node, WatchStore.PendingMeetingFinish(sessionId, startedAt, endedAt, totalChunks))
    }

    private fun sendFinish(app: Context, node: String, finish: WatchStore.PendingMeetingFinish): Boolean {
        val pairing = WatchStore.recordingPairing(app, finish.sessionId).ifEmpty { return false }
        val payload = JSONObject()
            .put("session_id", finish.sessionId)
            .put("pairing", pairing)
            .put("started_at", finish.startedAt)
            .put("ended_at", finish.endedAt)
            .put("chunks", finish.totalChunks)
        return sendJson(app, node, WatchProtocol.PATH_MEETING_FINISH, payload)
    }

    /** The owner discarded a waiting recording: delete it here, and the phone's copy too when the phone is near. */
    fun discardRecording(context: Context, sessionId: String) {
        val app = context.applicationContext
        WatchStore.discardRecording(app, sessionId)
        WORKER.execute {
            val node = phoneNodeId(app) ?: return@execute
            sendJson(app, node, WatchProtocol.PATH_MEETING_DISCARD, JSONObject().put("session_id", sessionId))
        }
    }

    /** Flush offline queue and any unsent meeting audio chunks when the phone reconnects. */
    fun onPhoneReconnected(context: Context) {
        val app = context.applicationContext
        WORKER.execute {
            WatchStore.init(app)
            val node = phoneNodeId(app) ?: return@execute
            flushQueued(app, node)
            flushPendingRecordings(app, node)
            sendJson(app, node, WatchProtocol.PATH_REFRESH, JSONObject())
            requestSurfaceUpdates(app)
        }
    }

    /**
     * Add a to-do from the owner's spoken words: queued on the watch under its own id (so it goes once, also after the
     * phone was away), then sent to the phone, which makes it on the Machine (wear_add) and answers with its title.
     */
    fun addTodo(context: Context, text: String): Boolean {
        val app = context.applicationContext
        val addId = "wear-add-${UUID.randomUUID().toString().replace("-", "").take(16)}"
        WatchStore.init(app)
        if (!WatchStore.enqueueAdd(app, addId, text)) return false
        WORKER.execute {
            val node = phoneNodeId(app) ?: return@execute WatchStore.onAddWaiting(addId)
            flushQueued(app, node)
        }
        return true
    }

    /** Undo on the Added screen: what is still on the watch just goes; one the Machine made, the phone takes back. */
    fun undoAdd(context: Context) {
        val app = context.applicationContext
        val now = WatchStore.addState.value
        if (!WatchStore.undoAdd(app) || now !is AddUiState.Added) return
        sendUndoAdd(app, now.id)
    }

    internal fun sendUndoAdd(app: Context, addId: String) {
        WORKER.execute {
            val node = phoneNodeId(app)
            val sent = node != null && sendJson(app, node, WatchProtocol.PATH_UNDO_ADD, JSONObject().put("id", addId).put("pairing", WatchStore.currentPairing()))
            if (!sent) WatchStore.onAddAck(app, addId, undo = true, ok = false, permanent = true, dropped = false, error = app.getString(R.string.phone_not_connected), title = "")
        }
    }

    /** Send every queued Mark done / Snooze / Add with its own id and pairing; each stays queued until the phone acks it. */
    private fun flushQueued(app: Context, node: String) {
        WatchStore.queue().flush { item ->
            if (item.pairing.isEmpty()) return@flush true // waits until the phone names its Machine (bindUnpaired)
            val sent = if (item.kind == WatchQueueLogic.KIND_ADD) {
                sendJson(app, node, WatchProtocol.PATH_ADD, JSONObject().put("id", item.id).put("text", item.text).put("pairing", item.pairing))
            } else {
                sendJson(
                    app,
                    node,
                    WatchProtocol.PATH_DECIDE,
                    JSONObject().put("id", item.id).put("todo_id", item.todoId).put("action", item.action).put("pairing", item.pairing),
                )
            }
            if (!sent) {
                WatchStore.setPhoneConnected(false)
                if (item.kind == WatchQueueLogic.KIND_ADD) WatchStore.onAddWaiting(item.id)
            }
            sent
        }
    }

    /** Send now on the Record screen: try every waiting recording again. */
    fun retryPending(context: Context) {
        checkConnectionAndSync(context)
    }

    /** What Listen all day's batches already sent this run (session/seq, session/finish), so the next batch skips them. */
    private val sent = java.util.concurrent.ConcurrentHashMap.newKeySet<String>()

    /**
     * Listen all day's batch (ListenBatch): everything waiting on the watch goes in one go, one phone lookup for all of
     * it, then the radio rests. What an earlier batch sent isn't sent again: the phone has it and answers in time.
     */
    fun sendWaiting(context: Context) {
        val app = context.applicationContext
        val node = phoneNodeId(app) ?: return
        flushPendingRecordings(app, node, skipSent = true)
    }

    /** Recordings that waited for a Talk to end go now. */
    fun afterTalk(app: Context) = WORKER.execute {
        if (WatchStore.pendingAudioSessions(app).isNotEmpty()) sendWaiting(app)
    }

    private fun flushPendingRecordings(app: Context, node: String, skipSent: Boolean = false) {
        if (LiveTalkLogic.isActive(WatchStore.liveTalkState.value)) return // the link is Talk's: afterTalk
        WatchStore.finishLeftRecordings(app, MeetingRecorderService.activeSessions)
        val sessions = WatchStore.pendingAudioSessions(app)
        sent.removeAll { key -> key.substringBefore('/') !in sessions }
        for (sid in sessions) {
            val chunks = WatchStore.pendingAudioChunks(app, sid)
            var allStreamed = true
            for (seq in chunks) {
                if (skipSent && "$sid/$seq" in sent) continue
                if (!streamAudioChunk(app, node, sid, seq)) {
                    allStreamed = false
                    break
                }
                sent += "$sid/$seq"
            }
            if (!allStreamed) continue
            if (skipSent && "$sid/finish" in sent) continue
            val finish = WatchStore.readPendingMeetingFinish(app, sid) ?: continue
            if (sendFinish(app, node, finish)) sent += "$sid/finish"
        }
    }

    /**
     * The phone's last push as Wear OS keeps it on the watch: the face reads it before it says "asleep", so to-dos that
     * came while this app couldn't take them (an update, a restart) show without opening the app.
     */
    internal fun readCachedDataItem(app: Context, timeoutSec: Long = TIMEOUT_SEC) {
        runCatching {
            val uri = Uri.Builder().scheme("wear").path(WatchProtocol.DATA_TODOS).build()
            val buffer = Tasks.await(Wearable.getDataClient(app).getDataItems(uri), timeoutSec, TimeUnit.SECONDS)
            try {
                // one per phone that ever pushed: the latest that counts
                buffer.map { it.uri.host.orEmpty() to DataMapItem.fromDataItem(it).dataMap }
                    .sortedBy { (_, map) -> map.getLong("seq", 0L) }
                    .lastOrNull { (node, map) -> fromOwnersPhone(app, node, map.getBoolean("signed_in", true)) }?.let { (_, map) ->
                    applyTodosDataMap(app, map.getBoolean("signed_in", true), map.getInt("count", 0), map.getString("todos_json", "[]"), map.getString("updated_at", ""), map.getString("pairing", ""), map.getBoolean("listen", false), map.getString("meetings_json"), preparing = map.getInt("preparing", 0))
                }
            } finally {
                buffer.release()
            }
        }
    }

    internal fun applyTodosDataMap(
        context: Context, signedIn: Boolean, count: Int, todosJson: String?, updatedAt: String?, pairing: String?,
        listen: Boolean = false, meetingsJson: String? = null, preparing: Int = 0,
    ) {
        // Signed in without a time is no answer from the Machine: what the watch knows stays, never a false "asleep"
        if (signedIn && updatedAt.isNullOrEmpty()) return
        val items = runCatching {
            val arr = JSONArray(todosJson ?: "[]")
            (0 until arr.length()).mapNotNull { i ->
                val o = arr.optJSONObject(i) ?: return@mapNotNull null
                val id = o.optString("id", "")
                val title = o.optString("title", "")
                if (id.isEmpty() || title.isEmpty()) return@mapNotNull null
                WatchTodo(
                    id = id,
                    title = title,
                    summary = o.optString("summary", ""),
                    due = o.optString("due", "").takeIf { it.isNotEmpty() },
                    look = o.optString("look", "").takeIf { it.isNotEmpty() },
                    step = o.optString("step", ""),
                    lead = o.optString("lead", ""),
                    writes = o.optBoolean("writes", false),
                )
            }
        }.getOrDefault(emptyList())
        WatchStore.updateTodos(
            context,
            WatchTodosState(
                signedIn = signedIn,
                count = count.coerceAtLeast(0),
                todos = items,
                updatedAt = updatedAt.orEmpty(),
                // signed out: keep the last Machine, so what was made for it never goes to the next one
                pairing = pairing?.takeIf { WatchProtocol.PAIRING.matches(it) } ?: WatchStore.currentPairing(),
                preparing = preparing.coerceIn(0, count.coerceAtLeast(0)),
                listen = listen && signedIn,
                meetings = meetingsJson?.let(WatchStore::parseMeetings),
            ),
        )
    }

    @Volatile
    private var lastSurfacesMs = 0L

    /** To-dos came in place of [before]. The tiles and the face hear it, but not again within a minute for only a next step (askNow). */
    fun todosArrived(context: Context, before: WatchTodosState) {
        val now = SystemClock.elapsedRealtime()
        if (WatchProtocol.onlyStep(before, WatchStore.currentTodos(context)) && lastSurfacesMs > 0L && now - lastSurfacesMs < WatchProtocol.ASK_GAP_MS) return
        lastSurfacesMs = now
        requestSurfaceUpdates(context)
    }

    /** Push immediate updates to both Tiles and the watch face Complication (zero polling). */
    fun requestSurfaceUpdates(context: Context) {
        val app = context.applicationContext
        runCatching { TileService.getUpdater(app).requestUpdate(TodosTileService::class.java) }
        runCatching { TileService.getUpdater(app).requestUpdate(TalkTileService::class.java) }
        runCatching { TileService.getUpdater(app).requestUpdate(RobotTileService::class.java) }
        runCatching {
            ComplicationDataSourceUpdateRequester
                .create(app, ComponentName(app, TodoCountComplicationService::class.java))
                .requestUpdateAll()
        }
    }

    private fun sendJson(app: Context, nodeId: String, path: String, json: JSONObject): Boolean = runCatching {
        val bytes = json.toString().toByteArray(StandardCharsets.UTF_8)
        Tasks.await(Wearable.getMessageClient(app).sendMessage(nodeId, path, bytes), TIMEOUT_SEC, TimeUnit.SECONDS)
        true
    }.getOrDefault(false)
}

/** The robot on the face is still asleep (PhoneBridge.retryWhileAsleep): ask the phone again, and the face after it. */
class AsleepRetryReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) = PhoneBridge.checkConnectionAndSync(context)
}
