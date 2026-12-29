package computer.themachine.app

import android.annotation.SuppressLint
import android.content.Context
import android.net.Uri
import android.os.Handler
import android.os.Looper
import android.os.PowerManager
import android.os.SystemClock
import android.util.Base64
import android.webkit.PermissionRequest
import android.webkit.RenderProcessGoneDetail
import android.webkit.WebChromeClient
import android.webkit.WebResourceError
import android.webkit.WebResourceRequest
import android.webkit.WebResourceResponse
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.webkit.JavaScriptReplyProxy
import androidx.webkit.WebMessageCompat
import androidx.webkit.WebViewCompat
import androidx.webkit.WebViewFeature
import com.google.android.gms.tasks.Tasks
import com.google.android.gms.wearable.ChannelClient
import com.google.android.gms.wearable.Wearable
import java.io.ByteArrayInputStream
import java.io.ByteArrayOutputStream
import java.nio.charset.StandardCharsets
import java.util.concurrent.ArrayBlockingQueue
import java.util.concurrent.CountDownLatch
import java.util.concurrent.Executors
import java.util.concurrent.ThreadPoolExecutor
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicBoolean
import java.util.concurrent.atomic.AtomicInteger
import java.util.concurrent.atomic.AtomicReference
import computer.themachine.app.talk.OpusVoice
import org.json.JSONArray
import org.json.JSONObject

/**
 * Hosts the real Talk live WebRTC session inside a dedicated offscreen Android WebView bound strictly to the owner's
 * saved Machine origin, reusing the phone app's existing WebView cookies, dashboard Talk logic, and confirmation rules.
 *
 * Security & privacy invariants:
 * - Only loads the saved Machine's HTTPS origin and refuses all off-origin navigation.
 * - Denies all WebChromeClient permission requests (never opens the phone's microphone or camera).
 * - MachineWearTalk WebMessageListener only accepts main-frame messages from the exact saved Machine origin.
 * - Destroys the WebView immediately when the Talk session ends.
 * - Zero logging of speech, messages, or titles.
 */
