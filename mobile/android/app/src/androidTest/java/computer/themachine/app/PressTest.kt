package computer.themachine.app

import android.accessibilityservice.AccessibilityService
import android.accessibilityservice.AccessibilityServiceInfo
import android.app.Notification
import android.app.NotificationManager
import android.app.job.JobScheduler
import android.content.Context
import android.graphics.Bitmap
import android.graphics.Rect
import android.os.Build
import android.os.ParcelFileDescriptor
import android.view.accessibility.AccessibilityNodeInfo
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.ByteArrayInputStream
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.IOException
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLConnection
import java.net.URLStreamHandler
import java.util.concurrent.CopyOnWriteArrayList
import org.json.JSONObject
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith

/**
 * A press on a notification's button, on an emulator without a sign-in: the app's own notification, tapped in the shade, and
 * Android's own job that sends it again. The Machine is a stand-in inside this test (every https address of the process),
 * which counts a decision's id once, as the real one does.
 */
@RunWith(AndroidJUnit4::class)
class PressTest {
    private val instrumentation = InstrumentationRegistry.getInstrumentation()
    private val context: Context = instrumentation.targetContext
    private val screen = instrumentation.uiAutomation
    /** One to-do per press: Android takes "Snoozed it" away after 4 seconds by the to-do's id, also a newer one with that id. */
    private var todo = ""
    private fun another() { todo = java.util.UUID.randomUUID().toString().replace("-", "").take(16) }

    private val notifications = context.getSystemService(NotificationManager::class.java)

    @Before
    fun signedInToTheStandIn() {
        val machine = MachinePushService.machine(context)
        check(machine == null || machine == MACHINE) { "Run on a fresh, signed-out test device" }
        StandIn.install()
        screen.serviceInfo = screen.serviceInfo.apply { flags = flags or AccessibilityServiceInfo.FLAG_RETRIEVE_INTERACTIVE_WINDOWS or AccessibilityServiceInfo.FLAG_INCLUDE_NOT_IMPORTANT_VIEWS }
        another()
        StandIn.reset()
        if (Build.VERSION.SDK_INT >= 33) screen.grantRuntimePermission(context.packageName, "android.permission.POST_NOTIFICATIONS")
        context.getSharedPreferences("machine_shell", Context.MODE_PRIVATE).edit().putString("machine", MACHINE).commit()
        NoticePress.forget(context)
        notifications.cancelAll()
    }

    @After
    fun clean() {
        screen.performGlobalAction(AccessibilityService.GLOBAL_ACTION_HOME)
        NoticePress.forget(context)
        notifications.cancelAll()
        context.getSharedPreferences("machine_shell", Context.MODE_PRIVATE).edit().remove("machine").commit()
    }

    @Test
    fun aLostAnswerIsSentAgainByAndroidsJobAndCountsOnce() {
        StandIn.mode = StandIn.Mode.LOSES_THE_ANSWER
        show()
        tap("Mark done")
        waitFor("the waiting line", 45) { line() == context.getString(R.string.press_waiting) }
        shade()
        picture("waiting")
        assertTrue("it tried more than once: ${StandIn.keys}", StandIn.keys.size > 1)
        assertEquals("notify-", StandIn.keys.first().take(7))
        assertEquals("the Machine had it from the first try on", 1, StandIn.decided.size)
        val job = checkNotNull(job()) { "a job waits" }

        StandIn.mode = StandIn.Mode.ANSWERS
        shell("cmd jobscheduler run -f ${context.packageName} $job")
        waitFor("it isn't kept any more", 30) { NoticePress.waiting(context, todo) == null }
        waitFor("what happened", 10) { line() == "Marked it done" }
        picture("done")
        assertEquals("one press, one key", 1, StandIn.keys.toSet().size)
        assertEquals("counted once", 1, StandIn.decided.size)
        assertNull("no job is left", job())
        assertFalse("never said it was lost", StandIn.lines.contains(FAILED))
    }

    @Test
    fun everyButtonIsKeptAndGoesWhenTheAppWakes() {
        for ((button, choice, event) in listOf(Triple("Do it", "accept", "Preparing it"), Triple("Snooze", "snooze", "Snoozed it"), Triple("Mark done", "complete", "Marked it done"))) {
            StandIn.reset()
            notifications.cancelAll()
            another()
            StandIn.mode = StandIn.Mode.DOES_NOT_ANSWER
            show()
            tap(button)
            waitFor("$button waits", 45) { line() == context.getString(R.string.press_waiting) }
            shade()
            picture("waiting-" + choice)
            assertEquals(0, StandIn.decided.size)
            StandIn.mode = StandIn.Mode.ANSWERS
            NoticePress.flush(context)  // what opening the app and a push do
            waitFor("$button went through", 30) { NoticePress.waiting(context, todo) == null && line() == event }
            assertTrue("Android didn't have to stop the app", StandIn.keys.size > 1)
            assertEquals(choice, StandIn.decided.values.single().getString("choice"))
            assertEquals(1, StandIn.keys.toSet().size)
        }
    }

