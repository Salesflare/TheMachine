package computer.themachine.app.wear

import androidx.wear.protolayout.ActionBuilders
import androidx.wear.protolayout.ColorBuilders.argb
import androidx.wear.protolayout.DimensionBuilders
import androidx.wear.protolayout.DimensionBuilders.dp
import androidx.wear.protolayout.DimensionBuilders.expand
import androidx.wear.protolayout.DimensionBuilders.sp
import androidx.wear.protolayout.LayoutElementBuilders
import androidx.wear.protolayout.ModifiersBuilders
import androidx.wear.protolayout.ResourceBuilders
import androidx.wear.protolayout.TimelineBuilders
import androidx.wear.protolayout.TypeBuilders
import androidx.wear.protolayout.expression.AnimationParameterBuilders.AnimationParameters
import androidx.wear.protolayout.expression.AnimationParameterBuilders.AnimationSpec
import androidx.wear.protolayout.expression.AnimationParameterBuilders.REPEAT_MODE_REVERSE
import androidx.wear.protolayout.expression.AnimationParameterBuilders.Repeatable
import androidx.wear.protolayout.expression.DynamicBuilders.DynamicFloat
import androidx.wear.tiles.RequestBuilders
import androidx.wear.tiles.TileBuilders
import androidx.wear.tiles.TileService
import com.google.common.util.concurrent.Futures
import com.google.common.util.concurrent.ListenableFuture

/**
 * The little Machine tile: the mascot in its mood's pose (RobotFace) filling the round screen, the count on its
 * shoulder, and one calm line under it. While the tile is on screen it bobs gently and, when waving, blinks now and
 * then; the watch runs those animations only while the tile is visible (never in ambient or in the background), and
 * older watches show it still. The poses are app images, so a new mood costs no drawing. A tap opens Home.
 */
class RobotTileService : TileService() {
    override fun onTileRequest(requestParams: RequestBuilders.TileRequest): ListenableFuture<TileBuilders.Tile> {
        WatchStore.init(applicationContext)
        PhoneBridge.refreshIfStale(applicationContext)
        val state = WatchStore.currentTodos(applicationContext)
        val mood = RobotFace.mood(state)
        val pose = RobotFace.tilePose(state)

        val robot = LayoutElementBuilders.Box.Builder()
            .setWidth(dp(ROBOT_DP))
            .setHeight(dp(ROBOT_DP))
            .addContent(image(POSE_ID, null))
        if (RobotFace.blink(pose) != null) robot.addContent(image(BLINK_ID, blinkOpacity()))
        if ((mood == RobotFace.Mood.CALM || mood == RobotFace.Mood.BUSY) && state.count > 0) {
            robot.addContent(
                LayoutElementBuilders.Box.Builder()
                    .setWidth(expand())
                    .setHeight(expand())
                    .setHorizontalAlignment(LayoutElementBuilders.HORIZONTAL_ALIGN_END)
                    .setVerticalAlignment(LayoutElementBuilders.VERTICAL_ALIGN_TOP)
                    .addContent(badge(RobotFace.badgeText(state.count)))
                    .build(),
            )
        }
        val bobbing = LayoutElementBuilders.Box.Builder()
            .setModifiers(
                ModifiersBuilders.Modifiers.Builder()
                    .setTransformation(
                        ModifiersBuilders.Transformation.Builder()
                            .setTranslationY(
                                DimensionBuilders.DpProp.Builder(0f)
                                    .setDynamicValue(DynamicFloat.animate(0f, -BOB_DP, bob()))
                                    .build(),
                            )
                            .build(),
                    )
                    .build(),
            )
            .addContent(robot.build())
            .build()

        val column = LayoutElementBuilders.Column.Builder()
            .setWidth(expand())
            .setHorizontalAlignment(LayoutElementBuilders.HORIZONTAL_ALIGN_CENTER)
            .addContent(bobbing)
            .addContent(LayoutElementBuilders.Spacer.Builder().setHeight(dp(2f)).build())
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
            .setResourcesVersion(pose.name.lowercase())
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
        val mood = RobotFace.Mood.values().firstOrNull { it.name.lowercase() == requestParams.version } ?: RobotFace.Mood.CALM
        val resources = ResourceBuilders.Resources.Builder()
            .setVersion(requestParams.version)
            .addIdToImageMapping(POSE_ID, drawable(RobotFace.pose(mood)))
        RobotFace.blink(mood)?.let { resources.addIdToImageMapping(BLINK_ID, drawable(it)) }
        return Futures.immediateFuture(resources.build())
    }

