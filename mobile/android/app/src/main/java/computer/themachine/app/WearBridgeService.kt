package computer.themachine.app

import com.google.android.gms.tasks.Tasks
import com.google.android.gms.wearable.CapabilityInfo
import com.google.android.gms.wearable.ChannelClient
import com.google.android.gms.wearable.MessageEvent
import com.google.android.gms.wearable.Wearable
import com.google.android.gms.wearable.WearableListenerService
import java.io.ByteArrayOutputStream
import java.nio.charset.StandardCharsets
import java.util.concurrent.Executors
import java.util.concurrent.TimeUnit
import org.json.JSONObject

/**
 * WearableListenerService on the phone app: receives Talk live channels, a to-do's page, Mark done / Snooze, refresh requests, and
 * ChannelClient audio chunk streams from the paired Wear OS watch. All work runs off the main thread through
 * WearBridgeLogic using the phone's existing Machine sign-in; the watch never holds credentials.
 */
class WearBridgeService : WearableListenerService() {
    private val executor = Executors.newSingleThreadExecutor()
    /** A to-do open on the watch: its owner looks at it, so it never waits behind a recording's upload. */
    private val page = Executors.newFixedThreadPool(2)

    override fun onMessageReceived(event: MessageEvent) {
        val app = applicationContext
        val nodeId = event.sourceNodeId
        val path = event.path
        if (path == WearTalkProtocol.PATH_TALK_KEEP) {
            // Here, inside the callback: Android allows the foreground service's renewal only while it is delivered
            WearTalkSessionManager.keepForeground(app)
            return
        }
        val payload = runCatching {
            val raw = String(event.data, StandardCharsets.UTF_8)
            if (raw.isBlank()) emptyMap() else GeminiLink.plain(JSONObject(raw))
        }.getOrDefault(emptyMap())

        if (path == WearBridgeLogic.PATH_TODO) {
            page.execute { WearSync.logic(app).handleTodo(nodeId, payload) }
            return
        }
        executor.execute {
            val logic = WearSync.logic(app)
            WearSync.ensurePeriodic(app)
            when (path) {
                WearBridgeLogic.PATH_DECIDE -> logic.handleDecide(nodeId, payload)
                WearBridgeLogic.PATH_ADD -> logic.handleAdd(nodeId, payload)
                WearBridgeLogic.PATH_UNDO_ADD -> logic.handleUndoAdd(nodeId, payload)
                WearBridgeLogic.PATH_REFRESH -> logic.refreshTodos(force = true)
                WearBridgeLogic.PATH_MEETING_FINISH -> {
                    if (!logic.handleMeetingFinish(nodeId, payload)) {
                        WearSync.scheduleAudioFlush(app)
                    }
                }
                WearBridgeLogic.PATH_MEETING_DISCARD -> logic.handleMeetingDiscard(payload)
            }
        }
    }

    override fun onChannelOpened(channel: ChannelClient.Channel) {
        val talkSession = WearTalkProtocol.parseTalkChannelPath(channel.path)
        if (talkSession != null) {
            WearTalkSessionManager.handleChannel(applicationContext, channel, talkSession)
            return
        }
        val parsed = WearBridgeLogic.parseChunkPath(channel.path) ?: run {
            runCatching { Wearable.getChannelClient(applicationContext).close(channel) }
            return
        }
        val (pairing, sessionId, seq) = parsed
        val nodeId = channel.nodeId
        val app = applicationContext
        executor.execute {
            val client = Wearable.getChannelClient(app)
            val bytes = try {
                val input = Tasks.await(client.getInputStream(channel), 30, TimeUnit.SECONDS)
                val out = ByteArrayOutputStream()
                input.use { stream ->
                    val buf = ByteArray(16 * 1024)
                    while (out.size() <= WearBridgeLogic.MAX_CHUNK_BYTES) {
                        val n = stream.read(buf)
                        if (n <= 0) break
                        out.write(buf, 0, n)
                    }
                }
                if (out.size() > WearBridgeLogic.MAX_CHUNK_BYTES) null else out.toByteArray()
            } catch (e: Exception) {
                null
            } finally {
                runCatching { Tasks.await(client.close(channel), 5, TimeUnit.SECONDS) }
            }
            if (bytes != null && bytes.isNotEmpty()) {
                val confirmed = WearSync.logic(app).handleMeetingChunk(nodeId, pairing, sessionId, seq, bytes)
                if (!confirmed) WearSync.scheduleAudioFlush(app)
            }
        }
    }

    override fun onCapabilityChanged(capabilityInfo: CapabilityInfo) {
        if (capabilityInfo.name != WearBridgeLogic.CAPABILITY_WATCH) return
        val app = applicationContext
        executor.execute {
            if (capabilityInfo.nodes.isEmpty()) {
                if (!RobotWidget.placed(app)) WearSync.cancelPeriodic(app)
            } else { // the watch app just installed or came back: its to-dos now, not after the phone app opens
                WearSync.ensurePeriodic(app)
                WearSync.logic(app).refreshTodos(force = true)
            }
        }
    }

    override fun onDestroy() {
        executor.shutdown()
        page.shutdown()
        super.onDestroy()
    }
}
