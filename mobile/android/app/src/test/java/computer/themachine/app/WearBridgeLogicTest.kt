package computer.themachine.app

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Unit tests for the phone's Wear OS bridge (WearBridgeLogic): To-dos (what waits offline is never Send or Do it; a to-do's page is live), 15-minute throttle, chunked
 * meeting upload + immediate audio deletion upon Machine confirmation, items tied to the Machine they were made for,
 * transient vs permanent decide failures, and sign-out cleanup.
 */
class WearBridgeLogicTest {
    private val todoA = "a".repeat(16)
    private val todoB = "b".repeat(16)
    private val session = "sess_12345678"
    private val machineA = WearBridgeLogic.pairingOf("https://a.example/")
    private val machineB = WearBridgeLogic.pairingOf("https://b.example/")

    private class FakeMachine : WearBridgeLogic.MachineClient {
        var isSignedIn = true
        var pairingNow = WearBridgeLogic.pairingOf("https://a.example/")
        var decideResult = WearBridgeLogic.Answer(200, mapOf("ok" to true))
        val actions = mutableListOf<Triple<String, Map<String, Any?>, String?>>()
        val decided = mutableListOf<String>()
        val answers = mutableMapOf<String, WearBridgeLogic.Answer>()

        override fun signedIn() = isSignedIn
        override fun pairing() = pairingNow
        override fun act(
            action: String,
            args: Map<String, Any?>,
            uploadHeader: String?,
            timeoutMs: Int,
            pinnedTo: String?,
        ): WearBridgeLogic.Answer {
            if (pinnedTo != null && pinnedTo != pairingNow) return WearBridgeLogic.Answer(0, null) // like WearMachineClient
            actions.add(Triple(action, args, uploadHeader))
            return (answers[action] ?: WearBridgeLogic.Answer(200, mapOf("ok" to true))).also { afterAct?.invoke(action) }
        }
        var afterAct: ((String) -> Unit)? = null

        override fun decide(body: String): WearBridgeLogic.Answer {
            decided.add(body)
            return decideResult
        }
    }

    private class FakeAudio : WearBridgeLogic.AudioStore {
        val chunks = mutableMapOf<Pair<String, Int>, ByteArray>()
        val segments = mutableMapOf<String, MutableList<WearBridgeLogic.Segment>>()
        val finishes = mutableMapOf<String, WearBridgeLogic.PendingFinish>()
        val pairings = mutableMapOf<String, String>()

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
            pairings.remove(sessionId)
        }

        override fun bind(sessionId: String, pairing: String) {
            pairings.putIfAbsent(sessionId, pairing)
        }

        override fun pairingOf(sessionId: String): String = pairings[sessionId].orEmpty()

        val events = mutableMapOf<String, Long>()
        override fun eventOf(sessionId: String): Long? = events[sessionId]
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

    private fun todo(kind: String, vararg more: Pair<String, Any?>) = mapOf("rid" to "wear-ask12345", "kind" to kind, "id" to todoA, "pairing" to machineA) + more

    @Test
    fun aTodosPageAsksOnlyItsOwnActionsWithTheirOwnArguments() {
        val (logic, machine, pair) = build()
        machine.answers["wear_todo"] = WearBridgeLogic.Answer(200, mapOf("title" to "Reply to Dana"))
        logic.handleTodo("watch-1", todo("open", "text" to "not for this one"))
        assertEquals(listOf<Triple<String, Map<String, Any?>, String?>>(Triple("wear_todo", mapOf("id" to todoA), null)), machine.actions)
        val answer = pair.second.sent.single()
        assertEquals(WearBridgeLogic.PATH_TODO_ANSWER, answer.second)
        assertEquals(mapOf("rid" to "wear-ask12345", "kind" to "open", "id" to todoA, "ok" to true, "why" to "", "body" to mapOf("title" to "Reply to Dana")), answer.third)

        for (kind in listOf("decide", "wear_send", "confirm_action", "")) logic.handleTodo("watch-1", todo(kind))
        logic.handleTodo("watch-1", todo("open") + ("id" to "../x"))
        assertEquals(1, machine.actions.size)
        assertEquals(1, pair.second.sent.size)
    }

