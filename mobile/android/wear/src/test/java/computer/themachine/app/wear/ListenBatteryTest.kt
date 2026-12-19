package computer.themachine.app.wear

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

/** Listen all day's battery readout (ListenBattery): drain per hour once it means something, a charge starts over. */
class ListenBatteryTest {
    private val hour = 3_600_000L

    @Test
    fun drainPerHourOnceAQuarterHourHasPassed() {
        assertNull(ListenBattery.of(92, 0L, 92, 10 * 60_000L, ended = false)!!.perHour)
        assertEquals(2.0, ListenBattery.of(92, 0L, 84, 4 * hour, ended = false)!!.perHour!!, 0.001)
        assertEquals(4.0, ListenBattery.of(80, 0L, 79, 15 * 60_000L, ended = true)!!.perHour!!, 0.001)
    }

    @Test
    fun aChargeInBetweenStartsTheReadingOver() {
        val r = ListenBattery.of(60, 0L, 95, 2 * hour, ended = false)!!
        assertEquals(95, r.startPercent)
        assertEquals(2 * hour, r.startMs)
        assertNull(r.perHour)
        assertNull(ListenBattery.of(60, 5 * hour, 60, hour, ended = false)) // a clock that went back: no reading
    }
}
