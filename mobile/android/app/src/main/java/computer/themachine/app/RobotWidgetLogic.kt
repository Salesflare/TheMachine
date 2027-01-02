package computer.themachine.app

import kotlin.math.min

/** What the robot widget shows, and where it stands in it (RobotWidget). Pure: no Android, so RobotWidgetLogicTest runs anywhere. */
internal object RobotWidgetLogic {
    /** An answer older than this isn't shown as if it were today's: he sleeps, without a number. */
    const val FRESH_MS = 2 * 60 * 60_000L

    /** What the Machine last said: null for [at] when there was nothing yet. */
    data class Told(val signedIn: Boolean, val count: Int = 0, val preparing: Int = 0, val at: Long? = null, val asksApp: Boolean = false)

    enum class Words { NONE, WORKING, ALL_DONE, SIGN_IN, NO_CONNECTION, OPEN_APP }

    data class Look(val pose: String, val count: Int, val words: Words)

    fun fresh(told: Told, now: Long): Boolean = told.at != null && now - told.at in -60_000L until FRESH_MS

    fun look(told: Told, now: Long, month: Int, day: Int, hour: Int, minute: Int, weekday: Int): Look = when {
        !told.signedIn -> Look(ASLEEP, 0, Words.SIGN_IN)
        told.at == null -> Look(ASLEEP, 0, Words.NONE)
        !fresh(told, now) -> Look(ASLEEP, 0, if (told.asksApp) Words.OPEN_APP else Words.NO_CONNECTION)
        told.count == 0 -> Look(ALL_DONE, 0, Words.ALL_DONE)
        told.preparing > 0 -> Look(working(hour, minute), told.count, Words.WORKING)
        else -> Look(pose(month, day, hour, minute, weekday), told.count, Words.NONE)
    }

    const val ASLEEP = "sleepy"
    const val ALL_DONE = "happy"

    /** The watch face's pose at this moment, as the still it stands in. The rule is the face's own (watchface.xml); the test
     *  reads it there and compares every three minutes of a year's days. [weekday]: 1 is Sunday. */
    fun pose(month: Int, day: Int, hour: Int, minute: Int, weekday: Int): String {
        val step = minute / 3
        val odd = hour % 2
        fun with(extra: String) = ((step * (1 + odd * 2) + odd + 5) % 8).let { if (it == 7) extra else POSES[it] }
        return when {
            month == 12 && day == 31 || month == 1 && day == 1 -> with("party")
            hour >= 22 || hour < 5 -> POSES[3 + step * (1 + odd * 3) % 5]
            month == 12 && day in 20..26 -> with("santa")
            weekday == 1 || weekday == 7 -> with("butterfly")
            else -> POSES[(step * (1 + odd * 5) + hour / 2 * 2 + odd * 6) % 7]
        }
    }

    /** The pose while the Machine works on a to-do, the face's rule too. */
    fun working(hour: Int, minute: Int): String = WORKING[minute / 3 * (1 + hour % 2) % 3]

    /** In the face's order: waving, stretching and yawning all stand as calm. */
    private val POSES = listOf("calm", "coffee", "wiggle", "read", "calm", "music", "plant", "calm")
    private val WORKING = listOf("typing", "think", "paper")

    fun number(count: Int): String = if (count > 99) "99+" else count.toString()

    enum class Kind { SMALL, SQUARE, WIDE }

    /** The layout for a widget of this size in dp, whatever the launcher's grid. */
    fun kind(width: Int, height: Int): Kind = when {
        width >= 180 && width >= height * 1.6 -> Kind.WIDE
        min(width, height) < 110 -> Kind.SMALL
        else -> Kind.SQUARE
    }

    /** A place in the pictures' own box (192 by 152, as on the face). */
    data class Box(val left: Float, val top: Float, val right: Float, val bottom: Float) {
        val width get() = right - left
        val height get() = bottom - top
        fun with(o: Box) = Box(min(left, o.left), min(top, o.top), maxOf(right, o.right), maxOf(bottom, o.bottom))
    }

    const val BADGE_X = 138f
    const val BADGE_Y = 19f
    fun badge(kind: Kind): Float = if (kind == Kind.SMALL) 24f else 17f

    /** Where the picture's box lands: [scale] pixels for one of its units, and the pixel of its corner. */
    data class Place(val scale: Float, val x: Float, val y: Float)

    /** He stands in the middle of [width] by [height], with [margin] free on every side of all there is to see: him, what is beside
     *  him, and the number. As large in every pose ([WIDEST]), except on the smallest widget, where each takes what it can. */
    fun place(seen: Box, count: Int, kind: Kind, width: Float, height: Float, margin: Float): Place {
        val r = badge(kind)
        val all = if (count > 0 && kind != Kind.WIDE) seen.with(Box(BADGE_X - r, BADGE_Y - r, BADGE_X + r, BADGE_Y + r)) else seen
        val room = if (kind == Kind.SMALL) all else Box(0f, 0f, maxOf(all.width, WIDEST_WIDTH), maxOf(all.height, WIDEST_HEIGHT))
        val scale = min((width - 2 * margin) / room.width, (height - 2 * margin) / room.height)
        return Place(scale, width / 2 - (all.left + all.right) / 2 * scale, height / 2 - (all.top + all.bottom) / 2 * scale)
    }

    /** Watering the plant takes the most room. */
    private const val WIDEST_WIDTH = 164f
    private const val WIDEST_HEIGHT = 148f
}
