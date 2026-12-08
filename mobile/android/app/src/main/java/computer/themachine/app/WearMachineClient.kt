package computer.themachine.app

import android.content.Context
import android.webkit.CookieManager
import java.io.ByteArrayOutputStream
import java.net.HttpURLConnection
import java.net.URL
import java.nio.charset.StandardCharsets
import org.json.JSONArray
import org.json.JSONObject

/**
 * HTTP client for the phone's Wear OS bridge: uses the exact same saved Machine URL, WebView sign-in cookies (or
 * Tailscale), CSRF token exchange (api/session -> api/action), and decide body (PushText.decide) as the phone app's buttons.
 * Never follows redirects. Never logs message content or audio.
 */
internal class WearMachineClient(context: Context) : WearBridgeLogic.MachineClient {
    private val c = context.applicationContext

    override fun signedIn(): Boolean = MachinePushService.machine(c) != null

    override fun pairing(): String = WearBridgeLogic.pairingOf(MachinePushService.machine(c))

    /** The same decide body NotificationActions sends (PushText.decide), with the Machine's answer kept. */
    override fun decide(body: String): WearBridgeLogic.Answer = post(body, null, 20_000)

    override fun act(
        action: String,
        args: Map<String, Any?>,
        uploadHeader: String?,
        timeoutMs: Int,
        pinnedTo: String?,
    ): WearBridgeLogic.Answer =
        post(JSONObject().put("action", action).put("args", toJson(args)).toString(), uploadHeader, timeoutMs, pinnedTo)

    /** One address for the session and the action; a pinned request goes nowhere unless that address is its Machine. */
    private fun post(body: String, uploadHeader: String?, timeoutMs: Int, pinnedTo: String? = null): WearBridgeLogic.Answer {
        val machine = MachinePushService.machine(c) ?: return WearBridgeLogic.Answer(0, null)
        if (pinnedTo != null && WearBridgeLogic.pairingOf(machine) != pinnedTo) return WearBridgeLogic.Answer(0, null)
        val session = request(PushText.route(machine, "api/session"), null, null, null, null, SESSION_TIMEOUT, SESSION_BYTES)
        val csrf = session.body?.get("csrf") as? String
        if (session.status != 200 || csrf.isNullOrEmpty()) return session
        return request(
            PushText.route(machine, "api/action"),
            body,
            PushText.origin(machine),
            csrf,
            uploadHeader,
            timeoutMs,
            MAX_BYTES,
        )
    }

    private fun request(
        url: String?,
        body: String?,
        origin: String?,
        csrf: String?,
        uploadHeader: String?,
        timeoutMs: Int,
        limit: Int,
    ): WearBridgeLogic.Answer {
        if (url == null) return WearBridgeLogic.Answer(0, null)
        var conn: HttpURLConnection? = null
        return try {
            conn = URL(url).openConnection() as HttpURLConnection
            conn.instanceFollowRedirects = false
            conn.connectTimeout = CONNECT_TIMEOUT
            conn.readTimeout = timeoutMs
            conn.useCaches = false
            conn.setRequestProperty("Accept", "application/json")
            val cookies = try {
                CookieManager.getInstance().getCookie(url)
            } catch (e: RuntimeException) {
                null
            }
            if (!cookies.isNullOrEmpty()) conn.setRequestProperty("Cookie", cookies)
            if (body != null) {
                val bytes = body.toByteArray(StandardCharsets.UTF_8)
                conn.requestMethod = "POST"
                conn.doOutput = true
                conn.setRequestProperty("Content-Type", "application/json")
                conn.setRequestProperty("Origin", origin)
                conn.setRequestProperty("X-CSRF-Token", csrf)
                if (!uploadHeader.isNullOrEmpty()) conn.setRequestProperty("X-Upload", uploadHeader)
                conn.setFixedLengthStreamingMode(bytes.size)
                conn.outputStream.use { it.write(bytes) }
            }
            val status = conn.responseCode
            val stream = (if (status >= 400) conn.errorStream else conn.inputStream) ?: return WearBridgeLogic.Answer(status, null)
            val out = ByteArrayOutputStream()
            stream.use { input ->
                val buf = ByteArray(8192)
                while (out.size() <= limit) {
                    val n = input.read(buf)
                    if (n <= 0) break
                    out.write(buf, 0, n)
                }
            }
            if (out.size() > limit) return WearBridgeLogic.Answer(status, null)
            WearBridgeLogic.Answer(status, GeminiLink.plain(JSONObject(out.toString(StandardCharsets.UTF_8.name()))))
        } catch (e: Exception) {
            WearBridgeLogic.Answer(conn?.let { runCatching { it.responseCode }.getOrNull() } ?: 0, null)
        } finally {
            conn?.disconnect()
        }
    }

    companion object {
        private const val CONNECT_TIMEOUT = 10_000
        private const val SESSION_TIMEOUT = 10_000
        private const val SESSION_BYTES = 4096
        private const val MAX_BYTES = 262_144

        internal fun toJson(value: Any?): Any = when (value) {
            null -> JSONObject.NULL
            is Map<*, *> -> JSONObject().also { obj ->
                for ((k, v) in value) if (k is String) obj.put(k, toJson(v))
            }
            is Iterable<*> -> JSONArray().also { arr ->
                for (item in value) arr.put(toJson(item))
            }
            else -> value
        }
    }
}
