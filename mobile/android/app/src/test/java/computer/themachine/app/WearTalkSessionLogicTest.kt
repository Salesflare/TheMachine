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

        override fun start(
            main: Boolean,
            todoId: String,
            todoTitle: String,
            languages: List<String>,
            callbacks: WearTalkSessionLogic.HostCallbacks,
        ) {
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

        override fun end() {
            endCalled.set(true)
        }

        override fun close() {
            closed.set(true)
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
            override fun start(main: Boolean, todoId: String, todoTitle: String, languages: List<String>, callbacks: WearTalkSessionLogic.HostCallbacks) {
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
}