internal class WearTalkHost(context: Context) : WearTalkSessionLogic.TalkHost {
    private val app = context.applicationContext
    private val mainHandler = Handler(Looper.getMainLooper())
    private val closed = AtomicBoolean(false)
    private val replyProxy = AtomicReference<JavaScriptReplyProxy?>(null)
    private val bridgeReady = AtomicBoolean(false)
    private val gone = CountDownLatch(1)
    private val reportWorker = Executors.newSingleThreadExecutor()
    private val report = WearTalkReport(
        post = { action, args -> WearMachineClient(app).act(action, args, null, REPORT_TIMEOUT_MS, null).status },
        later = { task -> runCatching { reportWorker.execute { runCatching { task() } } } },
        clockMs = { SystemClock.elapsedRealtime() },
    )
    private val supportsArrayBuffer = WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_ARRAY_BUFFER)

    @Volatile
    private var webView: WebView? = null

    @Volatile
    private var callbacks: WearTalkSessionLogic.HostCallbacks? = null

    @Volatile
    private var startPayload: JSONObject? = null

    @Volatile
    private var startedSent = false

    @Volatile
    private var words = false

    @Volatile
    private var quick = false

    @Volatile
    private var screen = false

    override fun opensDrafts() {
        screen = true
    }

    override fun quickLink() {
        quick = true
    }

    override fun wantWords() {
        words = true
    }

    private val loadTimeoutRunnable = Runnable {
        if (!closed.get() && !bridgeReady.get()) {
            callbacks?.onError("Couldn't reach your Machine. Try again.")
            close()
        }
    }

    override fun start(
        main: Boolean,
        todoId: String,
        todoTitle: String,
        languages: List<String>,
        callbacks: WearTalkSessionLogic.HostCallbacks,
        replace: Boolean,
    ) {
        this.callbacks = callbacks
        val machineUrl = MachinePushService.machine(app)
        val baseUrl = machineUrl?.let { if (it.endsWith("/")) it else "$it/" }
        val origin = originOf(baseUrl)
        if (baseUrl == null || origin == null) {
            callbacks.onError("Sign in on your phone first.")
            return
        }
        if (!WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)) {
            callbacks.onError("Update Android System WebView for Talk on your watch.")
            return
        }

        val langArr = JSONArray()
        for (lang in languages) langArr.put(lang)
        startPayload = JSONObject()
            .put("op", "start")
            .put("main", main)
            .put("todo_id", todoId)
            .put("todo_title", todoTitle)
            .put("languages", langArr)
            .put("replace", replace)
            .put("words", words)
            .put("screen", screen)
            .put("quick", quick)

        mainHandler.post { initWebView(baseUrl, origin) }
        mainHandler.postDelayed(loadTimeoutRunnable, LOAD_TIMEOUT_MS)
    }

    @SuppressLint("SetJavaScriptEnabled")
    private fun initWebView(machineUrl: String, origin: String) {
        if (closed.get()) return
        val wv = try {
            WebView(app)
        } catch (_: RuntimeException) {
            callbacks?.onError("Talk live couldn't start on this phone.")
            close()
            return
        }
        webView = wv

        wv.settings.apply {
            javaScriptEnabled = true
            domStorageEnabled = true
            mediaPlaybackRequiresUserGesture = false
            allowFileAccess = false
            allowContentAccess = false
            mixedContentMode = WebSettings.MIXED_CONTENT_NEVER_ALLOW
            userAgentString = "$userAgentString TheMachineApp/12"
        }

        wv.webChromeClient = object : WebChromeClient() {
            override fun onPermissionRequest(request: PermissionRequest) {
                // Watch provides its own mic stream; never open the phone's microphone or camera.
                request.deny()
            }
        }

        wv.webViewClient = object : WebViewClient() {
            override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest): Boolean {
                val target = originOf(request.url?.toString())
                return target == null || target != origin
            }

            override fun onPageFinished(view: WebView, url: String?) {
                if (closed.get()) return
                val loadedOrigin = originOf(url)
                if (loadedOrigin == null || loadedOrigin != origin || url == null || !url.startsWith(machineUrl)) {
                    callbacks?.onError("Sign in on your phone first.")
                    close()
                    return
                }
                val source = loadAsset(BRIDGE_ASSET)
                val audio = loadAsset(AUDIO_ASSET)
                if (source.isEmpty() || audio.isEmpty()) {
                    callbacks?.onError("Talk live couldn't start on this phone.")
                    close()
                    return
                }
                val quotedBase = JSONObject.quote(machineUrl)
                view.evaluateJavascript("$audio\n;($source)($quotedBase);", null)
            }

            // The page's AudioWorklet loads the shared audio script from the Machine's own origin (its page policy
            // loads scripts from there only): this one address is answered from the app, never the network
            override fun shouldInterceptRequest(view: WebView, request: WebResourceRequest): WebResourceResponse? {
                val url = request.url ?: return null
                if (request.method != "GET" || url.path != WORKLET_PATH || originOf(url.toString()) != origin) return null
                val audio = loadAsset(AUDIO_ASSET)
                if (audio.isEmpty()) return null
                return WebResourceResponse("text/javascript", "utf-8", ByteArrayInputStream(audio.toByteArray(StandardCharsets.UTF_8)))
            }

            // Android may end the page's process when memory runs short. Not handled, that ends the whole app, and with it
            // the last word to the watch and the Machine
            override fun onRenderProcessGone(view: WebView, detail: RenderProcessGoneDetail): Boolean {
                replyProxy.set(null)
                val cb = callbacks
                if (closed.get()) destroy() else cb?.onError("Talk live lost its connection. Start it again to go on.")
                return true
            }

            override fun onReceivedError(view: WebView, request: WebResourceRequest, error: WebResourceError) {
                if (closed.get() || !request.isForMainFrame) return
                callbacks?.onError("Couldn't reach your Machine. Try again.")
                close()
            }
        }

        WebViewCompat.addWebMessageListener(
            wv,
            "MachineWearTalk",
            setOf(origin),
        ) { _, message, sourceOrigin, isMainFrame, reply ->
            if (!isMainFrame || originOf(sourceOrigin.toString()) != origin) return@addWebMessageListener
            if (closed.get()) {
                // Closing: only the page's word that the Machine's side is ended counts now
                val text = message.data
                if (text != null && runCatching { JSONObject(text).optString("type") }.getOrNull() == "released") destroy()
                return@addWebMessageListener
            }
            replyProxy.set(reply)
            if (supportsArrayBuffer && message.type == WebMessageCompat.TYPE_ARRAY_BUFFER) {
                val pcm = message.arrayBuffer
                if (pcm.isNotEmpty()) toWatch(pcm)
                return@addWebMessageListener
            }
            val text = message.data ?: return@addWebMessageListener
            handleJsMessage(text)
        }

        wv.layout(0, 0, 412, 844)
        wv.onResume()
        wv.resumeTimers()
        wv.loadUrl(machineUrl)
    }

    private fun handleJsMessage(text: String) {
        val obj = runCatching { JSONObject(text) }.getOrNull() ?: return
        when (obj.optString("type", "")) {
            "ready" -> {
                bridgeReady.set(true)
                mainHandler.removeCallbacks(loadTimeoutRunnable)
                val payload = startPayload
                if (payload != null && !startedSent) {
                    startedSent = true
                    postString(payload.toString())
                }
            }
            "audio" -> {
                val b64 = obj.optString("b64", "")
                if (b64.isNotEmpty()) {
                    runCatching { Base64.decode(b64, Base64.DEFAULT) }
                        .getOrNull()
                        ?.takeIf { it.isNotEmpty() }
                        ?.let { toWatch(it) }
                }
            }
            "clear" -> {
                // Barge-in: the voice still waiting goes, and the clear keeps its place after what was written
                val cb = callbacks
                audioWriter.queue.clear()
                if (cb != null) runCatching { audioWriter.execute { cb.onClearAudio() } }
            }
            "state" -> {
                if (obj.optString("state", "") == "error") {
                    val msg = obj.optString("error", "").ifBlank { "Talk live couldn't start. Try again." }
                    callbacks?.onError(msg)
                } else {
                    val out = JSONObject(obj.toString()).put("op", "state")
                    callbacks?.onStateJson(out.toString())
                }
            }
            "words" -> {
                val list = obj.optJSONArray("items")
                val items = (0 until (list?.length() ?: 0)).mapNotNull { n ->
                    list?.optJSONObject(n)?.let { item -> item.optString("k", "").takeIf { it.isNotEmpty() }?.let { it to item.toString() } }
                }
                afterWords { it.onWords(items, obj.optString("doing", "")) }
            }
            "screen" -> callbacks?.onScreen(obj.optString("todo_id", ""))
            "typed" -> callbacks?.onTyped(obj.optString("how", ""))
            "numbers" -> {
                val numbers = obj.optJSONObject("audio")?.let { GeminiLink.plain(it) }.orEmpty()
                report.page(obj.optString("id", ""), numbers)
            }
            "ended" -> {
                afterWords { it.onEnded(obj.optString("reason", "user"), obj.optString("message", "")) }
            }
            "error" -> {
                val msg = obj.optString("message", "").ifBlank { "Talk live couldn't start. Try again." }
                callbacks?.onError(msg)
            }
        }
    }

    /**
     * The voice for the watch, written on its own thread. The page's messages arrive on the main thread, and the
     * Data Layer write blocks while Bluetooth is busy: written there, the main thread stalled, and with it the
     * watch's microphone on its way into the page (both directions stuttered together). At most [AUDIO_QUEUE]
     * packets wait (about 2 s, more than the watch keeps); past that the oldest goes.
     */
    private fun toWatch(pcm: ByteArray) {
        val cb = callbacks ?: return
        runCatching { audioWriter.execute { if (!closed.get()) cb.onAudio(pcm) } }
    }

    /** The words, and the end that comes after the last of them: off the main thread like the voice, but never dropped. */
    private val wordsWriter = Executors.newSingleThreadExecutor()

    private fun afterWords(write: (WearTalkSessionLogic.HostCallbacks) -> Unit) {
        val cb = callbacks ?: return
        runCatching { wordsWriter.execute { write(cb) } }
    }

    private val dropped = AtomicInteger(0)
    private val audioWriter = ThreadPoolExecutor(1, 1, 0L, TimeUnit.MILLISECONDS, ArrayBlockingQueue(AUDIO_QUEUE)) { task, pool ->
        if (!pool.isShutdown) {
            pool.queue.poll()
            dropped.incrementAndGet()
            pool.execute(task)
        }
    }

    override fun stats(json: String) {
        runCatching { report.numbers(GeminiLink.plain(JSONObject(json).put("p_dn_drop", dropped.get()))) }
        // The page judges a spoken yes by how far the watch is behind (wear-talk-bridge.js, lag)
        runCatching { postString(JSONObject().put("op", "stats").put("stats", JSONObject(json)).toString()) }
    }

    override fun sendAudio(pcm16: ByteArray) {
        if (closed.get() || !bridgeReady.get() || pcm16.isEmpty()) return
        val proxy = replyProxy.get() ?: return
        if (supportsArrayBuffer) {
            mainHandler.post {
                if (!closed.get()) runCatching { proxy.postMessage(pcm16) }
            }
        } else {
            val msg = JSONObject()
                .put("op", "audio")
                .put("b64", Base64.encodeToString(pcm16, Base64.NO_WRAP))
                .toString()
            postString(msg)
        }
    }

    override fun setMuted(muted: Boolean) {
        postString(JSONObject().put("op", "mute").put("muted", muted).toString())
    }

    override fun typed(text: String) {
        postString(JSONObject().put("op", "typed").put("text", text).toString())
    }

    override fun undoSend() {
        postString(JSONObject().put("op", "undo").toString())
    }

    override fun end() {
        postString(JSONObject().put("op", "end").toString())
    }

    /**
     * Ends the Talk on the Machine too, then destroys the page. Destroying it at once (as before) cut off the page's
     * own end call, so the Machine kept the conversation open and the watch's next start was refused as "already
     * open". The page says "released" once its end call went out; at most [RELEASE_WAIT_MS].
     * The phone ends it there itself too, with the sound's last numbers (WearTalkReport), whatever became of the page. The
     * app stays in the foreground until both are done: right after it, Android may cut its network or freeze it.
     */
    override fun close() {
        if (!closed.compareAndSet(false, true)) return
        callbacks = null
        mainHandler.removeCallbacks(loadTimeoutRunnable)
        WearTalkSessionManager.stayFor(app) {
            report.end()
            gone.await(RELEASE_WAIT_MS + 1_000L, TimeUnit.MILLISECONDS)
        }
        val proxy = replyProxy.get()
        if (proxy == null || !bridgeReady.get()) {
            destroy()
            return
        }
        val release = JSONObject().put("op", "release")
        mainHandler.post { runCatching { proxy.postMessage(release.toString()) } }
        mainHandler.postDelayed(destroyRunnable, RELEASE_WAIT_MS)
    }

    private val destroyed = AtomicBoolean(false)
    private val destroyRunnable = Runnable { destroy() }

    private fun destroy() {
        if (!destroyed.compareAndSet(false, true)) return
        replyProxy.set(null)
        audioWriter.shutdownNow()
        wordsWriter.shutdown()
        reportWorker.shutdown()
        gone.countDown()
        mainHandler.post {
            mainHandler.removeCallbacks(destroyRunnable)
            val wv = webView
            webView = null
            if (wv != null) {
                runCatching { wv.stopLoading() }
                runCatching { wv.loadUrl("about:blank") }
                runCatching { wv.destroy() }
            }
        }
    }

    private fun postString(json: String) {
        if (closed.get()) return
        val proxy = replyProxy.get() ?: return
        mainHandler.post {
            if (!closed.get()) runCatching { proxy.postMessage(json) }
        }
    }

    private fun loadAsset(name: String): String = runCatching {
        app.assets.open(name).use { input ->
            val out = ByteArrayOutputStream()
            val buf = ByteArray(8192)
            while (true) {
                val n = input.read(buf)
                if (n <= 0) break
                out.write(buf, 0, n)
            }
            out.toString(StandardCharsets.UTF_8.name())
        }
    }.getOrDefault("")

    companion object {
        private const val LOAD_TIMEOUT_MS = 30_000L
        private const val RELEASE_WAIT_MS = 3_000L
        private const val REPORT_TIMEOUT_MS = 10_000
        private const val AUDIO_QUEUE = 50
        private const val BRIDGE_ASSET = "wear-talk-bridge.js"
        private const val AUDIO_ASSET = "wear-talk-audio.js"

        /** Where the page's AudioWorklet loads [AUDIO_ASSET] (wear-talk-bridge.js WORKLET_PATH). */
        internal const val WORKLET_PATH = "/__machine-wear-talk-audio.js"

        internal fun originOf(url: String?): String? {
            if (url.isNullOrBlank()) return null
            val uri = runCatching { Uri.parse(url) }.getOrNull() ?: return null
            if (!"https".equals(uri.scheme, ignoreCase = true) || uri.host.isNullOrBlank()) return null
            val port = uri.port
            val host = uri.host!!.lowercase()
            return if (port == -1 || port == 443) "https://$host" else "https://$host:$port"
        }
    }
}

