package computer.themachine.core

import android.util.Log
import org.junit.Assert.assertEquals
import org.junit.Test
import uniffi.machine_core_mobile.Vectors
import uniffi.machine_core_mobile.fold
import uniffi.machine_core_mobile.nearest

/** Calls the core from Kotlin on Android: the same names and the same number as the app's Python (core/try/expected.py). */
class CoreTest {
    private fun madeUp(count: Int): ByteArray {
        var seed = 7L
        return ByteArray(count) {
            seed = (seed * 1103515245L + 12345L) % 2147483648L
            (seed shr 16 and 255L).toByte()
        }
    }

    @Test
    fun theSameAsPython() {
        val folded = listOf("Café", "РОМАШКА", "さくら商事", "Ørsted", "Straße", "Nguyễn Ánh").map { fold(it) }
        assertEquals(listOf("cafe", "ромашка", "さくら商事", "orsted", "strasse", "nguyen anh"), folded)

        val data = madeUp(256 * 1001)
        val rows = data.copyOfRange(0, 256000)
        val probe = List(256) { (maxOf(data[256000 + it].toInt() and 255, 1) - 128).toByte() }
        val vectors = Vectors(256u)
        vectors.add(rows)
        var total = 0
        for (score in vectors.scores(probe)) total = total * 31 + score
        assertEquals(3046010828L, total.toLong() and 0xffffffffL)

        val near = nearest(rows, data.copyOfRange(data.size - 32, data.size), ByteArray(0), 20u)
        assertEquals(220042585L, near.withIndex().sumOf { (n, hit) -> (n + 1L) * (hit.score * 10000L + hit.place.toLong()) })

        repeat(19) { vectors.add(rows) }
        fun median(work: () -> Unit) = List(7) { val start = System.nanoTime(); work(); (System.nanoTime() - start) / 1000 }.sorted()[3]
        val list = median { vectors.scores(probe) }
        val packed = median { vectors.scoresPacked(probe) }
        val best = median { vectors.best(probe, 20u) }
        val start = System.nanoTime()
        repeat(10000) { fold("José Muñoz García") }
        val each = (System.nanoTime() - start) / 10000 / 1000.0
        Log.i("CoreTest", "the same as Python; 20,000 scores (median of 7): $list us as a list, $packed us as bytes, $best us the best 20; one fold: $each us")
    }
}
