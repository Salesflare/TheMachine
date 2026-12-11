package computer.themachine.app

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
import android.media.AudioManager
import android.media.AudioRecord
import android.media.MediaRecorder
import android.os.Build
import android.os.IBinder
import android.os.PowerManager
import androidx.core.app.NotificationCompat
import androidx.core.content.ContextCompat
import java.io.ByteArrayOutputStream
import java.util.concurrent.atomic.AtomicBoolean

/**
 * Records a meeting on the phone, the way the watch does (wear MeetingRecorderService):
 * - Starts only from Start recording on its screen (RecordActivity), after the line to tell the people in the meeting.
 * - A foreground service of type microphone, with an ongoing notification (time recorded, the same line, Pause or
 *   Resume, and Stop), so it goes on with the screen off and the app in the background.
 * - 16 kHz mono clips of 30 seconds, kept privately (WearAudioStore, noBackupFilesDir) and sent at once; each is
 *   deleted once the Machine confirms it. Without a connection they wait and go later (PhoneRecorder, WearSyncJob).
 * - Pause stops the microphone and the time; Resume goes on in the same recording, clips in order. A call pauses it
 *   too, and it goes on when the call ends. At most 2 hours of audio.
 * - If the app is closed while recording, the clips kept so far are finished as the recording (PhoneRecorder.finishLeft).
 */
class PhoneRecorderService : Service() {
    private val running = AtomicBoolean(false)
    private var wakeLock: PowerManager.WakeLock? = null

