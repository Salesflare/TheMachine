package computer.themachine.app

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Unit tests for the phone's Wear OS bridge (WearBridgeLogic): Talk, To-dos (no Send / Do it), 15-minute throttle,
 * chunked meeting upload + immediate audio deletion upon Machine confirmation, and sign-out cleanup.
 */
class WearBridgeLogicTest {
    private val todoA = "a".repeat(16)
    private val todoB = "b".repeat(16)
    private val session = "sess_12345678"

    private class FakeMachine : WearBridgeLogic.MachineClient {
        var isSignedIn = true
        var decideResult = true
        val actions = mutableListOf<Triple<String, Map<String, Any?>, String?>>()
        val decided = mutableListOf<String>()
        val answers = mutableMapOf<String, WearBridgeLogic.Answer>()

        override fun signedIn() = isSignedIn
        override fun act(
            action: String,
            args: Map<String, Any?>,
            uploadHeader: String?,
            timeoutMs: Int,
        ): WearBridgeLogic.Answer {
            actions.add(Triple(action, args, uploadHeader))
            return answers[action] ?: WearBridgeLogic.Answer(200, mapOf("ok" to true))
        }

        override fun decide(body: String): Boolean {
            decided.add(body)
            return decideResult
        }
    }

    private class FakeAudio : WearBridgeLogic.AudioStore {
        val chunks = mutableMapOf<Pair<String, Int>, ByteArray>()
        val segments = mutableMapOf<String, MutableList<WearBridgeLogic.Segment>>()
        val finishes = mutableMapOf<String, WearBridgeLogic.PendingFinish>()
        var prunedAt: Long? = null

        override fun saveChunk(sessionId: String, seq: Int, bytes: ByteArray) {
            chunks[sessionId to seq] = bytes
        }

        override fun readChunk(sessionId: String, seq: Int): ByteArray? = chunks[sessionId to seq]

        override fun deleteChunk(sessionId: String, seq: Int) {
            chunks.remove(sessionId to seq)
        }

        override fun saveSegment(sessionId: String, seq: Int, text: String, seconds: Double) {
            val list = segments.getOrPut(sessionId) { mutableListOf() }
            list.removeAll { it.seq == seq }
            list.add(WearBridgeLogic.Segment(seq, text, seconds))
        }

        override fun readSegments(sessionId: String): List<WearBridgeLogic.Segment> =
            segments[sessionId]?.sortedBy { it.seq }.orEmpty()

        override fun pendingChunks(sessionId: String): List<Int> =
            chunks.keys.filter { it.first == sessionId }.map { it.second }.sorted()

        override fun savePendingFinish(sessionId: String, startedAt: String, endedAt: String, totalChunks: Int) {
            finishes[sessionId] = WearBridgeLogic.PendingFinish(sessionId, startedAt, endedAt, totalChunks)
        }

        override fun readPendingFinish(sessionId: String): WearBridgeLogic.PendingFinish? = finishes[sessionId]

        override fun allSessions(): List<String> =
            (chunks.keys.map { it.first } + finishes.keys + segments.keys).distinct().sorted()

        override fun clearSession(sessionId: String) {
            chunks.keys.removeAll { it.first == sessionId }
            segments.remove(sessionId)
            finishes.remove(sessionId)
        }

        override fun pruneStale(nowMs: Long) {
            prunedAt = nowMs
        }
    }

    private class FakeWatch : WearBridgeLogic.WatchReply {
        val sent = mutableListOf<Triple<String, String, Map<String, Any?>>>()
        val snapshots = mutableListOf<WearBridgeLogic.TodoSnapshot>()

        override fun send(nodeId: String, path: String, payload: Map<String, Any?>) {
            sent.add(Triple(nodeId, path, payload))
        }

        override fun pushTodos(snapshot: WearBridgeLogic.TodoSnapshot) {
            snapshots.add(snapshot)
        }
    }

    private fun build(clockMs: () -> Long = { 10_000_000L }): Triple<WearBridgeLogic, FakeMachine, Pair<FakeAudio, FakeWatch>> {
        val m = FakeMachine()
        val a = FakeAudio()
        val w = FakeWatch()
        return Triple(WearBridgeLogic(m, a, w, clockMs), m, a to w)
    }

