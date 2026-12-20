package computer.themachine.app.wear

import android.Manifest
import android.app.NotificationManager
import android.content.Intent
import androidx.core.app.NotificationCompat
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config

/**
 * Listen all day after an app update, a restart of the watch or the system ending it (ListenResume): the owner's
 * choice is kept, and only "on" brings it back, as one tap on a notification. Never after Pause or Stop.
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [34])
class ListenResumeTest {
    private val context = RuntimeEnvironment.getApplication()
    private val manager get() = context.getSystemService(NotificationManager::class.java)

    @Before
    fun setUp() {
        shadowOf(context).grantPermissions(Manifest.permission.POST_NOTIFICATIONS)
        WatchStore.init(context)
        WatchStore.updateTodos(context, WatchTodosState(listen = true))
        WatchStore.setListenState(ListenState.OFF)
        manager.cancelAll()
    }

    @Test
    fun onlyTheOwnersOnComesBack() {
        assertTrue(ListenResume.shouldResume(ListenResume.Choice.ON, offered = true, listening = false))
        assertFalse(ListenResume.shouldResume(ListenResume.Choice.PAUSED, offered = true, listening = false))
        assertFalse(ListenResume.shouldResume(ListenResume.Choice.OFF, offered = true, listening = false))
        // The Machine turned the experiment off, or it is listening already: nothing to bring back
        assertFalse(ListenResume.shouldResume(ListenResume.Choice.ON, offered = false, listening = false))
        assertFalse(ListenResume.shouldResume(ListenResume.Choice.ON, offered = true, listening = true))
    }

    @Test
    fun theChoiceIsKeptAndStartsOff() {
        context.getSharedPreferences("listen_choice", 0).edit().clear().commit()
        assertEquals(ListenResume.Choice.OFF, ListenResume.choice(context))
        ListenResume.setChoice(context, ListenResume.Choice.PAUSED)
        assertEquals(ListenResume.Choice.PAUSED, ListenResume.choice(context))
        ListenResume.setChoice(context, ListenResume.Choice.ON)
        assertEquals(ListenResume.Choice.ON, ListenResume.choice(context))
    }

    @Test
    fun anUpdateWhileListeningOffersOneTapToResume() {
        ListenResume.setChoice(context, ListenResume.Choice.ON)
        ListenRestartReceiver().onReceive(context, Intent(Intent.ACTION_MY_PACKAGE_REPLACED))
        val posted = shadowOf(manager).allNotifications
        assertEquals(1, posted.size)
        val note = posted.single()
        assertEquals(context.getString(R.string.listen_stopped_update), note.extras.getString(NotificationCompat.EXTRA_TITLE))
        assertEquals(context.getString(R.string.listen_tap_resume), note.extras.getString(NotificationCompat.EXTRA_TEXT))
        assertTrue(note.flags and android.app.Notification.FLAG_ONGOING_EVENT != 0)
        // The tap opens the app (in front, where Android allows the mic) with this install's launch key
        val opened = shadowOf(note.contentIntent).savedIntent
        assertEquals(MainActivity::class.java.name, opened.component?.className)
        assertEquals(MainActivity.ROUTE_LISTEN_RESUME, opened.getStringExtra(MainActivity.EXTRA_ROUTE))
        assertEquals(MainActivity.launchKey(context), opened.getStringExtra(MainActivity.EXTRA_LAUNCH_KEY))
        // A restart says so in its own words
        ListenRestartReceiver().onReceive(context, Intent(Intent.ACTION_BOOT_COMPLETED))
        assertEquals(
            context.getString(R.string.listen_stopped_restart),
            shadowOf(manager).allNotifications.single().extras.getString(NotificationCompat.EXTRA_TITLE),
        )
        ListenResume.clear(context)
        assertTrue(shadowOf(manager).allNotifications.isEmpty())
    }

    @Test
    fun pausedStoppedOrTurnedOffStaysQuiet() {
        for (choice in listOf(ListenResume.Choice.PAUSED, ListenResume.Choice.OFF)) {
            ListenResume.setChoice(context, choice)
            ListenRestartReceiver().onReceive(context, Intent(Intent.ACTION_MY_PACKAGE_REPLACED))
            ListenRestartReceiver().onReceive(context, Intent(Intent.ACTION_BOOT_COMPLETED))
            assertTrue(shadowOf(manager).allNotifications.isEmpty())
        }
        ListenResume.setChoice(context, ListenResume.Choice.ON)
        WatchStore.updateTodos(context, WatchTodosState(listen = false))
        ListenRestartReceiver().onReceive(context, Intent(Intent.ACTION_MY_PACKAGE_REPLACED))
        assertTrue(shadowOf(manager).allNotifications.isEmpty())
        // Another app's broadcast with some other action does nothing
        WatchStore.updateTodos(context, WatchTodosState(listen = true))
        ListenRestartReceiver().onReceive(context, Intent("some.other.ACTION"))
        assertTrue(shadowOf(manager).allNotifications.isEmpty())
    }
}
