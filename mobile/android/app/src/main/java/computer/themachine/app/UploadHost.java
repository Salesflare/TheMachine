package computer.themachine.app;

import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Hosted addresses and the upload host's answer (Pairing, PhoneUpload). A hosted Machine's dashboard lives on its
 * owner's name (name.app.themachine.computer), and a name can pass to another account after a rename or a deleted
 * account: an upload there could hand the phone's data and token to someone else's Machine. Its slug host
 * (slug.app.themachine.computer) is never given to anyone else, so uploads go only there. The cloud tells the signed-in
 * owner that host at GET /_machine/upload-host ({"host": ...}). A Machine of the owner's own has no gate and no name to
 * lose: it is never asked. Pure, for the tests (MachineShellPlugin.hostedHost is this one).
 */
final class UploadHost {

    private UploadHost() {}

    static final String HOSTED = "app.themachine.computer";
    static final Pattern LABEL = Pattern.compile("[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?");
    static final String PATH = "_machine/upload-host";
    /** After an answer that wasn't a host (signed out, a cloud without the route yet): asked again an hour later at most. */
    static final long RETRY = 3_600_000L;

    private static final Pattern ANSWER = Pattern.compile("\\s*\\{\\s*\"host\"\\s*:\\s*\"([a-z0-9.-]{1,253})\"\\s*}\\s*");

    /** One label under app.themachine.computer: a hosted dashboard's name or a Machine's slug. */
    static boolean hostedHost(String host) {
        if (host == null || !host.endsWith("." + HOSTED)) return false;
        String name = host.substring(0, host.length() - HOSTED.length() - 1);
        return !name.contains(".") && LABEL.matcher(name).matches();
    }

    /** The saved Machine's host when it is a hosted one (its root on 443), else null. */
    static String hostOf(String machine) {
        if (machine == null || !machine.startsWith("https://")) return null;
        int slash = machine.indexOf('/', 8);
        if (slash < 0 || slash != machine.length() - 1) return null;
        String host = machine.substring(8, slash);
        return hostedHost(host) ? host : null;
    }

    /** Whether the saved Machine is a hosted one: only those have an upload host, and upload nowhere else. */
    static boolean hosted(String machine) {
        return hostOf(machine) != null;
    }

    /** Where to ask, with the owner's sign-in on the dashboard's own address, or null for a Machine of their own. */
    static String askUrl(String machine) {
        return hosted(machine) ? machine + PATH : null;
    }

    /**
     * The upload host in a 200's body, or null. Taken only for a hosted Machine and only as exactly
     * {"host": "x.app.themachine.computer"}, one label under it, like the name.
     */
    static String parse(String machine, String answer) {
        if (!hosted(machine) || answer == null || answer.length() > 1024) return null;
        Matcher m = ANSWER.matcher(answer);
        if (!m.matches()) return null;
        String host = m.group(1);
        return hostedHost(host) ? host : null;
    }

    /** Whether an answer to the ask means the owner's sign-in on the phone is gone: the cloud's 401, or a redirect to
     *  its sign-in. Anything else that isn't a host (a 404 from a cloud without the route yet, offline) waits quietly. */
    static boolean signedOut(int status) {
        return status == 401 || (status >= 300 && status < 400);
    }
}
