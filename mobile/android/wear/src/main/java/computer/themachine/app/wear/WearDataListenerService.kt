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
 * - /machine/wear/action/ack: clears Mark done / Snooze from the watch queue once done, refused (with a note) or
 *   made for another Machine (with a note); keeps it queued when it couldn't get through.
 * - /machine/wear/todo/answer: the answer to the to-do that is open (TodoLink), kept in memory only.
 * - /machine/wear/todo/ended: a run started here ended (RunEnd): felt, and shown as a notification.
 * - /machine/wear/meeting/ack: deletes the watch's local WAV chunk immediately once the Machine confirms receipt.
 * - /machine/wear/meeting/done: deletes the session folder and shows the meeting notes confirmation (or, for a
 *   recording made for another Machine, deletes it with a note).
 * - Capability machine_phone: tracks phone availability and flushes offline actions + pending audio on reconnect.
 */
class WearDataListenerService : WearableListenerService() {
    override fun onDataChanged(events: DataEventBuffer) {
        val app = applicationContext
        WatchStore.init(app)
        var changed = false
        val before = WatchStore.currentTodos(app)
        for (event in events) {
            if (event.type == DataEvent.TYPE_CHANGED && event.dataItem.uri.path == WatchProtocol.DATA_TODOS) {
                val map = DataMapItem.fromDataItem(event.dataItem).dataMap
                if (!PhoneBridge.fromOwnersPhone(app, event.dataItem.uri.host.orEmpty(), map.getBoolean("signed_in", true))) continue
                PhoneBridge.applyTodosDataMap(
                    app,
                    signedIn = map.getBoolean("signed_in", true),
                    count = map.getInt("count", 0),
                    todosJson = map.getString("todos_json", "[]"),
                    updatedAt = map.getString("updated_at", ""),
                    pairing = map.getString("pairing", ""),
                    preparing = map.getInt("preparing", 0),
                    listen = map.getBoolean("listen", false),
                    meetingsJson = map.getString("meetings_json"),
                )
                changed = true
            }
        }
        if (changed) PhoneBridge.todosArrived(app, before)
    }

    override fun onMessageReceived(event: MessageEvent) {
        val app = applicationContext
        WatchStore.init(app)
        WatchStore.setPhoneConnected(true)
        val json = runCatching { JSONObject(String(event.data, StandardCharsets.UTF_8)) }.getOrNull() ?: return
        when (event.path) {
            WatchProtocol.PATH_ACTION_ACK -> {
                val id = json.optString("id", "")
                if (id.isNotEmpty()) {
                    WatchStore.onActionAck(
                        app,
                        id,
                        ok = json.optBoolean("ok", false),
                        permanent = json.optBoolean("permanent", false),
                        dropped = json.optBoolean("dropped", false),
                        error = json.optString("error", ""),
                    )
                    PhoneBridge.requestSurfaceUpdates(app)
                }
            }
            WatchProtocol.PATH_TODO_ANSWER -> TodoLink.onAnswer(json)
            WatchProtocol.PATH_ENDED -> RunEnd.arrived(app, json)
            WatchProtocol.PATH_ADD_ACK -> {
                val id = json.optString("id", "")
                if (id.isNotEmpty()) {
                    val takeBack = WatchStore.onAddAck(
                        app,
                        id,
                        undo = json.optBoolean("undo", false),
                        ok = json.optBoolean("ok", false),
                        permanent = json.optBoolean("permanent", false),
                        dropped = json.optBoolean("dropped", false),
                        error = json.optString("error", ""),
                        title = json.optString("title", ""),
                    )
                    if (takeBack != null) PhoneBridge.sendUndoAdd(app, takeBack)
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
                    dropped = json.optBoolean("dropped", false),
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
