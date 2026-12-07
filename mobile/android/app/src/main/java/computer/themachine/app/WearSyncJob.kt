package computer.themachine.app

import android.app.job.JobParameters
import android.app.job.JobService

/**
 * Background JobService for the Wear OS bridge:
 * - Refreshes "For you" to-dos at most once every 15 minutes while a watch is paired (cancels itself if no watch).
 * - Flushes any pending watch meeting audio chunks once the phone has a network connection.
 */
class WearSyncJob : JobService() {
    override fun onStartJob(params: JobParameters): Boolean {
        val app = applicationContext
        Thread {
            var retry = false
            try {
                val nodes = WearSync.watchNodeIds(app)
                val logic = WearSync.logic(app)
                val audioDone = logic.flushAllPending(nodes)
                if (nodes.isEmpty()) {
                    WearSync.cancelPeriodic(app)
                } else {
                    logic.refreshTodos(force = false)
                }
                retry = !audioDone
            } finally {
                jobFinished(params, retry)
            }
        }.start()
        return true
    }

    override fun onStopJob(params: JobParameters): Boolean = true
}
