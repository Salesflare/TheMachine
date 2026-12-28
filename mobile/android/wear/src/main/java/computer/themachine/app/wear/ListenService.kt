package computer.themachine.app.wear

import android.Manifest
import android.app.AlarmManager
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.content.pm.PackageManager
import android.content.pm.ServiceInfo
import android.database.ContentObserver
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import android.media.AudioFormat
import android.media.AudioRecord
import android.media.MediaRecorder
import android.os.BatteryManager
import android.os.Handler
import android.os.IBinder
import android.os.Looper
import android.os.PowerManager
import android.os.SystemClock
import android.provider.Settings
import androidx.core.app.NotificationCompat
import androidx.core.content.ContextCompat
import androidx.wear.ongoing.OngoingActivity
import androidx.wear.ongoing.Status
import java.io.ByteArrayOutputStream
import java.time.Instant
import java.util.UUID
import java.util.concurrent.Executors
import java.util.concurrent.ScheduledFuture
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicBoolean

/**
 * Listen all day, an owner-only experiment (`wear_listen_all_day` on the Machine; the watch offers it only then):
 * - Starts only on the owner's press, and shows it all the while: an ongoing notification and the watch face's
 *   ongoing icon say Listening, with Pause one tap away (and on Home).
 * - Keeps only voice (ListenGate): each piece of talk goes to the Machine as its own recording, through the meeting
 *   notes path (30-second chunks over the phone, each deleted on the watch once the Machine has it), and the
 *   Machine writes notes and to-dos from it as from a meeting. Quiet and pieces with too little voice never leave.
 * - Light on the battery: chunks are AAC for a phone that decodes them (WatchAudio, a tenth of the WAV's bytes), sent
 *   in batches (ListenBatch) rather than every 30 seconds, and the microphone is read half a second at a time.
 * - While it's quiet the microphone samples (ListenDuty): half a second on, then stopped for 5 seconds; possible
 *   voice keeps it on until the piece ends. In between the watch sleeps: an alarm (allowed while idle, no exact-alarm
 *   permission) wakes it for the next sample, and a short timed wake lock holds it awake only until that sample is read.
 * - Off the wrist, at bedtime or in theater mode (ListenAway) the microphone is off and the service waits for the
 *   watch to say otherwise (its off-body sensor, the mode's setting), without a wake lock or a timer; then it listens
 *   again by itself, still in the foreground service the owner started.
 * - Pause turns the microphone off, and the piece going on goes as it is; Stop does the same and ends it.
 * - The owner's choice is kept (ListenResume): after an app update, a restart of the watch or the system ending the
 *   service, listening comes back where Android allows it, else one tap on "Listening stopped" brings it back. Never
 *   after Pause or Stop.
 * - Nothing else wakes the watch: no timers but the batch's send, the notification changes only with the state, and
 *   the battery readout is read from the screen (ListenBattery).
 */
class ListenService : Service() {
    private val running = AtomicBoolean(false)
    private val paused = AtomicBoolean(false)
    private val uploader = Executors.newSingleThreadScheduledExecutor { Thread(it, UPLOADER) } // saves, encodes, sends, in order
    private var batch: ScheduledFuture<*>? = null // the waiting audio's send (uploader thread only)
    private var waitingChunks = 0 // uploader thread only
    private var thread: Thread? = null
    private val lock = Object() // the loop waits on it: a pause, resume, stop or a change of away wakes it
    private var signaled = false // guarded by lock
    @Volatile private var away: ListenAway.Why? = null
    @Volatile private var offWrist = false
    @Volatile private var bedtime = false
    @Volatile private var theater = false
    private var watching = false // main thread only

