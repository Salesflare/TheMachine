package computer.themachine.app

import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.Service
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.os.Build
import android.os.IBinder
import androidx.core.app.NotificationCompat
import androidx.core.content.ContextCompat

/**
 * Keeps the phone app in the foreground while it carries Talk for the watch (WearTalkSessionManager), with a quiet
 * ongoing notification. A background app's audio runs on Android's slow cores and is frozen after a while: the
 * watch's Talk crackled, then lost its connection. It never opens the phone's microphone (type connectedDevice: the
 * watch's). Where Android refuses to start it, Talk runs as before.
 */
class WearTalkForeground : Service() {
    override fun onBind(intent: Intent?): IBinder? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        val manager = getSystemService(NotificationManager::class.java)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O && manager != null && manager.getNotificationChannel(CHANNEL) == null) {
            manager.createNotificationChannel(NotificationChannel(CHANNEL, getString(R.string.wear_talk_channel), NotificationManager.IMPORTANCE_LOW))
        }
        val notification = NotificationCompat.Builder(this, CHANNEL)
            .setSmallIcon(R.drawable.ic_stat_notify)
            .setColor(ContextCompat.getColor(this, R.color.colorPrimary))
            .setContentTitle(getString(R.string.wear_talk_on))
            .setOngoing(true)
            .setSilent(true)
            .setCategory(NotificationCompat.CATEGORY_CALL)
            .build()
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                startForeground(NOTIFICATION_ID, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_CONNECTED_DEVICE)
            } else {
                startForeground(NOTIFICATION_ID, notification)
            }
        } catch (_: RuntimeException) {
            stopSelf()
        }
        return START_NOT_STICKY
    }

    companion object {
        private const val CHANNEL = "wear_talk"
        private const val NOTIFICATION_ID = 7403

        fun start(context: Context) {
            try {
                ContextCompat.startForegroundService(context, Intent(context, WearTalkForeground::class.java))
            } catch (_: RuntimeException) {
                // Not allowed from the background here: Talk goes on without it
            }
        }

        fun stop(context: Context) {
            runCatching { context.stopService(Intent(context, WearTalkForeground::class.java)) }
        }
    }
}
