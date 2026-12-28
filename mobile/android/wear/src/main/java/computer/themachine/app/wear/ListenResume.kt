package computer.themachine.app.wear

import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import androidx.core.app.NotificationCompat
import androidx.wear.ongoing.OngoingActivity
import androidx.wear.ongoing.Status

/**
 * Listen all day after an app update, a restart of the watch, or the system ending it: the owner's choice (listening
 * or paused) is kept on the watch, and listening comes back only when they left it on.
 *
 * Android doesn't let an app turn the microphone on from the background (Android 14 and later, so every Wear OS 5 and
 * 6 watch): not after an update (MY_PACKAGE_REPLACED), not after a restart (BOOT_COMPLETED), and not when the system
 * restarts a service it ended. So ListenService tries where Android might allow it (its own restart), and otherwise
 * the watch shows one ongoing notification, also on the watch face: "Listening stopped after an update. Tap to
 * resume". The tap opens the app, which starts listening again in the foreground, as Android allows.
 */
object ListenResume {
    /** The owner's own choice: ON while listening, PAUSED after Pause, OFF after Stop (or before the first start). */
    enum class Choice { ON, PAUSED, OFF }

    /** What stopped it, for the notification's words. */
    enum class Why { UPDATE, RESTART, STOPPED }

    private const val PREFS = "listen_choice"
    private const val KEY = "choice"
    private const val SINCE = "since"
    private const val CHANNEL_ID = "wear_listen_resume"
    private const val NOTIFICATION_ID = 7403

    fun choice(context: Context): Choice =
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(KEY, null)
            ?.let { saved -> Choice.entries.firstOrNull { it.name == saved } } ?: Choice.OFF

    fun setChoice(context: Context, choice: Choice) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(KEY, choice.name).apply()
    }

    /** Since when it listens, for its row on the main screen; 0: not known. */
    fun since(context: Context): Long = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getLong(SINCE, 0L)

    fun setSince(context: Context, ms: Long) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putLong(SINCE, ms).apply()
    }

    /** Pure: listening comes back only when the owner left it on, the Machine still offers it, and it isn't on now. */
    fun shouldResume(choice: Choice, offered: Boolean, listening: Boolean): Boolean =
        choice == Choice.ON && offered && !listening

    /** The words for what stopped it. */
    fun titleRes(why: Why): Int = when (why) {
        Why.UPDATE -> R.string.listen_stopped_update
        Why.RESTART -> R.string.listen_stopped_restart
        Why.STOPPED -> R.string.listen_stopped
    }

    /** Listening stopped without the owner's Pause or Stop: the one notification that brings it back in one tap. */
    fun offer(context: Context, why: Why) {
        val app = context.applicationContext
        WatchStore.init(app)
        if (!shouldResume(choice(app), WatchStore.todos.value.listen, WatchStore.listenState.value != ListenState.OFF)) return
        val manager = app.getSystemService(NotificationManager::class.java) ?: return
        if (manager.getNotificationChannel(CHANNEL_ID) == null) {
            manager.createNotificationChannel(NotificationChannel(CHANNEL_ID, app.getString(R.string.listen_button), NotificationManager.IMPORTANCE_DEFAULT))
        }
        val resume = PendingIntent.getActivity(
            app, 204,
            Intent(app, MainActivity::class.java)
                .addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP or Intent.FLAG_ACTIVITY_NEW_TASK)
                .putExtra(MainActivity.EXTRA_ROUTE, MainActivity.ROUTE_LISTEN_RESUME)
                .putExtra(MainActivity.EXTRA_LAUNCH_KEY, MainActivity.launchKey(app)),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )
        val title = app.getString(titleRes(why))
        val builder = NotificationCompat.Builder(app, CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_machine_monochrome)
            .setContentTitle(title)
            .setContentText(app.getString(R.string.listen_tap_resume))
            .setOngoing(true)
            .setOnlyAlertOnce(true)
            .setCategory(NotificationCompat.CATEGORY_REMINDER)
            .setContentIntent(resume)
            .addAction(R.drawable.ic_record, app.getString(R.string.record_resume), resume)
        OngoingActivity.Builder(app, NOTIFICATION_ID, builder)
            .setStaticIcon(R.drawable.ic_machine_monochrome)
            .setTouchIntent(resume)
            .setStatus(Status.Builder().addTemplate(title).build())
            .build()
            .apply(app)
        runCatching { manager.notify(NOTIFICATION_ID, builder.build()) } // no notification permission: nothing to show
    }

    fun clear(context: Context) {
        context.getSystemService(NotificationManager::class.java)?.cancel(NOTIFICATION_ID)
    }
}

/**
 * An app update or a restart of the watch: fresh to-dos for the face and the tiles, without opening the app, and Listen
 * all day is offered back when the owner left it on (ListenResume).
 */
class ListenRestartReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        val why = when (intent.action) {
            Intent.ACTION_MY_PACKAGE_REPLACED -> ListenResume.Why.UPDATE
            Intent.ACTION_BOOT_COMPLETED -> ListenResume.Why.RESTART
            else -> return
        }
        PhoneBridge.retryWhileAsleep(context, asleep = false) // a fresh start: a sleeping face retries after a minute again
        PhoneBridge.checkConnectionAndSync(context)
        ListenResume.offer(context, why)
    }
}