/**
 * Coordinates the single active Wear OS live Talk channel on the phone app (invoked by WearBridgeService).
 * Runs off the meeting/to-do executor so live audio never blocks or waits behind uploads.
 */
internal object WearTalkSessionManager {
    private const val STREAM_TIMEOUT_SEC = 15L
    private val executor = Executors.newCachedThreadPool()
    private val parse: (String) -> Map<String, Any?> = { raw -> GeminiLink.plain(JSONObject(raw)) }
    private val encode: (Map<String, Any?>) -> String = { map -> WearMachineClient.toJson(map).toString() }

    @Volatile
    private var sessions: WearTalkSessions? = null

    /** Talk channels from their WearBridgeService callback until handled, and Talks still being ended ([stayFor]): the
     * foreground service stays while any is. */
    private val channelsOpen = AtomicInteger(0)

    private fun sessions(app: Context): WearTalkSessions = sessions ?: synchronized(this) {
        sessions ?: WearTalkSessions(
            create = {
                WearTalkSessionLogic(
                    signedIn = { MachinePushService.machine(app) != null },
                    host = WearTalkHost(app),
                    parseJson = parse,
                    encodeJson = encode,
                    clockMs = { SystemClock.elapsedRealtime() },
                    voice = { OpusVoice.create() },
                    onFinished = {
                        if (channelsOpen.get() == 0 && sessions?.busy() != true) WearTalkForeground.stop(app)
                        WearSync.logic(app).refreshTodos(force = true)
                    },
                )
            },
            parseJson = parse,
            encodeJson = encode,
        ).also { sessions = it }
    }

