package computer.themachine.app;

/**
 * Which WebView microphone requests the app grants (MachineShellPlugin.MachineChrome), beyond MicOrigin's audio-only,
 * exact-origin rule. The camera has a gate of its own, for video only, so a word for the one never opens the other.
 * Pure, so its tests run with the JDK alone (tests/test_mobile_shell.py).
 *
 * Main frame only: Android's PermissionRequest names no frame, so the Machine's own page says first, through
 * MachinePhone (www/inject.js wraps getUserMedia), which only its main frame can reach. A request is granted only
 * right after such a word, and each word lets one request through. A frame of another origin never passes MicOrigin.
 *
 * One question at a time: while the phone asks for RECORD_AUDIO, every other request is denied, and the answer goes
 * only to the request the question was for, if it is still there and its origin is still the saved Machine's.
 */
final class MicGate {

    /** How long the main frame's word lets a request through: the request follows it within milliseconds. */
    static final long INTENT_MS = 3000;

    enum Step { DENY, GRANT, ASK }

    /** The phone's answer: grant or deny this request (null when nothing is left to answer). */
    static final class Answer {
        final Object request;
        final boolean grant;

        Answer(Object request, boolean grant) {
            this.request = request;
            this.grant = grant;
        }
    }

    private final String resource;
    private boolean intent;
    private long intentAt;
    private boolean asking;
    private Object request;
    private String scheme, host;
    private int port;

    MicGate() { this(MicOrigin.AUDIO); }

    /** resource: the one thing this gate lets through, MicOrigin.AUDIO or MicOrigin.VIDEO. */
    MicGate(String resource) { this.resource = resource; }

    /** The Machine's main frame is about to ask (MachinePhone "micIntent", "cameraIntent"). */
    synchronized void intent(long now) {
        intent = true;
        intentAt = now;
    }

    /** A WebView request. permitted: the app already has the phone's permission. ASK: launch the phone's question. */
    synchronized Step request(Object req, String[] resources, String want, String scheme, String host, int port,
                              long now, boolean permitted) {
        boolean fresh = intent && now >= intentAt && now - intentAt <= INTENT_MS;
        intent = false; // one request per word
        if (!fresh || asking || !MicOrigin.allowed(resource, resources, want, scheme, host, port)) return Step.DENY;
        if (permitted) return Step.GRANT;
        asking = true;
        request = req;
        this.scheme = scheme;
        this.host = host;
        this.port = port;
        return Step.ASK;
    }

    /** The WebView took a request back: the open question still blocks others, but its answer goes to nobody. */
    synchronized void canceled(Object req) {
        if (req != null && req == request) request = null;
    }

    /** The phone answered the open question; want is the saved Machine's origin now. */
    synchronized Answer answered(boolean granted, String want) {
        Object req = asking ? request : null;
        boolean grant = granted && req != null && MicOrigin.same(want, scheme, host, port);
        asking = false;
        request = null;
        scheme = host = null;
        return new Answer(req, grant);
    }
}
