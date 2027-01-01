package computer.themachine.app.wear

import org.json.JSONArray
import org.json.JSONObject
import kotlin.math.hypot

/** What the robot can do, how far and how long: res/raw/robot_looks.json, the same file as brand/robot-looks.json, which every robot of his follows. */
internal class RobotLooks(json: String) {
    /** [count] pictures of [sheet] from [first], [ms] each; one: he stands still. */
    class Strip(val sheet: String, val first: Int, val count: Int, val ms: Long)

    /** His empty screen in a picture ([screen]), where his eyes and mouth stand in it, and where the whole face does. */
    class Face(val screen: Int, val eyesX: Float, val eyesY: Float, val x: Float, val y: Float, val turn: Float)
    class Pose(val picture: Strip, val way: Strip?, val face: Face?)

    private val all = JSONObject(json)
    private val move = all.getJSONObject("move")
    private val takes = all.getJSONObject("takes")
    val far = all.num("far")
    val left = move.num("left"); val right = move.num("right"); val up = move.num("up"); val down = move.num("down")
    val lean = move.num("lean"); val slope = move.num("slope"); val turn = move.num("turn")
    val eyes = takes.num("eyes"); val mouth = takes.num("mouth"); val cheeks = takes.num("cheeks")
    val lookMs = all.getLong("look_ms")
    val blinkMs = all.getJSONArray("blink_ms").floats().map { it.toLong() }
    val blinkOver = all.num("blink_over")
    val blinkEvery = all.getJSONArray("blink_every").floats().map { it.toLong() }
    val stepMs = all.getLong("step_ms")
    val hopMs = all.getJSONObject("hop").getLong("ms")
    val hopUp = all.getJSONObject("hop").num("up")
    val dipMs = all.getJSONObject("dip").getLong("ms")
    val squash = all.getJSONObject("dip").num("squash")
    val searchMs = all.getJSONObject("search").getLong("ms")
    val lineMs = all.getJSONObject("search").getLong("line_ms")
    val across = all.getJSONObject("search").getJSONArray("across").floats()
    val lines = all.getJSONObject("search").getJSONArray("lines").floats()
    val compareMs = all.getJSONObject("compare").getLong("ms")
    val compareAcross = all.getJSONObject("compare").getJSONArray("across").floats()
    val poses: Map<String, Pose> = all.getJSONObject("poses").let { p ->
        p.keys().asSequence().associateWith { name ->
            val o = p.getJSONObject(name)
            val face = o.optJSONArray("face")?.floats()
            Pose(strip(o.getJSONArray("picture"), 1), o.optJSONArray("way")?.let { strip(it, 3) }, face?.let { Face(it[0].toInt(), it[1], it[2], it[3], it[4], it[5]) })
        }
    }

    private fun strip(a: JSONArray, count: Int) = Strip(a.getString(0), a.getInt(1), a.optInt(2, count), a.optLong(3, 0))
    private fun JSONObject.num(key: String) = getDouble(key).toFloat()
    private fun JSONArray.floats() = (0 until length()).map { getDouble(it).toFloat() }
}

/** One picture of him: [index] in [sheet], and his face over it looking at [x], [y] (-1 to 1), eyes open (0), half (1) or shut (2). */
internal data class RobotPicture(val sheet: String, val index: Int, val face: RobotLooks.Face?, val x: Float = 0f, val y: Float = 0f, val lid: Int = 0)

/** What to draw now; [hop]: how far up he is, and [dip]: how much lower he is on his feet, as parts of his height. */
internal data class RobotDrawn(val to: RobotPicture, val hop: Float = 0f, val dip: Float = 0f)

/**
 * The robot as somebody who is there, as the dashboard has him (dashboard/robot-eyes.js): he looks at things, and goes from
 * one pose to the next in one movement, through calm. Time comes from outside, in milliseconds. [has]: whether a sheet of
 * pictures is in; he waits with a pose until its are.
 */
