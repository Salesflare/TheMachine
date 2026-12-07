package computer.themachine.app.wear

import androidx.wear.protolayout.ActionBuilders
import androidx.wear.protolayout.ColorBuilders.argb
import androidx.wear.protolayout.DeviceParametersBuilders
import androidx.wear.protolayout.DimensionBuilders.dp
import androidx.wear.protolayout.DimensionBuilders.expand
import androidx.wear.protolayout.DimensionBuilders.sp
import androidx.wear.protolayout.DimensionBuilders.wrap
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
 * Tile 1: One press to talk (+ quick shortcut to the Record meeting consent screen).
 *
 * Zero polling on the watch (freshnessIntervalMillis = 0); updated on demand via TileService.getUpdater when phone
 * connection state changes. Works cleanly on both round and square watch displays.
 */
class TalkTileService : TileService() {
    override fun onTileRequest(requestParams: RequestBuilders.TileRequest): ListenableFuture<TileBuilders.Tile> {
        WatchStore.init(applicationContext)
        val round = requestParams.deviceConfiguration.screenShape == DeviceParametersBuilders.SCREEN_SHAPE_ROUND
        val connected = WatchStore.phoneConnected.value
        val padH = if (round) 22f else 12f

        val talkAction = launchAction(MainActivity.ROUTE_TALK)
        val recordAction = launchAction(MainActivity.ROUTE_RECORD)

        val column = LayoutElementBuilders.Column.Builder()
            .setWidth(expand())
            .setHorizontalAlignment(LayoutElementBuilders.HORIZONTAL_ALIGN_CENTER)
            .addContent(
                LayoutElementBuilders.Text.Builder()
                    .setText(getString(R.string.app_name))
                    .setMaxLines(1)
                    .setFontStyle(
                        LayoutElementBuilders.FontStyle.Builder()
                            .setSize(sp(13f))
                            .setColor(argb(COLOR_ON_SURFACE_DIM))
                            .build(),
                    )
                    .build(),
            )
            .addContent(LayoutElementBuilders.Spacer.Builder().setHeight(dp(10f)).build())
            .addContent(
                // Primary one-press Talk button
                LayoutElementBuilders.Row.Builder()
                    .setWidth(expand())
                    .setHeight(dp(56f))
                    .setVerticalAlignment(LayoutElementBuilders.VERTICAL_ALIGN_CENTER)
                    .setModifiers(
                        ModifiersBuilders.Modifiers.Builder()
                            .setBackground(
                                ModifiersBuilders.Background.Builder()
                                    .setColor(argb(COLOR_PRIMARY))
                                    .setCorner(ModifiersBuilders.Corner.Builder().setRadius(dp(28f)).build())
                                    .build(),
                            )
                            .setPadding(
                                ModifiersBuilders.Padding.Builder()
                                    .setStart(dp(16f))
                                    .setEnd(dp(16f))
                                    .build(),
                            )
                            .setClickable(
                                ModifiersBuilders.Clickable.Builder()
                                    .setId("tile_talk")
                                    .setOnClick(talkAction)
                                    .build(),
                            )
                            .setSemantics(
                                ModifiersBuilders.Semantics.Builder()
                                    .setContentDescription(getString(R.string.talk_button))
                                    .build(),
                            )
                            .build(),
                    )
                    .addContent(
                        LayoutElementBuilders.Box.Builder()
                            .setWidth(expand())
                            .setHorizontalAlignment(LayoutElementBuilders.HORIZONTAL_ALIGN_CENTER)
                            .setVerticalAlignment(LayoutElementBuilders.VERTICAL_ALIGN_CENTER)
                            .addContent(
                                LayoutElementBuilders.Row.Builder()
                                    .setWidth(wrap())
                                    .setVerticalAlignment(LayoutElementBuilders.VERTICAL_ALIGN_CENTER)
                                    .addContent(
                                        LayoutElementBuilders.Image.Builder()
                                            .setResourceId(RES_MIC)
                                            .setWidth(dp(22f))
                                            .setHeight(dp(22f))
                                            .setColorFilter(
                                                LayoutElementBuilders.ColorFilter.Builder()
                                                    .setTint(argb(COLOR_ON_PRIMARY))
                                                    .build(),
                                            )
                                            .build(),
                                    )
                                    .addContent(LayoutElementBuilders.Spacer.Builder().setWidth(dp(8f)).build())
                                    .addContent(
                                        LayoutElementBuilders.Text.Builder()
                                            .setText(getString(R.string.talk_button))
                                            .setMaxLines(1)
                                            .setFontStyle(
                                                LayoutElementBuilders.FontStyle.Builder()
                                                    .setSize(sp(17f))
                                                    .setWeight(LayoutElementBuilders.FONT_WEIGHT_BOLD)
                                                    .setColor(argb(COLOR_ON_PRIMARY))
                                                    .build(),
                                            )
                                            .build(),
                                    )
                                    .build(),
                            )
                            .build(),
                    )
                    .build(),
            )
            .addContent(LayoutElementBuilders.Spacer.Builder().setHeight(dp(10f)).build())
            .addContent(
                // Secondary shortcut to Record meeting consent screen (never starts recording directly)
                LayoutElementBuilders.Box.Builder()
                    .setWidth(expand())
                    .setHeight(dp(40f))
                    .setHorizontalAlignment(LayoutElementBuilders.HORIZONTAL_ALIGN_CENTER)
                    .setVerticalAlignment(LayoutElementBuilders.VERTICAL_ALIGN_CENTER)
                    .setModifiers(
                        ModifiersBuilders.Modifiers.Builder()
                            .setBackground(
                                ModifiersBuilders.Background.Builder()
                                    .setColor(argb(COLOR_SURFACE))
                                    .setCorner(ModifiersBuilders.Corner.Builder().setRadius(dp(20f)).build())
                                    .build(),
                            )
                            .setClickable(
                                ModifiersBuilders.Clickable.Builder()
                                    .setId("tile_record")
                                    .setOnClick(recordAction)
                                    .build(),
                            )
                            .setSemantics(
                                ModifiersBuilders.Semantics.Builder()
                                    .setContentDescription(getString(R.string.record_meeting))
                                    .build(),
                            )
                            .build(),
                    )
                    .addContent(
                        LayoutElementBuilders.Row.Builder()
                            .setWidth(wrap())
                            .setVerticalAlignment(LayoutElementBuilders.VERTICAL_ALIGN_CENTER)
                            .addContent(
                                LayoutElementBuilders.Image.Builder()
                                    .setResourceId(RES_RECORD)
                                    .setWidth(dp(16f))
                                    .setHeight(dp(16f))
                                    .setColorFilter(
                                        LayoutElementBuilders.ColorFilter.Builder()
                                            .setTint(argb(COLOR_RECORD_RED))
                                            .build(),
                                    )
                                    .build(),
                            )
                            .addContent(LayoutElementBuilders.Spacer.Builder().setWidth(dp(6f)).build())
                            .addContent(
                                LayoutElementBuilders.Text.Builder()
                                    .setText(getString(R.string.record_meeting))
                                    .setMaxLines(1)
                                    .setFontStyle(
                                        LayoutElementBuilders.FontStyle.Builder()
                                            .setSize(sp(13f))
                                            .setColor(argb(COLOR_ON_SURFACE))
                                            .build(),
                                    )
                                    .build(),
                            )
                            .build(),
                    )
                    .build(),
            )

        if (!connected) {
            column
                .addContent(LayoutElementBuilders.Spacer.Builder().setHeight(dp(6f)).build())
                .addContent(
                    LayoutElementBuilders.Text.Builder()
                        .setText(getString(R.string.phone_not_connected))
                        .setMaxLines(1)
                        .setFontStyle(
                            LayoutElementBuilders.FontStyle.Builder()
                                .setSize(sp(11f))
                                .setColor(argb(COLOR_ON_SURFACE_DIM))
                                .build(),
                        )
                        .build(),
                )
        }

        val root = LayoutElementBuilders.Box.Builder()
            .setWidth(expand())
            .setHeight(expand())
            .setHorizontalAlignment(LayoutElementBuilders.HORIZONTAL_ALIGN_CENTER)
            .setVerticalAlignment(LayoutElementBuilders.VERTICAL_ALIGN_CENTER)
            .setModifiers(
                ModifiersBuilders.Modifiers.Builder()
                    .setBackground(ModifiersBuilders.Background.Builder().setColor(argb(COLOR_BG)).build())
                    .setPadding(
                        ModifiersBuilders.Padding.Builder()
                            .setStart(dp(padH))
                            .setEnd(dp(padH))
                            .setTop(dp(14f))
                            .setBottom(dp(14f))
                            .build(),
                    )
                    .build(),
            )
            .addContent(column.build())
            .build()

        val timeline = TimelineBuilders.Timeline.Builder()
            .addTimelineEntry(
                TimelineBuilders.TimelineEntry.Builder()
                    .setLayout(LayoutElementBuilders.Layout.Builder().setRoot(root).build())
                    .build(),
            )
            .build()

        val tile = TileBuilders.Tile.Builder()
            .setResourcesVersion(RESOURCES_VERSION)
            .setFreshnessIntervalMillis(0L) // zero watch polling; event-driven updates only
            .setTileTimeline(timeline)
            .build()
        return Futures.immediateFuture(tile)
    }