    @Test
    fun onlyAPressThatMeansNothingAnyMoreIsGivenUp() {
        keep("snooze2h", System.currentTimeMillis() - 2 * HOUR - 1000)
        assertTrue(NoticePress.send(context, todo, 0))
        waitFor("it says so", 5) { line() == FAILED }
        assertTrue("and nothing was sent", StandIn.keys.isEmpty())
        assertNull(NoticePress.waiting(context, todo))
    }

    @Test
    fun aSnoozeSentLateEndsTwoHoursAfterThePress() {
        val at = System.currentTimeMillis() - HOUR
        keep("snooze2h", at)
        assertTrue(NoticePress.send(context, todo, 0))
        val sent = StandIn.decided.values.single()
        assertEquals(PushText.pressUntil("snooze2h", at, at + HOUR), sent.getString("snoozed_until"))
        assertFalse(sent.has("snooze_option"))
    }

    @Test
    fun theMachinesNoIsSaidInItsOwnWords() {
        StandIn.mode = StandIn.Mode.SAYS_NO
        keep("prepare", System.currentTimeMillis())
        assertTrue(NoticePress.send(context, todo, 0))
        waitFor("its words", 5) { line() == "Open the to-do to do this." }
        assertNull(NoticePress.waiting(context, todo))
    }

    @Test
    fun aNewerPressTakesTheOlderOnesPlaceAndAnotherMachineGetsNone() {
        keep("snooze", System.currentTimeMillis())
        val done = keep("done", System.currentTimeMillis())
        assertTrue(NoticePress.send(context, todo, 0))
        assertEquals(listOf(done.key), StandIn.keys.toList())
        StandIn.reset()
        keep("done", System.currentTimeMillis(), "https://other.app.themachine.computer/")
        assertTrue(NoticePress.send(context, todo, 0))
        assertTrue(StandIn.keys.isEmpty())
        assertNull(NoticePress.waiting(context, todo))
    }

    private fun keep(action: String, at: Long, machine: String = MACHINE) = NoticePress.Press().also {
        it.tag = todo
        it.action = action
        it.key = "notify-" + java.util.UUID.randomUUID()
        it.at = at
        it.machine = machine
        it.title = TITLE
        it.event = "Snoozed it"
        it.failed = FAILED
        assertTrue(NoticePress.keep(context, it))
    }

    private fun show() {
        MachinePushService.show(context, mapOf("kind" to "todo", "state" to "", "tag" to todo, "title" to "New to-do", "body" to "A to-do is waiting", "fetch" to "1"))
        waitFor("the notification", 10) { notifications.activeNotifications.any { it.tag == todo } }
    }

    private fun line(): String? = notifications.activeNotifications.firstOrNull { it.tag == todo }?.notification?.extras?.getCharSequence(Notification.EXTRA_TEXT)?.toString()
        ?.also { if (StandIn.lines.lastOrNull() != it) StandIn.lines.add(it) }

    private fun job(): Int? = context.getSystemService(JobScheduler::class.java).allPendingJobs.firstOrNull { it.service.className.endsWith("NoticePress") }?.id

    /** A real tap in the notification shade; again when it did nothing (the shade closed, or was still moving). */
    private fun tap(label: String) {
        for (turn in 1..4) {
            val spot = button(label)
            shell("input tap ${spot.centerX()} ${spot.centerY()}")
            val end = System.currentTimeMillis() + 3000
            while (System.currentTimeMillis() < end) {
                if (NoticePress.waiting(context, todo) != null) return
                Thread.sleep(100)
            }
            picture("no-tap-$turn-" + label.lowercase().replace(' ', '-'))
        }
        throw AssertionError("the tap on $label did nothing")
    }

    private fun shade() {
        shell("cmd statusbar expand-notifications")
        Thread.sleep(1500)  // it slides in
    }

    private fun button(label: String): Rect {
        var at: Rect? = null
        var opened = 0L
        try {
            waitFor("the $label button in the shade", 40) {
                if (System.currentTimeMillis() - opened > 8000) {
                    shade()
                    opened = System.currentTimeMillis()
                }
                val seen = place(label)
                Thread.sleep(300)
                at = seen.takeIf { it != null && it == place(label) }  // it stands still
                at != null
            }
        } finally {
            picture("shade-" + label.lowercase().replace(' ', '-'))
        }
        return at!!
    }

