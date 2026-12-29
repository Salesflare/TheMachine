package computer.themachine.app.wear

import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.os.VibrationEffect
import android.os.Vibrator
import androidx.core.app.NotificationCompat
import org.json.JSONObject

/**
 * A run the owner started here ended: one short buzz. With that to-do on the screen the page itself says how it ended;
 * else the phone passes on what its own notification says ([arrived], WearSync.tell) and it shows here, once: the phone
 * then keeps its own to itself.
 */
object RunEnd {
    private const val CHANNEL_ID = "answers"
    private const val KEEP_MS = 12 * 60 * 60_000L

    /** The end was felt here already: the phone's word for it, moments later, isn't a second one. */
    private const val SAME_MS = 60_000L

    private var following = ""
    private var felt = "" to 0L

    /** The to-do whose page is in front, "" for none. */
    @Volatile
    var shown = ""
        private set

    internal var clock: () -> Long = { android.os.SystemClock.elapsedRealtime() }
    internal var buzz: (Context) -> Unit = {
        it.getSystemService(Vibrator::class.java)?.vibrate(VibrationEffect.createOneShot(80, VibrationEffect.DEFAULT_AMPLITUDE))
    }

    /** Whether this watch can say it itself: else the phone's notification comes here as it always did. */
    fun canTell(context: Context): Boolean = context.getSystemService(NotificationManager::class.java)?.areNotificationsEnabled() == true

    fun onScreen(context: Context, todoId: String) {
        shown = todoId
        if (todoId.isNotEmpty()) context.getSystemService(NotificationManager::class.java)?.cancel(todoId, 0)
    }

    fun started(todoId: String) {
        following = todoId
    }

    /** What the Machine just said of the to-do on the screen. */
    fun looked(context: Context, todoId: String, working: Boolean) {
        if (working || following != todoId) return
        following = ""
        feel(context, todoId)
    }

    private fun feel(context: Context, todoId: String) {
        felt = todoId to clock()
        buzz(context)
    }

    fun arrived(context: Context, json: JSONObject) {
        val id = json.optString("id")
        val title = json.optString("title")
        if (!WatchProtocol.TODO_ID.matches(id) || title.isEmpty()) return
        if (following == id) following = ""
        if (shown == id) {
            if (felt.first != id || clock() - felt.second > SAME_MS) feel(context, id)
            TodoLink.look(context)
            return
        }
        val manager = context.getSystemService(NotificationManager::class.java) ?: return
        if (manager.getNotificationChannel(CHANNEL_ID) == null) {
            manager.createNotificationChannel(
                NotificationChannel(CHANNEL_ID, context.getString(R.string.answers_channel), NotificationManager.IMPORTANCE_HIGH).apply { vibrationPattern = longArrayOf(0, 80) },
            )
        }
        val open = PendingIntent.getActivity(
            context, id.hashCode(),
            Intent(context, MainActivity::class.java)
                .addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP or Intent.FLAG_ACTIVITY_NEW_TASK)
                .putExtra(MainActivity.EXTRA_ROUTE, MainActivity.ROUTE_TODO_DETAIL)
                .putExtra(MainActivity.EXTRA_TODO_ID, id),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )
        fun base() = NotificationCompat.Builder(context, CHANNEL_ID).setSmallIcon(R.drawable.ic_machine_monochrome).setContentIntent(open).setAutoCancel(true)
        val body = json.optString("body")
        val shows = base()
            .setContentTitle(title)
            .setContentText(body)
            .setStyle(NotificationCompat.BigTextStyle().bigText(body))
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setTimeoutAfter(KEEP_MS)
            .setVisibility(NotificationCompat.VISIBILITY_PRIVATE) // locked: only that there is something
            .setPublicVersion(base().setContentTitle(context.getString(R.string.app_name)).build())
        runCatching { manager.notify(id, 0, shows.build()) } // turned off in the meantime: nothing to show
    }
}
