package computer.themachine.app;

import java.util.Locale;

/**
 * Which pages get the WebView's microphone (Talk, dictation): a request for audio alone from exactly the saved
 * Machine's origin. The app decides this itself (MachineShellPlugin.MachineChrome): Capacitor's own check goes by
 * server.allowNavigation, whose "*.ts.net" matches one label only and which lists no custom domain, so it would refuse
 * most Machines. Pure, so its tests run with the JDK alone (tests/test_mobile_shell.py).
 */
final class MicOrigin {

    /** WebView's PermissionRequest.RESOURCE_AUDIO_CAPTURE. */
    static final String AUDIO = "android.webkit.resource.AUDIO_CAPTURE";

    private MicOrigin() {}

    /** Whether scheme, host and port (-1 for none) are exactly the saved Machine's origin, "https://host[:port]". */
    static boolean same(String want, String scheme, String host, int port) {
        if (want == null || !"https".equals(scheme) || host == null) return false;
        return want.equals("https://" + host.toLowerCase(Locale.ROOT) + (port == -1 || port == 443 ? "" : ":" + port));
    }

    /** Whether the microphone may be granted: audio alone, from exactly the saved Machine's origin. */
    static boolean allowed(String[] resources, String want, String scheme, String host, int port) {
        if (resources == null || resources.length == 0) return false;
        for (String r : resources) if (!AUDIO.equals(r)) return false;
        return same(want, scheme, host, port);
    }
}
