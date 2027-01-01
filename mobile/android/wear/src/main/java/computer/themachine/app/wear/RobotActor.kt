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
    val fadeMs = all.getLong("fade_ms")
    val hopMs = all.getJSONObject("hop").getLong("ms")
    val hopUp = all.getJSONObject("hop").num("up")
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

/** What to draw now: [to], over [from] for the part [share] on the way from one to the other; [hop]: how far up he is, as a part of his height. */
internal data class RobotDrawn(val to: RobotPicture, val from: RobotPicture? = null, val share: Float = 1f, val hop: Float = 0f)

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
    private var before: RobotPicture? = null
    private var fadeAt = 0L
    private var fading = 0L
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
        poses.getValue(SPEAK).way?.let { show(it.sheet, it.first + deep - 1, null, 0, time) }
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
    fun moving(time: Long) = time - began < looks.lookMs || time - shut <= looks.blinkMs[2] || time - fadeAt < fading || time - hopped < looks.hopMs

    /** When something is due, if nobody asks for anything before. */
    fun next(): Long? = listOfNotNull(stepAt, workAt, blinkAt).minOrNull()

    fun drawn(time: Long): RobotDrawn {
        val share = if (fading > 0) ((time - fadeAt).toFloat() / fading).coerceIn(0f, 1f) else 1f
        val h = ((time - hopped).toFloat() / looks.hopMs).coerceIn(0f, 1f).let { it * it * (3 - 2 * it) }
        return RobotDrawn(picture(time), if (share < 1f) before else null, share, (if (h < .5f) 2 * h else 2 - 2 * h) * looks.hopUp / 100f)
    }

    private fun picture(time: Long): RobotPicture {
        if (face == null) return RobotPicture(sheet, index, null)
        val (half, open, end) = looks.blinkMs
        val b = time - shut
        return RobotPicture(sheet, index, face, x, y, if (b < 0 || b > end) 0 else if (b < half || b > open) 1 else 2)
    }

    private fun show(sheet: String, index: Int, face: RobotLooks.Face?, ms: Long, time: Long) {
        before = picture(time)
        fading = ms
        fadeAt = time
        this.sheet = sheet; this.index = index; this.face = face
    }

    /** A large change of look comes with a blink, as people do. */
    private fun turn(a: Float, b: Float, time: Long) {
        if (hypot(a - toX, b - toY) < .15f) return
        fromX = x; fromY = y
        if (hypot(a - x, b - y) > looks.blinkOver && time - shut > 1500) shut = time + 30
        toX = a; toY = b
        began = time
    }

    /** Whether his eyes are on their way back to the middle: that goes before he leaves a pose. */
    private fun eyesBack(time: Long): Boolean {
        if (x == 0f && y == 0f) return false
        if (toX != 0f || toY != 0f) turn(0f, 0f, time).also { toX = 0f; toY = 0f }
        stepAt = time + 40
        return true
    }

    /** One step on the way from pose to pose: out of the one he is in by its pictures, through calm, and in by the other's. */
    private fun step(time: Long) {
        val p = poses.getValue(now)
        val out = if (p.way != null) looks.stepMs else looks.fadeMs
        var wait = 0L
        if (want != now) {
            if (full() && sameWay(p, poses.getValue(want))) {
                if (toX != 0f || toY != 0f) turn(0f, 0f, time)
                now = want; frame = 0
                val q = poses.getValue(now)
                show(q.picture.sheet, q.picture.first, q.face, looks.fadeMs, time)
                wait = q.picture.ms
                workAt = null; work = 0; working(time)
            } else {
                if (full() && p.face != null || now == CALM || deep == 0) { if (eyesBack(time)) return }
                if (now == CALM || deep == 0) { now = want; deep = if (now == CALM) 0 else 1; frame = 0 }
                else if (--deep == 0) now = CALM
                wait = place(if (now == CALM) out else looks.stepMs, time)
            }
        } else if (now != CALM && !full()) {
            deep++
            wait = place(looks.stepMs, time)
        } else if (p.picture.count > 1) {
            frame = (frame + 1) % p.picture.count
            show(p.picture.sheet, p.picture.first + frame, null, 0, time)
            wait = p.picture.ms
        }
        if (wait > 0) stepAt = time + wait else aim(time)
    }

    private fun sameWay(a: RobotLooks.Pose, b: RobotLooks.Pose) = a.way != null && b.way != null && a.way.sheet == b.way.sheet && a.way.first == b.way.first && a.way.count == b.way.count

    private fun place(ms: Long, time: Long): Long {
        val p = poses.getValue(now)
        val long = if (now != CALM && p.way == null) looks.fadeMs else ms
        if (now == CALM || full()) {
            frame = 0
            show(p.picture.sheet, p.picture.first, p.face, long, time)
            workAt = null; work = 0
            working(time)
        } else p.way?.let { show(it.sheet, it.first + deep - 1, null, long, time) }
        return long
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
