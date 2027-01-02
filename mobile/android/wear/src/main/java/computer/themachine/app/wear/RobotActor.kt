package computer.themachine.app.wear

import org.json.JSONArray
import org.json.JSONObject
import kotlin.math.PI
import kotlin.math.cos
import kotlin.math.hypot
import kotlin.math.sin

/** What the robot can do, how far and how long: res/raw/robot_looks.json, the same file as brand/robot-looks.json, which every robot of his follows. */
internal class RobotLooks(json: String) {
    /** [count] pictures of [sheet] from [first], [ms] each; one: he stands still. */
    class Strip(val sheet: String, val first: Int, val count: Int, val ms: Long)

    /** His empty screen in a picture ([screen]), where his eyes and mouth stand in it, and where the whole face does. */
    class Face(val screen: Int, val eyesX: Float, val eyesY: Float, val x: Float, val y: Float, val turn: Float)

    /** His body in a picture: the middle of his screen ([x], [y]), degrees and size. */
    class Case(val x: Float, val y: Float, val turn: Float, val size: Float)

    /** What a pose on a body of its own has beside its picture: the cells with his eyes [shut] and with its [rays], where those start ([spark]), and his [feet]. */
    class Own(val cell: Int, val shut: Int, val rays: Int, val spark: List<Float>, val feet: List<List<Float>>)

    /** The jump into such a pose; the times are parts of it, 0 to 1. */
    class Leap(val sheet: String, val room: Float, val arm: Int, val ms: Long, val up: Float, val squash: Float, val turn: List<Float>, val arms: List<Float>, val swap: Float, val shut: List<Float>, val rays: List<Float>, val backMs: Long, val backUp: Float)
    class Pose(val picture: Strip, val way: Strip?, val face: Face?, val case: Case?, val own: Own?)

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
    val leap = all.getJSONObject("leap").let { l ->
        fun at(key: String) = l.getJSONArray(key).floats()
        val back = l.getJSONObject("back")
        Leap(l.getString("picture"), l.num("room"), l.getInt("arm"), l.getLong("ms"), l.num("up"), l.num("squash"), at("turn"), at("arms"), l.num("swap"), at("shut"), at("rays"), back.getLong("ms"), back.num("up"))
    }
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
            Pose(strip(o.getJSONArray("picture"), 1), o.optJSONArray("way")?.let { strip(it, 3) }, face?.let { Face(it[0].toInt(), it[1], it[2], it[3], it[4], it[5]) },
                o.optJSONArray("case")?.floats()?.let { Case(it[0], it[1], it[2], it[3]) },
                o.optJSONArray("feet")?.let { f -> Own(o.getJSONArray("picture").getInt(1), o.getInt("shut"), o.getInt("rays"), o.getJSONArray("spark").floats(), (0 until f.length()).map { f.getJSONArray(it).floats() }) })
        }
    }

    private fun strip(a: JSONArray, count: Int) = Strip(a.getString(0), a.getInt(1), a.optInt(2, count), a.optLong(3, 0))
    private fun JSONObject.num(key: String) = getDouble(key).toFloat()
    private fun JSONArray.floats() = (0 until length()).map { getDouble(it).toFloat() }
}

/** One picture of him: [index] in [sheet], and his face over it looking at [x], [y] (-1 to 1), eyes open (0), half (1) or shut (2). */
internal data class RobotPicture(val sheet: String, val index: Int, val face: RobotLooks.Face?, val x: Float = 0f, val y: Float = 0f, val lid: Int = 0)

/**
 * A pose drawn on a body of its own (the wrench, the check, the thumb up), or the jump to or from one: the [pose] whose picture it
 * is, with its case turned and moved to [x], [y], [turn], [size], and [up] pixels off the floor. [shut]: his eyes are closed;
 * [arm]: in calm, the cell with his arm on its way; [rays]: how large the rays and stars are. In pixels of 240 by 228.
 */
internal data class RobotOwn(val pose: String, val x: Float, val y: Float, val turn: Float, val size: Float, val up: Float = 0f, val shut: Boolean = false, val arm: Int? = null, val rays: Float = 0f)

