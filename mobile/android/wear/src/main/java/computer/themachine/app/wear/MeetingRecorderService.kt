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
import android.os.PowerManager
import android.os.SystemClock
import androidx.core.app.NotificationCompat
import androidx.core.content.ContextCompat
import androidx.wear.ongoing.OngoingActivity
import androidx.wear.ongoing.Status
import java.io.ByteArrayOutputStream
import java.time.Instant
import java.util.UUID
import java.util.concurrent.ConcurrentHashMap
import java.util.concurrent.Executors
import java.util.concurrent.atomic.AtomicBoolean

/**
 * Foreground microphone service for watch meeting notes:
 * - Starts ONLY on explicit user press ([ACTION_START]) after seeing the consent line on RecordScreen.
 * - Shows a visible ongoing notification and Wear OS OngoingActivity with a live stopwatch and Stop action.
 * - Captures 16 kHz mono 16-bit PCM into 30-second chunks (AAC for a phone that decodes it, else WAV) stored privately
 *   under noBackupFilesDir.
 * - Enforces a hard 2-hour cap ([WatchProtocol.MAX_RECORDING_MS]) on the time recorded.
 * - Pause stops the microphone and the timer; Resume goes on in the same recording, clips in order.
 * - Streams each completed chunk to the phone via ChannelClient; each chunk is deleted on the watch as soon as the
 *   Machine confirms receipt via phone ack.
 * - Keeps how far it got with each chunk (WatchStore.saveMeetingProgress), so a recording cut off by an empty battery, a
 *   restart or an update is finished with what it has (WatchStore.finishLeftRecordings).
 */
class MeetingRecorderService : Service() {
    private val recording = AtomicBoolean(false)
    private val uploader = Executors.newSingleThreadExecutor()
    private var captureThread: Thread? = null
    private var wakeLock: PowerManager.WakeLock? = null

