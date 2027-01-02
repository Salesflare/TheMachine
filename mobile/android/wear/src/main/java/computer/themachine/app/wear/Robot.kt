package computer.themachine.app.wear

import android.content.res.Resources
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.provider.Settings
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.runtime.withFrameMillis
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Rect
import androidx.compose.ui.graphics.BlendMode
import androidx.compose.ui.graphics.FilterQuality
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.Paint
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.drawscope.rotate
import androidx.compose.ui.graphics.drawscope.scale
import androidx.compose.ui.graphics.drawscope.translate
import androidx.compose.ui.graphics.drawscope.withTransform
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.IntSize
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.withContext
import kotlinx.coroutines.withTimeoutOrNull

/** His pictures, by the name of their sheet in the list (RobotLooks): the brand's own, the same files as the dashboard's. */
private val SHEETS = mapOf(
    "mood-ways" to R.drawable.robot_mood_ways, "robot-listen" to R.drawable.robot_listen, "mood-speak" to R.drawable.robot_mood_speak,
    "work-think" to R.drawable.robot_work_think, "work-read" to R.drawable.robot_work_read, "work-type" to R.drawable.robot_work_type,
    "robot-ways" to R.drawable.robot_ways, "robot-needs" to R.drawable.robot_needs, "mood-sorry" to R.drawable.robot_sorry, "robot-did" to R.drawable.robot_did,
    "robot-eyes" to R.drawable.robot_eyes,
)
private const val EYES = "robot-eyes"

internal object RobotSheets {
    @Volatile private var list: RobotLooks? = null
    fun looks(res: Resources): RobotLooks = list ?: RobotLooks(res.openRawResource(R.raw.robot_looks).bufferedReader().use { it.readText() }).also { list = it }

    /** Half as sharp is enough for a small one, and a quarter of the memory. */
    fun load(res: Resources, sheet: String, small: Boolean): ImageBitmap? = SHEETS[sheet]?.let { id ->
        val o = BitmapFactory.Options().apply { inScaled = false; inSampleSize = if (small && sheet != "robot-ways") 2 else 1; inPreferredConfig = Bitmap.Config.ARGB_8888 }
        BitmapFactory.decodeResource(res, id, o)?.asImageBitmap()
    }

    /** The sheets a pose is drawn from, his ways in and the calm in between too. */
    fun of(looks: RobotLooks, pose: String): List<String> = listOf("calm", pose).mapNotNull { looks.poses[it] }
        .flatMap { listOfNotNull(it.picture.sheet, it.way?.sheet) }.plus(EYES).distinct()
}

/**
 * The robot, the one and only in this app: in the [pose] from the list, looking at [look] when his eyes are free. [moves]
 * false (a Talk that ended), a dim screen, the watch off the wrist or its animations off: a still. Between two
 * things he does nothing is drawn, and nothing at all while the screen isn't on. [onTap]: he blinks and hops, and then that.
 */
@Composable
internal fun Robot(pose: String, modifier: Modifier, moves: Boolean = true, look: Pair<Float, Float>? = null, small: Boolean = false, onTap: (() -> Unit)? = null) {
    val context = LocalContext.current
    val looks = remember { RobotSheets.looks(context.resources) }
    val animated = remember { Settings.Global.getFloat(context.contentResolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) > 0f }
    // What stands there first is in before the first frame: he never pops up in an empty place
    val sheets = remember { mutableStateMapOf<String, ImageBitmap>().apply { for (s in RobotSheets.of(looks, if (moves && animated) RobotActor.CALM else pose)) RobotSheets.load(context.resources, s, small)?.let { put(s, it) } } }
    val actor = remember { RobotActor(looks, sheets::containsKey) }
    val wake = remember { Channel<Unit>(Channel.CONFLATED) }
    val wants by rememberUpdatedState(pose)
    val sees by rememberUpdatedState(look)
    val owner = LocalLifecycleOwner.current
    var drawn by remember { mutableStateOf(RobotActor.still(looks, RobotActor.CALM, null)) }
    var tapped by remember { mutableStateOf(false) }
    LaunchedEffect(pose, small) {
        suspend fun load(of: String) = RobotSheets.of(looks, of).forEach { s -> if (s !in sheets) withContext(Dispatchers.Default) { RobotSheets.load(context.resources, s, small) }?.let { sheets[s] = it } }
        load(pose)
        wake.trySend(Unit)
        if (pose == RobotActor.SPEAK) load(RobotActor.YES) // what comes after it is there for a moment only: the thumb up, the check
    }
    LaunchedEffect(look) { wake.trySend(Unit) }
    // Whatever page he is on: a dim, locked or hidden screen and a watch off the wrist don't see him move
    val runs = moves && animated && rememberWordsLook() == WordsLook.FULL
    if (runs) LaunchedEffect(owner) {
        owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            var before = wants
            while (true) {
                val time = withFrameMillis { it }
                if (before == RobotActor.SPEAK && wants != before && sees != null) actor.cut(time) // talked over (talkRobotNow)
                before = wants
                actor.pose(wants, time)
                actor.look(sees, time)
                if (tapped) { tapped = false; actor.tap(time) }
                actor.tick(time)
                actor.drawn(time).let { if (it != drawn) drawn = it }
                if (!actor.moving(time)) actor.next().let { due -> if (due == null) wake.receive() else withTimeoutOrNull((due - time).coerceAtLeast(1)) { wake.receive() } }
            }
        }
    }
    val tap = if (onTap == null && !runs) modifier else modifier.pointerInput(onTap, runs) { detectTapGestures { tapped = true; wake.trySend(Unit); onTap?.invoke() } }
    val still = RobotActor.still(looks, pose, look)
    Canvas(tap) {
        val now = if (runs) drawn else still.takeIf { it.to.sheet in sheets } ?: RobotActor.still(looks, RobotActor.CALM, null)
        translate(0f, -now.hop * size.height) { scale(now.wide, now.tall, Offset(size.width / 2, size.height)) { if (now.own != null) own(now.own, sheets, looks) else picture(now.to, sheets, looks) } }
    }
}

