package computer.themachine.app.wear

import android.Manifest
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.content.pm.ServiceInfo
import android.media.AudioAttributes
import android.media.AudioDeviceCallback
import android.media.AudioDeviceInfo
import android.media.AudioFocusRequest
import android.media.AudioFormat
import android.media.AudioManager
import android.media.AudioRecord
import android.media.AudioTrack
import android.media.MediaRecorder
import android.media.audiofx.AcousticEchoCanceler
import android.media.audiofx.NoiseSuppressor
import android.os.IBinder
import android.os.PowerManager
import android.os.Process
import android.os.SystemClock
import androidx.core.app.NotificationCompat
import androidx.core.content.ContextCompat
import androidx.wear.ongoing.OngoingActivity
import androidx.wear.ongoing.Status
import com.google.android.gms.tasks.Tasks
import com.google.android.gms.wearable.ChannelClient
import com.google.android.gms.wearable.Wearable
import computer.themachine.app.talk.OpusVoice
import computer.themachine.app.talk.TalkSender
import computer.themachine.app.talk.VoiceCodec
import java.io.InputStream
import java.io.OutputStream
import java.util.Locale
import java.util.UUID
import java.util.concurrent.Executors
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicBoolean
import java.util.concurrent.atomic.AtomicInteger
import org.json.JSONArray
import org.json.JSONObject

/**
 * Foreground microphone service for full Talk live mode on Wear OS:
 * - Checks phone connectivity BEFORE starting (refuses plainly without opening mic or foreground service if away).
 * - Streams 16 kHz mono sound over one full-duplex Wearable Data Layer ChannelClient: as Opus (OpusVoice) when the phone app
 *   knows it, else 16-bit PCM, and never more ahead of the link than TalkSender lets it.
 * - Routes reply audio to connected Bluetooth earbuds (BLE Headset / SCO) when present, else built-in watch speaker,
 *   with hardware acoustic echo cancellation (VOICE_COMMUNICATION + AEC) and instant playback flush on interruption.
 * - Battery & privacy invariant: hardware AudioRecord is ONLY open while LiveTalkLogic.shouldCaptureMic is true
 *   (Live && !muted); audio is streamed in memory only and never written to disk.
 * - Shows a Wear OS OngoingActivity + ongoing notification with Mute and End actions so Talk keeps going with the
 *   screen off, and ends cleanly on goodbye, 30-min/10-min limit, or End press.
 */
class WearTalkService : Service() {
    private val running = AtomicBoolean(false)
    private val micActive = AtomicBoolean(false)

    /** This Talk's channel to the phone. */
    @Volatile
    private var link: TalkLink? = null
    private val ending: Boolean get() = link?.ending == true

    /** Talk pressed again while the last one still tells the phone it ended: started right after. */
    @Volatile
    private var nextStart: Intent? = null
    private val writeLock = Any()
    private val seqOut = AtomicInteger(0)
    private var playout = TalkPlayout()
    private val lateness = LateMeter()

    /** Small sound for the link, when this watch and the phone can both make it; null: the sound goes as it is. */
    @Volatile
    private var codec: VoiceCodec? = null

    @Volatile
    private var smallLink = false
    private val sender = TalkSender({ SystemClock.elapsedRealtime() }) { packet, small, ts, asks ->
        safeWrite { out -> WatchTalkProtocol.writeFrame(out, if (small) WatchTalkProtocol.TYPE_AUDIO_SMALL else WatchTalkProtocol.TYPE_AUDIO_PCM16, seqOut.getAndIncrement(), ts, packet, asks) }
    }

    @Volatile
    private var stats = TalkAudioStats({ SystemClock.elapsedRealtime() })

    @Volatile
    private var lastInboundElapsed: Long = 0L

    @Volatile
    private var lostSinceElapsed: Long = 0L

    @Volatile
    private var channel: ChannelClient.Channel? = null

    @Volatile
    private var outputStream: OutputStream? = null

    @Volatile
    private var inputStream: InputStream? = null

    @Volatile
    private var audioTrack: AudioTrack? = null

    @Volatile
    private var audioFocusRequest: AudioFocusRequest? = null

    @Volatile
    private var previousAudioMode: Int = AudioManager.MODE_NORMAL

    @Volatile
    private var bluetoothActive: Boolean = false

    @Volatile
    private var sessionStartedElapsed: Long = 0L

    @Volatile
    private var lastRttMs: Int = -1

    private var readerThread: Thread? = null
    private var playbackThread: Thread? = null
    private var micThread: Thread? = null
    private var wakeLock: PowerManager.WakeLock? = null
    private var deviceCallback: AudioDeviceCallback? = null