    fun handleChannel(context: Context, channel: ChannelClient.Channel, sessionId: String) {
        val app = context.applicationContext
        // While Talk runs, the phone app is a foreground service: in the background Android slowed its audio (the
        // crackle) and froze it after a while (the lost connection). Started here, on the callback's thread while Play
        // services still delivers the channel: Android may refuse it once the streams and first frame have arrived.
        // On a resume this renews its time (shortService).
        channelsOpen.incrementAndGet()
        WearTalkForeground.start(app)
        executor.execute {
            val client = Wearable.getChannelClient(app)
            val wakeLock = acquireWakeLock(app)
            try {
                val input = Tasks.await(client.getInputStream(channel), STREAM_TIMEOUT_SEC, TimeUnit.SECONDS)
                val output = Tasks.await(client.getOutputStream(channel), STREAM_TIMEOUT_SEC, TimeUnit.SECONDS)
                sessions(app).handle(sessionId, input, output)
            } catch (_: Exception) {
                // Channel closed or unavailable
            } finally {
                runCatching { Tasks.await(client.close(channel), 5, TimeUnit.SECONDS) }
                releaseWakeLock(wakeLock)
                // No Talk came of it (or it ended): stop, unless another channel is still being set up
                if (channelsOpen.decrementAndGet() == 0 && sessions?.busy() != true) WearTalkForeground.stop(app)
            }
        }
    }

