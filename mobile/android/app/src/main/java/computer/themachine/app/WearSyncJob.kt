package computer.themachine.app

import android.app.job.JobParameters
import android.app.job.JobService

/**
 * Background JobService for the Wear OS bridge: flushes any pending watch meeting audio chunks once the phone has a
 * network connection. The 15-minute to-do refresh is WearRefreshWorker's.
 */
class WearSyncJob : JobService() {
    override fun onStartJob(params: JobParameters): Boolean {
        val app = applicationContext
        Thread {
            var retry = false
            try {
                retry = !WearSync.logic(app).flushAllPending(WearSync.watchNodeIds(app))
            } finally {
                jobFinished(params, retry)
            }
        }.start()
        return true
    }

    override fun onStopJob(params: JobParameters): Boolean = true
}
