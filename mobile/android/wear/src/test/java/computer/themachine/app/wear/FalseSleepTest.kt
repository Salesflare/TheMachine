package computer.themachine.app.wear

import android.app.AlarmManager
import android.app.Application
import android.content.Context
import android.content.ContextWrapper
import android.os.SystemClock
import java.io.File
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import kotlin.concurrent.thread
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config

/** The robot sleeps only when the phone really is signed out or never answered, and a false sleep mends itself. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [34])
class FalseSleepTest {
    private val context: Application get() = RuntimeEnvironment.getApplication()
    private val now = "2026-12-14T13:02:00+00:00"

    private fun mood() = RobotFace.mood(WatchStore.currentTodos(context))

    /** WatchStore as a new process finds it. */
    private fun coldStart() {
        for ((name, value) in listOf("appContext" to null, "loaded" to false, "rawTodos" to WatchTodosState())) {
            WatchStore::class.java.getDeclaredField(name).apply { isAccessible = true }.set(WatchStore, value)
        }
        val todos = WatchStore::class.java.getDeclaredField("_todos").apply { isAccessible = true }.get(WatchStore)
        @Suppress("UNCHECKED_CAST")
        (todos as kotlinx.coroutines.flow.MutableStateFlow<WatchTodosState>).value = WatchTodosState()
    }

    private fun push(signedIn: Boolean, count: Int, updatedAt: String) =
        PhoneBridge.applyTodosDataMap(context, signedIn, count, "[]", updatedAt, "0123456789abcdef")

    @Test
    fun `a face that asks while the stored to-dos still load waits for them`() {
        push(signedIn = true, count = 3, updatedAt = now)
        coldStart()
        val loading = CountDownLatch(1)
        val go = CountDownLatch(1)
        val slow = object : ContextWrapper(context) {
            override fun getApplicationContext(): Context = this
            override fun getNoBackupFilesDir(): File {
                loading.countDown()
                go.await(5, TimeUnit.SECONDS)
                return super.getNoBackupFilesDir()
            }
        }
        val listener = thread { WatchStore.init(slow) } // a push or the phone coming near starts the process
        assertTrue(loading.await(5, TimeUnit.SECONDS))
        var seen: RobotFace.Mood? = null
        val face = thread { seen = mood() } // and the face asks at the same moment
        face.join(300)
        go.countDown()
        listener.join(5000)
        face.join(5000)
        assertEquals(RobotFace.Mood.CALM, seen)
    }

    @Test
    fun `a push without the Machine's time keeps what the watch knows, a sign-out does not`() {
        push(signedIn = true, count = 3, updatedAt = now)
        push(signedIn = true, count = 0, updatedAt = "")
        assertEquals(RobotFace.Mood.CALM, mood())
        push(signedIn = false, count = 0, updatedAt = "")
        assertEquals(RobotFace.Mood.ASLEEP, mood())
    }

    @Test
    fun `only the owner's phone signs the watch out`() {
        assertTrue(PhoneBridge.fromOwnersPhone(context, "phone", signedIn = false)) // none known yet
        assertTrue(PhoneBridge.fromOwnersPhone(context, "phone", signedIn = true))
        assertFalse(PhoneBridge.fromOwnersPhone(context, "old-phone", signedIn = false))
        assertTrue(PhoneBridge.fromOwnersPhone(context, "phone", signedIn = false))
        assertTrue(PhoneBridge.fromOwnersPhone(context, "new-phone", signedIn = true))
        assertFalse(PhoneBridge.fromOwnersPhone(context, "phone", signedIn = false))
    }

    @Test
    fun `asleep asks again, less and less often, without waking the watch, until it is awake`() {
        val alarms = shadowOf(context.getSystemService(AlarmManager::class.java))
        for (minutes in listOf(1L, 2L, 5L, 15L, 15L)) {
            repeat(3) { PhoneBridge.retryWhileAsleep(context, asleep = true) } // the face, a tile, the app: one retry
            val alarm = alarms.scheduledAlarms.single()
            assertEquals(AlarmManager.ELAPSED_REALTIME, alarm.type) // not the wakeup kind
            assertEquals(minutes, TimeUnit.MILLISECONDS.toMinutes(alarm.triggerAtTime - SystemClock.elapsedRealtime()))
            alarm.operation!!.send() // it fires
        }
        PhoneBridge.retryWhileAsleep(context, asleep = true)
        PhoneBridge.retryWhileAsleep(context, asleep = false)
        assertNull(alarms.peekNextScheduledAlarm())
        PhoneBridge.retryWhileAsleep(context, asleep = true) // the next time starts at a minute again
        assertEquals(1L, TimeUnit.MILLISECONDS.toMinutes(alarms.scheduledAlarms.single().triggerAtTime - SystemClock.elapsedRealtime()))
    }
}
