package computer.themachine.app.wear

import androidx.wear.protolayout.ActionBuilders
import androidx.wear.protolayout.ColorBuilders.argb
import androidx.wear.protolayout.DimensionBuilders.dp
import androidx.wear.protolayout.DimensionBuilders.expand
import androidx.wear.protolayout.DimensionBuilders.sp
import androidx.wear.protolayout.LayoutElementBuilders
import androidx.wear.protolayout.ModifiersBuilders
import androidx.wear.protolayout.ResourceBuilders
import androidx.wear.protolayout.TimelineBuilders
import androidx.wear.tiles.RequestBuilders
import androidx.wear.tiles.TileBuilders
import androidx.wear.tiles.TileService
import com.google.common.util.concurrent.Futures
import com.google.common.util.concurrent.ListenableFuture

/**
 * The little Machine tile: the robot (RobotFace) with its mood, and one calm line under it: how many to-dos need the
 * owner, that it is preparing, or all done. A tap opens Home. Redrawn only when the phone pushes (no polling, no
 * animation); the image's version is its mood and count, so the watch fetches a new one only when either changed.
 */
class RobotTileService : TileService() {
    override fun onTileRequest(requestParams: RequestBuilders.TileRequest): ListenableFuture<TileBuilders.Tile> {
        WatchStore.init(applicationContext)
        PhoneBridge.refreshIfStale(applicationContext)
        val state = WatchStore.currentTodos(applicationContext)
        val mood = RobotFace.mood(state)
        val column = LayoutElementBuilders.Column.Builder()
            .setWidth(expand())
            .setHorizontalAlignment(LayoutElementBuilders.HORIZONTAL_ALIGN_CENTER)
            .addContent(
                LayoutElementBuilders.Image.Builder()
                    .setResourceId(IMAGE_ID)
                    .setWidth(dp(ROBOT_DP))
                    .setHeight(dp(ROBOT_DP))
                    .build(),
            )
            .addContent(LayoutElementBuilders.Spacer.Builder().setHeight(dp(6f)).build())
            .addContent(
                LayoutElementBuilders.Text.Builder()
                    .setText(line(state, mood))
                    .setMaxLines(2)
                    .setMultilineAlignment(LayoutElementBuilders.TEXT_ALIGN_CENTER)
                    .setFontStyle(
                        LayoutElementBuilders.FontStyle.Builder()
                            .setSize(sp(14f))
                            .setColor(argb(if (mood == RobotFace.Mood.CALM) TalkTileService.COLOR_ON_SURFACE else TalkTileService.COLOR_ON_SURFACE_DIM))
                            .build(),
                    )
                    .build(),
            )
        val root = LayoutElementBuilders.Box.Builder()
            .setWidth(expand())
            .setHeight(expand())
            .setHorizontalAlignment(LayoutElementBuilders.HORIZONTAL_ALIGN_CENTER)
            .setVerticalAlignment(LayoutElementBuilders.VERTICAL_ALIGN_CENTER)
            .setModifiers(
                ModifiersBuilders.Modifiers.Builder()
                    .setBackground(ModifiersBuilders.Background.Builder().setColor(argb(TalkTileService.COLOR_BG)).build())
                    .setClickable(ModifiersBuilders.Clickable.Builder().setId("robot_home").setOnClick(openHome()).build())
                    .build(),
            )
            .addContent(column.build())
            .build()
        val tile = TileBuilders.Tile.Builder()
            .setResourcesVersion(version(mood, state.count))
            .setFreshnessIntervalMillis(0L)
            .setTileTimeline(
                TimelineBuilders.Timeline.Builder()
                    .addTimelineEntry(
                        TimelineBuilders.TimelineEntry.Builder()
                            .setLayout(LayoutElementBuilders.Layout.Builder().setRoot(root).build())
                            .build(),
                    )
                    .build(),
            )
            .build()
        return Futures.immediateFuture(tile)
    }

    override fun onTileResourcesRequest(requestParams: RequestBuilders.ResourcesRequest): ListenableFuture<ResourceBuilders.Resources> {
        WatchStore.init(applicationContext)
        val state = WatchStore.currentTodos(applicationContext)
        val mood = RobotFace.mood(state)
        val px = (ROBOT_DP * resources.displayMetrics.density).toInt().coerceIn(64, 320)
        val png = RobotFace.png(RobotFace.draw(px, mood, state.count))
        return Futures.immediateFuture(
            ResourceBuilders.Resources.Builder()
                .setVersion(version(mood, state.count))
                .addIdToImageMapping(
                    IMAGE_ID,
                    ResourceBuilders.ImageResource.Builder()
                        .setInlineResource(
                            ResourceBuilders.InlineImageResource.Builder()
                                .setData(png)
                                .setWidthPx(px)
                                .setHeightPx(px)
                                .setFormat(ResourceBuilders.IMAGE_FORMAT_UNDEFINED)
                                .build(),
                        )
                        .build(),
                )
                .build(),
        )
    }

    private fun line(state: WatchTodosState, mood: RobotFace.Mood): String = when (mood) {
        RobotFace.Mood.ASLEEP -> getString(if (!state.signedIn) R.string.sign_in_on_phone else R.string.todos_updating)
        RobotFace.Mood.HAPPY -> getString(R.string.robot_all_done)
        RobotFace.Mood.BUSY -> getString(R.string.robot_preparing)
        RobotFace.Mood.CALM -> resources.getQuantityString(R.plurals.robot_need_you, state.count, state.count)
    }

    private fun openHome(): ActionBuilders.LaunchAction =
        ActionBuilders.LaunchAction.Builder()
            .setAndroidActivity(
                ActionBuilders.AndroidActivity.Builder()
                    .setPackageName(packageName)
                    .setClassName(MainActivity::class.java.name)
                    .addKeyToExtraMapping(
                        MainActivity.EXTRA_ROUTE,
                        ActionBuilders.AndroidStringExtra.Builder().setValue(MainActivity.ROUTE_HOME).build(),
                    )
                    .build(),
            )
            .build()

    companion object {
        private const val IMAGE_ID = "robot"
        private const val ROBOT_DP = 96f

        fun version(mood: RobotFace.Mood, count: Int): String = "${mood.name.lowercase()}-${count.coerceAtMost(100)}"
    }
}
