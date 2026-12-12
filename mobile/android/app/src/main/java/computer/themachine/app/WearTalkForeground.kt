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
 * watch's Talk crackled, then lost its connection. It never opens the phone's microphone.
 *
 * Type shortService on Android 14+: no special permission and no Play declaration, but Android gives it about
 * 3 minutes. The watch sends /machine/wear/talk/keep every [WearTalkProtocol.KEEP_EVERY_MS] during Talk; that message
 * (and a reconnecting watch's new channel) reaches WearBridgeService, and while Play services delivers it the app may
 * start a foreground service again, which renews the 3 minutes ([renew]). At the timeout, or where Android refuses to
 * start it, Talk runs as before, without it. Below Android 14 it is a plain foreground service with no type.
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
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
                // Called again while it runs (renew), this extends the 3 minutes when Android allows a start now
                startForeground(NOTIFICATION_ID, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_SHORT_SERVICE)
            } else {
                startForeground(NOTIFICATION_ID, notification)
            }
        } catch (_: RuntimeException) {
            stopSelf()
        }
        return START_NOT_STICKY
    }

    /** Android 14+: the 3 minutes ran out without a renewal. Stop at once (else Android counts it as not responding). */
    override fun onTimeout(startId: Int) {
        stopSelf()
    }

    override fun onTimeout(startId: Int, fgsType: Int) {
        stopSelf()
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

        /** Same as [start]; named for the renewals during a Talk (only while Play services delivers a watch event). */
        fun renew(context: Context) = start(context)

        fun stop(context: Context) {
            runCatching { context.stopService(Intent(context, WearTalkForeground::class.java)) }
        }
    }
}
