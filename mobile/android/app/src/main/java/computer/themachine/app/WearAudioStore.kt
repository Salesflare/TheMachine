package computer.themachine.app

import android.content.Context
import java.io.File
import java.nio.charset.StandardCharsets
import org.json.JSONArray
import org.json.JSONObject

/**
 * Private, non-backed-up staging area on the phone for watch meeting audio chunks waiting for Machine confirmation
 * (noBackupFilesDir/wear-audio/<sessionId>/). Each .wav file is deleted immediately once the Machine confirms receipt;
 * the whole session folder is deleted once wear_meeting_finish succeeds, when the owner discards it on the watch, on
 * sign-out, or once the phone is signed in to another Machine than the one in its "pairing" file. Never by age.
 */
internal class WearAudioStore(context: Context) : WearBridgeLogic.AudioStore {
    private val root = File(context.applicationContext.noBackupFilesDir, "wear-audio")

    private fun sessionDir(sessionId: String): File {
        require(WearBridgeLogic.SESSION_ID.matches(sessionId))
        return File(root, sessionId)
    }

    private fun chunkFile(sessionId: String, seq: Int): File = File(sessionDir(sessionId), "$seq.wav")

    private fun segmentsFile(sessionId: String): File = File(sessionDir(sessionId), "segments.json")

    private fun finishFile(sessionId: String): File = File(sessionDir(sessionId), "finish.json")

    private fun progressFile(sessionId: String): File = File(sessionDir(sessionId), "phone.json")

    @Synchronized
    override fun saveChunk(sessionId: String, seq: Int, bytes: ByteArray) {
        val dir = sessionDir(sessionId)
        dir.mkdirs()
        val tmp = File(dir, "$seq.wav.tmp")
        tmp.writeBytes(bytes)
        tmp.renameTo(chunkFile(sessionId, seq))
    }

    @Synchronized
    override fun readChunk(sessionId: String, seq: Int): ByteArray? {
        val f = chunkFile(sessionId, seq)
        return if (f.isFile) runCatching { f.readBytes() }.getOrNull() else null
    }

    @Synchronized
    override fun deleteChunk(sessionId: String, seq: Int) {
        chunkFile(sessionId, seq).delete()
    }

    @Synchronized
    override fun saveSegment(sessionId: String, seq: Int, text: String, seconds: Double) {
        val dir = sessionDir(sessionId)
        dir.mkdirs()
        val existing = readSegments(sessionId).associateBy { it.seq }.toMutableMap()
        existing[seq] = WearBridgeLogic.Segment(seq, text, seconds)
        val arr = JSONArray()
        for (k in existing.keys.sorted()) {
            val s = existing.getValue(k)
            arr.put(JSONObject().put("seq", s.seq).put("text", s.text).put("seconds", s.seconds))
        }
        val tmp = File(dir, "segments.json.tmp")
        tmp.writeText(arr.toString(), StandardCharsets.UTF_8)
        tmp.renameTo(segmentsFile(sessionId))
    }

    @Synchronized
    override fun readSegments(sessionId: String): List<WearBridgeLogic.Segment> {
        val f = segmentsFile(sessionId)
        if (!f.isFile) return emptyList()
        return runCatching {
            val arr = JSONArray(f.readText(StandardCharsets.UTF_8))
            (0 until arr.length()).mapNotNull { i ->
                val o = arr.optJSONObject(i) ?: return@mapNotNull null
                WearBridgeLogic.Segment(o.optInt("seq", -1), o.optString("text", ""), o.optDouble("seconds", 0.0))
            }.filter { it.seq >= 0 }.sortedBy { it.seq }
        }.getOrDefault(emptyList())
    }

    @Synchronized
    override fun pendingChunks(sessionId: String): List<Int> {
        val dir = sessionDir(sessionId)
        if (!dir.isDirectory) return emptyList()
        return dir.listFiles()
            ?.mapNotNull { f ->
                if (!f.isFile || !f.name.endsWith(".wav")) null
                else f.name.removeSuffix(".wav").toIntOrNull()
            }
            ?.sorted()
            ?: emptyList()
    }

