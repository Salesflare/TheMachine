package computer.themachine.app

import android.app.job.JobInfo
import android.app.job.JobScheduler
import android.content.ComponentName
import android.content.Context
import android.os.Handler
import android.os.Looper
import androidx.work.Constraints
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.NetworkType
import androidx.work.PeriodicWorkRequest
import androidx.work.WorkManager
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
 * Coordinates Wearable Data Layer pushes from the phone to a paired Wear OS watch, none of them needing the phone app
 * to be open:
 * - Pushes "For you" to-dos via DataClient (/machine/todos) when the watch app first connects (WearBridgeService), when
 *   the watch asks (its app, tile or complication opening on stale data), on every push from the Machine, notification
 *   actions, watch actions, and every 15 minutes via WearRefreshWorker (only while a paired watch has the app).
 * - Never runs polling loops on the watch, and adds zero network overhead on phones without a paired watch or the robot
 *   widget (RobotWidget), which lives on the same answers.
 */
object WearSync {
    private const val OLD_PERIODIC_JOB = 7321
    private const val PERIODIC_WORK = "wear-todos"
    private const val FLUSH_JOB = 7322
    private const val BACKOFF_MS = 60_000L
    private const val TASK_TIMEOUT_SEC = 10L
    private const val LEFT_MS = 1_500L
    private const val STARTED_MS = 12 * 60 * 60_000L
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
            decodeAac = WearAac::toWav,
            talking = { WearTalkSessionManager.talking() },
            onStarted = { id -> started(app).edit().putLong(id, System.currentTimeMillis()).apply() },
        )
        logicInstance = created
        return created
    }

    /** Called by MachinePushService / NotificationActions when to-dos may have changed. */
    @JvmStatic
    fun onPush(context: Context) {
        val app = context.applicationContext
        RecordOffer.refresh(app) // the phone's own "Record <meeting>?", watch or not
        WORKER.execute {
            if (!RobotWidget.placed(app) && !hasConnectedWatch(app)) return@execute
            refresh(app)
            ensurePeriodic(app)
        }
    }

    /** The to-dos now, for the watch and the robot widget, which also hears that there was no answer. */
    internal fun refresh(app: Context) {
        if (!logic(app).refreshTodos(force = true)) RobotWidget.missed(app, logic(app).lastStatus)
    }

    /** The robot widget was placed, the phone started, or its last answer is old: a fresh one. */
    internal fun onWidget(context: Context, done: () -> Unit = {}) {
        val app = context.applicationContext
        WORKER.execute {
            try {
                refresh(app)
                ensurePeriodic(app)
            } finally {
                done()
            }
        }
    }

    /** The last robot widget is gone: the 15-minute refresh stays only for a watch. */
    internal fun onWidgetGone(context: Context) {
        val app = context.applicationContext
        WORKER.execute { if (!hasConnectedWatch(app)) cancelPeriodic(app) }
    }

    /** The app went to the background: what was done in it shows on the robot widget, once its last press is through. */
    @JvmStatic
    fun onLeft(context: Context) {
        val app = context.applicationContext
        if (RobotWidget.placed(app)) Handler(Looper.getMainLooper()).postDelayed({ WORKER.execute { refresh(app) } }, LEFT_MS)
    }

    private fun started(c: Context) = c.getSharedPreferences("wear_started", Context.MODE_PRIVATE)

    /** Whether the watch started this to-do's last run and says itself how it ended: this phone's notification then stays off the watch. */
    @JvmStatic
    fun startedOnWatch(context: Context, todoId: String): Boolean = started(context).getLong(todoId, 0L) > System.currentTimeMillis() - STARTED_MS

    /** Tells the watch how that run ended, in its notification's own words: once. False when the watch isn't there. Not on the main thread. */
    @JvmStatic
    fun tell(context: Context, todoId: String, title: String, body: String): Boolean {
        val bytes = JSONObject().put("id", todoId).put("title", title).put("body", body).toString().toByteArray(StandardCharsets.UTF_8)
        val told = watchNodeIds(context).count { node ->
            runCatching { Tasks.await(Wearable.getMessageClient(context).sendMessage(node, WearBridgeLogic.PATH_ENDED, bytes), TASK_TIMEOUT_SEC, TimeUnit.SECONDS) }.isSuccess
        } > 0
        val old = System.currentTimeMillis() - STARTED_MS
        started(context).edit().apply { for ((id, at) in started(context).all) if (told && id == todoId || (at as? Long ?: 0L) < old) remove(id) }.apply()
        return told
    }

    /** Called when the signed-in Machine dashboard loads in the phone app. */
    @JvmStatic
    fun onOpened(context: Context) {
        val app = context.applicationContext
        PhoneRecorder.finishLeft(app) // the phone's own recordings, watch or not
        RecordOffer.refresh(app, force = true)
        WORKER.execute {
            val l = logic(app)
            if (RobotWidget.placed(app)) {
                refresh(app)
                ensurePeriodic(app)
            }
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
        RecordOffer.clear(app)
        WORKER.execute {
            cancelPeriodic(app)
            logic(app).onSignedOut()
        }
    }

    /**
     * The 15-minute refresh (WearRefreshWorker), only while a paired watch has the app or the robot widget is on the home screen. WorkManager keeps it across
     * reboots and app updates, so the watch stays current without the phone app being opened. Kept as it is when it
     * runs already (KEEP).
     */
    internal fun ensurePeriodic(context: Context) {
        runCatching {
            val work = PeriodicWorkRequest.Builder(WearRefreshWorker::class.java, WearBridgeLogic.MIN_REFRESH_MS, TimeUnit.MILLISECONDS)
                .setConstraints(Constraints.Builder().setRequiredNetworkType(NetworkType.CONNECTED).build())
                .build()
            WorkManager.getInstance(context).enqueueUniquePeriodicWork(PERIODIC_WORK, ExistingPeriodicWorkPolicy.KEEP, work)
        }
        context.getSystemService(JobScheduler::class.java)?.cancel(OLD_PERIODIC_JOB) // app 22's JobScheduler one
    }

    internal fun cancelPeriodic(context: Context) {
        runCatching { WorkManager.getInstance(context).cancelUniqueWork(PERIODIC_WORK) }
        context.getSystemService(JobScheduler::class.java)?.cancel(OLD_PERIODIC_JOB)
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
            RobotWidget.told(context, snapshot.signedIn, snapshot.count, snapshot.preparing, snapshot.hat)
            val arr = JSONArray()
            for (item in snapshot.todos) {
                val obj = JSONObject()
                    .put("id", item.id)
                    .put("title", item.title)
                    .put("summary", item.summary)
                if (!item.due.isNullOrEmpty()) obj.put("due", item.due)
                if (item.lead.isNotEmpty()) obj.put("lead", item.lead).put("writes", item.writes)
                if (item.look != null) obj.put("look", item.look).put("step", item.step)
                arr.put(obj)
            }
            val request = PutDataMapRequest.create(WearBridgeLogic.DATA_TODOS).apply {
                dataMap.putBoolean("signed_in", snapshot.signedIn)
                dataMap.putInt("count", snapshot.count)
                dataMap.putInt("preparing", snapshot.preparing)
                dataMap.putBoolean("hat", snapshot.hat)
                dataMap.putString("todos_json", arr.toString())
                dataMap.putString("updated_at", snapshot.updatedAt)
                dataMap.putString("pairing", snapshot.pairing)
                dataMap.putBoolean("listen", snapshot.listen)
                snapshot.meetings?.let { meetings ->
                    val list = JSONArray()
                    for (m in meetings) list.put(JSONObject().put("title", m.title).put("at", m.at).put("end", m.end))
                    dataMap.putString("meetings_json", list.toString())
                }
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
