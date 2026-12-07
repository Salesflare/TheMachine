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
import java.util.concurrent.Executors
import java.util.concurrent.atomic.AtomicBoolean

/**
 * Foreground microphone service for watch meeting notes:
 * - Starts ONLY on explicit user press ([ACTION_START]) after seeing the consent line on RecordScreen.
 * - Shows a visible ongoing notification and Wear OS OngoingActivity with a live stopwatch and Stop action.
 * - Captures 16 kHz mono 16-bit PCM into 30-second WAV chunks stored privately under noBackupFilesDir.
 * - Enforces a hard 2-hour cap ([WatchProtocol.MAX_RECORDING_MS]).
 * - Streams each completed chunk to the phone via ChannelClient; each chunk is deleted on the watch as soon as the
 *   Machine confirms receipt via phone ack.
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
        WatchStore.bindRecording(applicationContext, sessionId) // only ever sent to the Machine the phone is on now
        WatchStore.publishRecordingState()

        val notification = buildOngoingNotification(startedElapsed)
        startForeground(NOTIFICATION_ID, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_MICROPHONE)
        acquireWakeLock()

        captureThread = Thread({ captureLoop(sessionId, startedElapsed, startedIso) }, "MachineMeetRec").apply {
            start()
        }
    }

    private fun stopRecording() {
        recording.set(false)
    }

    private fun captureLoop(sessionId: String, startedElapsed: Long, startedIso: String) {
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
            WatchStore.recordingTracker.onError(getString(R.string.record_mic_required))
            WatchStore.publishRecordingState()
            cleanupForeground()
            return
        }

        if (audioRecord.state != AudioRecord.STATE_INITIALIZED) {
            audioRecord.release()
            recording.set(false)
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
            while (recording.get()) {
                val elapsed = SystemClock.elapsedRealtime() - startedElapsed
                if (elapsed >= WatchProtocol.MAX_RECORDING_MS || seq >= WatchProtocol.MAX_CHUNKS) {
                    recording.set(false)
                    break
                }
                val read = audioRecord.read(readBuf, 0, readBuf.size)
                if (read > 0) {
                    pcmBuffer.write(readBuf, 0, read)
                    if (pcmBuffer.size() >= WatchProtocol.CHUNK_PCM_BYTES) {
                        val pcm = pcmBuffer.toByteArray()
                        pcmBuffer.reset()
                        flushChunk(sessionId, seq, pcm)
                        seq++
                    }
                }
            }
            if (pcmBuffer.size() > 0 && seq < WatchProtocol.MAX_CHUNKS) {
                flushChunk(sessionId, seq, pcmBuffer.toByteArray())
                seq++
            }
        } finally {
            runCatching { audioRecord.stop() }
            runCatching { audioRecord.release() }
            recording.set(false)
        }

        val endedIso = Instant.now().toString()
        val totalChunks = seq
        val connected = WatchStore.phoneConnected.value
        WatchStore.recordingTracker.onStopping(sessionId, totalChunks, waitingForPhone = !connected)
        WatchStore.publishRecordingState()

        val app = applicationContext
        uploader.execute {
            val sent = PhoneBridge.sendMeetingFinish(app, sessionId, startedIso, endedIso, totalChunks)
            if (!sent) {
                WatchStore.setPhoneConnected(false)
                WatchStore.recordingTracker.onStopping(sessionId, totalChunks, waitingForPhone = true)
                WatchStore.publishRecordingState()
            }
        }
        cleanupForeground()
    }

    private fun flushChunk(sessionId: String, seq: Int, pcm: ByteArray) {
        val app = applicationContext
        val wav = WatchProtocol.wrapWav(pcm)
        WatchStore.saveAudioChunk(app, sessionId, seq, wav)
        uploader.execute {
            if (!PhoneBridge.streamAudioChunk(app, sessionId, seq)) {
                WatchStore.setPhoneConnected(false)
            }
        }
    }

    private fun buildOngoingNotification(startedElapsed: Long): Notification {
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

        val builder = NotificationCompat.Builder(this, CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_machine_monochrome)
            .setContentTitle(getString(R.string.record_notification_title))
            .setContentText(getString(R.string.record_max_label))
            .setOngoing(true)
            .setOnlyAlertOnce(true)
            .setCategory(NotificationCompat.CATEGORY_SERVICE)
            .setContentIntent(openPending)
            .addAction(R.drawable.ic_stop, getString(R.string.record_stop), stopPending)

        val status = Status.Builder()
            .addTemplate(getString(R.string.record_ongoing_template))
            .addPart("time", Status.StopwatchPart(startedElapsed))
            .build()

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
            acquire(WatchProtocol.MAX_RECORDING_MS + 5 * 60_000L)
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
        private const val CHANNEL_ID = "wear_meeting_recording"
        private const val NOTIFICATION_ID = 7401

        fun start(context: Context) {
            val intent = Intent(context, MeetingRecorderService::class.java).setAction(ACTION_START)
            ContextCompat.startForegroundService(context, intent)
        }

        fun stop(context: Context) {
            val intent = Intent(context, MeetingRecorderService::class.java).setAction(ACTION_STOP)
            context.startService(intent)
        }
    }
}
