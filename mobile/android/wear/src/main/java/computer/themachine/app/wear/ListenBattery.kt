package computer.themachine.app.wear

import android.content.Context
import android.os.BatteryManager

/**
 * Listen all day's battery readout, so the owner can judge what it costs on a real watch: the battery level when
 * listening started, now (or when it stopped), and the drain per hour in between. Kept in a small preferences file;
 * a new start begins a new reading, and charging in between starts it over from the higher level.
 */
object ListenBattery {
    private const val PREFS = "listen_battery"
    private const val MIN_HOURS = 0.25 // a rate over less than 15 minutes says nothing

    data class Reading(val startPercent: Int, val startMs: Long, val nowPercent: Int, val nowMs: Long, val ended: Boolean) {
        /** Percent per hour, or null until 15 minutes have passed. */
        val perHour: Double?
            get() {
                val hours = (nowMs - startMs) / 3_600_000.0
                return if (hours < MIN_HOURS) null else (startPercent - nowPercent).coerceAtLeast(0) / hours
            }
    }

    fun percent(context: Context): Int? =
        context.getSystemService(BatteryManager::class.java)
            ?.getIntProperty(BatteryManager.BATTERY_PROPERTY_CAPACITY)
            ?.takeIf { it in 0..100 }

    /** Listening started (from off): a new reading from the level now. */
    fun started(context: Context, nowMs: Long = System.currentTimeMillis()) {
        val level = percent(context) ?: return
        prefs(context).edit().clear().putInt("start", level).putLong("start_ms", nowMs).apply()
    }

    /** Listening stopped: the reading keeps its end, so it can still be read afterwards. */
    fun stopped(context: Context, nowMs: Long = System.currentTimeMillis()) {
        val p = prefs(context)
        if (!p.contains("start")) return
        val level = percent(context) ?: return
        p.edit().putInt("end", level).putLong("end_ms", nowMs).apply()
    }

    /** The reading now, or null before the first start. */
    fun reading(context: Context, nowMs: Long = System.currentTimeMillis()): Reading? {
        val p = prefs(context)
        if (!p.contains("start")) return null
        val ended = p.contains("end")
        val now = if (ended) p.getInt("end", 0) else percent(context) ?: return null
        val at = if (ended) p.getLong("end_ms", nowMs) else nowMs
        return of(p.getInt("start", now), p.getLong("start_ms", at), now, at, ended)?.also {
            if (it.startPercent != p.getInt("start", now)) p.edit().putInt("start", it.startPercent).putLong("start_ms", it.startMs).apply()
        }
    }

    /** Pure: a charge in between (level went up) starts the reading over from there. */
    fun of(startPercent: Int, startMs: Long, nowPercent: Int, nowMs: Long, ended: Boolean): Reading? = when {
        nowMs < startMs -> null
        nowPercent > startPercent -> Reading(nowPercent, nowMs, nowPercent, nowMs, ended)
        else -> Reading(startPercent, startMs, nowPercent, nowMs, ended)
    }

    /** "Battery 92% → 88% · 1.9%/h" in the watch's language. */
    fun text(context: Context, reading: Reading): String {
        val levels = context.getString(R.string.listen_battery, reading.startPercent, reading.nowPercent)
        val rate = reading.perHour ?: return levels
        return levels + " · " + context.getString(R.string.listen_battery_rate, String.format(java.util.Locale.getDefault(), "%.1f", rate))
    }

    private fun prefs(context: Context) = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
}