/** What to draw now: [own], or else [to]. [hop]: how far up he is, a part of his height; [wide] and [tall]: squashed on his feet. */
internal data class RobotDrawn(val to: RobotPicture, val hop: Float = 0f, val wide: Float = 1f, val tall: Float = 1f, val own: RobotOwn? = null)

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
    private var leapTo: String? = null // on his way there with a jump
    private var leapAt = 0L
    private var stepAt: Long? = null
    private var workAt: Long? = null
    private var work = 0
    private var blinkAt: Long? = null
    private var gaze: Pair<Float, Float>? = null

    private fun way(p: String) = poses.getValue(p).way?.count ?: 0
    private fun own(p: String) = poses.getValue(p).own != null
    private fun leapMs() = if (leapTo == CALM) looks.leap.backMs else looks.leap.ms
    private fun full() = now != CALM && deep > way(now)

    /** The pose he is in; empty on his way. */
    val at: String get() = if (leapTo != null) "" else if (full() || now == CALM && deep == 0 && want == CALM) now else ""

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
        if (leapTo != null || now != want || now == SEARCH || now == COMPARE || face == null) return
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
        if (leapTo == null && time - hopped > looks.hopMs) hopped = time
    }

    /** All that is due by [time]. */
    fun tick(time: Long) {
        leapTo?.let { to -> if (time - leapAt >= leapMs()) {
            now = to; leapTo = null; frame = 0; deep = if (to == CALM) 0 else 1
            if (to == CALM) { x = 0f; y = 0f; toX = 0f; toY = 0f }
            poses.getValue(to).let { show(it.picture.sheet, it.picture.first, it.face) }
            step(time)
        } }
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
    fun moving(time: Long) = leapTo != null || time - began < looks.lookMs || time - shut <= looks.blinkMs[2] || time - dipped < looks.dipMs || time - hopped < looks.hopMs

    /** When something is due, if nobody asks for anything before. */
    fun next(): Long? = listOfNotNull(stepAt, workAt, blinkAt).minOrNull()

    fun drawn(time: Long): RobotDrawn {
        val to = leapTo
        if (to != null) return leaping(looks, now, to, ((time - leapAt).toFloat() / leapMs()).coerceIn(0f, 1f), picture(time))
        val dip = swing(time - dipped, looks.dipMs) * looks.squash
        return RobotDrawn(picture(time), swing(time - hopped, looks.hopMs) * looks.hopUp / 100f, 1 + dip / 2, 1 - dip, if (own(now)) standing(looks, now) else null)
    }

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
     * Always one whole picture of him, never two through each other: an arm would be there twice. A pose that moves
     * goes on with its next picture.
     */
    private fun step(time: Long) {
        if (leapTo != null) return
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
            own(now) || own(want) && now == CALM -> { // a body of its own: with a jump
                leapTo = if (own(want)) want else CALM
                leapAt = time; dipped = LONG_AGO; hopped = LONG_AGO; blinkAt = null
                return
            }
            full() && sameWay(p, q) -> { now = want; dip(time); place(time) }
            else -> {
                if (now == CALM || full()) dip(time)
                if (now == CALM) { now = want; deep = 1 }
                else if (--deep == 0) now = CALM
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
            return RobotDrawn(RobotPicture(p.picture.sheet, p.picture.first, p.face, gaze?.first ?: 0f, gaze?.second ?: 0f), own = if (p.own != null) standing(looks, pose) else null)
        }

        private fun standing(looks: RobotLooks, pose: String) = looks.poses.getValue(pose).case!!.let { RobotOwn(pose, it.x, it.y, it.turn, it.size, rays = 1f) }

        /**
         * [u] of the jump from [a] to [b], 0 to 1 (paint and leap in dashboard/robot-eyes.js). His body turns and moves from the case of the
         * one to the case of the other, and at the top, his eyes closed, the one picture goes and the other comes, with both cases on each
         * other. Then the rays. He goes up at least as far as the foot that turns down needs, so it never goes through the floor.
         */
        private fun leaping(looks: RobotLooks, a: String, b: String, u: Float, picture: RobotPicture): RobotDrawn {
            val l = looks.leap
            val back = b == CALM
            val from = looks.poses.getValue(a).case!!
            val to = looks.poses.getValue(b).case!!
            fun at(u: Float): RobotLooks.Case {
                val k = if (back) 1 - soft(1 - u, l.turn) else soft(u, l.turn)
                fun mix(a: Float, b: Float) = a + (b - a) * k
                return RobotLooks.Case(mix(from.x, to.x), mix(from.y, to.y), mix(from.turn, to.turn), mix(from.size, to.size))
            }
            fun under(p: String, c: RobotLooks.Case): Float {
                val own = looks.poses.getValue(p).case!!
                val t = (c.turn - own.turn) * PI.toFloat() / 180
                return (looks.poses.getValue(p).own?.feet.orEmpty().maxOfOrNull { (x, y) -> c.y + c.size / own.size * ((x - own.x) * sin(t) + (y - own.y) * cos(t)) - 225 } ?: 0f).coerceAtLeast(0f)
            }
            val c = at(u)
            val later = u >= l.swap
            val p = if (later) b else a
            val top = at(l.swap)
            val up = maxOf(under(p, c), maxOf(if (back) l.backUp else l.up, under(a, top), under(b, top)) * sin(PI.toFloat() * ((u - .18f) / .64f).coerceIn(0f, 1f)))
            val t = if (back) 1 - u else u
            val arm = if (p != CALM || t < l.arms[0]) null else l.arm + if (t >= l.arms[1]) 1 else 0
            val grow = (if (later) (u - l.rays[0]) / (l.rays[1] - l.rays[0]) else 1 - u / (1 - l.rays[1] + .16f)).coerceIn(0f, 1f)
            val rays = if (p == CALM) 0f else if (later) grow + sin(grow * PI.toFloat()) * .25f else grow
            val q = if (back) l.squash / 2 else l.squash
            val (wide, tall) = squash(u, listOf(0f to (1f to 1f), .18f to (1 + q * .7f to 1 - q), .5f to (1 - q / 4 to 1 + q / 3), .82f to (1 + q * .8f to 1 - q), 1f to (1f to 1f)))
            return RobotDrawn(picture, 0f, wide, tall, RobotOwn(p, c.x, c.y, c.turn, c.size, up, u >= l.shut[0] && u < l.shut[1], arm, rays))
        }

        private fun soft(u: Float, part: List<Float>) = ((u - part[0]) / (part[1] - part[0])).coerceIn(0f, 1f).let { it * it * (3 - 2 * it) }

        private fun squash(u: Float, keys: List<Pair<Float, Pair<Float, Float>>>): Pair<Float, Float> {
            val n = keys.indexOfLast { it.first <= u }.coerceIn(0, keys.size - 2)
            val (a, from) = keys[n]
            val (b, to) = keys[n + 1]
            val k = (u - a) / (b - a)
            return from.first + (to.first - from.first) * k to from.second + (to.second - from.second) * k
        }
    }
}
