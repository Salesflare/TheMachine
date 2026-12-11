package computer.themachine.app

import android.Manifest
import android.app.AlarmManager
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat
import androidx.work.Constraints
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.NetworkType
import androidx.work.PeriodicWorkRequest
import androidx.work.WorkManager
import androidx.work.Worker
import androidx.work.WorkerParameters
import java.util.concurrent.Executors
import java.util.concurrent.TimeUnit
import org.json.JSONArray
import org.json.JSONObject

/**
 * "Record <meeting>?" at the start of an in-person calendar meeting (the Machine's wear_meetings: someone else in it,
 * no video link, so never one whose notes come from Zoom, Meet or Teams). On unless the owner turns it off on the record
 * screen. The phone asks for the day's meetings when the app opens, on the Machine's pushes and hourly, keeps them with
 * the Machine they came from, and sets an alarm for the next start. The offer only opens the record screen with the
 * meeting named; Start recording there records, and the recording finishes with that meeting's id (event_id).
 */
object RecordOffer {
    private const val PREFS = "record_offer"
    private const val ON = "on"
    private const val MEETINGS = "meetings"
    private const val PAIRING = "pairing"
    private const val OFFERED = "offered"
    private const val ASKED = "asked"
    private const val SHOWN = "shown"
    private const val PERIODIC = "record-offer"
    private const val CHANNEL = "record_offer"
    private const val NOTIFICATION_ID = 7406
    private const val ASK_EVERY_MS = 5 * 60_000L // pushes come often: the meetings at most this often, except on open
    const val EXTRA_EVENT = "computer.themachine.app.RECORD_EVENT"
    const val EXTRA_TITLE = "computer.themachine.app.RECORD_TITLE"
    const val EXTRA_PAIRING = "computer.themachine.app.RECORD_PAIRING"
    const val EXTRA_END = "computer.themachine.app.RECORD_END"
    private val worker = Executors.newSingleThreadExecutor()

    private fun prefs(context: Context) = context.applicationContext.getSharedPreferences(PREFS, Context.MODE_PRIVATE)

    fun enabled(context: Context): Boolean = prefs(context).getBoolean(ON, true)

    fun setEnabled(context: Context, on: Boolean) {
        prefs(context).edit().putBoolean(ON, on).apply()
        if (on) refresh(context, force = true) else clear(context)
    }

    /** Ask the Machine for the day's in-person meetings and set the alarm for the next one. */
    fun refresh(context: Context, force: Boolean = false) {
        val app = context.applicationContext
        worker.execute { fetch(app, force) }
    }

    /** Whether the Machine answered: then the list, its titles (blank with notification text off) and the offer shown are current. */
    internal fun fetch(app: Context, force: Boolean): Boolean {
        val p = prefs(app)
        if (!enabled(app)) return false
        val now = System.currentTimeMillis()
        if (!force && now - p.getLong(ASKED, 0L) < ASK_EVERY_MS) return false
        val machine = WearMachineClient(app)
        if (!machine.signedIn()) return false
        val pairing = machine.pairing()
        val answer = machine.act("wear_meetings", emptyMap(), timeoutMs = 15_000, pinnedTo = pairing)
        if (answer.status != 200) return false // an older Machine doesn't have it, or none to reach now: as it was
        val list = JSONArray()
        for (m in answer.body?.get("meetings") as? List<*> ?: emptyList<Any?>()) {
            val row = m as? Map<*, *> ?: continue
            val event = (row["event"] as? Number)?.toLong() ?: continue
            val at = (row["at"] as? Number)?.toLong() ?: continue
            val end = (row["end"] as? Number)?.toLong() ?: continue
            list.put(JSONObject().put("event", event).put("at", at).put("end", end).put("title", PushText.clip(row["title"] as? String ?: "", 60)))
        }
        val offered = if (p.getString(PAIRING, "") == pairing) p.getString(OFFERED, "") else "" // another Machine's ids mean nothing here
        p.edit().putString(MEETINGS, list.toString()).putString(PAIRING, pairing).putString(OFFERED, offered).putLong(ASKED, now).apply()
        // The offer showing follows: its title as the Machine says it now, or gone with its meeting
        val shown = meetings(app).firstOrNull { it.event == p.getLong(SHOWN, 0L) }
        if (shown == null) NotificationManagerCompat.from(app).cancel(NOTIFICATION_ID)
        else if (showing(app)) show(app, shown, pairing)
        schedule(app)
        ensurePeriodic(app)
        return true
    }

    private fun showing(context: Context): Boolean =
        context.getSystemService(NotificationManager::class.java)?.activeNotifications?.any { it.id == NOTIFICATION_ID } == true

    private fun meetings(context: Context): List<PhoneRecording.Meeting> = runCatching {
        val list = JSONArray(prefs(context).getString(MEETINGS, "[]"))
        (0 until list.length()).map { i ->
            val o = list.getJSONObject(i)
            PhoneRecording.Meeting(o.getLong("event"), o.getLong("at"), o.getLong("end"), o.optString("title", ""))
        }
    }.getOrDefault(emptyList())

    private fun offered(context: Context): Set<Long> =
        prefs(context).getString(OFFERED, "").orEmpty().split(',').mapNotNull { it.toLongOrNull() }.toSet()