internal class RobotActor(private val looks: RobotLooks, private val has: (String) -> Boolean = { true }, private val random: () -> Float = { kotlin.random.Random.nextFloat() }) {
    private val poses = looks.poses
    private var want = CALM
    private var now = CALM
    private var deep = 0 // 0 calm, then the pictures of his way in, then the pose itself
    private var frame = 0
    private var sheet = poses.getValue(CALM).picture.sheet
    private var index = poses.getValue(CALM).picture.first
    private var face = poses.getValue(CALM).face
    private var x = 0f
    private var y = 0f
    private var fromX = 0f
    private var fromY = 0f
    private var toX = 0f
    private var toY = 0f
    private var began = LONG_AGO
    private var shut = LONG_AGO
    private var hopped = LONG_AGO
    private var dipped = LONG_AGO
    private var hid = false // his eyes are closing for a pose without pictures of a way
    private var stepAt: Long? = null
    private var workAt: Long? = null
    private var work = 0
    private var blinkAt: Long? = null
    private var gaze: Pair<Float, Float>? = null

    private fun way(p: String) = poses.getValue(p).way?.count ?: 0
    private fun full() = now != CALM && deep > way(now)

    /** The pose he is in; empty on his way. */
    val at: String get() = if (full() || now == CALM && deep == 0 && want == CALM) now else ""

    /** Into another pose. One without pictures in yet waits; one this list doesn't have is calm. */
    fun pose(name: String, time: Long) {
        val to = if (name in poses) name else CALM
        if (to == want || !ready(to)) return
        want = to
        if (stepAt == null || now == CALM || full()) step(time)
    }

    private fun ready(p: String) = poses.getValue(p).let { has(it.picture.sheet) && (it.way == null || has(it.way.sheet)) }

    /** What he looks at while he has nothing else to do with his eyes; null: straight ahead. */
    fun look(at: Pair<Float, Float>?, time: Long) { gaze = at; aim(time) }

    private fun aim(time: Long) {
        if (now != want || now == SEARCH || now == COMPARE || face == null) return
        turn(gaze?.first ?: 0f, gaze?.second ?: 0f, time)
    }

    /** They talk over him: his mouth is closed at once, and the rest of the way out follows. */
    fun cut(time: Long) {
        if (now != SPEAK) return
        want = CALM
        deep = minOf(deep, way(SPEAK))
        poses.getValue(SPEAK).way?.let { show(it.sheet, it.first + deep - 1, null) }
        stepAt = time + looks.stepMs
    }

    fun tap(time: Long) {
        if (face != null && time - shut > 400) shut = time
        if (time - hopped > looks.hopMs) hopped = time
    }

    /** All that is due by [time]. */
    fun tick(time: Long) {
        stepAt?.let { if (time >= it) { stepAt = null; step(time) } }
        workAt?.let { if (time >= it) { workAt = null; working(time) } }
        blinkAt?.let { if (time >= it) { blinkAt = null; shut = time } }
        if (blinkAt == null && face != null && stepAt == null && now == want) blinkAt = time + looks.blinkEvery[0] + (random() * (looks.blinkEvery[1] - looks.blinkEvery[0])).toLong()
        if (face == null) blinkAt = null
        val t = ((time - began).toFloat() / looks.lookMs).coerceIn(0f, 1f)
        val e = if (t < .5f) 4 * t * t * t else 1 - (2 - 2 * t).let { it * it * it } / 2
        x = fromX + (toX - fromX) * e
        y = fromY + (toY - fromY) * e
    }

    /** Something moves from one picture of the screen to the next; else nothing does until [next]. */
    fun moving(time: Long) = time - began < looks.lookMs || time - shut <= looks.blinkMs[2] || time - dipped < looks.dipMs || time - hopped < looks.hopMs

    /** When something is due, if nobody asks for anything before. */
    fun next(): Long? = listOfNotNull(stepAt, workAt, blinkAt).minOrNull()

    fun drawn(time: Long) = RobotDrawn(picture(time), swing(time - hopped, looks.hopMs) * looks.hopUp / 100f, swing(time - dipped, looks.dipMs) * looks.squash)

    /** There and back: 0, 1 halfway, and 0 again. */
    private fun swing(since: Long, ms: Long): Float {
        val h = (since.toFloat() / ms).coerceIn(0f, 1f).let { it * it * (3 - 2 * it) }
        return if (h < .5f) 2 * h else 2 - 2 * h
    }

    private fun picture(time: Long): RobotPicture {
        if (face == null) return RobotPicture(sheet, index, null)
        val (half, open, end) = looks.blinkMs
        val b = time - shut
        return RobotPicture(sheet, index, face, x, y, if (b < 0 || b > end) 0 else if (b < half || b > open) 1 else 2)
    }