/** A pose on a body of its own, or the jump to or from one. What he holds up stands outside his 240 by 228. */
private fun DrawScope.own(o: RobotOwn, sheets: Map<String, ImageBitmap>, looks: RobotLooks) {
    val sheet = sheets[looks.leap.sheet] ?: return
    val pose = looks.poses.getValue(o.pose)
    val case = pose.case ?: return
    val w = sheet.height * 320 / 268
    fun DrawScope.cell(n: Int) = drawImage(sheet, IntOffset(n * w, 0), IntSize(w, sheet.height), IntOffset(-looks.leap.room.toInt(), -looks.leap.room.toInt()), IntSize(320, 268), filterQuality = FilterQuality.High)
    withTransform({
        scale(size.width / 240f, size.width / 240f, Offset.Zero)
        translate(o.x, o.y - o.up)
        rotate(o.turn - case.turn, Offset.Zero)
        scale(o.size / case.size, o.size / case.size, Offset.Zero)
        translate(-case.x, -case.y)
    }) {
        val own = pose.own
        if (own == null) {
            val calm = sheets[pose.picture.sheet]
            if (o.arm != null) cell(o.arm)
            else if (calm != null) (calm.height * 240 / 228).let { drawImage(calm, IntOffset((if (o.shut) 2 else 0) * it, 0), IntSize(it, calm.height), IntOffset.Zero, IntSize(240, 228), filterQuality = FilterQuality.High) }
        } else {
            cell(own.cell)
            if (o.shut) cell(own.shut)
            if (o.rays > 0f) scale(o.rays, o.rays, Offset(own.spark[0], own.spark[1])) { cell(own.rays) }
        }
    }
}

/** One picture, and over it his empty screen with his own eyes, mouth and cheeks, a few pixels toward what he looks at. All in pixels of 240 by 228. */
private fun DrawScope.picture(p: RobotPicture, sheets: Map<String, ImageBitmap>, looks: RobotLooks) {
    val sheet = sheets[p.sheet] ?: return
    val s = size.width / 240f
    val w = sheet.height * 240 / 228
    drawImage(sheet, IntOffset(p.index * w, 0), IntSize(w, sheet.height), dstSize = IntSize(size.width.toInt(), size.height.toInt()), filterQuality = FilterQuality.High)
    val face = p.face ?: return
    val parts = sheets[EYES] ?: return
    val cw = parts.width / CELLS
    fun cell(n: Int, at: IntOffset, mode: BlendMode) = drawImage(
        parts, IntOffset(n * cw, 0), IntSize(cw, parts.height), at, IntSize((136 * s).toInt(), (104 * s).toInt()), blendMode = mode, filterQuality = FilterQuality.High,
    )
    val corner = IntOffset((48 * s).toInt(), (28 * s).toInt())
    drawIntoCanvas { c ->
        c.saveLayer(Rect(48 * s, 28 * s, 184 * s, 132 * s), Paint())
        cell(face.screen, corner, BlendMode.SrcOver)
        // A part moves by how much of the look it takes along: the eyes all of it, the cheeks half, as on something round
        fun part(n: Int, much: Float, home: Float) {
            val k = much * looks.far
            val dx = face.x + home * face.eyesX + k * (p.x * (if (p.x < 0) looks.left else looks.right) + p.y * looks.lean)
            val dy = face.y + home * face.eyesY + k * (p.y * (if (p.y < 0) looks.up else looks.down) - p.x * looks.slope)
            translate(dx * s, dy * s) { rotate(face.turn + k * p.x * looks.turn, Offset(116 * s, 84 * s)) { cell(n, corner, BlendMode.SrcAtop) } }
        }
        part(8, looks.cheeks, 0f)
        part(7, looks.mouth, 1f)
        part(4 + p.lid, looks.eyes, 1f)
        c.restore()
    }
}

private const val CELLS = 9
