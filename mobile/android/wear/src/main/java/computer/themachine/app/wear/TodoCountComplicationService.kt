package computer.themachine.app.wear

import android.app.PendingIntent
import android.content.Intent
import android.graphics.drawable.Icon
import androidx.wear.watchface.complications.data.ComplicationData
import androidx.wear.watchface.complications.data.ComplicationType
import androidx.wear.watchface.complications.data.LongTextComplicationData
import androidx.wear.watchface.complications.data.MonochromaticImage
import androidx.wear.watchface.complications.data.PlainComplicationText
import androidx.wear.watchface.complications.data.RangedValueComplicationData
import androidx.wear.watchface.complications.data.ShortTextComplicationData
import androidx.wear.watchface.complications.data.SmallImage
import androidx.wear.watchface.complications.data.SmallImageComplicationData
import androidx.wear.watchface.complications.data.SmallImageType
import androidx.wear.watchface.complications.datasource.ComplicationRequest
import androidx.wear.watchface.complications.datasource.SuspendingComplicationDataSourceService
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

/**
 * Watch face complication displaying the count of "For you" to-dos from the Machine. A tap opens the app's Home.
 * Updated purely via DataClient pushes from the phone (UPDATE_PERIOD_SECONDS = 0 in manifest).
 */
class TodoCountComplicationService : SuspendingComplicationDataSourceService() {
    override fun getPreviewData(type: ComplicationType): ComplicationData? =
        buildData(type, count = 3, signedIn = true, mood = RobotFace.Mood.CALM)

    override suspend fun onComplicationRequest(request: ComplicationRequest): ComplicationData? {
        WatchStore.init(applicationContext)
        PhoneBridge.refreshIfStale(applicationContext) // the watch face asks: fresh ones from the phone when these are stale
        if (RobotFace.mood(WatchStore.currentTodos(applicationContext)) == RobotFace.Mood.ASLEEP) {
            withContext(Dispatchers.IO) { PhoneBridge.readCachedDataItem(applicationContext, timeoutSec = 3) }
        }
        val state = WatchStore.currentTodos(applicationContext)
        PhoneBridge.retryWhileAsleep(applicationContext, RobotFace.mood(state) == RobotFace.Mood.ASLEEP)
        return buildData(request.complicationType, state.count, state.signedIn, RobotFace.mood(state), state.updating)
    }

    private fun buildData(
        type: ComplicationType,
        count: Int,
        signedIn: Boolean,
        mood: RobotFace.Mood,
        updating: Boolean = false,
    ): ComplicationData? {
        val countText = WatchProtocol.formatComplicationCount(count, signedIn, updating)
        val label = getString(R.string.complication_label)
        val desc = if (!signedIn) {
            getString(R.string.sign_in_on_phone)
        } else if (updating) {
            getString(R.string.todos_updating)
        } else if (count == 0) {
            getString(R.string.complication_empty)
        } else {
            "$count $label"
        }
        val icon = MonochromaticImage.Builder(Icon.createWithResource(this, R.drawable.ic_machine_monochrome)).build()
        val tapIntent = PendingIntent.getActivity(
            this,
            201,
            Intent(this, MainActivity::class.java).apply {
                putExtra(MainActivity.EXTRA_ROUTE, MainActivity.ROUTE_HOME) // Home: the owner picks what to do there
                addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP or Intent.FLAG_ACTIVITY_NEW_TASK)
            },
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )

        return when (type) {
            ComplicationType.SHORT_TEXT -> ShortTextComplicationData.Builder(
                text = PlainComplicationText.Builder(countText).build(),
                contentDescription = PlainComplicationText.Builder(desc).build(),
            )
                .setTitle(PlainComplicationText.Builder(label).build())
                .setMonochromaticImage(icon)
                .setTapAction(tapIntent)
                .build()

            ComplicationType.LONG_TEXT -> LongTextComplicationData.Builder(
                text = PlainComplicationText.Builder(desc).build(),
                contentDescription = PlainComplicationText.Builder(desc).build(),
            )
                .setTitle(PlainComplicationText.Builder(getString(R.string.app_name)).build())
                .setMonochromaticImage(icon)
                .setTapAction(tapIntent)
                .build()

            ComplicationType.RANGED_VALUE -> RangedValueComplicationData.Builder(
                value = count.coerceIn(0, 10).toFloat(),
                min = 0f,
                max = moodMax(mood),
                contentDescription = PlainComplicationText.Builder(desc).build(),
            )
                .setText(PlainComplicationText.Builder(countText).build())
                .setTitle(PlainComplicationText.Builder(label).build())
                .setMonochromaticImage(icon)
                .setTapAction(tapIntent)
                .build()

            ComplicationType.SMALL_IMAGE -> SmallImageComplicationData.Builder(
                smallImage = SmallImage.Builder(
                    Icon.createWithResource(this, R.drawable.ic_machine_monochrome),
                    SmallImageType.ICON,
                ).build(),
                contentDescription = PlainComplicationText.Builder(desc).build(),
            )
                .setTapAction(tapIntent)
                .build()

            else -> null
        }
    }

    companion object {
        /**
         * The Machine watch face picks the little Machine's animation by a number, and Watch Face Format reads only
         * the complication's fields: the mood (RobotFace.Mood's order: 0 needs you, 1 preparing, 2 all done, 3 asleep)
         * rides in the ranged value's max as hundredths above 10. Other faces see a ring of 0-10 to-dos, off by at most
         * 0.3%.
         */
        fun moodMax(mood: RobotFace.Mood): Float = 10f + mood.ordinal / 100f
    }
}