    @Test
    fun decideAllowsOnlyMarkDoneAndSnoozeNeverSendOrDoIt() {
        val (logic, machine, pair) = build()
        val watch = pair.second
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 1, "todos" to emptyList<Any>(), "updated_at" to "2026-12-07T14:00:00Z"))

        for (forbidden in listOf("prepare", "accept", "send", "confirm", "draft", "delete")) {
            logic.handleDecide("watch-1", mapOf("id" to "wear-12345678", "todo_id" to todoA, "action" to forbidden))
            assertEquals(false, watch.sent.last().third["ok"])
        }
        assertTrue(machine.decided.isEmpty())

        logic.handleDecide("watch-1", mapOf("id" to "wear-done1234", "todo_id" to todoA, "action" to "done"))
        assertEquals(true, watch.sent.last().third["ok"])
        assertEquals(1, machine.decided.size)
        assertTrue(machine.decided[0].contains("\"choice\":\"complete\""))
        assertTrue(machine.decided[0].contains("\"decision_id\":\"wear-done1234\""))

        logic.handleDecide("watch-1", mapOf("id" to "wear-snooze12", "todo_id" to todoB, "action" to "snooze"))
        assertEquals(true, watch.sent.last().third["ok"])
        assertTrue(machine.decided[1].contains("\"choice\":\"snooze\""))
        assertTrue(machine.decided[1].contains("\"snooze_option\":\"tomorrow\""))
        assertEquals(2, watch.snapshots.size) // refreshes watch to-dos after each action
    }

    @Test
    fun talkForwardsTextToMachineAndRefreshesWhenTodoAdded() {
        val (logic, machine, pair) = build()
        val watch = pair.second
        machine.answers["wear_talk"] = WearBridgeLogic.Answer(200, mapOf("kind" to "chat", "reply" to "Sam replied Tuesday."))
        logic.handleTalk("watch-1", mapOf("id" to "t1", "text" to "Did Sam reply?"))
        assertEquals(WearBridgeLogic.PATH_TALK_REPLY, watch.sent.last().second)
        assertEquals("chat", watch.sent.last().third["kind"])
        assertEquals("Sam replied Tuesday.", watch.sent.last().third["reply"])
        assertEquals(0, watch.snapshots.size)

        machine.answers["wear_talk"] = WearBridgeLogic.Answer(200, mapOf("kind" to "todo", "id" to todoA, "title" to "Buy milk", "reply" to "Added: Buy milk"))
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(
            200,
            mapOf("count" to 1, "todos" to listOf(mapOf("id" to todoA, "title" to "Buy milk", "summary" to "Buy milk")), "updated_at" to "2026-12-07T14:00:00Z"),
        )
        logic.handleTalk("watch-1", mapOf("id" to "t2", "text" to "Buy milk"))
        assertEquals("todo", watch.sent.last().third["kind"])
        assertEquals(1, watch.snapshots.size)
        assertEquals(1, watch.snapshots[0].count)
    }

    @Test
    fun refreshRespectsFifteenMinuteThrottleUnlessForced() {
        var now = 1_000_000L
        val (logic, machine, pair) = build { now }
        val watch = pair.second
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 2, "todos" to emptyList<Any>(), "updated_at" to "t1"))

        assertTrue(logic.refreshTodos(force = false))
        now += 5 * 60_000L
        assertFalse(logic.refreshTodos(force = false)) // within 15 minutes
        assertTrue(logic.refreshTodos(force = true))   // push wakeup bypasses throttle
        now += 15 * 60_000L
        assertTrue(logic.refreshTodos(force = false))  // 15 minutes elapsed
        assertEquals(3, watch.snapshots.size)
    }

    @Test
    fun meetingChunkDeletedImmediatelyAfterMachineConfirmsAndRetainedOnOffline() {
        val (logic, machine, pair) = build()
        val (audio, watch) = pair
        val wav = ByteArray(100) { 1 }

        // Offline: chunk stays staged, no ack sent
        machine.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(0, null)
        assertFalse(logic.handleMeetingChunk("watch-1", session, 0, wav))
        assertNotNull(audio.readChunk(session, 0))
        assertTrue(watch.sent.isEmpty())

        // Online: Machine confirms -> audio deleted immediately from phone and ack sent to watch
        machine.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(200, mapOf("ok" to true, "text" to "Hello team", "seconds" to 30.0))
        machine.answers["wear_meeting_finish"] = WearBridgeLogic.Answer(
            200,
            mapOf("ok" to true, "matched" to true, "title" to "Hiring sync", "writing_notes" to true),
        )
        assertTrue(logic.handleMeetingFinish("watch-1", mapOf("session_id" to session, "started_at" to "2026-12-07T14:00:00Z", "ended_at" to "2026-12-07T14:30:00Z", "chunks" to 1)))
        assertNull(audio.readChunk(session, 0))
        assertTrue(audio.allSessions().isEmpty())
        assertEquals(WearBridgeLogic.PATH_MEETING_ACK, watch.sent[0].second)
        assertEquals(true, watch.sent[0].third["ok"])
        assertEquals(WearBridgeLogic.PATH_MEETING_DONE, watch.sent[1].second)
        assertEquals("Hiring sync", watch.sent[1].third["title"])
        assertEquals("voice", machine.actions.first { it.first == "wear_meeting_chunk" }.third)
        assertEquals("meeting-notes", machine.actions.first { it.first == "wear_meeting_finish" }.third)
    }

    @Test
    fun parseChunkPathValidatesSessionAndSeqBounds() {
        assertEquals("sess_12345678" to 0, WearBridgeLogic.parseChunkPath("/machine/wear/meeting/chunk/sess_12345678/0"))
        assertEquals("sess_12345678" to 244, WearBridgeLogic.parseChunkPath("/machine/wear/meeting/chunk/sess_12345678/244"))
        assertNull(WearBridgeLogic.parseChunkPath("/machine/wear/meeting/chunk/bad/0"))
        assertNull(WearBridgeLogic.parseChunkPath("/machine/wear/meeting/chunk/sess_12345678/245"))
        assertNull(WearBridgeLogic.parseChunkPath("/machine/wear/meeting/chunk/../0"))
        assertNull(WearBridgeLogic.parseChunkPath("/other/path"))
    }

    @Test
    fun finishWaitsForFinalChannelChunkBeforeCallingMachineFinish() {
        val (logic, machine, pair) = build()
        val (audio, watch) = pair
        machine.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(200, mapOf("ok" to true, "text" to "Part one", "seconds" to 30.0))
        machine.answers["wear_meeting_finish"] = WearBridgeLogic.Answer(200, mapOf("ok" to true, "matched" to false, "title" to "Watch recording", "writing_notes" to true))

        // Finish message arrives before chunk 0 finishes transferring over ChannelClient
        assertFalse(logic.handleMeetingFinish("watch-1", mapOf("session_id" to session, "started_at" to "2026-12-07T14:00:00Z", "ended_at" to "2026-12-07T14:00:30Z", "chunks" to 1)))
        assertTrue(machine.actions.none { it.first == "wear_meeting_finish" })

        // Final chunk arrives -> uploads, deletes audio, and automatically completes finish
        assertTrue(logic.handleMeetingChunk("watch-1", session, 0, ByteArray(64) { 2 }))
        assertTrue(machine.actions.any { it.first == "wear_meeting_finish" })
        assertTrue(audio.allSessions().isEmpty())
        assertEquals(WearBridgeLogic.PATH_MEETING_DONE, watch.sent.last().second)
    }

    @Test
    fun signOutClearsPendingAudioAndPushesSignedOutToWatch() {
        val (logic, _, pair) = build()
        val (audio, watch) = pair
        audio.saveChunk(session, 0, ByteArray(16))
        logic.onSignedOut()
        assertTrue(audio.allSessions().isEmpty())
        assertEquals(1, watch.snapshots.size)
        assertFalse(watch.snapshots[0].signedIn)
    }
}