    @Test
    fun aDraftGoesWithTheWatchsOwnMarksAndTheListFollows() {
        val (logic, machine, _) = build()
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 0, "todos" to emptyList<Any>(), "updated_at" to "2026-12-07T14:00:00Z"))
        val marks = arrayOf<Pair<String, Any?>>("revision" to "r1", "digest" to "d1", "approval" to "wear-send1234")
        logic.handleTodo("watch-1", todo("send", *marks, "to" to "someone@else.example"))
        assertEquals("wear_send" to (mapOf<String, Any?>("id" to todoA) + marks), machine.actions[0].first to machine.actions[0].second)
        assertEquals("wear_todos", machine.actions[1].first)
    }

    @Test
    fun onlyARunTheWatchStartedAndWillTellOfIsRemembered() {
        val m = FakeMachine()
        val started = mutableListOf<String>()
        val logic = WearBridgeLogic(m, FakeAudio(), FakeWatch(), { 10_000_000L }, onStarted = { started += it })
        m.answers["wear_act"] = WearBridgeLogic.Answer(200, mapOf("ok" to true))
        for (press in listOf("done", "snooze")) logic.handleTodo("watch-1", todo("act", "do" to press, "tells" to "1"))
        logic.handleTodo("watch-1", todo("act", "do" to "say", "text" to "Ask the seller")) // an older watch, or one that may not notify
        assertEquals(emptyList<String>(), started)
        logic.handleTodo("watch-1", todo("act", "do" to "say", "text" to "Ask the seller", "tells" to "1"))
        assertEquals(listOf(todoA), started)
        assertFalse("the Machine isn't asked with it", m.actions.any { "tells" in it.second })
    }

    @Test
    fun aTodosPageSaysWhyItGotNoAnswer() {
        val (logic, machine, pair) = build()
        fun why(answer: WearBridgeLogic.Answer): Any? {
            machine.answers["wear_todo"] = answer
            logic.handleTodo("watch-1", todo("open"))
            return pair.second.sent.last().third["why"]
        }
        assertEquals("old", why(WearBridgeLogic.Answer(403, mapOf("error" to "Operation is not available here"))))
        assertEquals("signin", why(WearBridgeLogic.Answer(401, null)))
        assertEquals("reach", why(WearBridgeLogic.Answer(0, null)))
        assertEquals("This to-do changed.", why(WearBridgeLogic.Answer(400, mapOf("error" to "This to-do changed."))))
        machine.pairingNow = machineB
        val before = machine.actions.size
        assertEquals("dropped", why(WearBridgeLogic.Answer(200, emptyMap())))
        machine.isSignedIn = false
        assertEquals("signin", why(WearBridgeLogic.Answer(200, emptyMap())))
        assertEquals(before, machine.actions.size)
    }

    @Test
    fun decideAllowsOnlyMarkDoneAndSnoozeNeverSendOrDoIt() {
        val (logic, machine, pair) = build()
        val watch = pair.second
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 1, "todos" to emptyList<Any>(), "updated_at" to "2026-12-07T14:00:00Z"))

        for (forbidden in listOf("prepare", "accept", "send", "confirm", "draft", "delete")) {
            logic.handleDecide("watch-1", mapOf("id" to "wear-12345678", "todo_id" to todoA, "action" to forbidden, "pairing" to machineA))
            assertEquals(false, watch.sent.last().third["ok"])
        }
        assertTrue(machine.decided.isEmpty())

        logic.handleDecide("watch-1", mapOf("id" to "wear-done1234", "todo_id" to todoA, "action" to "done", "pairing" to machineA))
        assertEquals(true, watch.sent.last().third["ok"])
        assertEquals(1, machine.decided.size)
        assertTrue(machine.decided[0].contains("\"choice\":\"complete\""))
        assertTrue(machine.decided[0].contains("\"decision_id\":\"wear-done1234\""))

        logic.handleDecide("watch-1", mapOf("id" to "wear-snooze12", "todo_id" to todoB, "action" to "snooze", "pairing" to machineA))
        assertEquals(true, watch.sent.last().third["ok"])
        assertTrue(machine.decided[1].contains("\"choice\":\"snooze\""))
        assertTrue(machine.decided[1].contains("\"snooze_option\":\"tomorrow\""))
        assertEquals(2, watch.snapshots.size) // refreshes watch to-dos after each action
    }

    @Test
    fun addByVoiceGoesToItsOwnMachineOnceWithTitleBackAndUndo() {
        val (logic, machine, pair) = build()
        val watch = pair.second
        val add = mapOf("id" to "wear-add-12345678", "text" to "Call the plumber", "pairing" to machineA)

        machine.answers["wear_add"] = WearBridgeLogic.Answer(0, null) // Machine unreachable: kept on the watch, same id
        logic.handleAdd("watch-1", add)
        var ack = watch.sent.last().third
        assertEquals(listOf(false, false, false), listOf(ack["ok"], ack["permanent"], ack["dropped"]))

        machine.answers["wear_add"] = WearBridgeLogic.Answer(200, mapOf("id" to todoA, "title" to "Call the plumber"))
        logic.handleAdd("watch-1", add)
        ack = watch.sent.last().third
        assertEquals(WearBridgeLogic.PATH_ADD_ACK, watch.sent.last().second)
        assertEquals(listOf(true, todoA, "Call the plumber"), listOf(ack["ok"], ack["todo_id"], ack["title"]))
        assertEquals(listOf(mapOf<String, Any?>("id" to "wear-add-12345678", "text" to "Call the plumber")),
            machine.actions.filter { it.first == "wear_add" }.map { it.second }.distinct())

        logic.handleAdd("watch-1", add + ("pairing" to machineB)) // made for another Machine: never goes here
        assertEquals(true, watch.sent.last().third["dropped"])
        logic.handleAdd("watch-1", add + ("text" to "  "))
        assertEquals(true, watch.sent.last().third["permanent"])
        assertEquals(2, machine.actions.count { it.first == "wear_add" }) // neither of those two reached the Machine

        logic.handleUndoAdd("watch-1", mapOf("id" to "wear-add-12345678", "pairing" to machineA))
        ack = watch.sent.last().third
        assertEquals(listOf(true, true), listOf(ack["undo"], ack["ok"]))
        assertEquals(mapOf<String, Any?>("id" to "wear-add-12345678"), machine.actions.last { it.first == "wear_undo_add" }.second)
        machine.answers["wear_undo_add"] = WearBridgeLogic.Answer(400, mapOf("error" to "Too late to undo. Mark it done instead."))
        logic.handleUndoAdd("watch-1", mapOf("id" to "wear-add-12345678", "pairing" to machineA))
        assertEquals("Too late to undo. Mark it done instead.", watch.sent.last().third["error"])
    }

    @Test
    fun decideKeepsTransientFailuresQueuedAndSaysWhyOnRefusal() {
        val (logic, machine, pair) = build()
        val watch = pair.second
        val decide = mapOf("id" to "wear-retry123", "todo_id" to todoA, "action" to "done", "pairing" to machineA)

        machine.decideResult = WearBridgeLogic.Answer(0, null) // Machine unreachable: the watch keeps it, same id
        logic.handleDecide("watch-1", decide)
        var ack = watch.sent.last().third
        assertEquals(listOf(false, false, false), listOf(ack["ok"], ack["permanent"], ack["dropped"]))
        assertEquals("wear-retry123", ack["id"])

        machine.isSignedIn = false // signed out on the phone: kept too
        logic.handleDecide("watch-1", decide)
        assertEquals(false, watch.sent.last().third["permanent"])
        machine.isSignedIn = true

        machine.decideResult = WearBridgeLogic.Answer(400, mapOf("error" to "That to-do is gone."))
        logic.handleDecide("watch-1", decide)
        ack = watch.sent.last().third
        assertEquals(true, ack["permanent"])
        assertEquals("That to-do is gone.", ack["error"])

        machine.decideResult = WearBridgeLogic.Answer(200, mapOf("ok" to true))
        logic.handleDecide("watch-1", decide)
        assertEquals(true, watch.sent.last().third["ok"])
        assertTrue(machine.decided.all { it.contains("\"decision_id\":\"wear-retry123\"") })
    }

    @Test
    fun itemsMadeForAnotherMachineAreNeverSentThereAndDropped() {
        val (logic, machine, pair) = build()
        val (audio, watch) = pair
        machine.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(0, null)
        // Recorded while signed in to Machine A: the phone holds a chunk it couldn't upload yet
        assertFalse(logic.handleMeetingChunk("watch-1", machineA, session, 0, ByteArray(32) { 1 }))
        assertEquals(machineA, audio.pairingOf(session))

        machine.pairingNow = machineB // the owner switched the phone to Machine B
        machine.actions.clear()
        machine.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(200, mapOf("ok" to true, "text" to "x", "seconds" to 30.0))
        assertTrue(logic.flushAllPending(listOf("watch-1")))
        assertTrue(machine.actions.none { it.first.startsWith("wear_meeting") })
        assertTrue(audio.allSessions().isEmpty())
        assertEquals(WearBridgeLogic.PATH_MEETING_DONE, watch.sent.last().second)
        assertEquals(true, watch.sent.last().third["dropped"])

        // The watch's own copies of A's chunk, finish and Mark done are refused the same way
        assertTrue(logic.handleMeetingChunk("watch-1", machineA, "sess_old12345", 1, ByteArray(32) { 1 }))
        assertTrue(logic.handleMeetingFinish("watch-1", mapOf("session_id" to "sess_old12345", "pairing" to machineA, "chunks" to 2)))
        logic.handleDecide("watch-1", mapOf("id" to "wear-oldmach1", "todo_id" to todoA, "action" to "done", "pairing" to machineA))
        assertEquals(true, watch.sent.last().third["dropped"])
        logic.handleDecide("watch-1", mapOf("id" to "wear-nopair12", "todo_id" to todoA, "action" to "done"))
        assertEquals(true, watch.sent.last().third["dropped"])
        assertTrue(machine.actions.none { it.first.startsWith("wear_meeting") })
        assertTrue(machine.decided.isEmpty())
        assertTrue(audio.allSessions().isEmpty())

        // Made for B: goes to B
        assertTrue(logic.handleMeetingChunk("watch-1", machineB, "sess_new12345", 0, ByteArray(32) { 1 }))
        assertTrue(machine.actions.any { it.first == "wear_meeting_chunk" })
    }

    @Test
    fun aWaitingRecordingIsNeverDeletedByAgeOnlyByDiscard() {
        var now = 1_000_000L
        val (logic, machine, pair) = build { now }
        val audio = pair.first
        machine.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(0, null)
        assertFalse(logic.handleMeetingChunk("watch-1", machineA, session, 0, ByteArray(32) { 1 }))
        now += 7 * 24 * 3_600_000L
        assertFalse(logic.flushAllPending(listOf("watch-1")))
        assertNotNull(audio.readChunk(session, 0))
        logic.handleMeetingDiscard(mapOf("session_id" to session))
        assertTrue(audio.allSessions().isEmpty())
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
    fun signingInWakesTheWatchAtOnceAlsoRightAfterItAskedWhileSignedOut() {
        val (logic, machine, pair) = build()
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 2, "todos" to emptyList<Any>(), "updated_at" to "t1"))
        machine.isSignedIn = false
        assertTrue(logic.refreshTodos(force = true)) // the watch asks
        assertFalse(pair.second.snapshots.last().signedIn)
        machine.isSignedIn = true
        assertTrue(logic.refreshTodos(force = false)) // the dashboard opens
        assertTrue(pair.second.snapshots.last().signedIn)
    }

    @Test
    fun howManyArePreparingReachesTheWatchsRobotWithinTheCount() {
        val (logic, machine, pair) = build()
        val watch = pair.second
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 2, "preparing" to 1, "todos" to emptyList<Any>(), "updated_at" to "t1"))
        assertTrue(logic.refreshTodos(force = true))
        assertEquals(1, watch.snapshots.last().preparing)
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 2, "preparing" to 9, "todos" to emptyList<Any>(), "updated_at" to "t2"))
        assertTrue(logic.refreshTodos(force = true))
        assertEquals(2, watch.snapshots.last().preparing)
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 2, "todos" to emptyList<Any>(), "updated_at" to "t3"))
        assertTrue(logic.refreshTodos(force = true))
        assertEquals(0, watch.snapshots.last().preparing) // an older Machine says nothing: never busy
    }

    @Test
    fun theStepOfARunningTodoReachesTheWatchsRobotAtWork() {
        val (logic, machine, pair) = build()
        val row = mapOf("id" to "a".repeat(16), "title" to "Reply to Sam", "summary" to "")
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 2, "preparing" to 1, "updated_at" to "t1", "todos" to listOf(
            row + mapOf("look" to "read", "step" to "Reading the messages"), row + mapOf("id" to "b".repeat(16)))))
        assertTrue(logic.refreshTodos(force = true))
        val todos = pair.second.snapshots.last().todos
        assertEquals(listOf("read", null), todos.map { it.look })
        assertEquals(listOf("Reading the messages", ""), todos.map { it.step })
    }

    @Test
    fun listenAllDayReachesTheWatchOnlyWhenTheMachineSaysSo() {
        val (logic, machine, pair) = build()
        val watch = pair.second
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 0, "todos" to emptyList<Any>(), "updated_at" to "t1"))
        assertTrue(logic.refreshTodos(force = true))
        assertFalse(watch.snapshots.last().listen)
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 0, "todos" to emptyList<Any>(), "updated_at" to "t2", "listen" to "true"))
        assertTrue(logic.refreshTodos(force = true))
        assertFalse(watch.snapshots.last().listen) // only true itself
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 0, "todos" to emptyList<Any>(), "updated_at" to "t3", "listen" to true))
        assertTrue(logic.refreshTodos(force = true))
        assertTrue(watch.snapshots.last().listen)
    }

    @Test
    fun theNextMeetingsGoToTheWatchAndAnOlderMachineSaysNothing() {
        val (logic, machine, pair) = build()
        val watch = pair.second
        val meetings = (1..5).map { mapOf("title" to "Meeting $it", "at" to "2026-12-07T1$it:00:00+00:00", "end" to "2026-12-07T1$it:30:00+00:00") } +
            listOf(mapOf("title" to "No time"))
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 0, "todos" to emptyList<Any>(), "meetings" to meetings, "updated_at" to "t1"))
        assertTrue(logic.refreshTodos(force = true))
        val sent = watch.snapshots.last().meetings!!
        assertEquals(listOf("Meeting 1", "Meeting 2", "Meeting 3"), sent.map { it.title })
        assertEquals("2026-12-07T11:30:00+00:00", sent[0].end)

        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 0, "todos" to emptyList<Any>(), "updated_at" to "t2"))
        assertTrue(logic.refreshTodos(force = true))
        assertNull(watch.snapshots.last().meetings) // not "no meetings": the watch leaves the ask to Talk
    }

    @Test
    fun theWholeForYouListGoesToTheWatchInOrderAndFitsOneDataItem() {
        val (logic, machine, pair) = build()
        val watch = pair.second
        val ids = (0 until 31).map { "%016x".format(it) }
        val todos = ids.map { mapOf("id" to it, "title" to "To-do $it", "summary" to "Why it matters.") }
        machine.answers["wear_todos"] = WearBridgeLogic.Answer(200, mapOf("count" to 31, "todos" to todos, "updated_at" to "t1"))

        assertTrue(logic.refreshTodos(force = true))
        val sent = watch.snapshots.last()
        assertEquals(31, sent.count)
        assertEquals(ids, sent.todos.map { it.id }) // as many as the count says, in the Machine's (the dashboard's) order

        // Bounded: the most there can be, at the longest and widest text, still fits one Data Layer item (100 KB)
        val wide = (0 until WearBridgeLogic.TODOS_MAX).map {
            WearBridgeLogic.TodoItem("%016x".format(it), "\"界".repeat(40), "/😀".repeat(40), "2026-12-08")
        }
        val fit = WearBridgeLogic.fitTodos(wide)
        assertTrue(fit.size in 1 until wide.size)
        assertEquals(wide.take(fit.size), fit)
        val json = fit.joinToString(",", "[", "]") { t ->
            listOf("id" to t.id, "title" to t.title, "summary" to t.summary, "due" to t.due!!).joinToString(",", "{", "}") { (k, v) ->
                "\"$k\":\"" + v.replace("\\", "\\\\").replace("\"", "\\\"").replace("/", "\\/") + "\""
            }
        }
        assertTrue(json.toByteArray(Charsets.UTF_8).size <= WearBridgeLogic.TODOS_BYTES)
        assertEquals(31, WearBridgeLogic.fitTodos(sent.todos).size)
    }

    @Test
    fun meetingChunkDeletedImmediatelyAfterMachineConfirmsAndRetainedOnOffline() {
        val (logic, machine, pair) = build()
        val (audio, watch) = pair
        val wav = ByteArray(100) { 1 }

        // Offline: chunk stays staged, no ack sent
        machine.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(0, null)
        assertFalse(logic.handleMeetingChunk("watch-1", machineA, session, 0, wav))
        assertNotNull(audio.readChunk(session, 0))
        assertTrue(watch.sent.isEmpty())

        // Online: Machine confirms -> audio deleted immediately from phone and ack sent to watch
        machine.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(200, mapOf("ok" to true, "text" to "Hello team", "seconds" to 30.0))
        machine.answers["wear_meeting_finish"] = WearBridgeLogic.Answer(
            200,
            mapOf("ok" to true, "matched" to true, "title" to "Hiring sync", "writing_notes" to true),
        )
        assertTrue(logic.handleMeetingFinish("watch-1", mapOf("session_id" to session, "pairing" to machineA, "started_at" to "2026-12-07T14:00:00Z", "ended_at" to "2026-12-07T14:30:00Z", "chunks" to 1)))
        assertNull(audio.readChunk(session, 0))
        assertTrue(audio.allSessions().isEmpty())
        assertEquals(WearBridgeLogic.PATH_MEETING_ACK, watch.sent[0].second)
        assertEquals(true, watch.sent[0].third["ok"])
        assertEquals(WearBridgeLogic.PATH_MEETING_DONE, watch.sent[1].second)
        assertEquals("Hiring sync", watch.sent[1].third["title"])
        assertEquals("voice", machine.actions.first { it.first == "wear_meeting_chunk" }.third)
        assertEquals("meeting-notes", machine.actions.first { it.first == "wear_meeting_finish" }.third)
        assertFalse(machine.actions.first { it.first == "wear_meeting_finish" }.second.containsKey("via")) // the watch's, as before
    }

    /** A 7-byte ADTS header for a frame of [length] bytes (16 kHz mono AAC-LC), as the watch writes it. */
    private fun adts(length: Int, payload: Byte = 0x21): ByteArray {
        val out = ByteArray(length) { payload }
        out[0] = 0xFF.toByte(); out[1] = 0xF1.toByte(); out[2] = 0x60; out[3] = (0x40 or (length shr 11)).toByte()
        out[4] = ((length shr 3) and 0xFF).toByte(); out[5] = (((length and 7) shl 5) or 0x1F).toByte(); out[6] = 0xFC.toByte()
        return out
    }

    @Test
    fun aWatchsAacChunkIsDecodedToWavBeforeItGoesToTheMachine() {
        // A newer watch sends AAC (a tenth of the bytes over its radio); the Machine still gets the WAV it reads
        val decoded = mutableListOf<ByteArray>()
        val wav = "RIFF".toByteArray() + ByteArray(60)
        val m = FakeMachine()
        val audio = FakeAudio()
        val watch = FakeWatch()
        val logic = WearBridgeLogic(m, audio, watch, { 10_000_000L }, decodeAac = { decoded += it; wav })
        val aac = adts(90) + adts(120)
        m.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(0, null) // offline: it stays, as WAV
        assertFalse(logic.handleMeetingChunk("watch-1", machineA, session, 0, aac))
        assertEquals(1, decoded.size)
        assertTrue(audio.readChunk(session, 0)!!.contentEquals(wav))

        // An old watch's WAV goes as it is, never through the decoder
        val old = "RIFF".toByteArray() + ByteArray(40) { 3 }
        logic.handleMeetingChunk("watch-1", machineA, session, 1, old)
        assertEquals(1, decoded.size)
        assertTrue(audio.readChunk(session, 1)!!.contentEquals(old))

        // AAC the phone can't decode is refused like any unreadable chunk: the watch keeps its copy
        val refusing = WearBridgeLogic(m, FakeAudio(), watch, { 10_000_000L }, decodeAac = { null })
        assertFalse(refusing.handleMeetingChunk("watch-1", machineA, session, 2, aac))
        assertEquals(false, watch.sent.last().third["ok"])
    }

    @Test
    fun adtsFramesSplitTheStreamAndRefuseABrokenOne() {
        val aac = adts(90) + adts(120) + adts(7)
        assertTrue(WearBridgeLogic.isAdts(aac))
        assertFalse(WearBridgeLogic.isAdts("RIFF....WAVE".toByteArray()))
        assertEquals(listOf(0 until 90, 90 until 210, 210 until 217), WearBridgeLogic.adtsFrames(aac))
        assertNull(WearBridgeLogic.adtsFrames(aac.copyOf(200))) // cut off in a frame
        assertNull(WearBridgeLogic.adtsFrames(aac + byteArrayOf(1, 2, 3, 4, 5, 6, 7, 8)))
        assertNull(WearBridgeLogic.adtsFrames(ByteArray(0)))
    }

    @Test
    fun parseChunkPathValidatesSessionAndSeqBounds() {
        val pre = "/machine/wear/meeting/chunk/$machineA"
        assertEquals(Triple(machineA, "sess_12345678", 0), WearBridgeLogic.parseChunkPath("$pre/sess_12345678/0"))
        assertEquals(Triple(machineA, "sess_12345678", 244), WearBridgeLogic.parseChunkPath("$pre/sess_12345678/244"))
        assertNull(WearBridgeLogic.parseChunkPath("$pre/bad/0"))
        assertNull(WearBridgeLogic.parseChunkPath("$pre/sess_12345678/245"))
        assertNull(WearBridgeLogic.parseChunkPath("$pre/../0"))
        assertNull(WearBridgeLogic.parseChunkPath("/machine/wear/meeting/chunk/sess_12345678/0"))
        assertNull(WearBridgeLogic.parseChunkPath("/machine/wear/meeting/chunk/NOTHEX0000000000/sess_12345678/0"))
        assertNull(WearBridgeLogic.parseChunkPath("/other/path"))
    }

    @Test
    fun aPieceGoesToTheMachineOnceAlsoWhenAFlushOrTheWatchSendsItAgain() {
        val (logic, machine, pair) = build()
        val (audio, watch) = pair
        val session = "listen_12345678"
        val piece = ByteArray(32) { 1 }
        val flushes = mutableListOf<Thread>()
        machine.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(200, mapOf("ok" to true, "text" to "Words.", "seconds" to 2.0))
        machine.afterAct = {
            if (flushes.isEmpty()) { // the app opens while the Machine still listens to the piece
                val flush = Thread { logic.flushAllPending(listOf("watch-1")) }
                flushes.add(flush)
                flush.start()
                val end = System.nanoTime() + 5_000_000_000L
                while (flush.state != Thread.State.BLOCKED && flush.isAlive && System.nanoTime() < end) Thread.sleep(5)
            }
        }
        assertTrue(logic.handleMeetingChunk("watch-1", machineA, session, 0, piece))
        flushes.forEach { it.join(5_000) }
        assertEquals(1, flushes.size)
        assertEquals(1, machine.actions.count { it.first == "wear_meeting_chunk" })
        // The watch missed the answer and sends the piece again: it hears that it's in, and nothing goes to the Machine
        val answers = watch.sent.size
        assertTrue(logic.handleMeetingChunk("watch-1", machineA, session, 0, piece))
        assertEquals(1, machine.actions.count { it.first == "wear_meeting_chunk" })
        assertEquals(answers + 1, watch.sent.size)
        assertEquals(true, watch.sent.last().third["ok"])
        assertTrue(audio.chunks.isEmpty())
    }

    @Test
    fun finishWaitsForFinalChannelChunkBeforeCallingMachineFinish() {
        val (logic, machine, pair) = build()
        val (audio, watch) = pair
        machine.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(200, mapOf("ok" to true, "text" to "Part one", "seconds" to 30.0))
        machine.answers["wear_meeting_finish"] = WearBridgeLogic.Answer(200, mapOf("ok" to true, "matched" to false, "title" to "Watch recording", "writing_notes" to true))

        // Finish message arrives before chunk 0 finishes transferring over ChannelClient
        assertFalse(logic.handleMeetingFinish("watch-1", mapOf("session_id" to session, "pairing" to machineA, "started_at" to "2026-12-07T14:00:00Z", "ended_at" to "2026-12-07T14:00:30Z", "chunks" to 1)))
        assertTrue(machine.actions.none { it.first == "wear_meeting_finish" })

        // Final chunk arrives -> uploads, deletes audio, and automatically completes finish
        assertTrue(logic.handleMeetingChunk("watch-1", machineA, session, 0, ByteArray(64) { 2 }))
        assertTrue(machine.actions.any { it.first == "wear_meeting_finish" })
        assertTrue(audio.allSessions().isEmpty())
        assertEquals(WearBridgeLogic.PATH_MEETING_DONE, watch.sent.last().second)
    }

    @Test
    fun aPhoneRecordingGoesTheWatchsWayWithNoWatchToAnswer() {
        val (logic, machine, pair) = build()
        val (audio, watch) = pair
        val phone = "phone_0123456789abcdef"
        val done = mutableListOf<Pair<String, Map<String, Any?>>>()
        logic.meetingDone = { sid, body -> done.add(sid to body) }
        machine.answers["wear_meeting_chunk"] = WearBridgeLogic.Answer(200, mapOf("ok" to true, "text" to "Hello", "seconds" to 30.0))
        machine.answers["wear_meeting_finish"] = WearBridgeLogic.Answer(200, mapOf("ok" to true, "matched" to true, "title" to "Weekly review"))
        audio.bind(phone, machineA)
        audio.saveChunk(phone, 0, ByteArray(64) { 1 })
        audio.saveChunk(session, 0, ByteArray(64) { 2 })
        audio.bind(session, machineA)

        // While it records (no finish yet) each clip goes and is deleted, and the recording stays open
        assertTrue(logic.flushSession(null, phone))
        assertTrue(audio.pendingChunks(phone).isEmpty())
        assertTrue(machine.actions.none { it.first == "wear_meeting_finish" })

        // Stopped: the retry job finishes it, and only the watch's own recording answers the watch
        audio.savePendingFinish(phone, "2026-12-08T10:00:00Z", "2026-12-08T10:00:30Z", 1)
        assertTrue(logic.flushAllPending(listOf("watch-1")))
        assertEquals(listOf(phone), done.map { it.first }) // the watch's has no finish yet
        assertEquals("Weekly review", done[0].second["title"])
        assertEquals("phone", machine.actions.single { it.first == "wear_meeting_finish" }.second["via"]) // kept as the phone's
        assertFalse(machine.actions.single { it.first == "wear_meeting_finish" }.second.containsKey("event_id")) // not offered: time alone
        assertTrue(watch.sent.none { it.third["session_id"] == phone })
        assertTrue(watch.sent.any { it.first == "watch-1" && it.third["session_id"] == session }) // its clip's ack
        assertTrue(audio.allSessions().none { it == phone })
    }

    @Test
    fun aRecordingOfferedForAMeetingFinishesWithThatMeeting() {
        val (logic, machine, pair) = build()
        val (audio, _) = pair
        val phone = "phone_0123456789abcdef"
        audio.bind(phone, machineA)
        audio.events[phone] = 42L
        audio.saveChunk(phone, 0, ByteArray(64) { 1 })
        audio.savePendingFinish(phone, "2026-12-08T10:00:00Z", "2026-12-08T10:00:30Z", 1)
        assertTrue(logic.flushSession(null, phone))
        val finish = machine.actions.single { it.first == "wear_meeting_finish" }.second
        assertEquals(42L, finish["event_id"])
        assertEquals("phone", finish["via"])
    }

    @Test
    fun aMachineSwitchMidUploadSendsNothingMoreToTheNewMachine() {
        val (logic, machine, pair) = build()
        val (audio, _) = pair
        val phone = "phone_0123456789abcdef"
        audio.bind(phone, machineA)
        audio.saveChunk(phone, 0, ByteArray(64) { 1 })
        audio.saveChunk(phone, 1, ByteArray(64) { 2 })
        audio.savePendingFinish(phone, "2026-12-08T10:00:00Z", "2026-12-08T10:01:00Z", 2)
        // The owner picks another Machine while the first clip is on its way
        machine.afterAct = { machine.pairingNow = WearBridgeLogic.pairingOf("https://b.example/") }
        logic.flushSession(null, phone)
        assertEquals(listOf("wear_meeting_chunk"), machine.actions.map { it.first }) // only the first clip, to its own Machine
        assertTrue(machine.actions.none { it.first == "wear_meeting_finish" })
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

    @Test
    fun audioIsBase64EncodedAsJavasOwnOnEveryAndroidVersion() {
        val random = java.util.Random(7)
        for (size in listOf(0, 1, 2, 3, 4, 5, 64, 1001)) {
            val bytes = ByteArray(size).also { random.nextBytes(it) }
            assertEquals(java.util.Base64.getEncoder().encodeToString(bytes), WearBridgeLogic.base64(bytes))
        }
    }
}
