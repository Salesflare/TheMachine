package computer.themachine.app.wear

import android.app.PendingIntent
import android.content.Intent
import android.graphics.drawable.Icon
import androidx.wear.watchface.complications.data.MonochromaticImage
import androidx.wear.watchface.complications.data.ComplicationData
import androidx.wear.watchface.complications.data.ComplicationType
import androidx.wear.watchface.complications.data.PlainComplicationText
import androidx.wear.watchface.complications.data.RangedValueComplicationData
import androidx.wear.watchface.complications.datasource.ComplicationRequest
import androidx.wear.watchface.complications.datasource.SuspendingComplicationDataSourceService

/**
 * The little Machine's mood for our own watch face (mobile/android/watchface), which animates the mascot itself: the
 * mood as a number (RobotFace.Mood's order: 0 needs you, 1 preparing, 2 all done, 3 asleep) and the count of what
 * needs the owner as its text. Watch Face Format can pick an animation by a number, not by an image, hence this.
 * Updated only when the phone pushes; a tap opens Home.
 */
class RobotMoodComplicationService : SuspendingComplicationDataSourceService() {
    override fun getPreviewData(type: ComplicationType): ComplicationData? =
        build(type, WatchTodosState(count = 3, updatedAt = "preview"))

    override suspend fun onComplicationRequest(request: ComplicationRequest): ComplicationData? {
        WatchStore.init(applicationContext)
        PhoneBridge.refreshIfStale(applicationContext)
        return build(request.complicationType, WatchStore.currentTodos(applicationContext))
    }

    private fun build(type: ComplicationType, state: WatchTodosState): ComplicationData? {
        if (type != ComplicationType.RANGED_VALUE) return null
        val mood = RobotFace.mood(state)
        val text = if (mood == RobotFace.Mood.CALM) RobotFace.badgeText(state.count) else ""
        val desc = when (mood) {
            RobotFace.Mood.ASLEEP -> getString(if (!state.signedIn) R.string.sign_in_on_phone else R.string.todos_updating)
            RobotFace.Mood.HAPPY -> getString(R.string.robot_all_done)
            RobotFace.Mood.BUSY -> getString(R.string.robot_preparing)
            RobotFace.Mood.CALM -> resources.getQuantityString(R.plurals.robot_need_you, state.count, state.count)
        }
        val tap = PendingIntent.getActivity(
            this,
            203,
            Intent(this, MainActivity::class.java).apply {
                putExtra(MainActivity.EXTRA_ROUTE, MainActivity.ROUTE_HOME)
                addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP or Intent.FLAG_ACTIVITY_NEW_TASK)
            },
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )
        return RangedValueComplicationData.Builder(
            value = mood.ordinal.toFloat(),
            min = 0f,
            max = (RobotFace.Mood.values().size - 1).toFloat(),
            contentDescription = PlainComplicationText.Builder(desc).build(),
        )
            .setText(PlainComplicationText.Builder(text).build())
            // Other faces may show it too: the Machine icon and a short title keep it readable there.
            .setTitle(PlainComplicationText.Builder(getString(R.string.complication_label)).build())
            .setMonochromaticImage(MonochromaticImage.Builder(Icon.createWithResource(this, R.drawable.ic_machine_monochrome)).build())
            .setTapAction(tap)
            .build()
    }
}