    override fun onBind(intent: Intent?): IBinder? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        WatchStore.init(applicationContext)
        when (intent?.action) {
            ACTION_START -> {
                val nodeId = intent.getStringExtra(EXTRA_NODE_ID).orEmpty()
                val main = intent.getBooleanExtra(EXTRA_MAIN, true)
                val todoId = intent.getStringExtra(EXTRA_TODO_ID).orEmpty()
                val todoTitle = intent.getStringExtra(EXTRA_TODO_TITLE).orEmpty()
                startSession(nodeId, main, todoId, todoTitle, intent.getBooleanExtra(EXTRA_REPLACE, false))
            }
            ACTION_TOGGLE_MUTE -> {
                val current = WatchStore.liveTalkState.value
                if (current is LiveTalkUiState.Live) setMuted(!current.muted)
            }
            ACTION_SET_MUTE -> {
                setMuted(intent.getBooleanExtra(EXTRA_MUTED, false))
            }
            ACTION_UNDO -> {
                sendUndo()
            }
            ACTION_TYPED -> sendTyped(intent.getStringExtra(EXTRA_TEXT).orEmpty())
            ACTION_END -> {
                endSession(sendEndToPhone = true, reason = "user", message = "")
            }
        }
        return START_NOT_STICKY
    }

    private fun startSession(nodeId: String, main: Boolean, todoId: String, todoTitle: String, replace: Boolean) {
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) {
            WatchStore.setLiveTalkState(
                LiveTalkUiState.Error(
                    message = getString(R.string.talk_mic_required),
                    main = main,
                    todoId = todoId,
                    todoTitle = todoTitle,
                    needsMicPermission = true,
                ),
            )
            stopSelf()
            return
        }
        if (nodeId.isBlank()) {
            WatchStore.setLiveTalkState(LiveTalkUiState.PhoneNotConnected(main, todoId, todoTitle))
            stopSelf()
            return
        }
        if (!running.compareAndSet(false, true)) {
            if (ending) {
                nextStart = startIntent(this, nodeId, main, todoId, todoTitle, replace)
                startForeground(NOTIFICATION_ID, buildOngoingNotification(live = false, muted = false, startedElapsed = SystemClock.elapsedRealtime()), ServiceInfo.FOREGROUND_SERVICE_TYPE_MICROPHONE)
            }
            return
        }

        link = TalkLink(running, { SystemClock.elapsedRealtime() })
        sessionStartedElapsed = SystemClock.elapsedRealtime()
        lostSinceElapsed = 0L
        stats = TalkAudioStats({ SystemClock.elapsedRealtime() })
        WatchStore.wordsTimes.startOver()
        // The link is about as it was in the last talk: begin with the buffer that one came to
        playout = TalkPlayout().apply { startFrom(linkPrefs().getInt(PREF_TARGET, target).coerceAtMost(START_MOST_MS)) }
        lateness.reset()
        WatchStore.setLiveTalkState(LiveTalkUiState.Connecting(main, todoId, todoTitle))

        val notification = buildOngoingNotification(live = false, muted = false, startedElapsed = sessionStartedElapsed)
        startForeground(NOTIFICATION_ID, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_MICROPHONE)
        acquireWakeLock()

        readerThread = Thread({ runChannelSession(nodeId, main, todoId, todoTitle, replace) }, "MachineTalkIO").apply {
            start()
        }
    }

    /**
     * One Talk: the first channel starts it on the phone; when a channel drops while Live, the watch says
     * Reconnecting… and opens a new one for the same session ("resume") for up to [RECONNECT_WINDOW_MS], while the
     * phone keeps the Talk on the Machine going. Only then is the connection lost.
     */
    private fun runChannelSession(nodeId: String, main: Boolean, todoId: String, todoTitle: String, replace: Boolean) {
        val app = applicationContext
        val client = Wearable.getChannelClient(app)
        codec = OpusVoice.create()
        smallLink = false
        val sessionId = "talk_${UUID.randomUUID().toString().replace("-", "").take(16)}"
        val path = WatchTalkProtocol.talkChannelPath(sessionId)
        val startMsg = JSONObject()
            .put("op", "start")
            .put("main", main)
            .put("todo_id", todoId)
            .put("todo_title", todoTitle)
            .put("languages", JSONArray().put(Locale.getDefault().toLanguageTag()))
            .put("replace", replace)
            .put("words", true)
            .put("grows", true)
            .put("confirms", true)
            .put("screen", true)
            .put("small", codec != null)
            .toString()

        val side = object : TalkLink.Side {
            private var node = nodeId
            private var opened: ChannelClient.Channel? = null

            override fun open() {
                val next = Tasks.await(client.openChannel(node, path), CHANNEL_TIMEOUT_SEC, TimeUnit.SECONDS)
                opened = next
                channel = next
                inputStream = Tasks.await(client.getInputStream(next), CHANNEL_TIMEOUT_SEC, TimeUnit.SECONDS)
                outputStream = Tasks.await(client.getOutputStream(next), CHANNEL_TIMEOUT_SEC, TimeUnit.SECONDS)
                lastInboundElapsed = SystemClock.elapsedRealtime()
                lateness.reset()
                sender.stop() // until the phone says what it knows ("link")
            }

            override fun hello(resuming: Boolean) {
                writeControl(if (resuming) JSONObject().put("op", "resume").toString() else startMsg)
            }

            override fun ping() = writePing()

            override fun read() {
                inputStream?.let { readLoop(it) }
            }

            override fun close() {
                closeChannelResources(client, opened)
                opened = null
            }

            override fun writeEnd(): Boolean {
                writeStats()
                return writeControl(JSONObject().put("op", "end").toString())
            }

            override fun dropped(): Boolean {
                val current = WatchStore.liveTalkState.value
                if (current !is LiveTalkUiState.Live) {
                    // Dropped before it was live: the phone is away
                    val next = LiveTalkLogic.reduceConnectionLost(current, getString(R.string.talk_connection_lost))
                    WatchStore.setLiveTalkState(next)
                    if (next is LiveTalkUiState.PhoneNotConnected) WatchStore.setPhoneConnected(false)
                    return false
                }
                val now = SystemClock.elapsedRealtime()
                if (lostSinceElapsed == 0L) lostSinceElapsed = now
                if (now - lostSinceElapsed > RECONNECT_WINDOW_MS) {
                    WatchStore.setLiveTalkState(LiveTalkLogic.reduceConnectionLost(current, getString(R.string.talk_connection_lost)))
                    return false
                }
                stats.reconnected()
                val next = LiveTalkLogic.reduceReconnecting(current)
                WatchStore.setLiveTalkState(next)
                syncMicCapture(next)
                playout.clear()
                return true
            }

            override fun again() {
                runCatching { Thread.sleep(RECONNECT_PAUSE_MS) }
                node = PhoneBridge.phoneNodeId(app) ?: node
            }
        }
        try {
            setupAudioOutput()
            startPlaybackThread()
            startHeartbeat()
            // End pressed before this ran waits on the one it was pressed on
            link?.run(side)
        } catch (_: Exception) {
            if (running.get()) {
                WatchStore.setLiveTalkState(
                    LiveTalkLogic.reduceConnectionLost(WatchStore.liveTalkState.value, getString(R.string.talk_connection_lost)),
                )
            }
        } finally {
            running.set(false)
            stopMicCapture()
            if (SystemClock.elapsedRealtime() - sessionStartedElapsed > 20_000L) linkPrefs().edit().putInt(if (smallLink) PREF_TARGET_SMALL else PREF_TARGET, playout.target).apply()
            val endState = WatchStore.liveTalkState.value
            val drainMs = if (endState is LiveTalkUiState.Ended && endState.reason == "goodbye") GOODBYE_DRAIN_MS else 0L
            teardownAudioOutput(drainMs)
            channel = null
            sender.stop()
            codec?.close()
            codec = null
            PhoneBridge.afterTalk(app)
            val next = nextStart
            nextStart = null
            if (next == null) {
                cleanupForeground()
            } else {
                wakeLock?.let { if (it.isHeld) runCatching { it.release() } }
                runCatching { startService(next) }.onFailure { cleanupForeground() }
            }
        }
    }

    /**
     * Pings the phone every [HEARTBEAT_MS] (it answers each); a channel that hears nothing for [SILENT_LOST_MS] is
     * treated as dropped, so a link that died without closing doesn't leave Talk hanging on "Live".
     */
    private fun startHeartbeat() {
        Thread({
            var beats = 0
            var keptElapsed = SystemClock.elapsedRealtime()
            while (running.get()) {
                try {
                    Thread.sleep(HEARTBEAT_MS)
                } catch (_: InterruptedException) {
                    break
                }
                if (inputStream == null) continue
                writePing()
                if (++beats % STATS_EVERY_BEATS == 0) writeStats()
                if (SystemClock.elapsedRealtime() - keptElapsed >= WatchTalkProtocol.KEEP_EVERY_MS) {
                    keptElapsed = SystemClock.elapsedRealtime()
                    sendKeep()
                }
                if (ending) continue
                if (SystemClock.elapsedRealtime() - lastInboundElapsed > SILENT_LOST_MS) runCatching { inputStream?.close() }
            }
        }, "MachineTalkBeat").apply {
            isDaemon = true
            start()
        }
    }

    private fun readLoop(input: InputStream) {
        while (running.get()) {
            val frame = WatchTalkProtocol.readFrame(input) ?: break
            lastInboundElapsed = SystemClock.elapsedRealtime()
            when (frame.type) {
                WatchTalkProtocol.TYPE_AUDIO_PCM16, WatchTalkProtocol.TYPE_AUDIO_SMALL -> {
                    if (frame.asks) safeWrite { out -> WatchTalkProtocol.writeFrame(out, WatchTalkProtocol.TYPE_HERE, seqOut.getAndIncrement(), frame.timestampMs) }
                    if (frame.payload.isNotEmpty() && !ending) {
                        val late = lateness.late(frame.timestampMs, nowTs())
                        val pcm = if (frame.type == WatchTalkProtocol.TYPE_AUDIO_PCM16) frame.payload else codec?.decode(frame.payload) ?: ByteArray(0)
                        stats.voiceIn(pcm, late)
                        playout.push(pcm, late)
                    }
                }
                WatchTalkProtocol.TYPE_HERE -> sender.confirmed(frame.timestampMs)
                WatchTalkProtocol.TYPE_CLEAR_AUDIO -> {
                    stats.cleared()
                    clearPlaybackBuffer()
                }
                WatchTalkProtocol.TYPE_PING -> {
                    safeWrite { out ->
                        WatchTalkProtocol.writeFrame(out, WatchTalkProtocol.TYPE_PONG, seqOut.getAndIncrement(), frame.timestampMs)
                    }
                }
                WatchTalkProtocol.TYPE_PONG -> {
                    lastRttMs = WatchTalkProtocol.rttMs(frame.timestampMs, nowTs())
                    stats.trip(lastRttMs)
                }
                WatchTalkProtocol.TYPE_CONTROL_JSON -> {
                    handlePhoneControl(frame.jsonText())
                }
            }
        }
    }

    private fun handlePhoneControl(raw: String) {
        val obj = runCatching { JSONObject(raw) }.getOrNull() ?: return
        val op = obj.optString("op", obj.optString("type", ""))
        if (ending) {
            // Ended here already: the phone's last word on it only means it has the End
            if (op == "ended" || op == "error") running.set(false)
            return
        }
        val current = WatchStore.liveTalkState.value
        val nowMs = SystemClock.elapsedRealtime()

        when (op) {
            "state" -> {
                val undoObj = obj.optJSONObject("undo")
                val undo = if (undoObj != null) {
                    LiveTalkLogic.parseUndoKind(undoObj.optString("kind", ""))?.let { kind ->
                        TalkUndoState(
                            kind = kind,
                            label = undoObj.optString("label", ""),
                            secondsLeft = undoObj.optInt("seconds_left", 0),
                            recipient = undoObj.optString("recipient", ""),
                            count = undoObj.optInt("count", 0),
                        )
                    }
                } else {
                    null
                }
                if (obj.optString("state") == "busy") {
                    // Talk is open on another device: the owner chooses (End it and start here, or Done)
                    WatchStore.setLiveTalkState(LiveTalkLogic.reduceOpenElsewhere(current, getString(R.string.talk_open_elsewhere)))
                    stopMicCapture()
                    running.set(false)
                    return
                }
                // Back after a reconnect: a Mute pressed meanwhile stays (the phone hears it next), never undone by
                // the phone's last word from before
                val heldMute = (current as? LiveTalkUiState.Live)?.takeIf { it.reconnecting }?.muted
                if (heldMute != null && heldMute != obj.optBoolean("muted", false)) {
                    CONTROL_WORKER.execute { writeControl(JSONObject().put("op", "mute").put("muted", heldMute).toString()) }
                }
                val update = PhoneTalkStateUpdate(
                    state = obj.optString("state", "connecting"),
                    again = obj.optBoolean("again", false),
                    main = obj.optBoolean("main", LiveTalkLogic.mainOf(current)),
                    muted = heldMute ?: obj.optBoolean("muted", false),
                    todoId = obj.optString("todo_id", ""),
                    todoTitle = obj.optString("todo_title", ""),
                    elapsedSecs = obj.optInt("secs", 0),
                    limitSecs = obj.optInt("limit", 0),
                    warnSecs = obj.optInt("warn", 0),
                    askingConfirm = obj.optBoolean("asking", false),
                    perUse = obj.optBoolean("per_use", false),
                    undo = undo,
                    typing = obj.optBoolean("typing", false),
                    moods = obj.optBoolean("moods", false),
                    heard = obj.optBoolean("heard", false),
                    error = obj.optString("error", ""),
                )
                val wasLive = current is LiveTalkUiState.Live
                val wasMuted = (current as? LiveTalkUiState.Live)?.muted ?: false
                val next = LiveTalkLogic.reducePhoneState(current, update, nowMs, bluetoothActive)
                if (next is LiveTalkUiState.Live) lostSinceElapsed = 0L
                WatchStore.setLiveTalkState(next)
                syncMicCapture(next)
                if (next is LiveTalkUiState.Live && (!wasLive || wasMuted != next.muted)) {
                    if (!wasLive) {
                        sessionStartedElapsed = next.startedElapsedMs
                        writePing()
                    }
                    updateOngoingNotification(live = true, muted = next.muted)
                } else if (next is LiveTalkUiState.Error || next is LiveTalkUiState.Ended) {
                    running.set(false)
                }
            }
            "link" -> {
                val small = if (obj.optBoolean("small")) codec else null
                sender.start(small)
                if (small != null && !smallLink) {
                    smallLink = true
                    playout.quick(linkPrefs().getInt(PREF_TARGET_SMALL, TalkPlayout.QUICK_START_MS).coerceAtMost(QUICK_START_MOST_MS))
                }
            }
            "words" -> {
                val lines = TalkWords.parse(obj)
                WatchStore.addTalkWords(lines, obj.optString("doing", ""))
                val own = lines.any { it is TalkLine.Said && !it.typed && (it.mine || it.at > 0 && WatchStore.talkWords.value.lines.any { had -> had is TalkLine.Said && had.key == it.key && had.mine && !had.typed }) }
                if (own) stats.felt.ownWords()
            }
            "screen" -> WatchStore.setTalkDraft(obj.optString("todo_id", "").takeIf { WatchProtocol.TODO_ID.matches(it) }.orEmpty())
            "typed" -> WatchStore.setTypedNote(
                if (obj.optString("how") == "aloud") WatchStore.TypedNote.SAY_YES_ALOUD else WatchStore.TypedNote.NOT_PASSED_ON,
            )
            "ended" -> {
                val reason = obj.optString("reason", "user")
                val message = obj.optString("message", "")
                val next = LiveTalkLogic.reducePhoneState(
                    current,
                    PhoneTalkStateUpdate(
                        state = "ended",
                        main = LiveTalkLogic.mainOf(current),
                        reason = reason,
                        message = message,
                    ),
                    nowMs,
                )
                WatchStore.setLiveTalkState(next)
                stopMicCapture()
                running.set(false)
            }
            "error" -> {
                // "gone": the phone no longer has this Talk (a reconnect came too late): said in the watch's language
                val msg = if (obj.optString("code") == "gone") {
                    getString(R.string.talk_connection_lost)
                } else {
                    obj.optString("message", "").ifBlank { getString(R.string.talk_failed) }
                }
                val next = LiveTalkLogic.reducePhoneState(
                    current,
                    PhoneTalkStateUpdate(
                        state = "error",
                        main = LiveTalkLogic.mainOf(current),
                        error = msg,
                    ),
                    nowMs,
                )
                WatchStore.setLiveTalkState(next)
                stopMicCapture()
                running.set(false)
            }
        }
    }

    private fun setMuted(muted: Boolean) {
        val next = LiveTalkLogic.reduceLocalMute(WatchStore.liveTalkState.value, muted)
        WatchStore.setLiveTalkState(next)
        syncMicCapture(next)
        if (next is LiveTalkUiState.Live) {
            updateOngoingNotification(live = true, muted = next.muted)
        }
        CONTROL_WORKER.execute {
            writeControl(JSONObject().put("op", "mute").put("muted", muted).toString())
        }
    }

    /** Typed words go to the voice, which answers aloud. While it waits for a spoken yes they stay here: typing never sends. */
    private fun sendTyped(text: String) {
        val said = text.trim().take(TYPED_MOST)
        val live = WatchStore.liveTalkState.value as? LiveTalkUiState.Live
        if (said.isEmpty() || live == null) return
        if (live.askingConfirm) return WatchStore.setTypedNote(WatchStore.TypedNote.SAY_YES_ALOUD)
        WatchStore.setTypedNote(null)
        CONTROL_WORKER.execute {
            if (!writeControl(JSONObject().put("op", "typed").put("text", said).toString())) WatchStore.setTypedNote(WatchStore.TypedNote.NOT_PASSED_ON)
        }
    }

    private fun sendUndo() {
        val next = LiveTalkLogic.reduceLocalUndoTap(WatchStore.liveTalkState.value, getString(R.string.talk_undo_canceled))
        WatchStore.setLiveTalkState(next)
        CONTROL_WORKER.execute {
            writeControl(JSONObject().put("op", "undo").toString())
        }
    }

    private fun endSession(sendEndToPhone: Boolean, reason: String, message: String) {
        val current = WatchStore.liveTalkState.value
        if (ending) return
        val ended = link
        if (running.get()) ended?.end()
        stopMicCapture()
        playout.clear()
        if (LiveTalkLogic.isActive(current)) {
            WatchStore.setLiveTalkState(
                LiveTalkUiState.Ended(
                    main = LiveTalkLogic.mainOf(current),
                    reason = reason,
                    message = message,
                    todoId = LiveTalkLogic.todoIdOf(current),
                    todoTitle = LiveTalkLogic.todoTitleOf(current),
                ),
            )
        }
        if (!running.get() || ended == null) return
        // Closing the channel at once (as before) could throw away what still waited in it, the End with it: the Talk on the
        // Machine then went on for 20 more seconds. The phone closes its side once it has the End.
        END_WORKER.execute {
            ended.finishEnd(connected = sendEndToPhone && outputStream != null) { nextStart != null }
            runCatching { inputStream?.close() }
            runCatching { outputStream?.close() }
        }
    }

    // ---- Mic capture: STRICTLY ONLY while Live && !muted (battery & privacy invariant) ----

    @Synchronized
    private fun syncMicCapture(state: LiveTalkUiState) {
        if (LiveTalkLogic.shouldCaptureMic(state) && running.get()) {
            startMicCapture()
        } else {
            stopMicCapture()
        }
    }

    @Synchronized
    private fun startMicCapture() {
        if (!micActive.compareAndSet(false, true)) return
        micThread = Thread({ micCaptureLoop() }, "MachineTalkMic").apply {
            priority = Thread.MAX_PRIORITY
            start()
        }
    }

    @Synchronized
    private fun stopMicCapture() {
        micActive.set(false)
        micThread?.interrupt()
        micThread = null
    }

    private fun micCaptureLoop() {
        Process.setThreadPriority(Process.THREAD_PRIORITY_URGENT_AUDIO)
        val minBuf = AudioRecord.getMinBufferSize(
            WatchTalkProtocol.SAMPLE_RATE_HZ,
            AudioFormat.CHANNEL_IN_MONO,
            AudioFormat.ENCODING_PCM_16BIT,
        ).coerceAtLeast(MIC_FRAME_BYTES)

        // A quarter second of room: a send that waits on Bluetooth for a moment no longer overruns the recorder
        val recorder = try {
            AudioRecord(
                MediaRecorder.AudioSource.VOICE_COMMUNICATION,
                WatchTalkProtocol.SAMPLE_RATE_HZ,
                AudioFormat.CHANNEL_IN_MONO,
                AudioFormat.ENCODING_PCM_16BIT,
                (minBuf * 2).coerceAtLeast(WatchTalkProtocol.SAMPLE_RATE_HZ / 2),
            )
        } catch (_: SecurityException) {
            micActive.set(false)
            return
        }

        if (recorder.state != AudioRecord.STATE_INITIALIZED) {
            recorder.release()
            micActive.set(false)
            return
        }

        val aec = if (AcousticEchoCanceler.isAvailable()) {
            runCatching { AcousticEchoCanceler.create(recorder.audioSessionId)?.apply { enabled = true } }.getOrNull()
        } else {
            null
        }
        val ns = if (NoiseSuppressor.isAvailable()) {
            runCatching { NoiseSuppressor.create(recorder.audioSessionId)?.apply { enabled = true } }.getOrNull()
        } else {
            null
        }

        stats.set("app", runCatching { packageManager.getPackageInfo(packageName, 0).longVersionCode }.getOrDefault(0L)) // which build a Talk in the log was
        stats.set("rec_hz", recorder.sampleRate)
        stats.set("rec_buf", recorder.bufferSizeInFrames * 1000 / recorder.sampleRate.coerceAtLeast(1))
        stats.set("aec", if (aec == null) -1 else if (aec.enabled) 1 else 0)
        stats.set("ns", if (ns == null) -1 else if (ns.enabled) 1 else 0)
        val frame = ByteArray(MIC_FRAME_BYTES)
        try {
            recorder.startRecording()
            while (micActive.get() && running.get()) {
                var filled = 0
                while (filled < frame.size && micActive.get() && running.get()) {
                    val n = recorder.read(frame, filled, frame.size - filled)
                    if (n <= 0) break
                    filled += n
                }
                if (filled == frame.size && micActive.get() && running.get()) {
                    val before = SystemClock.elapsedRealtime()
                    sender.send(frame.copyOf(), nowTs())
                    stats.micFrame(frame, SystemClock.elapsedRealtime() - before)
                }
            }
        } catch (_: Exception) {
            // Stopped or stream closed
        } finally {
            stats.micPaused()
            micActive.set(false)
            runCatching { aec?.release() }
            runCatching { ns?.release() }
            runCatching { recorder.stop() }
            runCatching { recorder.release() }
        }
    }

    // ---- Speaker & Bluetooth earbuds output ----

    private fun setupAudioOutput() {
        val am = getSystemService(AudioManager::class.java)
        if (am != null) {
            previousAudioMode = am.mode
            am.mode = AudioManager.MODE_IN_COMMUNICATION
            val attrs = AudioAttributes.Builder()
                .setUsage(AudioAttributes.USAGE_VOICE_COMMUNICATION)
                .setContentType(AudioAttributes.CONTENT_TYPE_SPEECH)
                .build()
            val focus = AudioFocusRequest.Builder(AudioManager.AUDIOFOCUS_GAIN_TRANSIENT_EXCLUSIVE)
                .setAudioAttributes(attrs)
                .build()
            audioFocusRequest = focus
            runCatching { am.requestAudioFocus(focus) }

            selectOutputDevice(am)
            val cb = object : AudioDeviceCallback() {
                override fun onAudioDevicesAdded(addedDevices: Array<out AudioDeviceInfo>) {
                    selectOutputDevice(am)
                }

                override fun onAudioDevicesRemoved(removedDevices: Array<out AudioDeviceInfo>) {
                    selectOutputDevice(am)
                }
            }
            deviceCallback = cb
            am.registerAudioDeviceCallback(cb, null)
        }

        // Room for 160 ms: the playout thread keeps it fed (silence when there's no voice), so it never runs dry, and a
        // write the audio system holds up (measured up to ~190 ms) still leaves sound queued in the track
        val minBuf = AudioTrack.getMinBufferSize(
            WatchTalkProtocol.SAMPLE_RATE_HZ,
            AudioFormat.CHANNEL_OUT_MONO,
            AudioFormat.ENCODING_PCM_16BIT,
        ).coerceAtLeast(WatchTalkProtocol.FRAME_PCM_BYTES * 8)

        val attrs = AudioAttributes.Builder()
            .setUsage(AudioAttributes.USAGE_VOICE_COMMUNICATION)
            .setContentType(AudioAttributes.CONTENT_TYPE_SPEECH)
            .build()
        val format = AudioFormat.Builder()
            .setSampleRate(WatchTalkProtocol.SAMPLE_RATE_HZ)
            .setChannelMask(AudioFormat.CHANNEL_OUT_MONO)
            .setEncoding(AudioFormat.ENCODING_PCM_16BIT)
            .build()

        val track = AudioTrack.Builder()
            .setAudioAttributes(attrs)
            .setAudioFormat(format)
            .setTransferMode(AudioTrack.MODE_STREAM)
            .setBufferSizeInBytes(minBuf)
            .build()
        track.play()
        audioTrack = track
        stats.set("trk_hz", track.sampleRate)
        stats.set("trk_buf", track.bufferSizeInFrames * 1000 / track.sampleRate.coerceAtLeast(1))
    }

    private fun selectOutputDevice(am: AudioManager) {
        val devices = am.availableCommunicationDevices
        val bluetooth = devices.firstOrNull { it.type == AudioDeviceInfo.TYPE_BLE_HEADSET }
            ?: devices.firstOrNull { it.type == AudioDeviceInfo.TYPE_BLUETOOTH_SCO }
            ?: devices.firstOrNull { it.type == AudioDeviceInfo.TYPE_USB_HEADSET }
        if (bluetooth != null) {
            runCatching { am.setCommunicationDevice(bluetooth) }
            bluetoothActive = true
        } else {
            val speaker = devices.firstOrNull { it.type == AudioDeviceInfo.TYPE_BUILTIN_SPEAKER }
            if (speaker != null) {
                runCatching { am.setCommunicationDevice(speaker) }
            } else {
                runCatching { am.clearCommunicationDevice() }
            }
            bluetoothActive = false
        }
        WatchStore.setLiveTalkState(LiveTalkLogic.reduceLocalAudioRoute(WatchStore.liveTalkState.value, bluetoothActive))
    }

    /** Plays 20 ms at a time out of [playout] (silence when dry); the AudioTrack's blocking write keeps the pace. */
    private fun startPlaybackThread() {
        playout.clear()
        playbackThread = Thread({
            Process.setThreadPriority(Process.THREAD_PRIORITY_URGENT_AUDIO)
            val chunk = ShortArray(WatchTalkProtocol.FRAME_SAMPLES)
            var quiet = 0
            while (!Thread.currentThread().isInterrupted) {
                val track = audioTrack ?: break
                val queued = playout.queuedSamples
                val voiced = playout.pull(chunk)
                quiet = if (voiced && chunk.any { it > TalkPlayout.HUSH_PEAK }) 0 else quiet + 1
                if (quiet == 0) stats.felt.voice(track.bufferSizeInFrames * 1000 / track.sampleRate.coerceAtLeast(1))
                WatchStore.setTalking(quiet < QUIET_FRAMES)
                val before = SystemClock.elapsedRealtime()
                val wrote = track.write(chunk, 0, chunk.size, AudioTrack.WRITE_BLOCKING)
                if (wrote < 0) break
                stats.played(wrote, if (voiced) queued else -1, SystemClock.elapsedRealtime() - before)
            }
        }, "MachineTalkPlay").apply { start() }
    }

    private fun clearPlaybackBuffer() {
        playout.clear()
    }

    private fun teardownAudioOutput(drainMs: Long) {
        if (drainMs > 0L) {
            val deadline = SystemClock.elapsedRealtime() + drainMs
            while (playout.queuedSamples > 0 && SystemClock.elapsedRealtime() < deadline) {
                runCatching { Thread.sleep(20) }
            }
        }
        playout.clear()
        playbackThread?.interrupt()
        playbackThread = null

        val track = audioTrack
        audioTrack = null
        if (track != null) {
            runCatching { track.pause() }
            runCatching { track.flush() }
            runCatching { track.stop() }
            runCatching { track.release() }
        }

        val am = getSystemService(AudioManager::class.java)
        if (am != null) {
            deviceCallback?.let { runCatching { am.unregisterAudioDeviceCallback(it) } }
            deviceCallback = null
            runCatching { am.clearCommunicationDevice() }
            audioFocusRequest?.let { runCatching { am.abandonAudioFocusRequest(it) } }
            audioFocusRequest = null
            runCatching { am.mode = previousAudioMode }
        }
    }

    // ---- Channel helpers ----

    private fun writeControl(json: String): Boolean = safeWrite { out ->
        WatchTalkProtocol.writeJsonFrame(out, seqOut.getAndIncrement(), nowTs(), json)
    }

    /** The watch's audio numbers for the phone (and from there the Machine's log): no audio, no words. */
    private fun writeStats() {
        val s = stats
        audioTrack?.let { track ->
            runCatching { s.set("trk_under", track.underrunCount) }
            runCatching { s.set("dev", track.routedDevice?.type ?: -1) }
        }
        s.set("bt", if (bluetoothActive) 1 else 0)
        s.set("rtt", lastRttMs)
        s.set("target", playout.target)
        s.set("queue", playout.worstQueueMs())
        s.set("drain", playout.drainedMs)
        s.set("grow", playout.grownMs)
        s.set("mid_under", playout.midUnderruns)
        s.set("small", if (smallLink) 1 else 0)
        s.set("cut", sender.cutMs)
        s.felt.tellWords()
        s.set("dim", WatchStore.wordsTimes.secs(WordsLook.DIM))
        s.set("hid_lock", WatchStore.wordsTimes.secs(WordsLook.LOCKED))
        s.set("hid_off", WatchStore.wordsTimes.secs(WordsLook.OFF_WRIST))
        s.set("hid_app", WatchStore.wordsTimes.secs(WordsLook.AWAY))
        val obj = JSONObject().put("op", "stats")
        for ((k, v) in s.summary(playout.underruns, playout.skips, playout.drops)) obj.put(k, v)
        writeControl(obj.toString())
    }

    /**
     * The phone's foreground service lasts about 3 minutes on Android 14+ (shortService); this message reaches its
     * WearBridgeService, which renews it. Not a channel frame: only a Data Layer message lets the phone renew it.
     */
    private fun sendKeep() {
        val node = channel?.nodeId ?: return
        runCatching { Wearable.getMessageClient(applicationContext).sendMessage(node, WatchTalkProtocol.PATH_TALK_KEEP, ByteArray(0)) }
    }

    private fun writePing() {
        safeWrite { out ->
            WatchTalkProtocol.writeFrame(out, WatchTalkProtocol.TYPE_PING, seqOut.getAndIncrement(), nowTs())
        }
    }

    /** False when there is no channel, or it is gone. */
    private fun safeWrite(block: (OutputStream) -> Unit): Boolean {
        val out = outputStream ?: return false
        return synchronized(writeLock) { runCatching { block(out) }.isSuccess }
    }

    private fun linkPrefs() = getSharedPreferences("talk_link", Context.MODE_PRIVATE)

    private fun nowTs(): Int = (SystemClock.elapsedRealtime() and 0x7FFFFFFFL).toInt()

    private fun closeChannelResources(client: ChannelClient, opened: ChannelClient.Channel?) {
        runCatching { inputStream?.close() }
        runCatching { outputStream?.close() }
        inputStream = null
        outputStream = null
        channel = null
        if (opened != null) {
            runCatching { Tasks.await(client.close(opened), 3, TimeUnit.SECONDS) }
        }
    }

    // ---- OngoingActivity & Foreground Notification ----

    private fun buildOngoingNotification(live: Boolean, muted: Boolean, startedElapsed: Long): Notification {
        val manager = getSystemService(NotificationManager::class.java)
        if (manager != null && manager.getNotificationChannel(CHANNEL_ID) == null) {
            val ch = NotificationChannel(
                CHANNEL_ID,
                getString(R.string.talk_channel),
                NotificationManager.IMPORTANCE_LOW,
            )
            manager.createNotificationChannel(ch)
        }

        val openIntent = Intent(this, MainActivity::class.java).apply {
            action = MainActivity.ACTION_TALK
            putExtra(MainActivity.EXTRA_OPEN_EXISTING, true)
            addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP or Intent.FLAG_ACTIVITY_NEW_TASK)
        }
        val openPending = PendingIntent.getActivity(
            this,
            201,
            openIntent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )

        val endIntent = Intent(this, WearTalkService::class.java).setAction(ACTION_END)
        val endPending = PendingIntent.getService(
            this,
            202,
            endIntent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )

        val statusLabel = when {
            !live -> getString(R.string.talk_connecting)
            muted -> getString(R.string.talk_muted)
            else -> getString(R.string.talk_live_label)
        }

        val builder = NotificationCompat.Builder(this, CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_machine_monochrome)
            .setContentTitle(getString(R.string.talk_notification_title))
            .setContentText(statusLabel)
            .setOngoing(true)
            .setOnlyAlertOnce(true)
            .setCategory(NotificationCompat.CATEGORY_CALL)
            .setContentIntent(openPending)

        if (live) {
            val muteIntent = Intent(this, WearTalkService::class.java).setAction(ACTION_TOGGLE_MUTE)
            val mutePending = PendingIntent.getService(
                this,
                203,
                muteIntent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
            )
            builder.addAction(
                if (muted) R.drawable.ic_mic else R.drawable.ic_mic_off,
                getString(if (muted) R.string.talk_unmute else R.string.talk_mute),
                mutePending,
            )
        }
        builder.addAction(R.drawable.ic_stop, getString(R.string.talk_end), endPending)

        val ongoingStatus = Status.Builder()
            .addTemplate(getString(R.string.talk_ongoing_template))
            .addPart("time", Status.StopwatchPart(startedElapsed))
            .build()

        val ongoing = OngoingActivity.Builder(applicationContext, NOTIFICATION_ID, builder)
            .setStaticIcon(R.drawable.ic_machine_monochrome)
            .setTouchIntent(openPending)
            .setStatus(ongoingStatus)
            .build()
        ongoing.apply(applicationContext)

        return builder.build()
    }

    private fun updateOngoingNotification(live: Boolean, muted: Boolean) {
        val manager = getSystemService(NotificationManager::class.java) ?: return
        val n = buildOngoingNotification(live, muted, sessionStartedElapsed)
        runCatching { manager.notify(NOTIFICATION_ID, n) }
    }

    private fun acquireWakeLock() {
        val pm = getSystemService(PowerManager::class.java) ?: return
        wakeLock = pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "themachine:wear-live-talk").apply {
            setReferenceCounted(false)
            acquire(WatchTalkProtocol.MAX_WAKE_LOCK_MS)
        }
    }

    private fun cleanupForeground() {
        wakeLock?.let { if (it.isHeld) runCatching { it.release() } }
        wakeLock = null
        stopForeground(STOP_FOREGROUND_REMOVE)
        stopSelf()
    }

    override fun onDestroy() {
        running.set(false)
        stopMicCapture()
        wakeLock?.let { if (it.isHeld) runCatching { it.release() } }
        super.onDestroy()
    }

    companion object {
        const val ACTION_START = "computer.themachine.app.wear.ACTION_TALK_START"
        const val ACTION_TOGGLE_MUTE = "computer.themachine.app.wear.ACTION_TALK_TOGGLE_MUTE"
        const val ACTION_SET_MUTE = "computer.themachine.app.wear.ACTION_TALK_SET_MUTE"
        const val ACTION_UNDO = "computer.themachine.app.wear.ACTION_TALK_UNDO"
        const val ACTION_TYPED = "computer.themachine.app.wear.ACTION_TALK_TYPED"
        const val ACTION_END = "computer.themachine.app.wear.ACTION_TALK_END"

        const val EXTRA_NODE_ID = "node_id"
        const val EXTRA_MAIN = "main"
        const val EXTRA_TODO_ID = "todo_id"
        const val EXTRA_TODO_TITLE = "todo_title"
        const val EXTRA_MUTED = "muted"
        const val EXTRA_REPLACE = "replace"
        const val EXTRA_TEXT = "text"

        private const val CHANNEL_ID = "wear_live_talk"
        private const val NOTIFICATION_ID = 7402
        private const val CHANNEL_TIMEOUT_SEC = 10L
        private const val GOODBYE_DRAIN_MS = 350L
        private const val MIC_FRAME_BYTES = WatchTalkProtocol.FRAME_PCM_BYTES * 2 // 40 ms: half the packets of 20 ms
        private const val RECONNECT_WINDOW_MS = 15_000L // the phone keeps the Talk 20 s (WearTalkSessionLogic.RESUME_GRACE_MS)
        private const val RECONNECT_PAUSE_MS = 1_000L
        private const val PREF_TARGET = "target_ms"
        private const val START_MOST_MS = 500
        private const val PREF_TARGET_SMALL = "target_small_ms"
        private const val QUICK_START_MOST_MS = 250
        private const val TYPED_MOST = 300
        private const val QUIET_FRAMES = 25 // half a second: the robot stops talking
        private const val HEARTBEAT_MS = 1_000L
        private const val STATS_EVERY_BEATS = 6 // the audio numbers every 6 s, so a lost link still leaves recent ones
        private const val SILENT_LOST_MS = 10_000L

        private val CONTROL_WORKER = Executors.newSingleThreadExecutor()
        private val END_WORKER = Executors.newSingleThreadExecutor()

        private fun startIntent(context: Context, nodeId: String, main: Boolean, todoId: String, todoTitle: String, replace: Boolean) =
            Intent(context, WearTalkService::class.java).apply {
                action = ACTION_START
                putExtra(EXTRA_NODE_ID, nodeId)
                putExtra(EXTRA_MAIN, main)
                putExtra(EXTRA_TODO_ID, todoId)
                putExtra(EXTRA_TODO_TITLE, todoTitle)
                putExtra(EXTRA_REPLACE, replace)
            }

        /**
         * Pre-flight check BEFORE starting the foreground service or opening the mic:
         * - Verifies RECORD_AUDIO permission.
         * - Verifies a paired phone node is reachable (otherwise plainly reports PhoneNotConnected and does NOT start).
         */
        fun requestStart(
            context: Context,
            main: Boolean,
            todoId: String = "",
            todoTitle: String = "",
            replace: Boolean = false,
        ) {
            val app = context.applicationContext
            WatchStore.init(app)
            if (WatchStore.recordingState.value is RecordingUiState.Recording) {
                WatchStore.setLiveTalkState(
                    LiveTalkUiState.Error(
                        message = app.getString(R.string.talk_recording_active),
                        main = main,
                        todoId = todoId,
                        todoTitle = todoTitle,
                    ),
                )
                return
            }
            if (ContextCompat.checkSelfPermission(app, Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) {
                WatchStore.setLiveTalkState(
                    LiveTalkUiState.Error(
                        message = app.getString(R.string.talk_mic_required),
                        main = main,
                        todoId = todoId,
                        todoTitle = todoTitle,
                        needsMicPermission = true,
                    ),
                )
                return
            }
            WatchStore.setLiveTalkState(LiveTalkUiState.Connecting(main, todoId, todoTitle))
            CONTROL_WORKER.execute {
                val node = PhoneBridge.phoneNodeId(app)
                if (node == null) {
                    WatchStore.setLiveTalkState(LiveTalkUiState.PhoneNotConnected(main, todoId, todoTitle))
                    return@execute
                }
                ContextCompat.startForegroundService(app, startIntent(app, node, main, todoId, todoTitle, replace))
            }
        }

        fun setMuted(context: Context, muted: Boolean) {
            val intent = Intent(context, WearTalkService::class.java).apply {
                action = ACTION_SET_MUTE
                putExtra(EXTRA_MUTED, muted)
            }
            runCatching { context.startService(intent) }
        }

        fun type(context: Context, text: String) {
            val intent = Intent(context, WearTalkService::class.java).setAction(ACTION_TYPED).putExtra(EXTRA_TEXT, text)
            runCatching { context.startService(intent) }
        }

        fun undoSend(context: Context) {
            val intent = Intent(context, WearTalkService::class.java).setAction(ACTION_UNDO)
            runCatching { context.startService(intent) }
        }

        fun end(context: Context) {
            val intent = Intent(context, WearTalkService::class.java).setAction(ACTION_END)
            runCatching { context.startService(intent) }
        }
    }
}
