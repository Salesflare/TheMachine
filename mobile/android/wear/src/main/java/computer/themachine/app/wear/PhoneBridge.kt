package computer.themachine.app.wear

import android.content.ComponentName
import android.content.Context
import android.net.Uri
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

    /** Find the paired phone node advertising [WatchProtocol.CAPABILITY_PHONE], or null if not connected. */
    fun phoneNodeId(context: Context): String? {
        val app = context.applicationContext
        val byCapability = runCatching {
            val info = Tasks.await(
                Wearable.getCapabilityClient(app)
                    .getCapability(WatchProtocol.CAPABILITY_PHONE, CapabilityClient.FILTER_REACHABLE),
                TIMEOUT_SEC,
                TimeUnit.SECONDS,
            )
            info.nodes.firstOrNull { it.isNearby }?.id ?: info.nodes.firstOrNull()?.id
        }.getOrNull()
        val connected = byCapability != null
        WatchStore.setPhoneConnected(connected)
        return byCapability
    }

    /** One-shot refresh check when the user opens the watch app (never polled in a loop). */
    fun checkConnectionAndSync(context: Context) {
        val app = context.applicationContext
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

    /**
     * Send Mark done or Snooze for a to-do (never Send or Do it). Applies optimistically and queues offline if the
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

    /** Stream one completed 30-second WAV chunk to the phone over ChannelClient. */
    fun streamAudioChunk(context: Context, sessionId: String, seq: Int): Boolean {
        val app = context.applicationContext
        val node = phoneNodeId(app) ?: return false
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

    /** Send every queued Mark done / Snooze with its own id and pairing; each stays queued until the phone acks it. */
    private fun flushQueued(app: Context, node: String) {
        WatchStore.queue().flush { item ->
            if (item.pairing.isEmpty()) return@flush true // waits until the phone names its Machine (bindUnpaired)
            val sent = sendJson(
                app,
                node,
                WatchProtocol.PATH_DECIDE,
                JSONObject().put("id", item.id).put("todo_id", item.todoId).put("action", item.action).put("pairing", item.pairing),
            )
            if (!sent) WatchStore.setPhoneConnected(false)
            sent
        }
    }

    /** Send now on the Record screen: try every waiting recording again. */
    fun retryPending(context: Context) {
        checkConnectionAndSync(context)
    }

    private fun flushPendingRecordings(app: Context, node: String) {
        for (sid in WatchStore.pendingAudioSessions(app)) {
            val chunks = WatchStore.pendingAudioChunks(app, sid)
            var allStreamed = true
            for (seq in chunks) {
                if (!streamAudioChunk(app, sid, seq)) {
                    allStreamed = false
                    break
                }
            }
            if (!allStreamed) continue
            WatchStore.readPendingMeetingFinish(app, sid)?.let { sendFinish(app, node, it) }
        }
    }

    private fun readCachedDataItem(app: Context) {
        runCatching {
            val uri = Uri.Builder().scheme("wear").path(WatchProtocol.DATA_TODOS).build()
            val buffer = Tasks.await(Wearable.getDataClient(app).getDataItems(uri), TIMEOUT_SEC, TimeUnit.SECONDS)
            try {
                for (item in buffer) {
                    val map = DataMapItem.fromDataItem(item).dataMap
                    applyTodosDataMap(app, map.getBoolean("signed_in", true), map.getInt("count", 0), map.getString("todos_json", "[]"), map.getString("updated_at", ""), map.getString("pairing", ""))
                }
            } finally {
                buffer.release()
            }
        }
    }

    internal fun applyTodosDataMap(context: Context, signedIn: Boolean, count: Int, todosJson: String?, updatedAt: String?, pairing: String?) {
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
            ),
        )
    }

    /** Push immediate updates to both Tiles and the watch face Complication (zero polling). */
    fun requestSurfaceUpdates(context: Context) {
        val app = context.applicationContext
        runCatching { TileService.getUpdater(app).requestUpdate(TodosTileService::class.java) }
        runCatching { TileService.getUpdater(app).requestUpdate(TalkTileService::class.java) }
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
