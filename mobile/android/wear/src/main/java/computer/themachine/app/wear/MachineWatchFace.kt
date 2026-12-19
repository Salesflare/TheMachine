package computer.themachine.app.wear

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.Build
import android.os.ParcelFileDescriptor
import android.util.Log
import androidx.wear.watchfacepush.WatchFacePushManager
import androidx.wear.watchfacepush.WatchFacePushManagerFactory
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.launch
import java.io.File

/**
 * The Machine watch face ships inside this app (assets/default_watchface.apk) and Wear OS 6 puts it in the face
 * picker when the app installs. It is never applied on its own: the owner picks it there, or presses
 * "Use The Machine watch face" once, which asks Wear OS to make it the active face.
 */
object MachineWatchFace {
    const val FACE_PACKAGE = "computer.themachine.app.watchfacepush.machine"
    const val SET_ACTIVE_PERMISSION = "com.google.wear.permission.SET_PUSHED_WATCH_FACE_AS_ACTIVE"
    private const val ASSET = "default_watchface.apk"
    private const val TAG = "MachineWatchFace"

    sealed class Offer {
        data object Hidden : Offer()
        data object Available : Offer()
    }

    /** Watch Face Push needs Wear OS 6 (API 36). */
    fun supported(): Boolean = Build.VERSION.SDK_INT >= 36 && runCatching { WatchFacePushManagerFactory.isSupported() }.getOrDefault(false)

    private fun manager(context: Context): WatchFacePushManager = WatchFacePushManagerFactory.createWatchFacePushManager(context)

    /** Show the button only where it can work and only while our face is not the one on the wrist. */
    suspend fun offer(context: Context): Offer {
        if (!supported()) return Offer.Hidden
        return runCatching {
            if (manager(context).isWatchFaceActive(FACE_PACKAGE)) Offer.Hidden else Offer.Available
        }.getOrElse {
            Log.w(TAG, "active check failed", it)
            Offer.Hidden
        }
    }

    /** Our slot, adding the bundled face first when Wear OS has not installed it yet. */
    private suspend fun ensureSlot(context: Context): String? {
        val m = manager(context)
        val listed = m.listWatchFaces()
        listed.installedWatchFaceDetails.firstOrNull { it.packageName == FACE_PACKAGE }?.let { return it.slotId }
        if (listed.remainingSlotCount <= 0) return null
        return withBundledApk(context) { pfd -> m.addWatchFace(pfd, token(context)).slotId }
    }

    /** True when our face is now the active one; false sends the owner to the face picker instead. */
    suspend fun setActive(context: Context): Boolean = runCatching {
        val slot = ensureSlot(context) ?: return false
        manager(context).setWatchFaceAsActive(slot)
        true
    }.getOrElse {
        Log.w(TAG, "set active failed", it)
        false
    }

    /** After an app update: bring the installed face to the bundled version (Wear OS does not do this itself). */
    suspend fun updateInstalled(context: Context) {
        if (!supported()) return
        runCatching {
            val m = manager(context)
            val ours = m.listWatchFaces().installedWatchFaceDetails.firstOrNull { it.packageName == FACE_PACKAGE } ?: return
            withBundledApk(context) { pfd -> m.updateWatchFace(ours.slotId, pfd, token(context)) }
        }.onFailure { Log.w(TAG, "update failed", it) }
    }

    private fun token(context: Context): String = context.getString(R.string.default_wf_token)

    /** The API reads a whole file, so the asset is copied out for the call and removed after. */
    private suspend fun <T> withBundledApk(context: Context, block: suspend (ParcelFileDescriptor) -> T): T {
        val file = File(context.cacheDir, ASSET)
        try {
            context.assets.open(ASSET).use { input -> file.outputStream().use { input.copyTo(it) } }
            return ParcelFileDescriptor.open(file, ParcelFileDescriptor.MODE_READ_ONLY).use { block(it) }
        } finally {
            file.delete()
        }
    }
}

/** Keeps the installed Machine face in step with the app after each update. */
class MachineWatchFaceUpdateReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        if (intent.action != Intent.ACTION_MY_PACKAGE_REPLACED) return
        val pending = goAsync()
        CoroutineScope(SupervisorJob() + Dispatchers.IO).launch {
            try {
                MachineWatchFace.updateInstalled(context.applicationContext)
            } finally {
                pending.finish()
            }
        }
    }
}
