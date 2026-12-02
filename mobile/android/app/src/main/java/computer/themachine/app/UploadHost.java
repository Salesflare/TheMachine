package computer.themachine.app;

import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Where the phone's uploads go (PhoneUpload). A hosted Machine's dashboard lives on its owner's name
 * (name.app.themachine.computer), and a name can pass to another account after a rename or a deleted account: an
 * upload there would hand the phone's data and token to someone else's Machine. Its slug host
 * (slug.app.themachine.computer) is never given to anyone else, so uploads go there. The cloud tells the signed-in
 * owner that host at GET /_machine/upload-host ({"host": ...}); the app asks with the WebView's own sign-in, the same
 * way it opens a wakeup's line, and keeps the answer with the Machine it is for. A Machine of the owner's own has no
 * gate and no name to lose: it is never asked, and its uploads go to its own address as before. Pure, for the tests.
 */
final class UploadHost {

    private UploadHost() {}

    static final String PATH = "_machine/upload-host";
    /** After an answer that wasn't a host (signed out, a cloud without the route yet): asked again an hour later at most. */
    static final long RETRY = 3_600_000L;

    private static final Pattern ANSWER = Pattern.compile("\\s*\\{\\s*\"host\"\\s*:\\s*\"([a-z0-9.-]{1,253})\"\\s*}\\s*");

    /** The saved Machine's host when it is a hosted one (its root on 443), else null. */
    static String hostOf(String machine) {
        if (machine == null || !machine.startsWith("https://")) return null;
        int slash = machine.indexOf('/', 8);
        if (slash < 0 || slash != machine.length() - 1) return null;
        String host = machine.substring(8, slash);
        return MachineShellPlugin.hostedHost(host) ? host : null;
    }

    /** Whether the saved Machine is a hosted one: only those have an upload host to ask for. */
    static boolean hosted(String machine) {
        return hostOf(machine) != null;
    }

    /** Where to ask, with the owner's sign-in on the dashboard's own address, or null for a Machine of their own. */
    static String askUrl(String machine) {
        return hosted(machine) ? machine + PATH : null;
    }

    /**
     * The upload host in the answer to askUrl, or null. answer is the body of a 200 (null for anything else: a 404 from a
     * Machine of the owner's own or a cloud without the route yet, a 401 signed out, a redirect, no network). Taken only
     * for a hosted Machine and only as exactly {"host": "x.app.themachine.computer"}, one label under it, like the name.
     */
    static String parse(String machine, String answer) {
        if (!hosted(machine) || answer == null || answer.length() > 1024) return null;
        Matcher m = ANSWER.matcher(answer);
        if (!m.matches()) return null;
        String host = m.group(1);
        return MachineShellPlugin.hostedHost(host) ? host : null;
    }

    /** The saved upload host, only while the Machine it was given for is still the saved one (PhoneUpload.moved
     *  carries it along when the same Machine moves to another name; another Machine saved never gets it). */
    static String saved(String machine, String host, String givenFor) {
        if (machine == null || !machine.equals(givenFor) || !hosted(machine)) return null;
        return MachineShellPlugin.hostedHost(host) ? host : null;
    }

    /** Whether to ask now: a hosted Machine without an upload host, not asked in the last hour (pairing asks at once). */
    static boolean due(String machine, String saved, long tried, long now) {
        return saved == null && hosted(machine) && (tried <= 0 || now < tried || now - tried >= RETRY);
    }

    /** Where an upload to `path` goes: the saved upload host, else the saved Machine's own address (a Machine of the
     *  owner's own, or a hosted one until its host came: the cloud still takes those on the name for now). */
    static String url(String machine, String saved, String path) {
        String route = PushText.route(machine, path);
        if (route == null || saved == null || !hosted(machine) || !MachineShellPlugin.hostedHost(saved)) return route;
        return "https://" + saved + "/" + path;
    }
}