    private fun alarm(context: Context): PendingIntent = PendingIntent.getBroadcast(
        context, 0, Intent(context, RecordOfferAlarm::class.java), PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
    )

    /** The next start not offered yet: an inexact alarm (no exact-alarm permission), within a few minutes of it. */
    private fun schedule(context: Context) {
        val manager = context.getSystemService(AlarmManager::class.java) ?: return
        val next = PhoneRecording.nextOffer(meetings(context), offered(context), System.currentTimeMillis())
        if (next == null) manager.cancel(alarm(context))
        else runCatching { manager.setWindow(AlarmManager.RTC_WAKEUP, next, WINDOW_MS, alarm(context)) }
    }

    /**
     * The alarm: offer the meeting going on now, once, and set the next. It asks the Machine first, so the title is
     * shown only when notification text is on now; with no answer the offer has no title.
     */
    internal fun due(context: Context) {
        val app = context.applicationContext
        val p = prefs(app)
        val current = fetch(app, force = true)
        val due = PhoneRecording.dueNow(meetings(app), offered(app), System.currentTimeMillis())
        if (due.isNotEmpty()) {
            val kept = meetings(app).map { it.event }.toSet() // only ids still in the list: it stays small
            p.edit().putString(OFFERED, ((offered(app) intersect kept) + due.map { it.event }).joinToString(",")).apply()
            val pairing = p.getString(PAIRING, "").orEmpty()
            if (enabled(app) && PhoneRecorder.status == PhoneRecorder.Status.IDLE && pairing == WearMachineClient(app).pairing()) {
                show(app, if (current) due.first() else due.first().copy(title = ""), pairing)
            }
        }
        schedule(app)
    }

    private fun show(context: Context, meeting: PhoneRecording.Meeting, pairing: String) {
        prefs(context).edit().putLong(SHOWN, meeting.event).apply()
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU &&
            ContextCompat.checkSelfPermission(context, Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) return
        val manager = context.getSystemService(NotificationManager::class.java) ?: return
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O && manager.getNotificationChannel(CHANNEL) == null) {
            manager.createNotificationChannel(NotificationChannel(CHANNEL, context.getString(R.string.record_offer_channel), NotificationManager.IMPORTANCE_DEFAULT))
        }
        val open = Intent(context, RecordActivity::class.java)
            .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_SINGLE_TOP)
            .putExtra(EXTRA_EVENT, meeting.event).putExtra(EXTRA_TITLE, meeting.title).putExtra(EXTRA_PAIRING, pairing)
            .putExtra(EXTRA_END, meeting.end)
        val pending = PendingIntent.getActivity(context, NOTIFICATION_ID, open, PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT)
        val title = if (meeting.title.isEmpty()) context.getString(R.string.record_offer_untitled) else context.getString(R.string.record_offer_title, meeting.title)
        val notification = NotificationCompat.Builder(context, CHANNEL)
            .setSmallIcon(R.drawable.ic_record_resume)
            .setContentTitle(title)
            .setContentText(context.getString(R.string.record_consent))
            .setContentIntent(pending)
            .setAutoCancel(true)
            .setOnlyAlertOnce(true) // a new title for the one showing changes it quietly
            .setVisibility(NotificationCompat.VISIBILITY_PRIVATE)
            .setTimeoutAfter(maxOf(meeting.end - System.currentTimeMillis(), 60_000L)) // gone once the meeting is over
            .addAction(R.drawable.ic_record_resume, context.getString(R.string.record_offer_action), pending)
            .build()
        runCatching { NotificationManagerCompat.from(context).notify(NOTIFICATION_ID, notification) } // without the permission: nothing
    }

    /** Signed out, or turned off: nothing kept, nothing offered. */
    fun clear(context: Context) {
        val app = context.applicationContext
        prefs(app).edit().remove(MEETINGS).remove(PAIRING).remove(OFFERED).remove(ASKED).remove(SHOWN).apply()
        app.getSystemService(AlarmManager::class.java)?.cancel(alarm(app))
        runCatching { WorkManager.getInstance(app).cancelUniqueWork(PERIODIC) }
        NotificationManagerCompat.from(app).cancel(NOTIFICATION_ID)
    }

    private fun ensurePeriodic(context: Context) {
        runCatching {
            val work = PeriodicWorkRequest.Builder(RecordOfferWorker::class.java, 1, TimeUnit.HOURS)
                .setConstraints(Constraints.Builder().setRequiredNetworkType(NetworkType.CONNECTED).build())
                .build()
            WorkManager.getInstance(context).enqueueUniquePeriodicWork(PERIODIC, ExistingPeriodicWorkPolicy.KEEP, work)
        }
    }

    private const val WINDOW_MS = 5 * 60_000L
}

/** RecordOffer's alarm at a meeting's start. */
class RecordOfferAlarm : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent?) {
        val done = goAsync()
        Executors.newSingleThreadExecutor().execute {
            try {
                RecordOffer.due(context)
            } finally {
                done.finish()
            }
        }
    }
}

/** The hourly ask for the day's meetings, so a moved or new one is known without the app opening. */
class RecordOfferWorker(context: Context, params: WorkerParameters) : Worker(context, params) {
    override fun doWork(): Result {
        RecordOffer.fetch(applicationContext, force = true)
        return Result.success()
    }
}