    override fun onBind(intent: Intent?): IBinder? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        when (intent?.action) {
            ACTION_START -> start(intent.getLongExtra(RecordOffer.EXTRA_EVENT, 0L))
            ACTION_PAUSE -> setPaused(true)
            ACTION_RESUME -> setPaused(false)
            ACTION_STOP -> running.set(false)
        }
        if (!running.get() && PhoneRecorder.status != PhoneRecorder.Status.RECORDING) stopSelf()
        return START_NOT_STICKY
    }

    /** [event]: the calendar meeting the phone offered it for (RecordOffer), 0 for none. */
    private fun start(event: Long) {
        if (running.get()) return
        val machine = WearMachineClient(applicationContext)
        val pairing = machine.pairing()
        val allowed = ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED
        val sessionId = PhoneRecording.newSessionId()
        PhoneRecorder.recordedMs = 0L
        PhoneRecorder.paused = false
        PhoneRecorder.pausedForCall = false
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                startForeground(NOTIFICATION_ID, notification(), ServiceInfo.FOREGROUND_SERVICE_TYPE_MICROPHONE)
            } else {
                startForeground(NOTIFICATION_ID, notification())
            }
        } catch (_: RuntimeException) {
            PhoneRecorder.status = PhoneRecorder.Status.IDLE
            stopSelf()
            return
        }
        if (!allowed || pairing.isEmpty()) { // the screen checks both first; nothing records without them
            PhoneRecorder.status = PhoneRecorder.Status.IDLE
            stopForeground(STOP_FOREGROUND_REMOVE)
            stopSelf()
            return
        }
        val startedAt = PhoneRecording.iso(System.currentTimeMillis())
        PhoneRecorder.sessionId = sessionId // first: finishLeft leaves the one recording alone
        PhoneRecorder.result = null
        PhoneRecorder.status = PhoneRecorder.Status.RECORDING
        RecordTile.refresh(applicationContext)
        val store = WearAudioStore(applicationContext)
        store.bind(sessionId, pairing) // only ever sent to the Machine the phone is on now
        store.saveProgress(sessionId, PhoneRecording.Progress(startedAt, startedAt, 0))
        if (event > 0) store.saveEvent(sessionId, event)
        running.set(true)
        refresh()
        getSystemService(PowerManager::class.java)?.let { pm ->
            wakeLock = pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "themachine:phone-meeting-rec").apply {
                setReferenceCounted(false)
                acquire(PhoneRecording.MAX_RECORDING_MS * 2) // a paused recording still ends; Stop releases it
            }
        }
        Thread({ record(store, sessionId, startedAt) }, "MachineMeetRec").start()
    }

    private fun setPaused(paused: Boolean) {
        if (!running.get() || PhoneRecorder.paused == paused) return
        PhoneRecorder.paused = paused
        refresh()
    }

    private fun openMic(): AudioRecord? {
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) return null
        val min = AudioRecord.getMinBufferSize(PhoneRecording.SAMPLE_RATE_HZ, AudioFormat.CHANNEL_IN_MONO, AudioFormat.ENCODING_PCM_16BIT)
        return try {
            AudioRecord(MediaRecorder.AudioSource.MIC, PhoneRecording.SAMPLE_RATE_HZ, AudioFormat.CHANNEL_IN_MONO,
                AudioFormat.ENCODING_PCM_16BIT, min.coerceAtLeast(4096) * 2).takeIf { it.state == AudioRecord.STATE_INITIALIZED }
        } catch (_: RuntimeException) {
            null
        }
    }

    private fun record(store: WearAudioStore, sessionId: String, startedAt: String) {
        val audioManager = getSystemService(AudioManager::class.java)
        val pcm = ByteArrayOutputStream(PhoneRecording.CHUNK_PCM_BYTES)
        val buf = ByteArray(4096)
        var kept = 0L
        var seq = 0
        var mic = openMic()
        var listening = false
        fun keep() {
            store.saveChunk(sessionId, seq, PhoneRecording.wrapWav(pcm.toByteArray()))
            pcm.reset()
            seq++
            store.saveProgress(sessionId, PhoneRecording.Progress(startedAt, PhoneRecording.iso(System.currentTimeMillis()), seq))
            PhoneRecorder.send(applicationContext, sessionId)
        }
        try {
            while (running.get() && mic != null && kept < PhoneRecording.MAX_PCM_BYTES && seq < WearBridgeLogic.MAX_CHUNKS) {
                val call = PhoneRecording.inCall(audioManager?.mode ?: AudioManager.MODE_NORMAL)
                if (call != PhoneRecorder.pausedForCall) {
                    PhoneRecorder.pausedForCall = call
                    refresh()
                }
                if (PhoneRecorder.paused || call) { // the microphone is off while paused
                    if (listening) runCatching { mic.stop() }
                    listening = false
                    Thread.sleep(300)
                    continue
                }
                if (!listening) {
                    runCatching { mic.startRecording() }
                    listening = true
                }
                val read = mic.read(buf, 0, buf.size)
                if (read < 0) { // another app or the system took the microphone: open it again
                    runCatching { mic.release() }
                    Thread.sleep(500)
                    mic = openMic()
                    listening = false
                    continue
                }
                val take = minOf(read.toLong(), PhoneRecording.MAX_PCM_BYTES - kept).toInt()
                pcm.write(buf, 0, take)
                kept += take
                PhoneRecorder.recordedMs = PhoneRecording.recordedMs(kept)
                if (pcm.size() >= PhoneRecording.CHUNK_PCM_BYTES) keep()
            }
            if (pcm.size() > 0 && seq < WearBridgeLogic.MAX_CHUNKS) keep()
        } catch (_: InterruptedException) {
            // ends below with what it kept
        } finally {
            mic?.let { runCatching { it.stop() }; runCatching { it.release() } }
            running.set(false)
        }
        if (seq == 0) {
            store.clearSession(sessionId)
            PhoneRecorder.result = PhoneRecorder.Result(sessionId, saved = true, empty = true)
            PhoneRecorder.status = PhoneRecorder.Status.IDLE
        } else {
            store.savePendingFinish(sessionId, startedAt, PhoneRecording.iso(System.currentTimeMillis()), seq)
            PhoneRecorder.status = PhoneRecorder.Status.SAVING
            PhoneRecorder.send(applicationContext, sessionId)
        }
        wakeLock?.let { if (it.isHeld) runCatching { it.release() } }
        wakeLock = null
        RecordTile.refresh(applicationContext)
        stopForeground(STOP_FOREGROUND_REMOVE)
        stopSelf()
    }

    private fun refresh() {
        if (!running.get()) return
        getSystemService(NotificationManager::class.java)?.notify(NOTIFICATION_ID, notification())
    }

    private fun notification(): Notification {
        val manager = getSystemService(NotificationManager::class.java)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O && manager != null && manager.getNotificationChannel(CHANNEL) == null) {
            manager.createNotificationChannel(NotificationChannel(CHANNEL, getString(R.string.record_channel), NotificationManager.IMPORTANCE_LOW))
        }
        val paused = PhoneRecorder.paused || PhoneRecorder.pausedForCall
        val open = PendingIntent.getActivity(this, 0, Intent(this, RecordActivity::class.java),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        fun action(what: String, code: Int) = PendingIntent.getService(this, code, Intent(this, PhoneRecorderService::class.java).setAction(what),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        val builder = NotificationCompat.Builder(this, CHANNEL)
            .setSmallIcon(R.drawable.ic_stat_notify)
            .setColor(ContextCompat.getColor(this, R.color.colorPrimary))
            .setContentTitle(getString(when {
                PhoneRecorder.pausedForCall -> R.string.record_paused_call
                PhoneRecorder.paused -> R.string.record_paused
                else -> R.string.record_notification_title
            }))
            .setContentText(getString(R.string.record_consent))
            .setOngoing(true)
            .setSilent(true)
            .setOnlyAlertOnce(true)
            .setCategory(NotificationCompat.CATEGORY_SERVICE)
            .setForegroundServiceBehavior(NotificationCompat.FOREGROUND_SERVICE_IMMEDIATE)
            .setContentIntent(open)
            .setWhen(System.currentTimeMillis() - PhoneRecorder.recordedMs)
            .setUsesChronometer(!paused)
            .setShowWhen(true)
        if (PhoneRecorder.paused) {
            builder.addAction(R.drawable.ic_record_resume, getString(R.string.record_resume), action(ACTION_RESUME, 2))
        } else if (!PhoneRecorder.pausedForCall) {
            builder.addAction(R.drawable.ic_record_pause, getString(R.string.record_pause), action(ACTION_PAUSE, 1))
        }
        builder.addAction(R.drawable.ic_record_stop, getString(R.string.record_stop), action(ACTION_STOP, 3))
        return builder.build()
    }

    override fun onDestroy() {
        running.set(false)
        wakeLock?.let { if (it.isHeld) runCatching { it.release() } }
        super.onDestroy()
    }

    companion object {
        private const val ACTION_START = "computer.themachine.app.RECORD_START"
        private const val ACTION_PAUSE = "computer.themachine.app.RECORD_PAUSE"
        private const val ACTION_RESUME = "computer.themachine.app.RECORD_RESUME"
        private const val ACTION_STOP = "computer.themachine.app.RECORD_STOP"
        private const val CHANNEL = "phone_meeting_recording"
        private const val NOTIFICATION_ID = 7404

        fun start(context: Context, event: Long = 0L) {
            ContextCompat.startForegroundService(context, Intent(context, PhoneRecorderService::class.java).setAction(ACTION_START).putExtra(RecordOffer.EXTRA_EVENT, event))
        }

        fun pause(context: Context, paused: Boolean) = command(context, if (paused) ACTION_PAUSE else ACTION_RESUME)

        fun stop(context: Context) = command(context, ACTION_STOP)

        private fun command(context: Context, action: String) {
            runCatching { context.startService(Intent(context, PhoneRecorderService::class.java).setAction(action)) }
        }
    }
}