    private fun drawable(id: Int): ResourceBuilders.ImageResource =
        ResourceBuilders.ImageResource.Builder()
            .setAndroidResourceByResId(ResourceBuilders.AndroidImageResourceByResId.Builder().setResourceId(id).build())
            .build()

    private fun image(id: String, opacity: TypeBuilders.FloatProp?): LayoutElementBuilders.LayoutElement {
        val image = LayoutElementBuilders.Image.Builder()
            .setResourceId(id)
            .setWidth(expand())
            .setHeight(expand())
        if (opacity != null) image.setModifiers(ModifiersBuilders.Modifiers.Builder().setOpacity(opacity).build())
        return image.build()
    }

    private fun badge(text: String): LayoutElementBuilders.LayoutElement =
        LayoutElementBuilders.Box.Builder()
            .setWidth(dp(BADGE_DP))
            .setHeight(dp(BADGE_DP))
            .setModifiers(
                ModifiersBuilders.Modifiers.Builder()
                    .setBackground(
                        ModifiersBuilders.Background.Builder()
                            .setColor(argb(RobotFace.BADGE))
                            .setCorner(ModifiersBuilders.Corner.Builder().setRadius(dp(BADGE_DP / 2)).build())
                            .build(),
                    )
                    .setBorder(ModifiersBuilders.Border.Builder().setWidth(dp(1.5f)).setColor(argb(0xFFFFFFFF.toInt())).build())
                    .build(),
            )
            .addContent(
                LayoutElementBuilders.Text.Builder()
                    .setText(text)
                    .setFontStyle(
                        LayoutElementBuilders.FontStyle.Builder()
                            .setSize(sp(if (text.length > 2) 10f else 13f))
                            .setWeight(LayoutElementBuilders.FONT_WEIGHT_BOLD)
                            .setColor(argb(RobotFace.BADGE_INK))
                            .build(),
                    )
                    .build(),
            )
            .build()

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
        private const val POSE_ID = "robot_pose"
        private const val BLINK_ID = "robot_blink"
        private const val ROBOT_DP = 132f
        private const val BADGE_DP = 26f
        private const val BOB_DP = 3f

        /** A slow, small up and down: 1.6 s each way. */
        private fun bob(): AnimationSpec =
            AnimationSpec.Builder()
                .setAnimationParameters(AnimationParameters.Builder().setDurationMillis(1600).build())
                .setRepeatable(Repeatable.Builder().setRepeatMode(REPEAT_MODE_REVERSE).build())
                .build()

        /** The blink image fades in for a moment every few seconds: eyes closed about 0.15 s, open about 4 s. */
        private fun blinkOpacity(): TypeBuilders.FloatProp =
            TypeBuilders.FloatProp.Builder(0f)
                .setDynamicValue(
                    DynamicFloat.animate(
                        0f,
                        1f,
                        AnimationSpec.Builder()
                            .setAnimationParameters(AnimationParameters.Builder().setDurationMillis(60).build())
                            .setRepeatable(
                                Repeatable.Builder()
                                    .setRepeatMode(REPEAT_MODE_REVERSE)
                                    .setForwardRepeatOverride(AnimationParameters.Builder().setDurationMillis(60).setDelayMillis(4000).build())
                                    .setReverseRepeatOverride(AnimationParameters.Builder().setDurationMillis(60).setDelayMillis(150).build())
                                    .build(),
                            )
                            .build(),
                    ),
                )
                .build()
    }
}