    /** Keeps the app in the foreground and awake while [work] (a Talk's end on the Machine) goes on, past its channel. */
    fun stayFor(app: Context, work: () -> Unit) {
        channelsOpen.incrementAndGet()
        executor.execute {
            val wakeLock = acquireWakeLock(app)
            try {
                runCatching { work() }
            } finally {
                releaseWakeLock(wakeLock)
                if (channelsOpen.decrementAndGet() == 0 && sessions?.busy() != true) WearTalkForeground.stop(app)
            }
        }
    }

    /** Whether a Talk from the watch goes on: what can wait stays off the link until it is over. */
    fun talking(): Boolean = sessions?.busy() == true

    fun closeActive() {
        sessions?.closeActive()
    }

    /**
     * Renews the foreground service's time while a Talk runs (WearTalkForeground: Android 14+ gives a shortService
     * about 3 minutes). Call it only from a WearBridgeService callback: while Play services delivers the watch's
     * message or channel, Android lets the app start a foreground service again.
     */
    fun keepForeground(context: Context) {
        if (sessions?.busy() == true) WearTalkForeground.renew(context.applicationContext)
    }

    private fun acquireWakeLock(app: Context): PowerManager.WakeLock? = runCatching {
        val pm = app.getSystemService(PowerManager::class.java) ?: return null
        pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "themachine:wear-talk-phone").apply {
            setReferenceCounted(false)
            acquire(WearTalkProtocol.MAX_SESSION_MS)
        }
    }.getOrNull()

    private fun releaseWakeLock(lock: PowerManager.WakeLock?) {
        if (lock != null && lock.isHeld) runCatching { lock.release() }
    }
}
