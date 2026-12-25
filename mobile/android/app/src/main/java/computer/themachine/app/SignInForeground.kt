package computer.themachine.app

import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.Service
import android.app.job.JobInfo
import android.app.job.JobParameters
import android.app.job.JobScheduler
import android.app.job.JobService
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.os.Build
import android.os.IBinder
import androidx.core.app.NotificationCompat
import androidx.core.content.ContextCompat

/**
 * Keeps the app awake while the owner signs in to ChatGPT or Google in the browser over it (SignInAnswer): Android freezes an app in
 * the background after a while, and their page then finds nobody. Type shortService on Android 14+, as
 * WearTalkForeground: no Play declaration, about 3 minutes. SignInAwake is there for the rest of its 10 minutes.
 */
class SignInForeground : Service() {
    override fun onBind(intent: Intent?): IBinder? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        val manager = getSystemService(NotificationManager::class.java)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O && manager != null && manager.getNotificationChannel(CHANNEL) == null) {
            manager.createNotificationChannel(NotificationChannel(CHANNEL, getString(R.string.signin_channel), NotificationManager.IMPORTANCE_LOW))
        }
        val notification = NotificationCompat.Builder(this, CHANNEL)
            .setSmallIcon(R.drawable.ic_stat_notify)
            .setColor(ContextCompat.getColor(this, R.color.colorPrimary))
            .setContentTitle(getString(R.string.signin_waiting))
            .setOngoing(true)
            .setSilent(true)
            .build()
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
                startForeground(NOTIFICATION_ID, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_SHORT_SERVICE)
            } else {
                startForeground(NOTIFICATION_ID, notification)
            }
        } catch (_: RuntimeException) {
            stopSelf()
        }
        return START_NOT_STICKY
    }

    override fun onTimeout(startId: Int) {
        stopSelf()
    }

    override fun onTimeout(startId: Int, fgsType: Int) {
        stopSelf()
    }

    companion object {
        private const val CHANNEL = "chatgpt_sign_in"
        private const val NOTIFICATION_ID = 7404

        @JvmStatic
        fun start(context: Context) {
            SignInAwake.start(context)
            try {
                ContextCompat.startForegroundService(context, Intent(context, SignInForeground::class.java))
            } catch (_: RuntimeException) {
                // Not allowed here: the sign-in goes on without it
            }
        }

        @JvmStatic
        fun stop(context: Context) {
            SignInAwake.stop(context)
            runCatching { context.stopService(Intent(context, SignInForeground::class.java)) }
        }
    }
}

/**
 * A job that only runs: Android doesn't freeze an app with a job going on, and gives a job at least 10 minutes, as long as
 * SignInAnswer listens. Without it the browser gets no answer after SignInForeground's 3 minutes, until the owner opens the app.
 */
class SignInAwake : JobService() {
    // The app was gone meanwhile, and the listener with it: nothing to stay awake for
    override fun onStartJob(params: JobParameters): Boolean = waiting

    override fun onStopJob(params: JobParameters): Boolean = false

    companion object {
        private const val JOB = 7331

        @Volatile
        private var waiting = false

        fun start(context: Context) {
            waiting = true
            val job = JobInfo.Builder(JOB, ComponentName(context, SignInAwake::class.java)).setOverrideDeadline(0).build()
            runCatching { context.getSystemService(JobScheduler::class.java)?.schedule(job) }
        }

        fun stop(context: Context) {
            waiting = false
            runCatching { context.getSystemService(JobScheduler::class.java)?.cancel(JOB) }
        }
    }
}
