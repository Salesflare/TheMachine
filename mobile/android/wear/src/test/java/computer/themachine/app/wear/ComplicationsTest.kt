package computer.themachine.app.wear

import androidx.wear.watchface.complications.data.ComplicationType
import androidx.wear.watchface.complications.data.RangedValueComplicationData
import androidx.wear.watchface.complications.data.ShortTextComplicationData
import androidx.wear.watchface.complications.data.SmallImageComplicationData
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.Robolectric
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import java.io.File

/**
 * Our complications keep working on any watch face, not only The Machine's own: the to-do count (the one people put on
 * other faces) keeps its service, types and look, and each type we offer comes with text or an icon to show.
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [34])
class ComplicationsTest {
    private val manifest = File("src/main/AndroidManifest.xml").readText()

    private fun supportedTypes(service: String): String {
        val block = manifest.substringAfter("android:name=\".$service\"").substringBefore("</service>")
        return Regex("""SUPPORTED_TYPES"\s+android:value="([^"]+)"""").find(block)!!.groupValues[1]
    }

    @Test
    fun theToDoCountComplicationStaysAsItIs() {
        assertEquals("SHORT_TEXT,LONG_TEXT,RANGED_VALUE,SMALL_IMAGE", supportedTypes("TodoCountComplicationService"))
        val service = Robolectric.buildService(TodoCountComplicationService::class.java).create().get()

        val short = service.getPreviewData(ComplicationType.SHORT_TEXT) as ShortTextComplicationData
        assertNotNull(short.monochromaticImage)
        assertNotNull(short.title)
        val ranged = service.getPreviewData(ComplicationType.RANGED_VALUE) as RangedValueComplicationData
        assertEquals(3f, ranged.value)
        assertEquals(10f, ranged.max)
        assertNotNull(ranged.text)
        assertNotNull(ranged.monochromaticImage)
        assertNotNull((service.getPreviewData(ComplicationType.SMALL_IMAGE) as SmallImageComplicationData).smallImage)
        assertNotNull(service.getPreviewData(ComplicationType.LONG_TEXT))
    }

    @Test
    fun theMoodComplicationReadsWellOnOtherFacesToo() {
        assertEquals("RANGED_VALUE", supportedTypes("RobotMoodComplicationService"))
        val service = Robolectric.buildService(RobotMoodComplicationService::class.java).create().get()
        val ranged = service.getPreviewData(ComplicationType.RANGED_VALUE) as RangedValueComplicationData
        assertEquals(RobotFace.Mood.CALM.ordinal.toFloat(), ranged.value)
        assertNotNull(ranged.monochromaticImage)
        assertNotNull(ranged.title)
        assertNotNull(ranged.text)
    }

    @Test
    fun theRobotComplicationGivesAPicture() {
        val types = supportedTypes("RobotComplicationService")
        assertTrue(types, types.contains("SMALL_IMAGE"))
        val service = Robolectric.buildService(RobotComplicationService::class.java).create().get()
        assertNotNull((service.getPreviewData(ComplicationType.SMALL_IMAGE) as SmallImageComplicationData).smallImage)
    }
}
