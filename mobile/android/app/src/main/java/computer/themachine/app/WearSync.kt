package computer.themachine.app

import android.app.job.JobInfo
import android.app.job.JobScheduler
import android.content.ComponentName
import android.content.Context
import com.google.android.gms.tasks.Tasks
import com.google.android.gms.wearable.CapabilityClient
import com.google.android.gms.wearable.PutDataMapRequest
import com.google.android.gms.wearable.Wearable
import java.nio.charset.StandardCharsets
import java.util.concurrent.Executors
import java.util.concurrent.TimeUnit
import org.json.JSONArray
import org.json.JSONObject

/**
 * Coordinates Wearable Data Layer pushes from the phone to a paired Wear OS watch:
 * - Pushes "For you" to-dos via DataClient (/machine/todos) on FCM push, notification actions, watch actions, and at
 *   most every 15 minutes via WearSyncJob (scheduled only while a paired watch with machine_watch capability exists).
 * - Never runs polling loops on the watch, and adds zero network overhead on phones without a paired watch.
 */
object WearSync {
    private const val PERIODIC_JOB = 7321
    private const val FLUSH_JOB = 7322
    private const val BACKOFF_MS = 60_000L
    private const val TASK_TIMEOUT_SEC = 10L
    private val WORKER = Executors.newSingleThreadExecutor()

    @Volatile
    private var logicInstance: WearBridgeLogic? = null

    internal fun logic(context: Context): WearBridgeLogic {
        val existing = logicInstance
        if (existing != null) return existing
        val app = context.applicationContext
        val created = WearBridgeLogic(
            machine = WearMachineClient(app),
            audio = WearAudioStore(app),
            watch = AndroidWatchReply(app),
        )
        logicInstance = created
        return created
    }

    /** Called by MachinePushService / NotificationActions when to-dos may have changed. */
    @JvmStatic
    fun onPush(context: Context) {
        val app = context.applicationContext
        WORKER.execute {
            if (!hasConnectedWatch(app)) return@execute
            logic(app).refreshTodos(force = true)
            ensurePeriodic(app)
        }
    }

    /** Called when the signed-in Machine dashboard loads in the phone app. */
    @JvmStatic
    fun onOpened(context: Context) {
        val app = context.applicationContext
        WORKER.execute {
            val l = logic(app)
            val watchNodes = watchNodeIds(app)
            if (watchNodes.isEmpty()) return@execute
            l.refreshTodos(force = false)
            l.flushAllPending(watchNodes)
            ensurePeriodic(app)
        }
    }

    /** Called when the phone signs out (MachineShellPlugin): clear pending watch audio and push signed-out state. */
    @JvmStatic
    fun onSignedOut(context: Context) {
        val app = context.applicationContext
        WearTalkSessionManager.closeActive()
        WORKER.execute {
            cancelPeriodic(app)
            logic(app).onSignedOut()
        }
    }

    /** Schedule the 15-minute periodic sync job (only when a paired watch is present). */
    internal fun ensurePeriodic(context: Context) {
        val scheduler = context.getSystemService(JobScheduler::class.java) ?: return
        if (scheduler.getPendingJob(PERIODIC_JOB) != null) return
        val info = JobInfo.Builder(PERIODIC_JOB, ComponentName(context, WearSyncJob::class.java))
            .setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY)
            .setPeriodic(WearBridgeLogic.MIN_REFRESH_MS)
            .setPersisted(false)
            .build()
        runCatching { scheduler.schedule(info) }
    }

    internal fun cancelPeriodic(context: Context) {
        context.getSystemService(JobScheduler::class.java)?.cancel(PERIODIC_JOB)
    }

    /** Schedule a retry job for pending meeting audio chunks when the phone regains network. */
    internal fun scheduleAudioFlush(context: Context) {
        val scheduler = context.getSystemService(JobScheduler::class.java) ?: return
        if (scheduler.getPendingJob(FLUSH_JOB) != null) return
        val info = JobInfo.Builder(FLUSH_JOB, ComponentName(context, WearSyncJob::class.java))
            .setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY)
            .setBackoffCriteria(BACKOFF_MS, JobInfo.BACKOFF_POLICY_EXPONENTIAL)
            .build()
        runCatching { scheduler.schedule(info) }
    }

    internal fun watchNodeIds(context: Context): List<String> = runCatching {
        val cap = Tasks.await(
            Wearable.getCapabilityClient(context)
                .getCapability(WearBridgeLogic.CAPABILITY_WATCH, CapabilityClient.FILTER_ALL),
            TASK_TIMEOUT_SEC,
            TimeUnit.SECONDS,
        )
        cap.nodes.map { it.id }
    }.getOrDefault(emptyList())

    internal fun hasConnectedWatch(context: Context): Boolean = watchNodeIds(context).isNotEmpty()

    private class AndroidWatchReply(private val context: Context) : WearBridgeLogic.WatchReply {
        override fun send(nodeId: String, path: String, payload: Map<String, Any?>) {
            val bytes = WearMachineClient.toJson(payload).toString().toByteArray(StandardCharsets.UTF_8)
            runCatching {
                Tasks.await(
                    Wearable.getMessageClient(context).sendMessage(nodeId, path, bytes),
                    TASK_TIMEOUT_SEC,
                    TimeUnit.SECONDS,
                )
            }
        }

        override fun pushTodos(snapshot: WearBridgeLogic.TodoSnapshot) {
            val arr = JSONArray()
            for (item in snapshot.todos) {
                val obj = JSONObject()
                    .put("id", item.id)
                    .put("title", item.title)
                    .put("summary", item.summary)
                if (!item.due.isNullOrEmpty()) obj.put("due", item.due)
                arr.put(obj)
            }
            val request = PutDataMapRequest.create(WearBridgeLogic.DATA_TODOS).apply {
                dataMap.putBoolean("signed_in", snapshot.signedIn)
                dataMap.putInt("count", snapshot.count)
                dataMap.putString("todos_json", arr.toString())
                dataMap.putString("updated_at", snapshot.updatedAt)
                dataMap.putString("pairing", snapshot.pairing)
                dataMap.putLong("seq", System.currentTimeMillis())
            }.asPutDataRequest().setUrgent()
            runCatching {
                Tasks.await(
                    Wearable.getDataClient(context).putDataItem(request),
                    TASK_TIMEOUT_SEC,
                    TimeUnit.SECONDS,
                )
            }
        }
    }
}
