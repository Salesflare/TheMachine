package computer.themachine.app.wear

import java.time.Instant
import java.time.LocalDate
import java.time.OffsetDateTime
import java.util.Locale

/**
 * Instant answers on the watch, without a model: a small fixed set of asks ("What's on my list?", "What's next?",
 * "Anything urgent?", "What's my next meeting?") answered from the to-dos and meetings the phone already pushed, and
 * "Add … to my list" as a new to-do. The phrases are the watch language's own (string arrays quick_*), matched as the
 * whole of what was said; anything else is not one of them ([Heard.Other]) and goes to Talk (or, from Add a to-do,
 * becomes the to-do). Kept free of Android so JVM tests run it.
 */
object QuickAsk {
    enum class Ask { LIST, NEXT, URGENT, MEETING }

    sealed class Heard {
        data class Asked(val ask: Ask) : Heard()
        data class Add(val text: String) : Heard()
        data object Other : Heard()
    }

    /** The watch language's phrases: whole asks per [Ask], and add patterns with %s where the to-do goes. */
    data class Phrases(val asks: Map<Ask, List<String>>, val add: List<String>)

    sealed class Answer {
        /** For you: how many, and the first few titles. */
        data class Todos(val count: Int, val todos: List<WatchTodo>) : Answer()
        /** The top of For you; null when it's all clear. */
        data class Next(val todo: WatchTodo?) : Answer()
        /** Overdue or due today, in For you's order. */
        data class Urgent(val todos: List<WatchTodo>) : Answer()
        /** The next meeting still to come or going on, with its start and end; null when none is in the day ahead. */
        data class Meeting(val title: String?, val start: OffsetDateTime?, val end: OffsetDateTime?) : Answer()
    }

    const val LIST_TITLES = 3

    /** Letters and digits only, lowercased: "What's next?" and "whats next" are the same ask, in any script. */
    fun key(text: String, locale: Locale): String =
        text.lowercase(locale).filter { it.isLetterOrDigit() }

    fun heard(said: String, phrases: Phrases, locale: Locale): Heard {
        val text = said.trim()
        if (text.isEmpty()) return Heard.Other
        val asked = key(text, locale)
        for ((ask, list) in phrases.asks) {
            if (list.any { key(it, locale) == asked }) return Heard.Asked(ask)
        }
        for (pattern in phrases.add) {
            val item = addPattern(pattern)?.matchEntire(text)?.groupValues?.get(1)?.trim()?.trim(*TRIM)
            if (!item.isNullOrEmpty()) return Heard.Add(item)
        }
        return Heard.Other
    }

    private val TRIM = charArrayOf('.', ',', '!', '?', '。', '、', '！', '？', '"', '“', '”', '«', '»', ' ')

    /** "add %s to my list" as a pattern on what was said: spaces match any spacing or a comma, case ignored. */
    internal fun addPattern(pattern: String): Regex? {
        val at = pattern.indexOf("%s")
        if (at < 0) return null
        fun part(p: String) = p.trim().split(Regex("\\s+")).filter { it.isNotEmpty() }.joinToString("[\\s,]+") { Regex.escape(it) }
        val before = part(pattern.substring(0, at))
        val after = part(pattern.substring(at + 2))
        val gapBefore = if (before.isEmpty()) "" else if (pattern.substring(0, at).endsWith(" ")) "[\\s,:]+" else "[\\s,:]*"
        val gapAfter = if (after.isEmpty()) "" else if (pattern.substring(at + 2).startsWith(" ")) "[\\s,]+" else "\\s*"
        return Regex("^\\s*$before$gapBefore(.+?)$gapAfter$after[\\s.!?。！？]*$", setOf(RegexOption.IGNORE_CASE))
    }

    /**
     * The answer from what the watch has, or null when it has nothing to say it from: signed out, no to-dos from the
     * phone yet, or (for a meeting) a Machine that doesn't send meetings. [now] decides which meeting is next.
     */
    fun answer(ask: Ask, state: WatchTodosState, now: Instant, today: LocalDate): Answer? {
        if (!state.signedIn || state.updating) return null
        return when (ask) {
            Ask.LIST -> Answer.Todos(state.count, state.todos.take(LIST_TITLES))
            Ask.NEXT -> Answer.Next(state.todos.firstOrNull())
            Ask.URGENT -> Answer.Urgent(
                state.todos.filter { t ->
                    val due = t.due ?: return@filter false
                    val words = WatchProtocol.dueWords(due, today, Locale.ROOT)
                    words == DueWords.Overdue || words == DueWords.Today
                },
            )
            Ask.MEETING -> {
                val meetings = state.meetings ?: return null
                val next = meetings.mapNotNull { m ->
                    val start = parse(m.at) ?: return@mapNotNull null
                    val end = parse(m.end) ?: start.plusHours(1)
                    if (end.toInstant().isAfter(now)) Triple(m.title, start, end) else null
                }.minByOrNull { it.second.toInstant() }
                if (next == null) Answer.Meeting(null, null, null) else Answer.Meeting(next.first, next.second, next.third)
            }
        }
    }

    private fun parse(iso: String): OffsetDateTime? = runCatching { OffsetDateTime.parse(iso) }.getOrNull()
}
