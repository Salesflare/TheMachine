package computer.themachine.app.wear

import android.app.PendingIntent
import android.content.Intent
import android.graphics.drawable.Icon
import androidx.wear.watchface.complications.data.ComplicationData
import androidx.wear.watchface.complications.data.ComplicationType
import androidx.wear.watchface.complications.data.PhotoImageComplicationData
import androidx.wear.watchface.complications.data.PlainComplicationText
import androidx.wear.watchface.complications.data.SmallImage
import androidx.wear.watchface.complications.data.SmallImageComplicationData
import androidx.wear.watchface.complications.data.SmallImageType
import androidx.wear.watchface.complications.datasource.ComplicationRequest
import androidx.wear.watchface.complications.datasource.SuspendingComplicationDataSourceService

/**
 * The little Machine on a watch face (our own Machine watch face uses it by default): the mascot in its mood's pose
 * with the count of what needs the owner, as a small image or a photo slot. Always-on screens get its gray line art.
 * Updated only when the phone pushes (UPDATE_PERIOD_SECONDS 0 in the manifest); a tap opens Home.
 */
class RobotComplicationService : SuspendingComplicationDataSourceService() {
    override fun getPreviewData(type: ComplicationType): ComplicationData? =
        build(type, WatchTodosState(count = 3, updatedAt = "preview"))

    override suspend fun onComplicationRequest(request: ComplicationRequest): ComplicationData? {
        WatchStore.init(applicationContext)
        PhoneBridge.refreshIfStale(applicationContext)
        return build(request.complicationType, WatchStore.currentTodos(applicationContext))
    }

    private fun build(type: ComplicationType, state: WatchTodosState): ComplicationData? {
        val mood = RobotFace.mood(state)
        val count = if (mood == RobotFace.Mood.CALM) state.count else 0
        val desc = PlainComplicationText.Builder(
            when (mood) {
                RobotFace.Mood.ASLEEP -> getString(if (!state.signedIn) R.string.sign_in_on_phone else R.string.todos_updating)
                RobotFace.Mood.HAPPY -> getString(R.string.robot_all_done)
                RobotFace.Mood.BUSY -> getString(R.string.robot_preparing)
                RobotFace.Mood.CALM -> resources.getQuantityString(R.plurals.robot_need_you, state.count, state.count)
            },
        ).build()
        val tap = PendingIntent.getActivity(
            this,
            202,
            Intent(this, MainActivity::class.java).apply {
                putExtra(MainActivity.EXTRA_ROUTE, MainActivity.ROUTE_HOME)
                addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP or Intent.FLAG_ACTIVITY_NEW_TASK)
            },
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )
        val image = Icon.createWithBitmap(RobotFace.picture(this, mood, count, IMAGE_PX))
        val ambient = Icon.createWithBitmap(RobotFace.ambient(this, mood, count, IMAGE_PX))
        return when (type) {
            ComplicationType.SMALL_IMAGE -> SmallImageComplicationData.Builder(
                smallImage = SmallImage.Builder(image, SmallImageType.PHOTO).setAmbientImage(ambient).build(),
                contentDescription = desc,
            ).setTapAction(tap).build()

            ComplicationType.PHOTO_IMAGE -> PhotoImageComplicationData.Builder(photoImage = image, contentDescription = desc)
                .setTapAction(tap)
                .build()

            else -> null
        }
    }

    companion object {
        private const val IMAGE_PX = 192
    }
}
