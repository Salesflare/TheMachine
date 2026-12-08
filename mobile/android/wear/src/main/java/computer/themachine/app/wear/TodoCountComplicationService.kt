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

/**
 * Watch face complication displaying the count of "For you" to-dos from the Machine. A tap opens the app's Home.
 * Updated purely via DataClient pushes from the phone (UPDATE_PERIOD_SECONDS = 0 in manifest).
 */
class TodoCountComplicationService : SuspendingComplicationDataSourceService() {
    override fun getPreviewData(type: ComplicationType): ComplicationData? = buildData(type, count = 3, signedIn = true)

    override suspend fun onComplicationRequest(request: ComplicationRequest): ComplicationData? {
        WatchStore.init(applicationContext)
        PhoneBridge.refreshIfStale(applicationContext) // the watch face asks: fresh ones from the phone when these are stale
        val state = WatchStore.currentTodos(applicationContext)
        return buildData(request.complicationType, state.count, state.signedIn, state.updating)
    }

    private fun buildData(type: ComplicationType, count: Int, signedIn: Boolean, updating: Boolean = false): ComplicationData? {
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
                max = 10f,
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
}
