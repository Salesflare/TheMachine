package computer.themachine.app.wear

import com.google.android.gms.wearable.CapabilityInfo
import com.google.android.gms.wearable.DataEvent
import com.google.android.gms.wearable.DataEventBuffer
import com.google.android.gms.wearable.DataMapItem
import com.google.android.gms.wearable.MessageEvent
import com.google.android.gms.wearable.WearableListenerService
import java.nio.charset.StandardCharsets
import org.json.JSONObject

/**
 * Receives pushes from the companion phone app over the Wearable Data Layer:
 * - /machine/todos (DataClient): refreshes cached "For you" to-dos, Tiles, and Complication.
 * - /machine/wear/talk/reply: displays the Machine's short reply for one press to talk.
 * - /machine/wear/action/ack: clears confirmed Mark done / Snooze actions from the watch offline queue.
 * - /machine/wear/meeting/ack: deletes the watch's local WAV chunk immediately once the Machine confirms receipt.
 * - /machine/wear/meeting/done: deletes the session folder and shows the meeting notes confirmation.
 * - Capability machine_phone: tracks phone availability and flushes offline actions + pending audio on reconnect.
 */
class WearDataListenerService : WearableListenerService() {
    override fun onDataChanged(events: DataEventBuffer) {
        val app = applicationContext
        WatchStore.init(app)
        var changed = false
        for (event in events) {
            if (event.type == DataEvent.TYPE_CHANGED && event.dataItem.uri.path == WatchProtocol.DATA_TODOS) {
                val map = DataMapItem.fromDataItem(event.dataItem).dataMap
                PhoneBridge.applyTodosDataMap(
                    app,
                    signedIn = map.getBoolean("signed_in", true),
                    count = map.getInt("count", 0),
                    todosJson = map.getString("todos_json", "[]"),
                    updatedAt = map.getString("updated_at", ""),
                )
                changed = true
            }
        }
        if (changed) PhoneBridge.requestSurfaceUpdates(app)
    }

    override fun onMessageReceived(event: MessageEvent) {
        val app = applicationContext
        WatchStore.init(app)
        WatchStore.setPhoneConnected(true)
        val json = runCatching { JSONObject(String(event.data, StandardCharsets.UTF_8)) }.getOrNull() ?: return
        when (event.path) {
            WatchProtocol.PATH_TALK_REPLY -> {
                val reqId = json.optString("id", "")
                if (reqId.isNotEmpty()) WatchStore.removeQueued(app, reqId)
                val spoken = (WatchStore.talkState.value as? TalkUiState.Sending)?.spokenText.orEmpty()
                if (json.optBoolean("ok", false)) {
                    WatchStore.setTalkState(
                        TalkUiState.Replied(
                            spokenText = spoken,
                            kind = json.optString("kind", "chat"),
                            reply = json.optString("reply", ""),
                            title = json.optString("title", ""),
                        ),
                    )
                } else {
                    val error = json.optString("error", "").ifBlank { getString(R.string.phone_not_connected) }
                    WatchStore.setTalkState(TalkUiState.Error(spoken, error))
                }
            }
            WatchProtocol.PATH_ACTION_ACK -> {
                val id = json.optString("id", "")
                if (id.isNotEmpty()) {
                    WatchStore.removeQueued(app, id)
                    PhoneBridge.requestSurfaceUpdates(app)
                }
            }
            WatchProtocol.PATH_MEETING_ACK -> {
                val sid = json.optString("session_id", "")
                val seq = json.optInt("seq", -1)
                if (json.optBoolean("ok", false) && seq >= 0) {
                    WatchStore.onMeetingChunkAcked(app, sid, seq)
                }
            }
            WatchProtocol.PATH_MEETING_DONE -> {
                val sid = json.optString("session_id", "")
                WatchStore.onMeetingDone(
                    context = app,
                    sessionId = sid,
                    ok = json.optBoolean("ok", false),
                    matched = json.optBoolean("matched", false),
                    title = json.optString("title", ""),
                    writingNotes = json.optBoolean("writing_notes", false),
                    empty = json.optBoolean("empty", false),
                    error = json.optString("error", ""),
                )
            }
        }
    }

    override fun onCapabilityChanged(capabilityInfo: CapabilityInfo) {
        if (capabilityInfo.name != WatchProtocol.CAPABILITY_PHONE) return
        val app = applicationContext
        WatchStore.init(app)
        val connected = capabilityInfo.nodes.isNotEmpty()
        WatchStore.setPhoneConnected(connected)
        if (connected) {
            PhoneBridge.onPhoneReconnected(app)
        } else {
            PhoneBridge.requestSurfaceUpdates(app)
        }
    }
}