    override fun onBind(intent: Intent?): IBinder? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        WatchStore.init(applicationContext)
        when (intent?.action) {
            ACTION_START -> startRecording()
            ACTION_STOP -> stopRecording()
            ACTION_PAUSE -> setPaused(true)
            ACTION_RESUME -> setPaused(false)
        }
        return START_NOT_STICKY
    }

    private fun startRecording() {
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) {
            WatchStore.recordingTracker.onError(getString(R.string.record_mic_required))
            WatchStore.publishRecordingState()
            stopSelf()
            return
        }
        if (!recording.compareAndSet(false, true)) return

        val sessionId = "wear_${UUID.randomUUID().toString().replace("-", "").take(16)}"
        val startedElapsed = SystemClock.elapsedRealtime()
        val startedIso = Instant.now().toString()
        if (!WatchStore.recordingTracker.start(sessionId, startedElapsed, startedIso)) {
            recording.set(false)
            return
        }
        activeSessions += sessionId
        WatchStore.bindRecording(applicationContext, sessionId) // only ever sent to the Machine the phone is on now
        WatchStore.publishRecordingState()

        val notification = buildOngoingNotification()
        startForeground(NOTIFICATION_ID, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_MICROPHONE)
        acquireWakeLock()

        captureThread = Thread({ captureLoop(sessionId, startedIso) }, "MachineMeetRec").apply {
            start()
        }
    }

    private val wantPaused = AtomicBoolean(false)
    @Volatile private var pausedAtMs = 0L

    private fun stopRecording() {
        recording.set(false)
    }

    /**
     * Pause stops the microphone and the timer; Resume goes on in the same recording. The capture thread applies it
     * (captureLoop): it shows Paused only once the mic is off, and Recording only once the mic is back on.
     */
    private fun setPaused(paused: Boolean) {
        if (recording.get()) wantPaused.set(paused)
    }

    private fun showState() {
        WatchStore.publishRecordingState()
        getSystemService(NotificationManager::class.java)?.notify(NOTIFICATION_ID, buildOngoingNotification())
    }

    private fun captureLoop(sessionId: String, startedIso: String) {
        val minBuf = AudioRecord.getMinBufferSize(
            WatchProtocol.SAMPLE_RATE_HZ,
            AudioFormat.CHANNEL_IN_MONO,
            AudioFormat.ENCODING_PCM_16BIT,
        ).coerceAtLeast(4096)

        val audioRecord = try {
            AudioRecord(
                MediaRecorder.AudioSource.MIC,
                WatchProtocol.SAMPLE_RATE_HZ,
                AudioFormat.CHANNEL_IN_MONO,
                AudioFormat.ENCODING_PCM_16BIT,
                minBuf * 2,
            )
        } catch (e: SecurityException) {
            recording.set(false)
            activeSessions -= sessionId
            WatchStore.recordingTracker.onError(getString(R.string.record_mic_required))
            WatchStore.publishRecordingState()
            cleanupForeground()
            return
        }

        if (audioRecord.state != AudioRecord.STATE_INITIALIZED) {
            audioRecord.release()
            recording.set(false)
            activeSessions -= sessionId
            WatchStore.recordingTracker.onError(getString(R.string.record_mic_required))
            WatchStore.publishRecordingState()
            cleanupForeground()
            return
        }

        val pcmBuffer = ByteArrayOutputStream(WatchProtocol.CHUNK_PCM_BYTES)
        val readBuf = ByteArray(4096)
        var seq = 0

        try {
            audioRecord.startRecording()
            wantPaused.set(false)
            while (recording.get()) {
                val tracker = WatchStore.recordingTracker
                if (tracker.shouldAutoStop(SystemClock.elapsedRealtime()) || seq >= WatchProtocol.MAX_CHUNKS) {
                    recording.set(false)
                    break
                }
                if (wantPaused.get() && !tracker.paused) { // the mic goes off first, then it shows Paused
                    runCatching { audioRecord.stop() }
                    pausedAtMs = System.currentTimeMillis()
                    tracker.setPaused(true, SystemClock.elapsedRealtime())
                    showState()
                } else if (!wantPaused.get() && tracker.paused) { // Recording shows only once the mic is back on
                    runCatching { audioRecord.startRecording() }
                    if (audioRecord.recordingState == AudioRecord.RECORDSTATE_RECORDING) {
                        tracker.setPaused(false, SystemClock.elapsedRealtime())
                    } else {
                        wantPaused.set(true)
                        tracker.onResumeFailed()
                    }
                    showState()
                }
                if (tracker.paused) {
                    Thread.sleep(300)
                    continue
                }
                val read = audioRecord.read(readBuf, 0, readBuf.size)
                if (wantPaused.get()) continue // a read the Pause press cut into is not kept: paused means no audio
                if (read > 0) {
                    pcmBuffer.write(readBuf, 0, read)
                    if (pcmBuffer.size() >= WatchProtocol.CHUNK_PCM_BYTES) {
                        val pcm = pcmBuffer.toByteArray()
                        pcmBuffer.reset()
                        flushChunk(sessionId, seq, pcm, startedIso)
                        seq++
                    }
                }
            }
            if (pcmBuffer.size() > 0 && seq < WatchProtocol.MAX_CHUNKS) {
                flushChunk(sessionId, seq, pcmBuffer.toByteArray(), startedIso)
                seq++
            }
        } finally {
            runCatching { audioRecord.stop() }
            runCatching { audioRecord.release() }
            recording.set(false)
        }

        // Stopped while paused: the recording ended when the mic went off, so it matches the meeting it was in
        val endedIso = (if (WatchStore.recordingTracker.paused) Instant.ofEpochMilli(pausedAtMs) else Instant.now()).toString()
        val totalChunks = seq
        val connected = WatchStore.phoneConnected.value
        WatchStore.recordingTracker.onStopping(sessionId, totalChunks, waitingForPhone = !connected)
        WatchStore.publishRecordingState()

        val app = applicationContext
        uploader.execute {
            val sent = PhoneBridge.sendMeetingFinish(app, sessionId, startedIso, endedIso, totalChunks)
            activeSessions -= sessionId // its finish is kept now
            if (!sent) {
                WatchStore.setPhoneConnected(false)
                WatchStore.recordingTracker.onStopping(sessionId, totalChunks, waitingForPhone = true)
                WatchStore.publishRecordingState()
            }
        }
        cleanupForeground()
    }

    /** Encoded (AAC for a phone that decodes it, else WAV) and saved off the microphone's thread, then sent. */
    private fun flushChunk(sessionId: String, seq: Int, pcm: ByteArray, startedIso: String) {
        val app = applicationContext
        val endedIso = Instant.now().toString()
        uploader.execute {
            val chunk = WatchAudio.chunk(pcm, aac = PhoneBridge.phoneDecodesAac(app))
            WatchStore.saveAudioChunk(app, sessionId, seq, chunk.bytes, chunk.ext)
            WatchStore.saveMeetingProgress(app, sessionId, startedIso, endedIso, seq + 1)
            if (!PhoneBridge.streamAudioChunk(app, sessionId, seq)) {
                WatchStore.setPhoneConnected(false)
            }
        }
    }

    private fun buildOngoingNotification(): Notification {
        val manager = getSystemService(NotificationManager::class.java)
        if (manager != null && manager.getNotificationChannel(CHANNEL_ID) == null) {
            val channel = NotificationChannel(
                CHANNEL_ID,
                getString(R.string.record_channel),
                NotificationManager.IMPORTANCE_LOW,
            )
            manager.createNotificationChannel(channel)
        }

        val openIntent = Intent(this, MainActivity::class.java).apply {
            action = MainActivity.ACTION_RECORD
            addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP or Intent.FLAG_ACTIVITY_NEW_TASK)
        }
        val openPending = PendingIntent.getActivity(
            this,
            101,
            openIntent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )

        val stopIntent = Intent(this, MeetingRecorderService::class.java).setAction(ACTION_STOP)
        val stopPending = PendingIntent.getService(
            this,
            102,
            stopIntent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )

        val recording = WatchStore.recordingTracker.state as? RecordingUiState.Recording
        val paused = recording?.paused == true
        val toggle = Intent(this, MeetingRecorderService::class.java).setAction(if (paused) ACTION_RESUME else ACTION_PAUSE)
        val togglePending = PendingIntent.getService(this, 103, toggle, PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)

        val builder = NotificationCompat.Builder(this, CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_machine_monochrome)
            .setContentTitle(getString(if (paused) R.string.record_paused else R.string.record_notification_title))
            .setContentText(getString(R.string.record_max_label))
            .setOngoing(true)
            .setOnlyAlertOnce(true)
            .setCategory(NotificationCompat.CATEGORY_SERVICE)
            .setContentIntent(openPending)
            .addAction(if (paused) R.drawable.ic_record else R.drawable.ic_pause, getString(if (paused) R.string.record_resume else R.string.record_pause), togglePending)
            .addAction(R.drawable.ic_stop, getString(R.string.record_stop), stopPending)

        // The watch face's stopwatch counts the time recorded, so it starts that long ago and stops while paused
        val now = SystemClock.elapsedRealtime()
        val status = if (paused) {
            Status.Builder().addTemplate(getString(R.string.record_paused)).build()
        } else {
            Status.Builder()
                .addTemplate(getString(R.string.record_ongoing_template))
                .addPart("time", Status.StopwatchPart(now - (recording?.recordedMs(now) ?: 0L)))
                .build()
        }

        val ongoing = OngoingActivity.Builder(applicationContext, NOTIFICATION_ID, builder)
            .setStaticIcon(R.drawable.ic_machine_monochrome)
            .setTouchIntent(openPending)
            .setStatus(status)
            .build()
        ongoing.apply(applicationContext)

        return builder.build()
    }

    private fun acquireWakeLock() {
        val pm = getSystemService(PowerManager::class.java) ?: return
        wakeLock = pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "themachine:wear-meeting-rec").apply {
            setReferenceCounted(false)
            acquire(WatchProtocol.MAX_RECORDING_MS * 2) // a paused recording runs longer than it records; Stop releases it
        }
    }

    private fun cleanupForeground() {
        wakeLock?.let { if (it.isHeld) runCatching { it.release() } }
        wakeLock = null
        stopForeground(STOP_FOREGROUND_REMOVE)
        stopSelf()
    }

    override fun onDestroy() {
        recording.set(false)
        wakeLock?.let { if (it.isHeld) runCatching { it.release() } }
        uploader.shutdown()
        super.onDestroy()
    }

    companion object {
        const val ACTION_START = "computer.themachine.app.wear.ACTION_RECORD_START"
        const val ACTION_STOP = "computer.themachine.app.wear.ACTION_RECORD_STOP"
        const val ACTION_PAUSE = "computer.themachine.app.wear.ACTION_RECORD_PAUSE"
        const val ACTION_RESUME = "computer.themachine.app.wear.ACTION_RECORD_RESUME"
        private const val CHANNEL_ID = "wear_meeting_recording"
        private const val NOTIFICATION_ID = 7401

        /** The recordings this process makes or still saves: never ones to finish as left behind. */
        val activeSessions: MutableSet<String> = ConcurrentHashMap.newKeySet()

        fun start(context: Context) {
            val intent = Intent(context, MeetingRecorderService::class.java).setAction(ACTION_START)
            ContextCompat.startForegroundService(context, intent)
        }

        fun stop(context: Context) {
            val intent = Intent(context, MeetingRecorderService::class.java).setAction(ACTION_STOP)
            context.startService(intent)
        }

        fun pause(context: Context, paused: Boolean) {
            val intent = Intent(context, MeetingRecorderService::class.java).setAction(if (paused) ACTION_PAUSE else ACTION_RESUME)
            context.startService(intent)
        }
    }
}
