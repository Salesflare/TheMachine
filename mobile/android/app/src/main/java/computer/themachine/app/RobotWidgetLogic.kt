package computer.themachine.app

import kotlin.math.min

/** What the robot widget shows, and where it stands in it (RobotWidget). Pure: no Android, so RobotWidgetLogicTest runs anywhere. */
internal object RobotWidgetLogic {
    /** An answer older than this isn't shown as if it were today's: he sleeps, without a number. */
    const val FRESH_MS = 2 * 60 * 60_000L

    /** What the Machine last said: null for [at] when there was nothing yet. */
    data class Told(val signedIn: Boolean, val count: Int = 0, val preparing: Int = 0, val at: Long? = null, val asksApp: Boolean = false, val hat: Boolean = false)

    /** A moment on the phone's own clock. [weekday]: 1 is Sunday. */
    data class Moment(val year: Int, val month: Int, val day: Int, val dayOfYear: Int, val weekday: Int, val hour: Int, val minute: Int)

    enum class Words { NONE, WORKING, ALL_DONE, SIGN_IN, NO_CONNECTION, OPEN_APP }

    data class Look(val pose: String, val count: Int, val words: Words)

    fun fresh(told: Told, now: Long): Boolean = told.at != null && now - told.at in -60_000L until FRESH_MS

    /** In the order of brand/robot-poses.json: on their birthday he has his hat on whatever he does, but asleep. */
    fun look(told: Told, now: Long, at: Moment): Look {
        fun of(pose: String, words: Words) = Look(if (told.hat) turn(HAT, at) else pose, told.count, words)
        return when {
            !told.signedIn -> Look(ASLEEP, 0, Words.SIGN_IN)
            told.at == null -> Look(ASLEEP, 0, Words.NONE)
            !fresh(told, now) -> Look(ASLEEP, 0, if (told.asksApp) Words.OPEN_APP else Words.NO_CONNECTION)
            told.count == 0 -> of(ALL_DONE, Words.ALL_DONE)
            told.preparing > 0 -> of(turn(WORKING, at), Words.WORKING)
            else -> of(everyday(at), Words.NONE)
        }
    }

    const val ASLEEP = "sleepy"
    const val ALL_DONE = "happy"

    /** The rule and the lists of brand/robot-poses.json, the same on the page and the watch: RobotWidgetLogicTest compares them. */
    private fun turn(at: Moment): Int = ((at.year - 2025) * 365 + (at.year - 2025) / 4 + at.dayOfYear - 1) * 480 + at.hour * 20 + at.minute / 3
    private fun turn(list: List<String>, at: Moment): String = list[turn(at) % list.size]

    fun everyday(at: Moment): String {
        val night = at.hour >= 23 || at.hour < 5
        val date = at.month * 100 + at.day
        val special = if (turn(at) % 34 !in listOf(3, 11, 20, 28)) null else when {
            date == 1231 || date == 101 -> "party"
            !night && date in 1220..1226 -> "santa"
            !night && (at.weekday == 1 || at.weekday == 7) -> "butterfly"
            else -> null
        }
        return special ?: turn(if (night) NIGHT else if (at.hour >= 19) EVENING else DAY, at)
    }

    private val WORKING = listOf("typing", "think", "paper")
    private val HAT = listOf("party", "cake-hat")
    private val DAY = listOf(
        "lollipop", "umbrella", "bird", "calm-sit", "icecream", "coffee", "calm", "read", "plane", "cake", "dance", "stretch-side", "wiggle", "melon",
        "polish", "yawn", "bubbles", "plant", "donut", "plant-proud", "stretch", "cat", "coffee-warm", "yawn-big", "console", "chocolate", "knit",
        "juggle", "music-sway", "popcorn", "paint", "music", "calm-foot", "paper",
    )
    private val EVENING = DAY.map { if (it == "umbrella" || it == "plane") "telescope" else it }
    private val NIGHT = listOf(
        "yawn", "stretch", "nightcap", "calm-sit", "knit", "music", "calm", "yawn", "calm-foot", "plant", "nightcap", "stretch", "plant-proud",
        "music-sway", "calm", "read", "calm-sit", "music", "paper", "knit", "nightcap", "calm", "read", "yawn", "plant", "paper", "knit", "stretch",
        "nightcap", "calm-sit", "read", "music", "plant", "paper",
    )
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

