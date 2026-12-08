package computer.themachine.app

import android.content.Context
import androidx.work.Worker
import androidx.work.WorkerParameters

/**
 * The watch's to-dos every 15 minutes (WorkManager's shortest period, batched with other work for the battery), whether
 * the phone app was opened or not, and again after a reboot or an app update. Nothing goes out without a paired watch;
 * the work itself stops when the watch app goes away (WearBridgeService.onCapabilityChanged) or on sign-out.
 */
class WearRefreshWorker(context: Context, params: WorkerParameters) : Worker(context, params) {
    override fun doWork(): Result {
        val app = applicationContext
        if (WearSync.hasConnectedWatch(app)) WearSync.logic(app).refreshTodos(force = true)
        return Result.success()
    }
}
