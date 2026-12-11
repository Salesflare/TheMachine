package computer.themachine.app

import android.content.Context
import androidx.core.content.ContextCompat
import java.util.concurrent.Executors

/**
 * Where a meeting recording on the phone stands, for its screen (RecordActivity) and notification
 * (PhoneRecorderService), and the one worker that sends its clips. The clips go the watch's way (WearBridgeLogic,
 * WearAudioStore, the phone's sign-in): each is deleted once the Machine confirms it, a recording waiting for a
 * connection is never deleted by time, and it only ever goes to the Machine the phone was on when it was made.
 */
object PhoneRecorder {
    enum class Status { IDLE, RECORDING, SAVING }

    /** What the last recording came to, for the screen: notes saved (for a meeting), no speech, or waiting to send. */
    data class Result(val sessionId: String, val saved: Boolean, val title: String = "", val empty: Boolean = false)

    @Volatile var status = Status.IDLE
    @Volatile var sessionId: String? = null
    @Volatile var recordedMs = 0L
    @Volatile var paused = false
    @Volatile var pausedForCall = false
    @Volatile var result: Result? = null

    private val worker = Executors.newSingleThreadExecutor()

    private fun store(context: Context) = WearAudioStore(context.applicationContext)

    private fun logic(context: Context): WearBridgeLogic = WearSync.logic(context).also { logic ->
        if (logic.meetingDone == null) {
            logic.meetingDone = { sid, body ->
                if (PhoneRecording.isPhone(sid)) {
                    result = Result(sid, saved = true, title = PushText.clip(body["title"] as? String ?: "", 80).takeIf { body["matched"] == true }.orEmpty(),
                        empty = body["empty"] == true)
                }
            }
        }
    }

    /** Send what this recording has so far (each clip as it is kept), and finish it once it has stopped. */
    fun send(context: Context, sessionId: String) {
        val app = context.applicationContext
        worker.execute {
            val sent = logic(app).flushSession(null, sessionId)
            if (!sent) {
                WearSync.scheduleAudioFlush(app)
                if (store(app).readPendingFinish(sessionId) != null) result = Result(sessionId, saved = false)
            }
            if (status == Status.SAVING && this.sessionId == sessionId) status = Status.IDLE
        }
    }

    /**
     * Finish the phone's recordings left behind (the app was closed while one recorded) with the clips they kept, then
     * send every phone recording still waiting. On opening the app or its recording screen, and in the retry job.
     */
    fun finishLeft(context: Context) {
        val app = context.applicationContext
        worker.execute {
            val audio = store(app)
            val left = PhoneRecording.toFinish(audio.allSessions(), if (status == Status.IDLE) null else sessionId, audio::readProgress) {
                audio.readPendingFinish(it) != null
            }
            for ((sid, progress) in left) {
                if (progress.chunks == 0) audio.clearSession(sid) else audio.savePendingFinish(sid, progress.startedAt, progress.endedAt, progress.chunks)
            }
            var allSent = true
            for (sid in audio.allSessions()) {
                if (PhoneRecording.isPhone(sid) && audio.readPendingFinish(sid) != null && !logic(app).flushSession(null, sid)) allSent = false
            }
            if (!allSent) WearSync.scheduleAudioFlush(app)
        }
    }

    /** The phone's recordings waiting to send (not the one recording now): session id and when it started. */
    fun waiting(context: Context): List<Pair<String, String>> {
        val audio = store(context)
        return audio.allSessions().filter { PhoneRecording.isPhone(it) && !(status != Status.IDLE && it == sessionId) }
            .mapNotNull { sid -> (audio.readPendingFinish(sid)?.startedAt ?: audio.readProgress(sid)?.startedAt)?.let { sid to it } }
    }

    fun discard(context: Context, sessionId: String, done: (Boolean) -> Unit) {
        val app = context.applicationContext
        worker.execute {
            val discarded = runCatching { store(app).discardPhoneSession(sessionId) }.getOrDefault(false)
            if (discarded && result?.let { it.sessionId == sessionId && !it.saved } == true) result = null
            ContextCompat.getMainExecutor(app).execute { done(discarded) }
        }
    }
}
