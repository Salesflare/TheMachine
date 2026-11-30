package computer.themachine.app

import android.app.KeyguardManager
import android.content.Context
import android.os.SystemClock
import android.webkit.CookieManager
import java.io.ByteArrayOutputStream
import java.net.HttpURLConnection
import java.net.URL
import java.nio.charset.StandardCharsets
import org.json.JSONArray
import org.json.JSONObject

/**
 * The phone's side of the assistant's calls (GeminiCalls): the Machine the app saved and the WebView's own sign-in, the same
 * as the notification buttons use (NotificationActions), never handed to the assistant. One action is the dashboard's two
 * requests: api/session for the CSRF token, then api/action. Redirects are never followed (a signed-out hosted
 * Machine sends its sign-in page), and an answer over MAX_BYTES (a whole draft fits, as on the iPhone) counts as none.
 */
class GeminiLink(context: Context) : GeminiCalls.MachineLink {
    private val c = context.applicationContext

    override fun signedIn() = MachinePushService.machine(c) != null

    override fun locked(): Boolean = c.getSystemService(KeyguardManager::class.java)?.isDeviceLocked ?: true

    override fun now() = SystemClock.elapsedRealtime()

    override fun canNotify() = GeminiNotice.canShow(c)

    override fun holding(hold: GeminiCalls.Hold) = GeminiNotice.show(c, hold)

    override fun act(action: String, args: Map<String, Any?>): GeminiCalls.Answer {
        val machine = MachinePushService.machine(c) ?: return GeminiCalls.Answer(0, null)
        val session = request(PushText.route(machine, "api/session"), null, null, null, SESSION_BYTES)
        val csrf = session.body?.get("csrf") as? String
        if (session.status != 200 || csrf.isNullOrEmpty()) return session
        val body = JSONObject().put("action", action).put("args", JSONObject(args)).toString()
        return request(PushText.route(machine, "api/action"), body, PushText.origin(machine), csrf, MAX_BYTES)
    }

    private fun request(url: String?, body: String?, origin: String?, csrf: String?, limit: Int): GeminiCalls.Answer {
        if (url == null) return GeminiCalls.Answer(0, null)
        var conn: HttpURLConnection? = null
        return try {
            conn = URL(url).openConnection() as HttpURLConnection
            conn.instanceFollowRedirects = false
            conn.connectTimeout = TIMEOUT
            conn.readTimeout = TIMEOUT
            conn.useCaches = false
            conn.setRequestProperty("Accept", "application/json")
            val cookies = try {
                CookieManager.getInstance().getCookie(url)
            } catch (e: RuntimeException) {
                null // no WebView right now: a Machine of the owner's own still answers over Tailscale
            }
            if (!cookies.isNullOrEmpty()) conn.setRequestProperty("Cookie", cookies)
            if (body != null) {
                val bytes = body.toByteArray(StandardCharsets.UTF_8)
                conn.requestMethod = "POST"
                conn.doOutput = true
                conn.setRequestProperty("Content-Type", "application/json")
                conn.setRequestProperty("Origin", origin)
                conn.setRequestProperty("X-CSRF-Token", csrf)
                conn.setFixedLengthStreamingMode(bytes.size)
                conn.outputStream.use { it.write(bytes) }
            }
            val status = conn.responseCode
            val stream = (if (status >= 400) conn.errorStream else conn.inputStream) ?: return GeminiCalls.Answer(status, null)
            val out = ByteArrayOutputStream()
            stream.use { input ->
                val buf = ByteArray(8192)
                while (out.size() <= limit) {
                    val n = input.read(buf)
                    if (n <= 0) break
                    out.write(buf, 0, n)
                }
            }
            if (out.size() > limit) return GeminiCalls.Answer(status, null)
            GeminiCalls.Answer(status, plain(JSONObject(out.toString(StandardCharsets.UTF_8.name()))))
        } catch (e: Exception) {
            GeminiCalls.Answer(conn?.let { runCatching { it.responseCode }.getOrNull() } ?: 0, null)
        } finally {
            conn?.disconnect()
        }
    }

    companion object {
        const val TIMEOUT = 8000
        const val SESSION_BYTES = 4096
        const val MAX_BYTES = 262_144

        /** A JSON object as plain maps, lists, strings, numbers and booleans (null for JSON null). */
        fun plain(o: JSONObject): Map<String, Any?> = o.keys().asSequence().associateWith { value(o.opt(it)) }

        private fun value(v: Any?): Any? = when (v) {
            is JSONObject -> plain(v)
            is JSONArray -> (0 until v.length()).map { value(v.opt(it)) }
            JSONObject.NULL -> null
            else -> v
        }
    }
}