    @Synchronized
    override fun savePendingFinish(sessionId: String, startedAt: String, endedAt: String, totalChunks: Int) {
        val dir = sessionDir(sessionId)
        dir.mkdirs()
        val obj = JSONObject()
            .put("started_at", startedAt)
            .put("ended_at", endedAt)
            .put("chunks", totalChunks)
        val tmp = File(dir, "finish.json.tmp")
        tmp.writeText(obj.toString(), StandardCharsets.UTF_8)
        tmp.renameTo(finishFile(sessionId))
    }

    @Synchronized
    override fun readPendingFinish(sessionId: String): WearBridgeLogic.PendingFinish? {
        val f = finishFile(sessionId)
        if (!f.isFile) return null
        return runCatching {
            val o = JSONObject(f.readText(StandardCharsets.UTF_8))
            WearBridgeLogic.PendingFinish(
                sessionId = sessionId,
                startedAt = o.optString("started_at", ""),
                endedAt = o.optString("ended_at", ""),
                totalChunks = o.optInt("chunks", 0),
            )
        }.getOrNull()
    }

    /**
     * A phone recording's start, the end of its last kept clip and how many clips it has (phone.json), written with
     * each clip, so a recording the app was closed during still finishes with what it kept (PhoneRecorder.finishLeft).
     */
    @Synchronized
    fun saveProgress(sessionId: String, progress: PhoneRecording.Progress) {
        val dir = sessionDir(sessionId)
        dir.mkdirs()
        val obj = JSONObject().put("started_at", progress.startedAt).put("ended_at", progress.endedAt).put("chunks", progress.chunks)
        val tmp = File(dir, "phone.json.tmp")
        tmp.writeText(obj.toString(), StandardCharsets.UTF_8)
        tmp.renameTo(progressFile(sessionId))
    }

    /** The meeting a phone recording was offered for (RecordOffer), sent with its finish. */
    @Synchronized
    fun saveEvent(sessionId: String, event: Long) {
        val dir = sessionDir(sessionId)
        dir.mkdirs()
        File(dir, "event").writeText(event.toString(), StandardCharsets.UTF_8)
    }

    @Synchronized
    override fun eventOf(sessionId: String): Long? =
        runCatching { File(sessionDir(sessionId), "event").readText(StandardCharsets.UTF_8).trim().toLong() }.getOrNull()

    @Synchronized
    fun readProgress(sessionId: String): PhoneRecording.Progress? {
        val f = progressFile(sessionId)
        if (!f.isFile) return null
        return runCatching {
            val o = JSONObject(f.readText(StandardCharsets.UTF_8))
            PhoneRecording.Progress(o.optString("started_at", ""), o.optString("ended_at", ""), o.optInt("chunks", 0))
        }.getOrNull()
    }

    @Synchronized
    override fun allSessions(): List<String> {
        if (!root.isDirectory) return emptyList()
        return root.listFiles()
            ?.filter { it.isDirectory && WearBridgeLogic.SESSION_ID.matches(it.name) }
            ?.map { it.name }
            ?.sorted()
            ?: emptyList()
    }

    @Synchronized
    override fun clearSession(sessionId: String) {
        sessionDir(sessionId).deleteRecursively()
    }

    /** Keep the waiting row's metadata until its files are gone so a failed discard can be retried. */
    @Synchronized
    fun discardPhoneSession(sessionId: String): Boolean {
        val dir = sessionDir(sessionId)
        val files = dir.listFiles() ?: return !dir.exists()
        val finish = finishFile(sessionId)
        val progress = progressFile(sessionId)
        for (file in files) {
            if (file != finish && file != progress && !file.deleteRecursively()) return false
        }
        return dir.deleteRecursively()
    }

    @Synchronized
    override fun bind(sessionId: String, pairing: String) {
        if (!WearBridgeLogic.PAIRING.matches(pairing)) return
        val dir = sessionDir(sessionId)
        dir.mkdirs()
        val f = File(dir, "pairing")
        if (!f.isFile) f.writeText(pairing, StandardCharsets.UTF_8)
    }

    @Synchronized
    override fun pairingOf(sessionId: String): String {
        val f = File(sessionDir(sessionId), "pairing")
        return if (f.isFile) runCatching { f.readText(StandardCharsets.UTF_8).trim() }.getOrDefault("") else ""
    }
}
