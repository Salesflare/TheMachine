package computer.themachine.app

import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat

/**
 * The owner's own look at a send the phone's assistant queued (GeminiCalls.send): while the Machine holds it for Undo,
 * a notification shows who it goes to, the subject and the first lines, with Undo. The assistant's confirmation is
 * the model's; this one is on the owner's screen. Undo is the to-do chat's own (talk_undo, GeminiCalls.undo).
 */
object GeminiNotice {
    const val CHANNEL = "sending"
    private const val TAG = "assistant-send:"

    /** Whether a held send can be shown: notifications on for the app and this channel not turned off. */
    fun canShow(c: Context): Boolean {
        if (!NotificationManagerCompat.from(c).areNotificationsEnabled()) return false
        if (android.os.Build.VERSION.SDK_INT < android.os.Build.VERSION_CODES.O) return true // no channels before Android 8
        val channel = c.getSystemService(NotificationManager::class.java)?.getNotificationChannel(CHANNEL)
        return channel == null || channel.importance != NotificationManager.IMPORTANCE_NONE
    }

    fun show(c: Context, hold: GeminiCalls.Hold) {
        channel(c)
        val to = hold.to.joinToString(", ")
        val head = c.getString(R.string.assistant_send_title, hold.seconds)
        val line = listOf(to, hold.subject).filter { it.isNotEmpty() }.joinToString(": ")
        val body = listOf(c.getString(R.string.assistant_send_to, to), hold.subject, "", hold.text)
            .filterIndexed { i, s -> i == 2 || s.isNotEmpty() }.joinToString("\n").trim()
        val undo = Intent(c, GeminiUndo::class.java)
            .putExtra(GeminiUndo.TODO, hold.todoId)
            .putExtra(GeminiUndo.APPROVAL, hold.approvalId)
        val pending = PendingIntent.getBroadcast(c, hold.approvalId.hashCode(), undo,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        val hidden = builder(c).setContentTitle(head).build()
        val b = builder(c)
            .setContentTitle(head)
            .setContentText(line)
            .setStyle(NotificationCompat.BigTextStyle().bigText(body))
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setCategory(NotificationCompat.CATEGORY_STATUS)
            .setVisibility(NotificationCompat.VISIBILITY_PRIVATE)
            .setPublicVersion(hidden)
            .setTimeoutAfter(hold.seconds * 1000L)  // gone once it has left
            .addAction(NotificationCompat.Action.Builder(0, c.getString(R.string.assistant_send_undo), pending)
                .setShowsUserInterface(false)
                .build())
        post(c, hold.approvalId, b)
    }

    /** After Undo: what happened, briefly. */
    fun undone(c: Context, approvalId: String, ok: Boolean) {
        channel(c)
        val b = builder(c)
            .setContentTitle(c.getString(if (ok) R.string.assistant_send_undone else R.string.assistant_send_undo_failed))
            .setOnlyAlertOnce(true)
            .setSilent(true)
            .setTimeoutAfter(if (ok) 4000L else 15000L)
        post(c, approvalId, b)
    }

    private fun builder(c: Context) = NotificationCompat.Builder(c, CHANNEL)
        .setSmallIcon(R.drawable.ic_stat_notify)
        .setColor(ContextCompat.getColor(c, R.color.colorPrimary))
        .setAutoCancel(true)

    private fun post(c: Context, approvalId: String, b: NotificationCompat.Builder) {
        try {
            NotificationManagerCompat.from(c).notify(TAG + approvalId, 0, b.build())
        } catch (e: SecurityException) {
            // notifications were turned off in the meantime: the chat's Undo still works
        }
    }

    private fun channel(c: Context) {
        if (android.os.Build.VERSION.SDK_INT < android.os.Build.VERSION_CODES.O) return // no channels before Android 8
        val manager = c.getSystemService(NotificationManager::class.java) ?: return
        if (manager.getNotificationChannel(CHANNEL) == null) {
            manager.createNotificationChannel(NotificationChannel(CHANNEL, c.getString(R.string.assistant_send_channel),
                NotificationManager.IMPORTANCE_HIGH))
        }
    }
}

/** The held send's Undo button: stops it on the Machine, then says whether it did. Never sends or opens anything. */
class GeminiUndo : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        val c = context.applicationContext
        val todo = intent.getStringExtra(TODO).orEmpty()
        val approval = intent.getStringExtra(APPROVAL).orEmpty()
        val pending = goAsync()
        Thread {
            try {
                val ok = GeminiCalls(GeminiLink(c), GeminiCalls.Handouts()).undo(todo, approval)
                GeminiNotice.undone(c, approval, ok)
            } finally {
                pending.finish()
            }
        }.start()
    }

    companion object {
        const val TODO = "todo"
        const val APPROVAL = "approval"
    }
}