    /** What his pictures have free around the face's 192 by 152, and how wide his white outline is (scripts/sticker.py). */
    const val ROOM = 16f
    const val OUTLINE = 5.5f

    const val BADGE_X = 138f
    const val BADGE_Y = 19f
    private const val BADGE = 17f

    /** Where the picture's box lands: [scale] pixels for one of its units, the pixel of its corner, and the radius of the number's
     *  circle in those units. */
    data class Place(val scale: Float, val x: Float, val y: Float, val badge: Float) {
        /** The place a [part] of the way to [other]. */
        fun toward(other: Place, part: Float): Place {
            fun mid(a: Float, b: Float) = a + (b - a) * part
            return Place(mid(scale, other.scale), mid(x, other.x), mid(y, other.y), mid(badge, other.badge))
        }
    }

    /** The pictures of a change, always [size]: [back] from his old pose, how he usually stands, and [into] the new one. With fewer,
     *  each stays longer. */
    fun <T> steps(back: List<T>, calm: T, into: List<T>, size: Int): List<T> {
        val all = (back + calm + into).let { l -> l.filterIndexed { i, t -> i == 0 || t != l[i - 1] } }
        return List(size) { all[if (all.size == size) it else it * all.size / size] }
    }

    /** He stands in the middle of [width] by [height], with at least [margin] free on every side of all there is to see: him, what
     *  is beside him, his outline and the number. As large in every pose, but smaller where the plant he waters needs the width.
     *  As an icon among icons he is little larger than they are, and with his number as high as theirs: names stand below them.
     *  [dp]: pixels in one. */
    fun place(seen: Box, count: Int, kind: Kind, width: Float, height: Float, margin: Float, dp: Float): Place {
        fun all(badge: Float): Box {
            val r = badge + OUTLINE
            return if (count > 0 && kind != Kind.WIDE) seen.with(Box(BADGE_X - r, BADGE_Y - r, BADGE_X + r, BADGE_Y + r)) else seen
        }
        if (kind != Kind.SMALL) {
            val all = all(BADGE)
            val scale = min((width - 2 * margin) / maxOf(all.width, WIDEST_WIDTH), (height - 2 * margin) / maxOf(all.height, WIDEST_HEIGHT))
            return Place(scale, width / 2 - (all.left + all.right) / 2 * scale, height / 2 - (all.top + all.bottom) / 2 * scale, BADGE)
        }
        // So small, the number keeps its size and he takes what is left
        val circle = min((width - 12 * dp) / 137, (height - 12 * dp) / 153).coerceIn(.2f * dp, .5f * dp) * 21.6f
        val edge = margin / 4 // he may come closer to the sides than in the larger sizes
        val row = oneHigh(height / dp)
        val fits = (width - 2 * margin) / WIDEST_WIDTH
        val unit = if (row) min(fits, (height * SMALL_MIDDLE - margin) / 86) else fits // 86: from his middle up to the number's top
        val feet = height * SMALL_MIDDLE + (FEET - MIDDLE) * unit // they stay where they are, however large he is
        var scale = unit * LARGER // as large in every pose, and a little larger than the icons of this width
        while (true) {
            val all = all(circle / scale)
            val x = width / 2 - (all.left + all.right) / 2 * scale
            val y = if (row) feet - FEET * scale else height / 2 - (all.top + all.bottom) / 2 * scale
            if (all.width * scale <= width - 2 * edge && y + all.top * scale >= edge && y + all.bottom * scale <= height - edge || scale < .05f * dp)
                return Place(scale, x, y, circle / scale)
            scale *= .997f
        }
    }

    /** A row of the home screen, where app icons stand beside the widget. */
    fun oneHigh(height: Float): Boolean = height < 130

    /** How high the icons' middles are in such a row. */
    const val ICON_MIDDLE = .42f

    /** And his own in a small one: a little lower, chosen by eye on a phone: with the number on his corner he then sits level in the
     *  row. The same without a number, so he never jumps. */
    const val SMALL_MIDDLE = .46f
    private const val MIDDLE = 76f // his own, whatever is on his head
    private const val FEET = 145f // what he stands on
    private const val LARGER = 1.12f // by eye too: he looks as large as the round icons beside him, and grows from his feet up

    /** The room of every pose without the plant, their outline in it. */
    private const val WIDEST_WIDTH = 161f
    private const val WIDEST_HEIGHT = 149f
}
