package computer.themachine.app

import java.io.PipedInputStream
import java.io.PipedOutputStream
import java.util.concurrent.CopyOnWriteArrayList
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicBoolean
import java.util.concurrent.atomic.AtomicReference
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * JVM tests for full-duplex watch <-> phone Talk streaming (WearTalkSessionLogic):
 * exercises sidebar Talk, per-to-do Talk, PCM16 audio streaming in both directions, barge-in clear, mute, Undo
 * confirmation tap, goodbye ending, signed-out refusal, disconnect cleanup, and round-trip latency measurement.
 */
class WearTalkSessionLogicTest {
    private class FakeTalkHost : WearTalkSessionLogic.TalkHost {
        val started = CountDownLatch(1)
        val audioReceived = CopyOnWriteArrayList<ByteArray>()
        val mutedEvents = CopyOnWriteArrayList<Boolean>()
        val undoCalls = CopyOnWriteArrayList<Unit>()
        val endCalled = AtomicBoolean(false)
        val closed = AtomicBoolean(false)
        val callbacksRef = AtomicReference<WearTalkSessionLogic.HostCallbacks?>(null)
        var startMain: Boolean? = null
        var startTodoId: String = ""
        var startTodoTitle: String = ""
        var startLanguages: List<String> = emptyList()
        var startReplace: Boolean? = null

        override fun start(
            main: Boolean,
            todoId: String,
            todoTitle: String,
            languages: List<String>,
            callbacks: WearTalkSessionLogic.HostCallbacks,
            replace: Boolean,
        ) {
            startReplace = replace
            startMain = main
            startTodoId = todoId
            startTodoTitle = todoTitle
            startLanguages = languages
            callbacksRef.set(callbacks)
            started.countDown()
        }

        override fun sendAudio(pcm16: ByteArray) {
            audioReceived.add(pcm16)
        }

        override fun setMuted(muted: Boolean) {
            mutedEvents.add(muted)
        }

        override fun undoSend() {
            undoCalls.add(Unit)
        }

        val typed = CopyOnWriteArrayList<String>()
        val wantsWords = AtomicBoolean(false)

        override fun typed(text: String) {
            typed.add(text)
        }

        @Volatile var opensDrafts = false

        override fun opensDrafts() {
            opensDrafts = true
        }

        override fun wantWords() {
            wantsWords.set(true)
        }

        override fun end() {
            endCalled.set(true)
        }

        override fun close() {
            closed.set(true)
        }

        val statsJson = CopyOnWriteArrayList<String>()

        override fun stats(json: String) {
            statsJson.add(json)
        }
    }

    private fun simpleParse(raw: String): Map<String, Any?> {
        val out = mutableMapOf<String, Any?>()
        val body = raw.trim().removePrefix("{").removeSuffix("}")
        if (body.isBlank()) return out
        var i = 0
        while (i < body.length) {
            val kStart = body.indexOf('"', i)
            if (kStart < 0) break
            val kEnd = body.indexOf('"', kStart + 1)
            val key = body.substring(kStart + 1, kEnd)
            val colon = body.indexOf(':', kEnd + 1)
            var vStart = colon + 1
            while (vStart < body.length && body[vStart].isWhitespace()) vStart++
            when (body[vStart]) {
                '"' -> {
                    val vEnd = body.indexOf('"', vStart + 1)
                    out[key] = body.substring(vStart + 1, vEnd)
                    i = vEnd + 1
                }
                '[' -> {
                    val vEnd = body.indexOf(']', vStart + 1)
                    val items = body.substring(vStart + 1, vEnd)
                        .split(',')
                        .map { it.trim().removeSurrounding("\"") }
                        .filter { it.isNotEmpty() }
                    out[key] = items
                    i = vEnd + 1
                }
                else -> {
                    var vEnd = body.indexOf(',', vStart)
                    if (vEnd < 0) vEnd = body.length
                    val token = body.substring(vStart, vEnd).trim()
                    out[key] = when (token) {
                        "true" -> true
                        "false" -> false
                        else -> token.toIntOrNull() ?: token
                    }
                    i = vEnd + 1
                }
            }
        }
        return out
    }

