package computer.themachine.app.wear

import androidx.wear.protolayout.ActionBuilders
import androidx.wear.protolayout.ColorBuilders.argb
import androidx.wear.protolayout.DeviceParametersBuilders
import androidx.wear.protolayout.DimensionBuilders.dp
import androidx.wear.protolayout.DimensionBuilders.expand
import androidx.wear.protolayout.DimensionBuilders.sp
import androidx.wear.protolayout.LayoutElementBuilders
import androidx.wear.protolayout.ModifiersBuilders
import androidx.wear.protolayout.ResourceBuilders
import androidx.wear.protolayout.TimelineBuilders
import androidx.wear.tiles.EventBuilders
import androidx.wear.tiles.RequestBuilders
import androidx.wear.tiles.TileBuilders
import androidx.wear.tiles.TileService
import com.google.common.util.concurrent.Futures
import com.google.common.util.concurrent.ListenableFuture

/**
 * Tile 2: Top 3 "For you" to-dos pushed from the companion phone app.
 *
 * Tapping any item opens MainActivity directly on its detail view (title + one-line summary + Mark done and Snooze
 * only, never Send or Do it). Refreshed on DataClient push and watch actions; zero watch-side polling.
 */
class TodosTileService : TileService() {
    override fun onTileRequest(requestParams: RequestBuilders.TileRequest): ListenableFuture<TileBuilders.Tile> {
        WatchStore.init(applicationContext)
        PhoneBridge.refreshIfStale(applicationContext)
        val state = WatchStore.currentTodos(applicationContext)
        val connected = WatchStore.phoneConnected.value
        val round = requestParams.deviceConfiguration.screenShape == DeviceParametersBuilders.SCREEN_SHAPE_ROUND
        val padH = if (round) 20f else 10f

        val headerText = if (!state.signedIn) {
            getString(R.string.app_name)
        } else if (state.updating) {
            getString(R.string.todos_label)
        } else {
            "${getString(R.string.todos_label)} · ${state.count}"
        }

        val column = LayoutElementBuilders.Column.Builder()
            .setWidth(expand())
            .setHorizontalAlignment(LayoutElementBuilders.HORIZONTAL_ALIGN_CENTER)
            .addContent(
                LayoutElementBuilders.Text.Builder()
                    .setText(headerText)
                    .setMaxLines(1)
                    .setFontStyle(
                        LayoutElementBuilders.FontStyle.Builder()
                            .setSize(sp(12f))
                            .setWeight(LayoutElementBuilders.FONT_WEIGHT_BOLD)
                            .setColor(argb(TalkTileService.COLOR_PRIMARY))
                            .build(),
                    )
                    .build(),
            )
            .addContent(LayoutElementBuilders.Spacer.Builder().setHeight(dp(8f)).build())

        val topThree = state.todos.take(3)
        when {
            !state.signedIn -> {
                column.addContent(statusText(getString(R.string.sign_in_on_phone)))
            }
            state.updating -> {
                column.addContent(statusText(getString(if (connected) R.string.todos_updating else R.string.phone_not_connected)))
            }
            topThree.isEmpty() -> {
                val msg = if (!connected) getString(R.string.phone_not_connected) else getString(R.string.todos_empty)
                column.addContent(statusText(msg))
            }
            else -> {
                topThree.forEachIndexed { idx, todo ->
                    if (idx > 0) column.addContent(LayoutElementBuilders.Spacer.Builder().setHeight(dp(4f)).build())
                    column.addContent(todoRow(todo))
                }
                if (state.count > 3) {
                    column
                        .addContent(LayoutElementBuilders.Spacer.Builder().setHeight(dp(5f)).build())
                        .addContent(
                            LayoutElementBuilders.Text.Builder()
                                .setText(getString(R.string.todos_more, state.count - 3))
                                .setMaxLines(1)
                                .setFontStyle(
                                    LayoutElementBuilders.FontStyle.Builder()
                                        .setSize(sp(11f))
                                        .setColor(argb(TalkTileService.COLOR_ON_SURFACE_DIM))
                                        .build(),
                                )
                                .setModifiers(
                                    ModifiersBuilders.Modifiers.Builder()
                                        .setClickable(
                                            ModifiersBuilders.Clickable.Builder()
                                                .setId("todos_more")
                                                .setOnClick(openListAction())
                                                .build(),
                                        )
                                        .build(),
                                )
                                .build(),
                        )
                }
            }
        }

        val root = LayoutElementBuilders.Box.Builder()
            .setWidth(expand())
            .setHeight(expand())
            .setHorizontalAlignment(LayoutElementBuilders.HORIZONTAL_ALIGN_CENTER)
            .setVerticalAlignment(LayoutElementBuilders.VERTICAL_ALIGN_CENTER)
            .setModifiers(
                ModifiersBuilders.Modifiers.Builder()
                    .setBackground(ModifiersBuilders.Background.Builder().setColor(argb(TalkTileService.COLOR_BG)).build())
                    .setPadding(
                        ModifiersBuilders.Padding.Builder()
                            .setStart(dp(padH))
                            .setEnd(dp(padH))
                            .setTop(dp(12f))
                            .setBottom(dp(12f))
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
            .setResourcesVersion("1")
            .setFreshnessIntervalMillis(0L)
            .setTileTimeline(timeline)
            .build()
        return Futures.immediateFuture(tile)
    }

    /** Swiped to: fresh to-dos from the phone when the ones here are stale (the tile itself never polls). */
    @Deprecated("Still sent by the Wear OS versions this app supports")
    override fun onTileEnterEvent(requestParams: EventBuilders.TileEnterEvent) {
        PhoneBridge.refreshIfStale(applicationContext)
    }

    override fun onTileResourcesRequest(requestParams: RequestBuilders.ResourcesRequest): ListenableFuture<ResourceBuilders.Resources> =
        Futures.immediateFuture(ResourceBuilders.Resources.Builder().setVersion("1").build())

    private fun todoRow(todo: WatchTodo): LayoutElementBuilders.LayoutElement =
        LayoutElementBuilders.Box.Builder()
            .setWidth(expand())
            .setHorizontalAlignment(LayoutElementBuilders.HORIZONTAL_ALIGN_START)
            .setVerticalAlignment(LayoutElementBuilders.VERTICAL_ALIGN_CENTER)
            .setModifiers(
                ModifiersBuilders.Modifiers.Builder()
                    .setBackground(
                        ModifiersBuilders.Background.Builder()
                            .setColor(argb(TalkTileService.COLOR_SURFACE))
                            .setCorner(ModifiersBuilders.Corner.Builder().setRadius(dp(14f)).build())
                            .build(),
                    )
                    .setPadding(
                        ModifiersBuilders.Padding.Builder()
                            .setStart(dp(12f))
                            .setEnd(dp(12f))
                            .setTop(dp(8f))
                            .setBottom(dp(8f))
                            .build(),
                    )
                    .setClickable(
                        ModifiersBuilders.Clickable.Builder()
                            .setId("todo_${todo.id}")
                            .setOnClick(openTodoAction(todo.id))
                            .build(),
                    )
                    .setSemantics(
                        ModifiersBuilders.Semantics.Builder()
                            .setContentDescription(todo.title)
                            .build(),
                    )
                    .build(),
            )
            .addContent(
                LayoutElementBuilders.Text.Builder()
                    .setText(todo.title)
                    .setMaxLines(1)
                    .setOverflow(LayoutElementBuilders.TEXT_OVERFLOW_ELLIPSIZE)
                    .setFontStyle(
                        LayoutElementBuilders.FontStyle.Builder()
                            .setSize(sp(13f))
                            .setColor(argb(TalkTileService.COLOR_ON_SURFACE))
                            .build(),
                    )
                    .build(),
            )
            .build()

    private fun statusText(text: String): LayoutElementBuilders.LayoutElement =
        LayoutElementBuilders.Text.Builder()
            .setText(text)
            .setMaxLines(2)
            .setMultilineAlignment(LayoutElementBuilders.TEXT_ALIGN_CENTER)
            .setFontStyle(
                LayoutElementBuilders.FontStyle.Builder()
                    .setSize(sp(14f))
                    .setColor(argb(TalkTileService.COLOR_ON_SURFACE_DIM))
                    .build(),
            )
            .setModifiers(
                ModifiersBuilders.Modifiers.Builder()
                    .setClickable(
                        ModifiersBuilders.Clickable.Builder()
                            .setId("todos_open")
                            .setOnClick(openListAction())
                            .build(),
                    )
                    .build(),
            )
            .build()

    private fun openTodoAction(todoId: String): ActionBuilders.LaunchAction =
        ActionBuilders.LaunchAction.Builder()
            .setAndroidActivity(
                ActionBuilders.AndroidActivity.Builder()
                    .setPackageName(packageName)
                    .setClassName(MainActivity::class.java.name)
                    .addKeyToExtraMapping(
                        MainActivity.EXTRA_ROUTE,
                        ActionBuilders.AndroidStringExtra.Builder().setValue(MainActivity.ROUTE_TODO_DETAIL).build(),
                    )
                    .addKeyToExtraMapping(
                        MainActivity.EXTRA_TODO_ID,
                        ActionBuilders.AndroidStringExtra.Builder().setValue(todoId).build(),
                    )
                    .build(),
            )
            .build()

    private fun openListAction(): ActionBuilders.LaunchAction =
        ActionBuilders.LaunchAction.Builder()
            .setAndroidActivity(
                ActionBuilders.AndroidActivity.Builder()
                    .setPackageName(packageName)
                    .setClassName(MainActivity::class.java.name)
                    .addKeyToExtraMapping(
                        MainActivity.EXTRA_ROUTE,
                        ActionBuilders.AndroidStringExtra.Builder().setValue(MainActivity.ROUTE_TODOS).build(),
                    )
                    .build(),
            )
            .build()
}
