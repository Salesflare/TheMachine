package computer.themachine.app

import android.content.Context
import android.os.PowerManager
import androidx.work.Worker
import androidx.work.WorkerParameters

/**
 * The watch's to-dos every 15 minutes (WorkManager's shortest period, batched with other work for the battery), whether
 * the phone app was opened or not, and again after a reboot or an app update. Nothing goes out without a paired watch
 * or the robot widget (not for the widget alone in battery saver); the work itself stops when both are gone
 * (WearBridgeService.onCapabilityChanged, RobotWidget.onDisabled) or on sign-out.
 */
class WearRefreshWorker(context: Context, params: WorkerParameters) : Worker(context, params) {
    override fun doWork(): Result {
        val app = applicationContext
        val saving = app.getSystemService(PowerManager::class.java)?.isPowerSaveMode == true
        if (WearSync.hasConnectedWatch(app) || !saving && RobotWidget.placed(app)) WearSync.refresh(app)
        return Result.success()
    }
}