    private fun simpleEncode(map: Map<String, Any?>): String =
        map.entries.joinToString(",", "{", "}") { (k, v) ->
            val encoded = when (v) {
                is Boolean, is Number -> v.toString()
                else -> "\"${v.toString().replace("\"", "\\\"")}\""
            }
            "\"$k\":$encoded"
        }

    @Test
    fun fullDuplexSidebarTalkAudioControlUndoClearAndGoodbye() {
        val watchToPhoneOut = PipedOutputStream()
        val phoneIn = PipedInputStream(watchToPhoneOut, 65_536)
        val phoneOut = PipedOutputStream()
        val watchIn = PipedInputStream(phoneOut, 65_536)

        val host = FakeTalkHost()
        val finished = AtomicBoolean(false)
        val logic = WearTalkSessionLogic(
            signedIn = { true },
            host = host,
            parseJson = ::simpleParse,
            encodeJson = ::simpleEncode,
            onFinished = { finished.set(true) },
        )

        val phoneThread = Thread { logic.run(phoneIn, phoneOut) }.apply { start() }

        // 1. Watch opens sidebar Talk
        WearTalkProtocol.writeJsonFrame(
            watchToPhoneOut,
            0,
            100,
            """{"op":"start","main":true,"todo_id":"","languages":["en-US","nl-BE"]}""",
        )
        assertTrue(host.started.await(5, TimeUnit.SECONDS))
        assertEquals(true, host.startMain)
        assertEquals("", host.startTodoId)
        assertEquals(listOf("en-US", "nl-BE"), host.startLanguages)

        // 2. Phone emits Live state with current to-do title
        val cb = host.callbacksRef.get()!!
        cb.onStateJson("""{"op":"state","state":"live","main":true,"todo_title":"Reply to Sam about Friday","secs":12}""")
        val stateFrame = WearTalkProtocol.readFrame(watchIn)!!
        assertEquals(WearTalkProtocol.TYPE_CONTROL_JSON, stateFrame.type)
        assertTrue(stateFrame.jsonText().contains("Reply to Sam about Friday"))

        // 3. Watch streams 20 ms PCM16 mic frame to phone; phone streams 20 ms PCM16 reply frame to watch
        val micPcm = ByteArray(WearTalkProtocol.FRAME_PCM_BYTES) { (it and 0x7F).toByte() }
        val replyPcm = ByteArray(WearTalkProtocol.FRAME_PCM_BYTES) { ((it * 7) and 0x7F).toByte() }
        WearTalkProtocol.writeFrame(watchToPhoneOut, WearTalkProtocol.TYPE_AUDIO_PCM16, 1, 120, micPcm)
        cb.onAudio(replyPcm)

        val replyFrame = WearTalkProtocol.readFrame(watchIn)!!
        assertEquals(WearTalkProtocol.TYPE_AUDIO_PCM16, replyFrame.type)
        assertArrayEquals(replyPcm, replyFrame.payload)

        // 4. Interrupt by talking over it -> phone sends TYPE_CLEAR_AUDIO
        cb.onClearAudio()
        val clearFrame = WearTalkProtocol.readFrame(watchIn)!!
        assertEquals(WearTalkProtocol.TYPE_CLEAR_AUDIO, clearFrame.type)

        // 5. Watch sends PING -> phone immediately echoes PONG with same timestamp
        WearTalkProtocol.writeFrame(watchToPhoneOut, WearTalkProtocol.TYPE_PING, 2, 5555)
        val pongFrame = WearTalkProtocol.readFrame(watchIn)!!
        assertEquals(WearTalkProtocol.TYPE_PONG, pongFrame.type)
        assertEquals(5555, pongFrame.timestampMs)

        // 6. Watch toggles Mute and taps Undo
        WearTalkProtocol.writeJsonFrame(watchToPhoneOut, 3, 160, """{"op":"mute","muted":true}""")
        WearTalkProtocol.writeJsonFrame(watchToPhoneOut, 4, 180, """{"op":"mute","muted":false}""")
        WearTalkProtocol.writeJsonFrame(watchToPhoneOut, 5, 200, """{"op":"undo"}""")

        // Wait briefly for reader thread to process control frames
        val deadline = System.currentTimeMillis() + 3000
        while ((host.audioReceived.isEmpty() || host.mutedEvents.size < 2 || host.undoCalls.isEmpty()) && System.currentTimeMillis() < deadline) {
            Thread.sleep(5)
        }
        assertArrayEquals(micPcm, host.audioReceived.first())
        assertEquals(listOf(true, false), host.mutedEvents)
        assertEquals(1, host.undoCalls.size)

        // 7. Assistant says goodbye -> phone notifies ended and closes channel cleanly
        cb.onEnded("goodbye", "")
        val endedFrame = WearTalkProtocol.readFrame(watchIn)!!
        assertEquals(WearTalkProtocol.TYPE_CONTROL_JSON, endedFrame.type)
        assertTrue(endedFrame.jsonText().contains("goodbye"))

        phoneThread.join(5000)
        assertFalse(phoneThread.isAlive)
        assertTrue(host.closed.get())
        assertTrue(finished.get())
    }

    @Test
    fun perTodoTalkValidatesTodoIdAndRefusesSignedOutPhone() {
        // Signed-out phone refuses cleanly without starting host
        run {
            val watchOut = PipedOutputStream()
            val phoneIn = PipedInputStream(watchOut, 8192)
            val phoneOut = PipedOutputStream()
            val watchIn = PipedInputStream(phoneOut, 8192)
            val host = FakeTalkHost()
            val logic = WearTalkSessionLogic({ false }, host, ::simpleParse, ::simpleEncode)
            val t = Thread { logic.run(phoneIn, phoneOut) }.apply { start() }
            WearTalkProtocol.writeJsonFrame(watchOut, 0, 1, """{"op":"start","main":true}""")
            val err = WearTalkProtocol.readFrame(watchIn)!!
            assertTrue(err.jsonText().contains("Sign in on your phone"))
            t.join(3000)
            assertEquals(null, host.startMain)
            assertTrue(host.closed.get())
        }

        // Per-to-do Talk passes valid 16-hex todo_id and ends on watch End command
        run {
            val watchOut = PipedOutputStream()
            val phoneIn = PipedInputStream(watchOut, 8192)
            val phoneOut = PipedOutputStream()
            val watchIn = PipedInputStream(phoneOut, 8192)
            val host = FakeTalkHost()
            val logic = WearTalkSessionLogic({ true }, host, ::simpleParse, ::simpleEncode)
            val t = Thread { logic.run(phoneIn, phoneOut) }.apply { start() }
            val sid = "a1b2c3d4e5f60708"
            WearTalkProtocol.writeJsonFrame(watchOut, 0, 1, """{"op":"start","main":false,"todo_id":"$sid","todo_title":"Reply to Sam"}""")
            assertTrue(host.started.await(5, TimeUnit.SECONDS))
            assertEquals(false, host.startMain)
            assertEquals(sid, host.startTodoId)
            assertEquals("Reply to Sam", host.startTodoTitle)
            WearTalkProtocol.writeJsonFrame(watchOut, 1, 2, """{"op":"end"}""")
            t.join(5000)
            assertTrue(host.endCalled.get())
            assertTrue(host.closed.get())
            watchIn.close()
        }
    }

    private class Pipe {
        val watchOut = PipedOutputStream()
        val phoneIn = PipedInputStream(watchOut, 65_536)
        val phoneOut = PipedOutputStream()
        val watchIn = PipedInputStream(phoneOut, 65_536)

        fun drop() {
            watchOut.close()
            watchIn.close()
        }
    }

    @Test
    fun aDroppedChannelResumesTheSameTalkAndOnlyAnUnansweredDropEndsIt() {
        val host = FakeTalkHost()
        val finished = CountDownLatch(1)
        val sessions = WearTalkSessions(
            create = { WearTalkSessionLogic({ true }, host, ::simpleParse, ::simpleEncode, onFinished = { finished.countDown() }, resumeGraceMs = 1_500) },
            parseJson = ::simpleParse,
            encodeJson = ::simpleEncode,
        )
        val first = Pipe()
        val runner = Thread { sessions.handle("talk_aaaaaaaaaaaa", first.phoneIn, first.phoneOut) }.apply { start() }
        WearTalkProtocol.writeJsonFrame(first.watchOut, 0, 1, """{"op":"start","main":true,"replace":true}""")
        assertTrue(host.started.await(5, TimeUnit.SECONDS))
        assertEquals(true, host.startReplace) // the owner's "End it and start here" reaches the Machine's start
        val cb = host.callbacksRef.get()!!
        cb.onStateJson("""{"op":"state","state":"live","main":true,"muted":false}""")
        assertTrue(WearTalkProtocol.readFrame(first.watchIn)!!.jsonText().contains("live"))

        // The watch's channel drops: the Talk stays (host open), and audio meanwhile goes nowhere
        first.drop()
        Thread.sleep(200)
        cb.onAudio(ByteArray(640))
        assertFalse(host.closed.get())

        // A new channel for the same session: the last state comes again at once, then audio flows both ways
        val second = Pipe()
        val resumer = Thread { sessions.handle("talk_aaaaaaaaaaaa", second.phoneIn, second.phoneOut) }.apply { start() }
        WearTalkProtocol.writeJsonFrame(second.watchOut, 0, 2, """{"op":"resume"}""")
        val again = WearTalkProtocol.readFrame(second.watchIn)!!
        assertTrue(again.jsonText().contains("\"live\""))
        val mic = ByteArray(1280) { 3 }
        WearTalkProtocol.writeFrame(second.watchOut, WearTalkProtocol.TYPE_AUDIO_PCM16, 1, 3, mic)
        cb.onAudio(ByteArray(1280) { 5 })
        assertEquals(WearTalkProtocol.TYPE_AUDIO_PCM16, WearTalkProtocol.readFrame(second.watchIn)!!.type)
        val deadline = System.currentTimeMillis() + 3000
        while (host.audioReceived.isEmpty() && System.currentTimeMillis() < deadline) Thread.sleep(5)
        assertArrayEquals(mic, host.audioReceived.last())
        assertTrue(sessions.busy())

        // A resume for another session is told it's gone (the watch says the connection was lost)
        val stranger = Pipe()
        val strangerThread = Thread { sessions.handle("talk_bbbbbbbbbbbb", stranger.phoneIn, stranger.phoneOut) }.apply { start() }
        WearTalkProtocol.writeJsonFrame(stranger.watchOut, 0, 4, """{"op":"resume"}""")
        assertTrue(WearTalkProtocol.readFrame(stranger.watchIn)!!.jsonText().contains("gone"))
        strangerThread.join(3000)

        // Dropped again and nobody comes back within the grace: the Talk ends, the Machine's side with it
        second.drop()
        assertTrue(finished.await(5, TimeUnit.SECONDS))
        assertTrue(host.closed.get())
        runner.join(3000)
        resumer.join(3000)
        assertFalse(runner.isAlive)
        assertFalse(resumer.isAlive)
        assertFalse(sessions.busy())
    }

    @Test
    fun theWordsComeAgainAfterADropAndTypedOnesReachTheHost() {
        val host = FakeTalkHost()
        val sessions = WearTalkSessions(
            create = { WearTalkSessionLogic({ true }, host, ::simpleParse, ::simpleEncode, resumeGraceMs = 1_500) },
            parseJson = ::simpleParse,
            encodeJson = ::simpleEncode,
        )
        val first = Pipe()
        val runner = Thread { sessions.handle("talk_cccccccccccc", first.phoneIn, first.phoneOut) }.apply { start() }
        WearTalkProtocol.writeJsonFrame(first.watchOut, 0, 1, """{"op":"start","main":true,"words":true,"screen":true}""")
        assertTrue(host.started.await(5, TimeUnit.SECONDS))
        assertTrue(host.wantsWords.get())
        assertTrue(host.opensDrafts)
        val cb = host.callbacksRef.get()!!
        cb.onScreen("../elsewhere") // no to-do: nothing goes
        cb.onScreen("a".repeat(16))
        assertEquals("""{"op":"screen","todo_id":"${"a".repeat(16)}"}""", WearTalkProtocol.readFrame(first.watchIn)!!.jsonText())
        cb.onStateJson("""{"op":"state","state":"live"}""")
        WearTalkProtocol.readFrame(first.watchIn)
        cb.onWords(listOf("t1" to """{"k":"t1","text":"What is"}"""), "")
        cb.onWords(listOf("t1" to """{"k":"t1","text":"What is next"}"""), "calendar")
        assertEquals("""{"op":"words","doing":"","items":[{"k":"t1","text":"What is"}]}""", WearTalkProtocol.readFrame(first.watchIn)!!.jsonText())
        assertEquals("""{"op":"words","doing":"calendar","items":[{"k":"t1","text":"What is next"}]}""", WearTalkProtocol.readFrame(first.watchIn)!!.jsonText())
        WearTalkProtocol.writeJsonFrame(first.watchOut, 1, 2, """{"op":"typed","text":"yes"}""")
        val deadline = System.currentTimeMillis() + 3000
        while (host.typed.isEmpty() && System.currentTimeMillis() < deadline) Thread.sleep(5)
        assertEquals(listOf("yes"), host.typed.toList())

        // Lines said while the watch was away come once it is back, after the state
        first.drop()
        Thread.sleep(200)
        cb.onWords(listOf("t2" to """{"k":"t2","text":"Two things"}"""), "not a step")
        val second = Pipe()
        val resumer = Thread { sessions.handle("talk_cccccccccccc", second.phoneIn, second.phoneOut) }.apply { start() }
        WearTalkProtocol.writeJsonFrame(second.watchOut, 0, 3, """{"op":"resume"}""")
        assertTrue(WearTalkProtocol.readFrame(second.watchIn)!!.jsonText().contains("live"))
        assertEquals(
            """{"op":"words","doing":"","items":[{"k":"t1","text":"What is next"},{"k":"t2","text":"Two things"}]}""",
            WearTalkProtocol.readFrame(second.watchIn)!!.jsonText(),
        )
        WearTalkProtocol.writeJsonFrame(second.watchOut, 1, 4, """{"op":"end"}""")
        runner.join(3000)
        resumer.join(3000)
        assertFalse(runner.isAlive)
    }

    @Test
    fun aLineThatGrewGoesAsWhatIsNewToAWatchThatKnowsHow() {
        val words = WearTalkSessionLogic.Words(::simpleParse, ::simpleEncode)
        fun say(text: String) = words.add(listOf("t1" to """{"k":"t1","mine":true,"text":"$text"}"""), "").single()
        assertTrue(say("Move the green mug").contains("Move the green mug")) // an older watch: whole lines
        words.grows = true
        assertTrue(say("Move the green mug to").contains("Move the green mug to")) // the first one it counts from
        assertEquals("""{"op":"words","doing":"","items":[{"k":"t1","at":21,"text":" Friday"}]}""", say("Move the green mug to Friday"))
        assertTrue(say("No").contains(""""mine":true,"text":"No"""")) // another line in its place
        assertTrue("whole again after a drop", words.all().single().contains(""""mine":true,"text":"No""""))
    }

    /** What the phone writes to a watch that starts with [start], then two packets of the voice. */
    private fun startedWith(start: String): List<WearTalkProtocol.TalkFrame> {
        val fromWatch = PipedOutputStream()
        val toWatch = PipedOutputStream()
        val watchReads = PipedInputStream(toWatch, 64 * 1024)
        val host = FakeTalkHost()
        val codec = object : computer.themachine.app.talk.VoiceCodec {
            override fun encode(pcm16: ByteArray) = byteArrayOf(7)
            override fun decode(packet: ByteArray) = ByteArray(1280)
            override fun close() {}
        }
        val phoneReads = PipedInputStream(fromWatch, 64 * 1024)
        val session = WearTalkSessionLogic({ true }, host, ::simpleParse, ::simpleEncode, voice = { codec })
        val run = Thread { session.run(phoneReads, toWatch) }.apply { start() }
        WearTalkProtocol.writeJsonFrame(fromWatch, 0, 0, start)
        assertTrue(host.started.await(5, TimeUnit.SECONDS))
        repeat(2) { host.callbacksRef.get()!!.onAudio(ByteArray(1280)) }
        if (start.contains("confirms")) {
            WearTalkProtocol.writeFrame(fromWatch, WearTalkProtocol.TYPE_AUDIO_SMALL, 1, 77, byteArrayOf(7), asks = true)
        }
        val got = (0 until if (start.contains("confirms")) 4 else 2).map { WearTalkProtocol.readFrame(watchReads)!! }
        session.close()
        run.join(5000)
        return got
    }

    @Test
    fun smallSoundOnlyGoesToAWatchThatAskedForIt() {
        assertEquals("an older watch gets what it always got", listOf(1280, 1280), startedWith("""{"op":"start","main":true}""").map { it.payload.size })
        val got = startedWith("""{"op":"start","main":true,"confirms":true,"small":true}""")
        assertEquals("""{"op":"link","small":"true"}""".replace("\"true\"", "true"), got.first().jsonText())
        assertEquals(listOf(WearTalkProtocol.TYPE_AUDIO_SMALL, WearTalkProtocol.TYPE_AUDIO_SMALL), got.drop(1).filter { it.type != WearTalkProtocol.TYPE_HERE }.map { it.type })
        assertEquals("the watch's packet is confirmed", 77, got.single { it.type == WearTalkProtocol.TYPE_HERE }.timestampMs)
        val raw = startedWith("""{"op":"start","main":true,"confirms":true,"small":false}""")
        assertTrue("a watch without Opus", raw.any { it.type == WearTalkProtocol.TYPE_AUDIO_PCM16 && it.payload.size == 1280 })
    }

    @Test
    fun manyWordsGoInFramesThatFit() {
        val words = WearTalkSessionLogic.Words()
        val long = "あ".repeat(1500)
        val frames = words.add((1..12).map { "t$it" to """{"k":"t$it","text":"$long"}""" }, "")
        assertTrue(frames.size > 1)
        assertTrue(frames.all { it.toByteArray(Charsets.UTF_8).size <= WearTalkProtocol.MAX_CONTROL_PAYLOAD_BYTES })
        assertEquals(12, frames.sumOf { it.split("\"k\":").size - 1 })
        words.clear()
        assertEquals(1, words.add(emptyList(), "").size)
    }

    @Test
    fun aNewStartFromTheWatchReplacesTheTalkItLost() {
        val hosts = CopyOnWriteArrayList<FakeTalkHost>()
        val sessions = WearTalkSessions(
            create = { WearTalkSessionLogic({ true }, FakeTalkHost().also { hosts.add(it) }, ::simpleParse, ::simpleEncode, resumeGraceMs = 60_000) },
            parseJson = ::simpleParse,
            encodeJson = ::simpleEncode,
        )
        val old = Pipe()
        Thread { sessions.handle("talk_cccccccccccc", old.phoneIn, old.phoneOut) }.start()
        WearTalkProtocol.writeJsonFrame(old.watchOut, 0, 1, """{"op":"start","main":true}""")
        while (hosts.isEmpty()) Thread.sleep(5)
        assertTrue(hosts[0].started.await(5, TimeUnit.SECONDS))
        old.drop() // lost, and its grace is long

        val fresh = Pipe()
        Thread { sessions.handle("talk_dddddddddddd", fresh.phoneIn, fresh.phoneOut) }.start()
        WearTalkProtocol.writeJsonFrame(fresh.watchOut, 0, 1, """{"op":"start","main":true}""")
        while (hosts.size < 2) Thread.sleep(5)
        assertTrue(hosts[1].started.await(5, TimeUnit.SECONDS))
        val deadline = System.currentTimeMillis() + 3000
        while (!hosts[0].closed.get() && System.currentTimeMillis() < deadline) Thread.sleep(5)
        assertTrue("the lost Talk is ended (and with it the Machine's side)", hosts[0].closed.get())
        assertFalse(hosts[1].closed.get())
        WearTalkProtocol.writeJsonFrame(fresh.watchOut, 1, 2, """{"op":"end"}""")
    }

    @Test
    fun measuresFullDuplexFrameRoundTripLatencyOverPipedStreams() {
        val watchOut = PipedOutputStream()
        val phoneIn = PipedInputStream(watchOut, 131_072)
        val phoneOut = PipedOutputStream()
        val watchIn = PipedInputStream(phoneOut, 131_072)

        // Echo host: immediately loops each received 20 ms PCM16 frame back to the watch
        val echoHost = object : WearTalkSessionLogic.TalkHost {
            val started = CountDownLatch(1)
            @Volatile var cb: WearTalkSessionLogic.HostCallbacks? = null
            override fun start(main: Boolean, todoId: String, todoTitle: String, languages: List<String>, callbacks: WearTalkSessionLogic.HostCallbacks, replace: Boolean) {
                cb = callbacks
                started.countDown()
            }
            override fun sendAudio(pcm16: ByteArray) { cb?.onAudio(pcm16) }
            override fun setMuted(muted: Boolean) {}
            override fun undoSend() {}
            override fun end() {}
            override fun close() {}
        }

        val logic = WearTalkSessionLogic({ true }, echoHost, ::simpleParse, ::simpleEncode)
        val phoneThread = Thread { logic.run(phoneIn, phoneOut) }.apply { start() }
        WearTalkProtocol.writeJsonFrame(watchOut, 0, 1, """{"op":"start","main":true}""")
        assertTrue(echoHost.started.await(5, TimeUnit.SECONDS))

        val frame = ByteArray(WearTalkProtocol.FRAME_PCM_BYTES) { i -> (i % 127).toByte() }
        val samples = 100
        val rttsUs = LongArray(samples)
        for (i in 0 until samples) {
            val t0 = System.nanoTime()
            WearTalkProtocol.writeFrame(watchOut, WearTalkProtocol.TYPE_AUDIO_PCM16, i + 1, i * 20, frame)
            val echoed = WearTalkProtocol.readFrame(watchIn)!!
            rttsUs[i] = (System.nanoTime() - t0) / 1_000L
            assertEquals(WearTalkProtocol.TYPE_AUDIO_PCM16, echoed.type)
            assertArrayEquals(frame, echoed.payload)
        }
        WearTalkProtocol.writeJsonFrame(watchOut, samples + 1, 9999, """{"op":"end"}""")
        phoneThread.join(5000)

        rttsUs.sort()
        val p50Us = rttsUs[samples / 2]
        val p95Us = rttsUs[(samples * 95) / 100]
        // Pure framing + piped stream loopback must stay far under one 20 ms audio frame (< 10 ms)
        assertTrue("Expected p50 < 10000 us, got $p50Us us", p50Us < 10_000L)
        assertTrue("Expected p95 < 20000 us, got $p95Us us", p95Us < 20_000L)
    }

    @Test
    fun theWatchsAudioNumbersReachTheHostWithThePhonesOwnNumbersOnly() {
        val pipe = Pipe()
        val host = FakeTalkHost()
        val now = java.util.concurrent.atomic.AtomicLong(0L)
        val logic = WearTalkSessionLogic({ true }, host, ::simpleParse, ::simpleEncode, clockMs = { now.get() })
        val phoneThread = Thread { logic.run(pipe.phoneIn, pipe.phoneOut) }.apply { start() }
        WearTalkProtocol.writeJsonFrame(pipe.watchOut, 0, 1, """{"op":"start","main":true}""")
        assertTrue(host.started.await(5, TimeUnit.SECONDS))
        for (i in 0 until 10) {
            now.addAndGet(40)
            WearTalkProtocol.writeFrame(pipe.watchOut, WearTalkProtocol.TYPE_AUDIO_PCM16, i + 1, i, ByteArray(1280))
            val deadline = System.currentTimeMillis() + 2000
            while (host.audioReceived.size <= i && System.currentTimeMillis() < deadline) Thread.sleep(2)
        }
        // Only numbers under w_ names pass: words never reach the log
        WearTalkProtocol.writeJsonFrame(pipe.watchOut, 20, 2, """{"op":"stats","w_trk_hz":16000,"w_under":3,"w_said":"hello","x_other":1}""")
        val deadline = System.currentTimeMillis() + 3000
        while (host.statsJson.isEmpty() && System.currentTimeMillis() < deadline) Thread.sleep(5)
        val stats = simpleParse(host.statsJson.last())
        assertEquals(16000, stats["w_trk_hz"])
        assertEquals(3, stats["w_under"])
        assertFalse(stats.containsKey("w_said"))
        assertFalse(stats.containsKey("x_other"))
        assertFalse(stats.containsKey("op"))
        assertEquals(40, stats["p_up_gap50"])
        WearTalkProtocol.writeJsonFrame(pipe.watchOut, 21, 3, """{"op":"end"}""")
        phoneThread.join(5000)
        assertTrue(host.closed.get())
        assertTrue(host.statsJson.size >= 2) // once more right before the close, for the page's summary
        pipe.drop()
    }

    @Test
    fun msHistogramPercentilesAreBounded() {
        val h = MsHistogram()
        assertEquals(0, h.p(0.5))
        for (v in 1..100) h.add(v.toLong())
        h.add(5_000)
        assertEquals(51, h.p(0.5))
        assertEquals(96, h.p(0.95))
        assertEquals(5000, h.max)
    }
}