    override fun onTileResourcesRequest(requestParams: RequestBuilders.ResourcesRequest): ListenableFuture<ResourceBuilders.Resources> {
        val resources = ResourceBuilders.Resources.Builder()
            .setVersion(RESOURCES_VERSION)
            .addIdToImageMapping(
                RES_MIC,
                ResourceBuilders.ImageResource.Builder()
                    .setAndroidResourceByResId(
                        ResourceBuilders.AndroidImageResourceByResId.Builder()
                            .setResourceId(R.drawable.ic_wave)
                            .build(),
                    )
                    .build(),
            )
            .addIdToImageMapping(
                RES_RECORD,
                ResourceBuilders.ImageResource.Builder()
                    .setAndroidResourceByResId(
                        ResourceBuilders.AndroidImageResourceByResId.Builder()
                            .setResourceId(R.drawable.ic_record)
                            .build(),
                    )
                    .build(),
            )
            .build()
        return Futures.immediateFuture(resources)
    }

    private fun launchAction(route: String): ActionBuilders.LaunchAction =
        ActionBuilders.LaunchAction.Builder()
            .setAndroidActivity(
                ActionBuilders.AndroidActivity.Builder()
                    .setPackageName(packageName)
                    .setClassName(MainActivity::class.java.name)
                    .addKeyToExtraMapping(
                        MainActivity.EXTRA_ROUTE,
                        ActionBuilders.AndroidStringExtra.Builder().setValue(route).build(),
                    )
                    .addKeyToExtraMapping(
                        // this app's own key: only our tile's press starts Talk at once (MainActivity.trustedStart)
                        MainActivity.EXTRA_LAUNCH_KEY,
                        ActionBuilders.AndroidStringExtra.Builder().setValue(MainActivity.launchKey(this)).build(),
                    )
                    .build(),
            )
            .build()

    companion object {
        private const val RESOURCES_VERSION = "1"
        private const val RES_MIC = "ic_mic"
        private const val RES_RECORD = "ic_record"

        internal const val COLOR_BG = 0xFF131518.toInt()
        internal const val COLOR_SURFACE = 0xFF1E2226.toInt()
        internal const val COLOR_PRIMARY = 0xFFBCCBA8.toInt()
        internal const val COLOR_ON_PRIMARY = 0xFF131518.toInt()
        internal const val COLOR_ON_SURFACE = 0xFFEEF1EC.toInt()
        internal const val COLOR_ON_SURFACE_DIM = 0xFFA5AEA7.toInt()
        internal const val COLOR_RECORD_RED = 0xFFE06C65.toInt()
    }
}
