package computer.themachine.app.wear

import org.json.JSONObject

/** One line of a Talk on the watch: what a side said, or what Talk did. */
sealed class TalkLine {
    abstract val key: String

    /** From before this Talk: the end of Chat, which the Machine's page sends under "e" and the line's number. */
    val earlier: Boolean get() = EARLIER.matches(key)

    data class Said(override val key: String, val mine: Boolean, val text: String, val typed: Boolean = false, val at: Int = 0) : TalkLine()

    /** [did]: done, snooze, added, read… (TalkChat has the words); [detail]: a to-do's title, a name or the page's own words. */
    data class Did(override val key: String, val did: String, val detail: String = "", val until: String = "") : TalkLine()

    private companion object {
        val EARLIER = Regex("e-?\\d+")
    }
}

/**
 * The words of the Talk going on, for its screen only: in memory, never stored or logged, and gone once Talk is closed
 * ([WatchStore.setTalkOpen]). [doing]: what the voice looks up now, one of a few fixed words, never what it looks for.
 */
data class TalkWords(val lines: List<TalkLine> = emptyList(), val doing: String = "") {
    /** The phone's next lines: a known key takes its line's place (a sentence that grows), one without text goes away. */
    fun with(next: List<TalkLine>, doing: String): TalkWords {
        // The next Talk on an open screen: the last one's words are among what comes now, so they don't stand there twice
        val newest = next.lastOrNull { it.earlier }
        val out = if (newest == null || lines.any { it.key == newest.key }) lines.toMutableList() else mutableListOf()
        for (new in next) {
            val at = out.indexOfFirst { it.key == new.key }
            val had = (if (at >= 0) out[at] else null) as? TalkLine.Said
            // What is new in a line that grew: behind the letters that stay
            val line = if (new !is TalkLine.Said || new.at == 0) new else if (had == null || had.text.length < new.at) continue else had.copy(text = had.text.take(new.at) + new.text)
            val gone = line is TalkLine.Said && line.text.isBlank()
            when {
                gone && at >= 0 -> out.removeAt(at)
                gone -> Unit
                at >= 0 -> out[at] = line
                else -> if (line.earlier) out.add(out.indexOfLast { it.earlier } + 1, line) else out.add(line)
            }
        }
        return TalkWords(out.takeLast(KEEP), doing)
    }

    companion object {
        private const val KEEP = 60

        /** A "words" message of the phone; what this app doesn't know is left out. */
        fun parse(obj: JSONObject): List<TalkLine> {
            val items = obj.optJSONArray("items") ?: return emptyList()
            return (0 until items.length()).mapNotNull { i ->
                val o = items.optJSONObject(i) ?: return@mapNotNull null
                val key = o.optString("k", "")
                val did = o.optString("did", "")
                when {
                    key.isEmpty() -> null
                    did.isNotEmpty() -> TalkLine.Did(key, did, o.optString("title", ""), o.optString("until", ""))
                    else -> TalkLine.Said(key, o.optBoolean("mine"), o.optString("text", ""), o.optBoolean("typed"), o.optInt("at", 0).coerceAtLeast(0))
                }
            }
        }
    }
}
