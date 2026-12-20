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
import android.media.AudioFormat
import android.media.AudioRecord
import android.media.MediaRecorder
import android.os.IBinder
import androidx.core.app.NotificationCompat
import androidx.core.content.ContextCompat
import androidx.wear.ongoing.OngoingActivity
import androidx.wear.ongoing.Status
import java.io.ByteArrayOutputStream
import java.time.Instant
import java.util.UUID
import java.util.concurrent.Executors
import java.util.concurrent.atomic.AtomicBoolean

/**
 * Listen all day, an owner-only experiment (`wear_listen_all_day` on the Machine; the watch offers it only then):
 * - Starts only on the owner's press, and shows it all the while: an ongoing notification and the watch face's
 *   ongoing icon say Listening, with Pause one tap away (and on Home).
 * - Keeps only voice (ListenGate): each piece of talk goes to the Machine as its own recording, through the meeting
 *   notes path (30-second WAV chunks over the phone, each deleted on the watch once the Machine has it), and the
 *   Machine writes notes and to-dos from it as from a meeting. Quiet and pieces with too little voice never leave.
 * - Pause turns the microphone off, and the piece going on goes as it is; Stop does the same and ends it.
 * - The owner's choice is kept (ListenResume): after an app update, a restart of the watch or the system ending the
 *   service, listening comes back where Android allows it, else one tap on "Listening stopped" brings it back. Never
 *   after Pause or Stop.
 * - No wake lock of its own: the open microphone keeps the capture going, and the gate is a few sums per 20 ms.
 */
class ListenService : Service() {
    private val running = AtomicBoolean(false)
    private val paused = AtomicBoolean(false)
    private val uploader = Executors.newSingleThreadExecutor()
    private var thread: Thread? = null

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
        if (!restarted) ListenBattery.started(this)
        WatchStore.setListenState(ListenState.LISTENING)
        thread = Thread({ loop() }, "MachineListen").apply { start() }
    }

    private fun setPaused(value: Boolean) {
        if (!running.get()) return
        ListenResume.setChoice(this, if (value) ListenResume.Choice.PAUSED else ListenResume.Choice.ON)
        paused.set(value)
        WatchStore.setListenState(if (value) ListenState.PAUSED else ListenState.LISTENING)
        getSystemService(NotificationManager::class.java)?.notify(NOTIFICATION_ID, notification())
    }

    private fun loop() {
        val gate = ListenGate()
        var piece: Piece? = null
        var record: AudioRecord? = null
        val frame = ByteArray(ListenGate.FRAME_BYTES)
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
                if (paused.get()) {
                    if (record != null) { // the mic goes off at once; what was said so far goes as it is
                        release(record)
                        record = null
                        handle(gate.flush())
                    }
                    Thread.sleep(500)
                    continue
                }
                if (record == null) {
                    record = open() ?: break
                }
                var read = 0
                while (read < frame.size && running.get() && !paused.get()) {
                    val n = record.read(frame, read, frame.size - read)
                    if (n <= 0) break
                    read += n
                }
                if (read == frame.size) handle(gate.feed(frame.copyOf()))
            }
        } catch (_: InterruptedException) {
        } finally {
            record?.let(::release)
            handle(gate.flush())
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
                maxOf(min, ListenGate.FRAME_BYTES * 25), // half a second: fewer wake-ups to read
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

    /** One piece of talk: its own recording, sent in 30-second chunks as it goes, finished when the talk ends. */
    private inner class Piece(val sessionId: String, val startedIso: String) {
        private val pcm = ByteArrayOutputStream(WatchProtocol.CHUNK_PCM_BYTES)
        private var seq = 0

        fun add(frame: ByteArray) {
            pcm.write(frame)
            if (pcm.size() >= WatchProtocol.CHUNK_PCM_BYTES) flush()
        }

        private fun flush() {
            if (pcm.size() == 0 || seq >= WatchProtocol.MAX_CHUNKS) return
            val app = applicationContext
            val n = seq++
            WatchStore.saveAudioChunk(app, sessionId, n, WatchProtocol.wrapWav(pcm.toByteArray()))
            pcm.reset()
            uploader.execute { if (!PhoneBridge.streamAudioChunk(app, sessionId, n)) WatchStore.setPhoneConnected(false) }
        }

        fun end(keep: Boolean) {
            val app = applicationContext
            if (!keep) {
                pcm.reset()
                uploader.execute { PhoneBridge.discardRecording(app, sessionId) }
                return
            }
            flush()
            val ended = Instant.now().toString()
            val chunks = seq
            uploader.execute { PhoneBridge.sendMeetingFinish(app, sessionId, startedIso, ended, chunks) }
        }
    }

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
            .setContentText(getString(R.string.listen_note))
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

        fun send(context: Context, action: String) {
            val intent = Intent(context, ListenService::class.java).setAction(action)
            if (action == ACTION_START) ContextCompat.startForegroundService(context, intent) else context.startService(intent)
        }
    }
}