    private fun show(sheet: String, index: Int, face: RobotLooks.Face?) { this.sheet = sheet; this.index = index; this.face = face }

    /** A large change of look comes with a blink, as people do. */
    private fun turn(a: Float, b: Float, time: Long) {
        if (hypot(a - toX, b - toY) < .15f) return
        fromX = x; fromY = y
        if (hypot(a - x, b - y) > looks.blinkOver && time - shut > 1500) shut = time + 30
        toX = a; toY = b
        began = time
    }

    /** A small dip on his feet while his arms go to another pose. */
    private fun dip(time: Long) { if (time - dipped >= looks.dipMs && time - hopped >= looks.hopMs) dipped = time }

    /**
     * One step on the way from pose to pose: out of the one he is in by its pictures, through calm, and in by the other's.
     * Always one whole picture of him, never two through each other: an arm would be there twice. A pose without pictures
     * of a way comes and goes behind a blink, and a pose that moves goes on with its next picture.
     */
    private fun step(time: Long) {
        val p = poses.getValue(now)
        val q = poses.getValue(want)
        val wait = when {
            want == now && now != CALM && !full() -> { deep++; place(time) }
            want == now && p.picture.count > 1 -> {
                frame = (frame + 1) % p.picture.count
                show(p.picture.sheet, p.picture.first + frame, null)
                p.picture.ms
            }
            want == now -> 0L
            (full() || now == CALM) && p.face != null && (x != 0f || y != 0f) -> { // his eyes go back first
                if (toX != 0f || toY != 0f) { turn(0f, 0f, time); toX = 0f; toY = 0f }
                40L
            }
            full() && sameWay(p, q) -> { now = want; dip(time); place(time) }
            now == CALM && q.way == null && !hid -> { hid = true; shut = time; (looks.blinkMs[0] + looks.blinkMs[1]) / 2 }
            else -> {
                if (now == CALM || full()) dip(time)
                if (now == CALM) { now = want; deep = 1; hid = false }
                else if (--deep == 0) { now = CALM; if (p.way == null) shut = time - looks.blinkMs[0] }
                place(time)
            }
        }
        if (wait > 0) stepAt = time + wait else aim(time)
    }

    private fun sameWay(a: RobotLooks.Pose, b: RobotLooks.Pose) = a.way != null && b.way != null && a.way.sheet == b.way.sheet && a.way.first == b.way.first && a.way.count == b.way.count

    private fun place(time: Long): Long {
        val p = poses.getValue(now)
        workAt = null
        if (now == CALM) show(p.picture.sheet, p.picture.first, p.face)
        else if (full()) {
            frame = 0
            show(p.picture.sheet, p.picture.first, p.face)
            work = 0
            working(time)
            if (p.picture.ms > 0) return p.picture.ms
        } else p.way?.let { show(it.sheet, it.first + deep - 1, null) }
        return looks.stepMs
    }

    /** Searching: along the lines, a few words at a time. Comparing: left, and then right. */
    private fun working(time: Long) {
        if (!full()) return
        val w = looks.across.size
        if (now == SEARCH) {
            turn(looks.across[work % w], looks.lines[work / w % looks.lines.size], time)
            workAt = time + if (work % (w * looks.lines.size) == w * looks.lines.size - 1) looks.lineMs else looks.searchMs
        } else if (now == COMPARE) {
            turn(looks.compareAcross[work % 2], 0f, time)
            workAt = time + looks.compareMs
        }
        work++
    }

    companion object {
        const val CALM = "calm"
        const val LISTEN = "listen"
        const val SPEAK = "speak"
        const val THINK = "think"
        const val READ = "read"
        const val TYPE = "type"
        const val SEARCH = "search"
        const val COMPARE = "compare"
        const val NEEDS = "needs"
        const val SORRY = "sorry"
        const val ON = "on"
        const val DONE = "done"
        const val YES = "yes"
        private const val LONG_AGO = -1_000_000L

        /** Without motion: one still picture of the pose, looking where he would. */
        fun still(looks: RobotLooks, pose: String, gaze: Pair<Float, Float>?): RobotDrawn {
            val p = looks.poses[pose] ?: looks.poses.getValue(CALM)
            return RobotDrawn(RobotPicture(p.picture.sheet, p.picture.first, p.face, gaze?.first ?: 0f, gaze?.second ?: 0f))
        }
    }
}