    override fun onBind(intent: Intent?): IBinder? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        WatchStore.init(applicationContext)
        when (intent?.action) {
            ACTION_START -> start()
            ACTION_PAUSE -> setPaused(true)
            ACTION_RESUME -> setPaused(false)
            ACTION_STOP -> {
                ListenResume.setChoice(this, ListenResume.Choice.OFF)
                ListenResume.clear(this)
                running.set(false)
                signal()
            }
            // The system ended the service and restarts it (sticky): listening again only when the owner left it on
            null -> if (ListenResume.choice(this) == ListenResume.Choice.ON) start(restarted = true) else stopSelf()
        }
        return START_STICKY
    }

    private fun start(restarted: Boolean = false) {
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED ||
            !WatchStore.todos.value.listen
        ) {
            stopSelf()
            return
        }
        if (!running.compareAndSet(false, true)) return setPaused(false)
        paused.set(false)
        try {
            startForeground(NOTIFICATION_ID, notification(), ServiceInfo.FOREGROUND_SERVICE_TYPE_MICROPHONE)
        } catch (_: RuntimeException) { // Android 14 and later refuse the microphone from the background: one tap brings it back
            running.set(false)
            stopSelf()
            ListenResume.offer(this, ListenResume.Why.STOPPED)
            return
        }
        ListenResume.setChoice(this, ListenResume.Choice.ON)
        ListenResume.clear(this)
        if (!restarted) {
            ListenBattery.started(this)
            ListenResume.setSince(this, System.currentTimeMillis())
        }
        watch()
        publishState()
        thread = Thread({ loop() }, "MachineListen").apply { start() }
    }

    private fun setPaused(value: Boolean) {
        if (!running.get()) return
        ListenResume.setChoice(this, if (value) ListenResume.Choice.PAUSED else ListenResume.Choice.ON)
        paused.set(value)
        signal()
        publishState()
    }

    /** The state on Home and in the notification: changes only with the state itself, never on a timer. */
    private fun publishState(notify: Boolean = true) {
        WatchStore.setListenState(
            when {
                paused.get() -> ListenState.PAUSED
                away == ListenAway.Why.OFF_WRIST -> ListenState.OFF_WRIST
                away == ListenAway.Why.BEDTIME -> ListenState.BEDTIME
                else -> ListenState.LISTENING
            },
        )
        if (notify) runCatching { getSystemService(NotificationManager::class.java)?.notify(NOTIFICATION_ID, notification()) }
    }

    private fun signal() = synchronized(lock) {
        signaled = true
        lock.notifyAll()
    }

    /** Waits until [signal], or [ms] when given. Without a wake lock this doesn't wake a sleeping watch, nor need to. */
    private fun waitFor(ms: Long = 0) = synchronized(lock) {
        if (!signaled) lock.wait(ms)
        signaled = false
    }

    // Off the wrist, bedtime and theater mode: the watch says when they change (a wake-up sensor, a setting), so the
    // service waits for them instead of looking.
    private val body = object : SensorEventListener {
        override fun onSensorChanged(event: SensorEvent) {
            offWrist = event.values.firstOrNull() == 0f // 0: off the body, 1: on it
            awayChanged()
        }

        override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) = Unit
    }

    private val modes = object : ContentObserver(Handler(Looper.getMainLooper())) {
        override fun onChange(selfChange: Boolean) {
            readModes()
            awayChanged()
        }
    }

    // The next sample's alarm: wakes a sleeping watch, holds it awake (timed) until the loop has read the sample
    private val sampleWake by lazy {
        getSystemService(PowerManager::class.java)
            ?.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "themachine:wear-listen-sample")
            ?.apply { setReferenceCounted(false) }
    }

    private val sampleAlarm = object : BroadcastReceiver() {
        override fun onReceive(context: Context, intent: Intent) {
            runCatching { sampleWake?.acquire(SAMPLE_WAKE_MS) }
            signal()
        }
    }

    private val sampleIntent by lazy {
        PendingIntent.getBroadcast(this, 205, Intent(ACTION_SAMPLE).setPackage(packageName), PendingIntent.FLAG_IMMUTABLE)
    }

    private fun alarmIn(ms: Long) {
        val alarms = getSystemService(AlarmManager::class.java) ?: return
        runCatching { alarms.setAndAllowWhileIdle(AlarmManager.ELAPSED_REALTIME_WAKEUP, SystemClock.elapsedRealtime() + ms, sampleIntent) }
    }

    private fun cancelAlarm() {
        runCatching { getSystemService(AlarmManager::class.java)?.cancel(sampleIntent) }
    }

    private val power = object : BroadcastReceiver() {
        override fun onReceive(context: Context, intent: Intent) {
            if (intent.action == Intent.ACTION_POWER_DISCONNECTED) ListenBattery.unplugged(context)
        }
    }

    private fun watch() {
        if (watching) return
        watching = true
        val sensors = getSystemService(SensorManager::class.java)
        sensors?.getDefaultSensor(Sensor.TYPE_LOW_LATENCY_OFFBODY_DETECT, true)?.let { sensor ->
            runCatching { sensors.registerListener(body, sensor, SensorManager.SENSOR_DELAY_NORMAL) } // none: never away for it
        }
        for (key in MODE_KEYS) runCatching { contentResolver.registerContentObserver(Settings.Global.getUriFor(key), false, modes) }
        readModes()
        ContextCompat.registerReceiver(this, power, IntentFilter(Intent.ACTION_POWER_DISCONNECTED), ContextCompat.RECEIVER_NOT_EXPORTED)
        ContextCompat.registerReceiver(this, sampleAlarm, IntentFilter(ACTION_SAMPLE), ContextCompat.RECEIVER_NOT_EXPORTED)
        away = ListenAway.why(offWrist, bedtime, theater)
    }

    private fun unwatch() {
        if (!watching) return
        watching = false
        runCatching { getSystemService(SensorManager::class.java)?.unregisterListener(body) }
        runCatching { contentResolver.unregisterContentObserver(modes) }
        runCatching { unregisterReceiver(power) }
        runCatching { unregisterReceiver(sampleAlarm) }
        cancelAlarm()
        offWrist = false
        away = null
    }

    /** Bedtime and theater mode, where the watch has them (a watch without them reads off, as does one refusing). */
    private fun readModes() {
        fun on(key: String) = runCatching { Settings.Global.getInt(contentResolver, key, 0) == 1 }.getOrDefault(false)
        bedtime = on(BEDTIME_MODE)
        theater = on(THEATER_MODE)
    }

    private fun awayChanged() {
        val now = ListenAway.why(offWrist, bedtime, theater)
        if (now == away || !running.get()) return
        away = now
        signal()
        publishState()
    }

    private fun loop() {
        val gate = ListenGate()
        val duty = ListenDuty()
        var piece: Piece? = null
        var record: AudioRecord? = null
        var warmup = 0 // frames still left out of a sample that just started
        val buffer = ByteArray(ListenGate.FRAME_BYTES * READ_FRAMES)
        fun handle(events: List<ListenGate.Event>) {
            for (event in events) {
                when (event) {
                    ListenGate.Event.Start -> piece = newPiece()
                    is ListenGate.Event.Audio -> piece?.add(event.pcm)
                    is ListenGate.Event.End -> {
                        piece?.end(event.keep)
                        piece = null
                    }
                }
            }
        }
        try {
            while (running.get()) {
                if (paused.get() || away != null) {
                    if (record != null) { // the mic goes off at once; what was said so far goes as it is
                        release(record)
                        record = null
                        handle(gate.flush())
                        sendSoon(now = true)
                    }
                    duty.reset()
                    waitFor() // no wake-ups while it waits: a resume, stop or the watch back on the wrist wakes it
                    continue
                }
                if (record == null) {
                    record = open() ?: break
                    warmup = WARMUP_FRAMES
                } else if (record.recordingState != AudioRecord.RECORDSTATE_RECORDING) { // after a rest
                    runCatching { sampleWake?.acquire(SAMPLE_WAKE_MS) } // awake until this sample is read (then the mic's own)
                    if (!runCatching { record.startRecording() }.isSuccess || record.recordingState != AudioRecord.RECORDSTATE_RECORDING) {
                        release(record)
                        record = open() ?: break
                    }
                    warmup = WARMUP_FRAMES
                }
                var read = 0 // half a second at a time: two wake-ups a second, not fifty
                while (read < buffer.size && running.get() && !paused.get() && away == null) {
                    val n = record.read(buffer, read, buffer.size - read)
                    if (n <= 0) break
                    read += n
                }
                var offset = 0
                var loud = false
                while (offset + ListenGate.FRAME_BYTES <= read) {
                    if (warmup > 0) {
                        warmup--
                    } else {
                        handle(gate.feed(buffer.copyOfRange(offset, offset + ListenGate.FRAME_BYTES)))
                        loud = loud || gate.possibleVoice
                    }
                    offset += ListenGate.FRAME_BYTES
                }
                val restMs = duty.next(read / ListenGate.FRAME_BYTES * ListenGate.FRAME_MS, loud, gate.inPiece)
                if (restMs > 0 && running.get() && !paused.get() && away == null) { // quiet: the mic stops until the next sample
                    runCatching { record.stop() }
                    gate.gap()
                    alarmIn(restMs) // wakes the watch for the next sample; it sleeps until then
                    runCatching { sampleWake?.release() }
                    waitFor(restMs) // returns at once on the alarm, or by itself while the watch is awake anyway
                    cancelAlarm()
                }
            }
        } catch (_: InterruptedException) {
        } finally {
            cancelAlarm()
            runCatching { sampleWake?.release() }
            Handler(Looper.getMainLooper()).post { unwatch() }
            record?.let(::release)
            handle(gate.flush())
            sendSoon(now = true)
            running.set(false)
            ListenBattery.stopped(this)
            WatchStore.setListenState(ListenState.OFF)
            stopForeground(STOP_FOREGROUND_REMOVE)
            stopSelf()
            ListenResume.offer(this, ListenResume.Why.STOPPED) // the mic went away, not the owner's Stop: offered back
        }
    }

    private fun open(): AudioRecord? {
        val min = AudioRecord.getMinBufferSize(WatchProtocol.SAMPLE_RATE_HZ, AudioFormat.CHANNEL_IN_MONO, AudioFormat.ENCODING_PCM_16BIT)
        val record = try {
            AudioRecord(
                MediaRecorder.AudioSource.VOICE_RECOGNITION, // no gain tricks of the call path, as the meeting recorder
                WatchProtocol.SAMPLE_RATE_HZ,
                AudioFormat.CHANNEL_IN_MONO,
                AudioFormat.ENCODING_PCM_16BIT,
                maxOf(min, ListenGate.FRAME_BYTES * READ_FRAMES * 2), // room for two reads
            )
        } catch (_: SecurityException) {
            return null
        }
        if (record.state != AudioRecord.STATE_INITIALIZED) {
            record.release()
            return null
        }
        record.startRecording()
        return record
    }

    private fun release(record: AudioRecord) {
        runCatching { record.stop() }
        runCatching { record.release() }
    }

    /** One piece of talk: its own recording, saved in 30-second chunks as it goes (sent in batches), finished when it ends. */
    private inner class Piece(val sessionId: String, val startedIso: String) {
        private val pcm = ByteArrayOutputStream(WatchProtocol.CHUNK_PCM_BYTES)
        private var seq = 0

        fun add(frame: ByteArray) {
            pcm.write(frame)
            if (pcm.size() >= WatchProtocol.CHUNK_PCM_BYTES) flush()
        }

        /** The chunk so far: encoded and saved off the microphone's thread, then it waits for the batch. */
        private fun flush() {
            if (pcm.size() == 0 || seq >= WatchProtocol.MAX_CHUNKS) return
            val app = applicationContext
            val n = seq++
            val audio = pcm.toByteArray()
            pcm.reset()
            uploader.execute {
                val chunk = WatchAudio.chunk(audio, aac = PhoneBridge.phoneDecodesAac(app))
                WatchStore.saveAudioChunk(app, sessionId, n, chunk.bytes, chunk.ext)
                waitingChunks++
                sendSoon()
            }
        }

        fun end(keep: Boolean) {
            val app = applicationContext
            if (!keep) { // its chunks go from the watch, most of them never sent at all
                pcm.reset()
                uploader.execute { PhoneBridge.discardRecording(app, sessionId) }
                return
            }
            flush()
            val ended = Instant.now().toString()
            val chunks = seq
            uploader.execute {
                WatchStore.savePendingMeetingFinish(app, sessionId, startedIso, ended, chunks)
                sendSoon()
            }
        }
    }

    /** Audio waits: send it in the batch's time, or now (ListenBatch). Runs on the uploader thread, or schedules there. */
    private fun sendSoon(now: Boolean = false) {
        if (Thread.currentThread().name != UPLOADER) {
            runCatching { uploader.execute { sendSoon(now) } }
            return
        }
        if (now || ListenBatch.sendNow(waitingChunks, charging())) {
            batch?.cancel(false)
            batch = null
            send()
        } else if (batch == null) {
            batch = uploader.schedule({
                batch = null
                send()
            }, ListenBatch.BATCH_MS, TimeUnit.MILLISECONDS)
        }
    }

    private fun send() {
        waitingChunks = 0
        PhoneBridge.sendWaiting(applicationContext)
    }

    private fun charging(): Boolean = getSystemService(BatteryManager::class.java)?.isCharging == true

    private fun newPiece(): Piece {
        val sessionId = "${WatchProtocol.LISTEN_PREFIX}${UUID.randomUUID().toString().replace("-", "").take(16)}"
        WatchStore.bindRecording(applicationContext, sessionId)
        return Piece(sessionId, Instant.now().toString())
    }

    private fun notification(): Notification {
        val manager = getSystemService(NotificationManager::class.java)
        if (manager != null && manager.getNotificationChannel(CHANNEL_ID) == null) {
            manager.createNotificationChannel(NotificationChannel(CHANNEL_ID, getString(R.string.listen_button), NotificationManager.IMPORTANCE_LOW))
        }
        val open = PendingIntent.getActivity(
            this, 201,
            Intent(this, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP or Intent.FLAG_ACTIVITY_NEW_TASK),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )
        val isPaused = paused.get()
        val toggle = PendingIntent.getService(
            this, 202, Intent(this, ListenService::class.java).setAction(if (isPaused) ACTION_RESUME else ACTION_PAUSE),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )
        val stop = PendingIntent.getService(
            this, 203, Intent(this, ListenService::class.java).setAction(ACTION_STOP),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )
        val title = getString(if (isPaused) R.string.listen_paused else R.string.listen_on)
        val builder = NotificationCompat.Builder(this, CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_machine_monochrome)
            .setContentTitle(title)
            .setContentText(
                getString(
                    when {
                        isPaused -> R.string.listen_note
                        away == ListenAway.Why.OFF_WRIST -> R.string.listen_off_wrist
                        away == ListenAway.Why.BEDTIME -> R.string.listen_bedtime
                        else -> R.string.listen_note
                    },
                ),
            )
            .setOngoing(true)
            .setOnlyAlertOnce(true)
            .setCategory(NotificationCompat.CATEGORY_SERVICE)
            .setContentIntent(open)
            .addAction(if (isPaused) R.drawable.ic_record else R.drawable.ic_pause, getString(if (isPaused) R.string.record_resume else R.string.record_pause), toggle)
            .addAction(R.drawable.ic_stop, getString(R.string.listen_stop), stop)
        OngoingActivity.Builder(applicationContext, NOTIFICATION_ID, builder)
            .setStaticIcon(R.drawable.ic_machine_monochrome)
            .setTouchIntent(open)
            .setStatus(Status.Builder().addTemplate(title).build())
            .build()
            .apply(applicationContext)
        return builder.build()
    }

    override fun onDestroy() {
        running.set(false)
        signal()
        unwatch()
        uploader.shutdown()
        super.onDestroy()
    }

    companion object {
        const val ACTION_START = "computer.themachine.app.wear.ACTION_LISTEN_START"
        const val ACTION_PAUSE = "computer.themachine.app.wear.ACTION_LISTEN_PAUSE"
        const val ACTION_RESUME = "computer.themachine.app.wear.ACTION_LISTEN_RESUME"
        const val ACTION_STOP = "computer.themachine.app.wear.ACTION_LISTEN_STOP"
        private const val CHANNEL_ID = "wear_listen_all_day"
        private const val NOTIFICATION_ID = 7402
        private const val READ_FRAMES = ListenDuty.SAMPLE_MS / ListenGate.FRAME_MS // half a second
        private const val WARMUP_FRAMES = ListenDuty.WARMUP_MS / ListenGate.FRAME_MS
        private const val ACTION_SAMPLE = "computer.themachine.app.wear.ACTION_LISTEN_SAMPLE"
        private const val SAMPLE_WAKE_MS = 2_000L // a sample takes half a second; the lock lets go by itself after this
        // Wear OS's own settings for bedtime and theater mode (1 while on); a watch without them reads 0
        private const val BEDTIME_MODE = "bedtime_mode"
        private const val THEATER_MODE = "theater_mode_on"
        private val MODE_KEYS = listOf(BEDTIME_MODE, THEATER_MODE)
        private const val UPLOADER = "MachineListenSend"

        fun send(context: Context, action: String) {
            val intent = Intent(context, ListenService::class.java).setAction(action)
            if (action == ACTION_START) ContextCompat.startForegroundService(context, intent) else context.startService(intent)
        }
    }
}
