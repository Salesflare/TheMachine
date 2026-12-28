package computer.themachine.app.wear

import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.drawWithContent
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.text.TextLayoutResult
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.isSpecified
import androidx.wear.compose.material3.LocalTextStyle
import androidx.wear.compose.material3.Text

/**
 * A text of our own that gets smaller rather than breaking a word in two or losing its end: a small watch is about nine
 * letters wide beside a button, and the words are long in some languages and at the largest text size.
 */
@Composable
fun FitText(
    text: String,
    modifier: Modifier = Modifier,
    color: Color = Color.Unspecified,
    style: TextStyle = LocalTextStyle.current,
    fontWeight: FontWeight? = null,
    textAlign: TextAlign? = null,
    maxLines: Int = 1,
) {
    val config = LocalConfiguration.current
    var scale by remember(text, maxLines, config.screenWidthDp, config.fontScale) { mutableFloatStateOf(1f) }
    var fits by remember(text, maxLines, config.screenWidthDp, config.fontScale) { mutableStateOf(false) }
    Text(
        text = text,
        color = color,
        style = if (scale == 1f) style else style.copy(
            fontSize = style.fontSize * scale,
            lineHeight = if (style.lineHeight.isSpecified) style.lineHeight * scale else style.lineHeight,
        ),
        fontWeight = fontWeight,
        textAlign = textAlign,
        maxLines = maxLines,
        overflow = TextOverflow.Ellipsis,
        onTextLayout = { if (scale > SMALLEST && (it.hasVisualOverflow || it.isLineEllipsized(it.lineCount - 1) || brokenWord(it) != null)) scale -= 0.06f else fits = true },
        modifier = modifier.drawWithContent { if (fits) drawContent() }, // not the sizes tried on the way
    )
}

private const val SMALLEST = 0.72f // still readable: shorter words are the answer below this

/** The word a line break cuts in two, or null. (Chinese and Japanese break between any two characters.) */
internal fun brokenWord(layout: TextLayoutResult): String? {
    val text = layout.layoutInput.text.text
    for (line in 0 until layout.lineCount - 1) {
        val at = layout.getLineEnd(line)
        if (at !in 1 until text.length) continue
        if (joins(text[at - 1]) && joins(text[at])) return text.substring(0, at).takeLastWhile(::joins) + "|" + text.substring(at).takeWhile(::joins)
    }
    return null
}

private fun joins(c: Char) = c.isLetterOrDigit() && Character.UnicodeScript.of(c.code) !in setOf(
    Character.UnicodeScript.HAN, Character.UnicodeScript.HIRAGANA, Character.UnicodeScript.KATAKANA, Character.UnicodeScript.HANGUL,
)
