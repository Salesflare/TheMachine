package computer.themachine.app;

import java.util.regex.Pattern;

/**
 * Hosted addresses (Pairing, PhoneUpload). A hosted Machine's dashboard lives on its owner's name
 * (name.app.themachine.computer), and a name can pass to another account after a rename or a deleted account: an
 * upload there could hand the phone's data and token to someone else's Machine. Its slug host
 * (slug.app.themachine.computer) is never given to anyone else, so a pairing's uploads go only there. The signed-in
 * dashboard learns it from the cloud (GET /_machine/upload-host) when it pairs the phone (www/inject.js). A Machine of
 * the owner's own has no name to lose. Pure, for the tests (MachineShellPlugin.hostedHost is this one).
 */
final class UploadHost {

    private UploadHost() {}

    static final String HOSTED = "app.themachine.computer";
    static final Pattern LABEL = Pattern.compile("[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?");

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

    /** Whether the saved Machine is a hosted one: only those have a slug host, and upload nowhere else once paired. */
    static boolean hosted(String machine) {
        return hostOf(machine) != null;
    }
}