    private fun place(label: String) =
        (screen.windows.mapNotNull { it.root } + listOfNotNull(screen.rootInActiveWindow)).firstNotNullOfOrNull { find(it, label) }

    private fun find(node: AccessibilityNodeInfo, label: String): Rect? {
        if (node.isVisibleToUser && label.equals(node.text?.toString() ?: node.contentDescription?.toString(), ignoreCase = true)) {
            return Rect().also { node.getBoundsInScreen(it) }.takeIf { !it.isEmpty }
        }
        for (i in 0 until node.childCount) node.getChild(i)?.let { child -> find(child, label)?.let { return it } }
        return null
    }

    private fun picture(name: String) {
        val dir = File(context.getExternalFilesDir(null), "press").apply { mkdirs() }
        screen.takeScreenshot()?.let { shot -> File(dir, "$name.png").outputStream().use { shot.compress(Bitmap.CompressFormat.PNG, 100, it) } }
    }

    private fun shell(command: String): String =
        ParcelFileDescriptor.AutoCloseInputStream(screen.executeShellCommand(command)).use { it.readBytes().decodeToString() }

    private fun waitFor(what: String, seconds: Int, ok: () -> Boolean) {
        val end = System.currentTimeMillis() + seconds * 1000L
        while (!ok()) {
            if (System.currentTimeMillis() > end) throw AssertionError("not there after $seconds s: $what; the line is ${line()}, sent ${StandIn.keys}")
            Thread.sleep(200)
        }
    }

    private object StandIn {
        enum class Mode { ANSWERS, LOSES_THE_ANSWER, DOES_NOT_ANSWER, SAYS_NO }

        @Volatile var mode = Mode.ANSWERS
        val keys = CopyOnWriteArrayList<String>()  // every try
        val decided = java.util.concurrent.ConcurrentHashMap<String, JSONObject>()  // what counted, by its id
        val lines = CopyOnWriteArrayList<String>()  // what the notification said
        private var installed = false

        fun reset() {
            mode = Mode.ANSWERS
            keys.clear()
            decided.clear()
            lines.clear()
        }

        fun install() {
            if (installed) return
            installed = true
            URL.setURLStreamHandlerFactory { protocol -> if (protocol == "https") Handler() else null }
        }

        private class Handler : URLStreamHandler() {
            override fun openConnection(u: URL): URLConnection = Connection(u)
        }

        private class Connection(u: URL) : HttpURLConnection(u) {
            private val sent = ByteArrayOutputStream()
            private val reply: Pair<Int, String> by lazy { answer(url, sent.toString("UTF-8")) }

            override fun connect() = Unit
            override fun disconnect() = Unit
            override fun usingProxy() = false
            override fun getOutputStream() = sent
            override fun getResponseCode() = reply.first
            override fun getInputStream() = ByteArrayInputStream(reply.second.toByteArray())
            override fun getErrorStream() = ByteArrayInputStream(reply.second.toByteArray())
        }

        private fun answer(url: URL, body: String): Pair<Int, String> {
            if (url.host != URL(MACHINE).host) throw IOException("only the stand-in")
            return when (url.path) {
                "/api/notice" -> 200 to """{"title":"$TITLE","body":"Send to Sam: Tuesday works","actions":["prepare","snooze2h","done"],
                    "labels":{"prepare":"Do it","snooze2h":"Snooze","done":"Mark done"},
                    "events":{"prepare":"Preparing it","snooze2h":"Snoozed it","done":"Marked it done","failed":"$FAILED"}}"""
                "/api/session" -> 200 to """{"csrf":"made-up"}"""
                "/api/action" -> {
                    val args = JSONObject(body).getJSONObject("args")
                    val key = args.getString("decision_id")
                    keys.add(key)
                    if (mode == Mode.DOES_NOT_ANSWER) {
                        Thread.sleep(12_000)  // longer than Android lets a button's work take
                        throw IOException("no answer")
                    }
                    if (mode == Mode.SAYS_NO) return 400 to """{"error":"Open the to-do to do this."}"""
                    val again = decided.putIfAbsent(key, args) != null
                    if (mode == Mode.LOSES_THE_ANSWER) throw IOException("the answer got lost")
                    200 to """{"duplicate":$again}"""
                }
                else -> 404 to "{}"
            }
        }
    }

    private companion object {
        const val MACHINE = "https://walk.app.themachine.computer/"
        const val TITLE = "Pick a time with Sam"
        const val FAILED = "Couldn’t reach your Machine. Open the app to try again."
        const val HOUR = 3_600_000L
    }
}
